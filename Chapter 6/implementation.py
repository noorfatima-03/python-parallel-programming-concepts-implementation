import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 50007


def emergency_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)

        print("[Emergency Server] Waiting for a department...")
        connection, address = server.accept()

        with connection:
            print(f"[Emergency Server] Connected by {address}")

            data = connection.recv(4096).decode("utf-8")
            print(f"[Emergency Server] Received report: {data}")

            response = (
                "Emergency Control Centre received your report at "
                + datetime.now().strftime("%H:%M:%S")
            )
            connection.sendall(response.encode("utf-8"))


def emergency_client():
    message = (
        "CRITICAL ALERT | Harbor District | "
        "Heavy rainfall and rising water level"
    )

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        print("[Weather Department] Sending emergency report...")
        client.sendall(message.encode("utf-8"))

        response = client.recv(4096).decode("utf-8")
        print(f"[Weather Department] Server response: {response}")


if __name__ == "__main__":
    server_thread = threading.Thread(target=emergency_server)
    server_thread.start()

    # Give the server time to start listening.
    import time
    time.sleep(0.5)

    emergency_client()
    server_thread.join()

    print("\nSocket communication completed successfully.")
