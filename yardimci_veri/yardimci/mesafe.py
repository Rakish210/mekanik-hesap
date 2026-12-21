"""Yardimci 6/7: sehirlerarasi mesafe ön hesabı.

Dayanak: [STANDART-TEYIT]. Kuş uçuşu Haversine bagintisidir
(R = 6371 km); yol mesafesi = kus_ucusu * yol_katsayi (varsayilan
1.3 pratik); süre = mesafe / hız. Koordinat tablosu yaklaşık
WGS84 pratik değerlerdir [SEHIR-TEYIT], harita/güzergâh ile
teyit edilir; sözleşme/güzergâh kararı için kullanılmaz.
"""

import math

from yardimci_veri import _veri
from yardimci_veri._dogrulama import (
    negatif_olmayan,
    pozitif,
    sonlu_sayi,
    sonuc_sonlu,
)

_R = 6371.0  # yer yari capi, km.

# şehir -> (enlem_deg, boylam_deg) yaklaşık [SEHIR-TEYIT].
SEHIR_KOORD = _veri.yukle("sehir_koord")

YOL_KATSAYI = 1.3  # pratik kabul [STANDART-TEYIT].


def sehirler() -> list[str]:
    """Kayıtlı şehir adları listesi."""
    return sorted(SEHIR_KOORD)


def kus_ucusu_km(
    enlem1: int | float,
    boylam1: int | float,
    enlem2: int | float,
    boylam2: int | float,
) -> float:
    """Iki koordinat arasi kuş uçuşu, km (Haversine)."""
    lat1 = sonlu_sayi(enlem1, "enlem1")
    lon1 = sonlu_sayi(boylam1, "boylam1")
    lat2 = sonlu_sayi(enlem2, "enlem2")
    lon2 = sonlu_sayi(boylam2, "boylam2")
    if not (-90.0 <= lat1 <= 90.0 and -90.0 <= lat2 <= 90.0):
        raise ValueError("enlem -90 ile 90 derece arasında olmalı")
    if not (-180.0 <= lon1 <= 180.0 and -180.0 <= lon2 <= 180.0):
        raise ValueError("boylam -180 ile 180 derece arasında olmalı")
    la1, lo1 = math.radians(lat1), math.radians(lon1)
    la2, lo2 = math.radians(lat2), math.radians(lon2)
    dlat, dlon = la2 - la1, lo2 - lo1
    a = (
        math.sin(dlat / 2.0) ** 2
        + math.cos(la1) * math.cos(la2) * math.sin(dlon / 2.0) ** 2
    )
    distance = 2.0 * _R * math.asin(math.sqrt(max(0.0, min(1.0, a))))
    return sonuc_sonlu(distance, "kuş uçuşu mesafesi")


def sehir_mesafesi(
    sehir1: str, sehir2: str, yol_katsayi: float = YOL_KATSAYI
) -> tuple[float, float]:
    """Iki kayıtlı şehir arasi: (kus_ucusu_km, yol_km).

    Bilinmeyen şehir KeyError verir [SEHIR-TEYIT].
    """
    factor = pozitif(yol_katsayi, "yol_katsayi")
    a = str(sehir1).strip().lower()
    b = str(sehir2).strip().lower()
    if a not in SEHIR_KOORD:
        raise KeyError(f"kayıtlı şehir değil [SEHIR-TEYIT]: {sehir1!r}")
    if b not in SEHIR_KOORD:
        raise KeyError(f"kayıtlı şehir değil [SEHIR-TEYIT]: {sehir2!r}")
    direct_distance = kus_ucusu_km(*SEHIR_KOORD[a], *SEHIR_KOORD[b])
    road_distance = sonuc_sonlu(direct_distance * factor, "yol mesafesi")
    return direct_distance, road_distance


def yol_mesafesi(kus_km: int | float, yol_katsayi: float = YOL_KATSAYI) -> float:
    """Kuş ucusundan yol mesafesi, km. yol = kuş * katsayı."""
    direct_distance = negatif_olmayan(kus_km, "kus_km")
    factor = pozitif(yol_katsayi, "yol_katsayi")
    return sonuc_sonlu(direct_distance * factor, "yol mesafesi")


def seyahat_suresi(mesafe_km: int | float, hiz_kmh: float = 90.0) -> float:
    """Seyahat süresi, saat. süre = mesafe / hız."""
    distance = negatif_olmayan(mesafe_km, "mesafe_km")
    speed = pozitif(hiz_kmh, "hiz_kmh")
    return sonuc_sonlu(distance / speed, "seyahat süresi")
