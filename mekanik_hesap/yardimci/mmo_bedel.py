"""Yardimci 5/7: MMO proje bedeli ön hesabı.

Dayanak: [STANDART-TEYIT]. Bağıntı basit ve şeffaftır:
bedel = alan_m2 * birim_fiyat_TL_m2 * sinif_katsayi.
Sınıf katsayilari ve birim fiyat pratik kabuldur; MMO güncel
tarife ve şartnamesi ile TEYIT EDILMEDEN sözleşmede
kullanılmaz. Standart uydurulmaz.
"""

from mekanik_hesap import _veri

# Yapı sınıfı -> katsayı, pratik ön hesap [STANDART-TEYIT].
SINIF_KATSAYI = _veri.yukle("sinif_katsayi")

KDV_ORAN = 0.20  # pratik kabul [STANDART-TEYIT], güncel oran teyit edilir.


def siniflar() -> list[str]:
    """Kayıtlı yapı sınıf adları listesi."""
    return sorted(SINIF_KATSAYI)


def proje_bedeli(
    alan_m2: int | float,
    birim_fiyat_tl_m2: int | float,
    sinif: str = "konut",
    katsayi: int | float | None = None,
) -> float:
    """Proje bedeli, TL. bedel = alan * birim_fiyat * katsayı.

    katsayı verilirse tablo yerine kullanılır; verilmezse sınıf
    tablosundan alinir. Bilinmeyen sınıf ValueError verir.
    """
    alan = float(alan_m2)
    fiyat = float(birim_fiyat_tl_m2)
    if alan <= 0 or fiyat <= 0:
        raise ValueError("alan ve birim fiyat pozitif olmalı")
    if katsayi is None:
        key = str(sinif).strip().lower()
        if key not in SINIF_KATSAYI:
            raise ValueError(f"bilinmeyen sınıf: {sınıf!r}")
        k = SINIF_KATSAYI[key]
    else:
        k = float(katsayi)
        if k <= 0:
            raise ValueError("katsayı pozitif olmalı")
    return alan * fiyat * k


def kdv_dahil(bedel_tl: int | float, kdv_oran: float = KDV_ORAN) -> float:
    """KDV dâhil bedel, TL. dâhil = bedel * (1 + oran)."""
    b = float(bedel_tl)
    oran = float(kdv_oran)
    if b < 0 or not (0 <= oran <= 1.0):
        raise ValueError("bedel ve oran geçerli olmalı")
    return b * (1.0 + oran)


def birim_alana_bedel(bedel_tl: int | float, alan_m2: int | float) -> float:
    """m2 başına bedel, TL/m2. bedel / alan."""
    b, a = float(bedel_tl), float(alan_m2)
    if b < 0 or a <= 0:
        raise ValueError("bedel ve alan geçerli olmalı")
    return b / a
