"""Medikal gaz hesapları (docs/KATALOG.md 11. başlık, 5 hesap).

Dayanak: HTM 02-01 (medikal gaz boru sistemleri tasarım ve
işletme), ISO 7396-1 (Tıbbi gaz boru sistemleri).
Priz birim debileri, eşzamanlılık katsayıları, boru hız sınırları
ve manifold otonomi süreleri hastane tipine göre değişir; değer
seçimi projeye aittir, pratik kabuller [STANDART-TEYIT: HTM 02-01, ISO 7396-1] ile
işaretlidir. Teyit edilmeden imalata esas alınmaz. Bu fonksiyonlar yalnızca ihtiyaç/kapasite ön tahminidir; hastane gaz sistemi tasarımı değildir. Birim tüketim ve eşzamanlılık katsayıları, pik talep senaryolari, kaynak kapasitesi ve N+1 yedeklilik, depo/manifold otonomisi, gaz safligi, basınç kaybı ve terminal priz basıncı, alarm/izleme, kaynak degistirme, zon vana konumu, çap/hız, test ve devreye alma kosullari proje ve güncel ulusal standart metniyle ayrı ayrı dogrulanmalidir. Yetkin medikal gaz tasarım incelemesi olmadan uygulama veya imalat karari verilemez. ISO katalog metaverisine göre 19.12.2026 itibariyla yayimlanmis metin ISO 7396-1:2016 ve Amd 1:2017'dir; 4. baskı 2027-01 için yayın asamasindadir, henuz yayimlanmis değildir. TSE ulusal benimsemesi ayrıca kontrol edilmelidir.
"""

import math
from collections.abc import Iterable

from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    pozitif_tam_sayi,
    sonlu_sayi,
    sonuc_sonlu,
    tam_sayi,
)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baskı teyidi ve proje onayı tamamlanmadı; üretim veya
# uygulama kararlarında kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).


def oksijen_debi(
    kalemler: list[tuple[int | float, int | float]],
    eszamanlilik: float = 0.3,
) -> float:
    """Oksijen toplamı, L/dk.

    kalemler: [(birim_debi_Ldk, adet), ...]; sonuç =
    toplam*eşzamanlılık. Birim debi (or. servis 10 L/dk,
    yoğun bakım 20 L/dk) ve eşzamanlılık pratik kabul
    [STANDART-TEYIT: HTM 02-01, ISO 7396-1]; HTM 02-01 bölümüne göre teyit edilir.
    """
    if not isinstance(kalemler, Iterable):
        raise ValueError("kalemler yinelenebilir bir liste olmalı")

    top = 0.0
    for sira, kalem in enumerate(kalemler, start=1):
        try:
            birim, adet = kalem
        except (TypeError, ValueError) as exc:
            raise ValueError(
                f"{sira}. kalem (birim_debi, adet) ikilisi olmalı"
            ) from exc

        birim_debi = negatif_olmayan(birim, f"{sira}. kalem birim debisi")
        adet_sayisi = tam_sayi(adet, f"{sira}. kalem adedi")
        if adet_sayisi < 0:
            raise ValueError(f"{sira}. kalem adedi negatif olamaz")
        top = sonuc_sonlu(
            top + sonuc_sonlu(birim_debi * adet_sayisi, "kalem debisi"),
            "toplam oksijen debisi",
        )

    esz = sonlu_sayi(eszamanlilik, "eszamanlilik")
    if not (0 < esz <= 1.0):
        raise ValueError("eşzamanlılık (0,1] aralığında olmalı")
    return sonuc_sonlu(top * esz, "oksijen debisi")


