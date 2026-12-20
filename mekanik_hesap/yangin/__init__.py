"""Yangin tesisati hesaplari (KATALOG.md 7. baslik, 10 hesap).

Dayanak: TS EN 12845 (sprinkler), TS EN 671 (yangin dolabi),
TS EN 14384 (hidrant), TS EN 15004 (gazli sondurme),
BYKHY m.95 (hidrant alani). Hidrolik kayip Hazen-Williams ile
hesaplanir; C katsayisi ve diger pratik kabuller ayrica isaretlidir.
Bu modul on hesap/egitim amaclidir: sprinkler zon debisi ve adet tahmini
hidrolik ag hesabinin; pompa ve depo fonksiyonlari da onayli yangin
pompasi seciminin yerine gecmez. Gazli sondurme hesaplari nozul,
irtifa/sicaklik, sizdirmazlik ve tahliye/personel guvenligi tasarimini
kapsamaz. Yetkin yangin tesisati muhendisi ve guncel mevzuatla teyit
edilmeden uygulama/imalat icin kullanilamaz. ISO katalog metaverisinde genel gazli sistem kurallari ISO 14520-1:2023, HFC-227ea/FM-200 icin ISO 14520-9:2019, FK-5-1-12/Novec 1230 icin ISO 14520-5:2024 ve CO2 icin ayri ISO 6183:2022 olarak listelenir; ISO 14520-1 CO2'yi kapsamaz. Bu surum bilgileri TS EN/TSE ulusal baskisinin veya madde/formul uygunlugunun dogrulandigi anlamina gelmez. Genel W=V*C/[S*(100-C)] bagintisi tek basina gaz miktari, nozul, boru tasarimi ya da can guvenligi onayi degildir. Katsayisi bilinmeyen basliga
[STANDART-TEYIT: TS EN 12845, TS EN 671] yazilir, standart uydurulmaz.
"""

import math
import warnings
from typing import Union

# Hazen-Williams puruzluluk katsayisi, celik boru pratik kabul
# (TS EN 12845 hidrolik hesap eki esasli pratik).
C_CELIK = 120.0


def hazen_williams_kayip(
    uzunluk_m: Union[int, float],
    debi_m3h: Union[int, float],
    cap_mm: Union[int, float],
    c: float = C_CELIK,
) -> float:
    """Hazen-Williams boru kaybi, mSS.

    hf = 10.67*L*Q^1.852 / (C^1.852*D^4.871); Q m3/s, D m.
    """
    l_m, cap = float(uzunluk_m), float(cap_mm)
    c = float(c)
    if l_m < 0 or float(debi_m3h) < 0 or cap <= 0 or c <= 0:
        raise ValueError("girisler gecerli olmali")
    q = float(debi_m3h) / 3600.0
    d = cap / 1000.0
    return 10.67 * l_m * q**1.852 / (c**1.852 * d**4.871)


def sprinkler_debi(k_faktor: Union[int, float], basinc_bar: Union[int, float]) -> float:
    """Tek sprinkler debisi, L/dk. q = K*kok(p) (TS EN 12845).

    K metrik: L/dk/bar^0.5 (or. K80, K115).
    """
    k, p = float(k_faktor), float(basinc_bar)
    if k <= 0 or p <= 0:
        raise ValueError("K ve basinc pozitif olmali")
    return k * math.sqrt(p)


def sprinkler_zon(
    tasarim_alani_m2: Union[int, float],
    yogunluk_mm_dk: Union[int, float],
    baslik_kapsama_alani_m2: Union[int, float],
) -> tuple[float, int]:
    """On sprinkler alan/debi gostergesi: (tasarim_debisi_Ldk, kaba_baslik_adedi).

    Debi = acikca verilen tasarim alani * tasarim yogunlugu
    (1 mm/dk = 1 L/dk/m2). Baslik adedi, tasarim alaninin acikca verilen
    baslik kapsama alanina bolunup yukari yuvarlanmasidir. Bu deger yalnizca
    geometrik on tahmindir; yerlesim, engeller, baslik tipi/araligi, tehlike
    sinifi ve en elverissiz alan hidrolik hesabini yapmaz. Tasarim alanini ve
    kapsama alanini proje/uygulanabilir standarttan secin. [STANDART-TEYIT:
    TS EN 12845; ulusal baski ve madde teyidi ayrica gereklidir.]
    """
    alan = float(tasarim_alani_m2)
    yog = float(yogunluk_mm_dk)
    kapsama = float(baslik_kapsama_alani_m2)
    if (
        not math.isfinite(alan)
        or not math.isfinite(yog)
        or not math.isfinite(kapsama)
        or alan <= 0
        or yog <= 0
        or kapsama <= 0
    ):
        raise ValueError("tasarim alani, yogunluk ve baslik kapsama alani sonlu ve pozitif olmali")
    tasarim_debisi = alan * yog
    baslik_adedi = int(math.ceil(alan / kapsama))
    return tasarim_debisi, baslik_adedi


