"""Dogalgaz hesap motoru: TTT, HBK-hiz, isil genlesme, konsol,
basin kaybi, boru capi, sayac, baca ve havalandirma menfezi,
alarm/selenoid zonu (docs/KATALOG.md 8. baslik).

Dayanak: TS 7363 (ic tesisat), TS 13384 (baca). Basin kaybi
Darcy-Weisbach ile gaz yogunlugu uzerinden bulunur (fizik tabanli;
colebrook modulu kullanilir). TTT/HBK-hiz/isil-genlesme/konsol
formulleri kaynak modulden alinmistir.
"""

import math

from mekanik_hesap import colebrook
from mekanik_hesap._dogrulama import sonlu_hepsi

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).


def ttt_toplam(
    kalemler: list[tuple[int | float, int | float]],
) -> tuple[float, list[float]]:
    """kalemler: [(birim_tuketim, adet), ...] -> (toplam, detay_list)"""
    detay = []
    toplam = 0.0
    for birim, adet in kalemler:
        birim_debi = float(birim)
        sayi = float(adet)
        if not sonlu_hepsi(birim_debi, sayi):
            raise ValueError("birim tüketim ve adet sonlu olmalıdır")
        if birim_debi < 0 or sayi < 0 or not sayi.is_integer():
            raise ValueError(
                "birim tüketim negatif olamaz; adet negatif olmayan tam sayı olmalıdır"
            )
        satir = birim_debi * sayi
        detay.append(satir)
        toplam += satir
    return toplam, detay


# V = Q_act/A: Q m3/h -> m3/s (/3600), A = pi*D^2/4 with D in mm -> m2 (/1e6).
# Sabit K0 = 4e6/(3600*pi) = 353.677 (P=1 bar abs, Q_act = Q).
_K0_HIZ = 4e6 / (3600.0 * math.pi)


def _hiz_katsayisi(
    p_ref: float = 1.01325,
    t_ref_c: float = 0.0,
    t_gaz_c: float = 15.0,
) -> float:
    """V = katsayi * Q / (P_abs * D^2) icin katsayi (P_abs bar, D mm).

    Q_act = Q_ref * (p_ref / P_abs) * (T_gaz / T_ref) (ideal gaz, Kelvin).
    Varsayilan (p_ref=1,01325 bar, T_ref=0 C, T_gaz=15 C) muhafazakar
    katsayi 378,0 verir; Q 15 C referansli ise t_ref_c=15 girilmelidir (~358,4).
    """
    t_ref_k = 273.15 + float(t_ref_c)
    t_gaz_k = 273.15 + float(t_gaz_c)
    if not sonlu_hepsi(p_ref, t_ref_k, t_gaz_k):
        raise ValueError("referans kosullari sonlu olmali")
    if p_ref <= 0 or t_ref_k <= 0 or t_gaz_k <= 0:
        raise ValueError("referans basinc ve mutlak sicakliklar pozitif olmali")
    return _K0_HIZ * float(p_ref) * (t_gaz_k / t_ref_k)


_KATSAYI_VARSAYILAN = _hiz_katsayisi()  # ~378,0


def hbk_hiz(
    Q: int | float,
    P: int | float,
    Dmm: int | float,
    *,
    p_ref: float = 1.01325,
    t_ref_c: float = 0.0,
    t_gaz_c: float = 15.0,
) -> float:
    """Hat ici gaz hizi, m/s; V = katsayi*Q/(D^2*P_abs).

    Q: debi (m3/h, referans kosullarinda). P: mutlak basinc (bar).
    D: gercek ic cap (mm). Referans kosullari (p_ref, t_ref_c) ve gaz
    sicakligi (t_gaz_c) anahtar parametrelerdir; varsayilan muhafazakar
    (378). Dagitim sirketi referansi 15 C ise t_ref_c=15 girilmelidir.
    Dagitim sirketi sartnamesiyle teyit edilmeden farkli referans
    kullanilmamalidir.
    """
    Q = float(Q)
    P = float(P)
    Dmm = float(Dmm)
    if not sonlu_hepsi(Q, P, Dmm):
        raise ValueError("girisler sonlu sayilar olmali")
    if Q < 0 or P <= 0 or Dmm <= 0:
        raise ValueError("Q negatif olmayan; P ve D pozitif olmali")
    katsayi = _hiz_katsayisi(p_ref, t_ref_c, t_gaz_c)
    return katsayi * Q / (P * Dmm * Dmm)


def isil_genlesme(Lo: int | float, a: int | float, dT: int | float) -> float:
    """Isil uzama, metre."""
    uzunluk, katsayi, delta_t = float(Lo), float(a), float(dT)
    if not sonlu_hepsi(uzunluk, katsayi, delta_t):
        raise ValueError(
            "uzunluk, genleşme katsayısı ve sıcaklık farkı sonlu olmalıdır"
        )
    if uzunluk <= 0 or katsayi <= 0:
        raise ValueError("uzunluk ve genleşme katsayısı pozitif olmalıdır")
    return uzunluk * katsayi * delta_t


