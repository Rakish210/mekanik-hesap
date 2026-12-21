"""Koruma ve topraklama hesapları: sigorta/salter, kaçak akım, topraklama, paratoner, eş potansiyel ve yangın algılama/acil aydınlatma ön hesapları.

Dayanak: IEC 60364-4-41/4-43, IEC 62305, EN 54-14, EN 1838. Tüm fonksiyonlar ön hesaptir."""

import math

from mekanik_hesap import _veri
from mekanik_hesap._dogrulama import sonlu_sayi, sonuc_kontrol

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baskı teyidi ve proje onayı tamamlanmadı; üretim veya
# uygulama kararlarında kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).


# Sigorta/salter anma akım dizisi, A (pratik pano dizisi).
_ANMA = _veri.yukle("anma")


def sigorta_secimi(yuk_akim_a: float, tasima_akim_a: float | None = None) -> float:
    """Sigorta/salter secimi, A. Ib <= In sarti + standart dizi.

    IEC 60364-4-43 (Ib <= In <= Iz) esaslidir; Iz verilirse
    In <= Iz de saglanir, saglanmazsa ValueError verir.
    Trafolu salter acma egrisi (B/C/D) pano notunda seçilir
    [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    ib = sonlu_sayi(yuk_akim_a)
    if ib <= 0:
        raise ValueError("yük akimi pozitif olmalı")
    for anma in _ANMA:
        if anma >= ib:
            if tasima_akim_a is not None and anma > sonlu_sayi(tasima_akim_a):
                raise ValueError("In <= Iz saglanmiyor, kesit buyutulur")
            return sonlu_sayi(anma)
    raise ValueError("akım salter dizisini aşıyor")


def salter_ayari(trafo_kva: float, gerilim_v: float = 400.0) -> float:
    """Trafo AG ana salter akimi, A. In=tavan(S/(kok3 U)) standart dizi.

    IEC 60364-4-43 esaslı pratik ön seçim; ayarlanabilir acma egrisi
    selektivite etudunde teyit edilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    s = sonlu_sayi(trafo_kva)
    u = sonlu_sayi(gerilim_v)
    if s <= 0 or u <= 0:
        raise ValueError("girişler pozitif olmalı")
    ib = s * 1000.0 / (math.sqrt(3.0) * u)
    for anma in _ANMA:
        if anma >= ib:
            return sonlu_sayi(anma)
    raise ValueError("akım salter dizisini aşıyor")


def kacak_akim(kullanim: str = "priz") -> float:
    """Kaçak akım rölesi kademesi, mA. IEC 60364-4-41 esaslı pratik.

    30 mA değeri bazi son devrelerde ek koruma için yaygın bir gerekliliktir.
    300 mA değeri yalnızca bazi uygulamalarda yangın riskini azaltmaya yönelik
    seçilebilir; evrensel yangın koruma veya elektrik çarpmasına karşı ek koruma
    değeri değildir. RCD tipi (AC/A/F/B), seçicilik ve koruma amaci projede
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
        raise ValueError("kullanim priz/aydınlatma/ana/yangın/santiye olmalı")
    return tablo[key]


def topraklama_cubugu(
    zemin_ohm_m: float, boy_m: float = 3.0, cap_mm: float = 16.0
) -> float:
    """Tek dikey topraklama cubugu direnci, ohm (Dwight yaklaşımı).

    R = rho/(2*pi*L) * [ln(8L/d)-1]; d cubuk capidir.
    Homojen zemin varsayimi kullanilir; tabakali zemin, gomulme derinligi,
    elektrot geometrisi ve saha olcumuyle teyit gerekir. Bu yalnızca ön hesaptir.
    """
    rho = sonlu_sayi(zemin_ohm_m)
    l_m = sonlu_sayi(boy_m)
    d = sonlu_sayi(cap_mm) / 1000.0
    if rho <= 0 or l_m <= 0 or d <= 0 or d >= l_m:
        raise ValueError(
            "ozdirenc/uzunluk pozitif olmalı ve 0<çap<boy kosulu saglanmali"
        )
    # Tek dikey cubuk için yaygın Dwight yaklaşımı:
    # R = rho/(2*pi*L) * [ln(8L/d) - 1], d cubuk capidir.
    return sonuc_kontrol(
        rho / (2.0 * math.pi * l_m) * (math.log(8.0 * l_m / d) - 1.0),
        "topraklama cubugu direnci",
    )


def topraklama_elektrot(tek_direnc_ohm: float, hedef_ohm: float = 10.0) -> int:
    """Topraklama elektrot sayısı, adet. n=tavan(Rtek/Rhedef).

    Yalnızca cubuklar arası mesafe yaklaşık 4L'den büyük oldugunda
    Rtek/n yaklaşımı kabul edilebilir. Daha kısa aralikta karşılıklı
    etki direnci artirir; bu fonksiyon aralik/verim hesabini yapmaz.
    Ölçüm ve topraklama sistemi etüdü gerekir [STANDART-TEYIT].
    """
    r = sonlu_sayi(tek_direnc_ohm)
    hedef = sonlu_sayi(hedef_ohm)
    if r <= 0 or hedef <= 0:
        raise ValueError("direncler pozitif olmalı")
    return int(math.ceil(r / hedef))


def paratoner_yaricap(yukseklik_m: float, kure_m: float = 45.0) -> float:
    """Paratoner (yuvarlanan kure) koruma yaricapi, m.

    Rp=kok(2Rh-h2). Kure yaricapi koruma sinifina göre seçilir
    (ör. 20/30/45/60 m); IEC 62305-3:2024 aday kaynaktir. LPS sinifi,
    geometri ve ulusal benimseme/madde uygunlugu ayrıca teyit edilmelidir
    [STANDART-TEYIT].
    """
    h = sonlu_sayi(yukseklik_m)
    r = sonlu_sayi(kure_m)
    if h <= 0 or r <= 0 or h > r:
        raise ValueError("0 < h <= kure yaricapi olmalı")
    return math.sqrt(2.0 * r * h - h * h)


def es_potansiyel(ana_kesit_mm2: float) -> float:
    """Eş potansiyel baglanti kesiti, mm2. S/2, en az 6 mm2.

    IEC 60364-5-54 esaslı pratik; ana topraklama barasi projede
    teyit edilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    s = sonlu_sayi(ana_kesit_mm2)
    if s <= 0:
        raise ValueError("kesit pozitif olmalı")
    return max(6.0, s / 2.0)


