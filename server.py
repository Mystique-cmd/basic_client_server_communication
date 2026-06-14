import socket
import threading
import time

HOST = "localhost"
PORT = 12345


def handle_client(client_sock: socket.socket, addr):
    try:
        print(f"[SERVER] Connected: {addr}")

        # Receive message from client
        data = client_sock.recv(1024)
        if not data:
            print(f"[SERVER] No data received from {addr}")
            return

        message = data.decode(errors="replace")
        print(f"[SERVER] Received from {addr}: {message}")

        # Activity 6: add delay before replying
        time.sleep(5)

        reply = f"Server reply received your message: {message}".encode()
        client_sock.sendall(reply)
        print(f"[SERVER] Replied to {addr}")
    except Exception as e:
        print(f"[SERVER] Error with client {addr}: {e}")
    finally:
        try:
            client_sock.close()
        except Exception:
            pass


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(20)

    print(f"[SERVER] Listening on {HOST}:{PORT}...")

    while True:
        client_sock, addr = server_socket.accept()
        t = threading.Thread(target=handle_client, args=(client_sock, addr), daemon=True)
        t.start()


if __name__ == "__main__":
    main()

