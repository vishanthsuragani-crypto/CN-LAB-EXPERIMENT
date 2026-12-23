import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = '127.0.0.1'
port = 50000

client.connect((host, port))

print("Connected to Echo Server")

while True:
    message = input("Enter message: ")

    client.sendall(message.encode())

    data = client.recv(1024)

    print("Echo from Server:", data.decode())

    if message.lower() == "exit":
        break

client.close()

print("Client disconnected.")