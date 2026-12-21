"""Sismik aski hesabi (docs/KATALOG.md Ek, 3. hesap).

Dayanak: TBDY (bina disi/mekanik donanim esdeger sismik yuk).
Eski sismik_kuvvet() bagintisi yalnizca kaba taramadir. TBDY 2018
Bolum 6 kapsamindaki donanim esdeger deprem yuku icin yeni
tbdy_donanim_yuku() fonksiyonu kullanilabilir; bina analizinden Aie,
yerel SDS ve bina onem katsayisi girilmelidir. Bu hesap ankraj/askı
detayini veya goreli yerdegistirme tahkikini yapmaz. Bu modul yalnizca kaba on inceleme/egitim aracidir; yatay kuvvet bagintisi ve DN'ye gore aski mesafesi TBDY uygunlugunun kaniti degildir. Yerel deprem parametreleri, bina/eleman davranisi, ekipman onem ve performans kategorisi, baglanti/ankraj kapasitesi, tasiyici altlik, bracing geometrisi, boru doluluk ve agirliklari, katlar arasi goreli yerdegistirme, yuk birlesimleri ve uretici/ankraj onaylari projeye ozel hesaplanmalidir. Bagimsiz yetkin muhendis incelemesi olmadan imalat icin kullanilamaz.
"""

import math

from mekanik_hesap import _veri
from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    pozitif_tam_sayi,
    sonlu_sayi,
    sonuc_sonlu,
)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).

# DN'ye gore pratik max aski araligi, m [STANDART-TEYIT: TS 498, Eurocode 8]
ASKI_MESAFE = _veri.yukle("aski_mesafe")


# TBDY 2018 Bölüm 6, Tablo 6.2: mekanik/elektrik donanım katsayıları.
# (Be, Re). Sınıf, tasarlanan donanıma ve gerçek bağlantı biçimine göre
# tasarım mühendisi tarafından seçilmelidir.
TBDY_TABLO_6_2 = _veri.yukle("tbdy_tablo_6_2")


def tbdy_donanim_yuku(
    agirlik_kg: int | float,
    baglanti_tipi: str = "sabit",
    donanim_tipi: str = "diger_mekanik_elektrik",
    kat_ivmesi_ms2: int | float | None = None,
    sds: int | float | None = None,
    bina_onem: int | float = 1.0,
) -> dict[str, float]:
    """TBDY 2018 Bölüm 6'ya göre donanım deprem yükü ön hesabı, N.

    Sabit bağlantı için TBDY 6.2.1/6.2.3:
      F_ie = m_e * A_ie * B_e / R_e
      F_ie >= 0.3 * m_e * I * S_DS * g
    TBDY 6.2.4 uyarınca düşey eşdeğer yük büyüklüğü de
    0.3*m_e*I*S_DS*g olarak raporlanır; yatay yük birbirine dik iki
    doğrultuda ayrı yük durumları olarak uygulanır.

    A_ie, donanımın bulunduğu konumdaki en büyük toplam ivmedir (m/s²)
    ve bina taşıyıcı sistem analizinden alınmalıdır; bu fonksiyon bunu
    bina katından veya şehir adından türetmez. Be/Re, Tablo 6.2'den seçilir.

    Zincir/kablo gibi askı tipi bağlantı için TBDY 6.2.5 uyarınca
    1.4*W büyüklüğündeki yatay ve düşey yükler kullanılır; bu durumda
    A_ie, S_DS ve Be/Re kullanılmaz.

    Dönüş anahtarları: yatay_hesap_N, yatay_alt_sinir_N, yatay_tasarim_N,
    dusey_yuk_mutlak_N, Be, Re, agirlik_N. Bu, bağlantı tasarımı değildir:
    ankraj/bulon/kaynak/taşıyıcı kapasitesi, yük kombinasyonu, bağlantı
    noktalarına dağıtım, göreli yer değiştirme (6.3) ve tesisatın
    esnek bağlantı/boşluk detayları ayrıca kontrol edilmelidir.

    Kaynak: TBDY 2018, 6.2.1-6.2.5 ve Tablo 6.2.
    https://www.resmigazete.gov.tr/eskiler/2018/03/20180318M1-2.htm
    """
    mass = pozitif(agirlik_kg, "agirlik_kg")
    importance = pozitif(bina_onem, "bina_onem")

    weight_n = sonuc_sonlu(mass * 9.80665, "donanim agirligi")
    connection = str(baglanti_tipi).strip().lower()
    if connection == "aski":
        hanging_load = sonuc_sonlu(1.4 * weight_n, "aski yatay/dusey yuku")
        return {
            "yatay_hesap_N": hanging_load,
            "yatay_alt_sinir_N": hanging_load,
            "yatay_tasarim_N": hanging_load,
            "dusey_yuk_mutlak_N": hanging_load,
            "Be": 1.0,
            "Re": 1.0,
            "agirlik_N": weight_n,
        }
    if connection != "sabit":
        raise ValueError("baglanti_tipi 'sabit' veya 'aski' olmalıdır")
    if donanim_tipi not in TBDY_TABLO_6_2:
        raise ValueError("donanim_tipi TBDY_TABLO_6_2 anahtarlarından biri olmalıdır")
    if kat_ivmesi_ms2 is None or sds is None:
        raise ValueError("Sabit bağlantıda kat_ivmesi_ms2 ve sds zorunludur")

    a_ie = negatif_olmayan(kat_ivmesi_ms2, "kat_ivmesi_ms2")
    s_ds = pozitif(sds, "sds")

    be_raw, re_raw = TBDY_TABLO_6_2[donanim_tipi]
    be = pozitif(be_raw, "Be")
    re = pozitif(re_raw, "Re")
    force_calculated = sonuc_sonlu(mass * a_ie * be / re, "hesaplanan yatay deprem yuku")
    force_minimum = sonuc_sonlu(
        0.3 * mass * importance * s_ds * 9.80665,
        "yatay deprem yuku alt siniri",
    )
    force_design = max(force_calculated, force_minimum)
    vertical = force_minimum
    return {
        "yatay_hesap_N": force_calculated,
        "yatay_alt_sinir_N": force_minimum,
        "yatay_tasarim_N": force_design,
        "dusey_yuk_mutlak_N": vertical,
        "Be": be,
        "Re": re,
        "agirlik_N": weight_n,
    }


