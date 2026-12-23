import sys
import os
import json
import subprocess
import importlib
import math
import random
import threading
from datetime import datetime, date, timedelta


def paket_kontrol_ve_kur(paketler):
    """Eksik Python kitaplıklarını pip ile otomatik indirip kurar."""
    for import_adi, pip_adi in paketler.items():
        try:
            importlib.import_module(import_adi)
        except ImportError:
            print(f"[BİLGİ] '{pip_adi}' bulunamadı. Otomatik indiriliyor...")
            try:
                subprocess.check_call(
                    [sys.executable, "-m", "pip", "install", pip_adi]
                )
                print(f"[TAMAM] '{pip_adi}' başarıyla kuruldu.\n")
            except subprocess.CalledProcessError as hata:
                print(f"[HATA] '{pip_adi}' kurulamadı: {hata}")
                print("Lütfen internet bağlantınızı kontrol edip tekrar deneyin.")
                input("Çıkmak için Enter'a basın...")
                sys.exit(1)


# Gerekli harici kitaplığı otomatik kontrol et ve kur
paket_kontrol_ve_kur({"requests": "requests"})

import requests

try:
    import tkinter as tk
    import tkinter.font as tkfont
except ImportError:
    print("[HATA] 'tkinter' modülü bulunamadı.")
    print("Pydroid 3'te genellikle hazır gelir; eksikse Pydroid 3 ayarlarından veya")
    print("Menü -> Pip bölümünden Tkinter desteğini etkinleştirin.")
    input("Çıkmak için Enter'a basın...")
    sys.exit(1)


# --- MGM (METEOROLOJİ GENEL MÜDÜRLÜĞÜ) AYARLARI ---
MGM_TABAN_URL = "https://servis.mgm.gov.tr/web"
MGM_HEADERS = {
    "Origin": "https://www.mgm.gov.tr",
    "Referer": "https://www.mgm.gov.tr/",
    "User-Agent": (
        "Mozilla/5.0 (Linux; Android 13; Mobile) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Mobile Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "tr-TR,tr;q=0.9,en-US;q=0.8",
}

_MGM_SESSION = requests.Session()
_MGM_SESSION.headers.update(MGM_HEADERS)
_ILLER_CACHE = None

# Kayıtlı iller dosyası (betiğin bulunduğu klasöre kaydedilir)
try:
    BETIK_DIZINI = os.path.dirname(os.path.abspath(__file__))
except NameError:
    BETIK_DIZINI = os.getcwd()
AYAR_DOSYASI = os.path.join(BETIK_DIZINI, "mgm_kayitli_iller.json")

# --- TEMA RENKLERİ (Koyu Yıldızlı Gece Arayüzü) ---
BG_ANA = "#070B14"         # Derin gece lacivert-siyah arka plan
BG_UST = "#090E1A"         # Üst bar arka planı
BG_KART = "#151C29"        # Yuvarlatılmış koyu kart yüzeyi
BG_KART_ACIK = "#1A2334"   # Hafif vurgulu kart yüzeyi
BG_KART_BORDER = "#242E42" # İnce kart kenarlığı
BG_PILL = "#2B3445"        # Büyük yuvarlak buton rengi
BG_TRACK = "#2A3346"       # Çubuk / gösterge arka izi
BG_GIRIS = "#0C121E"       # Arama kutusu içi

YAZI_ANA = "#F8FAFC"       # Parlak beyaz ana metin
YAZI_BASLIK = "#CBD5E1"    # Yumuşak açık gri başlık
YAZI_IKINCIL = "#8E9AAF"   # İkincil gri etiket
YAZI_SOLUK = "#64748B"     # Çok hafif yardımcı yazı
YAZI_HATA = "#FB7185"      # Hata / uyarı rengi

VURGU_MAVI = "#38BDF8"     # Nem / aktif vurgu mavisi
VURGU_YESIL = "#4ADE80"    # Grafik / normal yeşil
VURGU_SARI = "#FACC15"     # Güneş / sıcak vurgu
VURGU_TURUNCU = "#FB923C"  # Gün doğumu / sıcak vurgu

# --- SABİTLER ---
GUN_ADLARI = [
    "Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"
]
GUN_KISA = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]
AY_KISA = [
    "", "Oca", "Şub", "Mar", "Nis", "May", "Haz",
    "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"
]
HIZLI_ILLER = ["İstanbul", "Ankara", "İzmir", "Antalya", "Bursa", "Sivas"]

HADISE_KODLARI = {
    "A": "Açık",
    "AB": "Az Bulutlu",
    "PB": "Parçalı Bulutlu",
    "CB": "Çok Bulutlu",
    "HY": "Hafif Yağmurlu",
    "Y": "Yağmurlu",
    "KY": "Kuvvetli Yağmurlu",
    "KKY": "Karla Karışık Yağmurlu",
    "HKY": "Hafif Kar Yağışlı",
    "K": "Kar Yağışlı",
    "YKY": "Yoğun Kar Yağışlı",
    "HSY": "Hafif Sağanak Yağışlı",
    "SY": "Sağanak Yağışlı",
    "KSY": "Kuvvetli Sağanak Yağışlı",
    "MSY": "Mevzi Sağanak Yağışlı",
    "GSY": "Gökgürültülü Sağanak",
    "KGY": "Kuvvetli Gökgür. Sağanak",
    "KGSY": "Kuvvetli Gökgür. Sağanak",
    "SIS": "Sisli",
    "PUS": "Puslu",
    "DMN": "Dumanlı",
    "DY": "Dolu Yağışlı",
    "R": "Rüzgarlı",
    "GKR": "Güneyli Kuvvetli Rüzgar",
    "KKR": "Kuzeyli Kuvvetli Rüzgar",
    "KF": "Toz / Kum Fırtınası",
    "SCK": "Sıcak",
    "SGK": "Soğuk",
}

RUZGAR_YON_TAM = [
    "Kuzey", "Kuzeydoğu", "Doğu", "Güneydoğu",
    "Güney", "Güneybatı", "Batı", "Kuzeybatı",
]
RUZGAR_YON_KISA = ["K", "KD", "D", "GD", "G", "GB", "B", "KB"]


# --- YARDIMCI FONKSİYONLAR ---
def turkce_kucult(metin):
    if not isinstance(metin, str):
        return ""
    return metin.replace("İ", "i").replace("I", "ı").lower().strip()


def ascii_cevir(metin):
    tablo = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    return metin.translate(tablo)


def normalize_et(metin):
    return ascii_cevir(turkce_kucult(metin))


def hadise_kodu_temizle(kod):
    if not isinstance(kod, str):
        return ""
    temiz = kod.replace("İ", "I").replace("ı", "i").strip().upper()
    return ascii_cevir(temiz)


def hadise_aciklama(kod):
    temiz = hadise_kodu_temizle(kod)
    if not temiz or temiz in ("-9999", "NONE", "NULL"):
        return "Bilinmiyor"
    return HADISE_KODLARI.get(temiz, f"Durum: {temiz}")


def gecerli_sayi(deger):
    if deger is None or isinstance(deger, bool):
        return None
    try:
        sayi = float(deger)
    except (TypeError, ValueError):
        return None
    if math.isnan(sayi) or math.isinf(sayi) or sayi <= -900 or sayi >= 9000:
        return None
    return sayi


def tr_sayi(deger, ondalik=1):
    """Ondalık ayıracı virgül olan Türkçe sayı biçimi döndürür (ör. 9,7)."""
    if deger is None:
        return "--"
    if ondalik == 0:
        return f"{round(deger)}"
    return f"{deger:.{ondalik}f}".replace(".", ",")


