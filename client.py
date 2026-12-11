import socket
HOST = "127.0.0.1"
PORT = 5000
try:
    # Create TCP socket
    client_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )
    # Connect to DNS server
    client_socket.connect((HOST, PORT))
    print("Connected to DNS Server")
    # Accept domain name from user
    domain_name = input("Enter Domain Name: ").strip()
    # Send domain name to server
    client_socket.sendall(domain_name.encode())
    # Receive response from server
    response = client_socket.recv(1024).decode()
    print("\nServer Response:")
    print(response)
    client_socket.close()
except ConnectionRefusedError:
    print("Error: DNS Server is not running.")
except OSError as error:
    print("Network Error:", error)