def sismik_kuvvet(
    agirlik_kg: int | float,
    sds: int | float,
    onem: int | float = 1.0,
    rp: int | float = 2.5,
) -> float:
    """Eski sadeleştirilmiş yatay kuvvet tahmini, N; TBDY tasarımı değildir.

    TBDY Bölüm 6 için bina analizinden alınan Aie ve Tablo 6.2 Be/Re
    katsayıları gerekir. Bu eski arayüz bunları içermediğinden yalnızca
    karşılaştırma/eğitim amaçlıdır; yeni hesap için tbdy_donanim_yuku() kullanın.
    """
    w = pozitif(agirlik_kg, "agirlik_kg")
    s = pozitif(sds, "sds")
    importance = pozitif(onem, "onem")
    response_factor = pozitif(rp, "rp")
    return sonuc_sonlu(
        w * 9.81 * s * importance / response_factor,
        "sismik yatay kuvvet",
    )


def aski_tasarim_yuku(
    agirlik_kg: int | float,
    sds: int | float,
    onem: int | float = 1.0,
    rp: int | float = 2.5,
) -> tuple[float, float, float]:
    """Aski tasarim yuku -> (dusey_N, yatay_N, bileske_N).

    Dusey = agirlik; yatay = sismik kuvvet; bileske vektorel.
    """
    weight = pozitif(agirlik_kg, "agirlik_kg")
    vertical = sonuc_sonlu(weight * 9.81, "aski dusey yuku")
    horizontal = sismik_kuvvet(agirlik_kg, sds, onem, rp)
    resultant = sonuc_sonlu(
        math.hypot(vertical, horizontal), "aski bileske yuku"
    )
    return vertical, horizontal, resultant


def max_aski_mesafe(dn: int) -> float:
    """DN'ye gore max aski araligi, m [STANDART-TEYIT: TS 498, Eurocode 8]."""
    d = pozitif_tam_sayi(dn, "dn")
    if d not in ASKI_MESAFE:
        raise ValueError(f"tabloda yok DN: {dn!r}")
    return pozitif(ASKI_MESAFE[d], "aski_mesafesi")
