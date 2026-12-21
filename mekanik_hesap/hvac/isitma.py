"""Isitma hesaplari (docs/KATALOG.md 1. baslik, 14 hesap).

Dayanak: TS EN 12831 (isitma yuku), TS 825 (yalitim),
TS 2164 (kalorifer tesisati esaslari), TS EN 1264 (yerden isitma),
TS EN 12828 (kapali isitma sistemleri). Pratik/ampirik bagintilar
ayrica isaretlidir; katsayisi bilinmeyen basliga [STANDART-TEYIT: TS EN 12831, TS 2164]
yazilir, standart uydurulmaz.
"""

import math

from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    sonlu_sayi,
    sonuc_sonlu,
)

_SU_OMZGUL_ISI = 1.161  # kWh/m3K esdegeri: 1000 kg/m3 * 4.18 kJ/kgK / 3600 kJ/kWh
_HAVA_OMZGUL = 0.34  # Wh/m3K: havalandirma isisi icin (TS EN 12831)

_STANDART_CAP = (15, 20, 25, 32, 40, 50, 65, 80, 100, 125, 150, 200)


def isi_kaybi_mahal(
    ua_list: list[tuple[int | float, int | float]],
    hacim_m3: int | float,
    hava_degisim: int | float,
    ti_c: int | float,
    td_c: int | float,
) -> tuple[float, float, float]:
    """Mahal isi kaybi, W. TS EN 12831: iletim + havalandirma toplami.

    ua_list: [(U W/m2K, A m2), ...]; hacim_m3: m3; hava_degisim: 1/h;
    ti_c: ic sicaklik C; td_c: dis tasarim sicakligi C.
    Donus: (toplam_W, iletim_W, havalandirma_W).
    """
    indoor_temp = sonlu_sayi(ti_c, "ti_c")
    outdoor_temp = sonlu_sayi(td_c, "td_c")
    delta_t = sonuc_sonlu(indoor_temp - outdoor_temp, "sicaklik farki")
    if delta_t <= 0:
        raise ValueError("ic sicaklik dis sicakliktan buyuk olmali")
    transmission = 0.0
    for u_value, area in ua_list:
        u = negatif_olmayan(u_value, "U")
        a = negatif_olmayan(area, "alan")
        transmission = sonuc_sonlu(transmission + u * a, "iletim katsayisi toplami")
    transmission = sonuc_sonlu(transmission * delta_t, "iletim isi kaybi")
    volume = negatif_olmayan(hacim_m3, "hacim_m3")
    air_changes = negatif_olmayan(hava_degisim, "hava_degisim")
    ventilation = sonuc_sonlu(
        _HAVA_OMZGUL * volume * air_changes * delta_t,
        "havalandirma isi kaybi",
    )
    total = sonuc_sonlu(transmission + ventilation, "toplam mahal isi kaybi")
    return total, transmission, ventilation


def radyator_secimi(
    q_mahal_w: int | float, q_dilim_w: int | float, artirim: float = 1.15
) -> int:
    """Radyator dilim sayisi. Pratik: secim artirim katsayili (TS 2164)."""
    load = pozitif(q_mahal_w, "q_mahal_w")
    section_power = pozitif(q_dilim_w, "q_dilim_w")
    factor = pozitif(artirim, "artirim")
    required_power = sonuc_sonlu(load * factor, "radyator tasarim yuku")
    count = sonuc_sonlu(required_power / section_power, "radyator dilim orani")
    return math.ceil(count)


def yerden_isitma_hatve(q_m2: int | float) -> int:
    """Yerden isitma boru araligi, cm. TS EN 1264 esasli pratik secim."""
    heat_flux = pozitif(q_m2, "q_m2")
    if heat_flux <= 50:
        return 30
    if heat_flux <= 70:
        return 20
    if heat_flux <= 100:
        return 15
    return 10


def devre_debisi(q_w: int | float, dt_k: float = 8.0) -> float:
    """Yerden isitma / radyator devre debisi, m3/h. Q = m*c*dT (su)."""
    heat_load = pozitif(q_w, "q_w")
    delta_t = pozitif(dt_k, "dt_k")
    return sonuc_sonlu(heat_load / (1161.0 * delta_t), "devre debisi")


def boru_capi(debi_m3h: int | float, hiz_ms: int | float) -> float:
    """Boru ic capi, mm; bir ust standart capa yuvarlanir. Pratik (TS 2164)."""
    flow = pozitif(debi_m3h, "debi_m3h")
    velocity = pozitif(hiz_ms, "hiz_ms")
    diameter_mm = sonuc_sonlu(
        math.sqrt(4.0 * (flow / 3600.0) / math.pi / velocity) * 1000.0,
        "boru ic capi",
    )
    for nominal_diameter in _STANDART_CAP:
        if nominal_diameter >= diameter_mm:
            return float(nominal_diameter)
    return sonuc_sonlu(math.ceil(diameter_mm), "boru ic capi")


