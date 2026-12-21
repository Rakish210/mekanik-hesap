"""Iklimlendirme hesapları (docs/KATALOG.md 2. başlık, 12 hesap).

Dayanak: ASHRAE Handbook Fundamentals (soğutma yükü bileşen toplamı),
TS EN 13779 (hava debileri). Katalog karsilastirmalari ve dağıtım
katsayıları pratik/ampiriktir, [STANDART-TEYIT: TS EN 13779, ASHRAE Handbook] ile işaretlidir.
"""

import math

from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    sonlu_sayi,
    sonuc_sonlu,
)

_HAVA_HACIMSEL = 1.2 * 1.005 / 3600.0  # kW per (m3/h*K): ~0.000335
_SU_KATSAYI = 1.161  # kW per (m3/h*K), su


def sogutma_yuku(bilesenler_w: list[int | float], emniyet: float = 0.10) -> float:
    """Soğutma yükü, W. ASHRAE bileşen toplamı + emniyet."""
    if not bilesenler_w:
        raise ValueError("bileşen yukleri boş olamaz")
    components = [negatif_olmayan(value, "bilesen_yuku") for value in bilesenler_w]
    margin = negatif_olmayan(emniyet, "emniyet")
    total = sum(components)
    return sonuc_sonlu(total * (1.0 + margin), "soğutma yükü")


def fancoil_secimi(
    q_oda_w: int | float, katalog_w: list[int | float], emniyet: float = 1.1
) -> float:
    """Fancoil seçimi: yükü karsilayan ilk katalog cihazi, W."""
    load = pozitif(q_oda_w, "q_oda_w")
    factor = pozitif(emniyet, "emniyet")
    if not katalog_w:
        raise ValueError("katalog boş olamaz")
    capacities = sorted(pozitif(value, "katalog_w") for value in katalog_w)
    target = sonuc_sonlu(load * factor, "fancoil hedef kapasitesi")
    for capacity in capacities:
        if capacity >= target:
            return capacity
    raise ValueError("katalogda yeterli cihaz yok")


def santral_debi(q_kw: int | float, dt_k: float = 8.0) -> float:
    """Klima santrali hava debisi, m3/h. V = Q/(rho*cp*dT)."""
    load = pozitif(q_kw, "q_kw")
    delta_t = pozitif(dt_k, "dt_k")
    return sonuc_sonlu(load / (_HAVA_HACIMSEL * delta_t), "santral debisi")


def vrf_dagilimi(ic_kapasiteler_kw: list[int | float], diversity: float = 0.9) -> float:
    """VRF dış ünite kapasitesi, kW. Pratik çeşitlilik katsayılı."""
    if not ic_kapasiteler_kw:
        raise ValueError("iç ünite listesi boş olamaz")
    capacities = [pozitif(value, "ic_kapasite_kw") for value in ic_kapasiteler_kw]
    factor = sonlu_sayi(diversity, "diversity")
    if not (0 < factor <= 1.0):
        raise ValueError("diversity (0,1] araliginda olmalı")
    total = sonuc_sonlu(sum(capacities), "iç ünite kapasite toplamı")
    return sonuc_sonlu(total * factor, "VRF dış ünite kapasitesi")


def chiller_kapasite(q_toplam_kw: int | float, emniyet: float = 0.10) -> float:
    """Chiller kapasitesi, kW. Toplam + emniyet (pratik seçim)."""
    load = pozitif(q_toplam_kw, "q_toplam_kw")
    margin = negatif_olmayan(emniyet, "emniyet")
    return sonuc_sonlu(load * (1.0 + margin), "chiller kapasitesi")


def kule_kapasite(
    q_chiller_kw: int | float, p_komp_kw: int | float, dt_k: float = 5.0
) -> tuple[float, float]:
    """Soğutma kulesi: (rejeksiyon_kW, su_debisi_m3h). Qrej = Q + P."""
    chiller_load = pozitif(q_chiller_kw, "q_chiller_kw")
    compressor_power = negatif_olmayan(p_komp_kw, "p_komp_kw")
    delta_t = pozitif(dt_k, "dt_k")
    rejected_heat = sonuc_sonlu(chiller_load + compressor_power, "rejeksiyon yükü")
    water_flow = sonuc_sonlu(rejected_heat / (_SU_KATSAYI * delta_t), "kule su debisi")
    return rejected_heat, water_flow


def nem_miktari(debi_m3h: int | float, dx_grkg: int | float, rho: float = 1.2) -> float:
    """Nemlendirme/nem alma kapasitesi, kg/h. m = V*rho*dx."""
    flow = pozitif(debi_m3h, "debi_m3h")
    delta_humidity = negatif_olmayan(dx_grkg, "dx_grkg")
    density = pozitif(rho, "rho")
    result = flow * density * delta_humidity / 1000.0
    return sonuc_sonlu(result, "nem miktarı")


def soguk_su_boru(debi_m3h: int | float, hiz_ms: float = 1.0) -> float:
    """Soğuk su boru capi, mm; bir ust standart capa yuvarlanır."""
    flow = pozitif(debi_m3h, "debi_m3h")
    velocity = pozitif(hiz_ms, "hiz_ms")
    diameter_mm = math.sqrt(4.0 * (flow / 3600.0) / math.pi / velocity) * 1000.0
    for nominal_diameter in (15, 20, 25, 32, 40, 50, 65, 80, 100, 125, 150, 200):
        if nominal_diameter >= diameter_mm:
            return float(nominal_diameter)
    return sonuc_sonlu(math.ceil(diameter_mm), "soğuk su boru capi")


def kondens_drenaj(q_kw: int | float) -> int:
    """Kondens drenaj çapı, mm. Pratik tablo."""
    load = pozitif(q_kw, "q_kw")
    if load <= 7:
        return 20
    if load <= 20:
        return 25
    if load <= 60:
        return 32
    return 40


def kanal_kesiti(debi_m3h: int | float, hiz_ms: float = 5.0) -> tuple[float, float]:
    """Hava kanali kesiti, m2 ve esdeger dairesel çap, mm."""
    flow = pozitif(debi_m3h, "debi_m3h")
    velocity = pozitif(hiz_ms, "hiz_ms")
    area = (flow / 3600.0) / velocity
    diameter_mm = math.sqrt(4.0 * area / math.pi) * 1000.0
    return (
        sonuc_sonlu(area, "kanal kesiti"),
        sonuc_sonlu(diameter_mm, "eşdeğer kanal çapı"),
    )


def menfez_adet(debi_m3h: int | float, menfez_m3h: int | float) -> int:
    """Menfez/difüzör adedi. Pratik katalog eşleştirme."""
    flow = pozitif(debi_m3h, "debi_m3h")
    capacity = pozitif(menfez_m3h, "menfez_m3h")
    return math.ceil(flow / capacity)


def taze_hava_orani(v_taze_m3h: int | float, v_toplam_m3h: int | float) -> float:
    """Taze hava oranı, %. TS EN 13779 debi orani."""
    fresh_flow = negatif_olmayan(v_taze_m3h, "v_taze_m3h")
    total_flow = pozitif(v_toplam_m3h, "v_toplam_m3h")
    if fresh_flow > total_flow:
        raise ValueError("taze hava debisi toplam debiyi aşamaz")
    return sonuc_sonlu(100.0 * fresh_flow / total_flow, "taze hava orani")
