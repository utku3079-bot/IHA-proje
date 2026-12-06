import cv2
ARUCO_SOZLUGU = cv2.aruco.DICT_4X4_250
def isaretleri_oku(resim_dosyasi):
    renkli_resim = cv2.imread(resim_dosyasi)
    if renkli_resim is None:
        return None
    sozluk = cv2.aruco.getPredefinedDictionary(ARUCO_SOZLUGU)
    gri = cv2.cvtColor(renkli_resim, cv2.COLOR_BGR2GRAY)
    dedektor = cv2.aruco.ArucoDetector(sozluk, cv2.aruco.DetectorParameters())
    koseler, idler, reddedilenler = dedektor.detectMarkers(gri)
    if idler is None:
        return []
    okunanlar = []
    for aruco_id in idler:
        okunanlar.append(int(aruco_id))
    return okunanlar
if __name__ == "__main__":
    print(isaretleri_oku("foto101.jpeg"))
    print(isaretleri_oku("kapatma.jpeg"))
    print(isaretleri_oku("olmayan_dosya.jpeg"))