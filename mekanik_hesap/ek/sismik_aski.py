"""Sismik aski hesabi (KATALOG.md Ek, 3. hesap).

Dayanak: TBDY (bina disi/mekanik donanim esdeger sismik yuk).
Eski sismik_kuvvet() bagintisi yalnizca kaba taramadir. TBDY 2018
Bolum 6 kapsamindaki donanim esdeger deprem yuku icin yeni
tbdy_donanim_yuku() fonksiyonu kullanilabilir; bina analizinden Aie,
yerel SDS ve bina onem katsayisi girilmelidir. Bu hesap ankraj/askı
detayini veya goreli yerdegistirme tahkikini yapmaz. Bu modul yalnizca kaba on inceleme/egitim aracidir; yatay kuvvet bagintisi ve DN'ye gore aski mesafesi TBDY uygunlugunun kaniti degildir. Yerel deprem parametreleri, bina/eleman davranisi, ekipman onem ve performans kategorisi, baglanti/ankraj kapasitesi, tasiyici altlik, bracing geometrisi, boru doluluk ve agirliklari, katlar arasi goreli yerdegistirme, yuk birlesimleri ve uretici/ankraj onaylari projeye ozel hesaplanmalidir. Bagimsiz yetkin muhendis incelemesi olmadan imalat icin kullanilamaz.
"""

import math
from typing import Union


DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. STANDART-TEYIT.md).

# DN'ye gore pratik max aski araligi, m [STANDART-TEYIT: TS 498, Eurocode 8]
ASKI_MESAFE = {
    15: 2.0,
    20: 2.0,
    25: 2.5,
    32: 2.5,
    40: 3.0,
    50: 3.0,
    65: 3.5,
    80: 3.5,
    100: 4.0,
    125: 4.0,
    150: 4.5,
    200: 5.0,
}


# TBDY 2018 Bölüm 6, Tablo 6.2: mekanik/elektrik donanım katsayıları.
# (Be, Re). Sınıf, tasarlanan donanıma ve gerçek bağlantı biçimine göre
# tasarım mühendisi tarafından seçilmelidir.
TBDY_TABLO_6_2 = {
    "sac_metal_hvac": (2.5, 6.0),
    "esnek_malzeme_mekanik": (1.0, 2.5),
    "motor_pompa_kompresor": (1.0, 2.5),
    "asansor": (1.0, 2.5),
    "jenerator_transformator": (1.0, 2.5),
    "ince_sac_kontrol_paneli": (2.5, 6.0),
    "haberlesme_bilgisayar_kontrol": (1.0, 2.5),
    "cati_baca_kule_agirlik_merkezi_alti": (2.5, 3.0),
    "cati_baca_kule_agirlik_merkezi_ustu": (1.0, 2.5),
    "aydinlatma": (1.0, 1.5),
    "diger_mekanik_elektrik": (1.0, 1.5),
    "titreşim_yalitimi_uygulanmis": (2.5, 2.5),
    "icinden_yalitilmis": (2.5, 2.0),
    "yalitimli_aski_sistemi": (2.5, 2.5),
    "dusuk_sekil_degistirme_borusu": (2.5, 3.0),
    "yuksek_sekil_degistirme_kaynakli_kanal": (2.5, 9.0),
    "yuksek_sekil_degistirme_mekanik_baglantili_kanal": (2.5, 6.0),
    "dusuk_sekil_degistirme_kanal": (2.5, 3.0),
    "rijit_baglanti_su_borusu_kablo_tavasi": (1.0, 2.5),
    "asili_kablo_tavasi": (2.5, 6.0),
}


def tbdy_donanim_yuku(
    agirlik_kg: Union[int, float],
    baglanti_tipi: str = "sabit",
    donanim_tipi: str = "diger_mekanik_elektrik",
    kat_ivmesi_ms2: Union[int, float, None] = None,
    sds: Union[int, float, None] = None,
    bina_onem: Union[int, float] = 1.0,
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
    mass = float(agirlik_kg)
    importance = float(bina_onem)
    if not math.isfinite(mass) or mass <= 0:
        raise ValueError("Donanım kütlesi sonlu ve pozitif olmalıdır")
    if not math.isfinite(importance) or importance <= 0:
        raise ValueError("Bina önem katsayısı sonlu ve pozitif olmalıdır")

    weight_n = mass * 9.80665
    connection = str(baglanti_tipi).strip().lower()
    if connection == "aski":
        hanging_load = 1.4 * weight_n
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

    a_ie, s_ds = float(kat_ivmesi_ms2), float(sds)
    if not math.isfinite(a_ie) or not math.isfinite(s_ds) or a_ie < 0 or s_ds <= 0:
        raise ValueError(
            "Kat ivmesi sonlu/negatif olmayan, SDS sonlu/pozitif olmalıdır"
        )

    be, re = TBDY_TABLO_6_2[donanim_tipi]
    force_calculated = mass * a_ie * be / re
    force_minimum = 0.3 * mass * importance * s_ds * 9.80665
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
    agirlik_kg: Union[int, float],
    sds: Union[int, float],
    onem: Union[int, float] = 1.0,
    rp: Union[int, float] = 2.5,
) -> float:
    """Eski sadeleştirilmiş yatay kuvvet tahmini, N; TBDY tasarımı değildir.

    TBDY Bölüm 6 için bina analizinden alınan Aie ve Tablo 6.2 Be/Re
    katsayıları gerekir. Bu eski arayüz bunları içermediğinden yalnızca
    karşılaştırma/eğitim amaçlıdır; yeni hesap için tbdy_donanim_yuku() kullanın.
    """
    w, s, i, r = (float(agirlik_kg), float(sds), float(onem), float(rp))
    if (
        not all(math.isfinite(x) for x in (w, s, i, r))
        or w <= 0
        or s <= 0
        or i <= 0
        or r <= 0
    ):
        raise ValueError("Girdiler sonlu ve pozitif olmalıdır")
    return w * 9.81 * s * i / r


def aski_tasarim_yuku(
    agirlik_kg: Union[int, float],
    sds: Union[int, float],
    onem: Union[int, float] = 1.0,
    rp: Union[int, float] = 2.5,
) -> tuple[float, float, float]:
    """Aski tasarim yuku -> (dusey_N, yatay_N, bileske_N).

    Dusey = agirlik; yatay = sismik kuvvet; bileske vektorel.
    """
    import math as _m

    w = float(agirlik_kg)
    dusey = w * 9.81
    yatay = sismik_kuvvet(w, sds, onem, rp)
    return dusey, yatay, _m.sqrt(dusey**2 + yatay**2)


def max_aski_mesafe(dn: int) -> float:
    """DN'ye gore max aski araligi, m [STANDART-TEYIT: TS 498, Eurocode 8]."""
    d = int(dn)
    if d not in ASKI_MESAFE:
        raise ValueError("tabloda yok DN: %r" % (dn,))
    return ASKI_MESAFE[d]
