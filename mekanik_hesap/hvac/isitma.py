"""Isıtma hesapları (docs/KATALOG.md 1. başlık, 14 hesap).

Dayanak: TS EN 12831 (ısıtma yükü), TS 825 (yalıtım),
TS 2164 (kalorifer tesisatı esaslari), TS EN 1264 (yerden ısıtma),
TS EN 12828 (kapalı ısıtma sistemleri). Pratik/ampirik bagintilar
ayrıca işaretlidir; katsayısı bilinmeyen basliga [STANDART-TEYIT: TS EN 12831, TS 2164]
yazılır, standart uydurulmaz.
"""

import math

from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    sonlu_sayi,
    sonuc_sonlu,
)

_SU_OMZGUL_ISI = 1.161  # kWh/m3K esdegeri: 1000 kg/m3 * 4.18 kJ/kgK / 3600 kJ/kWh
_HAVA_OMZGUL = 0.34  # Wh/m3K: havalandırma isisi icin (TS EN 12831)

_STANDART_CAP = (15, 20, 25, 32, 40, 50, 65, 80, 100, 125, 150, 200)


def isi_kaybi_mahal(
    ua_list: list[tuple[int | float, int | float]],
    hacim_m3: int | float,
    hava_degisim: int | float,
    ti_c: int | float,
    td_c: int | float,
) -> tuple[float, float, float]:
    """Mahal ısı kaybı, W. TS EN 12831: iletim + havalandırma toplamı.

    ua_list: [(U W/m2K, A m2), ...]; hacim_m3: m3; hava_değişim: 1/h;
    ti_c: iç sıcaklık C; td_c: dış tasarım sıcaklığı C.
    Dönüş: (toplam_W, iletim_W, havalandırma_W).
    """
    indoor_temp = sonlu_sayi(ti_c, "ti_c")
    outdoor_temp = sonlu_sayi(td_c, "td_c")
    delta_t = sonuc_sonlu(indoor_temp - outdoor_temp, "sıcaklık farkı")
    if delta_t <= 0:
        raise ValueError("iç sıcaklık dış sicakliktan büyük olmalı")
    transmission = 0.0
    for u_value, area in ua_list:
        u = negatif_olmayan(u_value, "U")
        a = negatif_olmayan(area, "alan")
        transmission = sonuc_sonlu(transmission + u * a, "iletim katsayısı toplamı")
    transmission = sonuc_sonlu(transmission * delta_t, "iletim ısı kaybı")
    volume = negatif_olmayan(hacim_m3, "hacim_m3")
    air_changes = negatif_olmayan(hava_degisim, "hava_degisim")
    ventilation = sonuc_sonlu(
        _HAVA_OMZGUL * volume * air_changes * delta_t,
        "havalandırma ısı kaybı",
    )
    total = sonuc_sonlu(transmission + ventilation, "toplam mahal ısı kaybı")
    return total, transmission, ventilation


def radyatör_secimi(
    q_mahal_w: int | float, q_dilim_w: int | float, artirim: float = 1.15
) -> int:
    """Radyatör dilim sayısı. Pratik: seçim artırım katsayılı (TS 2164)."""
    load = pozitif(q_mahal_w, "q_mahal_w")
    section_power = pozitif(q_dilim_w, "q_dilim_w")
    factor = pozitif(artirim, "artirim")
    required_power = sonuc_sonlu(load * factor, "radyatör tasarım yükü")
    count = sonuc_sonlu(required_power / section_power, "radyatör dilim oranı")
    return math.ceil(count)


def yerden_isitma_hatve(q_m2: int | float) -> int:
    """Yerden ısıtma boru aralığı, cm. TS EN 1264 esasli pratik seçim."""
    heat_flux = pozitif(q_m2, "q_m2")
    if heat_flux <= 50:
        return 30
    if heat_flux <= 70:
        return 20
    if heat_flux <= 100:
        return 15
    return 10


def devre_debisi(q_w: int | float, dt_k: float = 8.0) -> float:
    """Yerden ısıtma / radyatör devre debisi, m3/h. Q = m*c*dT (su)."""
    heat_load = pozitif(q_w, "q_w")
    delta_t = pozitif(dt_k, "dt_k")
    return sonuc_sonlu(heat_load / (1161.0 * delta_t), "devre debisi")


