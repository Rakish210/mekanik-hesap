"""Baca cekisi ve yogusma kontrolu (docs/KATALOG.md Ek, 2. hesap).

Dayanak: TS 13384 (baca tasarimi; cekis ve kesit hesabi).
Cekis: dp = p/R * (1/Tdis - 1/Tbaca) * g * H.
Yogusma esikleri pratik kabul [STANDART-TEYIT: TS 13384, TS 7363]; uretici ve
TS 13384 sartlari esastir.
"""

import math

from mekanik_hesap._dogrulama import pozitif, sonlu_sayi, sonuc_sonlu

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).

_R_HAVA = 287.0  # J/(kg.K)
_G = 9.81


def cekis(
    h_m: int | float,
    t_baca_c: int | float,
    t_dis_c: int | float,
    p_pa: float = 101325.0,
) -> float:
    """Baca cekisi, Pa. Tbaca > Tdis olmalidir."""
    height = pozitif(h_m, "h_m")
    flue_temp_c = sonlu_sayi(t_baca_c, "t_baca_c")
    outside_temp_c = sonlu_sayi(t_dis_c, "t_dis_c")
    pressure = pozitif(p_pa, "p_pa")
    flue_kelvin = sonuc_sonlu(flue_temp_c + 273.15, "baca mutlak sicakligi")
    outside_kelvin = sonuc_sonlu(outside_temp_c + 273.15, "dis hava mutlak sicakligi")
    if flue_kelvin <= 0 or outside_kelvin <= 0:
        raise ValueError("mutlak sicakliklar pozitif olmali")
    if flue_kelvin <= outside_kelvin:
        raise ValueError("baca gazi dis havadan sicak olmali")
    result = (
        pressure / _R_HAVA * (1.0 / outside_kelvin - 1.0 / flue_kelvin) * _G * height
    )
    return sonuc_sonlu(result, "baca cekisi")


def yogusma_kontrol(t_baca_c: int | float, yakit: str = "dogalgaz") -> tuple[bool, str]:
    """Yogusma riski -> (risk: bool, aciklama).

    Esikler yalnizca yaklasik tarama degeridir; gercek su/asit ciy noktasi,
    yakit bilesimi ve kazan/baca uretici verileriyle belirlenmelidir.
    """
    temperature = sonlu_sayi(t_baca_c, "t_baca_c")
    if temperature <= -273.15:
        raise ValueError("baca sicakligi mutlak sifirin ustunde olmali")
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
        raise ValueError(f"bilinmeyen yakit: {yakit!r}")
    if temperature >= thresholds[fuel]:
        return False, "yogusma riski dusuk"
    return True, "baca gazi esik altinda: yogusmali baca gerekir"


def baca_capi(debi_m3h: int | float, hiz_ms: float = 4.0) -> float:
    """Baca ic capi, mm; bir ust 10 mm'ye yuvarlanir.

    Hiz kabulu pratik [STANDART-TEYIT: TS 13384, TS 7363]; TS 13384 basin kaybi
    sarti saglanmalidir.
    """
    flow = pozitif(debi_m3h, "debi_m3h")
    velocity = pozitif(hiz_ms, "hiz_ms")
    diameter = math.sqrt(4.0 * (flow / 3600.0) / math.pi / velocity) * 1000.0
    diameter = sonuc_sonlu(diameter, "baca ic capi")
    return float(math.ceil(diameter / 10.0) * 10)