def pompa_isitma(
    q_kw: int | float, dt_k: float = 20.0, kayip_kpa: float = 30.0
) -> tuple[float, float]:
    """Sirkulasyon pompasi: (debi_m3h, basma_mSS). Pratik secim (TS 2164)."""
    heat_load = pozitif(q_kw, "q_kw")
    delta_t = pozitif(dt_k, "dt_k")
    pressure_loss = negatif_olmayan(kayip_kpa, "kayip_kpa")
    flow = sonuc_sonlu(heat_load / (_SU_OMZGUL_ISI * delta_t), "pompa debisi")
    head = sonuc_sonlu(pressure_loss / 9.807, "pompa basma yuksekligi")
    return flow, head


def genlesme_tanki(
    v_sistem_l: int | float,
    t_soguk: float = 10.0,
    t_sicak: float = 90.0,
    p_min_bar: float = 1.5,
    p_maks_bar: float = 3.0,
) -> float:
    """Kapali genlesme tanki nominal hacmi, L. TS EN 12828 basitlesmis."""
    volume = pozitif(v_sistem_l, "v_sistem_l")
    cold_temp = sonlu_sayi(t_soguk, "t_soguk")
    hot_temp = sonlu_sayi(t_sicak, "t_sicak")
    delta_t = sonuc_sonlu(hot_temp - cold_temp, "sicaklik farki")
    min_pressure = negatif_olmayan(p_min_bar, "p_min_bar")
    max_pressure = pozitif(p_maks_bar, "p_maks_bar")
    if delta_t <= 0 or max_pressure <= min_pressure:
        raise ValueError("sicaklik farki ve basinc araligi pozitif olmali")
    expansion_volume = sonuc_sonlu(volume * 0.00043 * delta_t, "genlesme suyu hacmi")
    result = expansion_volume * (max_pressure + 1.0) / (max_pressure - min_pressure)
    return sonuc_sonlu(result, "genlesme tanki hacmi")


def kazan_kapasitesi(
    q_toplam_kw: int | float, artirim: float = 0.15, boyler_kw: float = 0.0
) -> float:
    """Kazan kapasitesi, kW. TS EN 12831 toplami + artirim + boyler payi."""
    total_load = pozitif(q_toplam_kw, "q_toplam_kw")
    margin = negatif_olmayan(artirim, "artirim")
    cylinder_load = negatif_olmayan(boyler_kw, "boyler_kw")
    return sonuc_sonlu(total_load * (1.0 + margin) + cylinder_load, "kazan kapasitesi")


def baca_cekisi(
    yukseklik_m: int | float,
    t_dis_c: int | float,
    t_baca_c: int | float,
) -> float:
    """Baca cekisi (tabii cekis), Pa. Fizik: dP = H*g*(rho_dis-rho_baca)."""
    height = pozitif(yukseklik_m, "yukseklik_m")
    outside_temp = sonlu_sayi(t_dis_c, "t_dis_c")
    flue_temp = sonlu_sayi(t_baca_c, "t_baca_c")
    outside_temp_k = sonuc_sonlu(outside_temp + 273.15, "dis hava mutlak sicakligi")
    flue_temp_k = sonuc_sonlu(flue_temp + 273.15, "baca mutlak sicakligi")
    if outside_temp_k <= 0 or flue_temp_k <= 0:
        raise ValueError("Mutlak sicakliklar sifirdan buyuk olmali")
    rho_outside = 353.0 / outside_temp_k
    rho_flue = 353.0 / flue_temp_k
    return sonuc_sonlu(9.81 * height * (rho_outside - rho_flue), "baca cekisi")


def balans_kv(debi_m3h: int | float, dp_bar: int | float) -> float:
    """Su için vana Kv değeri, m³/h.

    IEC 60534-1:2023 Kv tanımından, su (SG≈1) için:
        Kv = Q / sqrt(Δp_bar)
    Standart referans koşulu 1 bar vana basınç kaybı ve 5–40 °C sudur.
    Glikol/başka akışkanlar için yoğunluk düzeltmesi gerekir.
    """
    flow = pozitif(debi_m3h, "debi_m3h")
    pressure_drop = pozitif(dp_bar, "dp_bar")
    return sonuc_sonlu(flow / math.sqrt(pressure_drop), "vana Kv")


