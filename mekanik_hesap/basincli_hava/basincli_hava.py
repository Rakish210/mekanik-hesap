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
# Standart madde/baskı teyidi ve proje onayı tamamlanmadı; üretim veya
# uygulama kararlarında kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).


def tuketim_toplam(
    kalemler: list[tuple[int | float, int | float]],
    eszamanlilik: float = 0.7,
    kacak_pay: float = 0.1,
) -> float:
    """Toplam hava ihtiyacı, Nm3/h.

    kalemler: [(tuketim_Nm3h, adet), ...]; sonuç =
    toplam*eşzamanlılık*(1+kaçak).
    """
    top = 0.0
    for sira, kalem in enumerate(kalemler, start=1):
        try:
            tuk, adet = kalem
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{sira}. kalem (tüketim, adet) ikilisi olmalı") from exc
        tuketim = negatif_olmayan(tuk, f"{sira}. kalem tüketimi")
        sayi = tam_sayi(adet, f"{sira}. kalem adedi")
        if sayi < 0:
            raise ValueError("adet negatif olamaz")
        satir = sonuc_sonlu(tuketim * sayi, "hava tüketim kalemi")
        top = sonuc_sonlu(top + satir, "toplam hava tüketimi")
    esz = sonlu_sayi(eszamanlilik, "eszamanlilik")
    kac = negatif_olmayan(kacak_pay, "kacak_pay")
    if not (0 < esz <= 1.0):
        raise ValueError("eşzamanlılık (0,1] araliginda olmalı")
    return sonuc_sonlu(top * esz * (1.0 + kac), "toplam hava ihtiyacı")


def kompresor_secimi(ihtiyac_nm3h: float, yedek_pay: float = 0.1) -> float:
    """Kompresör kapasitesi, Nm3/h. Kapasite = ihtiyaç*(1+yedek)."""
    ihtiyac = pozitif(ihtiyac_nm3h, "ihtiyac_nm3h")
    yedek = negatif_olmayan(yedek_pay, "yedek_pay")
    return sonuc_sonlu(ihtiyac * (1.0 + yedek), "kompresör kapasitesi")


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
    line_flow = sonuc_sonlu(free_flow * p_ref / absolute_pressure, "hat hava debisi")
    if line_flow <= 0:
        raise ValueError("hat hava debisi sayısal hassasiyet araliginda sifira dustu")
    diameter_area = sonuc_sonlu(
        4.0 * line_flow / math.pi / velocity, "boru çapı alan terimi"
    )
    if diameter_area <= 0:
        raise ValueError("boru çapı alan terimi pozitif olmalı")
    return sonuc_sonlu(math.sqrt(diameter_area) * 1000.0, "basınçlı hava boru çapı")


