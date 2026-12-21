"""Lejyonella risk skoru ve önlemler (docs/KATALOG.md Ek, 5. hesap).

Dayanak: HTM 04-01 (sıcak/soğuk su güvenliği prensipleri).
Skor ağırlıkları pratik [STANDART-TEYIT]; sahada su güvenlik
plani esastir.
"""

from mekanik_hesap._dogrulama import negatif_olmayan, sonlu_sayi, sonuc_sonlu

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baskı teyidi ve proje onayı tamamlanmadı; üretim veya
# uygulama kararlarında kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).

# Skor -> seviye eşikleri [STANDART-TEYIT]
SEVIYE = ((34, "dusuk"), (66, "orta"), (100, "yuksek"))


def risk_skoru(
    sicaklik_c: int | float,
    bekleme_gun: int | float,
    dead_leg_m: int | float,
) -> tuple[float, str]:
    """Risk skoru -> (skor 0-100, seviye).

    Sıcaklık: 25-45 °C yüksek risk; <20 veya >60 düşük.
    Bekleme >7 gün ve dead-leg >2 m skoru artirir.
    """
    t = sonlu_sayi(sicaklik_c, "sicaklik_c")
    bek = negatif_olmayan(bekleme_gun, "bekleme_gun")
    dl = negatif_olmayan(dead_leg_m, "dead_leg_m")
    if 25.0 <= t <= 45.0:
        skor = 40.0
    elif (20.0 <= t < 25.0) or (45.0 < t <= 50.0):
        skor = 20.0
    elif 50.0 < t <= 60.0:
        skor = 10.0
    else:
        skor = 0.0
    if bek > 7.0:
        skor += 30.0
    elif bek >= 3.0:
        skor += 15.0
    if dl > 2.0:
        skor += 30.0
    elif dl > 1.0:
        skor += 15.0
    skor = sonuc_sonlu(min(100.0, skor), "lejyonella risk skoru")
    for esik, ad in SEVIYE:
        if skor <= esik:
            return skor, ad
    return skor, "yuksek"


def onlem_listesi(seviye: str) -> list[str]:
    """Seviyeye göre önlem listesi (HTM 04-01 prensipleri)."""
    level = str(seviye).strip().lower()
    if level not in ("dusuk", "orta", "yuksek"):
        raise ValueError(f"bilinmeyen seviye: {seviye!r}")
    onlem = ["sıcak su >=60 C, dağıtım >=55 C tut", "dead-legleri kaldir veya kisalt"]
    if level in ("orta", "yuksek"):
        onlem += [
            "haftalık düşük kullanimli uçları purge et",
            "soğuk su <20 C tut, izolasyonu kontrol et",
        ]
    if level == "yuksek":
        onlem += [
            "termal dezenfeksiyon uygula ve numune al",
            "su güvenlik planini gözden geçir",
        ]
    return onlem
