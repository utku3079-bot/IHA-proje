import cv2
KUTU_DOSYASI = "kutular.csv"
ARUCO_SOZLUGU = cv2.aruco.DICT_4X4_250
ISARET_BOYUTU = 400
kutular = []
with open(KUTU_DOSYASI, "r") as dosya:
    dosya.readline()
    for satir in dosya:
        parcalar = satir.strip().split(",")
        kutu = {"kutu": parcalar[0], "konum_adi": parcalar[1], "enlem": float(parcalar[2]), "boylam": float(parcalar[3]), "aruco_id": int(parcalar[4])}
        kutular.append(kutu)

sozluk = cv2.aruco.getPredefinedDictionary(ARUCO_SOZLUGU)
for i in range(len(kutular)):
    aruco_id = kutular[i]["aruco_id"]
    resim = cv2.aruco.generateImageMarker(sozluk, aruco_id, ISARET_BOYUTU)
    dosya_adi = f"aruco_{aruco_id}.png"
    cv2.imwrite(dosya_adi, resim)
    print(f"aruco_{aruco_id}.png olusturuldu")