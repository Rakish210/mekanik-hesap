"""Yangin tesisati hesaplari (KATALOG.md 7. baslik, 10 katalog hesabi ve 1 yardimci fonksiyon).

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


DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. STANDART-TEYIT.md).

# Hazen-Williams puruzluluk katsayisi icin celik boru on kabulu.
# Gercek C degeri boru malzemesi, yasi ve durumuna gore proje verisidir.
C_CELIK = 120.0


def _sonlu_sayi(deger, ad: str, *, sifira_izin: bool = False) -> float:
    """Sayisal girdiyi sonlu ve istenen isaret araliginda dogrula."""
    if isinstance(deger, bool):
        raise ValueError(f"{ad} bool olamaz")
    try:
        sonuc = float(deger)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{ad} sayisal olmali") from exc
    if not math.isfinite(sonuc) or (sonuc < 0 if sifira_izin else sonuc <= 0):
        kosul = (
            "sonlu ve sifirdan kucuk olamaz"
            if sifira_izin
            else "sonlu ve pozitif olmali"
        )
        raise ValueError(f"{ad} {kosul}")
    return sonuc


def _tam_sayi(deger, ad: str) -> int:
    """Bool, kesirli, sonsuz ve NaN degerleri kabul etmeyen tam sayi girdisi."""
    sayi = _sonlu_sayi(deger, ad)
    if not sayi.is_integer():
        raise ValueError(f"{ad} tam sayi olmali")
    return int(sayi)


def _sonuc_sonlu(deger, ad: str) -> float:
    """Hesap sonucunun tasinabilir, sonlu bir sayi oldugunu dogrula."""
    try:
        sonuc = float(deger)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{ad} sonlu olarak hesaplanamadi") from exc
    if not math.isfinite(sonuc):
        raise ValueError(f"{ad} sonlu degil; girdileri ve birimleri kontrol edin")
    return sonuc


def _varsayim_uyarisi(fonksiyon: str, varsayilanlar: list[str]) -> None:
    """Kaynak/proje kosuluna gore secilmesi gereken varsayimlari gorunur kil."""
    if varsayilanlar:
        warnings.warn(
            f"{fonksiyon} on hesap varsayimi kullaniliyor: "
            + ", ".join(varsayilanlar)
            + ". Uygulanabilir mevzuat/standart, tehlike sinifi ve proje "
            "tasarim girdileriyle dogrulayin; gerekiyorsa degerleri acikca girin.",
            RuntimeWarning,
            stacklevel=3,
        )


def hazen_williams_kayip(
    uzunluk_m: Union[int, float],
    debi_m3h: Union[int, float],
    cap_mm: Union[int, float],
    c: Union[int, float, None] = None,
) -> float:
    """Hazen-Williams boru kaybi, mSS.

    hf = 10.67*L*Q^1.852 / (C^1.852*D^4.871); Q m3/s, D m.
    C verilmezse C=120 celik boru pratik kabulü uyarıyla kullanilir.
    """
    l_m = _sonlu_sayi(uzunluk_m, "uzunluk_m", sifira_izin=True)
    debi = _sonlu_sayi(debi_m3h, "debi_m3h", sifira_izin=True)
    cap = _sonlu_sayi(cap_mm, "cap_mm")
    if c is None:
        c = C_CELIK
        _varsayim_uyarisi("hazen_williams_kayip", ["C=120 celik boru pratik kabulü"])
    c = _sonlu_sayi(c, "c")
    q = debi / 3600.0
    d = cap / 1000.0
    try:
        kayip = 10.67 * l_m * q**1.852 / (c**1.852 * d**4.871)
    except (OverflowError, ZeroDivisionError) as exc:
        raise ValueError("Hazen-Williams sonucu sayisal araligi asti") from exc
    return _sonuc_sonlu(kayip, "Hazen-Williams kaybi")


def sprinkler_debi(k_faktor: Union[int, float], basinc_bar: Union[int, float]) -> float:
    """Tek sprinkler debisi, L/dk. q = K*kok(p) (TS EN 12845).

    K metrik: L/dk/bar^0.5 (or. K80, K115).
    """
    k = _sonlu_sayi(k_faktor, "k_faktor")
    p = _sonlu_sayi(basinc_bar, "basinc_bar")
    return _sonuc_sonlu(k * math.sqrt(p), "sprinkler debisi")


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
    alan = _sonlu_sayi(tasarim_alani_m2, "tasarim_alani_m2")
    yog = _sonlu_sayi(yogunluk_mm_dk, "yogunluk_mm_dk")
    kapsama = _sonlu_sayi(baslik_kapsama_alani_m2, "baslik_kapsama_alani_m2")
    tasarim_debisi = _sonuc_sonlu(alan * yog, "sprinkler zon debisi")
    try:
        baslik_adedi = int(math.ceil(alan / kapsama))
    except (OverflowError, ValueError) as exc:
        raise ValueError("geometrik baslik adedi sayisal araligi asti") from exc
    return tasarim_debisi, baslik_adedi


def dolap_debi(
    dolap_adet: int,
    birim_debi_ldk: Union[int, float, None] = None,
    es_zaman: Union[int, None] = None,
) -> float:
    """Yangin dolabi debisi, L/dk; yalnizca on hesap.

    Birim debi ve es zamanli dolap sayisi proje/tehlike sinifi girdisidir.
    Verilmezse 100 L/dk ve 2 dolap on kabulleri RuntimeWarning ile kullanilir;
    hortum boyu TS EN 671-1 (20/25/30 m) projede secilir.
    """
    adet = _tam_sayi(dolap_adet, "dolap_adet")
    varsayilanlar = []
    if birim_debi_ldk is None:
        birim_debi_ldk = 100.0
        varsayilanlar.append("birim_debi=100 L/dk")
    if es_zaman is None:
        es_zaman = 2
        varsayilanlar.append("es_zaman=2 dolap")
    _varsayim_uyarisi("dolap_debi", varsayilanlar)
    es_zamanli = _tam_sayi(es_zaman, "es_zaman")
    birim_debi = _sonlu_sayi(birim_debi_ldk, "birim_debi_ldk")
    aktif = min(adet, es_zamanli)
    return _sonuc_sonlu(aktif * birim_debi, "yangin dolabi debisi")


def hidrant_hatti(
    hidrant_adet: int,
    toplam_debi_ldk: Union[int, float, None] = None,
    uzunluk_m: Union[int, float, None] = None,
    cap_mm: Union[int, float, None] = None,
    statik_mss: Union[int, float, None] = None,
    artik_mss: float = 700000.0 / (1000.0 * 9.80665),
    c_hazen: Union[int, float, None] = None,
) -> tuple[float, float]:
    """Hidrant hatti: (toplam_debi_Ldk, yaklasik pompa basinci_mSS).

    BYKHY Madde 95(2) minimum toplam sistem tasarim debisini 1900 L/dk
    ve hidrant cikis basincini 700 kPa olarak tanimlar. Hat uzunlugu,
    boru capi ve statik yukseklik verilmezse 100 m, 100 mm ve 10 mSS
    on kabulleri; C_Hazen verilmezse C=120 kabulü RuntimeWarning ile kullanilir. Debi hidrant
    adediyle carpilmaz: hidrant_adet yalnizca pozitiflik kontroludur.
    toplam_debi_ldk daha yuksek tehlike sinifi/proje talebi icin acikca
    artirilabilir. Basinc; statik kot + tek hat Hazen-Williams kaybi +
    700 kPa cikis basincinin mSS karsiligidir. Bu basit tek-hat tahminidir;
    ring/ag hidroligi, eszamanli hidrant dagilimi, fittings ve gercek
    boru ic capi hesaplanmaz. Nihai tasarim degildir.
    """
    adet = _tam_sayi(hidrant_adet, "hidrant_adet")
    varsayilanlar = []
    if toplam_debi_ldk is None:
        toplam_debi_ldk = 1900.0
        varsayilanlar.append("toplam_debi=1900 L/dk BYKHY minimum kabulü")
    if uzunluk_m is None:
        uzunluk_m = 100.0
        varsayilanlar.append("hat uzunlugu=100 m")
    if cap_mm is None:
        cap_mm = 100.0
        varsayilanlar.append("boru capi=100 mm")
    if statik_mss is None:
        statik_mss = 10.0
        varsayilanlar.append("statik kot/basinc=10 mSS")
    if c_hazen is None:
        c_hazen = C_CELIK
        varsayilanlar.append("Hazen-Williams C=120 celik boru kabulü")
    _varsayim_uyarisi("hidrant_hatti", varsayilanlar)
    toplam = _sonlu_sayi(toplam_debi_ldk, "toplam_debi_ldk")
    statik = _sonlu_sayi(statik_mss, "statik_mss", sifira_izin=True)
    artik = _sonlu_sayi(artik_mss, "artik_mss", sifira_izin=True)
    if adet <= 0:
        raise ValueError("hidrant_adet pozitif tam sayi olmali")
    kayip = hazen_williams_kayip(uzunluk_m, toplam * 0.06, cap_mm, c=c_hazen)
    basinc = _sonuc_sonlu(statik + kayip + artik, "hidrant hatti basinci")
    return toplam, basinc


def pompa_secimi(
    debi_m3h: Union[int, float],
    basinc_mss: Union[int, float],
    jokey_oran: Union[int, float, None] = None,
) -> tuple[float, float, float]:
    """Yangin pompasi: (ana_debi_m3h, ana_basinc_mSS, jokey_debi_m3h).

    Ana pompa debi+basinci verilen degerlerden aktarilir; jokey pompa debisi
    yalnizca girilen orandan tahmin edilir. Pompa egrisi, test debileri, yedeklilik,
    motor gucu ve kontrol ekipmani secimi yapilmaz. Jokey orani verilmezse
    %1 yalnizca pratik on kabul olarak RuntimeWarning ile kullanilir; bu oran
    evrensel standart sartı degildir. Nihai secim projeye aittir.
    """
    debi = _sonlu_sayi(debi_m3h, "debi_m3h")
    basinc = _sonlu_sayi(basinc_mss, "basinc_mss")
    if jokey_oran is None:
        jokey_oran = 0.01
        _varsayim_uyarisi("pompa_secimi", ["jokey_oran=%1 pratik kabulü"])
    oran = _sonlu_sayi(jokey_oran, "jokey_oran")
    if oran >= 1.0:
        raise ValueError("jokey_oran 0 ile 1 arasinda olmali")
    return debi, basinc, _sonuc_sonlu(debi * oran, "jokey pompa debisi")


def su_deposu(
    debi_m3h: Union[int, float], sure_dk: Union[int, float, None] = None
) -> float:
    """Yangin su deposu (rezerv) hacmi, m3. V = Q*t.

    Sure kabulu projeye ve uygulanabilir yangin suyu sartlarina gore secilir;
    bu fonksiyon rezerv hacmini Q*t ile hesaplar.
    Sure verilmezse 60 dk yalnizca on kabul olarak uyarıyla kullanilir.
    """
    debi = _sonlu_sayi(debi_m3h, "debi_m3h")
    if sure_dk is None:
        sure_dk = 60.0
        _varsayim_uyarisi("su_deposu", ["yangin suyu suresi=60 dk"])
    sure = _sonlu_sayi(sure_dk, "sure_dk")
    return _sonuc_sonlu(debi * sure / 60.0, "yangin suyu rezerv hacmi")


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
    v = _sonlu_sayi(hacim_m3, "hacim_m3")
    c = _sonlu_sayi(konsantrasyon, "konsantrasyon")
    s = _sonlu_sayi(ozgul_hacim, "ozgul_hacim")
    if c >= 100:
        raise ValueError("konsantrasyon yuzde olarak 100'den kucuk olmali")
    try:
        miktar = v * c / (s * (100.0 - c))
    except (OverflowError, ZeroDivisionError) as exc:
        raise ValueError("gazli sondurme miktari sayisal araligi asti") from exc
    return _sonuc_sonlu(miktar, "gazli sondurme ajan miktari")


def fm200(
    hacim_m3: Union[int, float],
    konsantrasyon: Union[int, float, None] = None,
    ozgul_hacim: Union[int, float, None] = None,
    nozul_kapsama_m2: Union[int, float, None] = None,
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
    alan = _sonlu_sayi(alan_m2, "alan_m2", sifira_izin=True)
    if nozul_kapsama_m2 is None:
        nozul_kapsama_m2 = 30.0
        if alan > 0:
            _varsayim_uyarisi("fm200", ["nozul kapsama alani=30 m2 geometrik kabulü"])
    kapsama = _sonlu_sayi(nozul_kapsama_m2, "nozul_kapsama_m2")
    if alan == 0:
        return miktar, 1  # Alan verilmediginde tarihsel on hesap yer tutucusu.
    try:
        nozul_adedi = int(math.ceil(alan / kapsama))
    except (OverflowError, ValueError) as exc:
        raise ValueError("geometrik nozul adedi sayisal araligi asti") from exc
    return miktar, nozul_adedi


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
    v = _sonlu_sayi(hacim_m3, "hacim_m3")
    if faktor_kg_m3 is None:
        raise ValueError(
            "CO2 faktorunu varsaymayin; uygulanabilir standart ve proje "
            "tasarim girdileriyle acikca belirtin"
        )
    f = _sonlu_sayi(faktor_kg_m3, "faktor_kg_m3")
    return _sonuc_sonlu(v * f, "CO2 kutle carpimi")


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
    uygulama_ldk_m2: Union[int, float, None] = None,
    sure_dk: Union[int, float, None] = None,
    oran: Union[int, float, None] = None,
) -> float:
    """Kopuk konsantresi miktari, L. V = A*q*t*oran.

    Uygulama yogunlugu, sure ve karisim orani tehlike sinifina gore
    secilir [STANDART-TEYIT: ilgili urun/uygulama standardi]. Parametreler
    verilmezse 6.5 L/dk/m2, 15 dk ve %3 yalnizca on kabul olarak uyarıyla kullanilir.
    """
    alan = _sonlu_sayi(alan_m2, "alan_m2")
    varsayilanlar = []
    if uygulama_ldk_m2 is None:
        uygulama_ldk_m2 = 6.5
        varsayilanlar.append("uygulama yogunlugu=6.5 L/dk/m2")
    if sure_dk is None:
        sure_dk = 15.0
        varsayilanlar.append("uygulama suresi=15 dk")
    if oran is None:
        oran = 0.03
        varsayilanlar.append("konsantre orani=%3")
    _varsayim_uyarisi("kopuk_konsantresi", varsayilanlar)
    q = _sonlu_sayi(uygulama_ldk_m2, "uygulama_ldk_m2")
    sure = _sonlu_sayi(sure_dk, "sure_dk")
    oran = _sonlu_sayi(oran, "oran")
    if oran >= 1.0:
        raise ValueError("oran 0 ile 1 arasinda olmali")
    return _sonuc_sonlu(alan * q * sure * oran, "kopuk konsantresi miktari")
