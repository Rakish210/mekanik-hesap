"""Doğalgaz hesap motoru: TTT, HBK-hiz, ısıl genleşme, konsol,
basın kaybı, boru çapı, sayaç, baca ve havalandırma menfezi,
alarm/selenoid zonu (docs/KATALOG.md 8. baslik).

Dayanak: TS 7363 (iç tesisat), TS 13384 (baca). Basın kaybı
Darcy-Weisbach ile gaz yoğunluğu üzerinden bulunur (fizik tabanlı;
colebrook modulu kullanılır). TTT/HBK-hiz/ısıl-genleşme/konsol
formülleri kaynak modülden alınmıştır.
"""

import math

from mekanik_hesap import colebrook
from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    pozitif_tam_sayi,
    sonlu_sayi,
    sonuc_sonlu,
    tam_sayi,
)

# V = Q_act/A: Q m3/h -> m3/s; A = pi*D^2/4 with D in mm.
# K0 = 4e6/(3600*pi), for P_abs in bar and D in mm.
_K0_HIZ = 4e6 / (3600.0 * math.pi)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baskı teyidi ve proje onayı tamamlanmadı; üretim veya
# uygulama kararlarında kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).


def ttt_toplam(
    kalemler: list[tuple[int | float, int | float]],
) -> tuple[float, list[float]]:
    """kalemler: [(birim_tuketim, adet), ...] -> (toplam, detay_list)"""
    detay: list[float] = []
    toplam = 0.0
    for sira, kalem in enumerate(kalemler, start=1):
        try:
            birim, adet = kalem
        except (TypeError, ValueError) as exc:
            raise ValueError(
                f"{sira}. kalem (birim_tuketim, adet) ikilisi olmalı"
            ) from exc
        birim_debi = negatif_olmayan(birim, f"{sira}. kalem birim tüketimi")
        sayi = tam_sayi(adet, f"{sira}. kalem adedi")
        if sayi < 0:
            raise ValueError("adet negatif olamaz")
        satir = sonuc_sonlu(birim_debi * sayi, "gaz kalem tüketimi")
        detay.append(satir)
        toplam = sonuc_sonlu(toplam + satir, "toplam gaz tüketimi")
    return toplam, detay


def _hiz_katsayisi(
    p_ref: float = 1.01325,
    t_ref_c: float = 0.0,
    t_gaz_c: float = 15.0,
) -> float:
    """V = katsayı * Q / (P_abs * D^2) icin katsayı (P_abs bar, D mm).

    Q_act = Q_ref * (p_ref / P_abs) * (T_gaz / T_ref) (ideal gaz, Kelvin).
    Varsayilan (p_ref=1,01325 bar, T_ref=0 C, T_gaz=15 C) muhafazakar
    katsayı 378,0 verir; Q 15 C referanslı ise t_ref_c=15 girilmelidir (~358,4).
    """
    reference_pressure = pozitif(p_ref, "p_ref")
    reference_temp = sonlu_sayi(t_ref_c, "t_ref_c")
    gas_temp = sonlu_sayi(t_gaz_c, "t_gaz_c")
    reference_kelvin = sonuc_sonlu(273.15 + reference_temp, "referans mutlak sıcaklık")
    gas_kelvin = sonuc_sonlu(273.15 + gas_temp, "gaz mutlak sıcaklığı")
    if reference_kelvin <= 0 or gas_kelvin <= 0:
        raise ValueError("referans ve gaz mutlak sicakliklari pozitif olmalı")
    ratio = sonuc_sonlu(gas_kelvin / reference_kelvin, "sıcaklık orani")
    return sonuc_sonlu(_K0_HIZ * reference_pressure * ratio, "gaz hiz katsayisi")


_KATSAYI_VARSAYILAN = _hiz_katsayisi()  # ~378,0


