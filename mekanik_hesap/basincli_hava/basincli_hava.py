"""Basınçlı hava ön hesapları (docs/KATALOG.md 10. başlık).

ISO 1217 kompresör debi performans deneyini, ISO 8573 ise basınçlı hava
kalite sınıflarını ele alır; bu standartlar aşağıdaki tank hacmi
yaklaşımının doğrudan formül kaynağı değildir. Tankın kesintili tüketim
için kaba hacim hesabı CAGI Compressed Air & Gas Handbook, 7. baskı,
2021, Bölüm 4'teki serbest hava/izin verilen basınç düşümü bağıntısına
dayanır. Borulama ve nihai ekipman seçimi ayrıca mühendislik hesabı ister.
"""

import math
from typing import Union

from mekanik_hesap._dogrulama import sonlu_hepsi


DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).


def tuketim_toplam(
    kalemler: list[tuple[Union[int, float], Union[int, float]]],
    eszamanlilik: float = 0.7,
    kacak_pay: float = 0.1,
) -> float:
    """Toplam hava ihtiyaci, Nm3/h.

    kalemler: [(tuketim_Nm3h, adet), ...]; sonuc =
    toplam*eszamanlilik*(1+kacak).
    """
    top = 0.0
    for tuk, adet in kalemler:
        tuketim, sayi = float(tuk), float(adet)
        if not sonlu_hepsi(tuketim, sayi):
            raise ValueError("Tüketim ve adet sonlu sayılar olmalıdır")
        if tuketim < 0 or sayi < 0:
            raise ValueError("Tüketim ve adet negatif olamaz")
        top += tuketim * sayi
    esz = float(eszamanlilik)
    kac = float(kacak_pay)
    if not sonlu_hepsi(esz) or not sonlu_hepsi(kac) or not (0 < esz <= 1.0) or kac < 0:
        raise ValueError(
            "Eşzamanlılık (0,1] aralığında; kaçak payı sonlu ve >=0 olmalıdır"
        )
    return top * esz * (1.0 + kac)


def kompresor_secimi(ihtiyac_nm3h: float, yedek_pay: float = 0.1) -> float:
    """Kompresor kapasitesi, Nm3/h. Kapasite = ihtiyac*(1+yedek)."""
    iht, yed = float(ihtiyac_nm3h), float(yedek_pay)
    if not sonlu_hepsi(iht) or not sonlu_hepsi(yed) or iht <= 0 or yed < 0:
        raise ValueError("İhtiyaç sonlu ve pozitif; yedek payı sonlu ve >=0 olmalıdır")
    return iht * (1.0 + yed)


def tank_hacmi(
    debi_m3min: float,
    dp_bar: float = 1.0,
    bos_sure_dk: float = 2.0,
    p_atm_bar: float = 1.0,
) -> float:
    """Kesintili hava tüketimi için tank hacmi ön tahmini, L.

    V = Q_free * t * P_atm / ΔP * 1000

    debi_m3min serbest hava tüketimidir [m³/min]; dp_bar tankın izin
    verilen basınç farkıdır (P1-P2) [bar]; bos_sure_dk [min];
    p_atm_bar mutlak atmosfer/referans basıncıdır [bar(a)].
    Varsayılan 1,0 bar yaklaşık kabuldür; rakım ve gerçek referans
    koşulları için p_atm_bar açıkça verilmelidir.

    İdeal gaz ve yaklaşık sabit sıcaklık varsayılır; boşalma süresince
    kompresörden tanka hava beslenmediği kabul edilir. Kompresör aynı
    anda besleme yapıyorsa talep debisi ile besleme debisinin net açığı
    kullanılmalıdır. Bu hesap basınçlı kap tasarımı, çevrim sıklığı veya
    basınçlı kap mevzuat uygunluğu değildir.

    Kaynak: CAGI Compressed Air & Gas Handbook, 7. baskı (2021),
    Bölüm 4, Şekil 4.27 ve Şekil 4.28 örneği.
    """
    q_m3m = float(debi_m3min)
    dp = float(dp_bar)
    t_dk = float(bos_sure_dk)
    p_atm = float(p_atm_bar)
    if not sonlu_hepsi(q_m3m, dp, t_dk, p_atm):
        raise ValueError("Girişler sonlu sayılar olmalıdır")
    if q_m3m <= 0 or dp <= 0 or t_dk <= 0 or p_atm <= 0:
        raise ValueError(
            "Debi, basınç farkı, süre ve mutlak atmosfer basıncı pozitif olmalıdır"
        )
    return q_m3m * 1000.0 * t_dk * p_atm / dp


def boru_capi(
    debi_m3h: float, hiz_ms: float = 10.0, p_mutlak_bar: float = 8.0
) -> float:
    """Basınçlı hava borusu iç çapı ön hesabı, mm.

    debi_m3h, 20 °C ve 1,01325 bar(a) referans koşullarındaki serbest
    hava debisidir. Hat havasının da 20 °C olduğu kabulüyle:
        Q_hat = Q_serbest * P_ref / P_hat
        d = sqrt(4*Q_hat/(pi*v))

    Sonuç yalnızca düzgün dairesel boruda ortalama hız ön boyutlandırmasıdır.
    Sıcaklık farklılığı, nem, basınç kaybı, yerel kayıplar, ses hızı/boğulma
    sınırı, gerçek gaz davranışı ve ticari boru iç çapı toleransları dahil
    değildir; nihai boru çapı basınç kaybı ve ekipman koşullarıyla seçilmelidir.
    """
    debi, hiz = float(debi_m3h), float(hiz_ms)
    pmut = float(p_mutlak_bar)
    p_ref = 1.01325  # bar(a), 20 °C serbest hava referansı
    if not sonlu_hepsi(debi, hiz, pmut):
        raise ValueError("Girişler sonlu sayılar olmalıdır")
    if debi <= 0 or hiz <= 0 or pmut <= 0:
        raise ValueError("Debi, hız ve mutlak basınç pozitif olmalıdır")
    q_serbest_m3s = debi / 3600.0
    q_hat_m3s = q_serbest_m3s * p_ref / pmut
    return math.sqrt(4.0 * q_hat_m3s / math.pi / hiz) * 1000.0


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
    """Kurutucu/filtre kapasitesi, Nm3/h. Kapasite =
    debi*(1+artirim). Ciy noktasi sinifi projeye gore
    secilir [STANDART-TEYIT: TS EN 13443, ISO 8573]."""
    debi, pay = float(debi_nm3h), float(artirim)
    if not sonlu_hepsi(debi) or not sonlu_hepsi(pay) or debi <= 0 or pay < 0:
        raise ValueError("Debi sonlu ve pozitif; artırım sonlu ve >=0 olmalıdır")
    return debi * (1.0 + pay)
