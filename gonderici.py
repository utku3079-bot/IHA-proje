import json
import socket
GOREV_PORTU = 15001
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
ornek_kutu = {"surum": 0, "tip": "gorev", "gorev_id": "G-0002", "zaman": 1764331200.0,
 "kutu": "P-102", "konum_adi": "A-3", "enlem": -35.3632627, "boylam": 149.1657879,
 "aruco_id": 102, "irtifa": 20}
yazi = json.dumps(ornek_kutu)
s.sendto(yazi.encode(), ("127.0.0.1", GOREV_PORTU))