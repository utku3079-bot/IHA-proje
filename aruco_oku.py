import cv2
import sys
ARUCO_SOZLUGU = cv2.aruco.DICT_4X4_250
if len(sys.argv) < 2 :
    sys.exit("Dosya adi yok")
RESIM_DOSYASI = sys.argv[1]
SONUC_DOSYASI = f"sonuc_test_{RESIM_DOSYASI}"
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
    