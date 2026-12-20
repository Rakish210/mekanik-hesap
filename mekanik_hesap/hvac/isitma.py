"""Isitma hesaplari (KATALOG.md 1. baslik, 14 hesap).

Dayanak: TS EN 12831 (isitma yuku), TS 825 (yalitim),
TS 2164 (kalorifer tesisati esaslari), TS EN 1264 (yerden isitma),
TS EN 12828 (kapali isitma sistemleri). Pratik/ampirik bagintilar
ayrica isaretlidir; katsayisi bilinmeyen basliga [STANDART-TEYIT: TS EN 12831, TS 2164]
yazilir, standart uydurulmaz.
"""

import math
from typing import Union

from mekanik_hesap._dogrulama import negatif_olmayan, sonlu_sayi

_SU_OMZGUL_ISI = 1.161  # kWh/m3K esdegeri: 1000 kg/m3 * 4.18 kJ/kgK / 3600 kJ/kWh
_HAVA_OMZGUL = 0.34  # Wh/m3K: havalandirma isisi icin (TS EN 12831)

_STANDART_CAP = (15, 20, 25, 32, 40, 50, 65, 80, 100, 125, 150, 200)


def isi_kaybi_mahal(
    ua_list: list[tuple[Union[int, float], Union[int, float]]],
    hacim_m3: Union[int, float],
    hava_degisim: Union[int, float],
    ti_c: Union[int, float],
    td_c: Union[int, float],
) -> tuple[float, float, float]:
    """Mahal isi kaybi, W. TS EN 12831: iletim + havalandirma toplami.

    ua_list: [(U W/m2K, A m2), ...]; hacim_m3: m3; hava_degisim: 1/h;
    ti_c: ic sicaklik C; td_c: dis tasarim sicakligi C.
    Donus: (toplam_W, iletim_W, havalandirma_W).
    """
    ti = sonlu_sayi(ti_c, "ti_c")
    td = sonlu_sayi(td_c, "td_c")
    dt = ti - td
    if dt <= 0:
        raise ValueError("ic sicaklik dis sicakliktan buyuk olmali")
    iletim = 0.0
    for u, a in ua_list:
        iletim += negatif_olmayan(u, "U") * negatif_olmayan(a, "alan")
    iletim *= dt
    hacim = negatif_olmayan(hacim_m3, "hacim_m3")
    degisim = negatif_olmayan(hava_degisim, "hava_degisim")
    hav = _HAVA_OMZGUL * hacim * degisim * dt
    return iletim + hav, iletim, hav


def radyator_secimi(
    q_mahal_w: Union[int, float], q_dilim_w: Union[int, float], artirim: float = 1.15
) -> int:
    """Radyator dilim sayisi. Pratik: secim artirim katsayili (TS 2164)."""
    q = float(q_mahal_w) * float(artirim)
    if q <= 0 or float(q_dilim_w) <= 0:
        raise ValueError("yuk ve dilim gucu pozitif olmali")
    return int(math.ceil(q / float(q_dilim_w)))


def yerden_isitma_hatve(q_m2: Union[int, float]) -> int:
    """Yerden isitma boru araligi, cm. TS EN 1264 esasli pratik secim."""
    q = float(q_m2)
    if q <= 0:
        raise ValueError("isi akisi pozitif olmali")
    if q <= 50:
        return 30
    if q <= 70:
        return 20
    if q <= 100:
        return 15
    return 10


def devre_debisi(q_w: Union[int, float], dt_k: float = 8.0) -> float:
    """Yerden isitma / radyator devre debisi, m3/h. Q = m*c*dT (su)."""
    q_w, dt_k = float(q_w), float(dt_k)
    if q_w <= 0 or dt_k <= 0:
        raise ValueError("yuk ve sicaklik farki pozitif olmali")
    return q_w / (1161.0 * dt_k)


def boru_capi(debi_m3h: Union[int, float], hiz_ms: Union[int, float]) -> float:
    """Boru ic capi, mm; bir ust standart capa yuvarlanir. Pratik (TS 2164)."""
    debi_m3h, hiz_ms = float(debi_m3h), float(hiz_ms)
    if debi_m3h <= 0 or hiz_ms <= 0:
        raise ValueError("debi ve hiz pozitif olmali")
    d_mm = math.sqrt(4.0 * (debi_m3h / 3600.0) / math.pi / hiz_ms) * 1000.0
    for cap in _STANDART_CAP:
        if cap >= d_mm:
            return float(cap)
    return float(math.ceil(d_mm))