def dolap_debi(
    dolap_adet: int, birim_debi_ldk: float = 100.0, es_zaman: int = 2
) -> float:
    """Yangin dolabi debisi, L/dk. TS EN 671 esasli pratik.

    Birim debi ve es zamanli dolap sayisi pratik kabul
    [STANDART-TEYIT: TS EN 12845, TS EN 671]; hortum boyu TS EN 671-1 (20/25/30 m) projede
    secilir.
    """
    adet = int(dolap_adet)
    if adet <= 0 or float(birim_debi_ldk) <= 0 or int(es_zaman) <= 0:
        raise ValueError("girisler pozitif olmali")
    aktif = min(adet, int(es_zaman))
    return aktif * float(birim_debi_ldk)


def hidrant_hatti(
    hidrant_adet: int,
    toplam_debi_ldk: float = 1900.0,
    uzunluk_m: Union[int, float] = 100.0,
    cap_mm: Union[int, float] = 100.0,
    statik_mss: float = 10.0,
    artik_mss: float = 700000.0 / (1000.0 * 9.80665),
) -> tuple[float, float]:
    """Hidrant hatti: (toplam_debi_Ldk, yaklasik pompa basinci_mSS).

    BYKHY Madde 95(2) minimum toplam sistem tasarim debisini 1900 L/dk
    ve hidrant cikis basincini 700 kPa olarak tanimlar. Debi hidrant
    adediyle carpilmaz: hidrant_adet yalnizca pozitiflik kontroludur.
    toplam_debi_ldk daha yuksek tehlike sinifi/proje talebi icin acikca
    artirilabilir. Basinc; statik kot + tek hat Hazen-Williams kaybi +
    700 kPa cikis basincinin mSS karsiligidir. Bu basit tek-hat tahminidir;
    ring/ag hidroligi, eszamanli hidrant dagilimi, fittings ve gercek
    boru ic capi hesaplanmaz. Nihai tasarim degildir.
    """
    adet_degeri = float(hidrant_adet)
    if not math.isfinite(adet_degeri) or not adet_degeri.is_integer():
        raise ValueError("hidrant adedi tam sayi olmali")
    adet = int(adet_degeri)
    toplam = float(toplam_debi_ldk)
    statik, artik = float(statik_mss), float(artik_mss)
    if (
        adet <= 0
        or not math.isfinite(toplam)
        or toplam <= 0
        or not math.isfinite(statik)
        or statik < 0
        or not math.isfinite(artik)
        or artik < 0
    ):
        raise ValueError(
            "hidrant adedi/debisi pozitif; statik ve artik basinc sonlu ve negatif olmayan olmali"
        )
    kayip = hazen_williams_kayip(uzunluk_m, toplam * 0.06, cap_mm)
    basinc = statik + kayip + artik
    return toplam, basinc


def pompa_secimi(
    debi_m3h: Union[int, float], basinc_mss: Union[int, float], jokey_oran: float = 0.01
) -> tuple[float, float, float]:
    """Yangin pompasi: (ana_debi_m3h, ana_basinc_mSS, jokey_debi_m3h).

    Ana pompa debi+basinci verilen degerlerden aktarilir; jokey pompa debisi
    yalnizca girilen orandan tahmin edilir. Pompa egrisi, test debileri, yedeklilik,
    motor gucu ve kontrol ekipmani secimi yapilmaz. Pratik kabul
    [STANDART-TEYIT: TS EN 12845, TS EN 671]; nihai secim projeye aittir.
    """
    debi, basinc = float(debi_m3h), float(basinc_mss)
    oran = float(jokey_oran)
    if debi <= 0 or basinc <= 0 or not (0 < oran < 1.0):
        raise ValueError("girisler gecerli olmali")
    return debi, basinc, debi * oran


