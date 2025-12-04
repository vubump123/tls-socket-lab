import socket
import ssl

HOST = "127.0.0.1"
PORT = 12347

# Create TLS context for client
context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE   # allow self-signed cert for testing

# Connect using normal TCP first
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

# Wrap socket with TLS
tls_socket = context.wrap_socket(client_socket, server_hostname=HOST)

print("Connected to the TLS server.")

while True:
    message = input("Enter message (type 'exit' to quit): ")
    if message.lower() == "exit":
        break
    
    tls_socket.sendall(message.encode())
    reply = tls_socket.recv(1024)
    print("Server replied:", reply.decode())

tls_socket.close()
print("Client closed.")
