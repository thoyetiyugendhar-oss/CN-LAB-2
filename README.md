COMPUTER NETWORKS LAB
Practical: DNS-Based Client-Server Application Using Python Socket Programming
1. Aim

To develop a DNS-based client-server application using Python socket programming that accepts domain name queries from clients, resolves the domain names into corresponding IP addresses, and sends the resolved IP addresses back to the clients.

2. Learning Objectives

After completing this experiment, students will be able to:

Understand the working principle of the Domain Name System (DNS).
Understand client-server communication using socket programming.
Create a TCP server and client application using Python.
Accept domain name queries from clients.
Resolve domain names into IP addresses using Python.
Send and receive messages between client and server.
Handle invalid domain names and connection errors.
3. Requirements
Category	Requirements
Hardware	Desktop computer or laptop
Operating System	Windows 10/11, Linux or macOS
Programming Language	Python 3
IDE / Editor	VS Code, IDLE or PyCharm
Libraries	Socket (built-in Python module)
Network	Internet connection for external domain resolution
4. Introduction to DNS

The Domain Name System (DNS) is a naming system that translates human-readable domain names into IP addresses. Computers communicate over networks using IP addresses, but remembering numerical IP addresses for every website is difficult. DNS makes communication easier by allowing users to access websites using domain names.

For example, when a user enters www.google.com in a browser, DNS helps identify the IP address associated with that domain.

Examples:

Domain Name	Resolved IP Address
google.com	Depends on DNS response
example.com	Depends on DNS response
python.org	Depends on DNS response

Note: IP addresses can change or differ depending on the DNS server, network and location.

5. Working Principle

In this experiment, two Python programs are developed:

DNS Server: Accepts domain name queries from clients, performs domain name resolution and sends the result back.
DNS Client: Accepts a domain name from the user, sends it to the server and displays the returned IP address.

The application uses TCP socket communication.

Architecture:

DNS Client → TCP Socket Communication → DNS Server → DNS Resolution → IP Address Response

Steps Involved:

The DNS server starts and listens for incoming client connections.
The client enters a domain name.
The client sends the domain name to the server using a TCP socket.
The server receives the domain name.
The server uses Python's socket.gethostbyname() function to resolve the domain name.
The server sends the resolved IP address to the client.
The client receives and displays the IP address.
If the domain cannot be resolved, the server sends an error message.
6. Python Implementation

Two separate Python files are created:

dns_server.py – Receives domain queries and resolves IP addresses.
dns_client.py – Sends domain queries and displays server responses.
Server-Side Python Code

Filename: dns_server.py

python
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

Client-Side Python Code

Filename: dns_client.py

python
import socket

# Server configuration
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

7. Explanation of Server-Side Code

The server-side program is responsible for accepting domain name queries from clients, resolving the domain names into their corresponding IP addresses, and sending the results back to the clients.

Function / Statement	Purpose
import socket	Imports the socket module for network communication.
socket.socket()	Creates a new network socket.
socket.AF_INET	Specifies IPv4 addressing.
socket.SOCK_STREAM	Creates a TCP socket.
bind()	Assigns an IP address and port number to the server.
listen(5)	Allows the server to listen for incoming client connections.
accept()	Accepts an incoming client connection.
recv(1024)	Receives data sent by the client.
decode()	Converts received bytes into a readable string.
strip()	Removes unnecessary leading and trailing whitespace.
socket.gethostbyname()	Resolves a domain name into an IPv4 address.
socket.gaierror	Handles errors occurring during domain name resolution.
sendall()	Sends the response back to the client.
close()	Closes the server socket and releases resources.

The server continuously waits for incoming client connections. Whenever a client sends a domain name, the server attempts to resolve it using Python's built-in DNS resolution function. If successful, the corresponding IP address is returned. Otherwise, an error message is sent to the client.

8. Explanation of Client-Side Code

The client-side program allows users to enter a domain name, sends the query to the DNS server, receives the response, and displays the resolved IP address.

Function / Statement	Purpose
socket.socket()	Creates a TCP socket for communication.
socket.AF_INET	Specifies IPv4 addressing.
socket.SOCK_STREAM	Specifies TCP communication.
connect()	Establishes a connection with the DNS server.
input()	Accepts the domain name from the user.
sendall()	Sends the entered domain name to the server.
recv(1024)	Receives the server response and displays the result.
9. Execution Procedure

Follow the steps below to execute the DNS-based client-server application:

Install Python 3 on the computer.
Open VS Code or any Python-supported IDE.
Create a project folder named DNS_Client_Server.
Create two Python files named dns_server.py and dns_client.py.
Copy the respective server-side and client-side code into these files.
Open two separate terminals in the project directory.
Run the DNS server using the command:
bash
python dns_server.py

After the server starts, run the client program in the second terminal:
bash
python dns_client.py

Enter a valid domain name such as google.com when prompted.
Observe the IP address returned by the server.
Repeat the process using an invalid domain name to test error handling.
10. Output / Screenshots

The following screenshots demonstrate the successful execution of the DNS-based client-server application.

Screenshot 1: DNS Server Running

The server starts successfully and waits for incoming client connections.

!DNS Server Running

Screenshot 2: Successful DNS Resolution

The client enters google.com and receives the corresponding IP address from the server.

!Successful DNS Resolution

Screenshot 3: Invalid Domain Handling

The server handles an invalid domain name and sends an appropriate error response to the client.

!Invalid Domain Handling

Screenshot 4: Client-Server Communication

The server and client terminals demonstrate successful communication using TCP sockets.

!Client-Server Communication

11. Advantages
Easy Domain Resolution: Converts human-readable domain names into IP addresses, making network communication easier.
Simple Communication: Allows clients and servers to communicate using socket programming.
Code Reusability: Python's built-in socket library makes network programming simple and convenient.
Error Handling: Handles invalid or unresolvable domain names and displays appropriate error messages.
Lightweight Application: Requires no external Python libraries for basic functionality.
Real-Time Resolution: Resolves domain names using the computer's configured DNS resolver.
Easy to Understand: Demonstrates the basic working of DNS and client-server communication.
12. Limitations
The application resolves only IPv4 addresses using socket.gethostbyname().
It depends on the availability of the configured DNS resolver and network connectivity for external domain resolution.
The server handles one client connection at a time.
The application does not maintain a local DNS cache.
It does not support advanced DNS record types such as MX, TXT, and CNAME.
The communication is not encrypted.
The server is configured to run on the local machine using the loopback address 127.0.0.1.
13. Applications of DNS
Website Access: DNS helps users access websites using domain names instead of numerical IP addresses.
Email Services: DNS uses mail exchange records (MX) to identify mail servers.
Network Communication: Helps devices and applications locate servers using domain names.
Cloud Services: DNS helps users connect to cloud-based applications and services.
Load Distribution: DNS can return different IP addresses to distribute requests across multiple servers.
Domain Management: Helps organizations manage domain names and associated network services.
14. Result / Conclusion

Thus, the DNS-based client-server application was successfully developed and executed using Python socket programming.

The application accepts domain name queries from clients, resolves them into corresponding IPv4 addresses using Python's socket.gethostbyname() function, and sends the results back to the clients through TCP socket communication.

The experiment helped in understanding the working principle of DNS, client-server architecture, TCP communication, domain name resolution, and error handling in network applications.