def uc_yollu_kvs(
    debi_m3h: int | float,
    dp_vana_bar: int | float,
    dp_diger_bar: int | float | None = None,
    otorite_min: float = 0.25,
) -> tuple[float, bool]:
    """Üç yollu vana Kv ve vana otoritesi ön kontrolü."""
    if dp_diger_bar is None:
        raise ValueError("Otorite için devrenin diğer basınç kaybı gereklidir")
    flow = pozitif(debi_m3h, "debi_m3h")
    valve_drop = pozitif(dp_vana_bar, "dp_vana_bar")
    other_drop = negatif_olmayan(dp_diger_bar, "dp_diger_bar")
    authority_min = sonlu_sayi(otorite_min, "otorite_min")
    if not (0 < authority_min <= 1.0):
        raise ValueError("otorite_min (0,1] araliginda olmali")
    kv = balans_kv(flow, valve_drop)
    authority = valve_drop / (valve_drop + other_drop)
    return sonuc_sonlu(kv, "vana Kv"), authority >= authority_min


def esanjor_kapasite(
    debi_m3h: int | float, t_giris: int | float, t_cikis: int | float
) -> float:
    """Plakali esanjor kapasitesi, kW. Q = m*c*dT (su, 1.161 katsayisi)."""
    flow = pozitif(debi_m3h, "debi_m3h")
    inlet_temp = sonlu_sayi(t_giris, "t_giris")
    outlet_temp = sonlu_sayi(t_cikis, "t_cikis")
    delta_t = abs(inlet_temp - outlet_temp)
    if delta_t <= 0:
        raise ValueError("giris ve cikis sicakliklari farkli olmali")
    return sonuc_sonlu(flow * _SU_OMZGUL_ISI * delta_t, "esanjor kapasitesi")


def lmtd(
    t1_sicak: int | float,
    t1_soguk: int | float,
    t2_sicak: int | float,
    t2_soguk: int | float,
) -> float:
    """Logaritmik ortalama sicaklik farki, K. Genel isi transferi."""
    hot_1 = sonlu_sayi(t1_sicak, "t1_sicak")
    cold_1 = sonlu_sayi(t1_soguk, "t1_soguk")
    hot_2 = sonlu_sayi(t2_sicak, "t2_sicak")
    cold_2 = sonlu_sayi(t2_soguk, "t2_soguk")
    delta_1 = sonuc_sonlu(hot_1 - cold_1, "birinci sicaklik farki")
    delta_2 = sonuc_sonlu(hot_2 - cold_2, "ikinci sicaklik farki")
    if delta_1 <= 0 or delta_2 <= 0:
        raise ValueError("uc sicaklik farklari pozitif olmali")
    if abs(delta_1 - delta_2) < 1e-9:
        return delta_1
    log_difference = math.log(delta_1) - math.log(delta_2)
    if log_difference == 0:
        return delta_1
    return sonuc_sonlu(
        (delta_1 - delta_2) / log_difference, "logaritmik ortalama sicaklik farki"
    )


def yakit_tuketimi(
    q_kw: int | float,
    hu_kj_birim: int | float,
    verim: float = 0.9,
    saat: float = 1.0,
) -> float:
    """Yakit tuketimi, birim (hu birimine gore kg veya m3). B = Q*h/(Hu*n)."""
    heat_load = pozitif(q_kw, "q_kw")
    heating_value = pozitif(hu_kj_birim, "hu_kj_birim")
    efficiency = sonlu_sayi(verim, "verim")
    duration = pozitif(saat, "saat")
    if not (0 < efficiency <= 1.0):
        raise ValueError("verim (0,1] araliginda olmali")
    result = heat_load * 3600.0 * duration / (heating_value * efficiency)
    return sonuc_sonlu(result, "yakit tuketimi")


def yalitim_kalinligi(
    u_hedef: int | float, lamda: int | float, r_diger: float = 0.17
) -> float:
    """Gerekli yalitim kalinligi, m. TS 825: d = lamda*(1/U - R_diger)."""
    target_u = pozitif(u_hedef, "u_hedef")
    conductivity = pozitif(lamda, "lamda")
    other_resistance = negatif_olmayan(r_diger, "r_diger")
    required_resistance = 1.0 / target_u - other_resistance
    if required_resistance <= 0:
        raise ValueError("hedef U, mevcut katmanlarla saglaniyor")
    return sonuc_sonlu(conductivity * required_resistance, "yalitim kalinligi")


def zon_debi_dagilimi(
    q_zon_list: list[int | float], dt_k: float = 8.0
) -> tuple[float, list[float], list[float]]:
    """Kollektor zon dagilimi: (toplam_kW, [oran, ...], [debi_m3h, ...])."""
    if not q_zon_list:
        raise ValueError("zon yuk listesi bos olamaz")
    loads = [negatif_olmayan(value, "zon_yuku") for value in q_zon_list]
    delta_t = pozitif(dt_k, "dt_k")
    total = sonuc_sonlu(sum(loads), "toplam zon yuku")
    if total <= 0:
        raise ValueError("toplam zon yuku pozitif olmali")
    shares = [sonuc_sonlu(value / total, "zon payi") for value in loads]
    flows = [
        sonuc_sonlu(value * 1000.0 / (1161.0 * delta_t), "zon debisi")
        for value in loads
    ]
    return total, shares, flows