def hbk_hiz(
    Q: int | float,
    P: int | float,
    Dmm: int | float,
    *,
    p_ref: float = 1.01325,
    t_ref_c: float = 0.0,
    t_gaz_c: float = 15.0,
) -> float:
    """Hat ici gaz hızı, m/s; V = katsayı*Q/(D^2*P_abs).

    Q: debi (m3/h, referans koşullarında). P: mutlak basınç (bar).
    D: gerçek iç cap (mm). Referans kosullari ve gaz sıcaklığı anahtar parametrelerdir.
    """
    flow = negatif_olmayan(Q, "Q")
    pressure = pozitif(P, "P")
    diameter = pozitif(Dmm, "Dmm")
    coefficient = _hiz_katsayisi(p_ref, t_ref_c, t_gaz_c)
    velocity = coefficient * flow / pressure / diameter / diameter
    result = sonuc_sonlu(velocity, "gaz hat hızı")
    if flow > 0 and result <= 0:
        raise ValueError("gaz hat hızı sayısal hassasiyet araliginda sifira dustu")
    return result


def isil_genlesme(Lo: int | float, a: int | float, dT: int | float) -> float:
    """Isıl uzama, metre."""
    length = pozitif(Lo, "Lo")
    expansion = pozitif(a, "a")
    delta_t = sonlu_sayi(dT, "dT")
    return sonuc_sonlu(length * expansion * delta_t, "ısıl genleşme")


def konsol_pmax(
    A_cm2: int | float,
    D_cm: int | float,
    L_m: int | float,
    EF: int | float,
) -> float:
    """Konsol tasiyici yük, kg."""
    area = pozitif(A_cm2, "A_cm2")
    diameter = pozitif(D_cm, "D_cm")
    length = pozitif(L_m, "L_m")
    safety_factor = pozitif(EF, "EF")
    denominator = sonuc_sonlu(length * safety_factor, "konsol paydasi")
    if denominator <= 0:
        raise ValueError("konsol paydasi sayısal hassasiyet araliginda sifira dustu")
    numerator = sonuc_sonlu(885.0 * area * diameter, "konsol tasima payi")
    return sonuc_sonlu(numerator / denominator, "konsol tasima kapasitesi")


def konsol_guvenli_mi(F: int | float, Pmax: int | float) -> bool:
    """Tasiyici yük güvenlik taramasi; bu bir yapi tasarım kontrolu degildir."""
    load = negatif_olmayan(F, "F")
    capacity = pozitif(Pmax, "Pmax")
    return capacity > load


# Kuru hava yoğunluğu, kg/m3 (0 C, 101.325 kPa); doğalgaz bagil yoğunluğu ~0.6.
_RHO_HAVA = 1.293
_GAZ_BAGIL = 0.6
_G = 9.81


def gaz_yogunlugu(basinc_mbar: int | float) -> float:
    """Isletme basincinda gaz yoğunluğu, kg/m3 (izotermal ideal gaz)."""
    pressure = pozitif(basinc_mbar, "basinc_mbar")
    return sonuc_sonlu(
        _RHO_HAVA * _GAZ_BAGIL * (1013.25 + pressure) / 1013.25,
        "doğalgaz yoğunluğu",
    )


def basinc_kaybi(
    uzunluk_m: int | float,
    debi_m3h: int | float,
    cap_mm: int | float,
    basinc_mbar: int | float,
    puruzluluk_mm: int | float = 0.05,
    zeta: int | float = 2.0,
) -> float:
    """Boru basın kaybı, mbar. Darcy-Weisbach + colebrook surtunmesi.

    Düşük basincli dagitimda (dP/p <= %15) mean-yoğunluk yaklasimi kullanılır.
    Cikis basinci pozitif kalmazsa hata verilir. Standart ve proje kabulleri
    docs/STANDART-TEYIT.md dosyasinda izlenir.
    """
    length = negatif_olmayan(uzunluk_m, "uzunluk_m")
    flow = negatif_olmayan(debi_m3h, "debi_m3h")
    diameter = pozitif(cap_mm, "cap_mm")
    inlet_pressure = pozitif(basinc_mbar, "basinc_mbar")
    roughness = negatif_olmayan(puruzluluk_mm, "puruzluluk_mm")
    local_loss = negatif_olmayan(zeta, "zeta")
    if flow == 0:
        return 0.0

    density = gaz_yogunlugu(inlet_pressure)
    diameter_m = diameter / 1000.0
    operating_flow = sonuc_sonlu(
        flow / 3600.0 * 1013.25 / (1013.25 + inlet_pressure),
        "isletme debisi",
    )
    area = sonuc_sonlu(math.pi * diameter_m * diameter_m / 4.0, "boru kesit alani")
    if area <= 0:
        raise ValueError("boru kesit alani pozitif aralikta olmalı")
    velocity = sonuc_sonlu(operating_flow / area, "gaz boru hızı")
    viscosity = 1.1e-5  # doğalgaz dinamik viskozite, Pa.s (pratik)
    reynolds = sonuc_sonlu(
        colebrook.reynolds(density, velocity, diameter_m, viscosity), "Reynolds sayısı"
    )
    friction = sonuc_sonlu(
        colebrook.colebrook(reynolds, roughness / 1000.0, diameter_m),
        "Darcy surtunme katsayisi",
    )
    pressure_drop_pa = sonuc_sonlu(
        (friction * length / diameter_m + local_loss)
        * density
        * velocity
        * velocity
        / 2.0,
        "boru basınç kaybı",
    )
    pressure_drop_mbar = sonuc_sonlu(pressure_drop_pa / 100.0, "boru basınç kaybı mbar")
    if pressure_drop_mbar >= inlet_pressure:
        raise ValueError(
            "basınç kaybı giris basincini asiyor; cap veya debi yeniden boyutlandirilmali"
        )
    return pressure_drop_mbar


