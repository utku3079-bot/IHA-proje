import socket
import json
TIMEOUT_SURESI = 5
GOREV_PORTU = 15000
print(f"Dinlenen adres:  127.0.0.1: {GOREV_PORTU}")
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  
s.bind(("127.0.0.1", GOREV_PORTU))                          
veri, adres = s.recvfrom(1024)                         
bilgi_acildi = veri.decode()
gorev = json.loads(veri)
print(f"gorev alindi: {gorev["kutu"], gorev["konum_adi"], gorev["gorev_id"]}")