def konsol_pmax(
    A_cm2: int | float,
    D_cm: int | float,
    L_m: int | float,
    EF: int | float,
) -> float:
    """Konsol tasiyici yuk, kg."""
    A_cm2 = float(A_cm2)
    D_cm = float(D_cm)
    L_m = float(L_m)
    EF = float(EF)
    if not sonlu_hepsi(A_cm2, D_cm, L_m, EF):
        raise ValueError("girişler sonlu sayılar olmalıdır")
    if A_cm2 <= 0 or D_cm <= 0 or L_m <= 0 or EF <= 0:
        raise ValueError("A, D, L ve EF pozitif olmalıdır")
    return 885.0 * A_cm2 * D_cm / (L_m * EF)


def konsol_guvenli_mi(F: int | float, Pmax: int | float) -> bool:
    """Tasiyici yuk guvenlik taramasi; F and Pmax must be non-negative loads.

    The boolean comparison is not a structural design check: load combinations,
    eccentricity, connection/anchor strength and material resistance are omitted.
    """
    load, capacity = float(F), float(Pmax)
    if not sonlu_hepsi(load) or not sonlu_hepsi(capacity) or load < 0 or capacity <= 0:
        raise ValueError(
            "yuk sonlu/non-negatif ve tasima kapasitesi sonlu/pozitif olmali"
        )
    return capacity > load


# FAZ 4 ekleri: basin kaybi/sayac/baca/menfez/alarm hesaplari tek
# kaynak olarak `mekanik_hesap.gaz` modundedir; mevcut `gas`
# importlari bozulmamasi icin burada yeniden disari acilir.


# Kuru hava yogunlugu, kg/m3 (0 C, 101.325 kPa); dogalgaz bagil
# yogunlugu ~0.6 pratik kabul [STANDART-TEYIT: TS 7363, TS 13384].
_RHO_HAVA = 1.293
_GAZ_BAGIL = 0.6
_G = 9.81


def gaz_yogunlugu(basinc_mbar: int | float) -> float:
    """Isletme basincinda gaz yogunlugu, kg/m3 (izotermal ideal gaz)."""
    p = float(basinc_mbar)
    if not sonlu_hepsi(p) or p <= 0:
        raise ValueError("basinc sonlu ve pozitif olmali")
    return _RHO_HAVA * _GAZ_BAGIL * (1013.25 + p) / 1013.25


def basinc_kaybi(
    uzunluk_m: int | float,
    debi_m3h: int | float,
    cap_mm: int | float,
    basinc_mbar: int | float,
    puruzluluk_mm: int | float = 0.05,
    zeta: int | float = 2.0,
) -> float:
    """Boru basin kaybi, mbar. Darcy-Weisbach + colebrook surtunmesi.

    Yaklasim: yogunluk ve hiz giris basincindadir. Dusuk basincli dagitimda
    (dP/p <= %15) mean-yogunluk cozumune gore hata %0,4'ten kucuktur
    (tests/test_matematik_referans.py). Cikis basinci pozitif kalmazsa hata verilir.

    Kademe (21/50/300 mbar) yogunluk uzerinden dikkate alinir.
    Puruzluluk ve yerel kayip katsayisi pratik [STANDART-TEYIT: TS 7363, TS 13384].
    """
    l_m = float(uzunluk_m)
    debi = float(debi_m3h)
    cap = float(cap_mm)
    basinc = float(basinc_mbar)
    puruz = float(puruzluluk_mm)
    yerel = float(zeta)
    if not sonlu_hepsi(l_m, debi, cap, basinc, puruz, yerel):
        raise ValueError("girisler sonlu sayilar olmali")
    if l_m < 0 or debi < 0 or cap <= 0 or basinc <= 0 or puruz < 0 or yerel < 0:
        raise ValueError(
            "uzunluk/debi/puruzluluk/zeta negatif olamaz; cap ve basinc pozitif olmali"
        )
    rho = gaz_yogunlugu(basinc)
    d = cap / 1000.0
    # Debi normal m3/h -> isletme sartlarinda hiz
    q_isletme = debi / 3600.0 * 1013.25 / (1013.25 + basinc)
    v = q_isletme / (math.pi * d * d / 4.0)
    if v <= 0:
        return 0.0
    mu = 1.1e-5  # dogalgaz dinamik viskozite, Pa.s (pratik)
    re = colebrook.reynolds(rho, v, d, mu)
    f = colebrook.colebrook(re, puruz / 1000.0, d)
    dp_pa = (f * l_m / d + yerel) * rho * v * v / 2.0
    dp_mbar = dp_pa / 100.0
    if dp_mbar >= basinc:
        # Fiziksel olarak cikis basinci pozitif kalmali; aksi halde hat
        # yetersiz boyutlandirilmistir.
        raise ValueError(
            "basinc kaybi giris basincini asiyor; cap veya debi yeniden boyutlandirilmali"
        )
    return dp_mbar


