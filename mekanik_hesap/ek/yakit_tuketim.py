"""Yakit tuketimi hesabi (docs/KATALOG.md Ek, 1. hesap).

B = P / (eta * Hu). Hu alt isil degerdir; yakit tablosu
pratik katalog degeridir [STANDART-TEYIT], fatura/sartname
Hu degeri esastir.
"""

# Hu: kWh birimi basina (m3 veya kg). [STANDART-TEYIT]
from mekanik_hesap._dogrulama import negatif_olmayan, pozitif, sonlu_sayi, sonuc_sonlu

YAKIT_HU: dict[str, dict[str, float | str]] = {
    "dogalgaz": {"hu": 9.64, "tuketim_birim": "m3/h"},
    "lpg": {"hu": 12.8, "tuketim_birim": "kg/h"},
    "motorin": {"hu": 11.86, "tuketim_birim": "kg/h"},
    "fueloil": {"hu": 11.2, "tuketim_birim": "kg/h"},
    "komur": {"hu": 7.0, "tuketim_birim": "kg/h"},
    "pelet": {"hu": 4.9, "tuketim_birim": "kg/h"},
}


def saatlik_tuketim(
    guc_kw: int | float,
    verim: int | float,
    yakit: str = "dogalgaz",
    hu_kwh: int | float | None = None,
) -> tuple[float, str]:
    """Saatlik yakit tuketimi -> (tuketim, birim).

    guc_kw: faydali isi gucu; verim: 0-1; hu_kwh: ozel Hu
    verilirse tablo yerine kullanilir.
    """
    power = pozitif(guc_kw, "guc_kw")
    efficiency = sonlu_sayi(verim, "verim")
    if not (0 < efficiency <= 1.0):
        raise ValueError("verim (0,1] araliginda olmali")
    fuel = str(yakit).strip().lower()
    if hu_kwh is None:
        if fuel not in YAKIT_HU:
            raise ValueError(f"bilinmeyen yakit: {yakit!r}")
        heating_value = pozitif(YAKIT_HU[fuel]["hu"], "tablo Hu")
        unit = str(YAKIT_HU[fuel]["tuketim_birim"])
    else:
        heating_value = pozitif(hu_kwh, "hu_kwh")
        unit = "m3/h" if fuel == "dogalgaz" else "kg/h"
    result = power / efficiency / heating_value
    return sonuc_sonlu(result, "saatlik yakit tuketimi"), unit


def gunluk_tuketim(saatlik: int | float, calisma_saat: int | float) -> float:
    """Gunluk tuketim = saatlik * calisma saati."""
    hourly = negatif_olmayan(saatlik, "saatlik")
    hours = pozitif(calisma_saat, "calisma_saat")
    return sonuc_sonlu(hourly * hours, "gunluk yakit tuketimi")


def sezonluk_tuketim(
    gunluk: int | float, gun: int | float, es_zaman: float = 1.0
) -> float:
    """Sezonluk tuketim = gunluk * gun * es_zamanlilik."""
    daily = negatif_olmayan(gunluk, "gunluk")
    days = pozitif(gun, "gun")
    simultaneity = sonlu_sayi(es_zaman, "es_zaman")
    if not (0 < simultaneity <= 1.0):
        raise ValueError("es_zaman (0,1] araliginda olmali")
    return sonuc_sonlu(daily * days * simultaneity, "sezonluk yakit tuketimi")
