"""Temiz oda hesapları (docs/KATALOG.md 12. başlık, 4 hesap).

Dayanak: ISO 14644-1 (sınıflandırma), ISO 14644-2 (izleme),
ISO 14644-4 (tasarim). ISO parçacık konsantrasyon limitleri ve örnekleme
noktası sayısı yardımcı hesapları ISO 14644-1:2015 Tablo 1, Tablo A.1,
Ek A Formül A.1 ve Ek E Tablo E.1/Formül E.1 ile karşılaştırılmıştır.
ACH tablosu, basınç kademesi, HEPA birim debisi ve iç yük kabulleri pratik olup
[STANDART-TEYIT: ISO 14644-1/2/4] ile işaretlidir; GMP/urun sinifi gereksinimi projede teyit edilir. ACH tablosu ISO sinifini tek basina belirlemez ve ISO 14644-1 evrensel bir ACH degeri tanimlamaz; partikül olcumleri, filtre son direnci, hava dagilimi, geri kazanım süresi ve proses kaynaklari ayrica tasarlanmalidir. Bu modul yalnizca ön boyutlandirma/hesap destegidir; GMP/urun ve proses gereksinimleri, kontaminasyon kontrol stratejisi, HEPA seçim ve sizdirmazlik testi, basınç kademeleri, HVAC kontrol senaryolari ve kalifikasyon/validasyon tamamlanmadan tasarim veya imalat onayi vermez. ISO katalog metaverisinde ISO 14644-1:2015 yayımlanmış ve 2021 tarihli gözden geçirmede teyit edilmiş baskıdır; bu tarihte yeni bir baskı yayımlanmamıştır.
MACO (izin verilen azami tasima) farmasötik temizlik validasyonu ve toksikolojik risk değerlendirmesi konusudur; ISO 14644 temiz oda sınıflandırma standardi MACO kabulünü belirlemez. Güvenlik faktörü HBEL/PDE, önceki/sonraki urun, ekipman paylasimi ve validasyon protokolu uzerinden yetkin kalite/toksikoloji ekibince secilmelidir.
"""

import math
import warnings

from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    sonlu_sayi,
    sonuc_sonlu,
)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).

# Sınıfa göre tipik hava değişim sayısı, 1/h.
# Pratik aralık [STANDART-TEYIT: ISO 14644-1/2/4]; ISO 14644 sinif + geri kazanım
# süresine göre teyit edilir.
ACH_TABLOSU = {
    "ISO5": 300.0,
    "ISO6": 150.0,
    "ISO7": 60.0,
    "ISO8": 20.0,
}

RHO_HAVA = 1.2
CP_HAVA = 1.005


def ach_debi(hacim_m3: int | float, ach: int | float) -> float:
    """Besleme debisi, m3/h. Q = V*ACH."""
    volume = pozitif(hacim_m3, "hacim_m3")
    air_changes = pozitif(ach, "ach")
    return sonuc_sonlu(volume * air_changes, "temiz oda besleme debisi")


def sinif_debisi(hacim_m3: int | float, iso_sinif: str = "ISO7") -> float:
    """Sınıfa göre besleme debisi, m3/h. ACH tablosu pratik
    [STANDART-TEYIT: ISO 14644-1/2/4]."""
    if iso_sinif not in ACH_TABLOSU:
        raise ValueError("iso_sinif ISO5/ISO6/ISO7/ISO8 olmali")
    return ach_debi(hacim_m3, ACH_TABLOSU[iso_sinif])


# ISO 14644-1:2015 Table 1 (integer classes) and Annex E, Table E.1
# (intermediate half-step classes). Keys are particle-size tenths of a micrometre.
# Missing entries denote the standard's not-applicable / inappropriate cells.
_ISO_CLASS_LIMITS = {
    1: {1: 10.0},
    2: {1: 100.0, 2: 24.0, 3: 10.0},
    3: {1: 1000.0, 2: 237.0, 3: 102.0, 5: 35.0},
    4: {1: 10000.0, 2: 2370.0, 3: 1020.0, 5: 352.0, 10: 83.0},
    5: {1: 100000.0, 2: 23700.0, 3: 10200.0, 5: 3520.0, 10: 832.0},
    6: {1: 1000000.0, 2: 237000.0, 3: 102000.0, 5: 35200.0, 10: 8320.0, 50: 293.0},
    7: {5: 352000.0, 10: 83200.0, 50: 2930.0},
    8: {5: 3520000.0, 10: 832000.0, 50: 29300.0},
    9: {5: 35200000.0, 10: 8320000.0, 50: 293000.0},
}
_ISO_HALF_CLASS_LIMITS = {
    1.5: {1: 32.0},
    2.5: {1: 316.0, 2: 75.0, 3: 32.0},
    3.5: {1: 3160.0, 2: 748.0, 3: 322.0, 5: 111.0},
    4.5: {1: 31600.0, 2: 7480.0, 3: 3220.0, 5: 1110.0, 10: 263.0},
    5.5: {1: 316000.0, 2: 74800.0, 3: 32200.0, 5: 11100.0, 10: 2630.0},
    6.5: {1: 3160000.0, 2: 748000.0, 3: 322000.0, 5: 111000.0, 10: 26300.0, 50: 925.0},
    7.5: {5: 1110000.0, 10: 263000.0, 50: 9250.0},
    8.5: {5: 11100000.0, 10: 2630000.0, 50: 92500.0},
}


