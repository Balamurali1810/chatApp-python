import socket

# Create a socket object (IPv4, TCP)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to localhost on port 12345
server_socket.bind(('localhost', 56789))

# Allow only 1 client
server_socket.listen(1)
print("Server is waiting for a connection...")

# Accept client connection
client_socket, client_address = server_socket.accept()
print(f"Connected with {client_address}")

# Chat loop
while True:
    message = client_socket.recv(1024).decode()
    if message.lower() == 'bye':
        print("Client ended the chat.")
        break
    print(f"Client: {message}")
    reply = input("You: ")
    client_socket.send(reply.encode())
    if reply.lower() == 'bye':
        print("You ended the chat.")
        break

client_socket.close()
server_socket.close()
