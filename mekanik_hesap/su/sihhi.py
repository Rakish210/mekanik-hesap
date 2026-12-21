"""Sihhi tesisat hesapları (docs/KATALOG.md 4. başlık, 13 hesap).

Dayanak: TS EN 806 (bina ici temiz su tesisatı), DIN 1988
(boru çapı tayini ve hız sınırları), TS EN 12056 (pis su ve
yağmur suyu drenajı). Mahal tüketim ve cihaz birim debi
katalog değerleri projeye göre seçilir [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056];
standart uydurulmaz.
"""

import math

from mekanik_hesap import _veri
from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    pozitif_tam_sayi,
    sonlu_sayi,
    sonuc_sonlu,
    tam_sayi,
)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayı tamamlanmadi; üretim veya
# uygulama kararlarinda kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).

_STANDART_CAP = (15, 20, 25, 32, 40, 50, 65, 80, 100, 125, 150, 200)

# Pratik cihaz birim debileri, L/s [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056]
CIHAZ_DEBI = _veri.yukle("cihaz_debi")


def cihaz_toplam_debi(cihazlar: list[tuple[str, int | float]]) -> float:
    """Cihaz listesi [(ad, adet)] -> toplam kurulu debi, L/s."""
    toplam = 0.0
    for sira, kalem in enumerate(cihazlar, start=1):
        try:
            ad, adet = kalem
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{sira}. cihaz (ad, adet) ikilisi olmalı") from exc
        isim = str(ad)
        if isim not in CIHAZ_DEBI:
            raise ValueError(f"bilinmeyen cihaz: {ad!r}")
        birim_debi = pozitif(CIHAZ_DEBI[isim], f"{isim} birim debisi")
        adet_sayisi = tam_sayi(adet, f"{isim} adedi")
        if adet_sayisi < 0:
            raise ValueError("adet negatif olamaz")
        kalem_debisi = sonuc_sonlu(birim_debi * adet_sayisi, f"{isim} debisi")
        toplam = sonuc_sonlu(toplam + kalem_debisi, "toplam cihaz debisi")
    return toplam


def temiz_su_boru_capi(debi_ls: int | float, hiz_ms: float = 1.5) -> float:
    """Temiz su boru çapı, mm; bir üst standart çapa yuvarlanır.

    Q = A*v bağıntısı. Hız sınırı DIN 1988 esasli pratik
    (dağıtımda ~1.0-2.0 m/s); seçim projeye aittir [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056].
    """
    debi = pozitif(debi_ls, "debi_ls")
    hiz = pozitif(hiz_ms, "hiz_ms")
    cap_gerekli = sonuc_sonlu(
        math.sqrt(4.0 * (debi / 1000.0) / math.pi / hiz) * 1000.0,
        "temiz su boru çapı",
    )
    for cap in _STANDART_CAP:
        if cap >= cap_gerekli:
            return float(cap)
    return sonuc_sonlu(math.ceil(cap_gerekli), "temiz su boru çapı")


def hidrofor(
    debi_m3h: int | float,
    h_geo_m: int | float,
    kayip_mss: int | float,
    p_min_bar: float = 2.0,
) -> tuple[float, float, float]:
    """Hidrofor seçimi: (debi_m3h, basınç_mSS, basınç_bar).

    H = Hgeo + kayıp + p_min dönüşümü. TS EN 806 basınç
    gereksinimi esasli; bina kayıp katsayısı pratik.
    """
    q = pozitif(debi_m3h, "debi_m3h")
    hg = negatif_olmayan(h_geo_m, "h_geo_m")
    hk = negatif_olmayan(kayip_mss, "kayip_mss")
    pmin = pozitif(p_min_bar, "p_min_bar")
    h_mss = sonuc_sonlu(hg + hk + pmin * 10.2, "hidrofor basma yüksekliği")
    basinc_bar = sonuc_sonlu(h_mss / 10.2, "hidrofor basıncı")
    return q, h_mss, basinc_bar