def dedektor_sayisi(alan_m2: float, tip: str = "duman") -> int:
    """Dedektor adedi için kaba alan ön tahmini.

    60/30 m2 degerleri yalnızca degistirilebilir yazilim kabulleridir;
    EN 54-14'te tüm projelere uygulanabilen sabit dedektor kapsama alanlari
    olarak yorumlanamaz. Tavan yuksekligi/geometrisi, kirisler, hava akisi,
    engeller, dedektor tipi ve ulusal uygulama kurallariyla yerlesim yapilmalidir.
    """
    a = sonlu_sayi(alan_m2)
    if a <= 0:
        raise ValueError("alan pozitif olmalı")
    tablo = {"duman": 60.0, "isinim": 30.0, "kombine": 60.0}
    key = str(tip).lower()
    if key not in tablo:
        raise ValueError("tip duman/isinim/kombine olmalı")
    return int(math.ceil(a / tablo[key]))


def yangin_zon(alan_m2: float, zon_max_m2: float = 2000.0) -> int:
    """Yangın alarm zonu için kaba alan bolmesi.

    2000 m2 varsayimi degistirilebilir bir ön kabul olup tek basina EN 54-14
    uygunlugu veya zon tasarimi kaniti değildir. Cihaz/loop kapasitesi, kablo
    uzunlugu, kat/yangın bolmesi sinirlari ve alarm stratejisi kontrol edilmelidir.
    """
    a = sonlu_sayi(alan_m2)
    z = sonlu_sayi(zon_max_m2)
    if a <= 0 or z <= 0:
        raise ValueError("girişler pozitif olmalı")
    return int(math.ceil(a / z))


def acil_aydinlatma(
    alan_m2: float, lux: float = 1.0, armatur_lumen: float = 300.0, sure_h: float = 3.0
) -> tuple[int, float]:
    """Acil aydınlatma: (armatur_adet, akü_süre_h).

    Aydinlik EN 1838 esaslı pratik (kacis hatti 1 lx)
    [STANDART-TEYIT: EN 1838, EN 50172]; süre sinifi (1/3 h) projede seçilir. Yalnızca alan/lumen oranindan armatür yeri, kacis yolu fotometrisi, uniformluk, engeller ve isaretleme tasarimi cikartilamaz.
    """
    a = sonlu_sayi(alan_m2)
    e = sonlu_sayi(lux)
    f = sonlu_sayi(armatur_lumen)
    sure = sonlu_sayi(sure_h)
    if a <= 0 or e <= 0 or f <= 0 or sure <= 0:
        raise ValueError("girişler pozitif olmalı")
    return int(math.ceil(e * a / f)), sure
