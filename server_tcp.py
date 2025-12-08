import socket

HOST = '127.0.0.1'
PORT = 8080

while True:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0) as sock:
            sock.bind((HOST, PORT))
            sock.listen(1)
            print("Server ready to receive")
            conn, addr = sock.accept()
            with conn:
                print(f"Connected by {addr}")
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    conn.sendall(data)
        
    except Exception as e:
        print(f"Erro: {e}")