def su_deposu(
    kisi: int | float, tuketim_l_gun: float = 150.0, gun: float = 1.0
) -> float:
    """Su deposu hacmi, L. V = n*q*t. Tüketim kabulü pratik."""
    n = pozitif_tam_sayi(kisi, "kisi")
    q = pozitif(tuketim_l_gun, "tuketim_l_gun")
    t = pozitif(gun, "gun")
    return sonuc_sonlu(n * q * t, "su deposu hacmi")


def pis_su_boru_cap(debi_ls: int | float, egim_oran: float = 0.02) -> float:
    """Pis su boru çapı, mm. TS EN 12056 esasli pratik seçim.

    [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056]: parsel ici minimum çap ve egim tablosu
    icin; burada debi araligina göre çap onerilir.
    """
    debi = pozitif(debi_ls, "debi_ls")
    pozitif(egim_oran, "egim_oran")
    if debi <= 2.5:
        return 110.0
    if debi <= 6.0:
        return 125.0
    if debi <= 12.0:
        return 160.0
    return 200.0


def yagmur_suyu(alan_m2: int | float, yagis_mm_h: float = 150.0) -> float:
    """Yağmur suyu debisi, L/s. Q = A*i/3600. TS EN 12056.

    Yagis siddeti yerel idare/MGM verisinden seçilir
    [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056]; varsayilan pratiktir.
    """
    alan = pozitif(alan_m2, "alan_m2")
    yagis = pozitif(yagis_mm_h, "yagis_mm_h")
    return sonuc_sonlu(alan * yagis / 3600.0, "yağmur suyu debisi")


def yag_tutucu(debi_ls: int | float, bekleme_dk: float = 3.0) -> float:
    """Yag tutucu hacmi, L. V = Q*t (bekleme süresi pratik)."""
    debi = pozitif(debi_ls, "debi_ls")
    bekleme = pozitif(bekleme_dk, "bekleme_dk")
    return sonuc_sonlu(debi * bekleme * 60.0, "yağ tutucu hacmi")


def fosseptik(kisi: int | float, gun: float = 1.0, kisi_basi_l: float = 120.0) -> float:
    """Fosseptik hacmi, L. V = n*q*t.

    Sizdirmazlik ve bolme şartları yerel idare onayina tabidir.
    """
    n = pozitif_tam_sayi(kisi, "kisi")
    t = pozitif(gun, "gun")
    q = pozitif(kisi_basi_l, "kisi_basi_l")
    return sonuc_sonlu(n * q * t, "fosseptik hacmi")


def dalgic_pompa(
    debi_m3h: int | float, yukseklik_m: int | float, verim: float = 0.6
) -> float:
    """Pis su dalgıç pompa mil gücü, kW. P = rho*g*Q*H/eta."""
    q = pozitif(debi_m3h, "debi_m3h")
    h = pozitif(yukseklik_m, "yukseklik_m")
    eta = sonlu_sayi(verim, "verim")
    if not (0 < eta <= 1.0):
        raise ValueError("verim (0,1] aralığında olmalı")
    result = 1000.0 * 9.81 * (q / 3600.0) * h / eta / 1000.0
    return sonuc_sonlu(result, "dalgıç pompa gücü")


def sicak_su_sirkulasyon(q_kayip_kw: int | float, dt_k: float = 5.0) -> float:
    """Sıcak su sirkülasyon debisi, m3/h. Q = P/(1.161*dT)."""
    loss = pozitif(q_kayip_kw, "q_kayip_kw")
    delta_t = pozitif(dt_k, "dt_k")
    return sonuc_sonlu(loss / (1.161 * delta_t), "sıcak su sirkülasyon debisi")


