"""Kablo ve bara hesaplari: akim, kesit, gerilim dusumu, bakir agirligi, kablo tavasi ve bara.

Dayanak: IEC 60364-5-52 (kablo), IEC 60364 (gerilim dusumu). Tum fonksiyonlar on hesaptir."""

import math

from mekanik_hesap._dogrulama import sonlu_hepsi, sonlu_sayi, sonuc_kontrol, tam_sayi

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).


# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).


# Bakir iletken tasima akimi, A: PVC, 3 yuklu damar, 70 C iletken,
# 30 C hava / 20 C zemin referans kosullari. IEC 60364-5-52:2009+A1:2024
# Tablo B.52.4, referans doseme yontemi B2 (duvarda boru icinde cok damarlı kablo).
# Bu tek kolon yalnizca on secimdir; duzeltme katsayilari ve tesisat kosullari
# 523 ve Ek B tablolarina gore ayrica uygulanmalidir.
_KESIT_AKIM = (
    (1.5, 15.0),
    (2.5, 20.0),
    (4.0, 27.0),
    (6.0, 34.0),
    (10.0, 46.0),
    (16.0, 62.0),
    (25.0, 80.0),
    (35.0, 99.0),
    (50.0, 118.0),
    (70.0, 149.0),
    (95.0, 179.0),
    (120.0, 206.0),
    (150.0, 225.0),
    (185.0, 255.0),
    (240.0, 297.0),
    (300.0, 339.0),
)


_BAKIR_RHO = (
    0.0225  # ohm.mm2/m, bakır iletken normal servis sıcaklığı (IEC 60364-5-52:2009)
)


def yuk_akimi(
    guc_w: float, gerilim_v: float = 400.0, faz: int = 3, cosfi: float = 0.8
) -> float:
    """Yuk akimi, A. 1 faz: I=P/(U cos); 3 faz: I=P/(kok3 U cos).

    Guc donusumleri ve akim-sigorta bagintisi IEC 60364 esaslidir.
    """
    p = sonlu_sayi(guc_w)
    u = sonlu_sayi(gerilim_v)
    cosf = sonlu_sayi(cosfi)
    if p < 0 or u <= 0 or not (0 < cosf <= 1.0):
        raise ValueError("guc, gerilim ve cosfi gecerli olmali")
    phase = tam_sayi(faz, "faz")
    if phase == 1:
        return sonuc_kontrol(p / (u * cosf), "yuk akimi")
    if phase == 3:
        return sonuc_kontrol(p / (math.sqrt(3.0) * u * cosf), "yuk akimi")
    raise ValueError("faz 1 veya 3 olmali")


def kablo_kesit(akim_a: float) -> float:
    """Kablo kesit on secimi, mm2. Akimi karsilayan ilk B2 referans kesiti.

    Tasima akimi dizisi IEC 60364-5-52:2009+A1:2024 Tablo B.52.4,
    PVC/3 yüklü damar/B2 referans kosullariyla eslestirilir. Ortam sicakligi,
    gruplanma, doseme, toprak termal ozdirenci, harmonikler ve diger duzeltme
    katsayilari uygulanmadigindan bu tek basina kablo secimi degildir.
    Bu sonuc tek basina kesin kablo secimi degildir; doseme yontemi, ortam sicakligi,
    gruplanma, yalitim, gerilim dusumu ve kisa devre termik dayanimi ayrica kontrol edilir.
    """
    i = sonlu_sayi(akim_a)
    if i <= 0:
        raise ValueError("akim pozitif olmali")
    for kesit, kapasite in _KESIT_AKIM:
        if i <= kapasite:
            return sonlu_sayi(kesit)
    raise ValueError("akim tablo araligini asiyor")


