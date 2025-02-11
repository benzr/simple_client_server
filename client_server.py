import socket
import time
import random

# Robot 1 (Server)
def robot1_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('0.0.0.0', 5000))  # Listen on all available interfaces
    server_socket.listen(1)
    print("Robot 1 (Server) is waiting for connections...")
    
    conn, addr = server_socket.accept()
    print("Connection established with" ,addr)
    
    try:
        while True:
            # Simulated GPS coordinates
            latitude = round(random.uniform(-90, 90), 6)
            longitude = round(random.uniform(-180, 180), 6)
            gps_position = "%.3f,%.3f" % (latitude, longitude)
            
            conn.sendall(gps_position.encode())
            print("Sent GPS Position:",gps_position)
            
            time.sleep(2)  # Simulate position update interval
    except Exception as e:
        print("Server error:",e)
    finally:
        conn.close()
        server_socket.close()

# Robot 2 (Client)
def robot2_client(server_ip):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((server_ip, 5000))
    print("Connected to Robot 1 (Server)")
    
    try:
        while True:
            data = client_socket.recv(1024).decode()
            if not data:
                break
            print("Received GPS Position from Robot 1:",data)
            time.sleep(2)
    except Exception as e:
        print("Client error:",e)
    finally:
        client_socket.close()

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "client":
        robot2_client("172.20.25.217")  # Change IP if running on different machines
    else:
        robot1_server()

