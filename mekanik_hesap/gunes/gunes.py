"""Gunes enerjisi hesaplari (docs/KATALOG.md 5. baslik, 5 hesap).

Dayanak: TS EN 12975 (gunes kolektorleri), TS EN 12976
(fabrika yapimi sistemler), TS EN 12977 (ozel sistemler).
Isinim ve verim kabulleri yoresel katalog/olcum ile
netlestirilir [STANDART-TEYIT: TS EN 12975, TS EN 15316-4-3].
"""

from mekanik_hesap._dogrulama import (
    pozitif,
    pozitif_tam_sayi,
    sonlu_sayi,
    sonuc_sonlu,
)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).


def kolektor_alan(
    gunluk_ihtiyac_kwh: float, isinim_kwh_m2gun: float = 4.5, sistem_verim: float = 0.45
) -> float:
    """Gerekli kolektor alani, m2. A = E/(isinim*verim)."""
    energy = pozitif(gunluk_ihtiyac_kwh, "gunluk_ihtiyac_kwh")
    irradiation = pozitif(isinim_kwh_m2gun, "isinim_kwh_m2gun")
    efficiency = sonlu_sayi(sistem_verim, "sistem_verim")
    if not (0 < efficiency <= 1.0):
        raise ValueError("sistem_verim (0,1] araliginda olmali")
    denominator = sonuc_sonlu(irradiation * efficiency, "kolektor alan paydasi")
    if denominator <= 0:
        raise ValueError("isinim ve sistem verimi carpimi pozitif aralikta olmali")
    return sonuc_sonlu(energy / denominator, "kolektor alani")


def gunluk_enerji(
    kisi: float, kisi_basi_l: float = 50.0, t_soguk: float = 10.0, t_sicak: float = 60.0
) -> float:
    """Gunluk sicak su enerji ihtiyaci, kWh. E = V*1.161*dT/1000."""
    people = pozitif_tam_sayi(kisi, "kisi")
    per_person = pozitif(kisi_basi_l, "kisi_basi_l")
    cold_temp = sonlu_sayi(t_soguk, "t_soguk")
    hot_temp = sonlu_sayi(t_sicak, "t_sicak")
    delta_t = sonuc_sonlu(hot_temp - cold_temp, "sicaklik farki")
    if delta_t <= 0:
        raise ValueError("sicak su sicakligi soguk su sicakligindan buyuk olmali")
    volume = sonuc_sonlu(people * per_person, "gunluk sicak su hacmi")
    return sonuc_sonlu(volume * 1.161 * delta_t / 1000.0, "gunluk enerji ihtiyaci")


def gunes_boyler(gunluk_l: float, gunes_karsilama: float = 0.6) -> float:
    """Gunes destekli boyler hacmi, L. Gunluk tuketimin karsilama
    oranina gore pratik secim [STANDART-TEYIT: TS EN 12975, TS EN 15316-4-3]."""
    daily_volume = pozitif(gunluk_l, "gunluk_l")
    solar_fraction = sonlu_sayi(gunes_karsilama, "gunes_karsilama")
    if not (0 < solar_fraction <= 1.0):
        raise ValueError("gunes_karsilama (0,1] araliginda olmali")
    return sonuc_sonlu(daily_volume * solar_fraction, "gunes boyler hacmi")


def solar_pompa(alan_m2: float, ozgul_debi_l_h_m2: float = 30.0) -> float:
    """Solar cevre pompa debisi, L/h. V_dot = A*q_ozgul. Katalog
    araligi pratik [STANDART-TEYIT: TS EN 12975, TS EN 15316-4-3]."""
    area = pozitif(alan_m2, "alan_m2")
    specific_flow = pozitif(ozgul_debi_l_h_m2, "ozgul_debi_l_h_m2")
    return sonuc_sonlu(area * specific_flow, "solar pompa debisi")


def solar_genlesme(
    sistem_hacmi_l: float,
    t_soguk: float = 10.0,
    t_sicak: float = 90.0,
    p_min_bar: float = 1.5,
    p_maks_bar: float = 3.0,
    antifriz_katsayi: float = 1.3,
) -> float:
    """Solar genlesme kabi nominal hacmi, L. Su genlesmesi ve
    antifriz katsayisiyla pratik [STANDART-TEYIT: TS EN 12975, TS EN 15316-4-3]."""
    volume = pozitif(sistem_hacmi_l, "sistem_hacmi_l")
    cold_temp = sonlu_sayi(t_soguk, "t_soguk")
    hot_temp = sonlu_sayi(t_sicak, "t_sicak")
    delta_t = sonuc_sonlu(hot_temp - cold_temp, "sicaklik farki")
    min_pressure = pozitif(p_min_bar, "p_min_bar")
    max_pressure = pozitif(p_maks_bar, "p_maks_bar")
    antifreeze_factor = pozitif(antifriz_katsayi, "antifriz_katsayi")
    if delta_t <= 0 or max_pressure <= min_pressure:
        raise ValueError("sicaklik farki ve basinc araligi pozitif olmali")
    expansion_volume = sonuc_sonlu(
        volume * 0.00043 * delta_t * antifreeze_factor,
        "solar genlesme suyu hacmi",
    )
    if expansion_volume <= 0:
        raise ValueError("solar genlesme suyu hacmi sifirdan buyuk olmali")
    result = expansion_volume * (max_pressure + 1.0) / (max_pressure - min_pressure)
    return sonuc_sonlu(result, "solar genlesme kabi hacmi")


def geri_odeme(
    yatirim_tl: float, yillik_kazanc_kwh: float, birim_fiyat_tl_kwh: float
) -> float:
    """Basit geri odeme suresi, yil. T = yatirim / (kazanc*fiyat)."""
    investment = pozitif(yatirim_tl, "yatirim_tl")
    annual_saving = pozitif(yillik_kazanc_kwh, "yillik_kazanc_kwh")
    unit_price = pozitif(birim_fiyat_tl_kwh, "birim_fiyat_tl_kwh")
    annual_benefit = sonuc_sonlu(annual_saving * unit_price, "yillik ekonomik kazanc")
    if annual_benefit <= 0:
        raise ValueError("yillik ekonomik kazanc pozitif aralikta olmali")
    return sonuc_sonlu(investment / annual_benefit, "geri odeme suresi")
