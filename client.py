import socket

# Create a socket object
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect(('localhost', 56789))
print("Connected to the server.")

# Chat loop
while True:
    message = input("You: ")
    client_socket.send(message.encode())
    if message.lower() == 'bye':
        print("You ended the chat.")
        break
    reply = client_socket.recv(1024).decode()
    print(f"Server: {reply}")
    if reply.lower() == 'bye':
        print("Server ended the chat.")
        break

client_socket.close()
