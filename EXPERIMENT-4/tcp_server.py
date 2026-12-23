import socket
import os
import struct

HOST = "0.0.0.0"  # Listen on all network interfaces
PORT = 5001
SAVE_DIR = "received_files"

os.makedirs(SAVE_DIR, exist_ok=True)


def receive_exact(conn: socket.socket, size: int) -> bytes:
    """Receive exactly size bytes or raise an error if connection ends."""
    data = bytearray()
    while len(data) < size:
        chunk = conn.recv(min(4096, size - len(data)))
        if not chunk:
            raise ConnectionError("Client disconnected before transfer completed")
        data.extend(chunk)
    return bytes(data)


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"TCP File Server listening on {HOST}:{PORT}...")

        while True:
            conn, address = server.accept()
            print("Connected by:", address)

            try:
                with conn:
                    name_length = struct.unpack("!H", receive_exact(conn, 2))[0]
                    if name_length == 0:
                        raise ValueError("Invalid filename")

                    filename = receive_exact(conn, name_length).decode("utf-8")
                    filename = os.path.basename(filename)
                    if not filename or filename in {".", ".."}:
                        raise ValueError("Invalid filename")

                    file_size = struct.unpack("!Q", receive_exact(conn, 8))[0]
                    save_path = os.path.join(SAVE_DIR, filename)
                    remaining = file_size

                    with open(save_path, "wb") as file:
                        while remaining > 0:
                            chunk = conn.recv(min(4096, remaining))
                            if not chunk:
                                raise ConnectionError("Incomplete file received")
                            file.write(chunk)
                            remaining -= len(chunk)

                    print(f"Received {filename} ({file_size} bytes)")
                    conn.sendall(b"File received successfully")
            except (
                ConnectionError,
                OSError,
                UnicodeDecodeError,
                ValueError,
                struct.error,
            ) as error:
                print("Transfer error:", error)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nServer stopped.")
