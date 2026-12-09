import cv2
import sys
import math
ARUCO_SOZLUGU = cv2.aruco.DICT_4X4_250
if len(sys.argv) < 2 :
    sys.exit("Dosya adi yok")
RESIM_DOSYASI = sys.argv[1]
SONUC_DOSYASI = f"sonuc_test_{RESIM_DOSYASI}"
def nokta_mesafesi(nokta_1, nokta_2):
    dx = nokta_1[0] - nokta_2[0]
    dy = nokta_1[1] - nokta_2[1]
    return math.sqrt((dx * dx) + (dy * dy))
sozluk = cv2.aruco.getPredefinedDictionary(ARUCO_SOZLUGU)

renkli_resim = cv2.imread(RESIM_DOSYASI)
resim_ac = cv2.cvtColor(renkli_resim, cv2.COLOR_BGR2GRAY)
dedektor = cv2.aruco.ArucoDetector(sozluk, cv2.aruco.DetectorParameters())
koseler, idler, reddedilenler = dedektor.detectMarkers(resim_ac)
if idler is None :
    print("Isaret bulunamadi")
else:
    for i in range(len(idler)):
        aruco_id = idler[i]
        kose = koseler[i][0]
        merkez = kose.mean(axis=0)
        ilk_aralik = nokta_mesafesi(kose[0], kose[1])
        ikinci_aralik = nokta_mesafesi(kose[1], kose[2])
        ucuncu_aralik = nokta_mesafesi(kose[2], kose[3])
        dorduncu_aralik = nokta_mesafesi(kose[3], kose[0])
        kenar = (ilk_aralik + ikinci_aralik + ucuncu_aralik + dorduncu_aralik) / 4
        print(f"Isaret {aruco_id} bulundu, merkez: ({merkez[0]:.1f}, {merkez[1]:.1f}), kenar: {kenar:.1f} piksel")
    cv2.aruco.drawDetectedMarkers(renkli_resim, koseler, idler)
    cv2.imwrite(SONUC_DOSYASI, renkli_resim)
    