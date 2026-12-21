"""Basınçlı hava ön hesapları (docs/KATALOG.md 10. başlık).

ISO 1217 kompresör debi performans deneyini, ISO 8573 ise basınçlı hava
kalite sınıflarını ele alır; bu standartlar aşağıdaki tank hacmi
yaklaşımının doğrudan formül kaynağı değildir. Tankın kesintili tüketim
için kaba hacim hesabı CAGI Compressed Air & Gas Handbook, 7. baskı,
2021, Bölüm 4'teki serbest hava/izin verilen basınç düşümü bağıntısına
dayanır. Borulama ve nihai ekipman seçimi ayrıca mühendislik hesabı ister.
"""

import math

from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    sonlu_sayi,
    sonuc_sonlu,
    tam_sayi,
)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).


def tuketim_toplam(
    kalemler: list[tuple[int | float, int | float]],
    eszamanlilik: float = 0.7,
    kacak_pay: float = 0.1,
) -> float:
    """Toplam hava ihtiyaci, Nm3/h.

    kalemler: [(tuketim_Nm3h, adet), ...]; sonuc =
    toplam*eszamanlilik*(1+kacak).
    """
    top = 0.0
    for sira, kalem in enumerate(kalemler, start=1):
        try:
            tuk, adet = kalem
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{sira}. kalem (tuketim, adet) ikilisi olmali") from exc
        tuketim = negatif_olmayan(tuk, f"{sira}. kalem tuketimi")
        sayi = tam_sayi(adet, f"{sira}. kalem adedi")
        if sayi < 0:
            raise ValueError("adet negatif olamaz")
        satir = sonuc_sonlu(tuketim * sayi, "hava tuketim kalemi")
        top = sonuc_sonlu(top + satir, "toplam hava tuketimi")
    esz = sonlu_sayi(eszamanlilik, "eszamanlilik")
    kac = negatif_olmayan(kacak_pay, "kacak_pay")
    if not (0 < esz <= 1.0):
        raise ValueError("eszamanlilik (0,1] araliginda olmali")
    return sonuc_sonlu(top * esz * (1.0 + kac), "toplam hava ihtiyaci")
def kompresor_secimi(ihtiyac_nm3h: float, yedek_pay: float = 0.1) -> float:
    """Kompresor kapasitesi, Nm3/h. Kapasite = ihtiyac*(1+yedek)."""
    ihtiyac = pozitif(ihtiyac_nm3h, "ihtiyac_nm3h")
    yedek = negatif_olmayan(yedek_pay, "yedek_pay")
    return sonuc_sonlu(ihtiyac * (1.0 + yedek), "kompresor kapasitesi")
def tank_hacmi(
    debi_m3min: float,
    dp_bar: float = 1.0,
    bos_sure_dk: float = 2.0,
    p_atm_bar: float = 1.0,
) -> float:
    """Kesintili hava tüketimi için tank hacmi ön tahmini, L.

    V = Q_free * t * P_atm / ΔP * 1000.
    Girdi ve basınç tanımları için fonksiyonun özgün açıklamasındaki
    CAGI Handbook referansı ve uygulama sınırlamaları geçerlidir.
    """
    flow = pozitif(debi_m3min, "debi_m3min")
    pressure_drop = pozitif(dp_bar, "dp_bar")
    duration = pozitif(bos_sure_dk, "bos_sure_dk")
    atmospheric_pressure = pozitif(p_atm_bar, "p_atm_bar")
    numerator = sonuc_sonlu(
        flow * 1000.0 * duration * atmospheric_pressure,
        "tank hacmi payi",
    )
    return sonuc_sonlu(numerator / pressure_drop, "tank hacmi")
def boru_capi(
    debi_m3h: float, hiz_ms: float = 10.0, p_mutlak_bar: float = 8.0
) -> float:
    """Basınçlı hava borusu iç çapı ön hesabı, mm.

    Serbest hava debisi, 20 °C ve 1,01325 bar(a) referans koşullarından
    hat basıncına ideal gaz bağıntısıyla dönüştürülür. Bu bir hız ön
    boyutlandırmasıdır; basınç kaybı ve nihai boru seçimi değildir.
    """
    flow = pozitif(debi_m3h, "debi_m3h")
    velocity = pozitif(hiz_ms, "hiz_ms")
    absolute_pressure = pozitif(p_mutlak_bar, "p_mutlak_bar")
    p_ref = 1.01325
    free_flow = flow / 3600.0
    line_flow = sonuc_sonlu(
        free_flow * p_ref / absolute_pressure, "hat hava debisi"
    )
    if line_flow <= 0:
        raise ValueError("hat hava debisi sayisal hassasiyet araliginda sifira dustu")
    diameter_area = sonuc_sonlu(
        4.0 * line_flow / math.pi / velocity, "boru capi alan terimi"
    )
    if diameter_area <= 0:
        raise ValueError("boru capi alan terimi pozitif olmali")
    return sonuc_sonlu(math.sqrt(diameter_area) * 1000.0, "basincli hava boru capi")
