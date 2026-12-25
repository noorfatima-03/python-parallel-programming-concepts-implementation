import multiprocessing as mp
import time
import random


# ==========================================
# CONFIGURATION
# ==========================================

NUM_WORKERS = 3

SENSOR_READINGS = [
    {
        "district": "Harbor District",
        "rainfall_mm": 110,
        "water_level_cm": 95,
        "wind_kmh": 70,
        "people_affected": 250
    },
    {
        "district": "Riverside",
        "rainfall_mm": 85,
        "water_level_cm": 85,
        "wind_kmh": 45,
        "people_affected": 180
    },
    {
        "district": "Old Town",
        "rainfall_mm": 60,
        "water_level_cm": 55,
        "wind_kmh": 35,
        "people_affected": 120
    },
    {
        "district": "North Market",
        "rainfall_mm": 95,
        "water_level_cm": 90,
        "wind_kmh": 65,
        "people_affected": 300
    },
    {
        "district": "Green Park",
        "rainfall_mm": 40,
        "water_level_cm": 30,
        "wind_kmh": 25,
        "people_affected": 80
    },
    {
        "district": "East Bridge",
        "rainfall_mm": 75,
        "water_level_cm": 78,
        "wind_kmh": 55,
        "people_affected": 220
    },
    {
        "district": "Hill View",
        "rainfall_mm": 30,
        "water_level_cm": 20,
        "wind_kmh": 20,
        "people_affected": 40
    },
    {
        "district": "South Station",
        "rainfall_mm": 105,
        "water_level_cm": 88,
        "wind_kmh": 75,
        "people_affected": 350
    }
]


# ==========================================
# PROCESS 1: SENSOR DATA PRODUCER
# USING MULTIPROCESSING QUEUE
# ==========================================

class SensorProducer(mp.Process):

    def __init__(self, sensor_queue):
        super().__init__(name="SensorProducer")
        self.sensor_queue = sensor_queue

    def run(self):

        print(
            "\n[{}] Collecting city sensor readings..."
            .format(mp.current_process().name),
            flush=True
        )

        for reading in SENSOR_READINGS:

            self.sensor_queue.put(reading)

            print(
                "[SensorProducer] New reading received from {}"
                .format(reading["district"]),
                flush=True
            )

            time.sleep(0.2)

        # Send one shutdown signal to each worker.
        for i in range(NUM_WORKERS):
            self.sensor_queue.put(None)

        print(
            "[SensorProducer] All readings submitted.",
            flush=True
        )


# ==========================================
# PROCESS 2: SENSOR WORKERS
# CUSTOM PROCESS SUBCLASS
# QUEUE + LOCK
# ==========================================

class SensorWorker(mp.Process):

    def __init__(
        self,
        sensor_queue,
        result_queue,
        processed_counter,
        counter_lock
    ):

        super().__init__()

        self.sensor_queue = sensor_queue
        self.result_queue = result_queue
        self.processed_counter = processed_counter
        self.counter_lock = counter_lock

    def run(self):

        print(
            "\n[{}] Started | PID: {}"
            .format(
                mp.current_process().name,
                mp.current_process().pid
            ),
            flush=True
        )

        while True:

            reading = self.sensor_queue.get()

            if reading is None:
                print(
                    "[{}] No more sensor readings. Exiting."
                    .format(self.name),
                    flush=True
                )
                self.result_queue.put(None)
                break

            # Simulate sensor data processing.
            time.sleep(random.uniform(0.2, 0.6))

            processed_reading = reading.copy()

            processed_reading["status"] = "Validated"

            # Lock protects the shared processing counter.
            with self.counter_lock:

                self.processed_counter.value += 1

                print(
                    "[{}] Processed {} | Total processed: {}"
                    .format(
                        self.name,
                        reading["district"],
                        self.processed_counter.value
                    ),
                    flush=True
                )

            self.result_queue.put(processed_reading)


# ==========================================
# PROCESS 3: PARALLEL FLOOD RISK ANALYSIS
# USING MULTIPROCESSING POOL
# ==========================================

