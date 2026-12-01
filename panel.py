import json
import socket
import time
GOREV_IRTIFASI = 20
GOREV_PORTU = 15001
PANEL_PORTU = 15000
KUTU_DOSYASI = "kutular.csv"
kutular = []
with open(KUTU_DOSYASI, "r") as dosya:
    dosya.readline()
    for satir in dosya:
        parcalar = satir.strip().split(",")
        kutu = {"kutu": parcalar[0], "konum_adi": parcalar[1], "enlem": float(parcalar[2]), "boylam": float(parcalar[3]), "aruco_id": int(parcalar[4])}
        kutular.append(kutu)
for i in range(len(kutular)):
    
    print(f"{i + 1}) {kutular[i]["kutu"]} {kutular[i]["konum_adi"]}")
while True:
    try:
        secim = int(input("Kutu numarasi: "))
        if 1 <= secim <= len(kutular):
            break
        else: 
            print(f"lutfen 1 ile {len(kutular)} araligindan (ikisi de dahil) bir sayi giriniz.")
            continue
        

    except ValueError:
        print("Gecersiz numara")
secilen = kutular[secim - 1]
gorev = {
    "surum" : 0, "tip"	: "gorev", "gorev_id"	: f"G-{int(time.time())}", "zaman"	: time.time(), "kutu": secilen["kutu"], "konum_adi": secilen["konum_adi"], "enlem": secilen["enlem"], "boylam": secilen["boylam"], "aruco_id": secilen["aruco_id"], "irtifa" : GOREV_IRTIFASI,
}
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", PANEL_PORTU)) 
yazi = json.dumps(gorev)
s.sendto(yazi.encode(), ("127.0.0.1", GOREV_PORTU))      
print(f"Gorev gonderildi : {secilen["kutu"]}, {secilen["konum_adi"]}")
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