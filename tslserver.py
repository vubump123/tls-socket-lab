import socket
import ssl

HOST = "127.0.0.1"
PORT = 12347

# Create TLS context for the server
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain("server.crt", "server.key")

# Create normal TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"TLS server is listening on {HOST}:{PORT}")

# Accept a client connection
connection, address = server_socket.accept()
print("Client connected:", address)

# Wrap the connection with TLS
tls_conn = context.wrap_socket(connection, server_side=True)

while True:
    data = tls_conn.recv(1024)
    if not data:
        break
    print("Received from client:", data.decode())
    tls_conn.sendall(data)  # echo back

tls_conn.close()
server_socket.close()
print("Server closed.")
