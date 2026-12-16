import socket
import threading


def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!")

    # Uncomment the code below to pass the first stage
    #
    server_socket = socket.create_server(("localhost", 6379), reuse_port=True)

    while True:
        # socket_object, client address & port
        connection, _ = server_socket.accept() # wait for client

        threading.Thread(target=handle_connection, args=[connection], daemon=True).start()



def handle_connection(connection):
    if connection:
        # connection.sendall(ping_response())
        client_data = str(connection.recv(1024))
        print(f'\nclient_data: {client_data}')

        while client_data:

            commands = client_data.split('\\n')
            print(f'commands: {commands}')
            for command in commands:
                print(f'command: {command}')

                if "PING" in str(command):
                    connection.sendall(ping_response())

            client_data =  str(connection.recv(1024))
            print(f'\nrefreshed client_data: {client_data}')


def ping_response():
    return b'+PONG\r\n'


if __name__ == "__main__":
    main()
