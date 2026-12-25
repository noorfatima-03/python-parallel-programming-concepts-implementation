from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()


def calculate_risk(reading):
    district, rainfall, water_level = reading
    score = int((rainfall * 0.4) + (water_level * 0.6))

    if score >= 75:
        level = "CRITICAL"
    elif score >= 60:
        level = "HIGH"
    elif score >= 35:
        level = "MODERATE"
    else:
        level = "LOW"

    return district, score, level


def main():
    # 1. Hello World and process identification
    print(f"[Process {rank}] Connected to the disaster analysis system.")

    # 2. Broadcast: share the emergency threshold with every process
    if rank == 0:
        emergency_threshold = 65
    else:
        emergency_threshold = None

    emergency_threshold = comm.bcast(emergency_threshold, root=0)

    print(
        f"[Process {rank}] Emergency threshold received: "
        f"{emergency_threshold}"
    )

    # 3. Scatter: distribute one district's data to each process
    if rank == 0:
        district_readings = [
            ("Harbor District", 90, 85),
            ("Riverside", 75, 80),
            ("Green Park", 35, 25),
            ("North Market", 95, 90)
        ]
        print("\n[Main] Distributing district readings...")
    else:
        district_readings = None

    local_reading = comm.scatter(district_readings, root=0)

    district, rainfall, water_level = local_reading
    print(
        f"[Process {rank}] Received data for {district}: "
        f"rainfall={rainfall}, water level={water_level}"
    )

    # 4. Each process performs its local risk calculation
    local_result = calculate_risk(local_reading)

    print(
        f"[Process {rank}] {district} risk score: "
        f"{local_result[1]} ({local_result[2]})"
    )

    # 5. Gather: collect results at process 0
    all_results = comm.gather(local_result, root=0)

    if rank == 0:
        print("\n========== CITY-WIDE RISK REPORT ==========")
        for result in all_results:
            print(
                f"{result[0]} | Score: {result[1]} | "
                f"Risk: {result[2]}"
            )

    # 6. Reduction: calculate city-wide rainfall and water totals
    local_metrics = np.array(
        [rainfall, water_level],
        dtype=np.int32
    )
    total_metrics = np.zeros(2, dtype=np.int32)

    comm.Reduce(
        local_metrics,
        total_metrics,
        op=MPI.SUM,
        root=0
    )

    if rank == 0:
        print("\n========== CITY-WIDE TOTALS ==========")
        print(f"Total rainfall readings: {total_metrics[0]}")
        print(f"Total water-level readings: {total_metrics[1]}")

    # 7. All-to-all: exchange a coordination value with every process
    send_data = np.array(
        [rank * 100 + destination for destination in range(size)],
        dtype=np.int32
    )
    receive_data = np.empty(size, dtype=np.int32)

    comm.Alltoall(send_data, receive_data)

    print(
        f"[Process {rank}] All-to-all sent: {send_data.tolist()} | "
        f"Received: {receive_data.tolist()}"
    )

    # 8. Point-to-point communication: process 0 sends an alert to process 1
    if rank == 0:
        comm.send(
            "Emergency alert: prepare response resources.",
            dest=1,
            tag=10
        )
        print("[Process 0] Emergency alert sent to Process 1.")

    elif rank == 1:
        alert = comm.recv(source=0, tag=10)
        print(f"[Process 1] Received alert: {alert}")

        comm.send("Acknowledgement: resources are being prepared.",
                  dest=0, tag=11)

    if rank == 0:
        acknowledgement = comm.recv(source=1, tag=11)
        print(f"[Process 0] Dispatcher received: {acknowledgement}")

    # 9. Safe two-way communication to avoid deadlock
    next_process = (rank + 1) % size
    previous_process = (rank - 1) % size

    received_message = comm.sendrecv(
        sendobj=f"Status from Process {rank}",
        dest=next_process,
        sendtag=20,
        source=previous_process,
        recvtag=20
    )

    print(
        f"[Process {rank}] Sent status to Process {next_process}; "
        f"received: {received_message}"
    )

    # 10. Virtual topology: arrange processes in a 2 x 2 grid
    cart_comm = comm.Create_cart(
        dims=(2, 2),
        periods=(True, True),
        reorder=False
    )

    cart_rank = cart_comm.Get_rank()
    row, column = cart_comm.Get_coords(cart_rank)

    up, down = cart_comm.Shift(0, 1)
    left, right = cart_comm.Shift(1, 1)

    print(
        f"[Process {rank}] Grid position: ({row}, {column}) | "
        f"UP={up}, DOWN={down}, LEFT={left}, RIGHT={right}"
    )

    cart_comm.Free()

    # Ensure all processes finish before the final report
    comm.Barrier()

    if rank == 0:
        critical_count = sum(
            1 for result in all_results
            if result[2] == "CRITICAL"
        )
        high_count = sum(
            1 for result in all_results
            if result[2] == "HIGH"
        )

        print("\n========== FINAL DISASTER REPORT ==========")
        print(f"Districts analysed: {size}")
        print(f"Critical districts: {critical_count}")
        print(f"High-risk districts: {high_count}")
        print("MPI disaster analysis completed successfully.")


if __name__ == "__main__":
    main()
