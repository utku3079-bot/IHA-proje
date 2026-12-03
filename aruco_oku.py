import cv2
ARUCO_SOZLUGU = cv2.aruco.DICT_4X4_250
RESIM_DOSYASI = "foto101.jpeg"
sozluk = cv2.aruco.getPredefinedDictionary(ARUCO_SOZLUGU)

resim_ac = cv2.imread(RESIM_DOSYASI, cv2.IMREAD_GRAYSCALE)
dedektor = cv2.aruco.ArucoDetector(sozluk, cv2.aruco.DetectorParameters())
koseler, idler, reddedilenler = dedektor.detectMarkers(resim_ac)
if idler is None :
    print("Isaret bulunamadi")
else:
    aruco_id = idler[0]
    kose = koseler[0][0]
    merkez = kose.mean(axis=0)
    print(f"Isaret {aruco_id} bulundu, merkez: ({merkez[0]:.1f}, {merkez[1]:.1f})")
