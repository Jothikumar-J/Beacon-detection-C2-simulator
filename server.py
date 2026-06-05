import socket

def start_server():
    # Define the address and port to listen on
    server_address = ('127.0.0.1', 4444)
    
    # Create a TCP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # Bind the socket to the address and port
        s.bind(server_address)
        # Start listening for incoming connections
        s.listen()
        print(f"Server is listening on {server_address[0]}:{server_address[1]}...")
        
        while True:
            # Accept a new connection
            conn, addr = s.accept()
            with conn:
                print(f"Connected by {addr}")
                data = conn.recv(1024)
                if data:
                    print(f"Received beacon message: {data.decode()}")

if __name__ == "__main__":
    start_server()
