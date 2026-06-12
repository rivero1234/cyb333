import socket

HOST = "127.0.0.1"
PORT = 5000

def start_server():
    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind((HOST, PORT))
        server_socket.listen(1)

        print(f"Server is listening on {HOST}:{PORT}")

        conn, addr = server_socket.accept()
        print(f"Connected by {addr}")

        while True:
            data = conn.recv(1024).decode()

            if not data:
                break

            print(f"Client says: {data}")

            if data.lower() == "exit":
                conn.send("Goodbye. Connection closing.".encode())
                break

            response = f"Server received your message: {data}"
            conn.send(response.encode())

        conn.close()
        server_socket.close()
        print("Server shut down cleanly.")

    except socket.error as error:
        print(f"Socket error: {error}")

if __name__ == "__main__":
    start_server()
