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
secim = int(input("Kutu numarasi: "))
secilen = kutular[secim - 1]
print(secilen)
