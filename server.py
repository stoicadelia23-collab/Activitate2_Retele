import socket

HOST, PORT = '127.0.0.1', 9999
BUFFER_SIZE = 1024

clienti_conectati = {}
mesaje = {}  # {id: {"text": text, "autor": adresa}}
id_counter = 1

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))

print(f"SERVER UDP pornit pe {HOST}:{PORT}")

while True:
    try:
        date_brute, adresa_client = server_socket.recvfrom(BUFFER_SIZE)
        mesaj_primit = date_brute.decode('utf-8').strip()

        parti = mesaj_primit.split(' ', 1)
        comanda = parti[0].upper()
        arg = parti[1] if len(parti) > 1 else ''

        if comanda == 'CONNECT':
            if adresa_client in clienti_conectati:
                raspuns = "EROARE: Deja conectat."
            else:
                clienti_conectati[adresa_client] = True
                raspuns = f"OK: Conectat. Clienti activi: {len(clienti_conectati)}"

        elif comanda == 'DISCONNECT':
            if adresa_client in clienti_conectati:
                del clienti_conectati[adresa_client]
                raspuns = "OK: Deconectat."
            else:
                raspuns = "EROARE: Nu esti conectat."

        elif comanda in ['PUBLISH', 'DELETE', 'LIST']:
            if adresa_client not in clienti_conectati:
                raspuns = "EROARE: Trebuie sa fii conectat."
            
            elif comanda == 'PUBLISH':
                if not arg:
                    raspuns = "EROARE: Mesaj gol."
                else:
                    mesaje[id_counter] = {"text": arg, "autor": adresa_client}
                    raspuns = f"OK: Mesaj publicat cu ID={id_counter}"
                    id_counter += 1

            elif comanda == 'DELETE':
                if arg.isdigit():
                    mid = int(arg)
                    if mid in mesaje:
                        if mesaje[mid]["autor"] == adresa_client:
                            del mesaje[mid]
                            raspuns = f"OK: Mesaj {mid} sters."
                        else:
                            raspuns = "EROARE: Nu esti autorul."
                    else:
                        raspuns = "EROARE: ID inexistent."
                else:
                    raspuns = "EROARE: ID invalid."

            elif comanda == 'LIST':
                if not mesaje:
                    raspuns = "INFO: Niciun mesaj."
                else:
                    raspuns = "\n".join([f"[{k}] {v['text']}" for k, v in mesaje.items()])
        else:
            raspuns = "EROARE: Comanda necunoscuta."

        server_socket.sendto(raspuns.encode('utf-8'), adresa_client)
    except KeyboardInterrupt:
        break

server_socket.close()