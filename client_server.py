import socket
import threading
import time
import random

# DDBoat 17 (Server)
def handle_client(conn, addr):
    print("Connection established with {}".format(addr))
    try:
        while True:
            # Simulated GPS coordinates
            latitude = round(random.uniform(-90, 90), 6)
            longitude = round(random.uniform(-180, 180), 6)
            gps_position = "{},{}".format(latitude, longitude)
            
            conn.sendall(gps_position.encode())
            print("Sent GPS Position to {}: {}".format(addr, gps_position))
            
            time.sleep(2)  # Simulate position update interval
    except Exception as e:
        print("Server error with {}: {}".format(addr, e))
    finally:
        conn.close()

def robot1_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('0.0.0.0', 5000))  # Listen on all available interfaces
    server_socket.listen(15)  # Allow up to 15 clients
    print("DDBoat 17 (Server) is waiting for connections...")
    
    while True:
        conn, addr = server_socket.accept()
        client_thread = threading.Thread(target=handle_client, args=(conn, addr))
        client_thread.start()

# Robot 2 (Client)
def robot2_client(server_ip):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((server_ip, 5000))
    print("Connected to DDBoat 17 (Server)")
    
    try:
        while True:
            data = client_socket.recv(1024).decode()
            if not data:
                break
            print("Received GPS Position from DDBoat 17: {}".format(data))
            time.sleep(2)
    except Exception as e:
        print("Client error: {}".format(e))
    finally:
        client_socket.close()

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "client":
        robot2_client("172.20.25.217")  # Change IP if running on different machines
    else:
        robot1_server()

