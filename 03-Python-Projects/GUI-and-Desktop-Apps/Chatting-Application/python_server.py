import socket
import threading
#9090
# Function to handle client connections
def handle_client(client_socket, address, clients):
    try:
        while True:
            # Receive message from client
            message = client_socket.recv(1024).decode('utf-8')
            if not message: 
                break
            # Broadcast message to all other clients
            for c in clients:
                if c != client_socket:
                    c.send(message.encode('utf-8'))
    except:
        # Remove client from list and close socket
        clients.remove(client_socket)
        client_socket.close()

# Function to start the server
def start_server():
    # Server configuration
    host = '0.0.0.0'  # Listen on all available network interfaces
    port = 55555

    # Create server socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(5)
    print("Server started, listening on port", port)

    clients = []

    try:
        while True:
            # Accept client connection
            client_socket, address = server_socket.accept()
            print("Client connected from:", address)
            clients.append(client_socket)

            # Start a new thread to handle client communication
            client_thread = threading.Thread(target=handle_client, args=(client_socket, address, clients))
            client_thread.start()
    except KeyboardInterrupt:
        print("Server stopped")
    finally:
        server_socket.close()

if __name__ == "__main__":
    start_server()
import socket
import threading

# Function to handle client connections
def handle_client(client_socket, address, clients):
    try:
        while True:
            # Receive message from client
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            # Broadcast message to all other clients
            for c in clients:
                if c != client_socket:
                    c.send(message.encode('utf-8'))
    except:
        # Remove client from list and close socket
        clients.remove(client_socket)
        client_socket.close()

# Function to start the server
def start_server():
    # Server configuration
    host = '0.0.0.0'  # Listen on all available network interfaces
    port = 55555

    # Create server socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(5)
    print("Server started, listening on port", port)

    clients = []

    try:
        while True:
            # Accept client connection
            client_socket, address = server_socket.accept()
            print("Client connected from:", address)
            clients.append(client_socket)

            # Start a new thread to handle client communication
            client_thread = threading.Thread(target=handle_client, args=(client_socket, address, clients))
            client_thread.start()
    except KeyboardInterrupt:
        print("Server stopped")
    finally:
        server_socket.close()

if __name__ == "__main__":
    start_server()