def boru_capi(debi_m3h: int | float, hiz_ms: int | float) -> float:
    """Boru iç çapı, mm; bir ust standart capa yuvarlanır. Pratik (TS 2164)."""
    flow = pozitif(debi_m3h, "debi_m3h")
    velocity = pozitif(hiz_ms, "hiz_ms")
    diameter_mm = sonuc_sonlu(
        math.sqrt(4.0 * (flow / 3600.0) / math.pi / velocity) * 1000.0,
        "boru iç çapı",
    )
    for nominal_diameter in _STANDART_CAP:
        if nominal_diameter >= diameter_mm:
            return float(nominal_diameter)
    return sonuc_sonlu(math.ceil(diameter_mm), "boru iç çapı")


def pompa_isitma(
    q_kw: int | float, dt_k: float = 20.0, kayip_kpa: float = 30.0
) -> tuple[float, float]:
    """Sirkulasyon pompası: (debi_m3h, basma_mSS). Pratik seçim (TS 2164)."""
    heat_load = pozitif(q_kw, "q_kw")
    delta_t = pozitif(dt_k, "dt_k")
    pressure_loss = negatif_olmayan(kayip_kpa, "kayip_kpa")
    flow = sonuc_sonlu(heat_load / (_SU_OMZGUL_ISI * delta_t), "pompa debisi")
    head = sonuc_sonlu(pressure_loss / 9.807, "pompa basma yüksekliği")
    return flow, head


def genlesme_tanki(
    v_sistem_l: int | float,
    t_soguk: float = 10.0,
    t_sicak: float = 90.0,
    p_min_bar: float = 1.5,
    p_maks_bar: float = 3.0,
) -> float:
    """Kapalı genleşme tankı nominal hacmi, L. TS EN 12828 basitlesmis."""
    volume = pozitif(v_sistem_l, "v_sistem_l")
    cold_temp = sonlu_sayi(t_soguk, "t_soguk")
    hot_temp = sonlu_sayi(t_sicak, "t_sicak")
    delta_t = sonuc_sonlu(hot_temp - cold_temp, "sıcaklık farkı")
    min_pressure = negatif_olmayan(p_min_bar, "p_min_bar")
    max_pressure = pozitif(p_maks_bar, "p_maks_bar")
    if delta_t <= 0 or max_pressure <= min_pressure:
        raise ValueError("sıcaklık farkı ve basınç aralığı pozitif olmalı")
    expansion_volume = sonuc_sonlu(volume * 0.00043 * delta_t, "genleşme suyu hacmi")
    result = expansion_volume * (max_pressure + 1.0) / (max_pressure - min_pressure)
    return sonuc_sonlu(result, "genleşme tankı hacmi")


def kazan_kapasitesi(
    q_toplam_kw: int | float, artirim: float = 0.15, boyler_kw: float = 0.0
) -> float:
    """Kazan kapasitesi, kW. TS EN 12831 toplamı + artırım + boyler payi."""
    total_load = pozitif(q_toplam_kw, "q_toplam_kw")
    margin = negatif_olmayan(artirim, "artirim")
    cylinder_load = negatif_olmayan(boyler_kw, "boyler_kw")
    return sonuc_sonlu(total_load * (1.0 + margin) + cylinder_load, "kazan kapasitesi")


def baca_cekisi(
    yukseklik_m: int | float,
    t_dis_c: int | float,
    t_baca_c: int | float,
) -> float:
    """Baca çekişi (tabii çekiş), Pa. Fizik: dP = H*g*(rho_dış-rho_baca)."""
    height = pozitif(yukseklik_m, "yukseklik_m")
    outside_temp = sonlu_sayi(t_dis_c, "t_dis_c")
    flue_temp = sonlu_sayi(t_baca_c, "t_baca_c")
    outside_temp_k = sonuc_sonlu(outside_temp + 273.15, "dış hava mutlak sıcaklığı")
    flue_temp_k = sonuc_sonlu(flue_temp + 273.15, "baca mutlak sıcaklığı")
    if outside_temp_k <= 0 or flue_temp_k <= 0:
        raise ValueError("Mutlak sicakliklar sıfırdan büyük olmalı")
    rho_outside = 353.0 / outside_temp_k
    rho_flue = 353.0 / flue_temp_k
    return sonuc_sonlu(9.81 * height * (rho_outside - rho_flue), "baca çekişi")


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
        raise ValueError("otorite_min (0,1] aralığında olmalı")
    kv = balans_kv(flow, valve_drop)
    authority = valve_drop / (valve_drop + other_drop)
    return sonuc_sonlu(kv, "vana Kv"), authority >= authority_min