def _round_three_significant(value: float) -> float:
    """Round a positive concentration to no more than three significant figures."""
    if value == 0:
        return 0.0
    return float(round(value, 2 - math.floor(math.log10(abs(value)))))


def iso_ust_limit(
    sinif_n: int | float, partikul_um: float = 0.5, durum: str | None = None
) -> float:
    """ISO 14644-1:2015 maximum concentration, particles/m3.

    Integer classes and listed sizes use Table 1; half-step classes and listed
    sizes use Annex E, Table E.1. For sizes not listed, Annex E Formula E.1 applies.
    ISO Class 8.5 is only applicable in the in-operation state.
    """
    n = sonlu_sayi(sinif_n, "sinif_n")
    d = pozitif(partikul_um, "partikul_um")
    if not (1 <= n <= 9) or not (0.1 <= d <= 5.0):
        raise ValueError("sinif 1-9, çap 0.1-5 um olmali")
    if n == 8.5 and str(durum).strip().lower() != "operasyon":
        raise ValueError(
            "ISO Class 8.5 yalnizca operasyon durumunda uygulanir; durum='operasyon' belirtin"
        )
    size_key = round(d * 10)
    listed_size = abs(d - size_key / 10.0) < 1e-9 and size_key in {1, 2, 3, 5, 10, 50}
    if listed_size:
        if n.is_integer():
            limit = _ISO_CLASS_LIMITS.get(int(n), {}).get(size_key)
        elif n in _ISO_HALF_CLASS_LIMITS:
            limit = _ISO_HALF_CLASS_LIMITS[n].get(size_key)
        else:
            raise ValueError(
                "ISO sinifi tam sayı veya 0.5 artisli Table E.1 sinifi olmali"
            )
        if limit is None:
            raise ValueError(
                "ISO 14644-1 bu sinif/parcacik boyutu icin limit tanımlamıyor"
            )
        return sonuc_sonlu(limit, "ISO partikül konsantrasyon limiti")
    if n.is_integer() or n in _ISO_HALF_CLASS_LIMITS:
        concentration = (10.0**n) * ((0.1 / d) ** 2.08)
        rounded = _round_three_significant(concentration)
        return sonuc_sonlu(rounded, "ISO partikül konsantrasyon limiti")
    raise ValueError("ISO sinifi tam sayı veya 0.5 artisli olmali")


# ISO 14644-1:2015 Annex A, A.4.1/Table A.1.
# For areas > 1,000 m2, A.4.3/Formula A.1 applies.
_SAMPLE_LOCATIONS = (
    (2.0, 1),
    (4.0, 2),
    (6.0, 3),
    (8.0, 4),
    (10.0, 5),
    (24.0, 6),
    (28.0, 7),
    (32.0, 8),
    (36.0, 9),
    (52.0, 10),
    (56.0, 11),
    (64.0, 12),
    (68.0, 13),
    (72.0, 14),
    (76.0, 15),
    (104.0, 16),
    (108.0, 17),
    (116.0, 18),
    (148.0, 19),
    (156.0, 20),
    (192.0, 21),
    (232.0, 22),
    (276.0, 23),
    (352.0, 24),
    (436.0, 25),
    (636.0, 26),
    (1000.0, 27),
)


def ornek_nokta(alan_m2: int | float) -> int:
    """ISO 14644-1:2015 minimum sample locations, count.

    Use Annex A, A.4.1/Table A.1 up to 1,000 m2; for larger areas
    use A.4.3/Formula A.1: NL = ceil(27 * A / 1,000).
    """
    area = pozitif(alan_m2, "alan_m2")
    for area_limit, locations in _SAMPLE_LOCATIONS:
        if area <= area_limit:
            return locations
    estimate = sonuc_sonlu(27.0 * area / 1000.0, "ornekleme noktasi sayısı")
    return math.ceil(estimate)


def basinc_kacak_debi(
    aciklik_m2: int | float,
    dp_pa: float = 12.5,
    rho: float = RHO_HAVA,
    cd: float = 0.65,
) -> float:
    """Fark basincta kaçış debisi, m3/h. Q = Cd*A*kok(2 dp/rho).

    Basınç kademesi ve Cd pratik kabullerdir; açıklık etkili sızıntı alanidir.
    Kapılar/derzler, birden cok sızıntı yolu ve basınç kontrolü ayrı modellenir.
    """
    area = pozitif(aciklik_m2, "aciklik_m2")
    pressure = pozitif(dp_pa, "dp_pa")
    density = pozitif(rho, "rho")
    discharge = sonlu_sayi(cd, "cd")
    if not (0 < discharge <= 1.0):
        raise ValueError("cd (0,1] araliginda olmali")
    volume_flow = discharge * area * math.sqrt(2.0 * pressure / density) * 3600.0
    return sonuc_sonlu(volume_flow, "basınç kacak debisi")


