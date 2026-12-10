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
def karar_ver(okunanlar, beklenen_id):
    if okunanlar is None:
        return None
    if beklenen_id in okunanlar:
        return "bulundu"
    elif len(okunanlar) == 0:
        return "bulunamadi"
    else: 
        return "yanlis_yerde"
if __name__ == "__main__":
    print(karar_ver(None, 102))         # None
    print(karar_ver([102], 102))        # bulundu
    print(karar_ver([101], 102))        # yanlis_yerde
    print(karar_ver([], 102))           # bulunamadi
    print(karar_ver([101, 102], 102))   # bulundu
    print(isaretleri_oku("foto101.jpeg"))
    print(isaretleri_oku("kapatma.jpeg"))
    print(isaretleri_oku("olmayan_dosya.jpeg"))