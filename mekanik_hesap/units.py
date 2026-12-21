"""Birim ceviriciler: uzunluk, basınç, debi, güç, enerji, sıcaklık.

Dayanak: SI birim sistemi. Sıcaklık dönüşümü ayrı fonksiyondadir
(fark ve mutlak değer karisikligini önlemek icin convert dışında).
"""

from mekanik_hesap._dogrulama import pozitif, sonlu_sayi, sonuc_sonlu

_LENGTH = {"mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0}
_PRESSURE = {
    "pa": 1.0,
    "kpa": 1000.0,
    "bar": 100000.0,
    "mbar": 100.0,
    "mmhg": 133.322,
    "mss": 9806.65,  # metre su sutunu
}
_FLOW = {"m3s": 1.0, "m3h": 1.0 / 3600.0, "ls": 0.001, "lmin": 0.001 / 60.0}
_POWER = {"w": 1.0, "kw": 1000.0, "mw": 1.0e6}
_ENERGY = {"j": 1.0, "kj": 1000.0, "kwh": 3.6e6, "kcal": 4184.0}

_TABLES = (_LENGTH, _PRESSURE, _FLOW, _POWER, _ENERGY)


def convert(value: int | float, from_unit: str, to_unit: str) -> float:
    """Degeri from_unit biriminden to_unit birimine cevirir.

    Örnek: convert(1000, "mm", "m") -> 1.0
    Sıcaklık birimleri burada yoktur; c_to_k / k_to_c kullanin.
    Bilinmeyen veya farklı tablolardan birimler ValueError verir.
    """
    sayi = sonlu_sayi(value, "value")
    fu = str(from_unit).strip().lower()
    tu = str(to_unit).strip().lower()
    for tab in _TABLES:
        if fu in tab and tu in tab:
            converted = sayi * tab[fu] / tab[tu]
            return sonuc_sonlu(converted, "birim donusum sonucu")
    raise ValueError(f"cevrim yok: {from_unit!r} -> {to_unit!r}")


def c_to_k(t_c: int | float) -> float:
    """Santigradı Kelvin'e cevirir; mutlak sifirin alti geçerli degildir."""
    celsius = sonlu_sayi(t_c, "t_c")
    kelvin = sonuc_sonlu(celsius + 273.15, "mutlak sıcaklık")
    if kelvin <= 0:
        raise ValueError("Santigrat sicakligi mutlak sifirin altında olamaz")
    return kelvin


def k_to_c(t_k: int | float) -> float:
    """Kelvini santigrada cevirir; Kelvin mutlak sıcaklık olmalidir."""
    kelvin = pozitif(t_k, "t_k")
    return sonuc_sonlu(kelvin - 273.15, "Santigrat sicakligi")
