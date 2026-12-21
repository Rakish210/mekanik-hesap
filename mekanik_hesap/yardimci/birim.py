"""Yardımcı 1/7: birim çevirici (units sarmalasi).

Dayanak: SI birim sistemi [STANDART-TEYIT]. Bu modül formül
üretmez; mekanik_hesap.units fonksiyonlarını katalog kalemi
olarak sarar.
"""

from mekanik_hesap.units import c_to_k, convert, k_to_c


def birim_cevir(deger: int | float, kaynak_birim: str, hedef_birim: str) -> float:
    """Birim cevirir. Örnek: birim_cevir(1000, "mm", "m") -> 1.0.

    Geçerli birimler: mm/cm/m/km, pa/kpa/bar/mbar/mmhg/mss,
    m3s/m3h/ls/lmin, w/kw/mw, j/kj/kwh/kcal. Sıcaklık burada
    yoktur; c_to_k / k_to_c kullanilir.
    """
    return convert(deger, kaynak_birim, hedef_birim)


def santigrat_to_kelvin(t_c: int | float) -> float:
    """Santigradi kelvine cevirir."""
    return c_to_k(t_c)


def kelvin_to_santigrat(t_k: int | float) -> float:
    """Kelvini santigrada cevirir."""
    return k_to_c(t_k)