def boyler(
    kisi: int | float,
    kisi_basi_l: float = 50.0,
    t_soguk: float = 10.0,
    t_sicak: float = 60.0,
    isitma_saati: float = 2.0,
) -> tuple[float, float]:
    """Boyler: (hacim_L, isitici_kW). Hacim kişi başına pratik;
    güç Q = m*c*dT/t.
    """
    n = pozitif_tam_sayi(kisi, "kisi")
    per_person = pozitif(kisi_basi_l, "kisi_basi_l")
    cold_temp = sonlu_sayi(t_soguk, "t_soguk")
    hot_temp = sonlu_sayi(t_sicak, "t_sicak")
    delta_t = sonuc_sonlu(hot_temp - cold_temp, "sıcaklık farkı")
    duration = pozitif(isitma_saati, "isitma_saati")
    if delta_t <= 0:
        raise ValueError("sıcak su sıcaklığı soğuk su sicakligindan büyük olmalı")
    volume = sonuc_sonlu(n * per_person, "boyler hacmi")
    power = sonuc_sonlu(volume * 1.161 * delta_t / 1000.0 / duration, "boyler gücü")
    return volume, power


def yumusatma(
    debi_m3h: int | float,
    sertlik_giris_fr: float = 30.0,
    sertlik_cikis_fr: float = 5.0,
    calisma_saat: float = 8.0,
    recine_kapasite_m3fr: float = 50.0,
) -> float:
    """Su yumuşatma: gunluk tuz yukune göre reçine hacmi, L.

    Yuzeyel hesap: tutulan sertlik = Q*t*(gin-gout); recine_L =
    tutulan / kapasite * 1000. Katalog değerleri pratik
    [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056].
    """
    q = pozitif(debi_m3h, "debi_m3h")
    incoming = negatif_olmayan(sertlik_giris_fr, "sertlik_giris_fr")
    outgoing = negatif_olmayan(sertlik_cikis_fr, "sertlik_cikis_fr")
    duration = pozitif(calisma_saat, "calisma_saat")
    capacity = pozitif(recine_kapasite_m3fr, "recine_kapasite_m3fr")
    delta_hardness = incoming - outgoing
    if delta_hardness <= 0:
        raise ValueError("giriş sertliği çıkış sertliğinden büyük olmalı")
    retained = sonuc_sonlu(q * duration * delta_hardness, "tutulan sertlik yükü")
    return sonuc_sonlu(retained / capacity * 1000.0, "reçine hacmi")


def basinc_dusurucu_kademe(
    p_giris_bar: int | float,
    p_cikis_bar: int | float,
    kademe_oran: float = 2.5,
) -> int:
    """Basınç dusurucu kademe sayısı. Tek kademe orani sinirli
    pratik kabul [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056]; dönüş int kademe."""
    p_in = pozitif(p_giris_bar, "p_giris_bar")
    p_out = pozitif(p_cikis_bar, "p_cikis_bar")
    ratio = sonlu_sayi(kademe_oran, "kademe_oran")
    if ratio <= 1.0:
        raise ValueError("kademe_oran 1'den büyük olmalı")
    if p_out >= p_in:
        return 1
    pressure_ratio = sonuc_sonlu(p_in / p_out, "basınç orani")
    stages = sonuc_sonlu(math.log(pressure_ratio) / math.log(ratio), "kademe orani")
    return math.ceil(stages)


def bahce_sulama(
    alan_m2: int | float,
    sulama_mm_gun: float = 5.0,
    sulama_saat: float = 2.0,
    zon_sayisi: int = 1,
) -> tuple[float, float, float]:
    """Bahçe sulama: (gunluk_m3, debi_m3h, zon_debi_m3h).

    Gunluk su = alan * sulama yüksekliği; debi sulama süresine
    bolunur. Sulama normu iklimsel pratik [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056].
    """
    area = pozitif(alan_m2, "alan_m2")
    irrigation = pozitif(sulama_mm_gun, "sulama_mm_gun")
    duration = pozitif(sulama_saat, "sulama_saat")
    zones = pozitif_tam_sayi(zon_sayisi, "zon_sayisi")
    daily_volume = sonuc_sonlu(area * irrigation / 1000.0, "gunluk sulama hacmi")
    total_flow = sonuc_sonlu(daily_volume / duration, "sulama debisi")
    zone_flow = sonuc_sonlu(total_flow / zones, "zon sulama debisi")
    return daily_volume, total_flow, zone_flow
