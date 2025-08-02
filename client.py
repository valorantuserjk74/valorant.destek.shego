import socket

HOST = '0.0.0.0'
PORT = 4444

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print(f"[+] Dinleniyor {HOST}:{PORT}")
client, addr = server.accept()
print(f"[+] Bağlantı alındı: {addr}")

while True:
    command = input("Komut > ")
    client.send(command.encode())
    if command.lower() == "exit":
        break
    output = client.recv(4096).decode()
    print(output)

client.close()
server.close()
