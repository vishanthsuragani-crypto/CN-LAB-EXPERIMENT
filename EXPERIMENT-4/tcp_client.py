import socket
import os
import struct

SERVER_HOST = "127.0.0.1"  # Use the server computer's IPv4 address for a LAN test
SERVER_PORT = 5001


def main() -> None:
    file_path = input("Enter the full path of the file to send: ").strip().strip('"')

    if not os.path.isfile(file_path):
        print("File not found.")
        raise SystemExit(1)

    filename = os.path.basename(file_path)
    name_bytes = filename.encode("utf-8")

    if len(name_bytes) > 65535:
        print("Filename is too long.")
        raise SystemExit(1)

    file_size = os.path.getsize(file_path)

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((SERVER_HOST, SERVER_PORT))
            print("Connected to TCP server.")

            # Send the filename length, filename and file size before the data.
            client.sendall(struct.pack("!H", len(name_bytes)))
            client.sendall(name_bytes)
            client.sendall(struct.pack("!Q", file_size))

            with open(file_path, "rb") as file:
                while True:
                    chunk = file.read(4096)
                    if not chunk:
                        break
                    client.sendall(chunk)

            response = client.recv(1024)
            if not response:
                raise ConnectionError("Server closed the connection without confirming.")
            print("Server:", response.decode("utf-8"))

        print("File transfer completed.")
    except ConnectionRefusedError:
        print("Error: TCP server is not running or cannot be reached.")
    except OSError as error:
        print("Network or file error:", error)


if __name__ == "__main__":
    main()
