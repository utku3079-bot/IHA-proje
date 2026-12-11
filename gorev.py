from pymavlink import mavutil
import sys
import time
import math
import socket
import json
from konum_hesap import mesafe
from aruco_karar import isaretleri_oku, karar_ver
gorev_tamamlandi = False
TYPE_MASK = 3576
TIMEOUT_SURESI = 5
GOREV_PORTU = 15001
PANEL_PORTU = 15000
VARIS_ESIGI = 0.5
DURUM_ARALIGI = 1
BEKLEME_SURESI = 3
GUIDED_MOD = 4 
INIS_SURE_SINIRI = 60
ARMED_BITI = mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED
LAND_MOD = 9
SITL_FOTOGRAF = "olmayan.jpeg"
BAGLANTI_ADRESI = "udpin:127.0.0.1:14552"
def durum_gonder(asama, konum):
    # ARAYUZ.md'deki "durum" mesajini panele gonderir.
    # konum: GLOBAL_POSITION_INT mesaji. Bilgiler buradan okunur.
    enlem = konum.lat / 10000000
    boylam = konum.lon / 10000000
    mesaj = {
        "surum": 0,
        "tip": "durum",
        "gorev_id": gorev["gorev_id"],
        "zaman": time.time(),
        "asama": asama,
        "enlem": enlem,
        "boylam": boylam,
        "irtifa": konum.relative_alt / 1000,
        "hedefe_mesafe": mesafe(enlem, boylam, hedef_enlem, hedef_boylam),
        "batarya_v": None,
    }
    yazi = json.dumps(mesaj)
    s.sendto(yazi.encode(), (adres[0], PANEL_PORTU))
def hata_gonder(neden, eylem):
    mesaj = {
        "surum": 0,
        "tip": "hata",
        "gorev_id": gorev["gorev_id"],
        "zaman": time.time(),
        "neden": neden,
        "eylem": eylem,
    }
    yazi = json.dumps(mesaj)
    s.sendto(yazi.encode(), (adres[0], PANEL_PORTU))
def sonuc_gonder(sonuc, okunanlar, konum):
    sonuc_mesaj = {
        "surum": 0,
        "tip": "sonuc",
        "sonuc": sonuc,
        "okunan_aruco_idler" : okunanlar,
        "gorev_id": gorev["gorev_id"],
        "zaman": time.time(),
        "enlem": konum.lat / 10000000,
        "boylam": konum.lon / 10000000,
        "foto": SITL_FOTOGRAF
    }
    yazi = json.dumps(sonuc_mesaj)
    s.sendto(yazi.encode(), (adres[0], PANEL_PORTU))
def mod_bekle(mod_numarasi):
     baslangic = time.time()
     while time.time() - baslangic < TIMEOUT_SURESI: 
            kalp_atisi = baglanti.recv_match(type="HEARTBEAT", blocking=True, timeout= TIMEOUT_SURESI)
            if kalp_atisi is None:
                sys.exit(f"{mod_numarasi} mesaji gelmedi")
            if kalp_atisi.custom_mode == mod_numarasi:
                 return True
     sys.exit("beklenen kod gelmedi")
def ack_bekle(komut):
    # Gonderilen komutun cevabini (COMMAND_ACK) bekler.
    # Kabul edilirse True dondurur; cevap gelmezse ya da reddedilirse programi durdurur.
    while True:
        cevap = baglanti.recv_match(type="COMMAND_ACK", blocking=True, timeout= TIMEOUT_SURESI)
        if cevap is None:
            sys.exit(f"Hata: {komut} komutunun cevabi {TIMEOUT_SURESI} saniye icinde gelmedi")
        if cevap.command == komut:
            if cevap.result == mavutil.mavlink.MAV_RESULT_ACCEPTED:
                print(f"{komut} komutu kabul edildi")
                return True
            else:
                sys.exit(f"Hata: {komut} komutu reddedildi (result={cevap.result})")


print(f"Baglanti adresi: {BAGLANTI_ADRESI}")
baglanti = mavutil.mavlink_connection(BAGLANTI_ADRESI)
kalp_atisi = baglanti.wait_heartbeat(timeout= TIMEOUT_SURESI)
if kalp_atisi is None:
    sys.exit("Kalp atisi alinmadi")
