import socket
# Server configuration
HOST = "127.0.0.1"
PORT = 5000
# Create TCP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
# Bind server to IP address and port
server_socket.bind((HOST, PORT))
# Listen for client connections
server_socket.listen(5)
print("DNS Server Started...")
print("Waiting for client connections...")
try:
    while True:
        # Accept client connection
        client_socket, client_address = server_socket.accept()
        print("\nConnected to:", client_address)
        with client_socket:
            # Receive domain name
            data = client_socket.recv(1024).decode().strip()
            print("Received Domain:", data)
            if not data:
                continue
            try:
                # Resolve domain name into IP address
                ip_address = socket.gethostbyname(data)
                # Prepare successful response
                response = f"SUCCESS: {ip_address}"
                print("Resolved IP Address:", ip_address)
            except socket.gaierror:
                # Handle invalid or unresolvable domain
                response = "ERROR: Domain name could not be resolved."
                print("Domain resolution failed.")
            # Send response to client
            client_socket.sendall(response.encode())
except KeyboardInterrupt:
    print("\nDNS Server Stopped.")
finally:
    server_socket.close()
