import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = '127.0.0.1'
port = 50001

server.bind((host, port))
server.listen(1)

print("Chat Server is waiting...")

conn, addr = server.accept()
print("Client connected:", addr)

while True:
    msg = conn.recv(1024).decode()

    if not msg:
        break

    print("Client:", msg)

    if msg.lower() == "exit":
        break

    reply = input("Server: ")

    conn.sendall(reply.encode())

    if reply.lower() == "exit":
        break

conn.close()
server.close()

print("Chat Server closed.")