import socket
import time

def start_beacon():
    server_address = ('127.0.0.1', 4444)
    
    while True:
        try:
            # Create a TCP socket
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect(server_address)
                s.sendall(b"HEARTBEAT\n") # The "check-in" message
            print("Beacon sent!")
        except ConnectionRefusedError:
            print("Server not active, but still beaconing...")
        
        # Wait for 10 seconds before the next check-in
        time.sleep(10)

start_beacon()