def su_deposu(debi_m3h: Union[int, float], sure_dk: float = 60.0) -> float:
    """Yangin su deposu (rezerv) hacmi, m3. V = Q*t.

    Sure kabulu projeye/BYKHY'a gore secilir [STANDART-TEYIT: TS EN 12845, TS EN 671].
    """
    debi, sure = float(debi_m3h), float(sure_dk)
    if debi <= 0 or sure <= 0:
        raise ValueError("debi ve sure pozitif olmali")
    return debi * sure / 60.0


def _gazli_miktar(
    hacim_m3: Union[int, float],
    konsantrasyon: Union[int, float],
    ozgul_hacim: Union[int, float],
) -> float:
    """Genel toplam basma gazli sondurme bagintisi, kg.

    W = V*C / (S*(100-C)). Konsantrasyon ve ozgul hacim gaz tipine gore kaynak
    metninden secilmelidir. Bu baginti oda sizdirmazligi, yukseklik/sicaklik
    duzeltmeleri, bosalma suresi, nozul hidroligi veya personel maruziyet
    guvenligini hesaplamaz. [STANDART-TEYIT: TS EN 15004 ilgili bolum].
    """
    v = float(hacim_m3)
    c = float(konsantrasyon)
    s = float(ozgul_hacim)
    if (
        not math.isfinite(v)
        or not math.isfinite(c)
        or not math.isfinite(s)
        or v <= 0
        or not (0 < c < 100)
        or s <= 0
    ):
        raise ValueError("hacim, konsantrasyon ve ozgul hacim sonlu ve gecerli olmali")
    return v * c / (s * (100.0 - c))


def fm200(
    hacim_m3: Union[int, float],
    konsantrasyon: Union[int, float, None] = None,
    ozgul_hacim: Union[int, float, None] = None,
    nozul_kapsama_m2: float = 30.0,
    alan_m2: float = 0.0,
) -> tuple[float, int]:
    """FM200 (HFC-227ea) miktari: (kg, nozul_adet), yalnizca on hesap.

    Konsantrasyon verilmezse %8.7, ozgul_hacim verilmezse 0.1373 m3/kg
    referans kabulu kullanilir ve RuntimeWarning uretilir. Bunlar evrensel
    tasarim degerleri degildir; tehlike/yakit sinifi, tasarim sicakligi,
    uygulanabilir standart ve ajan ureticisi verileriyle dogrulanmalidir.
    Degistirmek icin kendi belirlediginiz konsantrasyon ve ozgul_hacmi
    acikca girin. Nozul kapsama alani ve alan da proje girdisidir.

    ISO 14520-9:2019 baski metaverisi tek basina ulusal TS EN benimsemesini,
    tasarim konsantrasyonunu veya sistem uygunlugunu kanitlamaz. Sicaklik/
    irtifa duzeltmesi, bosalma suresi, nozul/boru hidroligi ve personel
    guvenligi bu fonksiyonda hesaplanmaz.
    """
    varsayilanlar = []
    if konsantrasyon is None:
        konsantrasyon = 8.7
        varsayilanlar.append("%8.7 konsantrasyon")
    if ozgul_hacim is None:
        ozgul_hacim = 0.1373
        varsayilanlar.append("0.1373 m3/kg ozgul hacim")
    if varsayilanlar:
        warnings.warn(
            "FM-200 on hesap varsayimi kullaniliyor: "
            + " ve ".join(varsayilanlar)
            + ". Tasarim sicakligi, tehlike/yakit sinifi, uygulanabilir "
              "standart ve uretici verileriyle dogrulayin; gerekirse "
              "konsantrasyon ve ozgul_hacmi acikca girin.",
            RuntimeWarning,
            stacklevel=2,
        )
    miktar = _gazli_miktar(hacim_m3, konsantrasyon, ozgul_hacim)
    alan = float(alan_m2)
    if alan <= 0:
        return miktar, 1
    if float(nozul_kapsama_m2) <= 0:
        raise ValueError("nozul kapsama alani pozitif olmali")
    return miktar, int(math.ceil(alan / float(nozul_kapsama_m2)))