def hepa_sayisi(debi_m3h: int | float, birim_m3h: float = 1000.0) -> int:
    """HEPA filtre adedi. Adet = tavan(debi/birim).

    Birim kapasite katalog degeridir [STANDART-TEYIT: ISO 14644-1/2/4].
    """
    flow = pozitif(debi_m3h, "debi_m3h")
    unit_capacity = pozitif(birim_m3h, "birim_m3h")
    count = sonuc_sonlu(flow / unit_capacity, "HEPA adet orani")
    return math.ceil(count)


def isi_nem_yuku(
    debi_m3h: int | float, dt_k: float = 5.0, dn_g_kg: float = 2.0
) -> tuple[float, float]:
    """Sıcaklık ve nem kontrol yükü: (duyulur_kW, gizli_kW).

    Duyulur = rho*cp*Q*dT/3600; gizli = rho*Q*dn*h_fg/3600,
    h_fg = 2500 kJ/kg. dT ve nem farki proje kabuludur
    [STANDART-TEYIT: ISO 14644-1/2/4].
    """
    flow = pozitif(debi_m3h, "debi_m3h")
    delta_t = negatif_olmayan(dt_k, "dt_k")
    delta_humidity = negatif_olmayan(dn_g_kg, "dn_g_kg")
    sensible = RHO_HAVA * CP_HAVA * (flow / 3600.0) * delta_t
    latent = RHO_HAVA * (flow / 3600.0) * (delta_humidity / 1000.0) * 2500.0
    return (
        sonuc_sonlu(sensible, "duyulur isi yükü"),
        sonuc_sonlu(latent, "gizli isi yükü"),
    )


def maco(
    onceki_gunluk_doz_mg: int | float,
    sonraki_gunluk_doz_mg: int | float,
    parti_buyuklugu_kg: int | float,
    paylasilan_alan_m2: int | float | None = None,
    guvenlik: float = 1000.0,
    sonraki_parti_kg: int | float | None = None,
) -> float:
    """MACO kütlesi, mg: TDDa*MBS / (SF*TDDb).

    TDD günlük terapötik doz, MBS sonraki ürün partisinin kütlesi (kg),
    SF toksikolojik/validasyon güvenlik faktörüdür. ISO 14644 MACO kaynağı
    değildir; HBEL/PDE, ürün toksikolojisi ve onaylı temizlik validasyonu
    esas alınmalıdır.

    paylasilan_alan_m2 geriye dönük API uyumluluğu için korunmuştur ve
    2.0 sürümüne kadar kullanımdan kaldırılacaktır. MACO kütlesinin parçası
    değildir. Alan başına yüzey limiti için maco_yuzey_limiti() kullanın.
    """
    previous_dose = pozitif(onceki_gunluk_doz_mg, "onceki_gunluk_doz_mg")
    next_dose = pozitif(sonraki_gunluk_doz_mg, "sonraki_gunluk_doz_mg")
    batch_mass = pozitif(
        parti_buyuklugu_kg if sonraki_parti_kg is None else sonraki_parti_kg,
        "sonraki_parti_kg",
    )
    safety = pozitif(guvenlik, "guvenlik")
    denominator = sonuc_sonlu(safety * next_dose, "MACO paydasi")
    if denominator <= 0:
        raise ValueError("MACO paydasi sifirdan buyuk olmali")
    numerator = sonuc_sonlu(previous_dose * (batch_mass * 1000000.0), "MACO payi")
    if paylasilan_alan_m2 is not None:
        pozitif(paylasilan_alan_m2, "paylasilan_alan_m2")
        warnings.warn(
            "paylasilan_alan_m2 maco() içinde kullanılmaz; "
            "yüzey limiti için maco_yuzey_limiti() kullanın.",
            DeprecationWarning,
            stacklevel=2,
        )
    return sonuc_sonlu(numerator / denominator, "MACO kütlesi")


def maco_yuzey_limiti(
    onceki_gunluk_doz_mg: int | float,
    sonraki_gunluk_doz_mg: int | float,
    parti_buyuklugu_kg: int | float,
    paylasilan_alan_m2: int | float,
    guvenlik: float = 1000.0,
    sonraki_parti_kg: int | float | None = None,
) -> float:
    """Paylaşılan yüzey için ortalama MACO sınırı, mg/m²."""
    area = pozitif(paylasilan_alan_m2, "paylasilan_alan_m2")
    mass_mg = maco(
        onceki_gunluk_doz_mg,
        sonraki_gunluk_doz_mg,
        parti_buyuklugu_kg,
        guvenlik=guvenlik,
        sonraki_parti_kg=sonraki_parti_kg,
    )
    return sonuc_sonlu(mass_mg / area, "MACO yuzey limiti")