def pompa_isitma(
    q_kw: Union[int, float], dt_k: float = 20.0, kayip_kpa: float = 30.0
) -> tuple[float, float]:
    """Sirkulasyon pompasi: (debi_m3h, basma_mSS). Pratik secim (TS 2164)."""
    q_kw, dt_k, kayip_kpa = float(q_kw), float(dt_k), float(kayip_kpa)
    if q_kw <= 0 or dt_k <= 0 or kayip_kpa < 0:
        raise ValueError("girisler gecerli olmali")
    debi = q_kw / (_SU_OMZGUL_ISI * dt_k)
    return debi, kayip_kpa / 9.807


def genlesme_tanki(
    v_sistem_l: Union[int, float],
    t_soguk: float = 10.0,
    t_sicak: float = 90.0,
    p_min_bar: float = 1.5,
    p_maks_bar: float = 3.0,
) -> float:
    """Kapali genlesme tanki nominal hacmi, L. TS EN 12828 basitlesmis.

    Ve = V*beta*dT (su beta ~ 0.00043); Vn = Ve*(Pmaks+1)/(Pmaks-Pmin).
    """
    v = float(v_sistem_l)
    dt = float(t_sicak) - float(t_soguk)
    p_min, p_maks = float(p_min_bar), float(p_maks_bar)
    if v <= 0 or dt <= 0 or p_maks <= p_min:
        raise ValueError("girisler gecerli olmali")
    ve = v * 0.00043 * dt
    return ve * (p_maks + 1.0) / (p_maks - p_min)


def kazan_kapasitesi(
    q_toplam_kw: Union[int, float], artirim: float = 0.15, boyler_kw: float = 0.0
) -> float:
    """Kazan kapasitesi, kW. TS EN 12831 toplami + artirim + boyler payi."""
    return float(q_toplam_kw) * (1.0 + float(artirim)) + float(boyler_kw)


def baca_cekisi(
    yukseklik_m: Union[int, float],
    t_dis_c: Union[int, float],
    t_baca_c: Union[int, float],
) -> float:
    """Baca cekisi (tabii cekis), Pa. Fizik: dP = H*g*(rho_dis-rho_baca).

    [STANDART-TEYIT: TS EN 12831, TS 2164]: baca kesit tayini pratik katsayilari icin.
    """
    h = float(yukseklik_m)
    if h <= 0:
        raise ValueError("baca yuksekligi pozitif olmali")
    rho_dis = 353.0 / (273.15 + float(t_dis_c))
    rho_baca = 353.0 / (273.15 + float(t_baca_c))
    return 9.81 * h * (rho_dis - rho_baca)


def balans_kv(debi_m3h: Union[int, float], dp_bar: Union[int, float]) -> float:
    """Su için vana Kv değeri, m³/h.

    IEC 60534-1:2023 Kv tanımından, su (SG≈1) için:
        Kv = Q / sqrt(Δp_bar)
    Standart referans koşulu 1 bar vana basınç kaybı ve 5–40 °C sudur.
    Glikol/başka akışkanlar için yoğunluk düzeltmesi gerekir.
    """
    debi, dp = float(debi_m3h), float(dp_bar)
    if not all(math.isfinite(x) for x in (debi, dp)) or debi <= 0 or dp <= 0:
        raise ValueError("Su debisi ve vana basınç farkı sonlu ve pozitif olmalıdır")
    return debi / math.sqrt(dp)


