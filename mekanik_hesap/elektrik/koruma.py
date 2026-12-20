"""Koruma ve topraklama hesaplari: sigorta/salter, kacak akim, topraklama, paratoner, es potansiyel ve yangin algilama/acil aydinlatma on hesaplari.

Dayanak: IEC 60364-4-41/4-43, IEC 62305, EN 54-14, EN 1838. Tum fonksiyonlar on hesaptir."""

import math

from mekanik_hesap._dogrulama import sonlu_sayi, sonuc_kontrol

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).


# Sigorta/salter anma akim dizisi, A (pratik pano dizisi).
_ANMA = (
    6,
    10,
    13,
    16,
    20,
    25,
    32,
    40,
    50,
    63,
    80,
    100,
    125,
    160,
    200,
    250,
    315,
    400,
    500,
    630,
    800,
    1000,
    1250,
    1600,
    2000,
    2500,
    3200,
    4000,
    5000,
    6300,
)


def sigorta_secimi(yuk_akim_a: float, tasima_akim_a: float | None = None) -> float:
    """Sigorta/salter secimi, A. Ib <= In sarti + standart dizi.

    IEC 60364-4-43 (Ib <= In <= Iz) esaslidir; Iz verilirse
    In <= Iz de saglanir, saglanmazsa ValueError verir.
    Trafolu salter acma egrisi (B/C/D) pano notunda secilir
    [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    ib = sonlu_sayi(yuk_akim_a)
    if ib <= 0:
        raise ValueError("yuk akimi pozitif olmali")
    for anma in _ANMA:
        if anma >= ib:
            if tasima_akim_a is not None and anma > sonlu_sayi(tasima_akim_a):
                raise ValueError("In <= Iz saglanmiyor, kesit buyutulur")
            return sonlu_sayi(anma)
    raise ValueError("akim salter dizisini asiyor")


def salter_ayari(trafo_kva: float, gerilim_v: float = 400.0) -> float:
    """Trafo AG ana salter akimi, A. In=tavan(S/(kok3 U)) standart dizi.

    IEC 60364-4-43 esasli pratik onsecim; ayarlanabilir acma egrisi
    selektivite etudunde teyit edilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    s = sonlu_sayi(trafo_kva)
    u = sonlu_sayi(gerilim_v)
    if s <= 0 or u <= 0:
        raise ValueError("girisler pozitif olmali")
    ib = s * 1000.0 / (math.sqrt(3.0) * u)
    for anma in _ANMA:
        if anma >= ib:
            return sonlu_sayi(anma)
    raise ValueError("akim salter dizisini asiyor")


def kacak_akim(kullanim: str = "priz") -> float:
    """Kacak akim rolesi kademesi, mA. IEC 60364-4-41 esasli pratik.

    30 mA degeri bazi son devrelerde ek koruma icin yaygin bir gerekliliktir.
    300 mA degeri yalnizca bazi uygulamalarda yangin riskini azaltmaya yonelik
    secilebilir; evrensel yangin koruma veya elektrik carpmasina karsi ek koruma
    degeri degildir. RCD tipi (AC/A/F/B), secicilik ve koruma amaci projede
    belirlenmelidir [STANDART-TEYIT].
    """
    tablo = {
        "priz": 30.0,
        "aydinlatma": 30.0,
        "ana": 300.0,
        "yangin": 300.0,
        "santiye": 30.0,
    }
    key = str(kullanim).lower()
    if key not in tablo:
        raise ValueError("kullanim priz/aydinlatma/ana/yangin/santiye olmali")
    return tablo[key]


def topraklama_cubugu(
    zemin_ohm_m: float, boy_m: float = 3.0, cap_mm: float = 16.0
) -> float:
    """Tek dikey topraklama cubugu direnci, ohm (Dwight yaklasimi).

    R = rho/(2*pi*L) * [ln(8L/d)-1]; d cubuk capidir.
    Homojen zemin varsayimi kullanilir; tabakali zemin, gomulme derinligi,
    elektrot geometrisi ve saha olcumuyle teyit gerekir. Bu yalnizca on hesaptir.
    """
    rho = sonlu_sayi(zemin_ohm_m)
    l_m = sonlu_sayi(boy_m)
    d = sonlu_sayi(cap_mm) / 1000.0
    if rho <= 0 or l_m <= 0 or d <= 0 or d >= l_m:
        raise ValueError(
            "ozdirenc/uzunluk pozitif olmali ve 0<cap<boy kosulu saglanmali"
        )
    # Tek dikey cubuk icin yaygin Dwight yaklasimi:
    # R = rho/(2*pi*L) * [ln(8L/d) - 1], d cubuk capidir.
    return sonuc_kontrol(
        rho / (2.0 * math.pi * l_m) * (math.log(8.0 * l_m / d) - 1.0),
        "topraklama cubugu direnci",
    )