def co2_miktar(
    hacim_m3: Union[int, float], faktor_kg_m3: Union[int, float, None] = None
) -> float:
    """Yalnizca acikca verilen faktorle CO2 kütle carpimi, kg.

    Evrensel bir kg/m3 katsayisi yoktur; faktor varsayilani bilerek
    kaldirilmistir. Faktor, uygulanabilir tasarim standardi (ISO 6183),
    tehlike/yakit turu, korunan hacim ve yetkili tasarim girdileriyle
    belirlenmeden bu fonksiyon sistem miktari vermez. Bu fonksiyon
    CO2 sistem tasarimi, konsantrasyon/hold-time, aciklik telafisi,
    nozul-boru hidroligi veya personel guvenligi hesabini yapmaz.
    """
    v = float(hacim_m3)
    if faktor_kg_m3 is None:
        raise ValueError(
            "CO2 faktorunu varsaymayin; uygulanabilir standart ve proje "
            "tasarim girdileriyle acikca belirtin"
        )
    f = float(faktor_kg_m3)
    if not math.isfinite(v) or not math.isfinite(f) or v <= 0 or f <= 0:
        raise ValueError("hacim ve faktor pozitif ve sonlu olmali")
    return v * f


def novec1230(
    hacim_m3: Union[int, float],
    konsantrasyon: Union[int, float, None] = None,
    ozgul_hacim: Union[int, float, None] = None,
) -> float:
    """Novec 1230 (FK-5-1-12) miktari, kg; yalnizca on hesap.

    Konsantrasyon verilmezse %5.6, ozgul_hacim verilmezse 0.0733 m3/kg
    referans kabulu kullanilir ve RuntimeWarning uretilir. Bunlar evrensel
    tasarim degerleri degildir; tehlike/yakit sinifi, tasarim sicakligi,
    uygulanabilir standart ve ajan ureticisi verileriyle dogrulanmalidir.
    Degistirmek icin kendi belirlediginiz konsantrasyon ve ozgul_hacmi
    acikca girin.

    ISO 14520-5:2024 baski metaverisi tek basina ulusal TS EN benimsemesini,
    tasarim konsantrasyonunu veya sistem uygunlugunu kanitlamaz. Sicaklik/
    irtifa duzeltmesi, nozul/boru hidroligi ve personel guvenligi burada
    hesaplanmaz.
    """
    varsayilanlar = []
    if konsantrasyon is None:
        konsantrasyon = 5.6
        varsayilanlar.append("%5.6 konsantrasyon")
    if ozgul_hacim is None:
        ozgul_hacim = 0.0733
        varsayilanlar.append("0.0733 m3/kg ozgul hacim")
    if varsayilanlar:
        warnings.warn(
            "FK-5-1-12 on hesap varsayimi kullaniliyor: "
            + " ve ".join(varsayilanlar)
            + ". Tasarim sicakligi, tehlike/yakit sinifi, uygulanabilir "
              "standart ve uretici verileriyle dogrulayin; gerekirse "
              "konsantrasyon ve ozgul_hacmi acikca girin.",
            RuntimeWarning,
            stacklevel=2,
        )
    return _gazli_miktar(hacim_m3, konsantrasyon, ozgul_hacim)


def kopuk_konsantresi(
    alan_m2: Union[int, float],
    uygulama_ldk_m2: float = 6.5,
    sure_dk: float = 15.0,
    oran: float = 0.03,
) -> float:
    """Kopuk konsantresi miktari, L. V = A*q*t*oran.

    Uygulama yogunlugu, sure ve karisim orani tehlike sinifina gore
    secilir [STANDART-TEYIT: TS EN 12845, TS EN 671].
    """
    alan = float(alan_m2)
    q = float(uygulama_ldk_m2)
    sure, oran = float(sure_dk), float(oran)
    if alan <= 0 or q <= 0 or sure <= 0 or not (0 < oran < 1.0):
        raise ValueError("girisler gecerli olmali")
    return alan * q * sure * oran