def boru_capi(
    debi_m3h: int | float,
    basinc_mbar: int | float,
    hiz_sinir_ms: float = 6.0,
) -> float:
    """Ön gaz boru çapı seçimi, mm; bir üst dizin çapına yuvarlanır.

    V = 378*Q/(P_abs*D²) bagintisina gore hiz sinirini saglayan çapı secer.
    Bu, basınç kaybı ve nihai tesisat tasariminin yerine gecmez.
    """
    flow = pozitif(debi_m3h, "debi_m3h")
    pressure = negatif_olmayan(basinc_mbar, "basinc_mbar")
    pressure_bar = sonuc_sonlu((1013.25 + pressure) / 1000.0, "mutlak basınç bar")
    velocity_limit = pozitif(hiz_sinir_ms, "hiz_sinir_ms")
    diameter = math.sqrt(_KATSAYI_VARSAYILAN * flow / pressure_bar / velocity_limit)
    diameter = sonuc_sonlu(diameter, "gerekli gaz boru çapı")
    if diameter <= 0:
        raise ValueError("gerekli gaz boru çapı sifirdan buyuk olmalı")
    for nominal_diameter in (15, 20, 25, 32, 40, 50, 65, 80, 100, 150, 200):
        if nominal_diameter >= diameter:
            return float(nominal_diameter)
    return float(math.ceil(diameter))


# Anma debisine gore sayaç sinifi (m3/h), pratik secim.
_SAYAC = (
    ("G4", 6.0),
    ("G6", 10.0),
    ("G10", 16.0),
    ("G16", 25.0),
    ("G25", 40.0),
    ("G40", 65.0),
    ("G65", 100.0),
    ("G100", 160.0),
)


def sayac_secimi(debi_m3h: int | float) -> str:
    """Sayaç sinifi secimi. Debiyi karsilayan ilk G sinifi doner."""
    flow = pozitif(debi_m3h, "debi_m3h")
    for sinif, qmaks in _SAYAC:
        if flow <= qmaks:
            return sinif
    raise ValueError("debi sayaç araligini asiyor")


def havalandirma_menfezi(guc_kw: int | float, katsayi_cm2_kw: float = 3.0) -> float:
    """Havalandırma menfez alani, cm2. A = P*k."""
    power = pozitif(guc_kw, "guc_kw")
    coefficient = pozitif(katsayi_cm2_kw, "katsayi_cm2_kw")
    return sonuc_sonlu(power * coefficient, "havalandırma menfez alani")


def baca_kesiti(guc_kw: int | float, katsayi_cm2_kw: float = 0.5) -> float:
    """Baca kesit alani, cm2. A = P*k."""
    power = pozitif(guc_kw, "guc_kw")
    coefficient = pozitif(katsayi_cm2_kw, "katsayi_cm2_kw")
    return sonuc_sonlu(power * coefficient, "baca kesit alani")


def alarm_zonu(cihaz_adet: int, zon_kapasite: int = 4) -> int:
    """Gaz alarm/selenoid vana zon sayısı. Pratik zon kapasitesi."""
    device_count = pozitif_tam_sayi(cihaz_adet, "cihaz_adet")
    zone_capacity = pozitif_tam_sayi(zon_kapasite, "zon_kapasite")
    return math.ceil(device_count / zone_capacity)
