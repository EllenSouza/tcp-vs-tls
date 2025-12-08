import argparse
import os
import uuid
import ssl
import socket

HOST = '127.0.0.1'
TCP_PORT = 8080
TLS_PORT = 8081


def get_content():
    """
        Função para criar um pacote POST HTTP para o envio do arquivo
        Retorno: Uma tupla com a primeira posição sendo os cabeçalhos e a segunda o binário do arquivo
    """

    # Lê o conteúdo do arquivo
    with open("message.txt", "rb") as f:
        file_content = f.read()

    # Usa um boundary aleatório
    boundary = uuid.uuid4().hex

    # Monta o corpo multipart/form-data
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{os.path.basename("message.txt")}"\r\n'
        "Content-Type: text/plain\r\n\r\n"
    ).encode() + file_content + f"\r\n--{boundary}--\r\n".encode()

    # Cabeçalhos
    headers = (
        f"POST / HTTP/1.1\r\n"
        f"Host: {HOST}\r\n"
        "Connection: close\r\n"
        f"Content-Type: multipart/form-data; boundary={boundary}\r\n"
        f"Content-Length: {len(body)}\r\n"
        "\r\n"
    )

    return (headers, body)


def send_request(tls = False):
    """
    Função para realizar a chamada HTTP do cliente ao servidor.
    
    :param tls: Dita se a conexão será TCP ou TLS.
    """

    headers, body = get_content()

    if tls:  # Estabelece conexão com o servidor via TLS
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        with socket.create_connection((HOST, TLS_PORT)) as sock:
            with context.wrap_socket(sock, server_hostname=HOST) as ssock:
                ssock.sendall(headers.encode() + body)
                data = ssock.recv(1024)
                print(f"Received {data!r}")
    else:  # Estabelece conexão com o servidor comum
        with socket.create_connection((HOST, TCP_PORT)) as sock:
            sock.sendall(headers.encode() + body)
            data = sock.recv(1024)

        print(f"Received {data!r}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--tls", action="store_true", help="Conexão com TLS/SSL")
    args = args = parser.parse_args()
    send_request(args.tls)