def boru_capi(
    debi_m3h: int | float,
    basinc_mbar: int | float,
    hiz_sinir_ms: float = 6.0,
) -> float:
    """Ön gaz boru çapı seçimi, mm; bir üst dizin çapına yuvarlanır.

    V = 378*Q/(P_abs*D²) (muhafazakar varsayılan referans) bağıntısına göre
    hız sınırını sağlayan çapı seçer. Referans koşulları yerel dağıtım
    şirketi şartnamesiyle teyit edilmelidir. P mutlak basınçtır.
    Bu işlem sürtünme basınç kaybı, gerçek boru iç çapı/et kalınlığı veya
    regülatör ve sayaç kayıplarının nihai kontrolünün yerine geçmez.
    """

    q = float(debi_m3h)
    basinc = float(basinc_mbar)
    p_bar = (1013.25 + basinc) / 1000.0
    v_lim = float(hiz_sinir_ms)
    if not sonlu_hepsi(q, basinc, p_bar, v_lim):
        raise ValueError("girisler sonlu sayilar olmali")
    if q <= 0 or basinc < 0 or p_bar <= 0 or v_lim <= 0:
        raise ValueError("girisler pozitif olmali")
    d_mm = math.sqrt(_KATSAYI_VARSAYILAN * q / (p_bar * v_lim))
    for cap in (15, 20, 25, 32, 40, 50, 65, 80, 100, 150, 200):
        if cap >= d_mm:
            return float(cap)
    return float(math.ceil(d_mm))


# Anma debisine gore sayac sinifi (m3/h), pratik secim
# [STANDART-TEYIT: TS 7363, TS 13384]; G serisi EN 1359 esaslidir.
_SAYAC = (
    ("G4", 6.0),
    ("G6", 10.0),
    ("G10", 16.0),
    ("G16", 25.0),
    ("G25", 40.0),
    ("G40", 65.0),
    ("G65", 100.0),
    ("G100", 160.0),
)


def sayac_secimi(debi_m3h: int | float) -> str:
    """Sayac sinifi secimi. Debiyi karsilayan ilk G sinifi doner."""
    q = float(debi_m3h)
    if not sonlu_hepsi(q) or q <= 0:
        raise ValueError("debi sonlu ve pozitif olmalıdır")
    for sinif, qmaks in _SAYAC:
        if q <= qmaks:
            return sinif
    raise ValueError("debi sayac araligini asiyor")


def havalandirma_menfezi(guc_kw: int | float, katsayi_cm2_kw: float = 3.0) -> float:
    """Havalandirma menfez alani, cm2. A = P*k.

    Katsayi TS 7363 esasli pratik kabul [STANDART-TEYIT: TS 7363, TS 13384]; alt/ust
    menfez dagilimi ve yerlesim sarti dagitim sirketi onayina tabidir.
    """
    p, k = float(guc_kw), float(katsayi_cm2_kw)
    if not sonlu_hepsi(p, k) or p <= 0 or k <= 0:
        raise ValueError("güç ve katsayı sonlu ve pozitif olmalıdır")
    return p * k


def baca_kesiti(guc_kw: int | float, katsayi_cm2_kw: float = 0.5) -> float:
    """Baca kesit alani, cm2. A = P*k (TS 13384 esasli pratik).

    Katsayi ve cekis sarti proje/baca raporuna gore teyit edilir
    [STANDART-TEYIT: TS 7363, TS 13384].
    """
    p, k = float(guc_kw), float(katsayi_cm2_kw)
    if not sonlu_hepsi(p, k) or p <= 0 or k <= 0:
        raise ValueError("güç ve katsayı sonlu ve pozitif olmalıdır")
    return p * k


def alarm_zonu(cihaz_adet: int, zon_kapasite: int = 4) -> int:
    """Gaz alarm/selenoid vana zon sayisi. Pratik zon kapasitesi
    [STANDART-TEYIT: TS 7363, TS 13384]; yerlesim ve vana tipi projeye aittir."""
    adet_value, kapasite_value = float(cihaz_adet), float(zon_kapasite)
    if (
        not sonlu_hepsi(adet_value, kapasite_value)
        or not adet_value.is_integer()
        or not kapasite_value.is_integer()
        or adet_value <= 0
        or kapasite_value <= 0
    ):
        raise ValueError(
            "cihaz adedi ve zon kapasitesi sonlu pozitif tam sayı olmalıdır"
        )
    adet, kap = int(adet_value), int(kapasite_value)
    return int(math.ceil(adet / kap))
