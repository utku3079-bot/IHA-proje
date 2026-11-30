import json
import socket
GOREV_PORTU = 15001
PANEL_PORTU = 15000
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", PANEL_PORTU))  
ornek_kutu = {"surum": 0, "tip": "gorev", "gorev_id": "G-0002", "zaman": 1764331200.0,
 "kutu": "P-102", "konum_adi": "A-3", "enlem": -35.3632627, "boylam": 149.1657879,
 "aruco_id": 102, "irtifa": 20}
yazi = json.dumps(ornek_kutu)
s.sendto(yazi.encode(), ("127.0.0.1", GOREV_PORTU))                      
while True:
    veri, adres = s.recvfrom(1024)                         
    bilgi_acildi = veri.decode()
    cevap = json.loads(veri)
    if cevap["tip"] == "hata":
        print(f"HATA: {cevap["neden"], cevap["eylem"]}")
        break
    else:
        print(f" Asama : {cevap["asama"]}, irtifa: {cevap["irtifa"]}, kalan mesafe: {cevap["hedefe_mesafe"]:.1f}")
    if cevap["asama"] == "tamamlandi":
        break
    