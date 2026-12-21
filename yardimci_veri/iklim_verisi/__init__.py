"""81 il merkezi için kış/yaz dış tasarım sıcaklıkları (°C).

Kaynak: MGM (2024) il merkezi tasarım sıcaklıkları; Emre Ekinci,
Gazi Üniversitesi Fen Bilimleri Enstitüsü, Yüksek Lisans Tezi (2024),
Çizelge 5.2 (kış) ve Çizelge 5.5 (yaz).
Değerler il merkezini temsil eder; ilçe/mahalle ve proje konumu için
yetkili meteoroloji/kurum verileriyle ayrıca teyit edilmelidir.
"""

# (kış_tasarım_C, yaz_tasarım_C, kaynak_notu)
_KAYNAK_NOTU = (
    "MGM (2024), il merkezi dış tasarım sıcaklıkları; Gazi Üniversitesi "
    "Yüksek Lisans Tezi (2024), Çizelge 5.2 ve 5.5. "
    "Proje konumuna göre teyit edilmelidir. [SEHIR-TEYIT]"
)

SEHIRLER = {
    "adana": (0, 38, _KAYNAK_NOTU),  # Adana
    "adiyaman": (-9, 38, _KAYNAK_NOTU),  # Adıyaman
    "afyonkarahisar": (-12, 34, _KAYNAK_NOTU),  # Afyonkarahisar
    "agri": (-24, 34, _KAYNAK_NOTU),  # Ağrı
    "amasya": (-12, 31, _KAYNAK_NOTU),  # Amasya
    "ankara": (-12, 35, _KAYNAK_NOTU),  # Ankara
    "antalya": (3, 39, _KAYNAK_NOTU),  # Antalya
    "artvin": (-9, 30, _KAYNAK_NOTU),  # Artvin
    "aydin": (-3, 39, _KAYNAK_NOTU),  # Aydın
    "balikesir": (-3, 38, _KAYNAK_NOTU),  # Balıkesir
    "bilecik": (-9, 34, _KAYNAK_NOTU),  # Bilecik
    "bingol": (-18, 33, _KAYNAK_NOTU),  # Bingöl
    "bitlis": (-15, 34, _KAYNAK_NOTU),  # Bitlis
    "bolu": (-15, 34, _KAYNAK_NOTU),  # Bolu
    "burdur": (-9, 36, _KAYNAK_NOTU),  # Burdur
    "bursa": (-6, 37, _KAYNAK_NOTU),  # Bursa
    "canakkale": (-3, 34, _KAYNAK_NOTU),  # Çanakkale
    "cankiri": (-15, 34, _KAYNAK_NOTU),  # Çankırı
    "corum": (-15, 29, _KAYNAK_NOTU),  # Çorum
    "denizli": (-6, 38, _KAYNAK_NOTU),  # Denizli
    "diyarbakir": (-9, 42, _KAYNAK_NOTU),  # Diyarbakır
    "edirne": (-9, 36, _KAYNAK_NOTU),  # Edirne
    "elazig": (-12, 38, _KAYNAK_NOTU),  # Elazığ
    "erzincan": (-18, 36, _KAYNAK_NOTU),  # Erzincan
    "erzurum": (-21, 31, _KAYNAK_NOTU),  # Erzurum
    "eskisehir": (-12, 34, _KAYNAK_NOTU),  # Eskişehir
    "gaziantep": (-9, 39, _KAYNAK_NOTU),  # Gaziantep
    "giresun": (-3, 29, _KAYNAK_NOTU),  # Giresun
    "gumushane": (-12, 33, _KAYNAK_NOTU),  # Gümüşhane
    "hakkari": (-24, 34, _KAYNAK_NOTU),  # Hakkari
    "hatay": (0, 37, _KAYNAK_NOTU),  # Hatay
    "isparta": (-9, 34, _KAYNAK_NOTU),  # Isparta
    "mersin": (3, 35, _KAYNAK_NOTU),  # Mersin
    "istanbul": (-3, 33, _KAYNAK_NOTU),  # İstanbul
    "izmir": (0, 37, _KAYNAK_NOTU),  # İzmir
    "kars": (-27, 30, _KAYNAK_NOTU),  # Kars
    "kastamonu": (-12, 34, _KAYNAK_NOTU),  # Kastamonu
    "kayseri": (-15, 36, _KAYNAK_NOTU),  # Kayseri
    "kirklareli": (-9, 35, _KAYNAK_NOTU),  # Kırklareli
    "kirsehir": (-12, 35, _KAYNAK_NOTU),  # Kırşehir
    "kocaeli": (-3, 36, _KAYNAK_NOTU),  # Kocaeli
    "konya": (-12, 34, _KAYNAK_NOTU),  # Konya
    "kutahya": (-12, 33, _KAYNAK_NOTU),  # Kütahya
    "malatya": (-12, 38, _KAYNAK_NOTU),  # Malatya
    "manisa": (-3, 40, _KAYNAK_NOTU),  # Manisa
    "kahramanmaras": (-9, 36, _KAYNAK_NOTU),  # Kahramanmaraş
    "mardin": (-6, 38, _KAYNAK_NOTU),  # Mardin
    "mugla": (-3, 37, _KAYNAK_NOTU),  # Muğla
    "mus": (-18, 32, _KAYNAK_NOTU),  # Muş
    "nevsehir": (-15, 28, _KAYNAK_NOTU),  # Nevşehir
    "nigde": (-15, 34, _KAYNAK_NOTU),  # Niğde
    "ordu": (-3, 30, _KAYNAK_NOTU),  # Ordu
    "rize": (-3, 30, _KAYNAK_NOTU),  # Rize
    "sakarya": (-3, 35, _KAYNAK_NOTU),  # Sakarya
    "samsun": (-3, 32, _KAYNAK_NOTU),  # Samsun
    "siirt": (-9, 40, _KAYNAK_NOTU),  # Siirt
    "sinop": (-3, 30, _KAYNAK_NOTU),  # Sinop
    "sivas": (-18, 33, _KAYNAK_NOTU),  # Sivas
    "tekirdag": (-6, 33, _KAYNAK_NOTU),  # Tekirdağ
    "tokat": (-15, 29, _KAYNAK_NOTU),  # Tokat
    "trabzon": (-3, 31, _KAYNAK_NOTU),  # Trabzon
    "tunceli": (-18, 37, _KAYNAK_NOTU),  # Tunceli
    "sanliurfa": (-6, 43, _KAYNAK_NOTU),  # Şanlıurfa
    "usak": (-9, 35, _KAYNAK_NOTU),  # Uşak
    "van": (-15, 33, _KAYNAK_NOTU),  # Van
    "yozgat": (-15, 32, _KAYNAK_NOTU),  # Yozgat
    "zonguldak": (-3, 32, _KAYNAK_NOTU),  # Zonguldak
    "aksaray": (-15, 34, _KAYNAK_NOTU),  # Aksaray
    "bayburt": (-15, 33, _KAYNAK_NOTU),  # Bayburt
    "karaman": (-12, 34, _KAYNAK_NOTU),  # Karaman
    "kirikkale": (-12, 35, _KAYNAK_NOTU),  # Kırıkkale
    "batman": (-9, 40, _KAYNAK_NOTU),  # Batman
    "sirnak": (-6, 34, _KAYNAK_NOTU),  # Şırnak
    "bartin": (-3, 31, _KAYNAK_NOTU),  # Bartın
    "ardahan": (-21, 27, _KAYNAK_NOTU),  # Ardahan
    "igdir": (-18, 36, _KAYNAK_NOTU),  # Iğdır
    "yalova": (-3, 33, _KAYNAK_NOTU),  # Yalova
    "karabuk": (-12, 32, _KAYNAK_NOTU),  # Karabük
    "kilis": (-6, 39, _KAYNAK_NOTU),  # Kilis
    "osmaniye": (-3, 38, _KAYNAK_NOTU),  # Osmaniye
    "duzce": (-15, 34, _KAYNAK_NOTU),  # Düzce
}


def _sehir_anahtari(sehir: str) -> str:
    """Türkçe il adını ASCII şehir anahtarına dönüştürür."""
    ad = str(sehir).strip().replace("İ", "i").replace("I", "i").lower()
    return ad.translate(str.maketrans("çğıöşü", "cgiosu"))


def sehirler() -> list[str]:
    """Kayıtlı 81 il merkezinin şehir anahtarlarını döndürür."""
    return sorted(SEHIRLER)


def tasarim_sicakligi(sehir: str) -> tuple[int | float, int | float, str]:
    """(kış_C, yaz_C, kaynak_notu) döner. Bilinmeyen şehir KeyError."""
    ad = _sehir_anahtari(sehir)
    if ad not in SEHIRLER:
        raise KeyError(f"kayıtlı şehir değil [SEHIR-TEYIT]: {sehir!r}")
    return SEHIRLER[ad]


def kis_tasarim(sehir: str) -> int | float:
    """Kış dış tasarım sıcaklığı, °C."""
    return tasarim_sicakligi(sehir)[0]


def yaz_tasarim(sehir: str) -> int | float:
    """Yaz dış tasarım sıcaklığı, °C."""
    return tasarim_sicakligi(sehir)[1]