def uc_yollu_kvs(
    debi_m3h: Union[int, float],
    dp_vana_bar: Union[int, float],
    dp_diger_bar: Union[int, float] | None = None,
    otorite_min: float = 0.25,
) -> tuple[float, bool]:
    """Üç yollu vana Kv ve vana otoritesi ön kontrolü.

    dp_vana_bar vana üzerindeki tam açık tasarım basınç kaybı,
    dp_diger_bar kontrol edilen aynı akış yolunun kalanındaki kayıptır.
    Otorite = Δp_vana/(Δp_vana+Δp_diger). Gerçek otorite için kalan devre
    basınç kaybı zorunludur. Dönen bool yalnızca verilen eşik karşılaştırmasıdır;
    üç yollu karışım/yönlendirme portlarının üretici karakteristiğini modellemez.
    """
    dp_vana = float(dp_vana_bar)
    if dp_diger_bar is None:
        raise ValueError("Otorite için devrenin diğer basınç kaybı gereklidir")
    dp_diger = float(dp_diger_bar)
    esik = float(otorite_min)
    debi = float(debi_m3h)
    if not all(math.isfinite(x) for x in (debi, dp_vana, dp_diger, esik)):
        raise ValueError("Debi, basınç kayıpları ve otorite eşiği sonlu olmalıdır")
    if debi <= 0 or dp_vana <= 0 or dp_diger < 0 or not (0 < esik <= 1):
        raise ValueError(
            "Debi/valf kaybı pozitif; diğer kayıp >=0 ve otorite eşiği (0,1] olmalıdır"
        )
    kvs = balans_kv(debi, dp_vana)
    otorite = dp_vana / (dp_vana + dp_diger)
    return kvs, otorite >= esik


def esanjor_kapasite(
    debi_m3h: Union[int, float], t_giris: Union[int, float], t_cikis: Union[int, float]
) -> float:
    """Plakali esanjor kapasitesi, kW. Q = m*c*dT (su, 1.161 katsayisi)."""
    dt = abs(float(t_giris) - float(t_cikis))
    if float(debi_m3h) <= 0 or dt <= 0:
        raise ValueError("debi ve sicaklik farki pozitif olmali")
    return float(debi_m3h) * _SU_OMZGUL_ISI * dt


def lmtd(
    t1_sicak: Union[int, float],
    t1_soguk: Union[int, float],
    t2_sicak: Union[int, float],
    t2_soguk: Union[int, float],
) -> float:
    """Logaritmik ortalama sicaklik farki, K. Genel isi transferi."""
    a = float(t1_sicak) - float(t1_soguk)
    b = float(t2_sicak) - float(t2_soguk)
    if a <= 0 or b <= 0:
        raise ValueError("uc sicaklik farklari pozitif olmali")
    if abs(a - b) < 1e-9:
        return a
    return (a - b) / math.log(a / b)


def yakit_tuketimi(
    q_kw: Union[int, float],
    hu_kj_birim: Union[int, float],
    verim: float = 0.9,
    saat: float = 1.0,
) -> float:
    """Yakit tuketimi, birim (hu birimine gore kg veya m3). B = Q*h/(Hu*n)."""
    q_kw, hu, verim = float(q_kw), float(hu_kj_birim), float(verim)
    if q_kw <= 0 or hu <= 0 or not (0 < verim <= 1.0):
        raise ValueError("girisler gecerli olmali")
    return q_kw * 3600.0 * float(saat) / (hu * verim)


def yalitim_kalinligi(
    u_hedef: Union[int, float], lamda: Union[int, float], r_diger: float = 0.17
) -> float:
    """Gerekli yalitim kalinligi, m. TS 825: d = lamda*(1/U - R_diger)."""
    u_hedef, lamda = float(u_hedef), float(lamda)
    if u_hedef <= 0 or lamda <= 0:
        raise ValueError("U ve lamda pozitif olmali")
    r_gerek = 1.0 / u_hedef - float(r_diger)
    if r_gerek <= 0:
        raise ValueError("hedef U, mevcut katmanlarla saglaniyor")
    return lamda * r_gerek


def zon_debi_dagilimi(
    q_zon_list: list[Union[int, float]], dt_k: float = 8.0
) -> tuple[float, list[float], list[float]]:
    """Kollektor zon dagilimi: (toplam_kW, [oran, ...], [debi_m3h, ...]).

    Debiler Q=m_dot*c_p*dT bagintisiyla hesaplanir; su icin
    1.161 kWh/(m3 K) kullanilir. Tum zonlarda ayni sicaklik farki
    varsayilir; dt_k zon gidiş-dönüş sicaklik farkidir.
    """
    yukler = [float(q) for q in q_zon_list]
    dt = float(dt_k)
    if not yukler or any(q < 0 for q in yukler) or sum(yukler) <= 0 or dt <= 0:
        raise ValueError("zon yukleri ve sicaklik farki gecerli olmali")
    toplam = sum(yukler)
    oranlar = [q / toplam for q in yukler]
    debiler = [q * 1000.0 / (1161.0 * dt) for q in yukler]
    return toplam, oranlar, debiler
