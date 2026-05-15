import random
import socket
import threading


def handle_client(client_socket, client_address, clients):
    client_name = client_socket.recv(1024).decode('utf-8')

    player_number = len(clients) + 1

    clients.append({
        "name": client_name,
        "socket": client_socket,
        "address": client_address,
        "player_number": player_number
    })

    print(f"Player {player_number}: {client_name} ({client_address}) connected.")


def send_message_to_clients(client, message_permission, text):
    message_to_send = (message_permission, text)
    client["socket"].send(str(message_to_send).encode('utf-8'))


def accept_clients(server_socket, num_clients, clients):
    print(f"Server is accepting {num_clients} clients...")

    while len(clients) < num_clients:
        client_socket, client_address = server_socket.accept()

        client_thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_address, clients)
        )

        client_thread.start()

        print(f"Client from {client_address} connected.")


def inp(lst):
    lst.append(input("Cast your vote:"))


def check_if_equal(a):
    tog = True

    for i in a:
        if i != 1:
            tog = False
            break

    return tog


def voting_phase(clients, spy_index):
    print("\nVoting Phase: Players will vote to eliminate a player.")

    votes = {client["player_number"]: 0 for client in clients}
    votes.update({len(clients) + 1: 0})

    print(votes)

    message = ""

    for i in clients:
        message += f"Enter {i['player_number']} to eliminate {i['name']}\n"

    message += f"Enter {len(clients)+1} to eliminate {name}"

    print(clients)
    print(message)

    for client in clients:
        send_message_to_clients(client, True, message)

    l = []

    handle_messages_thread = threading.Thread(target=inp, args=(l,))
    handle_messages_thread.start()

    s = 0

    while len(clients) > s:
        for client in clients:
            try:
                message = client['socket'].recv(1024).decode('utf-8')

                if message:
                    s += 1
                    votes[int(message)] += 1

                    print(f"Player {client['player_number']} ({client['name']}): {message}")

            except:
                continue

    while True:
        if not handle_messages_thread.is_alive():
            break

    try:
        if 0 < int(l[0]) <= len(clients) + 1:
            l = int(l[0])
        else:
            l = len(clients) + 1

    except:
        l = len(clients) + 1

    votes[l] += 1

    print(votes)

    if check_if_equal(votes.values()):
        print("No one gets eliminated")

        for client in clients:
            send_message_to_clients(client, 0, "No one gets eliminated")

    else:
        eliminated = max(votes, key=votes.get)

        if len(clients) < eliminated:
            print("You got eliminated")

            for client in clients:
                send_message_to_clients(client, 0, f"{name} got eliminated")

        else:
            print(f"{clients[eliminated - 1]['name']} was eliminated")

            for client in clients:
                send_message_to_clients(
                    client,
                    0,
                    f"{clients[eliminated - 1]['name']} was eliminated"
                )

    message = f"Roles were:\n{name} was {'spy' if len(clients)+1 == spy_index else 'player'}\n"

    for client in clients:
        message += f"{client['name']} was {client['role']}\n"

    input("Enter to reveal")

    for client in clients:
        send_message_to_clients(client, 0, message)

    print(message)

    if check_if_equal(votes.values()):
        message = f"{name} won" if spy_index == len(clients)+1 else f"{clients[spy_index-1]['name']} won"

        for client in clients:
            send_message_to_clients(client, 0, message)

        print(message)

    elif spy_index == eliminated:
        print("Spy lost")

        for client in clients:
            send_message_to_clients(client, 0, "spy lost")

    else:
        print("spy won")

        for client in clients:
            send_message_to_clients(client, 0, "spy won")


def start_game():
    global spy_index

    while True:
        num_clients = int(input("Enter the number of clients: "))

        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        server_socket.bind(("localhost", 12345))
        server_socket.listen(num_clients)

        print(f"Server is listening for {num_clients} clients...")

        clients = []

        accept_clients_thread = threading.Thread(
            target=accept_clients,
            args=(server_socket, num_clients, clients)
        )

        accept_clients_thread.start()

        while len(clients) < num_clients:
            pass

        print(f"{len(clients)} clients are connected!")

        for client in clients:
            send_message_to_clients(client, False, str(len(clients)))

        words_for_player = [
            'apple', 'orange', 'train', 'bus', 'river', 'ocean',
            'phone', 'laptop', 'forest', 'beach', 'desk', 'chair',
            'baseball', 'basketball', 'coffee', 'tea', 'egg', 'potato',
            'tiger', 'dog', 'paint', 'wine', 'shirt', 'blouse',
            'cat', 'dog', 'bed', 'sofa', 'knife', 'scissors',
            'sun', 'moon', 'pillow', 'clock'
        ]

        while True:
            spy_index = random.randint(1, len(clients) + 1)

            random.shuffle(words_for_player)

            word_spy, word_player = words_for_player[0:2]

            input("Enter to start")

            if spy_index != len(clients) + 1:
                for idx, client in enumerate(clients):

                    if idx + 1 == spy_index:
                        client["word"] = word_spy
                        client["role"] = "spy"

                    else:
                        client["word"] = word_player
                        client["role"] = "player"

                print(f"Your word is: {word_player}")

            else:
                for client in clients:
                    client["word"] = word_player
                    client["role"] = "player"

                print(f"Your word is: {word_spy}")

            for client in clients:
                send_message_to_clients(
                    client,
                    False,
                    f"Your word is: {client['word']}"
                )

            input("Press Enter to start voting...")

            voting_phase(clients, spy_index)


if __name__ == "__main__":
    name = "Host"
    spy_index = 0
    start_game()