def topraklama_elektrot(tek_direnc_ohm: float, hedef_ohm: float = 10.0) -> int:
    """Topraklama elektrot sayisi, adet. n=tavan(Rtek/Rhedef).

    Yalnizca cubuklar arasi mesafe yaklasik 4L'den buyuk oldugunda
    Rtek/n yaklasimi kabul edilebilir. Daha kisa aralikta karsilikli
    etki direnci artirir; bu fonksiyon aralik/verim hesabini yapmaz.
    Olcum ve topraklama sistemi etudu gerekir [STANDART-TEYIT].
    """
    r = sonlu_sayi(tek_direnc_ohm)
    hedef = sonlu_sayi(hedef_ohm)
    if r <= 0 or hedef <= 0:
        raise ValueError("direncler pozitif olmali")
    return int(math.ceil(r / hedef))


def paratoner_yaricap(yukseklik_m: float, kure_m: float = 45.0) -> float:
    """Paratoner (yuvarlanan kure) koruma yaricapi, m.

    Rp=kok(2Rh-h2). Kure yaricapi koruma sinifina gore secilir
    (or. 20/30/45/60 m); IEC 62305-3:2024 aday kaynaktir. LPS sinifi,
    geometri ve ulusal benimseme/madde uygunlugu ayrica teyit edilmelidir
    [STANDART-TEYIT].
    """
    h = sonlu_sayi(yukseklik_m)
    r = sonlu_sayi(kure_m)
    if h <= 0 or r <= 0 or h > r:
        raise ValueError("0 < h <= kure yaricapi olmali")
    return math.sqrt(2.0 * r * h - h * h)


def es_potansiyel(ana_kesit_mm2: float) -> float:
    """Es potansiyel baglanti kesiti, mm2. S/2, en az 6 mm2.

    IEC 60364-5-54 esasli pratik; ana topraklama barasi projede
    teyit edilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    s = sonlu_sayi(ana_kesit_mm2)
    if s <= 0:
        raise ValueError("kesit pozitif olmali")
    return max(6.0, s / 2.0)


def dedektor_sayisi(alan_m2: float, tip: str = "duman") -> int:
    """Dedektor adedi icin kaba alan on tahmini.

    60/30 m2 degerleri yalnizca degistirilebilir yazilim kabulleridir;
    EN 54-14'te tum projelere uygulanabilen sabit dedektor kapsama alanlari
    olarak yorumlanamaz. Tavan yuksekligi/geometrisi, kirisler, hava akisi,
    engeller, dedektor tipi ve ulusal uygulama kurallariyla yerlesim yapilmalidir.
    """
    a = sonlu_sayi(alan_m2)
    if a <= 0:
        raise ValueError("alan pozitif olmali")
    tablo = {"duman": 60.0, "isinim": 30.0, "kombine": 60.0}
    key = str(tip).lower()
    if key not in tablo:
        raise ValueError("tip duman/isinim/kombine olmali")
    return int(math.ceil(a / tablo[key]))


def yangin_zon(alan_m2: float, zon_max_m2: float = 2000.0) -> int:
    """Yangin alarm zonu icin kaba alan bolmesi.

    2000 m2 varsayimi degistirilebilir bir on kabul olup tek basina EN 54-14
    uygunlugu veya zon tasarimi kaniti degildir. Cihaz/loop kapasitesi, kablo
    uzunlugu, kat/yangin bolmesi sinirlari ve alarm stratejisi kontrol edilmelidir.
    """
    a = sonlu_sayi(alan_m2)
    z = sonlu_sayi(zon_max_m2)
    if a <= 0 or z <= 0:
        raise ValueError("girisler pozitif olmali")
    return int(math.ceil(a / z))


def acil_aydinlatma(
    alan_m2: float, lux: float = 1.0, armatur_lumen: float = 300.0, sure_h: float = 3.0
) -> tuple[int, float]:
    """Acil aydinlatma: (armatur_adet, aku_sure_h).

    Aydinlik EN 1838 esasli pratik (kacis hatti 1 lx)
    [STANDART-TEYIT: EN 1838, EN 50172]; sure sinifi (1/3 h) projede secilir. Yalnizca alan/lumen oranindan armatür yeri, kacis yolu fotometrisi, uniformluk, engeller ve isaretleme tasarimi cikartilamaz.
    """
    a = sonlu_sayi(alan_m2)
    e = sonlu_sayi(lux)
    f = sonlu_sayi(armatur_lumen)
    sure = sonlu_sayi(sure_h)
    if a <= 0 or e <= 0 or f <= 0 or sure <= 0:
        raise ValueError("girisler pozitif olmali")
    return int(math.ceil(e * a / f)), sure
