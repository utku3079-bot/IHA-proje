import cv2
import sys
ARUCO_SOZLUGU = cv2.aruco.DICT_4X4_250
KAMERA_NUMARASI = 0
CIKIS_TUSU = "q"
print(f"Kamera: {KAMERA_NUMARASI}")     
kamera = cv2.VideoCapture(KAMERA_NUMARASI)
if not kamera.isOpened():
    sys.exit("Kamera acilmadi")
sozluk = cv2.aruco.getPredefinedDictionary(ARUCO_SOZLUGU)
dedektor = cv2.aruco.ArucoDetector(sozluk, cv2.aruco.DetectorParameters())
while True:
    basarili, kare = kamera.read()
    if not basarili:
        print("Kare alinamadi")
        break
    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
    koseler, idler, reddedilenler = dedektor.detectMarkers(gri)
    if idler is not None:
        cv2.aruco.drawDetectedMarkers(kare, koseler, idler)
    cv2.imshow("ARGUS kamera", kare)
    tus = cv2.waitKey(1)
    if tus == ord(CIKIS_TUSU):
        break
kamera.release()
cv2.destroyAllWindows()