print("kalp atisi alindi")
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  
s.bind(("127.0.0.1", GOREV_PORTU))                          
veri, adres = s.recvfrom(1024)                         
bilgi_acildi = veri.decode()
gorev = json.loads(veri)
hedef_enlem = gorev["enlem"]
hedef_boylam = gorev["boylam"]
gorev_irtifa = gorev["irtifa"]
INIS_ESIGI = gorev_irtifa - 0.5
konum = baglanti.recv_match(type="GLOBAL_POSITION_INT", blocking=True, timeout= TIMEOUT_SURESI)
try:
    print(f"Gorev alindi: {gorev["kutu"], gorev["konum_adi"], gorev["gorev_id"]}")
    durum_gonder("gorev_alindi", konum)
    gorev_tamamlandi = False
    baglanti.set_mode("GUIDED")
    print(mod_bekle(4))
    print("mode GUIDED olarak degistirildi")

# Arm
    baglanti.mav.command_long_send(baglanti.target_system, baglanti.target_component, mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM, 0, 1, 0, 0, 0, 0, 0, 0)
    ack_bekle(mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM)

# Kalkis 
    baglanti.mav.command_long_send(baglanti.target_system, baglanti.target_component, mavutil.mavlink.MAV_CMD_NAV_TAKEOFF, 0, 0, 0, 0, 0, 0, 0, gorev_irtifa)
    ack_bekle(mavutil.mavlink.MAV_CMD_NAV_TAKEOFF)
    durum_gonder("kalkis", konum)
# INIS_ESIGI'ni gecince
    son_gonderim = 0
    while True:
        konum = baglanti.recv_match(type="GLOBAL_POSITION_INT", blocking=True, timeout= TIMEOUT_SURESI)
        if konum is None:
            sys.exit("Konum bilgisi alinamadi")
        irtifa = (konum.relative_alt)/1000
        print(irtifa)
        if time.time() - son_gonderim >= DURUM_ARALIGI:
            durum_gonder("kalkis", konum)
            son_gonderim = time.time()
        if irtifa > INIS_ESIGI:
            baglanti.mav.set_position_target_global_int_send(0, baglanti.target_system, baglanti.target_component, mavutil.mavlink.MAV_FRAME_GLOBAL_RELATIVE_ALT_INT, TYPE_MASK, int(hedef_enlem *10000000) , int(hedef_boylam * 10000000) , gorev_irtifa, 0, 0, 0,  0, 0, 0,  0, 0)
            durum_gonder("yolda", konum)
            break
    while True:
        konum = baglanti.recv_match(type="GLOBAL_POSITION_INT", blocking=True, timeout= TIMEOUT_SURESI)
        if konum is None:
            sys.exit("Konum bilgisi alinamadi")
        enlem_1 = konum.lat / 10000000
        boylam_1 = konum.lon / 10000000
        print(mesafe(enlem_1, boylam_1, hedef_enlem, hedef_boylam ))
        if time.time() - son_gonderim >= DURUM_ARALIGI:
            durum_gonder("yolda", konum)
            son_gonderim = time.time()
        if mesafe(enlem_1, boylam_1, hedef_enlem, hedef_boylam ) < VARIS_ESIGI:
            print("hedefe varildi")
            durum_gonder("hedefte", konum)
            time.sleep(BEKLEME_SURESI)
            okunanlar = isaretleri_oku(SITL_FOTOGRAF)
            sonuc = karar_ver(okunanlar, gorev["aruco_id"])
            if sonuc is None:
                hata_gonder("Fotograf alinamadi", "LAND")
            else:
                sonuc_gonder(sonuc, okunanlar, konum)
            baglanti.set_mode("LAND")
            mod_bekle(LAND_MOD)
            durum_gonder("inis", konum)
            inis_baslangic = time.time()
            while time.time() - inis_baslangic < INIS_SURE_SINIRI:
                gonderi = baglanti.recv_match(type = ["HEARTBEAT", "GLOBAL_POSITION_INT"], blocking = True, timeout = TIMEOUT_SURESI)
                if gonderi is None:
                    sys.exit("Hata: iniste konum/heartbeat gelmedi")
                if gonderi.get_type() == "HEARTBEAT":
                    motor_durumu = gonderi.base_mode
                    if (motor_durumu & ARMED_BITI) != ARMED_BITI:
                        durum_gonder("tamamlandi", konum)
                        break
                if gonderi.get_type() == "GLOBAL_POSITION_INT":
                    konum = gonderi
                    if time.time() - son_gonderim >= DURUM_ARALIGI:
                        son_gonderim = time.time()
                        durum_gonder("inis", konum)
                    
            else:
                sys.exit("Hata: İHA 60 s içinde disarm olmadi")
            gorev_tamamlandi = True
            break
except (SystemExit, KeyboardInterrupt) as hata:
    neden = str(hata)
    if neden == "" :
        neden = "Kullanici durdurdu"
    hata_gonder(neden, "RTL")
    raise
finally: 
    if gorev_tamamlandi is False:
        baglanti.set_mode("RTL")
        print("mode: RTL")