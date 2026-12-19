"""Asansor hesaplari (KATALOG.md 9. baslik, 2 hesap).

Dayanak: TS EN 81-20/50 (asansor yapim guvenligi),
TS EN ISO 4190 (kabin/kuyu olculeri dizisi). Trafik
hesabinda sefer suresi klasik RTT bagintisidir; doluluk ve
kapi suresi kabulleri pratik [STANDART-TEYIT: TS EN 81-20/50, TS EN ISO 4190-1].
"""

import math
from typing import Optional, Union

# EN ISO 4190 esasli yaygin tip dizisi [STANDART-TEYIT: TS EN 81-20/50, TS EN ISO 4190-1]: (kisi, yuk_kg)
_TIP: list[tuple[int, int]] = [(4, 320), (6, 450), (8, 630), (10, 800), (13, 1000)]


def tip_secimi(
    kisi: Optional[Union[int, float]] = None, yuk_kg: Optional[Union[int, float]] = None
) -> tuple[float, float]:
    """Kabin tipi: (kisi, yuk_kg). Kisi veya yukten bir ust tipe
    yuvarlanir. Olcu detaylari katalogdan secilir."""
    if kisi is None and yuk_kg is None:
        raise ValueError("Kişi sayısı veya yük verilmelidir")
    if kisi is not None and yuk_kg is not None:
        raise ValueError("Kişi sayısı ve yük aynı anda verilemez")
    if kisi is not None:
        people = float(kisi)
        if not math.isfinite(people) or people <= 0 or not people.is_integer():
            raise ValueError("Kişi sayısı sonlu, pozitif ve tam sayı olmalıdır")
    else:
        load = float(yuk_kg)
        if not math.isfinite(load) or load <= 0:
            raise ValueError("Yük sonlu ve pozitif olmalıdır")
    for kisi_t, yuk_t in _TIP:
        if kisi is not None and people <= kisi_t:
            return float(kisi_t), float(yuk_t)
        if kisi is None and yuk_kg is not None and load <= yuk_t:
            return float(kisi_t), float(yuk_t)
    raise ValueError("kapasite tip dizisini asiyor")


def sefer_suresi(
    kat: int,
    kat_arasi_m: float,
    hiz_ms: float,
    kapi_sure_s: float = 10.0,
    durak_sayisi: Optional[Union[int, float]] = None,
) -> float:
    """Tek sefer suresi (RTT), s. RTT = 2*H/v + durak*kapi.

    H: toplam seyir yuksekligi; durak verilmezse 2*kat/3 pratik
    kabul [STANDART-TEYIT: TS EN 81-20/50, TS EN ISO 4190-1].
    """
    floors = float(kat)
    spacing = float(kat_arasi_m)
    speed = float(hiz_ms)
    door_time = float(kapi_sure_s)
    if (
        not all(math.isfinite(x) for x in (floors, spacing, speed, door_time))
        or not floors.is_integer()
        or floors < 2
        or spacing <= 0
        or speed <= 0
        or door_time < 0
    ):
        raise ValueError("Kat sayısı tam sayı ve >=2; kat aralığı/hız pozitif; kapı süresi negatif olmayan ve tümü sonlu olmalıdır")
    kat_n = int(floors)
    h_m = kat_n * spacing
    if durak_sayisi is None:
        stops = 2.0 * kat_n / 3.0
    else:
        stops_value = float(durak_sayisi)
        if (
            not math.isfinite(stops_value)
            or not stops_value.is_integer()
            or stops_value < 1
            or stops_value > kat_n
        ):
            raise ValueError("Durak sayısı 1 ile kat sayısı arasında tam sayı olmalıdır")
        stops = stops_value
    return 2.0 * h_m / speed + stops * door_time


def tasiyabilirlik(
    kabin_kisi: float, sefer_sure_s: float, doluluk: float = 0.7
) -> float:
    """5 dk tasiyabilirlik, kisi. P = kabin*doluluk*300/RTT.
    Pratik doluluk kabulu [STANDART-TEYIT: TS EN 81-20/50, TS EN ISO 4190-1]."""
    kab = float(kabin_kisi)
    rtt = float(sefer_sure_s)
    dol = float(doluluk)
    if (
        not all(math.isfinite(x) for x in (kab, rtt, dol))
        or kab <= 0
        or not kab.is_integer()
        or rtt <= 0
        or not (0 < dol <= 1.0)
    ):
        raise ValueError("Kabin kişi sayısı pozitif tam sayı; RTT pozitif; doluluk (0,1] ve tümü sonlu olmalıdır")
    return kab * dol * 300.0 / rtt