def gerilim_dusumu(
    akim_a: float,
    uzunluk_m: float,
    kesit_mm2: float,
    gerilim_v: float = 400.0,
    faz: int = 3,
    cosfi: float = 0.8,
    reaktans_ohm_m: float = 0.00008,
) -> float:
    """Bakır kabloda gerilim düşümü, %.

    ΔU = b*I*L*(ρ1*cosφ/S + X*sinφ)
    b=2 (tek faz), b=√3 (dengeli üç faz). Tek fazda gerilim_v
    faz-nötr, üç fazda faz-faz gerilimidir.

    ρ1=0,0225 Ω·mm²/m: IEC 60364-5-52:2009 Ek G'deki bakır iletken
    normal servis sıcaklığı direnci (20 °C özdirencinin 1,25 katı).
    X varsayılanı 0,08 mΩ/m'dir; daha doğru kablo/yerleşim verisi varsa
    reaktans_ohm_m ile verilmelidir. 50 mm² altındaki yaygın kablolarda
    X çoğu uygulamada ihmal edilebilir; bu değer genel bir ön kabuldür.

    Varsayım: dengeli yük, sabit akım ve tek hat uzunluğu. Motor kalkışı,
    harmonikler, dengesizlik, paralel kablolar, gerçek iletken sıcaklığı,
    kablo gruplaması ve ulusal/proje gerilim sınırları ayrıca incelenir.
    Alüminyum iletken için kullanılmamalıdır.
    """
    i = sonlu_sayi(akim_a)
    l_m = sonlu_sayi(uzunluk_m)
    s = sonlu_sayi(kesit_mm2)
    u = sonlu_sayi(gerilim_v)
    cosf = sonlu_sayi(cosfi)
    x_ohm_m = sonlu_sayi(reaktans_ohm_m)
    phase_value = sonlu_sayi(faz)
    if not sonlu_hepsi(i, l_m, s, u, cosf, x_ohm_m, phase_value):
        raise ValueError("Girişler sonlu sayılar olmalıdır")
    if i < 0 or l_m < 0 or s <= 0 or u <= 0 or x_ohm_m < 0 or not (0 < cosf <= 1.0):
        raise ValueError(
            "Akım/uzunluk negatif olamaz; kesit/gerilim pozitif, cosφ (0,1], X >= 0 olmalıdır"
        )
    if not phase_value.is_integer() or int(phase_value) not in (1, 3):
        raise ValueError("faz 1 veya 3 tam sayısı olmalıdır")

    sin_phi = math.sqrt(max(1.0 - cosf**2, 0.0))
    impedance_term = _BAKIR_RHO * cosf / s + x_ohm_m * sin_phi
    phase_factor = 2.0 if int(phase_value) == 1 else math.sqrt(3.0)
    delta_u_v = phase_factor * i * l_m * impedance_term
    return sonuc_kontrol(delta_u_v / u * 100.0, "gerilim dusumu")


def bakir_agirlik(kesit_mm2: float, uzunluk_m: float, damar: int = 3) -> float:
    """Kablo bakir agirligi, kg. m=kesit L damar 8.96/1000.

    Kesif/metraj pratigidir [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    s = sonlu_sayi(kesit_mm2)
    l_m = sonlu_sayi(uzunluk_m)
    n = tam_sayi(damar, "damar")
    if s <= 0 or l_m < 0 or n <= 0:
        raise ValueError("girisler gecerli olmali")
    return sonuc_kontrol(s * l_m * n * 8.96 / 1000.0, "bakir agirlik")


def tava_doluluk(
    kablo_caplar_mm: list[float],
    tava_mm: float = 300.0,
    yukseklik_mm: float = 60.0,
    sinir: float = 0.4,
) -> float:
    """Kablo tavasi doluluk orani, %.

    sinir: izin verilen doluluk kesri (varsayilan %40). Bu sinir kod tarafinda
    uygulanir; asil kablo gruplama, isi dagilimi, montaj ve IEC 61537 uygunlugu
    proje/imalatci verileriyle ayrica kontrol edilmelidir.
    [STANDART-TEYIT: IEC 61537; baski/madde teyidi bekliyor]
    """
    caps = [sonlu_sayi(c) for c in kablo_caplar_mm]
    if not caps or any(c <= 0 for c in caps):
        raise ValueError("cap listesi gecerli olmali")
    w = sonlu_sayi(tava_mm)
    h = sonlu_sayi(yukseklik_mm)
    lim = sonlu_sayi(sinir)
    if not sonlu_hepsi(w, h, lim, *caps) or w <= 0 or h <= 0 or not (0 < lim <= 1.0):
        raise ValueError("tava olculeri ve sinir sonlu/gecerli olmali")
    kablo_alan = sum(math.pi * (c / 2.0) ** 2 for c in caps)
    doluluk = kablo_alan / (w * h)
    if doluluk > lim + 1e-12:
        raise ValueError(
            f"kablo tavasi dolulugu siniri asiyor: %{doluluk * 100.0:.2f} "
            f"> %{lim * 100.0:.2f}"
        )
    return doluluk * 100.0


def busbar_kesit(akim_a: float, yogunluk_a_mm2: float = 1.5) -> float:
    """Busbar kesiti, mm2. S=I/J. Bakir bara akim yogunlugu pratik
    kabul [STANDART-TEYIT: TS HD 60364, IEC 60364]; kisa devre dayanimi projede teyit edilir.
    """
    i = sonlu_sayi(akim_a)
    j = sonlu_sayi(yogunluk_a_mm2)
    if i <= 0 or j <= 0:
        raise ValueError("girisler pozitif olmali")
    return sonuc_kontrol(i / j, "bara kesiti")