def calculate_flood_risk(reading):

    rainfall = reading["rainfall_mm"]
    water_level = reading["water_level_cm"]
    wind = reading["wind_kmh"]
    affected_people = reading["people_affected"]

    # Calculate a demonstration risk score.
    score = (
        rainfall * 0.25
        + water_level * 0.35
        + wind * 0.15
        + affected_people * 0.05
    )

    score = min(100, round(score))

    if score >= 65:
        risk = "CRITICAL"

    elif score >= 40:
        risk = "HIGH"

    elif score >= 25:
        risk = "MODERATE"

    else:
        risk = "LOW"

    reading["risk_score"] = score
    reading["risk_level"] = risk

    print(
        "[{}] Analyzed {} | Risk: {} ({})"
        .format(
            mp.current_process().name,
            reading["district"],
            score,
            risk
        ),
        flush=True
    )

    return reading


# ==========================================
# PROCESS 4: EMERGENCY DISPATCHER
# USING MULTIPROCESSING PIPE
# ==========================================

def emergency_dispatcher(connection):

    print(
        "\n[{}] Emergency dispatcher is online."
        .format(mp.current_process().name),
        flush=True
    )

    alert_count = 0

    while True:

        message = connection.recv()

        if message is None:
            break

        alert_count += 1

        print(
            "[Dispatcher] ALERT: {} | Risk Score: {} | Sending emergency units."
            .format(
                message["district"],
                message["risk_score"]
            ),
            flush=True
        )

    connection.send(alert_count)

    connection.close()


# ==========================================
# PROCESS 5: EMERGENCY RESPONSE TEAMS
# USING BARRIER AND LOCK
# ==========================================

def response_team(team_name, district, barrier, output_lock):

    with output_lock:

        print(
            "\n[{}] Preparing emergency equipment for {}."
            .format(team_name, district),
            flush=True
        )

    # Both teams must be ready before deployment.
    barrier.wait(timeout=15)

    with output_lock:

        print(
            "[{}] Both teams ready! Deploying to {}."
            .format(team_name, district),
            flush=True
        )

    time.sleep(1)

    with output_lock:

        print(
            "[{}] Emergency response completed for {}."
            .format(team_name, district),
            flush=True
        )


# ==========================================
# PROCESS 6: BACKGROUND WEATHER MONITOR
# USING DAEMON PROCESS AND EVENT
# ==========================================

def background_weather_monitor(stop_event):

    print(
        "\n[WeatherMonitor] Background monitoring started.",
        flush=True
    )

    while not stop_event.wait(0.8):

        print(
            "[WeatherMonitor] Monitoring rainfall and weather conditions...",
            flush=True
        )

    print(
        "[WeatherMonitor] Monitoring stopped.",
        flush=True
    )


# ==========================================
# PROCESS 7: UNRESPONSIVE SENSOR
# USING TERMINATE AND JOIN
# ==========================================

def unresponsive_sensor():

    print(
        "\n[FaultySensor] Sensor process started but is unresponsive.",
        flush=True
    )

    while True:

        time.sleep(5)


# ==========================================
# PROCESS 8: NORMAL PROCESS EXECUTION
# USING PROCESS NAMING
# ==========================================

def generate_city_report():

    name = mp.current_process().name

    print(
        "\n[{}] Generating final city disaster report."
        .format(name),
        flush=True
    )

    time.sleep(0.5)

    print(
        "[{}] City disaster report generated."
        .format(name),
        flush=True
    )


# ==========================================
# MAIN FUNCTION
# ==========================================