def basinc_kaybi(
    uzunluk_m: float,
    cap_mm: float,
    debi_m3h: float,
    p_mutlak_bar: float = 8.0,
    katsayi: float = 0.02,
) -> float:
    """İzotermal sıkıştırılabilir akışta düz boru basınç kaybı, bar.

    debi_m3h, 20 °C ve 1,01325 bar(a) referans koşullarındaki serbest hava
    debisidir. p_mutlak_bar giriş mutlak basıncı, katsayi sabit Darcy
    sürtünme faktörüdür. İdeal gaz, sabit sıcaklık, yatay/düz boru ve sabit
    Darcy faktörü varsayılır.

    Tam izotermal bağıntı:
        m_dot² = A²*(p1²-p2²) / (R*T*(f*L/D + 2*ln(p1/p2)))

    Çıkış basıncı, fiziksel altsonik dalda bisection ile çözülür. Kritik
    akış/boğulma halinde ValueError üretilir. Yerel kayıplar, değişken
    sürtünme faktörü, ısı geçişi, kot farkı ve gerçek gaz sıkıştırılabilirliği
    dahil değildir; uzun/karmaşık hatlar için segmentli akış analizi gerekir.
    """
    l_m = float(uzunluk_m)
    d_m = float(cap_mm) / 1000.0
    q_free_m3h = float(debi_m3h)
    p1_pa = float(p_mutlak_bar) * 100000.0
    f = float(katsayi)
    t_k = 293.15
    p_ref_pa = 101325.0
    gas_constant = 287.05

    if not sonlu_hepsi(l_m, d_m, q_free_m3h, p1_pa, f):
        raise ValueError("Girişler sonlu sayılar olmalıdır")
    if l_m < 0 or d_m <= 0 or q_free_m3h <= 0 or p1_pa <= 0 or not (0 < f < 1):
        raise ValueError(
            "Uzunluk negatif olamaz; çap, debi ve mutlak basınç pozitif olmalı; f (0,1) aralığında olmalı"
        )
    if l_m == 0:
        return 0.0

    # Serbest hava debisinden kütlesel debi (kg/s) hesaplanır.
    rho_ref = p_ref_pa / (gas_constant * t_k)
    mass_flow = rho_ref * q_free_m3h / 3600.0
    area = math.pi * d_m**2 / 4.0
    mass_flux = mass_flow / area
    friction_length = f * l_m / d_m
    flow_parameter = mass_flux**2 * gas_constant * t_k / p1_pa**2

    if not sonlu_hepsi(friction_length, flow_parameter):
        raise ValueError("Hesaplanan akış parametreleri sonlu aralık dışında")

    # With x=ln(p1/p2), the complete isothermal equation becomes:
    # flow_parameter = (1-exp(-2*x)) / (f*L/D + 2*x).
    # The right-hand side has a maximum at the critical (choked) condition.
    lo_critical, hi_critical = 0.0, 1.0
    while 2.0 * hi_critical - math.log(friction_length + 2.0 * hi_critical + 1.0) < 0.0:
        hi_critical *= 2.0
        if hi_critical > 1024.0:
            raise ValueError("Kritik akış sınırı sayısal aralık dışında")

    for _ in range(100):
        mid = (lo_critical + hi_critical) / 2.0
        residual = 2.0 * mid - math.log(friction_length + 2.0 * mid + 1.0)
        if residual < 0.0:
            lo_critical = mid
        else:
            hi_critical = mid

    x_critical = (lo_critical + hi_critical) / 2.0
    critical_capacity = (1.0 - math.exp(-2.0 * x_critical)) / (
        friction_length + 2.0 * x_critical
    )
    if flow_parameter > critical_capacity * (1.0 + 1e-12):
        raise ValueError(
            "Debi kritik izotermal akış sınırını aşıyor; çap/basınç yeniden boyutlandırılmalı"
        )

    lo, hi = 0.0, x_critical
    for _ in range(100):
        x_mid = (lo + hi) / 2.0
        capacity = (1.0 - math.exp(-2.0 * x_mid)) / (friction_length + 2.0 * x_mid)
        if capacity < flow_parameter:
            lo = x_mid
        else:
            hi = x_mid

    x_out = (lo + hi) / 2.0
    p2_pa = p1_pa * math.exp(-x_out)
    return (p1_pa - p2_pa) / 100000.0


def kurutucu_secimi(debi_nm3h: float, artirim: float = 0.15) -> float:
    """Kurutucu/filtre kapasitesi, Nm3/h. Kapasite = debi*(1+artirim)."""
    flow = pozitif(debi_nm3h, "debi_nm3h")
    margin = negatif_olmayan(artirim, "artirim")
    return sonuc_sonlu(flow * (1.0 + margin), "kurutucu kapasitesi")