def manifold_ihtiyaci(
    gunluk_m3: int | float,
    otonomi_gun: float = 7.0,
    tup_su_hacmi_l: float = 50.0,
    dolum_bar: float = 200.0,
) -> tuple[float, int]:
    """Manifold: (toplam_m3, tup_adet).

    toplam = günlük*otonomi; tek tüp gaz m3 = su_hacmi_L/1000*bar.
    Otonomi süresi ve tüp verisi projedir [STANDART-TEYIT: HTM 02-01, ISO 7396-1];
    HTM 02-01 manifold yedekliliğine göre teyit edilir.
    """
    gun = pozitif(gunluk_m3, "gunluk_m3")
    oto = pozitif(otonomi_gun, "otonomi_gun")
    su_l = pozitif(tup_su_hacmi_l, "tup_su_hacmi_l")
    bar = pozitif(dolum_bar, "dolum_bar")

    toplam = sonuc_sonlu(gun * oto, "toplam manifold ihtiyaçı")
    tek = sonuc_sonlu(su_l / 1000.0 * bar, "tek tüp gaz hacmi")
    tup_orani = sonuc_sonlu(toplam / tek, "tüp adedi orani")
    return toplam, math.ceil(tup_orani)


def vakum_kapasitesi(
    priz_adet: int, birim_l_dk: float = 40.0, eszaman: float = 0.3
) -> float:
    """Vakum pompası kapasitesi, L/dk (m3/h için *0.06).

    Birim çekiş ve eşzaman pratik kabul [STANDART-TEYIT: HTM 02-01, ISO 7396-1];
    HTM 02-01 / ISO 7396-1 vakum zon degerlerine göre teyit edilir.
    """
    adet = pozitif_tam_sayi(priz_adet, "priz_adet")
    birim = pozitif(birim_l_dk, "birim_l_dk")
    esz = sonlu_sayi(eszaman, "eszaman")
    if not (0 < esz <= 1.0):
        raise ValueError("eşzaman (0,1] aralığında olmalı")
    return sonuc_sonlu(adet * birim * esz, "vakum kapasitesi")


def medikal_hava_debisi(
    priz_adet: int, birim_l_dk: float = 50.0, eszaman: float = 0.3
) -> float:
    """Medikal basınçlı hava debisi, L/dk.

    Birim debi ve eşzaman pratik kabul [STANDART-TEYIT: HTM 02-01, ISO 7396-1];
    HTM 02-01 / ISO 7396-1 hava zon degerlerine göre teyit edilir.
    Kompresör seçiminde %10-20 yedek pay ayrıca eklenir.
    """
    adet = pozitif_tam_sayi(priz_adet, "priz_adet")
    birim = pozitif(birim_l_dk, "birim_l_dk")
    esz = sonlu_sayi(eszaman, "eszaman")
    if not (0 < esz <= 1.0):
        raise ValueError("eşzaman (0,1] aralığında olmalı")
    return sonuc_sonlu(adet * birim * esz, "medikal hava debisi")


def medikal_boru_capi(debi_l_dk: int | float, hiz_ms: float = 8.0) -> float:
    """Medikal gaz boru iç çapı, mm. d = kok(4Q/pi v).

    Gaz hızı sınırı HTM 02-01 esaslı pratik kabul
    [STANDART-TEYIT: HTM 02-01, ISO 7396-1]; hat basıncı ve gaz tipine göre teyit edilir.
    """
    debi = pozitif(debi_l_dk, "debi_l_dk")
    hiz = pozitif(hiz_ms, "hiz_ms")
    q = debi / 1000.0 / 60.0
    cap_mm = math.sqrt(4.0 * q / math.pi / hiz) * 1000.0
    return sonuc_sonlu(cap_mm, "medikal gaz boru çapı")


def zon_vana(priz_adet: int, zon_max_priz: int = 20) -> tuple[int, int]:
    """Priz ve zon vana yerleşimi: (priz_adet, zon_vana_adet).

    Zon başına azami priz pratik kabul [STANDART-TEYIT: HTM 02-01, ISO 7396-1];
    HTM 02-01 zon vana/alan alarm yerlesimine göre teyit edilir.
    """
    adet = pozitif_tam_sayi(priz_adet, "priz_adet")
    zmax = pozitif_tam_sayi(zon_max_priz, "zon_max_priz")
    return adet, math.ceil(adet / zmax)