def ruzgar_yonu_kisa(derece):
    sayi = gecerli_sayi(derece)
    if sayi is None:
        return ""
    return RUZGAR_YON_KISA[int((sayi + 22.5) // 45) % 8]


def ruzgar_yonu_tam(derece, hiz=None):
    if hiz is not None and hiz < 0.5:
        return "Sakin"
    sayi = gecerli_sayi(derece)
    if sayi is None:
        return "Rüzgar"
    return RUZGAR_YON_TAM[int((sayi + 22.5) // 45) % 8]


def hissedilen_sicaklik_hesapla(sicaklik, nem, ruzgar_kmh):
    """Meteorolojik formülle (Wind Chill / Heat Index / Steadman) hissedilen sıcaklık."""
    t = gecerli_sayi(sicaklik)
    if t is None:
        return None
    h = gecerli_sayi(nem)
    v = gecerli_sayi(ruzgar_kmh)
    v = 0.0 if v is None else max(0.0, v)

    # Soğuk ve rüzgarlı koşul: NOAA / Kanada Rüzgar Soğuması (Wind Chill)
    if t <= 10.0 and v > 4.8:
        v_pow = v ** 0.16
        return 13.12 + 0.6215 * t - 11.37 * v_pow + 0.3965 * t * v_pow

    # Sıcak ve nemli koşul: NOAA Isı İndeksi (Heat Index)
    if t >= 27.0 and h is not None and h >= 40.0:
        tf = t * 9.0 / 5.0 + 32.0
        hi_f = (
            -42.379
            + 2.04901523 * tf
            + 10.14333127 * h
            - 0.22475541 * tf * h
            - 0.00683783 * tf * tf
            - 0.05481717 * h * h
            + 0.00122874 * tf * tf * h
            + 0.00085282 * tf * h * h
            - 0.00000199 * tf * tf * h * h
        )
        return (hi_f - 32.0) * 5.0 / 9.0

    # Ilıman koşul: Avustralya BoM / Steadman yaklaşık hissedilen sıcaklık
    if h is not None:
        v_ms = v / 3.6
        e = (h / 100.0) * 6.105 * math.exp((17.27 * t) / (237.7 + t))
        return t + 0.33 * e - 0.70 * v_ms - 4.00
    return t


def iso_tsi_dt(iso_metin):
    """MGM UTC (Z) ISO zaman metnini Türkiye saatine (UTC+3) çevrilmiş datetime döndürür."""
    if not isinstance(iso_metin, str) or "T" not in iso_metin:
        return None
    temiz = iso_metin.strip()
    utc_mi = temiz.endswith("Z")
    if utc_mi:
        temiz = temiz[:-1]
    temiz = temiz.split(".")[0].split("+")[0]
    try:
        dt = datetime.strptime(temiz, "%Y-%m-%dT%H:%M:%S")
        if utc_mi:
            dt += timedelta(hours=3)
        return dt
    except ValueError:
        return None


def olcum_zamani_formatla(iso_metin):
    dt = iso_tsi_dt(iso_metin)
    if not dt:
        return ""
    return f"{dt.day} {AY_KISA[dt.month]} {dt.strftime('%H:%M')}"


def gun_dogumu_batimi_hesapla(enlem, boylam, tarih_obj, utc_offset=3.0):
    """NOAA yaklaşık güneş denklemiyle (enlem/boylam) gün doğumu ve batımını hesaplar."""
    lat = gecerli_sayi(enlem)
    lon = gecerli_sayi(boylam)
    if lat is None or lon is None or not (-89.0 <= lat <= 89.0):
        return None, None

    n = tarih_obj.timetuple().tm_yday
    lat_rad = math.radians(lat)

    def _tek(dogus_mu):
        lng_hour = lon / 15.0
        t = n + ((6.0 - lng_hour) / 24.0 if dogus_mu else (18.0 - lng_hour) / 24.0)
        M = (0.9856 * t) - 3.289
        L = (
            M
            + 1.916 * math.sin(math.radians(M))
            + 0.020 * math.sin(math.radians(2.0 * M))
            + 282.634
        ) % 360.0
        RA = math.degrees(math.atan(0.91764 * math.tan(math.radians(L)))) % 360.0
        L_quad = math.floor(L / 90.0) * 90.0
        RA_quad = math.floor(RA / 90.0) * 90.0
        RA = (RA + (L_quad - RA_quad)) / 15.0
        sin_dec = 0.39782 * math.sin(math.radians(L))
        cos_dec = math.cos(math.asin(sin_dec))
        cos_H = (
            math.cos(math.radians(90.833)) - sin_dec * math.sin(lat_rad)
        ) / (cos_dec * math.cos(lat_rad))
        if cos_H > 1.0 or cos_H < -1.0:
            return None
        H = (360.0 - math.degrees(math.acos(cos_H))) if dogus_mu else math.degrees(math.acos(cos_H))
        H /= 15.0
        T = H + RA - (0.06571 * t) - 6.622
        UT = (T - lng_hour) % 24.0
        return (UT + utc_offset) % 24.0

    return _tek(True), _tek(False)


def ondalik_saat_dt(tarih_obj, ondalik_saat):
    if ondalik_saat is None:
        return None
    toplam_dk = int(round(ondalik_saat * 60))
    return datetime(tarih_obj.year, tarih_obj.month, tarih_obj.day) + timedelta(minutes=toplam_dk)


def ondalik_saat_str(ondalik_saat):
    if ondalik_saat is None:
        return "--:--"
    toplam_dk = int(round(ondalik_saat * 60)) % (24 * 60)
    return f"{toplam_dk // 60:02d}:{toplam_dk % 60:02d}"


def gunduz_mu_kontrol(dt_obj, dogus_h, batis_h):
    if dogus_h is None or batis_h is None or dt_obj is None:
        return 1 if 6 <= (dt_obj.hour if dt_obj else 12) < 19 else 0
    saat = dt_obj.hour + dt_obj.minute / 60.0
    return 1 if dogus_h <= saat < batis_h else 0


def gun_etiketi(tarih_str, indeks, kisa=False):
    if not isinstance(tarih_str, str) or len(tarih_str) < 10:
        return f"{indeks + 1}. Gün", ""
    try:
        t = date.fromisoformat(tarih_str[:10])
    except ValueError:
        return f"{indeks + 1}. Gün", tarih_str[:10]
    if indeks == 0:
        etiket = "Bugün"
    elif indeks == 1:
        etiket = "Yarın"
    else:
        etiket = GUN_KISA[t.weekday()] if kisa else GUN_ADLARI[t.weekday()]
    tarih_kisa = f"{t.day} {AY_KISA[t.month]}"
    return etiket, tarih_kisa


def en_iyi_font(root):
    mevcut = set(tkfont.families(root))
    for aday in (
        "Roboto", "Segoe UI", "DejaVu Sans", "Liberation Sans", "Helvetica", "Arial"
    ):
        if aday in mevcut:
            return aday
    return "TkDefaultFont"


def renk_karistir(c1, c2, oran):
    oran = max(0.0, min(1.0, oran))
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    r = int(r1 + (r2 - r1) * oran)
    g = int(g1 + (g2 - g1) * oran)
    b = int(b1 + (b2 - b1) * oran)
    return f"#{r:02x}{g:02x}{b:02x}"


def coklu_renk_gecisi(renkler, t):
    t = max(0.0, min(1.0, t))
    if len(renkler) == 1:
        return renkler[0]
    bolum = len(renkler) - 1
    pos = t * bolum
    idx = min(int(pos), bolum - 1)
    yerel = pos - idx
    return renk_karistir(renkler[idx], renkler[idx + 1], yerel)


def sicaklik_rengi(derece):
    """Sıcaklığa göre ekran görüntüsüne uyumlu mavi-yeşil-sarı-turuncu renk üretir."""
    noktalar = [
        (-8, "#38BDF8"),
        (2, "#22D3EE"),
        (10, "#4ADE80"),
        (18, "#C6E83D"),
        (25, "#FACC15"),
        (33, "#FB923C"),
        (42, "#F87171"),
    ]
    if derece <= noktalar[0][0]:
        return noktalar[0][1]
    if derece >= noktalar[-1][0]:
        return noktalar[-1][1]
    for i in range(len(noktalar) - 1):
        d1, r1 = noktalar[i]
        d2, r2 = noktalar[i + 1]
        if d1 <= derece <= d2:
            return renk_karistir(r1, r2, (derece - d1) / (d2 - d1))
    return VURGU_YESIL


def yuvarlak_dikdortgen(canvas, x1, y1, x2, y2, r=20, **kwargs):
    """Canvas üzerinde düzgün köşeli, pürüzsüz dikdörtgen çizer."""
    r = max(2.0, min(float(r), (x2 - x1) / 2.0, (y2 - y1) / 2.0))
    noktalar = [
        x1 + r, y1, x1 + r, y1,
        x2 - r, y1, x2 - r, y1,
        x2, y1,
        x2, y1 + r, x2, y1 + r,
        x2, y2 - r, x2, y2 - r,
        x2, y2,
        x2 - r, y2, x2 - r, y2,
        x1 + r, y2, x1 + r, y2,
        x1, y2,
        x1, y2 - r, x1, y2 - r,
        x1, y1 + r, x1, y1 + r,
        x1, y1,
    ]
    return canvas.create_polygon(noktalar, smooth=True, **kwargs)


def yildiz_serp(canvas, w, h, seed, adet=18, zemin=BG_KART, boyut_max=1.6, tags=()):
    """Gece gökyüzü dokusunu taklit eden çok hafif sabit yıldız noktaları çizer."""
    rng = random.Random(seed)
    tonlar = (
        renk_karistir(zemin, "#FFFFFF", 0.08),
        renk_karistir(zemin, "#E0F2FE", 0.14),
        renk_karistir(zemin, "#FFFFFF", 0.22),
    )
    for _ in range(adet):
        sx = rng.uniform(6, max(12, w - 6))
        sy = rng.uniform(6, max(12, h - 6))
        sr = rng.uniform(0.6, boyut_max)
        canvas.create_oval(
            sx - sr, sy - sr, sx + sr, sy + sr,
            fill=rng.choice(tonlar), outline="", tags=tags
        )


def catmull_rom_egri(noktalar, adim=12):
    """Saatlik tahmin eğrisini yumuşak spline noktalarına dönüştürür."""
    if len(noktalar) < 2:
        return list(noktalar)
    if len(noktalar) == 2:
        x0, y0 = noktalar[0]
        x1, y1 = noktalar[1]
        return [
            (x0 + (x1 - x0) * i / adim, y0 + (y1 - y0) * i / adim)
            for i in range(adim + 1)
        ]
    uzatilmis = [noktalar[0]] + list(noktalar) + [noktalar[-1]]
    sonuc = []
    for i in range(1, len(uzatilmis) - 2):
        p0, p1, p2, p3 = uzatilmis[i - 1], uzatilmis[i], uzatilmis[i + 1], uzatilmis[i + 2]
        for s in range(adim):
            t = s / float(adim)
            t2 = t * t
            t3 = t2 * t
            x = 0.5 * (
                (2.0 * p1[0])
                + (-p0[0] + p2[0]) * t
                + (2.0 * p0[0] - 5.0 * p1[0] + 4.0 * p2[0] - p3[0]) * t2
                + (-p0[0] + 3.0 * p1[0] - 3.0 * p2[0] + p3[0]) * t3
            )
            y = 0.5 * (
                (2.0 * p1[1])
                + (-p0[1] + p2[1]) * t
                + (2.0 * p0[1] - 5.0 * p1[1] + 4.0 * p2[1] - p3[1]) * t2
                + (-p0[1] + 3.0 * p1[1] - 3.0 * p2[1] + p3[1]) * t3
            )
            sonuc.append((x, y))
    sonuc.append(noktalar[-1])
    return sonuc


# --- VEKTÖR İKON ÇİZİCİLERİ ---
def _bulut_ciz_xy(canvas, x, y, w, h, renk, tags=()):
    canvas.create_oval(
        x, y + h * 0.35, x + h * 0.65, y + h, fill=renk, outline="", tags=tags
    )
    canvas.create_oval(
        x + w - h * 0.65, y + h * 0.35, x + w, y + h, fill=renk, outline="", tags=tags
    )
    canvas.create_rectangle(
        x + h * 0.30, y + h * 0.45, x + w - h * 0.30, y + h,
        fill=renk, outline="", tags=tags
    )
    canvas.create_oval(
        x + w * 0.17, y + h * 0.05, x + w * 0.68, y + h * 0.85,
        fill=renk, outline="", tags=tags
    )
    canvas.create_oval(
        x + w * 0.44, y + h * 0.20, x + w * 0.85, y + h * 0.86,
        fill=renk, outline="", tags=tags
    )


def hava_ikonu_konumlu_ciz(canvas, cx, cy, hadise_kod, is_day=1, bg=BG_KART, size=28, tags=()):
    """Herhangi bir Canvas'ın (cx, cy) merkezine keskin vektör hava ikonu çizer."""
    kod = hadise_kodu_temizle(hadise_kod)
    s = size / 48.0
    ox = cx - size / 2.0
    oy = cy - size / 2.0
    lw = max(1, round(2.3 * s))

    if kod == "GUN_DOGUMU":
        canvas.create_oval(
            ox + 9 * s, oy + 9 * s, ox + 39 * s, oy + 39 * s,
            fill=renk_karistir(bg, "#FB923C", 0.32), outline="", tags=tags
        )
        canvas.create_oval(
            ox + 12 * s, oy + 12 * s, ox + 36 * s, oy + 36 * s,
            fill="#FB923C", outline="", tags=tags
        )
        canvas.create_oval(
            ox + 14.5 * s, oy + 14.5 * s, ox + 33.5 * s, oy + 33.5 * s,
            fill="#FDE047", outline="", tags=tags
        )
        return

    if kod == "GUN_BATIMI":
        canvas.create_oval(
            ox + 9 * s, oy + 11 * s, ox + 39 * s, oy + 41 * s,
            fill=renk_karistir(bg, "#F97316", 0.30), outline="", tags=tags
        )
        canvas.create_oval(
            ox + 12 * s, oy + 14 * s, ox + 36 * s, oy + 38 * s,
            fill="#F97316", outline="", tags=tags
        )
        canvas.create_line(
            ox + 8 * s, oy + 32 * s, ox + 40 * s, oy + 32 * s,
            fill="#FCD34D", width=max(1, round(2.0 * s)), capstyle="round", tags=tags
        )
        return

    if kod in ("A", "SCK"):
        if is_day or kod == "SCK":
            dis_renk = "#FB923C" if kod == "SCK" else "#F59E0B"
            ic_renk = "#FDBA74" if kod == "SCK" else "#FDE047"
            canvas.create_oval(
                ox + 11 * s, oy + 11 * s, ox + 37 * s, oy + 37 * s,
                fill=dis_renk, outline="", tags=tags
            )
            canvas.create_oval(
                ox + 13.5 * s, oy + 13.5 * s, ox + 34.5 * s, oy + 34.5 * s,
                fill=ic_renk, outline="", tags=tags
            )
        else:
            # Sıcak altın hilal ay + minik yıldızlar
            canvas.create_oval(
                ox + 12 * s, oy + 10 * s, ox + 37 * s, oy + 36 * s,
                fill="#FCD34D", outline="", tags=tags
            )
            canvas.create_oval(
                ox + 10 * s, oy + 6 * s, ox + 30 * s, oy + 26 * s,
                fill=bg, outline="", tags=tags
            )
            canvas.create_oval(
                ox + 12 * s, oy + 15 * s, ox + 16.5 * s, oy + 19.5 * s,
                fill="#FEF08A", outline="", tags=tags
            )
            canvas.create_oval(
                ox + 9 * s, oy + 22 * s, ox + 12.2 * s, oy + 25.2 * s,
                fill="#FDE68A", outline="", tags=tags
            )
    elif kod in ("AB", "PB"):
        if is_day:
            canvas.create_oval(
                ox + 8 * s, oy + 9 * s, ox + 27 * s, oy + 28 * s,
                fill="#F59E0B", outline="", tags=tags
            )
            canvas.create_oval(
                ox + 10.2 * s, oy + 11.2 * s, ox + 24.8 * s, oy + 25.8 * s,
                fill="#FDE047", outline="", tags=tags
            )
        else:
            canvas.create_oval(
                ox + 23 * s, oy + 8 * s, ox + 39 * s, oy + 24 * s,
                fill="#FCD34D", outline="", tags=tags
            )
            canvas.create_oval(
                ox + 29 * s, oy + 5 * s, ox + 42 * s, oy + 18 * s,
                fill=bg, outline="", tags=tags
            )
        by = 19 * s if kod == "AB" else 16 * s
        bw = 30 * s if kod == "AB" else 34 * s
        _bulut_ciz_xy(canvas, ox + 9 * s, oy + by, bw, 19 * s, "#F1F5F9", tags=tags)
    elif kod == "CB":
        _bulut_ciz_xy(canvas, ox + 13 * s, oy + 11 * s, 29 * s, 17 * s, "#94A3B8", tags=tags)
        _bulut_ciz_xy(canvas, ox + 5 * s, oy + 18 * s, 35 * s, 20 * s, "#E2E8F0", tags=tags)
    elif kod in ("SIS", "PUS", "DMN"):
        b_renk = "#64748B" if kod == "DMN" else "#94A3B8"
        _bulut_ciz_xy(canvas, ox + 7 * s, oy + 10 * s, 34 * s, 17 * s, b_renk, tags=tags)
        canvas.create_line(
            ox + 9 * s, oy + 32 * s, ox + 39 * s, oy + 32 * s,
            fill="#CBD5E1", width=lw, capstyle="round", tags=tags
        )
        canvas.create_line(
            ox + 13 * s, oy + 38 * s, ox + 35 * s, oy + 38 * s,
            fill="#94A3B8", width=lw, capstyle="round", tags=tags
        )
    elif kod in ("HY", "Y", "KY", "HSY", "SY", "KSY", "MSY"):
        b_renk = "#94A3B8" if kod in ("KY", "KSY") else "#CBD5E1"
        _bulut_ciz_xy(canvas, ox + 6 * s, oy + 7 * s, 36 * s, 19 * s, b_renk, tags=tags)
        damlalar = (20, 30) if kod in ("HY", "HSY") else (16, 25, 34)
        for dx in damlalar:
            canvas.create_line(
                ox + dx * s, oy + 30 * s, ox + (dx - 3) * s, oy + 38 * s,
                fill=VURGU_MAVI, width=lw, capstyle="round", tags=tags
            )
    elif kod == "KKY":
        _bulut_ciz_xy(canvas, ox + 6 * s, oy + 7 * s, 36 * s, 19 * s, "#CBD5E1", tags=tags)
        canvas.create_line(
            ox + 16 * s, oy + 30 * s, ox + 13 * s, oy + 38 * s,
            fill=VURGU_MAVI, width=lw, capstyle="round", tags=tags
        )
        canvas.create_line(
            ox + 33 * s, oy + 30 * s, ox + 30 * s, oy + 38 * s,
            fill=VURGU_MAVI, width=lw, capstyle="round", tags=tags
        )
        r = 2.7 * s
        canvas.create_oval(
            ox + 24 * s - r, oy + 36 * s - r, ox + 24 * s + r, oy + 36 * s + r,
            fill="#E0F2FE", outline="", tags=tags
        )
    elif kod in ("HKY", "K", "YKY"):
        _bulut_ciz_xy(canvas, ox + 6 * s, oy + 7 * s, 36 * s, 19 * s, "#CBD5E1", tags=tags)
        noktalar = ((19, 34), (30, 37)) if kod == "HKY" else ((15, 34), (24, 39), (33, 34))
        for dx, dy in noktalar:
            r = 2.7 * s
            canvas.create_oval(
                ox + dx * s - r, oy + dy * s - r, ox + dx * s + r, oy + dy * s + r,
                fill="#E0F2FE", outline="", tags=tags
            )
    elif kod == "DY":
        _bulut_ciz_xy(canvas, ox + 6 * s, oy + 7 * s, 36 * s, 19 * s, "#94A3B8", tags=tags)
        for dx, dy in ((16, 33), (25, 39), (33, 32)):
            r = 2.9 * s
            canvas.create_oval(
                ox + dx * s - r, oy + dy * s - r, ox + dx * s + r, oy + dy * s + r,
                fill="#F8FAFC", outline=VURGU_MAVI, width=max(1, round(1.0 * s)), tags=tags
            )
    elif kod in ("GSY", "KGY", "KGSY"):
        _bulut_ciz_xy(canvas, ox + 6 * s, oy + 6 * s, 36 * s, 19 * s, "#64748B", tags=tags)
        canvas.create_polygon(
            ox + 26 * s, oy + 21 * s,
            ox + 17 * s, oy + 32 * s,
            ox + 24 * s, oy + 32 * s,
            ox + 19 * s, oy + 43 * s,
            ox + 32 * s, oy + 29 * s,
            ox + 25 * s, oy + 29 * s,
            fill=VURGU_SARI, outline="", tags=tags
        )
    elif kod in ("R", "GKR", "KKR", "KF"):
        c_renk = "#D6B27E" if kod == "KF" else "#7DD3FC"
        canvas.create_line(
            ox + 8 * s, oy + 17 * s, ox + 34 * s, oy + 17 * s,
            fill=c_renk, width=lw, capstyle="round", tags=tags
        )
        canvas.create_line(
            ox + 6 * s, oy + 25 * s, ox + 40 * s, oy + 25 * s,
            fill="#CBD5E1" if kod != "KF" else "#E2C290",
            width=lw, capstyle="round", tags=tags
        )
        canvas.create_line(
            ox + 12 * s, oy + 33 * s, ox + 32 * s, oy + 33 * s,
            fill=c_renk, width=lw, capstyle="round", tags=tags
        )
    elif kod == "SGK":
        for aci in (0, 60, 120):
            rad = math.radians(aci)
            dx = math.cos(rad) * 14 * s
            dy = math.sin(rad) * 14 * s
            canvas.create_line(
                cx - dx, cy - dy, cx + dx, cy + dy,
                fill="#7DD3FC", width=lw, capstyle="round", tags=tags
            )
        canvas.create_oval(
            cx - 4 * s, cy - 4 * s, cx + 4 * s, cy + 4 * s,
            fill="#E0F2FE", outline="", tags=tags
        )
    else:
        _bulut_ciz_xy(canvas, ox + 6 * s, oy + 14 * s, 36 * s, 20 * s, "#CBD5E1", tags=tags)


def su_damlasi_ciz(canvas, cx, cy, size=24, renk="#29B6F6", tags=()):
    """Nem halkasının ortasına parlak vektör su damlası çizer."""
    h = size
    w = size * 0.72
    noktalar = [
        cx, cy - h * 0.52,
        cx + w * 0.54, cy + h * 0.08,
        cx + w * 0.42, cy + h * 0.48,
        cx, cy + h * 0.54,
        cx - w * 0.42, cy + h * 0.48,
        cx - w * 0.54, cy + h * 0.08,
    ]
    canvas.create_polygon(noktalar, smooth=True, fill=renk, outline="", tags=tags)
    canvas.create_oval(
        cx - w * 0.22, cy - h * 0.02, cx - w * 0.04, cy + h * 0.20,
        fill=renk_karistir(renk, "#FFFFFF", 0.55), outline="", tags=tags
    )


def takvim_rozet_ciz(canvas, cx, cy, r=10, tags=()):
    """Ekran görüntüsündeki gibi yuvarlak beyaz takvim rozet ikonu çizer."""
    k = r / 10.0
    lw = max(1.0, 1.4 * k)
    canvas.create_oval(
        cx - r, cy - r, cx + r, cy + r, fill="#E2E8F0", outline="", tags=tags
    )
    rw, rh = r * 0.56, r * 0.48
    canvas.create_rectangle(
        cx - rw, cy - rh + k, cx + rw, cy + rh + k,
        outline="#151C29", fill="", width=lw, tags=tags
    )
    canvas.create_line(
        cx - rw, cy - rh * 0.25 + k, cx + rw, cy - rh * 0.25 + k,
        fill="#151C29", width=max(1.0, 1.3 * k), tags=tags
    )
    for dx in (-rw * 0.45, rw * 0.45):
        canvas.create_line(
            cx + dx, cy - rh - k, cx + dx, cy - rh + 2.0 * k,
            fill="#151C29", width=lw, tags=tags
        )
    nr = max(1.0, 1.0 * k)
    for dx in (-rw * 0.45, 0, rw * 0.45):
        canvas.create_oval(
            cx + dx - nr, cy + rh * 0.25, cx + dx + nr, cy + rh * 0.25 + 2.0 * nr,
            fill="#151C29", outline="", tags=tags
        )


def yay_noktasi(cx, cy, r, aci_derece):
    rad = math.radians(aci_derece)
    return cx + r * math.cos(rad), cy - r * math.sin(rad)


def gradyan_yay_ciz(canvas, cx, cy, r, kalinlik, renkler, baslangic=225.0, tarama=270.0, oran=1.0, parca=48, tags=()):
    """Açık dairesel gösterge yayı çizer (oran: 0..1 arası doluluk)."""
    oran = max(0.0, min(1.0, oran))
    if oran <= 0.005:
        return
    adim_sayisi = max(2, int(round(parca * oran)))
    for i in range(adim_sayisi):
        t0 = i / float(parca)
        t1 = min(oran, (i + 1) / float(parca))
        a0 = baslangic - t0 * tarama
        a1 = baslangic - t1 * tarama
        x0, y0 = yay_noktasi(cx, cy, r, a0)
        x1, y1 = yay_noktasi(cx, cy, r, a1)
        renk = coklu_renk_gecisi(renkler, t0)
        canvas.create_line(
            x0, y0, x1, y1,
            fill=renk, width=kalinlik, capstyle="round", tags=tags
        )


def yatay_gradyan_bar_ciz(canvas, x1, x2, y, bar_min, bar_max, hafta_min, hafta_max, anlik=None, kalinlik=6, olcek=1.0, tags=()):
    """5 günlük tahmin kartındaki yuvarlak renk geçişli sıcaklık çubuğunu çizer."""
    aralik = max(hafta_max - hafta_min, 1.0)
    canvas.create_line(
        x1, y, x2, y, fill=BG_TRACK, width=kalinlik, capstyle="round", tags=tags
    )
    if bar_min is None or bar_max is None:
        return

    px1 = x1 + ((bar_min - hafta_min) / aralik) * (x2 - x1)
    px2 = x1 + ((bar_max - hafta_min) / aralik) * (x2 - x1)
    px1 = max(x1, min(x2, px1))
    px2 = max(x1, min(x2, px2))
    min_gen = 10.0 * olcek
    if px2 - px1 < min_gen:
        orta = (px1 + px2) / 2.0
        px1 = max(x1, orta - min_gen / 2.0)
        px2 = min(x2, orta + min_gen / 2.0)

    parca = 18
    adim = (px2 - px1) / parca
    for i in range(parca):
        t = i / max(parca - 1, 1)
        derece = bar_min + t * (bar_max - bar_min)
        renk = sicaklik_rengi(derece)
        canvas.create_line(
            px1 + i * adim, y, px1 + (i + 1) * adim, y,
            fill=renk, width=kalinlik, capstyle="round", tags=tags
        )

    if anlik is not None:
        kilitli = max(bar_min, min(bar_max, anlik))
        if bar_max > bar_min:
            dot_x = px1 + ((kilitli - bar_min) / (bar_max - bar_min)) * (px2 - px1)
        else:
            dot_x = (px1 + px2) / 2.0
        dot_x = max(x1, min(x2, dot_x))
        r_dis = 5.5 * olcek
        r_ic = 3.3 * olcek
        canvas.create_oval(
            dot_x - r_dis, y - r_dis, dot_x + r_dis, y + r_dis,
            fill=renk_karistir(BG_KART, "#FFFFFF", 0.35), outline="", tags=tags
        )
        canvas.create_oval(
            dot_x - r_ic, y - r_ic, dot_x + r_ic, y + r_ic,
            fill="#FFFFFF", outline="", tags=tags
        )


# --- KAYITLI İLLER YÖNETİMİ ---
def ayarlari_yukle():
    try:
        with open(AYAR_DOSYASI, "r", encoding="utf-8") as f:
            veri = json.load(f)
        if isinstance(veri, dict):
            son = veri.get("son_il", "")
            liste = veri.get("kayitli_iller", [])
            if isinstance(liste, list):
                temiz = [str(x).strip() for x in liste if str(x).strip()]
                return (str(son).strip() if son else ""), temiz
    except (OSError, ValueError, TypeError):
        pass
    return "", []


def ayarlari_kaydet(son_il, kayitli_iller):
    try:
        with open(AYAR_DOSYASI, "w", encoding="utf-8") as f:
            json.dump(
                {"son_il": son_il, "kayitli_iller": kayitli_iller},
                f,
                ensure_ascii=False,
                indent=2,
            )
    except OSError:
        pass


# --- MGM VERİ SERVİSİ ---
def _mgm_get_json(yol, params=None):
    url = f"{MGM_TABAN_URL}/{yol}"
    yanit = _MGM_SESSION.get(url, params=params, timeout=14)
    if yanit.status_code in (401, 403):
        raise PermissionError(
            f"MGM erişimi reddetti (HTTP {yanit.status_code}). "
            "Resmi site başlık veya erişim kurallarını değiştirmiş olabilir."
        )
    if yanit.status_code == 404:
        raise RuntimeError("MGM servis adresi bulunamadı (HTTP 404).")
    if yanit.status_code >= 500:
        raise RuntimeError(
            f"MGM sunucusu geçici olarak yanıt vermiyor (HTTP {yanit.status_code})."
        )
    yanit.raise_for_status()
    return yanit.json()


def _iller_listesini_getir():
    global _ILLER_CACHE
    if _ILLER_CACHE:
        return _ILLER_CACHE
    veri = _mgm_get_json("merkezler/iller")
    if isinstance(veri, list) and veri:
        _ILLER_CACHE = veri
        return _ILLER_CACHE
    return []


def _oncelik_sirala(m):
    onc = m.get("oncelik")
    return onc if isinstance(onc, (int, float)) else 999


def _merkez_sec(liste, aranan):
    if not isinstance(liste, list) or not liste:
        return None
    aranan_norm = normalize_et(aranan)
    if not aranan_norm:
        return None

    tam_il = [
        m for m in liste
        if normalize_et(m.get("il", "")) == aranan_norm
        and (
            normalize_et(m.get("ilce", "")) == aranan_norm
            or m.get("oncelik") == 1
        )
    ]
    if tam_il:
        return sorted(tam_il, key=_oncelik_sirala)[0]

    tam_il_genel = [
        m for m in liste if normalize_et(m.get("il", "")) == aranan_norm
    ]
    if tam_il_genel:
        return sorted(tam_il_genel, key=_oncelik_sirala)[0]

    tam_ilce = [
        m for m in liste if normalize_et(m.get("ilce", "")) == aranan_norm
    ]
    if tam_ilce:
        return sorted(tam_ilce, key=_oncelik_sirala)[0]

    baslayan = [
        m for m in liste
        if normalize_et(m.get("il", "")).startswith(aranan_norm)
    ]
    if baslayan:
        return sorted(baslayan, key=_oncelik_sirala)[0]

    iceren = [
        m for m in liste if aranan_norm in normalize_et(m.get("il", ""))
    ]
    if iceren:
        return sorted(iceren, key=_oncelik_sirala)[0]

    return None


def mgm_merkez_bul(il_adi):
    iller = []
    try:
        iller = _iller_listesini_getir()
    except (PermissionError, requests.exceptions.RequestException):
        raise
    except Exception:
        iller = []

    secim = _merkez_sec(iller, il_adi)
    if secim:
        return secim

    denemeler = [il_adi.strip()]
    ascii_ad = ascii_cevir(il_adi.strip())
    if ascii_ad.lower() != il_adi.strip().lower():
        denemeler.append(ascii_ad)

    for sorgu in denemeler:
        sonuclar = _mgm_get_json("merkezler", params={"il": sorgu})
        secim = _merkez_sec(sonuclar, il_adi)
        if secim:
            return secim
        if isinstance(sonuclar, list) and sonuclar:
            return sorted(sonuclar, key=_oncelik_sirala)[0]
    return None


def gunluk_tahmin_ayikla(gunluk_json):
    gunler = []
    if not isinstance(gunluk_json, dict):
        return gunler
    for no in range(1, 8):
        tarih = gunluk_json.get(f"tarihGun{no}")
        if not tarih:
            continue
        gunler.append({
            "tarih": tarih,
            "hadise": gunluk_json.get(f"hadiseGun{no}", ""),
            "min": gecerli_sayi(gunluk_json.get(f"enDusukGun{no}")),
            "max": gecerli_sayi(gunluk_json.get(f"enYuksekGun{no}")),
            "nem_min": gecerli_sayi(gunluk_json.get(f"enDusukNemGun{no}")),
            "nem_max": gecerli_sayi(gunluk_json.get(f"enYuksekNemGun{no}")),
            "ruzgar_hiz": gecerli_sayi(gunluk_json.get(f"ruzgarHizGun{no}")),
            "ruzgar_yon": gecerli_sayi(gunluk_json.get(f"ruzgarYonGun{no}")),
        })
    return gunler


def saatlik_tahmin_ayikla(saatlik_json, sondurum=None, merkez=None, simdi_dt=None):
    """MGM saatlik (3'er saatlik) tahmini + anlık ölçüm + gün doğumu/batımı noktaları."""
    if simdi_dt is None:
        simdi_dt = datetime.now()
    sondurum = sondurum if isinstance(sondurum, dict) else {}
    merkez = merkez if isinstance(merkez, dict) else {}

    enlem = merkez.get("enlem")
    boylam = merkez.get("boylam")
    dogus_bugun, batis_bugun = gun_dogumu_batimi_hesapla(enlem, boylam, simdi_dt.date())
    dogus_yarin, batis_yarin = gun_dogumu_batimi_hesapla(
        enlem, boylam, simdi_dt.date() + timedelta(days=1)
    )

    ham_ogeler = []
    if isinstance(saatlik_json, dict):
        tahmin_list = saatlik_json.get("tahmin") or []
    elif isinstance(saatlik_json, list):
        tahmin_list = saatlik_json
    else:
        tahmin_list = []

    for oge in tahmin_list:
        if not isinstance(oge, dict):
            continue
        dt = iso_tsi_dt(oge.get("tarih"))
        if dt is None:
            continue
        if dt < simdi_dt - timedelta(hours=1):
            continue
        sic = gecerli_sayi(oge.get("sicaklik"))
        if sic is None:
            continue
        ham_ogeler.append({
            "dt": dt,
            "sicaklik": sic,
            "hissedilen": gecerli_sayi(oge.get("hissedilenSicaklik")),
            "nem": gecerli_sayi(oge.get("nem")),
            "hadise": oge.get("hadise") or oge.get("hadiseKodu") or "",
            "ruzgar_hiz": gecerli_sayi(
                oge.get("ruzgarHizi") if "ruzgarHizi" in oge else oge.get("ruzgarHiz")
            ),
            "ruzgar_yon": gecerli_sayi(
                oge.get("ruzgarYonu") if "ruzgarYonu" in oge else oge.get("ruzgarYon")
            ),
            "ozel": None,
        })

    ham_ogeler.sort(key=lambda x: x["dt"])
    if len(ham_ogeler) > 10:
        ham_ogeler = ham_ogeler[:10]

    noktalar = []
    anlik_sic = gecerli_sayi(sondurum.get("sicaklik"))
    if anlik_sic is not None:
        noktalar.append({
            "dt": simdi_dt,
            "sicaklik": anlik_sic,
            "hissedilen": gecerli_sayi(sondurum.get("hissedilenSicaklik")),
            "nem": gecerli_sayi(sondurum.get("nem")),
            "hadise": sondurum.get("hadiseKodu", ""),
            "ruzgar_hiz": gecerli_sayi(sondurum.get("ruzgarHiz")),
            "ruzgar_yon": gecerli_sayi(sondurum.get("ruzgarYon")),
            "etiket": "Şimdi",
            "ozel": "simdi",
            "is_day": gunduz_mu_kontrol(simdi_dt, dogus_bugun, batis_bugun),
        })

    for oge in ham_ogeler:
        if noktalar and abs((oge["dt"] - noktalar[0]["dt"]).total_seconds()) < 1800:
            continue
        is_day_val = (
            gunduz_mu_kontrol(oge["dt"], dogus_bugun, batis_bugun)
            if oge["dt"].date() == simdi_dt.date()
            else gunduz_mu_kontrol(oge["dt"], dogus_yarin, batis_yarin)
        )
        noktalar.append({
            **oge,
            "etiket": oge["dt"].strftime("%H:%M"),
            "ozel": None,
            "is_day": is_day_val,
        })

    if len(noktalar) < 2:
        return noktalar

    # Gün doğumu / gün batımı olaylarını eğri üzerindeki doğru yere ekle
    olaylar = []
    for gun_obj, dh, bh in (
        (simdi_dt.date(), dogus_bugun, batis_bugun),
        (simdi_dt.date() + timedelta(days=1), dogus_yarin, batis_yarin),
    ):
        if dh is not None:
            olaylar.append((ondalik_saat_dt(gun_obj, dh), "Gün doğumu", "GUN_DOGUMU"))
        if bh is not None:
            olaylar.append((ondalik_saat_dt(gun_obj, bh), "Gün batımı", "GUN_BATIMI"))

    bas_dt = noktalar[0]["dt"]
    son_dt = noktalar[-1]["dt"]
    for olay_dt, olay_ad, olay_ikon in olaylar:
        if olay_dt is None or not (
            bas_dt + timedelta(minutes=12) < olay_dt < son_dt - timedelta(minutes=12)
        ):
            continue
        sol_idx = 0
        for idx in range(len(noktalar) - 1):
            if noktalar[idx]["dt"] <= olay_dt <= noktalar[idx + 1]["dt"]:
                sol_idx = idx
                break
        p1, p2 = noktalar[sol_idx], noktalar[sol_idx + 1]
        sure = max(1.0, (p2["dt"] - p1["dt"]).total_seconds())
        oran = (olay_dt - p1["dt"]).total_seconds() / sure
        sic_int = p1["sicaklik"] + (p2["sicaklik"] - p1["sicaklik"]) * oran
        r1 = p1["ruzgar_hiz"] if p1["ruzgar_hiz"] is not None else p2["ruzgar_hiz"]
        r2 = p2["ruzgar_hiz"] if p2["ruzgar_hiz"] is not None else p1["ruzgar_hiz"]
        r_int = (r1 + (r2 - r1) * oran) if (r1 is not None and r2 is not None) else None
        noktalar.insert(sol_idx + 1, {
            "dt": olay_dt,
            "sicaklik": sic_int,
            "hadise": olay_ikon,
            "ruzgar_hiz": r_int,
            "etiket": olay_dt.strftime("%H:%M"),
            "ozel": olay_ad,
            "is_day": 1,
        })

    return noktalar


def hava_verisi_getir(il_adi):
    merkez = mgm_merkez_bul(il_adi)
    if not merkez:
        return None, None, None, None

    sondurum = {}
    merkez_id = merkez.get("merkezId")
    if merkez_id is not None:
        sd_yanit = _mgm_get_json("sondurumlar", params={"merkezid": merkez_id})
        if isinstance(sd_yanit, list) and sd_yanit:
            sondurum = sd_yanit[0]

    gunluk = {}
    istno = merkez.get("gunlukTahminIstNo") or merkez.get("alternatifHadiseIstNo")
    if istno is not None:
        gt_yanit = _mgm_get_json("tahminler/gunluk", params={"istno": istno})
        if isinstance(gt_yanit, list) and gt_yanit:
            gunluk = gt_yanit[0]

    # Saatlik tahminler (isteğe bağlı: yoksa veya hata verirse ana ekranı bozma)
    saatlik = {}
    saatlik_istno = merkez.get("saatlikTahminIstNo")
    if saatlik_istno is not None:
        try:
            st_yanit = _mgm_get_json("tahminler/saatlik", params={"istno": saatlik_istno})
            if isinstance(st_yanit, list) and st_yanit:
                saatlik = st_yanit[0]
        except Exception:
            saatlik = {}

    return merkez, sondurum, gunluk, saatlik


# --- ANA ARAYÜZ SINIFI ---
class HavaDurumuUygulamasi:
    def __init__(self, root):
        self.root = root
        self.root.title("Hava Durumu · MGM")
        self.root.configure(bg=BG_ANA)
        self.root.geometry("412x860")
        self.root.minsize(320, 560)

        self.font_adi = en_iyi_font(self.root)
        self._sorgu_aktif = False
        self._aktif_veri = None  # (merkez, sondurum, gunluk, saatlik)
        self._aktif_il_adi = ""
        self._aktif_overlay = None
        self._menu_popup = None

        son_il, kayitli = ayarlari_yukle()
        self.kayitli_iller = kayitli

        self._dokunma = {
            "x0": 0, "y0": 0, "son_y": 0, "son_x": 0,
            "mod": None, "saatlik_mi": False, "suruklendi": False,
            "hedef_cb": None,
        }
        self._saatlik_canvas = None
        self._saatlik_offset = 0.0
        self._saatlik_max_offset = 0.0
        self._render_planli = None
        self._son_genislik = 412
        self._olcek = 1.0
        self._son_bos_hata = None

        self._ana_iskelet_olustur()

        if son_il:
            self.il_yukle(son_il)
        else:
            self._bos_ekran_goster()

    def _olcek_guncelle(self, genislik):
        self._olcek = max(1.0, min(genislik / 412.0, 2.2))

    def _px(self, deger):
        return int(round(deger * self._olcek))

    def _font(self, boyut=11, kalin=False):
        piksel = max(8, int(round(boyut * self._olcek)))
        return (self.font_adi, -piksel, "bold" if kalin else "normal")

    def _ekran_genisligi(self, min_gen=320):
        w_sc = self.sayfa_canvas.winfo_width() if hasattr(self, "sayfa_canvas") else 0
        w_rt = self.root.winfo_width()
        if w_sc > 100:
            return max(min_gen, w_sc)
        if w_rt > 100:
            return max(min_gen, w_rt)
        return max(min_gen, self._son_genislik)

    def _ana_iskelet_olustur(self):
        self.ust_bar = tk.Canvas(
            self.root, height=self._px(72), bg=BG_ANA, highlightthickness=0, bd=0
        )
        self.ust_bar.pack(fill="x")
        self.ust_bar.bind("<Configure>", lambda e: self._ust_bar_ciz())
        self.ust_bar.bind("<ButtonRelease-1>", self._ust_bar_tiklandi)

        self.sayfa_canvas = tk.Canvas(
            self.root, bg=BG_ANA, highlightthickness=0, bd=0
        )
        self.sayfa_canvas.pack(fill="both", expand=True)

        self.kart_container = tk.Frame(self.sayfa_canvas, bg=BG_ANA)
        self.container_id = self.sayfa_canvas.create_window(
            (0, 0), window=self.kart_container, anchor="nw"
        )
        self.kart_container.bind(
            "<Configure>",
            lambda e: self.sayfa_canvas.configure(
                scrollregion=self.sayfa_canvas.bbox("all")
            ),
        )
        self.sayfa_canvas.bind("<Configure>", self._pencere_boyut_degisti)

        self.root.bind_all("<MouseWheel>", self._fare_kaydir)
        self.root.bind_all("<Button-4>", lambda e: self._sayfa_adim(-0.07))
        self.root.bind_all("<Button-5>", lambda e: self._sayfa_adim(0.07))

    def _pencere_boyut_degisti(self, event):
        yeni_w = max(300, event.width)
        self.sayfa_canvas.itemconfig(self.container_id, width=yeni_w)
        if abs(yeni_w - self._son_genislik) > 6:
            self._son_genislik = yeni_w
            self._olcek_guncelle(yeni_w)
            if self._render_planli:
                self.root.after_cancel(self._render_planli)
            if self._aktif_veri:
                self._render_planli = self.root.after(120, self._paneli_yeniden_ciz)
            elif self._aktif_overlay is None:
                self._render_planli = self.root.after(
                    120, lambda: self._bos_ekran_goster(self._son_bos_hata)
                )

    def _sayfa_adim(self, delta_oran):
        if self._aktif_overlay is not None:
            return
        bbox = self.sayfa_canvas.bbox("all")
        if not bbox:
            return
        toplam = bbox[3] - bbox[1]
        if toplam <= self.sayfa_canvas.winfo_height():
            return
        ilk, _ = self.sayfa_canvas.yview()
        self.sayfa_canvas.yview_moveto(max(0.0, min(1.0, ilk + delta_oran)))

    def _fare_kaydir(self, event):
        if self._aktif_overlay is not None:
            return
        self._sayfa_adim(-0.07 if event.delta > 0 else 0.07)

    # --- DOKUNMATİK KAYDIRMA & TIKLAMA SİSTEMİ ---
    def _widget_dokunma_bagla(self, widget, saatlik_mi=False, tap_cb=None):
        widget.bind(
            "<ButtonPress-1>",
            lambda e, sm=saatlik_mi, cb=tap_cb: self._dokunma_baslat(e, sm, cb),
            add="+",
        )
        widget.bind("<B1-Motion>", self._dokunma_hareket, add="+")
        widget.bind("<ButtonRelease-1>", self._dokunma_bitir, add="+")

    def _dokunma_baslat(self, event, saatlik_mi=False, tap_cb=None):
        self._menu_kapat()
        self._dokunma = {
            "x0": event.x_root,
            "y0": event.y_root,
            "son_x": event.x_root,
            "son_y": event.y_root,
            "mod": None,
            "saatlik_mi": saatlik_mi,
            "suruklendi": False,
            "hedef_cb": tap_cb,
        }

    def _dokunma_hareket(self, event):
        d = self._dokunma
        dx_toplam = event.x_root - d["x0"]
        dy_toplam = event.y_root - d["y0"]
        dx = d["son_x"] - event.x_root
        dy = d["son_y"] - event.y_root
        d["son_x"] = event.x_root
        d["son_y"] = event.y_root

        if d["mod"] is None:
            if abs(dx_toplam) > 8 or abs(dy_toplam) > 8:
                d["suruklendi"] = True
                if d["saatlik_mi"] and abs(dx_toplam) > abs(dy_toplam) * 1.1:
                    d["mod"] = "h_saatlik"
                else:
                    d["mod"] = "v_sayfa"
            else:
                return

        if d["mod"] == "h_saatlik" and self._saatlik_canvas is not None:
            self._saatlik_kaydir(dx)
        elif d["mod"] == "v_sayfa":
            bbox = self.sayfa_canvas.bbox("all")
            if not bbox:
                return
            toplam = bbox[3] - bbox[1]
            gorunen = self.sayfa_canvas.winfo_height()
            if toplam <= gorunen:
                return
            ilk, _ = self.sayfa_canvas.yview()
            yeni = ilk + (dy / float(toplam))
            self.sayfa_canvas.yview_moveto(max(0.0, min(1.0, yeni)))

    def _dokunma_bitir(self, event):
        d = self._dokunma
        cb = d.get("hedef_cb")
        suruklendi = d.get("suruklendi", False)
        d["mod"] = None
        d["hedef_cb"] = None
        if not suruklendi and cb is not None:
            cb(event)

    def _saatlik_kaydir(self, dx):
        if self._saatlik_canvas is None or self._saatlik_max_offset <= 0:
            return
        yeni = max(0.0, min(self._saatlik_max_offset, self._saatlik_offset + dx))
        fark = yeni - self._saatlik_offset
        if abs(fark) > 0.1:
            self._saatlik_offset = yeni
            self._saatlik_canvas.move("kaydir", -fark, 0)

    # --- ÜST BAR (+ ve ⋮) ---
    def _ust_bar_ciz(self, mesaj=None, mesaj_renk=YAZI_IKINCIL):
        c = self.ust_bar
        w_c = c.winfo_width()
        w = max(300, w_c if w_c > 100 else self._son_genislik)
        self._olcek_guncelle(w)
        s = self._olcek
        h = self._px(72)
        mevcut_h = int(float(c.cget("height") or 0))
        if mevcut_h != h:
            c.configure(height=h)
        c.delete("all")
        yildiz_serp(c, w, h, seed=101, adet=14, zemin=BG_ANA, boyut_max=1.3 * s)

        if self._aktif_veri:
            merkez, sondurum, _, _ = self._aktif_veri
            il = merkez.get("il", "")
            ilce = merkez.get("ilce", "")
            baslik = ilce if (ilce and normalize_et(ilce) != normalize_et(il)) else il
            anlik_s = gecerli_sayi(sondurum.get("sicaklik"))
            anlik_k = sondurum.get("hadiseKodu", "")
            olcum = olcum_zamani_formatla(sondurum.get("veriZamani"))
            parcalar = []
            if anlik_s is not None:
                parcalar.append(f"{round(anlik_s)}°")
            if anlik_k:
                parcalar.append(hadise_aciklama(anlik_k))
            if olcum:
                parcalar.append(olcum)
            alt_metin = "  ·  ".join(parcalar) if parcalar else "Kaynak: mgm.gov.tr"
        else:
            baslik = self._aktif_il_adi or "Hava Durumu"
            alt_metin = "Meteoroloji Genel Müdürlüğü (mgm.gov.tr)"

        if mesaj:
            alt_metin = mesaj
            alt_renk = mesaj_renk
        else:
            alt_renk = YAZI_IKINCIL

        baslik_boyut = 20 if len(baslik) <= 14 else (17 if len(baslik) <= 20 else 15)
        c.create_text(
            self._px(20), self._px(26), text=baslik, anchor="w",
            fill=YAZI_ANA, font=self._font(baslik_boyut, True)
        )
        c.create_text(
            self._px(21), self._px(52), text=alt_metin, anchor="w",
            fill=alt_renk, font=self._font(9),
            width=max(self._px(140), w - self._px(114)),
        )

        # '+' Butonu
        px, py = w - self._px(66), self._px(34)
        kol = self._px(10)
        c.create_line(
            px - kol, py, px + kol, py,
            fill=YAZI_ANA, width=max(1.5, 2.0 * s), capstyle="round"
        )
        c.create_line(
            px, py - kol, px, py + kol,
            fill=YAZI_ANA, width=max(1.5, 2.0 * s), capstyle="round"
        )

        # '⋮' Menü Butonu
        mx = w - self._px(26)
        nr = 2.2 * s
        for dy in (-self._px(7), 0, self._px(7)):
            c.create_oval(
                mx - nr, py + dy - nr, mx + nr, py + dy + nr,
                fill=YAZI_ANA, outline=""
            )

    def _ust_bar_tiklandi(self, event):
        w_c = self.ust_bar.winfo_width()
        w = max(300, w_c if w_c > 100 else self._son_genislik)
        if event.x >= w - self._px(46):
            self._menu_toggle()
        elif event.x >= w - self._px(92):
            self._menu_kapat()
            self._il_arama_ac()
        else:
            self._menu_kapat()

    # --- ⋮ AÇILIR MENÜ ---
    def _menu_toggle(self):
        if self._menu_popup is not None:
            self._menu_kapat()
            return
        popup = tk.Frame(
            self.root,
            bg="#1C2436",
            highlightbackground="#334155",
            highlightthickness=1,
            padx=self._px(4),
            pady=self._px(4),
        )
        popup.place(relx=1.0, x=-self._px(12), y=self._px(66), anchor="ne")
        self._menu_popup = popup

        secenekler = [
            ("Yenile", self._yenile),
            ("İl Ekle / Değiştir", self._il_arama_ac),
            ("5 Günlük Ayrıntılar", self._bes_gun_detay_ac),
            ("Kaynak ve Bilgi", self._bilgi_ekrani_ac),
        ]
        for yazi, komut in secenekler:
            btn = tk.Label(
                popup,
                text=yazi,
                bg="#1C2436",
                fg=YAZI_ANA,
                font=self._font(11),
                anchor="w",
                padx=self._px(14),
                pady=self._px(10),
                width=19,
            )
            btn.pack(fill="x")
            btn.bind(
                "<ButtonRelease-1>",
                lambda e, k=komut: (self._menu_kapat(), k()),
            )

    def _menu_kapat(self):
        if self._menu_popup is not None:
            self._menu_popup.destroy()
            self._menu_popup = None

    def _yenile(self):
        if self._aktif_il_adi:
            self.il_yukle(self._aktif_il_adi)
        else:
            self._il_arama_ac()

    # --- İÇERİK TEMİZLEME & BOŞ EKRAN ---
    def _icerigi_temizle(self):
        self._saatlik_canvas = None
        self._saatlik_offset = 0.0
        for w in self.kart_container.winfo_children():
            w.destroy()
        self.sayfa_canvas.yview_moveto(0.0)

    def _bos_ekran_goster(self, hata_mesaji=None):
        self._render_planli = None
        self._son_bos_hata = hata_mesaji
        self._icerigi_temizle()
        gen = self._ekran_genisligi(min_gen=300)
        self._olcek_guncelle(gen)
        s = self._olcek
        self._ust_bar_ciz(
            mesaj=hata_mesaji if hata_mesaji else None,
            mesaj_renk=YAZI_HATA if hata_mesaji else YAZI_IKINCIL,
        )
        kw = gen - self._px(24)
        kh = self._px(344 if hata_mesaji else 332)

        cv = tk.Canvas(
            self.kart_container, width=kw, height=kh,
            bg=BG_ANA, highlightthickness=0, bd=0
        )
        cv.pack(fill="x", padx=self._px(12), pady=self._px(18))
        yildiz_serp(cv, kw, kh, seed=202, adet=28, zemin=BG_ANA, boyut_max=1.6 * s)
        yuvarlak_dikdortgen(
            cv, 2, 2, kw - 2, kh - 2, r=self._px(24),
            fill=BG_KART, outline=BG_KART_BORDER, width=max(1.0, 1.2 * s)
        )
        yildiz_serp(
            cv, kw - self._px(12), kh - self._px(12),
            seed=203, adet=18, zemin=BG_KART, boyut_max=1.2 * s
        )

        hava_ikonu_konumlu_ciz(
            cv, kw / 2, self._px(92), "PB", is_day=1, bg=BG_KART, size=self._px(76)
        )
        cv.create_text(
            kw / 2, self._px(160), text="Tahmin için bir il seçin",
            fill=YAZI_ANA, font=self._font(15, True)
        )
        cv.create_text(
            kw / 2, self._px(200),
            text="Veriler doğrudan Meteoroloji Genel Müdürlüğü'nden\n(mgm.gov.tr) çekilir. Sağ üstteki + simgesine\nveya aşağıdaki butona dokunun.",
            fill=YAZI_IKINCIL, font=self._font(10), justify="center",
            width=kw - self._px(44),
        )

        bx1, by1, bx2, by2 = self._px(28), self._px(256), kw - self._px(28), self._px(304)
        yuvarlak_dikdortgen(
            cv, bx1, by1, bx2, by2, r=self._px(24),
            fill=BG_PILL, outline="#3B475E", width=max(1.0, 1.0 * s)
        )
        cv.create_text(
            kw / 2, (by1 + by2) / 2, text="İl Ekle / Ara",
            fill=YAZI_ANA, font=self._font(13, True)
        )

        if hata_mesaji:
            cv.create_text(
                kw / 2, self._px(326), text=hata_mesaji,
                fill=YAZI_HATA, font=self._font(9), width=kw - self._px(40)
            )

        cv.bind("<ButtonRelease-1>", lambda e: self._il_arama_ac())

        hizli_cerceve = tk.Frame(self.kart_container, bg=BG_ANA, padx=self._px(14))
        hizli_cerceve.pack(fill="x", pady=(self._px(4), self._px(16)))
        tk.Label(
            hizli_cerceve, text="HIZLI SEÇİM", bg=BG_ANA, fg=YAZI_SOLUK,
            font=self._font(9, True), anchor="w"
        ).pack(fill="x", pady=(0, self._px(8)))

        satir = None
        for idx, il in enumerate(HIZLI_ILLER):
            if idx % 3 == 0:
                satir = tk.Frame(hizli_cerceve, bg=BG_ANA)
                satir.pack(fill="x", pady=self._px(4))
            btn = tk.Label(
                satir, text=il, bg=BG_KART, fg=YAZI_BASLIK,
                font=self._font(11), padx=self._px(12), pady=self._px(10),
                highlightbackground=BG_KART_BORDER, highlightthickness=1,
            )
            btn.pack(side="left", fill="x", expand=True, padx=self._px(4))
            btn.bind("<ButtonRelease-1>", lambda e, sec=il: self.il_yukle(sec))

    # --- VERİ YÜKLEME ---
    def il_yukle(self, il_adi):
        il = str(il_adi).strip()
        if not il or self._sorgu_aktif:
            return
        self._menu_kapat()
        self._overlay_kapat()
        self._aktif_il_adi = il
        self._sorgu_aktif = True
        self._ust_bar_ciz(
            mesaj=f"'{il}' için mgm.gov.tr verisi alınıyor...", mesaj_renk=VURGU_MAVI
        )

        is_parcacigi = threading.Thread(
            target=self._arka_planda_getir, args=(il,), daemon=True
        )
        is_parcacigi.start()

    def _arka_planda_getir(self, il):
        try:
            merkez, sondurum, gunluk, saatlik = hava_verisi_getir(il)
            if not merkez:
                self.root.after(
                    0,
                    lambda: self._hata_goster(
                        f"'{il}' MGM listesinde bulunamadı. İl adını kontrol edin."
                    ),
                )
                return
            self.root.after(
                0, lambda: self._veri_geldi(merkez, sondurum, gunluk, saatlik)
            )
        except (PermissionError, RuntimeError) as e:
            self.root.after(0, lambda hata=e: self._hata_goster(str(hata)))
        except requests.exceptions.Timeout:
            self.root.after(
                0, lambda: self._hata_goster("Meteoroloji sunucusu yanıt vermedi (zaman aşımı).")
            )
        except requests.exceptions.ConnectionError:
            self.root.after(
                0, lambda: self._hata_goster("İnternet bağlantısı veya mgm.gov.tr erişimi kurulamadı.")
            )
        except ValueError:
            self.root.after(
                0, lambda: self._hata_goster("MGM servisinden geçersiz veri formatı döndü.")
            )
        except Exception as e:
            self.root.after(0, lambda hata=e: self._hata_goster(f"Beklenmeyen hata: {hata}"))

    def _hata_goster(self, mesaj):
        self._sorgu_aktif = False
        if self._aktif_veri:
            self._ust_bar_ciz(mesaj=mesaj, mesaj_renk=YAZI_HATA)
        else:
            self._bos_ekran_goster(hata_mesaji=mesaj)

    def _veri_geldi(self, merkez, sondurum, gunluk, saatlik):
        self._sorgu_aktif = False
        self._aktif_veri = (merkez, sondurum or {}, gunluk or {}, saatlik or {})
        il_ad = merkez.get("ilce") or merkez.get("il") or self._aktif_il_adi
        if merkez.get("il") and normalize_et(merkez.get("ilce", "")) == normalize_et(merkez.get("il", "")):
            il_ad = merkez.get("il")
        self._aktif_il_adi = il_ad

        if not any(normalize_et(x) == normalize_et(il_ad) for x in self.kayitli_iller):
            self.kayitli_iller.insert(0, il_ad)
            self.kayitli_iller = self.kayitli_iller[:12]
        ayarlari_kaydet(il_ad, self.kayitli_iller)

        self._paneli_yeniden_ciz()

    # --- ANA DASHBOARD ÇİZİMİ ---
    def _paneli_yeniden_ciz(self):
        self._render_planli = None
        if not self._aktif_veri:
            return
        merkez, sondurum, gunluk, saatlik = self._aktif_veri
        gen = self._ekran_genisligi(min_gen=320)
        self._olcek_guncelle(gen)
        self._ust_bar_ciz()
        self._icerigi_temizle()

        pad_x = self._px(12)
        kart_w = gen - pad_x * 2

        simdi_dt = datetime.now()
        dogus_h, batis_h = gun_dogumu_batimi_hesapla(
            merkez.get("enlem"), merkez.get("boylam"), simdi_dt.date()
        )
        su_an_gunduz = gunduz_mu_kontrol(simdi_dt, dogus_h, batis_h)
        anlik_sic = gecerli_sayi(sondurum.get("sicaklik"))
        gunler = gunluk_tahmin_ayikla(gunluk)
        saatlik_noktalar = saatlik_tahmin_ayikla(saatlik, sondurum, merkez, simdi_dt)

        # 1) 5 GÜNLÜK TAHMİN KARTI
        self._gunluk_ozet_kart_olustur(
            kart_w, gunler, anlik_sic, sondurum.get("hadiseKodu", ""), su_an_gunduz
        )

        # 2) 24-SAATLİK TAHMİN EĞRİ KARTI
        self._saatlik_kart_olustur(kart_w, saatlik_noktalar)

        # 3) 2×2 GÖSTERGE KARTLARI
        gap = self._px(12)
        kare_w = (kart_w - gap) // 2

        uv_deger = (
            gecerli_sayi(sondurum.get("uv"))
            or gecerli_sayi(sondurum.get("uvIndex"))
            or gecerli_sayi(sondurum.get("uvIndeksi"))
        )
        basinc = gecerli_sayi(sondurum.get("denizIndirgenmisBasinc"))
        if basinc is None:
            basinc = gecerli_sayi(sondurum.get("aktuelBasinc"))
        nem = gecerli_sayi(sondurum.get("nem"))
        ruzgar_hiz = gecerli_sayi(sondurum.get("ruzgarHiz"))
        ruzgar_yon = gecerli_sayi(sondurum.get("ruzgarYon"))

        hissedilen_mgm = gecerli_sayi(sondurum.get("hissedilenSicaklik"))
        if hissedilen_mgm is None and saatlik_noktalar:
            for p in saatlik_noktalar:
                if p.get("hissedilen") is not None:
                    hissedilen_mgm = p.get("hissedilen")
                    break
        if hissedilen_mgm is not None:
            hissedilen = hissedilen_mgm
            hissedilen_hesap = False
        else:
            hissedilen = hissedilen_sicaklik_hesapla(anlik_sic, nem, ruzgar_hiz)
            hissedilen_hesap = True

        satir1 = tk.Frame(self.kart_container, bg=BG_ANA)
        satir1.pack(fill="x", padx=pad_x, pady=(0, gap))
        self._sol_ust_gauge_kart(satir1, kare_w, uv_deger, basinc).pack(side="left")
        self._nem_kart(satir1, kare_w, nem).pack(side="right")

        satir2 = tk.Frame(self.kart_container, bg=BG_ANA)
        satir2.pack(fill="x", padx=pad_x, pady=(0, gap))
        self._hissedilen_kart(satir2, kare_w, hissedilen, hissedilen_hesap).pack(side="left")
        self._ruzgar_pusula_kart(satir2, kare_w, ruzgar_hiz, ruzgar_yon).pack(side="right")

        # 4) 3. SATIR: Gün Döngüsü + Yağış
        satir3 = tk.Frame(self.kart_container, bg=BG_ANA)
        satir3.pack(fill="x", padx=pad_x, pady=(0, self._px(8)))
        self._gun_dongusu_kart(satir3, kare_w, dogus_h, batis_h, simdi_dt).pack(side="left")
        self._yagis_kart(satir3, kare_w, sondurum).pack(side="right")

        olcum_str = olcum_zamani_formatla(sondurum.get("veriZamani"))
        alt_yazi = "Kaynak: mgm.gov.tr"
        if olcum_str:
            alt_yazi += f"  ·  Ölçüm: {olcum_str}"
        alt_yazi += "  ·  Yenilemek için dokun"

        footer = tk.Label(
            self.kart_container,
            text=alt_yazi,
            bg=BG_ANA,
            fg=YAZI_SOLUK,
            font=self._font(8),
            pady=self._px(12),
        )
        footer.pack(fill="x")
        self._widget_dokunma_bagla(footer, tap_cb=lambda e: self._yenile())

    # --- KART 1: 5 GÜNLÜK TAHMİN ÖZETİ ---
    def _gunluk_ozet_kart_olustur(self, w, gunler, anlik_sic, anlik_kod, su_an_gunduz):
        s = self._olcek
        gosterilecek = gunler[:3]
        satir_h = self._px(46)
        baslik_h = self._px(50)
        buton_h = self._px(62)
        h = baslik_h + max(1, len(gosterilecek)) * satir_h + buton_h + self._px(10)

        cv = tk.Canvas(
            self.kart_container, width=w, height=h,
            bg=BG_ANA, highlightthickness=0, bd=0
        )
        cv.pack(padx=self._px(12), pady=(self._px(2), self._px(12)))

        yildiz_serp(cv, w, h, seed=11, adet=10, zemin=BG_ANA, boyut_max=1.2 * s)
        yuvarlak_dikdortgen(
            cv, 1, 1, w - 1, h - 1, r=self._px(24),
            fill=BG_KART, outline=BG_KART_BORDER, width=max(1.0, 1.1 * s)
        )
        yildiz_serp(
            cv, w - self._px(16), h - self._px(16),
            seed=12, adet=14, zemin=BG_KART, boyut_max=1.1 * s
        )

        gun_sayisi = len(gunler) if gunler else 5
        dar_mi = w < self._px(340)
        takvim_rozet_ciz(cv, self._px(30), self._px(29), r=self._px(10))
        cv.create_text(
            self._px(49), self._px(29), text=f"{gun_sayisi} günlük tahmin", anchor="w",
            fill=YAZI_ANA, font=self._font(12 if dar_mi else 13, True)
        )
        cv.create_text(
            w - self._px(22), self._px(29), text="Daha fazla ayrıntı ▸", anchor="e",
            fill=YAZI_BASLIK, font=self._font(9 if dar_mi else 10)
        )

        if not gosterilecek:
            cv.create_text(
                w / 2, baslik_h + self._px(24),
                text="Bu merkez için günlük tahmin verisi alınamadı.",
                fill=YAZI_IKINCIL, font=self._font(10)
            )
        else:
            tum_min = [g["min"] for g in gunler if g["min"] is not None]
            tum_max = [g["max"] for g in gunler if g["max"] is not None]
            h_min = min(tum_min) if tum_min else 0.0
            h_max = max(tum_max) if tum_max else 25.0

            bar_x2 = w - self._px(64)
            bar_x1 = max(self._px(168), w - self._px(172))
            ikon_x = min(bar_x1 - self._px(62), int(w * 0.43))

            for idx, gun in enumerate(gosterilecek):
                cy = baslik_h + idx * satir_h + satir_h / 2.0
                gun_ad, _ = gun_etiketi(gun["tarih"], idx, kisa=True)

                cv.create_text(
                    self._px(22), cy, text=gun_ad, anchor="w",
                    fill=YAZI_ANA, font=self._font(13, True)
                )

                if idx == 0 and anlik_kod:
                    ikon_kod = anlik_kod
                    gunduz_ikon = su_an_gunduz
                else:
                    ikon_kod = gun["hadise"]
                    gunduz_ikon = 1

                hava_ikonu_konumlu_ciz(
                    cv, ikon_x, cy, ikon_kod, is_day=gunduz_ikon,
                    bg=BG_KART, size=self._px(30)
                )

                mn_txt = f"{round(gun['min'])}°" if gun["min"] is not None else "--"
                mx_txt = f"{round(gun['max'])}°" if gun["max"] is not None else "--"
                cv.create_text(
                    bar_x1 - self._px(12), cy, text=mn_txt, anchor="e",
                    fill=YAZI_ANA, font=self._font(12, True)
                )
                yatay_gradyan_bar_ciz(
                    cv, bar_x1, bar_x2, cy,
                    gun["min"], gun["max"], h_min, h_max,
                    anlik=(anlik_sic if idx == 0 else None),
                    kalinlik=max(4, round(6 * s)),
                    olcek=s,
                )
                cv.create_text(
                    w - self._px(22), cy, text=mx_txt, anchor="e",
                    fill=YAZI_ANA, font=self._font(12, True)
                )

                if idx < len(gosterilecek) - 1:
                    cv.create_line(
                        self._px(22), cy + satir_h / 2.0,
                        w - self._px(22), cy + satir_h / 2.0,
                        fill="#1F283A", width=max(1, round(1 * s))
                    )

        by1 = h - buton_h - self._px(4)
        by2 = h - self._px(18)
        yuvarlak_dikdortgen(
            cv, self._px(18), by1, w - self._px(18), by2,
            r=self._px(24), fill=BG_PILL, outline="#394458", width=max(1.0, 1.0 * s)
        )
        cv.create_text(
            w / 2, (by1 + by2) / 2,
            text=f"{gun_sayisi} günlük hava durumu tahmini",
            fill=YAZI_ANA, font=self._font(13, True)
        )

        self._widget_dokunma_bagla(cv, tap_cb=lambda e: self._bes_gun_detay_ac())

    # --- KART 2: 24-SAATLİK TAHMİN (YATAY KAYDIRILABİLİR EĞRİ) ---
    def _saatlik_kart_olustur(self, w, noktalar):
        s = self._olcek
        h = self._px(232)
        dis_cerceve = tk.Frame(self.kart_container, bg=BG_ANA, width=w, height=h)
        dis_cerceve.pack(padx=self._px(12), pady=(0, self._px(12)))
        dis_cerceve.pack_propagate(False)

        arka = tk.Canvas(
            dis_cerceve, width=w, height=h, bg=BG_ANA, highlightthickness=0, bd=0
        )
        arka.place(x=0, y=0, relwidth=1.0, relheight=1.0)
        yildiz_serp(arka, w, h, seed=21, adet=10, zemin=BG_ANA, boyut_max=1.2 * s)
        yuvarlak_dikdortgen(
            arka, 1, 1, w - 1, h - 1, r=self._px(24),
            fill=BG_KART, outline=BG_KART_BORDER, width=max(1.0, 1.1 * s)
        )
        yildiz_serp(
            arka, w - self._px(14), h - self._px(14),
            seed=22, adet=16, zemin=BG_KART, boyut_max=1.1 * s
        )

        arka.create_text(
            self._px(20), self._px(24), text="24-saatlik tahmin", anchor="w",
            fill=YAZI_IKINCIL, font=self._font(12, True)
        )
        if len(noktalar) >= 2:
            arka.create_text(
                w - self._px(20), self._px(24), text="kaydır →", anchor="e",
                fill=YAZI_SOLUK, font=self._font(9)
            )
        self._widget_dokunma_bagla(arka, saatlik_mi=False)

        if len(noktalar) < 2:
            arka.create_text(
                w / 2, h / 2 + self._px(12),
                text="Bu merkez için saatlik tahmin verisi\nMGM servisinden alınamadı.",
                fill=YAZI_IKINCIL, font=self._font(10), justify="center"
            )
            return

        grafik_w = w - self._px(8)
        grafik_h = h - self._px(48)
        sc = tk.Canvas(
            dis_cerceve, width=grafik_w, height=grafik_h,
            bg=BG_KART, highlightthickness=0, bd=0
        )
        sc.place(x=self._px(4), y=self._px(40))
        self._saatlik_canvas = sc

        sutun_w = self._px(96)
        sol_pad = self._px(56)
        sag_pad = self._px(56)
        toplam_w = max(grafik_w, sol_pad + sag_pad + (len(noktalar) - 1) * sutun_w)
        self._saatlik_offset = 0.0
        self._saatlik_max_offset = max(0.0, float(toplam_w - grafik_w))

        yildiz_serp(
            sc, toplam_w, grafik_h, seed=25, adet=18,
            zemin=BG_KART, boyut_max=1.0 * s, tags=("kaydir",)
        )

        sicakliklar = [p["sicaklik"] for p in noktalar]
        s_min = min(sicakliklar)
        s_max = max(sicakliklar)
        s_aralik = max(s_max - s_min, 2.0)

        egri_ust = 38.0 * s
        egri_alt = 82.0 * s
        xy = []
        for idx, p in enumerate(noktalar):
            px = sol_pad + idx * sutun_w
            oran = (p["sicaklik"] - s_min) / s_aralik
            py = egri_alt - oran * (egri_alt - egri_ust)
            xy.append((px, py))

        spline = catmull_rom_egri(xy, adim=12)

        # Eğri altında yumuşak dolgu şeridi
        poligon = (
            [(spline[0][0], egri_alt + 8 * s)]
            + spline
            + [(spline[-1][0], egri_alt + 8 * s)]
        )
        duz_poly = [coord for pt in poligon for coord in pt]
        sc.create_polygon(
            duz_poly, fill=renk_karistir(BG_KART, VURGU_YESIL, 0.07),
            outline="", tags=("kaydir",)
        )

        for i in range(len(spline) - 1):
            x1, y1 = spline[i]
            x2, y2 = spline[i + 1]
            oran_y = (egri_alt - ((y1 + y2) / 2.0)) / max(1.0, egri_alt - egri_ust)
            tahmini_sic = s_min + max(0.0, min(1.0, oran_y)) * s_aralik
            c_renk = sicaklik_rengi(max(tahmini_sic, 8.0) if s_max >= 12 else tahmini_sic)
            sc.create_line(
                x1, y1, x2, y2,
                fill=renk_karistir(BG_KART, c_renk, 0.35),
                width=5.5 * s, capstyle="round", tags=("kaydir",)
            )
            sc.create_line(
                x1, y1, x2, y2,
                fill=c_renk, width=2.8 * s, capstyle="round", tags=("kaydir",)
            )

        for p, (px, py) in zip(noktalar, xy):
            ozel = p.get("ozel")
            if ozel in ("Gün doğumu", "Gün batımı"):
                sc.create_text(
                    px, py - self._px(17), text=ozel,
                    fill=YAZI_ANA, font=self._font(9, True), tags=("kaydir",)
                )
            else:
                sc.create_text(
                    px, py - self._px(17), text=f"{round(p['sicaklik'])}°",
                    fill=YAZI_ANA, font=self._font(12, True), tags=("kaydir",)
                )

            if ozel == "simdi":
                r_dis, r_ic = 5.5 * s, 3.6 * s
                sc.create_oval(
                    px - r_dis, py - r_dis, px + r_dis, py + r_dis,
                    fill=renk_karistir(BG_KART, "#FFFFFF", 0.30),
                    outline="", tags=("kaydir",)
                )
                sc.create_oval(
                    px - r_ic, py - r_ic, px + r_ic, py + r_ic,
                    fill="#FFFFFF", outline="", tags=("kaydir",)
                )

            hava_ikonu_konumlu_ciz(
                sc, px, self._px(114), p.get("hadise", ""),
                is_day=p.get("is_day", 1), bg=BG_KART,
                size=self._px(28), tags=("kaydir",)
            )

            r_hiz = p.get("ruzgar_hiz")
            r_txt = f"{tr_sayi(r_hiz, 1)}km/s" if r_hiz is not None else "--"
            sc.create_text(
                px, self._px(142), text=r_txt,
                fill=YAZI_BASLIK, font=self._font(9), tags=("kaydir",)
            )
            sc.create_text(
                px, self._px(164), text=p.get("etiket", ""),
                fill=YAZI_IKINCIL, font=self._font(9), tags=("kaydir",)
            )

        self._widget_dokunma_bagla(sc, saatlik_mi=True)

    # --- 2×2 GÖSTERGE KARTLARI ---
    def _kare_kart_zemin(self, parent, w, h=172, seed=40):
        s = self._olcek
        cv = tk.Canvas(parent, width=w, height=h, bg=BG_ANA, highlightthickness=0, bd=0)
        yildiz_serp(cv, w, h, seed=seed, adet=8, zemin=BG_ANA, boyut_max=1.1 * s)
        yuvarlak_dikdortgen(
            cv, 1, 1, w - 1, h - 1, r=self._px(24),
            fill=BG_KART, outline=BG_KART_BORDER, width=max(1.0, 1.1 * s)
        )
        yildiz_serp(
            cv, w - self._px(12), h - self._px(12),
            seed=seed + 1, adet=10, zemin=BG_KART, boyut_max=1.0 * s
        )
        self._widget_dokunma_bagla(cv, saatlik_mi=False)
        return cv

    def _gauge_geometri(self, w, taban_r=34):
        if w < self._px(165):
            return w - self._px(48), self._px(124), self._px(min(taban_r, 29))
        return w - self._px(58), self._px(124), self._px(taban_r)

    def _sol_ust_gauge_kart(self, parent, w, uv_deger, basinc):
        """MGM UV döndürürse UV; döndürmezse aynı gökkuşağı göstergeyle Basınç."""
        s = self._olcek
        h = self._px(172)
        cv = self._kare_kart_zemin(parent, w, h, seed=41)
        gx, gy, gr = self._gauge_geometri(w, 34)
        gokkusagi = ["#4ADE80", "#FACC15", "#FB923C", "#F43F5E", "#A855F7"]

        if uv_deger is not None:
            baslik = "UV"
            if uv_deger <= 2:
                durum = "Zayıf"
            elif uv_deger <= 5:
                durum = "Orta"
            elif uv_deger <= 7:
                durum = "Yüksek"
            else:
                durum = "Çok Yük."
            merkez_yazi = f"{round(uv_deger)}"
            oran = max(0.0, min(1.0, uv_deger / 11.0))
        else:
            baslik = "Basınç"
            if basinc is None:
                durum = "--"
                merkez_yazi = "--"
                oran = 0.0
            else:
                if basinc < 1005:
                    durum = "Alçak"
                elif basinc > 1022:
                    durum = "Yüksek"
                else:
                    durum = "Normal"
                merkez_yazi = f"{round(basinc)}"
                oran = max(0.0, min(1.0, (basinc - 980.0) / 60.0))

        dar_mi = w < self._px(165)
        cv.create_text(
            self._px(20), self._px(26), text=baslik, anchor="w",
            fill=YAZI_IKINCIL, font=self._font(12, True)
        )
        cv.create_text(
            self._px(20), self._px(58), text=durum, anchor="w",
            fill=YAZI_ANA, font=self._font(14 if dar_mi else 17, True)
        )
        if uv_deger is None and basinc is not None:
            cv.create_text(
                self._px(21), self._px(82), text="hPa", anchor="w",
                fill=YAZI_SOLUK, font=self._font(9)
            )

        gradyan_yay_ciz(
            cv, gx, gy, gr, 6.2 * s, gokkusagi,
            baslangic=225.0, tarama=270.0, oran=1.0
        )
        if basinc is not None or uv_deger is not None:
            aci = 225.0 - oran * 270.0
            dx, dy = yay_noktasi(gx, gy, gr, aci)
            nokta_renk = coklu_renk_gecisi(gokkusagi, oran)
            r_dis, r_ic = 6.2 * s, 4.4 * s
            cv.create_oval(
                dx - r_dis, dy - r_dis, dx + r_dis, dy + r_dis,
                fill=BG_KART, outline=""
            )
            cv.create_oval(
                dx - r_ic, dy - r_ic, dx + r_ic, dy + r_ic,
                fill=nokta_renk, outline="#FFFFFF", width=max(1, round(1 * s))
            )

        cv.create_text(
            gx, gy + self._px(1), text=merkez_yazi,
            fill=YAZI_ANA, font=self._font(11 if len(merkez_yazi) >= 4 else 15, True)
        )
        return cv

    def _nem_kart(self, parent, w, nem):
        s = self._olcek
        h = self._px(172)
        cv = self._kare_kart_zemin(parent, w, h, seed=51)
        gx, gy, gr = self._gauge_geometri(w, 34)

        cv.create_text(
            self._px(20), self._px(26), text="Nem", anchor="w",
            fill=YAZI_IKINCIL, font=self._font(12, True)
        )
        nem_metin = f"%{round(nem)}" if nem is not None else "--"
        cv.create_text(
            self._px(20), self._px(58), text=nem_metin, anchor="w",
            fill=YAZI_ANA, font=self._font(18, True)
        )

        gradyan_yay_ciz(
            cv, gx, gy, gr, 6.2 * s, [BG_TRACK, BG_TRACK],
            baslangic=225.0, tarama=270.0, oran=1.0
        )
        if nem is not None:
            oran = max(0.0, min(1.0, nem / 100.0))
            gradyan_yay_ciz(
                cv, gx, gy, gr, 6.4 * s, ["#38BDF8", "#0EA5E9"],
                baslangic=225.0, tarama=270.0, oran=oran
            )

        su_damlasi_ciz(
            cv, gx, gy + self._px(1),
            size=self._px(22 if gr >= self._px(32) else 19), renk="#29B6F6"
        )
        return cv

    def _hissedilen_kart(self, parent, w, hissedilen, hesaplanan=False):
        s = self._olcek
        h = self._px(172)
        cv = self._kare_kart_zemin(parent, w, h, seed=61)
        gx, gy, gr = self._gauge_geometri(w, 34)

        cv.create_text(
            self._px(20), self._px(26), text="Hissedilen", anchor="w",
            fill=YAZI_IKINCIL, font=self._font(12, True)
        )
        h_txt = f"{round(hissedilen)}°" if hissedilen is not None else "--"
        cv.create_text(
            self._px(20), self._px(58), text=h_txt, anchor="w",
            fill=YAZI_ANA, font=self._font(19, True)
        )
        if hesaplanan and hissedilen is not None:
            cv.create_text(
                self._px(21), self._px(82), text="hesaplanan", anchor="w",
                fill=YAZI_SOLUK, font=self._font(8)
            )

        renkler = ["#3B82F6", "#22D3EE", "#4ADE80", "#FACC15", "#FB923C", "#EF4444"]
        gradyan_yay_ciz(
            cv, gx, gy, gr, 6.2 * s, renkler,
            baslangic=225.0, tarama=270.0, oran=1.0
        )

        if hissedilen is not None:
            oran = max(0.0, min(1.0, (hissedilen - (-15.0)) / 60.0))
            aci = 225.0 - oran * 270.0
            nx, ny = yay_noktasi(gx, gy, gr - 2 * s, aci)
            bx, by = yay_noktasi(gx, gy, 10 * s, aci + 180)
            cv.create_line(bx, by, nx, ny, fill="#FFFFFF", width=2.8 * s, capstyle="round")
            nr = 4.5 * s
            cv.create_oval(
                gx - nr, gy - nr, gx + nr, gy + nr,
                fill="#FFFFFF", outline=BG_KART, width=max(1.0, 1.2 * s)
            )
        return cv

    def _ruzgar_pusula_kart(self, parent, w, ruzgar_hiz, ruzgar_yon):
        s = self._olcek
        h = self._px(172)
        cv = self._kare_kart_zemin(parent, w, h, seed=71)
        gx, gy, gr = self._gauge_geometri(w, 41)
        gy -= self._px(2)

        yon_baslik = ruzgar_yonu_tam(ruzgar_yon, ruzgar_hiz)
        cv.create_text(
            self._px(20), self._px(26), text=yon_baslik, anchor="w",
            fill=YAZI_IKINCIL, font=self._font(12, True)
        )
        hiz_metin = tr_sayi(ruzgar_hiz, 1) if ruzgar_hiz is not None else "--"
        cv.create_text(
            self._px(20), self._px(58), text=hiz_metin, anchor="w",
            fill=YAZI_ANA, font=self._font(18, True)
        )

        cv.create_oval(
            gx - gr, gy - gr, gx + gr, gy + gr,
            fill="#111722", outline="#283244", width=max(1.0, 1.0 * s)
        )
        for deg in range(0, 360, 10):
            rad = math.radians(deg)
            uzunluk = (6.0 if deg % 90 == 0 else (4.2 if deg % 30 == 0 else 2.8)) * s
            r_dis = gr - 2 * s
            r_ic = r_dis - uzunluk
            x1 = gx + r_ic * math.sin(rad)
            y1 = gy - r_ic * math.cos(rad)
            x2 = gx + r_dis * math.sin(rad)
            y2 = gy - r_dis * math.cos(rad)
            renk = "#64748B" if deg % 90 == 0 else "#334155"
            cv.create_line(x1, y1, x2, y2, fill=renk, width=max(1.0, 1.1 * s))

        harf_r = gr - self._px(13)
        for harf, deg in (("K", 0), ("D", 90), ("G", 180), ("B", 270)):
            rad = math.radians(deg)
            hx = gx + harf_r * math.sin(rad)
            hy = gy - harf_r * math.cos(rad)
            cv.create_text(hx, hy, text=harf, fill="#94A3B8", font=self._font(7, True))

        if ruzgar_yon is not None:
            rad = math.radians(ruzgar_yon)
            ox = gx + (gr - 4 * s) * math.sin(rad)
            oy = gy - (gr - 4 * s) * math.cos(rad)
            rad_k = rad + math.pi
            ux = gx + (gr - 3 * s) * math.sin(rad_k)
            uy = gy - (gr - 3 * s) * math.cos(rad_k)
            ok_sol_x = gx + (gr - 11 * s) * math.sin(rad_k - 0.22)
            ok_sol_y = gy - (gr - 11 * s) * math.cos(rad_k - 0.22)
            ok_sag_x = gx + (gr - 11 * s) * math.sin(rad_k + 0.22)
            ok_sag_y = gy - (gr - 11 * s) * math.cos(rad_k + 0.22)

            cv.create_line(ox, oy, ux, uy, fill="#1D4ED8", width=2.0 * s)
            r_o = 3.6 * s
            cv.create_oval(
                ox - r_o, oy - r_o, ox + r_o, oy + r_o,
                fill="#111722", outline="#38BDF8", width=1.8 * s
            )
            cv.create_polygon(
                ux, uy, ok_sol_x, ok_sol_y, ok_sag_x, ok_sag_y,
                fill="#38BDF8", outline=""
            )

        cv.create_oval(
            gx - 17 * s, gy - 10 * s, gx + 17 * s, gy + 10 * s,
            fill="#111722", outline=""
        )
        cv.create_text(gx, gy, text="km/s", fill=YAZI_ANA, font=self._font(8, True))
        return cv

    # --- 3. SATIR: GÜN DÖNGÜSÜ + YAĞIŞ ---
    def _gun_dongusu_kart(self, parent, w, dogus_h, batis_h, simdi_dt):
        s = self._olcek
        h = self._px(150)
        cv = self._kare_kart_zemin(parent, w, h, seed=81)
        dar_mi = w < self._px(160)
        cv.create_text(
            self._px(20), self._px(24), text="Gün döngüsü", anchor="w",
            fill=YAZI_IKINCIL, font=self._font(10 if dar_mi else 11, True)
        )

        if dogus_h is None or batis_h is None:
            cv.create_text(
                w / 2, h / 2 + self._px(10), text="Koordinat bilgisi yok",
                fill=YAZI_SOLUK, font=self._font(9)
            )
            return cv

        cx = w / 2.0
        cy = 96.0 * s
        rx = min(w * 0.36, 58.0 * s)
        ry = 34.0 * s

        cv.create_line(
            self._px(20), cy, w - self._px(20), cy,
            fill="#2A3346", width=max(1.0, 1.2 * s)
        )

        yay_pts = []
        for i in range(31):
            t = i / 30.0
            aci = math.pi * (1.0 - t)
            yay_pts.append((cx + rx * math.cos(aci), cy - ry * math.sin(aci)))
        for i in range(len(yay_pts) - 1):
            cv.create_line(
                yay_pts[i][0], yay_pts[i][1], yay_pts[i + 1][0], yay_pts[i + 1][1],
                fill="#374151", width=2.4 * s, capstyle="round"
            )

        su_saat = simdi_dt.hour + simdi_dt.minute / 60.0
        if dogus_h <= su_saat <= batis_h and batis_h > dogus_h:
            oran = (su_saat - dogus_h) / (batis_h - dogus_h)
            bitis = max(1, int(round(oran * 30)))
            for i in range(bitis):
                cv.create_line(
                    yay_pts[i][0], yay_pts[i][1], yay_pts[i + 1][0], yay_pts[i + 1][1],
                    fill="#FBBF24", width=2.8 * s, capstyle="round"
                )
            px, py = yay_pts[min(bitis, 30)]
            r_h, r_i = 8.0 * s, 4.5 * s
            cv.create_oval(
                px - r_h, py - r_h, px + r_h, py + r_h,
                fill=renk_karistir(BG_KART, "#FBBF24", 0.32), outline=""
            )
            cv.create_oval(
                px - r_i, py - r_i, px + r_i, py + r_i,
                fill="#FEF08A", outline=""
            )
        else:
            cv.create_text(
                cx, cy - self._px(16), text="Gece",
                fill=YAZI_SOLUK, font=self._font(8)
            )

        sure_dk = int(round(((batis_h - dogus_h) % 24.0) * 60))
        cv.create_text(
            w - self._px(18), self._px(24),
            text=f"{sure_dk // 60}s {sure_dk % 60:02d}dk",
            anchor="e", fill=YAZI_SOLUK, font=self._font(7 if dar_mi else 8)
        )

        cv.create_text(
            self._px(18), self._px(120),
            text=f"Doğuş {ondalik_saat_str(dogus_h)}",
            anchor="w", fill=YAZI_BASLIK, font=self._font(7 if dar_mi else 8, True)
        )
        cv.create_text(
            w - self._px(18), self._px(120),
            text=f"Batış {ondalik_saat_str(batis_h)}",
            anchor="e", fill=YAZI_BASLIK, font=self._font(7 if dar_mi else 8, True)
        )
        return cv

    def _yagis_kart(self, parent, w, sondurum):
        s = self._olcek
        h = self._px(150)
        cv = self._kare_kart_zemin(parent, w, h, seed=91)

        alanlar = [
            ("yagis24Saat", "Son 24 saat"),
            ("yagis12Saat", "Son 12 saat"),
            ("yagis6Saat", "Son 6 saat"),
            ("yagis1Saat", "Son 1 saat"),
            ("yagis00Now", "Gün içi"),
        ]
        deger, etiket = None, "MGM verisi yok"
        for anahtar, ad in alanlar:
            val = gecerli_sayi(sondurum.get(anahtar))
            if val is not None:
                deger, etiket = val, ad
                break

        cv.create_text(
            self._px(20), self._px(24), text="Yağış", anchor="w",
            fill=YAZI_IKINCIL, font=self._font(11, True)
        )
        if deger is not None:
            cv.create_text(
                self._px(20), self._px(62), text=f"{tr_sayi(deger, 1)}",
                anchor="w", fill=YAZI_ANA, font=self._font(20, True)
            )
            cv.create_text(
                self._px(21), self._px(88), text="mm", anchor="w",
                fill=YAZI_SOLUK, font=self._font(9)
            )
            oran = max(0.0, min(1.0, deger / 25.0))
            bx1, bx2, by = self._px(20), w - self._px(20), self._px(112)
            bar_w = max(4, round(6 * s))
            cv.create_line(bx1, by, bx2, by, fill=BG_TRACK, width=bar_w, capstyle="round")
            if oran > 0.01:
                cv.create_line(
                    bx1, by, bx1 + (bx2 - bx1) * oran, by,
                    fill=VURGU_MAVI, width=bar_w, capstyle="round"
                )
        else:
            cv.create_text(
                self._px(20), self._px(66), text="--", anchor="w",
                fill=YAZI_ANA, font=self._font(20, True)
            )
        cv.create_text(
            self._px(20), self._px(130), text=etiket, anchor="w",
            fill=YAZI_SOLUK, font=self._font(8)
        )
        return cv

    # --- OVERLAY YÖNETİMİ (Pydroid 3 uyumlu tek pencere içi ekranlar) ---
    def _overlay_kapat(self):
        if self._aktif_overlay is not None:
            self._aktif_overlay.destroy()
            self._aktif_overlay = None

    def _overlay_baslat(self, baslik):
        self._menu_kapat()
        self._overlay_kapat()
        gen = self._ekran_genisligi(min_gen=320)
        self._olcek_guncelle(gen)
        ov = tk.Frame(self.root, bg=BG_ANA)
        ov.place(relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)
        self._aktif_overlay = ov

        ust = tk.Frame(ov, bg=BG_UST, padx=self._px(10), pady=self._px(12))
        ust.pack(fill="x")

        geri = tk.Label(
            ust, text="←", bg=BG_UST, fg=YAZI_ANA,
            font=self._font(20, True), padx=self._px(10), pady=self._px(2)
        )
        geri.pack(side="left")
        geri.bind("<ButtonRelease-1>", lambda e: self._overlay_kapat())

        tk.Label(
            ust, text=baslik, bg=BG_UST, fg=YAZI_ANA,
            font=self._font(15, True), anchor="w"
        ).pack(side="left", padx=(self._px(6), 0), fill="x", expand=True)

        tk.Frame(ov, bg="#1F2937", height=max(1, round(1 * self._olcek))).pack(fill="x")
        return ov

    # --- EKRAN: İL EKLE / ARA / KAYITLI İLLER ---
    def _il_arama_ac(self):
        ov = self._overlay_baslat("İl Ekle / Değiştir")
        gen = self._ekran_genisligi(min_gen=320)
        govde = tk.Frame(ov, bg=BG_ANA, padx=self._px(16), pady=self._px(14))
        govde.pack(fill="both", expand=True)

        arama_satir = tk.Frame(govde, bg=BG_ANA)
        arama_satir.pack(fill="x", pady=(0, self._px(8)))

        kutu = tk.Frame(
            arama_satir, bg=BG_GIRIS,
            highlightbackground="#334155", highlightthickness=1,
            highlightcolor=VURGU_MAVI,
        )
        kutu.pack(side="left", fill="x", expand=True)

        var = tk.StringVar()
        entry = tk.Entry(
            kutu, textvariable=var, bg=BG_GIRIS, fg=YAZI_ANA,
            insertbackground=VURGU_MAVI, relief="flat", bd=0, font=self._font(13)
        )
        entry.pack(fill="x", padx=self._px(12), pady=self._px(10))

        def ara_tetik():
            sec = var.get().strip()
            if not sec:
                durum_lbl.configure(text="Lütfen bir il veya ilçe adı yazın.", fg=YAZI_HATA)
                return
            self.il_yukle(sec)

        entry.bind("<Return>", lambda e: ara_tetik())

        ara_btn = tk.Label(
            arama_satir, text="Ara", bg=VURGU_MAVI, fg="#07101B",
            font=self._font(12, True), padx=self._px(20), pady=self._px(10)
        )
        ara_btn.pack(side="right", padx=(self._px(10), 0))
        ara_btn.bind("<ButtonRelease-1>", lambda e: ara_tetik())

        durum_lbl = tk.Label(
            govde, text="İl veya ilçe adı yazıp arayın (ör. Sivas, Alanya).",
            bg=BG_ANA, fg=YAZI_IKINCIL, font=self._font(9), anchor="w",
            wraplength=max(self._px(200), gen - self._px(40)), justify="left",
        )
        durum_lbl.pack(fill="x", pady=(0, self._px(14)))

        tk.Label(
            govde, text="HIZLI İLLER", bg=BG_ANA, fg=YAZI_SOLUK,
            font=self._font(9, True), anchor="w"
        ).pack(fill="x", pady=(0, self._px(6)))

        satir = None
        for idx, il in enumerate(HIZLI_ILLER):
            if idx % 3 == 0:
                satir = tk.Frame(govde, bg=BG_ANA)
                satir.pack(fill="x", pady=self._px(3))
            chip = tk.Label(
                satir, text=il, bg=BG_KART, fg=YAZI_ANA,
                font=self._font(11), padx=self._px(8), pady=self._px(9),
                highlightbackground=BG_KART_BORDER, highlightthickness=1,
            )
            chip.pack(side="left", fill="x", expand=True, padx=self._px(3))
            chip.bind("<ButtonRelease-1>", lambda e, sec=il: self.il_yukle(sec))

        tk.Label(
            govde, text="KAYITLI İLLER", bg=BG_ANA, fg=YAZI_SOLUK,
            font=self._font(9, True), anchor="w"
        ).pack(fill="x", pady=(self._px(18), self._px(6)))

        kayit_cerceve = tk.Frame(govde, bg=BG_ANA)
        kayit_cerceve.pack(fill="both", expand=True)

        def kayitlari_ciz():
            for w in kayit_cerceve.winfo_children():
                w.destroy()
            if not self.kayitli_iller:
                tk.Label(
                    kayit_cerceve, text="Henüz kayıtlı il yok.",
                    bg=BG_ANA, fg=YAZI_SOLUK, font=self._font(10), anchor="w"
                ).pack(fill="x", pady=self._px(6))
                return
            for il in list(self.kayitli_iller):
                kart = tk.Frame(
                    kayit_cerceve, bg=BG_KART,
                    highlightbackground=BG_KART_BORDER, highlightthickness=1,
                    padx=self._px(14), pady=self._px(10),
                )
                kart.pack(fill="x", pady=self._px(4))
                lbl = tk.Label(
                    kart, text=il, bg=BG_KART, fg=YAZI_ANA,
                    font=self._font(12, True), anchor="w"
                )
                lbl.pack(side="left", fill="x", expand=True)
                lbl.bind("<ButtonRelease-1>", lambda e, sec=il: self.il_yukle(sec))

                sil = tk.Label(
                    kart, text="×", bg=BG_KART, fg=YAZI_IKINCIL,
                    font=self._font(15, True), padx=self._px(8)
                )
                sil.pack(side="right")

                def _sil(e, sec=il):
                    self.kayitli_iller = [x for x in self.kayitli_iller if x != sec]
                    ayarlari_kaydet(self._aktif_il_adi, self.kayitli_iller)
                    kayitlari_ciz()

                sil.bind("<ButtonRelease-1>", _sil)

        kayitlari_ciz()
        entry.focus_set()

    # --- EKRAN: 5 GÜNLÜK AYRINTILI TAHMİN ---
    def _bes_gun_detay_ac(self):
        if not self._aktif_veri:
            self._il_arama_ac()
            return
        merkez, sondurum, gunluk, _ = self._aktif_veri
        gunler = gunluk_tahmin_ayikla(gunluk)
        il = merkez.get("ilce") or merkez.get("il") or ""
        if merkez.get("il") and normalize_et(merkez.get("ilce", "")) == normalize_et(merkez.get("il", "")):
            il = merkez.get("il")

        ov = self._overlay_baslat(f"{il} · {len(gunler) or 5} Günlük")
        s = self._olcek
        sc = tk.Canvas(ov, bg=BG_ANA, highlightthickness=0, bd=0)
        sc.pack(fill="both", expand=True)
        icerik = tk.Frame(sc, bg=BG_ANA)
        cid = sc.create_window((0, 0), window=icerik, anchor="nw")
        icerik.bind("<Configure>", lambda e: sc.configure(scrollregion=sc.bbox("all")))
        sc.bind("<Configure>", lambda e: sc.itemconfig(cid, width=e.width))

        gen = self._ekran_genisligi(min_gen=320)
        kw = gen - self._px(24)
        anlik_sic = gecerli_sayi(sondurum.get("sicaklik"))

        tum_min = [g["min"] for g in gunler if g["min"] is not None]
        tum_max = [g["max"] for g in gunler if g["max"] is not None]
        h_min = min(tum_min) if tum_min else 0.0
        h_max = max(tum_max) if tum_max else 25.0

        for idx, gun in enumerate(gunler):
            gun_ad, tarih_kisa = gun_etiketi(gun["tarih"], idx, kisa=False)
            aciklama = hadise_aciklama(gun["hadise"])
            kh = self._px(126)
            cv = tk.Canvas(icerik, width=kw, height=kh, bg=BG_ANA, highlightthickness=0, bd=0)
            cv.pack(
                padx=self._px(12),
                pady=(self._px(10 if idx == 0 else 5), self._px(5)),
            )
            yuvarlak_dikdortgen(
                cv, 1, 1, kw - 1, kh - 1, r=self._px(22),
                fill=BG_KART_ACIK if idx == 0 else BG_KART,
                outline=(VURGU_MAVI if idx == 0 else BG_KART_BORDER),
                width=max(1.0, 1.2 * s),
            )

            hava_ikonu_konumlu_ciz(
                cv, self._px(38), self._px(42), gun["hadise"], is_day=1,
                bg=(BG_KART_ACIK if idx == 0 else BG_KART), size=self._px(44)
            )
            cv.create_text(
                self._px(74), self._px(29), text=f"{gun_ad}  ·  {tarih_kisa}", anchor="w",
                fill=YAZI_ANA, font=self._font(13, True)
            )
            cv.create_text(
                self._px(74), self._px(52), text=aciklama, anchor="w",
                fill=VURGU_MAVI, font=self._font(10, True)
            )

            mn_txt = f"{round(gun['min'])}°" if gun["min"] is not None else "--"
            mx_txt = f"{round(gun['max'])}°" if gun["max"] is not None else "--"
            cv.create_text(
                self._px(20), self._px(84), text=mn_txt, anchor="w",
                fill=YAZI_BASLIK, font=self._font(11, True)
            )
            yatay_gradyan_bar_ciz(
                cv, self._px(64), kw - self._px(64), self._px(84),
                gun["min"], gun["max"], h_min, h_max,
                anlik=(anlik_sic if idx == 0 else None),
                kalinlik=max(4, round(6 * s)),
                olcek=s,
            )
            cv.create_text(
                kw - self._px(20), self._px(84), text=mx_txt, anchor="e",
                fill=YAZI_ANA, font=self._font(11, True)
            )

            nem_txt = (
                f"Nem %{round(gun['nem_min'])} – %{round(gun['nem_max'])}"
                if (gun["nem_min"] is not None and gun["nem_max"] is not None)
                else "Nem: --"
            )
            r_hiz = gun["ruzgar_hiz"]
            r_yon = ruzgar_yonu_kisa(gun["ruzgar_yon"])
            r_txt = f"Rüzgar: {round(r_hiz)} km/s {r_yon}".strip() if r_hiz is not None else "Rüzgar: --"
            cv.create_text(
                self._px(20), self._px(108), text=nem_txt, anchor="w",
                fill=YAZI_IKINCIL, font=self._font(9)
            )
            cv.create_text(
                kw - self._px(20), self._px(108), text=r_txt, anchor="e",
                fill=YAZI_IKINCIL, font=self._font(9)
            )

            def _ov_press(e):
                self._ov_y = e.y_root

            def _ov_move(e):
                dy = self._ov_y - e.y_root
                self._ov_y = e.y_root
                bb = sc.bbox("all")
                if not bb:
                    return
                top = bb[3] - bb[1]
                if top > sc.winfo_height():
                    i0, _ = sc.yview()
                    sc.yview_moveto(max(0.0, min(1.0, i0 + dy / float(top))))

            cv.bind("<ButtonPress-1>", _ov_press)
            cv.bind("<B1-Motion>", _ov_move)

    # --- EKRAN: KAYNAK VE BİLGİ ---
    def _bilgi_ekrani_ac(self):
        ov = self._overlay_baslat("Kaynak ve Bilgi")
        gen = self._ekran_genisligi(min_gen=320)
        govde = tk.Frame(ov, bg=BG_ANA, padx=self._px(16), pady=self._px(16))
        govde.pack(fill="both", expand=True)

        kart = tk.Frame(
            govde, bg=BG_KART, highlightbackground=BG_KART_BORDER,
            highlightthickness=1, padx=self._px(16), pady=self._px(16)
        )
        kart.pack(fill="x")

        bilgi_metin = (
            "Veri Kaynağı: Meteoroloji Genel Müdürlüğü (mgm.gov.tr)\n"
            "Kullanılan uç noktalar: merkezler/iller, sondurumlar, "
            "tahminler/gunluk ve tahminler/saatlik.\n\n"
            "• Günlük tahmin: MGM il bazında 5 günlük sayısal veri sunar.\n"
            "• Saatlik tahmin: MGM 3'er saatlik tahmin aralıkları sunar.\n"
            "• Basınç / UV: MGM sondurumlar servisi UV indeksi döndürmezse "
            "sol üst gösterge otomatik olarak Basınç (hPa) gösterir.\n"
            "• Hissedilen sıcaklık: MGM döndürürse doğrudan onu alır; "
            "yoksa sıcaklık, nem ve rüzgardan meteorolojik formülle hesaplanır.\n"
            "• Gün doğumu / batımı: MGM istasyonunun enlem/boylam "
            "bilgisinden NOAA güneş denklemiyle (TSİ) hesaplanır."
        )
        if self._aktif_veri:
            merkez = self._aktif_veri[0]
            enlem = merkez.get("enlem")
            boylam = merkez.get("boylam")
            bilgi_metin += (
                f"\n\nAktif Merkez: {merkez.get('il', '')} / {merkez.get('ilce', '')}\n"
                f"Merkez ID: {merkez.get('merkezId', '-')}\n"
                f"Koordinat: {enlem if enlem is not None else '-'}, "
                f"{boylam if boylam is not None else '-'}"
            )

        sar_gen = max(self._px(240), gen - self._px(72))
        tk.Label(
            kart, text=bilgi_metin, bg=BG_KART, fg=YAZI_BASLIK,
            font=self._font(10), justify="left", anchor="w", wraplength=sar_gen
        ).pack(fill="x")


def main():
    root = tk.Tk()
    HavaDurumuUygulamasi(root)
    root.mainloop()


if __name__ == "__main__":
    main()
