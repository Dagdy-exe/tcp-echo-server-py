import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect(("127.0.0.1", 64532))
    while True:
        data = input(">")
        if data in ("quit", "exit", ""):
            break
        byte_str = data.encode("utf-8")
        client.sendall(byte_str)
        reply = client.recv(1024)
        text = reply.decode("utf-8")
        print("text: ")
        print(text)
