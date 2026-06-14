import socket
import sys

HOST = "localhost"
PORT = 12345


def main():
    # Message can be provided as CLI arg; otherwise use default
    msg = " ".join(sys.argv[1:]).strip() if len(sys.argv) > 1 else "Hello from client"

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((HOST, PORT))
        print(f"[CLIENT] Connected to {HOST}:{PORT}")

        # Activity 3: send message to server
        client_socket.sendall(msg.encode())
        print(f"[CLIENT] Sent: {msg}")

        # Receive reply from server
        data = client_socket.recv(4096)
        if not data:
            print("[CLIENT] No reply received (connection closed).")
            return

        reply = data.decode(errors="replace")
        print(f"[CLIENT] Received reply: {reply}")

    except Exception as e:
        # Activity 5: when server is not running, print the exception message
        print(f"[CLIENT] Exception: {type(e).__name__}: {e}")
    finally:
        try:
            client_socket.close()
        except Exception:
            pass


if __name__ == "__main__":
    main()

