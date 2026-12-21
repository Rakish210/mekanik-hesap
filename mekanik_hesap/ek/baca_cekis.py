"""Baca çekişi ve yoğuşma kontrolü (docs/KATALOG.md Ek, 2. hesap).

Dayanak: TS 13384 (baca tasarımı; çekiş ve kesit hesabı).
Çekiş: dp = p/R * (1/Tdis - 1/Tbaca) * g * H.
Yoğuşma eşikleri pratik kabul [STANDART-TEYIT: TS 13384, TS 7363]; üretici ve
TS 13384 şartları esastır.
"""

import math

from mekanik_hesap._dogrulama import pozitif, sonlu_sayi, sonuc_sonlu

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baskı teyidi ve proje onayı tamamlanmadı; üretim veya
# uygulama kararlarında kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).

_R_HAVA = 287.0  # J/(kg.K)
_G = 9.81


def cekis(
    h_m: int | float,
    t_baca_c: int | float,
    t_dis_c: int | float,
    p_pa: float = 101325.0,
) -> float:
    """Baca çekişi, Pa. Tbaca > Tdis olmalıdır."""
    height = pozitif(h_m, "h_m")
    flue_temp_c = sonlu_sayi(t_baca_c, "t_baca_c")
    outside_temp_c = sonlu_sayi(t_dis_c, "t_dis_c")
    pressure = pozitif(p_pa, "p_pa")
    flue_kelvin = sonuc_sonlu(flue_temp_c + 273.15, "baca mutlak sıcaklığı")
    outside_kelvin = sonuc_sonlu(outside_temp_c + 273.15, "dış hava mutlak sıcaklığı")
    if flue_kelvin <= 0 or outside_kelvin <= 0:
        raise ValueError("mutlak sıcaklıklar pozitif olmalı")
    if flue_kelvin <= outside_kelvin:
        raise ValueError("baca gazı dış havadan sıcak olmalı")
    result = (
        pressure / _R_HAVA * (1.0 / outside_kelvin - 1.0 / flue_kelvin) * _G * height
    )
    return sonuc_sonlu(result, "baca çekişi")


def yogusma_kontrol(t_baca_c: int | float, yakit: str = "dogalgaz") -> tuple[bool, str]:
    """Yoğuşma riski -> (risk: bool, açıklama).

    Eşikler yalnızca yaklaşık tarama değeridir; gerçek su/asit çiy noktası,
    yakıt bileşimi ve kazan/baca üretici verileriyle belirlenmelidir.
    """
    temperature = sonlu_sayi(t_baca_c, "t_baca_c")
    if temperature <= -273.15:
        raise ValueError("baca sıcaklığı mutlak sıfırın üstünde olmalı")
    fuel = str(yakit).strip().lower()
    thresholds = {
        "dogalgaz": 55.0,
        "lpg": 55.0,
        "motorin": 130.0,
        "fueloil": 140.0,
        "komur": 120.0,
        "pelet": 60.0,
    }
    if fuel not in thresholds:
        raise ValueError(f"bilinmeyen yakıt: {yakit!r}")
    if temperature >= thresholds[fuel]:
        return False, "yoğuşma riski düşük"
    return True, "baca gazı eşik altında: yoğuşmalı baca gerekir"


def baca_capi(debi_m3h: int | float, hiz_ms: float = 4.0) -> float:
    """Baca iç çapı, mm; bir üst 10 mm'ye yuvarlanır.

    Hız kabulü pratik [STANDART-TEYIT: TS 13384, TS 7363]; TS 13384 basınç kaybı
    şartı sağlanmalıdır.
    """
    flow = pozitif(debi_m3h, "debi_m3h")
    velocity = pozitif(hiz_ms, "hiz_ms")
    diameter = math.sqrt(4.0 * (flow / 3600.0) / math.pi / velocity) * 1000.0
    diameter = sonuc_sonlu(diameter, "baca iç çapı")
    return float(math.ceil(diameter / 10.0) * 10)