def esanjor_kapasite(
    debi_m3h: int | float, t_giris: int | float, t_cikis: int | float
) -> float:
    """Plakali eşanjör kapasitesi, kW. Q = m*c*dT (su, 1.161 katsayısı)."""
    flow = pozitif(debi_m3h, "debi_m3h")
    inlet_temp = sonlu_sayi(t_giris, "t_giris")
    outlet_temp = sonlu_sayi(t_cikis, "t_cikis")
    delta_t = abs(inlet_temp - outlet_temp)
    if delta_t <= 0:
        raise ValueError("giriş ve çıkış sıcaklıkları farklı olmalı")
    return sonuc_sonlu(flow * _SU_OMZGUL_ISI * delta_t, "eşanjör kapasitesi")


def lmtd(
    t1_sicak: int | float,
    t1_soguk: int | float,
    t2_sicak: int | float,
    t2_soguk: int | float,
) -> float:
    """Logaritmik ortalama sıcaklık farkı, K. Genel ısı transferi."""
    hot_1 = sonlu_sayi(t1_sicak, "t1_sicak")
    cold_1 = sonlu_sayi(t1_soguk, "t1_soguk")
    hot_2 = sonlu_sayi(t2_sicak, "t2_sicak")
    cold_2 = sonlu_sayi(t2_soguk, "t2_soguk")
    delta_1 = sonuc_sonlu(hot_1 - cold_1, "birinci sıcaklık farkı")
    delta_2 = sonuc_sonlu(hot_2 - cold_2, "ikinci sıcaklık farkı")
    if delta_1 <= 0 or delta_2 <= 0:
        raise ValueError("uc sıcaklık farklari pozitif olmalı")
    if abs(delta_1 - delta_2) < 1e-9:
        return delta_1
    log_difference = math.log(delta_1) - math.log(delta_2)
    if log_difference == 0:
        return delta_1
    return sonuc_sonlu(
        (delta_1 - delta_2) / log_difference, "logaritmik ortalama sıcaklık farkı"
    )


def yakit_tuketimi(
    q_kw: int | float,
    hu_kj_birim: int | float,
    verim: float = 0.9,
    saat: float = 1.0,
) -> float:
    """Yakıt tüketimi, birim (hu birimine göre kg veya m3). B = Q*h/(Hu*n)."""
    heat_load = pozitif(q_kw, "q_kw")
    heating_value = pozitif(hu_kj_birim, "hu_kj_birim")
    efficiency = sonlu_sayi(verim, "verim")
    duration = pozitif(saat, "saat")
    if not (0 < efficiency <= 1.0):
        raise ValueError("verim (0,1] aralığında olmalı")
    result = heat_load * 3600.0 * duration / (heating_value * efficiency)
    return sonuc_sonlu(result, "yakıt tüketimi")


def yalitim_kalinligi(
    u_hedef: int | float, lamda: int | float, r_diger: float = 0.17
) -> float:
    """Gerekli yalıtım kalinligi, m. TS 825: d = lamda*(1/U - R_diger)."""
    target_u = pozitif(u_hedef, "u_hedef")
    conductivity = pozitif(lamda, "lamda")
    other_resistance = negatif_olmayan(r_diger, "r_diger")
    required_resistance = 1.0 / target_u - other_resistance
    if required_resistance <= 0:
        raise ValueError("hedef U, mevcut katmanlarla sağlanıyor")
    return sonuc_sonlu(conductivity * required_resistance, "yalıtım kalinligi")


def zon_debi_dagilimi(
    q_zon_list: list[int | float], dt_k: float = 8.0
) -> tuple[float, list[float], list[float]]:
    """Kollektör zon dağılımı: (toplam_kW, [oran, ...], [debi_m3h, ...])."""
    if not q_zon_list:
        raise ValueError("zon yük listesi boş olamaz")
    loads = [negatif_olmayan(value, "zon_yuku") for value in q_zon_list]
    delta_t = pozitif(dt_k, "dt_k")
    total = sonuc_sonlu(sum(loads), "toplam zon yükü")
    if total <= 0:
        raise ValueError("toplam zon yükü pozitif olmalı")
    shares = [sonuc_sonlu(value / total, "zon payı") for value in loads]
    flows = [
        sonuc_sonlu(value * 1000.0 / (1161.0 * delta_t), "zon debisi")
        for value in loads
    ]
    return total, shares, flows
