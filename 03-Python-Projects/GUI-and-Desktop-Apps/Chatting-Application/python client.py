import socket
import threading

# Function to receive messages from server
def receive_messages(client_socket):
    try:
        while True:
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            print(message)
    except:
        print("Disconnected from server")

# Function to start the client
def start_client():
    # Server configuration
    host = input("Enter server IP address: ")
    port = 55555

    # Connect to server
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect((host, port))
    except Exception as e:
        print("Failed to connect to server:", e)
        return

    # Start a thread to receive messages from server
    receive_thread = threading.Thread(target=receive_messages, args=(client_socket,))
    receive_thread.start()

    # Send messages to server
    try:
        while True:
            message = input()
            client_socket.send(message.encode('utf-8'))
    except KeyboardInterrupt:
        print("Disconnected from server")
    finally:
        client_socket.close()

if __name__ == "__main__":
    start_client()
