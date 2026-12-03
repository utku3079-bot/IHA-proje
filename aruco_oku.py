import cv2
ARUCO_SOZLUGU = cv2.aruco.DICT_4X4_250
RESIM_DOSYASI = "foto101.jpeg"
SONUC_DOSYASI = "sonuc_101.jpg"
sozluk = cv2.aruco.getPredefinedDictionary(ARUCO_SOZLUGU)

renkli_resim = cv2.imread(RESIM_DOSYASI)
resim_ac = cv2.cvtColor(renkli_resim, cv2.COLOR_BGR2GRAY)
dedektor = cv2.aruco.ArucoDetector(sozluk, cv2.aruco.DetectorParameters())
koseler, idler, reddedilenler = dedektor.detectMarkers(resim_ac)
if idler is None :
    print("Isaret bulunamadi")
else:
    aruco_id = idler[0]
    kose = koseler[0][0]
    merkez = kose.mean(axis=0)
    print(f"Isaret {aruco_id} bulundu, merkez: ({merkez[0]:.1f}, {merkez[1]:.1f})")
    cv2.aruco.drawDetectedMarkers(renkli_resim, koseler, idler)
    cv2.imwrite(SONUC_DOSYASI, renkli_resim)
    print(f"Sonuc resmi kaydedildi: {SONUC_DOSYASI}")
