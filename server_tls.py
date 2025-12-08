import socket
import ssl

HOST = '127.0.0.1'
PORT = 8081

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain('cert.pem', 'key.pem')

while True:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0) as sock:
            sock.bind((HOST, PORT))
            sock.listen(1)
            print("Server ready to receive")
            with context.wrap_socket(sock, server_side=True) as ssock:
                conn, addr = ssock.accept()
                print(f"Connected by {addr}")
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    conn.sendall(data)
    except Exception as e:
        print(f"Erro: {e}")