def main():

    print("\n" + "=" * 55)
    print(" SMART CITY DISASTER MONITORING SYSTEM")
    print("=" * 55)

    # Create multiprocessing context.
    ctx = mp.get_context("spawn")

    # --------------------------------------
    # Start daemon background process
    # --------------------------------------

    stop_event = ctx.Event()

    weather_monitor = ctx.Process(
        name="WeatherMonitor",
        target=background_weather_monitor,
        args=(stop_event,)
    )

    weather_monitor.daemon = True
    weather_monitor.start()

    # --------------------------------------
    # Shared multiprocessing resources
    # --------------------------------------

    sensor_queue = ctx.Queue()
    result_queue = ctx.Queue()

    processed_counter = ctx.Value("i", 0, lock=False)
    counter_lock = ctx.Lock()

    # --------------------------------------
    # Create and start sensor workers
    # --------------------------------------

    workers = []

    for i in range(NUM_WORKERS):

        worker = SensorWorker(
            sensor_queue,
            result_queue,
            processed_counter,
            counter_lock
        )

        worker.name = "SensorWorker-{}".format(i + 1)

        workers.append(worker)
        worker.start()

    # --------------------------------------
    # Start sensor producer process
    # --------------------------------------

    producer = SensorProducer(sensor_queue)
    producer.start()

    # --------------------------------------
    # Collect processed sensor readings
    # --------------------------------------

    processed_readings = []
    finished_workers = 0

    while finished_workers < NUM_WORKERS:

        result = result_queue.get()

        if result is None:

            finished_workers += 1

        else:

            processed_readings.append(result)

    producer.join()

    for worker in workers:
        worker.join()

    print(
        "\n[Main] Total sensor readings processed: {}"
        .format(processed_counter.value)
    )

    # --------------------------------------
    # Parallel flood risk analysis
    # USING PROCESS POOL
    # --------------------------------------

    print("\n[Main] Starting parallel flood risk analysis...")

    pool = ctx.Pool(processes=4)

    analyzed_readings = pool.map(
        calculate_flood_risk,
        processed_readings
    )

    pool.close()
    pool.join()

    # Display risk report.
    print("\n========== DISTRICT RISK REPORT ==========")

    for reading in analyzed_readings:

        print(
            "{} | Score: {} | Risk: {}"
            .format(
                reading["district"],
                reading["risk_score"],
                reading["risk_level"]
            )
        )

    # --------------------------------------
    # Send critical alerts through PIPE
    # --------------------------------------

    critical_alerts = [
        reading
        for reading in analyzed_readings
        if reading["risk_level"] == "CRITICAL"
    ]

    parent_connection, child_connection = ctx.Pipe()

    dispatcher = ctx.Process(
        name="EmergencyDispatcher",
        target=emergency_dispatcher,
        args=(child_connection,)
    )

    dispatcher.start()

    # Parent no longer needs the child's endpoint.
    child_connection.close()

    for alert in critical_alerts:
        parent_connection.send(alert)

    # Tell dispatcher that no more alerts are coming.
    parent_connection.send(None)

    received_alert_count = parent_connection.recv()

    parent_connection.close()

    dispatcher.join()

    print(
        "\n[Main] Dispatcher handled {} critical alerts."
        .format(received_alert_count)
    )

    # --------------------------------------
    # Deploy emergency teams
    # USING MULTIPROCESSING BARRIER
    # --------------------------------------

    if len(critical_alerts) >= 2:

        top_alerts = sorted(
            critical_alerts,
            key=lambda item: item["risk_score"],
            reverse=True
        )[:2]

        response_barrier = ctx.Barrier(2)
        output_lock = ctx.Lock()

        team_1 = ctx.Process(
            name="EmergencyTeam-1",
            target=response_team,
            args=(
                "EmergencyTeam-1",
                top_alerts[0]["district"],
                response_barrier,
                output_lock
            )
        )

        team_2 = ctx.Process(
            name="EmergencyTeam-2",
            target=response_team,
            args=(
                "EmergencyTeam-2",
                top_alerts[1]["district"],
                response_barrier,
                output_lock
            )
        )

        team_1.start()
        team_2.start()

        team_1.join()
        team_2.join()

    # --------------------------------------
    # Demonstrate named non-daemon process
    # --------------------------------------

    report_process = ctx.Process(
        name="CityReportProcess",
        target=generate_city_report
    )

    report_process.daemon = False

    report_process.start()
    report_process.join()

    # --------------------------------------
    # Demonstrate process termination
    # --------------------------------------

    faulty_process = ctx.Process(
        name="FaultySensorProcess",
        target=unresponsive_sensor
    )

    faulty_process.start()

    time.sleep(1)

    print(
        "\n[Main] Faulty sensor status before termination: {}"
        .format(faulty_process.is_alive())
    )

    faulty_process.terminate()
    faulty_process.join()

    print(
        "[Main] Faulty sensor status after termination: {}"
        .format(faulty_process.is_alive())
    )

    print(
        "[Main] Faulty sensor exit code: {}"
        .format(faulty_process.exitcode)
    )

    # --------------------------------------
    # Stop background daemon process
    # --------------------------------------

    stop_event.set()
    weather_monitor.join(timeout=3)

    # --------------------------------------
    # Final system report
    # --------------------------------------

    critical_count = len(critical_alerts)

    print("\n" + "=" * 55)
    print(" FINAL EMERGENCY RESPONSE REPORT")
    print("=" * 55)

    print("Total districts monitored:", len(analyzed_readings))
    print("Total readings processed:", processed_counter.value)
    print("Critical districts detected:", critical_count)
    print("Emergency alerts dispatched:", received_alert_count)

    print("Emergency response teams deployed: 2")

    print("\nSystem shutdown successfully.")
    print("=" * 55)


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":

    mp.freeze_support()

    main()
