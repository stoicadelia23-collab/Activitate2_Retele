import socket

SERVER_ADDR = ('127.0.0.1', 9999)
BUFFER_SIZE, TIMEOUT = 1024, 5

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.settimeout(TIMEOUT)
este_conectat = False

def trimite(comanda_str):
    try:
        client_socket.sendto(comanda_str.encode('utf-8'), SERVER_ADDR)
        date, _ = client_socket.recvfrom(BUFFER_SIZE)
        return date.decode('utf-8')
    except socket.timeout:
        return "EROARE: Timeout server."

print("CLIENT UDP - Gata de utilizare (CONNECT, DISCONNECT, PUBLISH, DELETE, LIST, EXIT)")

while True:
    try:
        intrare = input(">> ").strip()
    except (KeyboardInterrupt, EOFError):
        break
    if not intrare: continue

    parti = intrare.split(' ', 1)
    cmd = parti[0].upper()
    arg = parti[1] if len(parti) > 1 else ''

    if cmd == 'EXIT': break

    if cmd in ['PUBLISH', 'DELETE', 'LIST']:
        if not este_conectat:
            print("EROARE LOCALĂ: Trebuie sa fii conectat intai!")
            continue
        if cmd == 'PUBLISH' and not arg:
            print("EROARE LOCALĂ: PUBLISH necesita un mesaj.")
            continue
        if cmd == 'DELETE' and not arg.isdigit():
            print("EROARE LOCALĂ: DELETE necesita un ID numeric.")
            continue

    raspuns = trimite(intrare)
    print(raspuns)

    if cmd == 'CONNECT' and raspuns.startswith("OK"): este_conectat = True
    if cmd == 'DISCONNECT' and raspuns.startswith("OK"): este_conectat = False

client_socket.close()