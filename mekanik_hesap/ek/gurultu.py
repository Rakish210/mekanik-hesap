"""Gürültü ve NC karsilastirmasi (docs/KATALOG.md Ek, 4. hesap).

Fan ses gücü ampirik kestirimdir [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook]; uretici
oktaiv bant verisi esastir. NC hedefleri pratik [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook].
"""

import math

from mekanik_hesap import _veri
from mekanik_hesap._dogrulama import pozitif, sonuc_sonlu

# Mahal turu -> hedef NC [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook]
NC_HEDEF = _veri.yukle("nc_hedef")


def fan_guc_duzeyi(debi_m3h: int | float, basinc_pa: int | float) -> float:
    """Fan ses guc düzeyi kestirimi, dBA.

    LwA = 10*log10(Q) + 20*log10(P) - 8, Q m3/h, P Pa.
    Eşdeğer olarak Q m3/s ile: LwA = 10*log10(Q_m3s) + 20*log10(P) + 27,56.
    Sabit ampirik kabuldur; kaynak katalog teyidi açık kalmistir.
    Ampirik [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook]; aynı sınıf fanlar icin kıyaslama.
    """
    flow = pozitif(debi_m3h, "debi_m3h")
    pressure = pozitif(basinc_pa, "basinc_pa")
    result = 10.0 * math.log10(flow) + 20.0 * math.log10(pressure) - 8.0
    return sonuc_sonlu(result, "fan ses guc düzeyi")


def kanal_degerlendirme(hiz_ms: int | float) -> tuple[str, str]:
    """Kanal hızına göre gürültü değerlendirmesi [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook].

    -> (durum, açıklama). Sınır: 3 m/s sessiz, 5 m/s kabul.
    """
    speed = pozitif(hiz_ms, "hiz_ms")
    if speed <= 3.0:
        return "sessiz", "düşük hiz: gürültü riski düşük"
    if speed <= 5.0:
        return "kabul", "normal hiz: menfez secimine dikkat"
    return "gurultulu", "yüksek hiz: kesit büyüt veya susturucu"


def nc_karsilastir(
    olculen_dba: int | float, mahal: str = "ofis"
) -> tuple[int, bool, str]:
    """Ölçülen dBA'yi mahal NC hedefine karşılaştır.

    Yaklaşık çevrim NC ~ dBA - 7 [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook].
    -> (hedef_NC, uygun: bool, açıklama).
    """
    dba = pozitif(olculen_dba, "olculen_dba")
    ad = str(mahal).strip()
    if ad not in NC_HEDEF:
        raise ValueError(f"bilinmeyen mahal: {mahal!r}")
    hedef = NC_HEDEF[ad]
    nc = sonuc_sonlu(dba - 7.0, "NC kestirimi")
    if nc <= hedef:
        return hedef, True, "saglaniyor"
    return hedef, False, "aşılıyor: susturucu/hiz dusurme gerekir"
