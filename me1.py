import socket

def client_game():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(("Localhost", 12345))

    client_name = input("Enter your name: ")
    client_socket.send(client_name.encode('utf-8'))

    round_no = 0

    message_permission, le = eval(client_socket.recv(1024).decode('utf-8'))
    le = int(le)

    print(le)

    while True:
        round_no += 1

        if round_no == 1:
            print("Waiting for the server to start the game...")
        else:
            print("Waiting for the next round to begin...")

        message_permission, message = eval(client_socket.recv(1024).decode('utf-8'))
        print(message)

        message_permission, message = eval(client_socket.recv(1024).decode('utf-8'))

        if message_permission:
            while True:
                try:
                    vote = int(input(message + "\n="))

                    if 0 < vote < le + 2:
                        break
                    else:
                        continue

                except:
                    continue

            client_socket.send(str(vote).encode('utf-8'))

        message_permission, message = eval(client_socket.recv(1024).decode('utf-8'))
        print(message)

        message_permission, message = eval(client_socket.recv(1024).decode('utf-8'))
        print(message)

        message_permission, message = eval(client_socket.recv(1024).decode('utf-8'))
        print(message)

if __name__ == "__main__":
    client_game()