def basinc_kaybi(
    uzunluk_m: float,
    cap_mm: float,
    debi_m3h: float,
    p_mutlak_bar: float = 8.0,
    katsayi: float = 0.02,
) -> float:
    """İzotermal sıkıştırılabilir akışta düz boru basınç kaybı, bar.

    debi_m3h, 20 °C ve 1,01325 bar(a) referans koşullarındaki serbest hava
    debisidir. p_mutlak_bar giriş mutlak basıncı, katsayı sabit Darcy
    sürtünme faktörüdür. İdeal gaz, sabit sıcaklık, yatay/düz boru ve sabit
    Darcy faktörü varsayılır.

    Tam izotermal bağıntı:
        m_dot² = A²*(p1²-p2²) / (R*T*(f*L/D + 2*ln(p1/p2)))

    Çıkış basıncı, fiziksel altsonik dalda bisection ile çözülür. Kritik
    akış/boğulma halinde ValueError üretilir. Yerel kayıplar, değişken
    sürtünme faktörü, ısı geçişi, kot farkı ve gerçek gaz sıkıştırılabilirliği
    dahil değildir; uzun/karmaşık hatlar için segmentli akış analizi gerekir.
    """
    length = negatif_olmayan(uzunluk_m, "uzunluk_m")
    diameter_mm = pozitif(cap_mm, "cap_mm")
    free_flow = pozitif(debi_m3h, "debi_m3h")
    absolute_pressure_bar = pozitif(p_mutlak_bar, "p_mutlak_bar")
    friction_factor = sonlu_sayi(katsayi, "katsayi")
    if not (0 < friction_factor < 1):
        raise ValueError("Darcy katsayısı (0,1) aralığında olmalı")
    if length == 0:
        return 0.0

    diameter_m = sonuc_sonlu(diameter_mm / 1000.0, "boru çapı metre")
    if diameter_m <= 0:
        raise ValueError("boru çapı sayısal hassasiyet aralığında sıfıra düştü")
    inlet_pressure = sonuc_sonlu(
        absolute_pressure_bar * 100000.0, "giriş mutlak basıncı Pa"
    )
    if inlet_pressure <= 0:
        raise ValueError("giriş mutlak basıncı pozitif olmalı")

    temperature_k = 293.15
    reference_pressure_pa = 101325.0
    gas_constant = 287.05
    rho_ref = sonuc_sonlu(
        reference_pressure_pa / (gas_constant * temperature_k),
        "referans hava yoğunluğu",
    )
    mass_flow = sonuc_sonlu(rho_ref * free_flow / 3600.0, "kütlesel debi")
    area = sonuc_sonlu(math.pi * diameter_m**2 / 4.0, "boru kesit alanı")
    if area <= 0:
        raise ValueError("boru kesit alanı sayısal hassasiyet araliginda sifira dustu")
    mass_flux = sonuc_sonlu(mass_flow / area, "kutlesel akis")
    friction_length = sonuc_sonlu(
        friction_factor * length / diameter_m, "sur tunme boyutsuz uzunlugu"
    )
    try:
        flow_parameter_raw = (
            mass_flux**2 * gas_constant * temperature_k / inlet_pressure**2
        )
    except (OverflowError, ZeroDivisionError) as exc:
        raise ValueError("akış parametresi sayısal aralığı aştı") from exc
    flow_parameter = sonuc_sonlu(flow_parameter_raw, "akış parametresi")
    if flow_parameter <= 0:
        raise ValueError("akış parametresi sayısal hassasiyet aralığında sıfıra düştü")

    # With x=ln(p1/p2), the complete isothermal equation becomes:
    # flow_parameter = (1-exp(-2*x)) / (f*L/D + 2*x).
    # The right-hand side has a maximum at the critical (choked) condition.
    lo_critical, hi_critical = 0.0, 1.0
    for _ in range(100):
        residual = 2.0 * hi_critical - math.log(
            friction_length + 2.0 * hi_critical + 1.0
        )
        if residual >= 0:
            break
        hi_critical *= 2.0
        if not math.isfinite(hi_critical) or hi_critical > 1024.0:
            raise ValueError("Kritik akış sınırı sayısal aralık dışında")
    else:
        raise ValueError("Kritik akış sınırı yakınsamadı")

    for _ in range(100):
        mid = (lo_critical + hi_critical) / 2.0
        residual = 2.0 * mid - math.log(friction_length + 2.0 * mid + 1.0)
        if residual < 0.0:
            lo_critical = mid
        else:
            hi_critical = mid

    x_critical = (lo_critical + hi_critical) / 2.0
    critical_capacity = sonuc_sonlu(
        (1.0 - math.exp(-2.0 * x_critical)) / (friction_length + 2.0 * x_critical),
        "kritik akis kapasitesi",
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
    outlet_pressure = sonuc_sonlu(
        inlet_pressure * math.exp(-x_out), "çıkış mutlak basinci"
    )
    pressure_drop_bar = sonuc_sonlu(
        (inlet_pressure - outlet_pressure) / 100000.0,
        "basınç kaybi",
    )
    if pressure_drop_bar <= 0:
        raise ValueError("basınç kaybı sayısal hassasiyet aralığında sıfıra düştü")
    return pressure_drop_bar


def kurutucu_secimi(debi_nm3h: float, artirim: float = 0.15) -> float:
    """Kurutucu/filtre kapasitesi, Nm3/h. Kapasite = debi*(1+artirim)."""
    flow = pozitif(debi_nm3h, "debi_nm3h")
    margin = negatif_olmayan(artirim, "artirim")
    return sonuc_sonlu(flow * (1.0 + margin), "kurutucu kapasitesi")
