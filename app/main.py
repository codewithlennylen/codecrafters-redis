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
        client_data = connection.recv(1024).decode()
        print(f'\nclient_data: {client_data}')

        while client_data:

            parsed_message = parse_RESP(client_data)
            # response = echo_response(parsed_message)
            # pong = ping_response(parsed_message)

            response = action_parser(parsed_message)

            connection.sendall(response)
            # connection.sendall(pong)


            

            client_data =  str(connection.recv(1024))
            print(f'\nrefreshed client_data: {client_data}')

def parse_RESP(message: str) -> list[str]:
    """Parses a RESP Array and returns the elements within the RESP Array

    Args:
        message (str): RESP Array containing bulk strings

    Returns:
        list[str]: List containing human-readable items
    """


    # RESP Array -> https://redis.io/docs/latest/develop/reference/protocol-spec/#arrays
    # *<number-of-elements>\r\n<element-1>...<element-n>
    # hello world
    # *2\r\n$5\r\nhello\r\n$5\r\nworld\r\n

    # Bulk Strings -> https://redis.io/docs/latest/develop/reference/protocol-spec/#bulk-strings
    # $<length>\r\n<data>\r\n
    # $5\r\nhello\r\n

    RESP_elements = []

    message_elements = message.split('\r\n')
    # print(message)
    # print(message_elements)

    for i in message_elements:

        # Filter out RESP characters and empty strings
        if ("*" in i or '$' in i) or not i:
            continue
        RESP_elements.append(i)


    print(RESP_elements)
    return RESP_elements


def encode_RESP(message: str):
    # b'+PONG\r\n'

    # Bulk Strings -> https://redis.io/docs/latest/develop/reference/protocol-spec/#bulk-strings
    # $<length>\r\n<data>\r\n
    # $5\r\nhello\r\n

    length = len(message)

    bulk_string = f'${length}\r\n{message}\r\n'.encode()

    print('Bulk_String:')
    print(repr(bulk_string))
    return bulk_string


def action_parser(parsed_message: list[str]):

    # Created as a future need

    # dirty implementation meant to serve as a placeholder for now
    for message in parsed_message:
        if 'ECHO' in message:
            print('ECHO found in parsed message')
            return echo_response(parsed_message)
        if 'PING' in message:
            print('PING found in parsed message')
            return ping_response(parsed_message)




def echo_response(parsed_message: list[str]):
    print(f'echo response: {parsed_message}')
    for message in parsed_message:
        if message.lower() == 'echo':
            continue

        print(message)

        encoded_message = encode_RESP(message)

        return encoded_message
        


def ping_response(parsed_message: list[str]):
    print(f'ping response: {parsed_message}')
    for command in parsed_message:
        print(f'command: {command}')

        if "PING" in str(command):
            print(b'+PONG\r\n')
            return b'+PONG\r\n'


if __name__ == "__main__":
    main()
    # message = '*2\r\n$5\r\nECHO\r\n$5\r\nraspberry\r\n'
    # message = '"*1\r\n$4\r\nPING\r\n"'

    # parsed_message = parse_RESP(message)

    # # echo_response(parsed_message)
    # # ping_response(parsed_message)
    # action_parser(parsed_message)

