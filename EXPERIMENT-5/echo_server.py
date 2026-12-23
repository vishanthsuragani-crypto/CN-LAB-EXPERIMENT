import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

host = '127.0.0.1'
port = 50000

server.bind((host, port))
server.listen(1)

print("Echo Server is waiting for connection...")

conn, addr = server.accept()
print("Connected by:", addr)

while True:
    data = conn.recv(1024)

    if not data:
        break

    message = data.decode()
    print("Client:", message)

    conn.sendall(data)

    if message.lower() == "exit":
        break

conn.close()
server.close()

print("Server closed.")