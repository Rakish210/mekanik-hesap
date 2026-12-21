"""Yangın tesisatı hesapları (docs/KATALOG.md 7. başlık, 10 katalog hesabı ve 1 yardımcı fonksiyon).

Dayanak: TS EN 12845 (sprinkler), TS EN 671 (yangın dolabı),
TS EN 14384 (hidrant), TS EN 15004 (gazlı söndürme),
BYKHY m.95 (hidrant alanı). Hidrolik kayıp Hazen-Williams ile
hesaplanır; C katsayısı ve diğer pratik kabuller ayrıca işaretlidir.
Bu modül ön hesap/eğitim amaçlıdır: sprinkler zon debisi ve adet tahmini
hidrolik ağ hesabının; pompa ve depo fonksiyonları da onaylı yangın
pompası seçiminin yerine geçmez. Gazlı söndürme hesapları nozul,
irtifa/sıcaklık, sızdırmazlık ve tahliye/personel güvenliği tasarımını
kapsamaz. Yetkin yangın tesisatı mühendisi ve güncel mevzuatla teyit
edilmeden uygulama/imalat icin kullanılamaz. ISO katalog metaverisinde genel gazlı sistem kurallari ISO 14520-1:2023, HFC-227ea/FM-200 icin ISO 14520-9:2019, FK-5-1-12/Novec 1230 icin ISO 14520-5:2024 ve CO2 icin ayrı ISO 6183:2022 olarak listelenir; ISO 14520-1 CO2'yi kapsamaz. Bu sürüm bilgileri TS EN/TSE ulusal baskisinin veya madde/formül uygunluğunun dogrulandigi anlamina gelmez. Genel W=V*C/[S*(100-C)] bağıntısı tek başına gaz miktarı, nozul, boru tasarımı ya da can güvenliği onayı degildir. Katsayısı bilinmeyen basliga
[STANDART-TEYIT: TS EN 12845, TS EN 671] yazilir, standart uydurulmaz.
"""

import math
import warnings

from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    pozitif_tam_sayi,
    sonuc_sonlu,
)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baskı teyidi ve proje onayı tamamlanmadı; üretim veya
# uygulama kararlarında kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).

# Hazen-Williams pürüzlülük katsayısı icin çelik boru ön kabulu.
# Gerçek C değeri boru malzemesi, yasi ve durumuna göre proje verisidir.
C_CELIK = 120.0
_HIDRANT_MIN_DEBI_LDK = 1900.0
_HIDRANT_MIN_CAPI_MM = 100.0  # ring olmayan hat için BYKHY Madde 95(5)
_HIDRANT_ARTIK_MIN_MSS = 700000.0 / (1000.0 * 9.80665)  # BYKHY Madde 95(2)


def _varsayim_uyarisi(fonksiyon: str, varsayilanlar: list[str]) -> None:
    """Kaynak/proje koşuluna göre seçilmesi gereken varsayımları görünür kıl."""
    if varsayilanlar:
        warnings.warn(
            f"{fonksiyon} ön hesap varsayımı kullanılıyor: "
            + ", ".join(varsayilanlar)
            + ". Uygulanabilir mevzuat/standart, tehlike sınıfı ve proje "
            "tasarım girdileriyle doğrulayın; gerekiyorsa değerleri açıkça girin.",
            RuntimeWarning,
            stacklevel=3,
        )


def hazen_williams_kayip(
    uzunluk_m: int | float,
    debi_m3h: int | float,
    cap_mm: int | float,
    c: int | float | None = None,
) -> float:
    """Hazen-Williams boru kaybı, mSS.

    hf = 10.67*L*Q^1.852 / (C^1.852*D^4.871); Q m3/s, D m.
    C verilmezse C=120 çelik boru pratik kabulü uyarıyla kullanılır.
    """
    l_m = negatif_olmayan(uzunluk_m, "uzunluk_m")
    debi = negatif_olmayan(debi_m3h, "debi_m3h")
    cap = pozitif(cap_mm, "cap_mm")
    if c is None:
        c = C_CELIK
        _varsayim_uyarisi("hazen_williams_kayip", ["C=120 çelik boru pratik kabulü"])
    c = pozitif(c, "c")
    q = debi / 3600.0
    d = cap / 1000.0
    try:
        kayip = 10.67 * l_m * q**1.852 / (c**1.852 * d**4.871)
    except (OverflowError, ZeroDivisionError) as exc:
        raise ValueError("Hazen-Williams sonucu sayısal aralığı aştı") from exc
    return sonuc_sonlu(kayip, "Hazen-Williams kaybı")


def sprinkler_debi(k_faktor: int | float, basinc_bar: int | float) -> float:
    """Tek sprinkler debisi, L/dk. q = K*kök(p) (TS EN 12845).

    K metrik: L/dk/bar^0.5 (or. K80, K115).
    """
    k = pozitif(k_faktor, "k_faktor")
    p = pozitif(basinc_bar, "basinc_bar")
    return sonuc_sonlu(k * math.sqrt(p), "sprinkler debisi")


def sprinkler_zon(
    tasarim_alani_m2: int | float,
    yogunluk_mm_dk: int | float,
    baslik_kapsama_alani_m2: int | float,
) -> tuple[float, int]:
    """Ön sprinkler alan/debi gostergesi: (tasarim_debisi_Ldk, kaba_baslik_adedi).

    Debi = açıkça verilen tasarım alanı * tasarım yoğunluğu
    (1 mm/dk = 1 L/dk/m2). Başlık adedi, tasarım alanının açıkça verilen
    başlık kapsama alanına bölünüp yukarı yuvarlanmasıdır. Bu değer yalnızca
    geometrik ön tahmindir; yerleşim, engeller, başlık tipi/aralığı, tehlike
    sınıfı ve en elverişsiz alan hidrolik hesabını yapmaz. Tasarım alanini ve
    kapsama alanını proje/uygulanabilir standarttan seçin. [STANDART-TEYIT:
    TS EN 12845; ulusal baskı ve madde teyidi ayrıca gereklidir.]
    """
    alan = pozitif(tasarim_alani_m2, "tasarim_alani_m2")
    yog = pozitif(yogunluk_mm_dk, "yogunluk_mm_dk")
    kapsama = pozitif(baslik_kapsama_alani_m2, "baslik_kapsama_alani_m2")
    tasarim_debisi = sonuc_sonlu(alan * yog, "sprinkler zon debisi")
    try:
        baslik_adedi = int(math.ceil(alan / kapsama))
    except (OverflowError, ValueError) as exc:
        raise ValueError("geometrik başlık adedi sayısal aralığı aştı") from exc
    return tasarim_debisi, baslik_adedi


def dolap_debi(
    dolap_adet: int,
    birim_debi_ldk: int | float | None = None,
    es_zaman: int | None = None,
) -> float:
    """Yangın dolabı debisi, L/dk; yalnızca ön hesap.

    Birim debi ve es zamanli dolap sayısı proje/tehlike sınıfı girdisidir.
    Verilmezse 100 L/dk ve 2 dolap ön kabulleri RuntimeWarning ile kullanılır;
    hortum boyu TS EN 671-1 (20/25/30 m) projede seçilir.
    """
    adet = pozitif_tam_sayi(dolap_adet, "dolap_adet")
    varsayilanlar = []
    if birim_debi_ldk is None:
        birim_debi_ldk = 100.0
        varsayilanlar.append("birim_debi=100 L/dk")
    if es_zaman is None:
        es_zaman = 2
        varsayilanlar.append("es_zaman=2 dolap")
    _varsayim_uyarisi("dolap_debi", varsayilanlar)
    es_zamanli = pozitif_tam_sayi(es_zaman, "es_zaman")
    birim_debi = pozitif(birim_debi_ldk, "birim_debi_ldk")
    aktif = min(adet, es_zamanli)
    return sonuc_sonlu(aktif * birim_debi, "yangın dolabı debisi")


def hidrant_hatti(
    hidrant_adet: int,
    toplam_debi_ldk: int | float | None = None,
    uzunluk_m: int | float | None = None,
    cap_mm: int | float | None = None,
    statik_mss: int | float | None = None,
    artik_mss: float = _HIDRANT_ARTIK_MIN_MSS,
    c_hazen: int | float | None = None,
) -> tuple[float, float]:
    """Hidrant hatti: (toplam_debi_Ldk, yaklaşık pompa basinci_mSS).

    BYKHY Madde 95(2) minimum toplam sistem tasarım debisini 1900 L/dk
    ve hidrant çıkış basıncını 700 kPa olarak tanımlar. Bu fonksiyon ring
    şebekeyi modellemediği için Madde 95(5)'teki ring olmayan hat için
    100 mm asgari çapı uygular; ring şebeke tasarımı bu fonksiyonun dışındadır.
    Daha düşük debi, çıkış basıncı veya çap girdileri reddedilir. Hat uzunluğu,
    boru çapı ve statik yükseklik verilmezse 100 m, 100 mm ve 10 mSS
    ön kabulleri; C_Hazen verilmezse C=120 kabulü RuntimeWarning ile kullanılır. Debi hidrant
    adediyle çarpılmaz: hidrant_adet yalnızca pozitiflik kontrolüdür.
    toplam_debi_ldk daha yüksek tehlike sınıfı/proje talebi icin açıkça
    artırılabilir. Basınç; statik kot + tek hat Hazen-Williams kaybı +
    700 kPa çıkış basincinin mSS karşılığıdır. Bu basit tek-hat tahminidir;
    ring/ağ hidroliği, eşzamanlı hidrant dağılımı, fittings ve gerçek
    boru iç çapı hesaplanmaz. Nihai tasarım değildir.
    """
    adet = pozitif_tam_sayi(hidrant_adet, "hidrant_adet")
    varsayilanlar = []
    if toplam_debi_ldk is None:
        toplam_debi_ldk = 1900.0
        varsayilanlar.append("toplam_debi=1900 L/dk BYKHY minimum kabulü")
    if uzunluk_m is None:
        uzunluk_m = 100.0
        varsayilanlar.append("hat uzunluğu=100 m")
    if cap_mm is None:
        cap_mm = 100.0
        varsayilanlar.append("boru çapı=100 mm")
    if statik_mss is None:
        statik_mss = 10.0
        varsayilanlar.append("statik kot/basınç=10 mSS")
    if c_hazen is None:
        c_hazen = C_CELIK
        varsayilanlar.append("Hazen-Williams C=120 çelik boru kabulü")
    _varsayim_uyarisi("hidrant_hatti", varsayilanlar)
    toplam = pozitif(toplam_debi_ldk, "toplam_debi_ldk")
    statik = negatif_olmayan(statik_mss, "statik_mss")
    artik = negatif_olmayan(artik_mss, "artik_mss")
    cap = pozitif(cap_mm, "cap_mm")
    if toplam < _HIDRANT_MIN_DEBI_LDK:
        raise ValueError(
            "BYKHY Madde 95(2) gereği hidrant sistem tasarım debisi "
            "en az 1900 L/dk olmalıdır"
        )
    if cap < _HIDRANT_MIN_CAPI_MM:
        raise ValueError(
            "Bu tek-hat ön hesabı ring sistemi modellemez; BYKHY Madde 95(5) "
            "uyarınca ring olmayan hat için çap en az 100 mm olmalıdır"
        )
    if artik < _HIDRANT_ARTIK_MIN_MSS:
        raise ValueError(
            "BYKHY Madde 95(2) gereği hidrant çıkışında en az 700 kPa "
            "artık basınç sağlanmalıdır"
        )
    if adet <= 0:
        raise ValueError("hidrant_adet pozitif tam sayı olmalı")
    kayip = hazen_williams_kayip(uzunluk_m, toplam * 0.06, cap, c=c_hazen)
    basinc = sonuc_sonlu(statik + kayip + artik, "hidrant hatti basıncı")
    return toplam, basinc


def pompa_secimi(
    debi_m3h: int | float,
    basinc_mss: int | float,
    jokey_oran: int | float | None = None,
) -> tuple[float, float, float]:
    """Yangın pompası: (ana_debi_m3h, ana_basinc_mSS, jokey_debi_m3h).

    Ana pompa debi+basıncı verilen değerlerden aktarilir; jokey pompa debisi
    yalnızca girilen orandan tahmin edilir. Pompa egrisi, test debileri, yedeklilik,
    motor gücü ve kontrol ekipmanı seçimi yapılmaz. Jokey oranı verilmezse
    %1 yalnızca pratik ön kabul olarak RuntimeWarning ile kullanılır; bu oran
    evrensel standart şartı değildir. Nihai seçim projeye aittir.
    """
    debi = pozitif(debi_m3h, "debi_m3h")
    basinc = pozitif(basinc_mss, "basinc_mss")
    if jokey_oran is None:
        jokey_oran = 0.01
        _varsayim_uyarisi("pompa_secimi", ["jokey_oran=%1 pratik kabulü"])
    oran = pozitif(jokey_oran, "jokey_oran")
    if oran >= 1.0:
        raise ValueError("jokey_oran 0 ile 1 arasinda olmalı")
    return debi, basinc, sonuc_sonlu(debi * oran, "jokey pompa debisi")


def su_deposu(debi_m3h: int | float, sure_dk: int | float | None = None) -> float:
    """Yangın su deposu (rezerv) hacmi, m3. V = Q*t.

    Süre kabulü projeye ve uygulanabilir yangın suyu şartlarına göre seçilir;
    bu fonksiyon rezerv hacmini Q*t ile hesaplar.
    Süre verilmezse 60 dk ön kabulü uyarıyla kullanılır. BYKHY Madde 92(3)
    düşük/orta/yüksek tehlike için sırasıyla 30/60/90 dk öngörür; yalnız çevre
    hidrantı olan yapılar için Madde 92(7) en az 1900 L/dk × 90 dk, belirtilen
    özel alanlar için 5700 L/dk × 60 dk ister. Proje sınıfı ve sistem türü seçilmelidir.
    """
    debi = pozitif(debi_m3h, "debi_m3h")
    if sure_dk is None:
        sure_dk = 60.0
        _varsayim_uyarisi(
            "su_deposu",
            [
                "yangın suyu süresi=60 dk ön kabulü",
                "BYKHY Madde 92(3)/92(7) tehlike sınıfı ve yalnız-hidrant koşulu ayrıca seçilmeli",
            ],
        )
    sure = pozitif(sure_dk, "sure_dk")
    return sonuc_sonlu(debi * sure / 60.0, "yangın suyu rezerv hacmi")


def _gazli_miktar(
    hacim_m3: int | float,
    konsantrasyon: int | float,
    ozgul_hacim: int | float,
) -> float:
    """Genel toplam basma gazlı söndürme bağıntısı, kg.

    W = V*C / (S*(100-C)). Konsantrasyon ve özgül hacim gaz tipine göre kaynak
    metninden seçilmelidir. Bu bağıntı oda sızdırmazlığı, yükseklik/sıcaklık
    düzeltmeleri, boşalma süresi, nozul hidroliği veya personel maruziyet
    güvenliğini hesaplamaz. [STANDART-TEYIT: TS EN 15004 ilgili bölüm].
    """
    v = pozitif(hacim_m3, "hacim_m3")
    c = pozitif(konsantrasyon, "konsantrasyon")
    s = pozitif(ozgul_hacim, "ozgul_hacim")
    if c >= 100:
        raise ValueError("konsantrasyon yüzde olarak 100'den küçük olmalı")
    try:
        miktar = v * c / (s * (100.0 - c))
    except (OverflowError, ZeroDivisionError) as exc:
        raise ValueError("gazlı söndürme miktarı sayısal aralığı aştı") from exc
    return sonuc_sonlu(miktar, "gazlı söndürme ajan miktarı")


def fm200(
    hacim_m3: int | float,
    konsantrasyon: int | float | None = None,
    ozgul_hacim: int | float | None = None,
    nozul_kapsama_m2: int | float | None = None,
    alan_m2: float = 0.0,
) -> tuple[float, int]:
    """FM200 (HFC-227ea) miktarı: (kg, nozul_adet), yalnızca ön hesap.

    Konsantrasyon verilmezse %8.7, ozgul_hacim verilmezse 0.1373 m3/kg
    referans kabulu kullanılır ve RuntimeWarning üretilir. Bunlar evrensel
    tasarım değerleri degildir; tehlike/yakıt sınıfı, tasarım sıcaklığı,
    uygulanabilir standart ve ajan ureticisi verileriyle dogrulanmalidir.
    Değiştirmek icin kendi belirlediğiniz konsantrasyon ve ozgul_hacmi
    açıkça girin. Nozul kapsama alanı ve alan da proje girdisidir.

    ISO 14520-9:2019 baskı metaverisi tek başına ulusal TS EN benimsemesini,
    tasarım konsantrasyonunu veya sistem uygunluğunu kanıtlamaz. Sıcaklık/
    irtifa duzeltmesi, boşalma süresi, nozul/boru hidroliği ve personel
    güvenliği bu fonksiyonda hesaplanmaz.
    """
    varsayilanlar = []
    if konsantrasyon is None:
        konsantrasyon = 8.7
        varsayilanlar.append("%8.7 konsantrasyon")
    if ozgul_hacim is None:
        ozgul_hacim = 0.1373
        varsayilanlar.append("0.1373 m3/kg özgül hacim")
    if varsayilanlar:
        warnings.warn(
            "FM-200 ön hesap varsayımı kullanılıyor: "
            + " ve ".join(varsayilanlar)
            + ". Tasarım sıcaklığı, tehlike/yakıt sınıfı, uygulanabilir "
            "standart ve üretici verileriyle dogrulayin; gerekirse "
            "konsantrasyon ve ozgul_hacmi açıkça girin.",
            RuntimeWarning,
            stacklevel=2,
        )
    miktar = _gazli_miktar(hacim_m3, konsantrasyon, ozgul_hacim)
    alan = negatif_olmayan(alan_m2, "alan_m2")
    if nozul_kapsama_m2 is None:
        nozul_kapsama_m2 = 30.0
        if alan > 0:
            _varsayim_uyarisi("fm200", ["nozul kapsama alanı=30 m2 geometrik kabulü"])
    kapsama = pozitif(nozul_kapsama_m2, "nozul_kapsama_m2")
    if alan == 0:
        return miktar, 1  # Alan verilmediginde tarihsel ön hesap yer tutucusu.
    try:
        nozul_adedi = int(math.ceil(alan / kapsama))
    except (OverflowError, ValueError) as exc:
        raise ValueError("geometrik nozul adedi sayısal aralığı aştı") from exc
    return miktar, nozul_adedi


def co2_miktar(hacim_m3: int | float, faktor_kg_m3: int | float | None = None) -> float:
    """Yalnızca açıkça verilen faktorle CO2 kütle carpimi, kg.

    Evrensel bir kg/m3 katsayısı yoktur; faktör varsayılanı bilerek
    kaldırılmıştır. Faktör, uygulanabilir tasarım standardı (ISO 6183),
    tehlike/yakıt türü, korunan hacim ve yetkili tasarım girdileriyle
    belirlenmeden bu fonksiyon sistem miktarı vermez. Bu fonksiyon
    CO2 sistem tasarımı, konsantrasyon/hold-time, açıklık telafisi,
    nozul-boru hidroliği veya personel güvenliği hesabını yapmaz.
    """
    v = pozitif(hacim_m3, "hacim_m3")
    if faktor_kg_m3 is None:
        raise ValueError(
            "CO2 faktörünü varsaymayin; uygulanabilir standart ve proje "
            "tasarım girdileriyle açıkça belirtin"
        )
    f = pozitif(faktor_kg_m3, "faktor_kg_m3")
    return sonuc_sonlu(v * f, "CO2 kutle carpimi")


def novec1230(
    hacim_m3: int | float,
    konsantrasyon: int | float | None = None,
    ozgul_hacim: int | float | None = None,
) -> float:
    """Novec 1230 (FK-5-1-12) miktarı, kg; yalnızca ön hesap.

    Konsantrasyon verilmezse %5.6, ozgul_hacim verilmezse 0.0733 m3/kg
    referans kabulu kullanılır ve RuntimeWarning üretilir. Bunlar evrensel
    tasarım değerleri degildir; tehlike/yakıt sınıfı, tasarım sıcaklığı,
    uygulanabilir standart ve ajan ureticisi verileriyle dogrulanmalidir.
    Değiştirmek icin kendi belirlediğiniz konsantrasyon ve ozgul_hacmi
    açıkça girin.

    ISO 14520-5:2024 baskı metaverisi tek başına ulusal TS EN benimsemesini,
    tasarım konsantrasyonunu veya sistem uygunluğunu kanıtlamaz. Sıcaklık/
    irtifa duzeltmesi, nozul/boru hidroliği ve personel güvenliği burada
    hesaplanmaz.
    """
    varsayilanlar = []
    if konsantrasyon is None:
        konsantrasyon = 5.6
        varsayilanlar.append("%5.6 konsantrasyon")
    if ozgul_hacim is None:
        ozgul_hacim = 0.0733
        varsayilanlar.append("0.0733 m3/kg özgül hacim")
    if varsayilanlar:
        warnings.warn(
            "FK-5-1-12 ön hesap varsayımı kullanılıyor: "
            + " ve ".join(varsayilanlar)
            + ". Tasarım sıcaklığı, tehlike/yakıt sınıfı, uygulanabilir "
            "standart ve üretici verileriyle dogrulayin; gerekirse "
            "konsantrasyon ve ozgul_hacmi açıkça girin.",
            RuntimeWarning,
            stacklevel=2,
        )
    return _gazli_miktar(hacim_m3, konsantrasyon, ozgul_hacim)


def kopuk_konsantresi(
    alan_m2: int | float,
    uygulama_ldk_m2: int | float | None = None,
    sure_dk: int | float | None = None,
    oran: int | float | None = None,
) -> float:
    """Köpük konsantresi miktarı, L. V = A*q*t*oran.

    Uygulama yoğunluğu, süre ve karışım oranı tehlike sınıfına göre
    seçilir [STANDART-TEYIT: ilgili ürün/uygulama standardı]. Parametreler
    verilmezse 6.5 L/dk/m2, 15 dk ve %3 yalnızca ön kabul olarak uyarıyla kullanılır.
    """
    alan = pozitif(alan_m2, "alan_m2")
    varsayilanlar = []
    if uygulama_ldk_m2 is None:
        uygulama_ldk_m2 = 6.5
        varsayilanlar.append("uygulama yoğunluğu=6.5 L/dk/m2")
    if sure_dk is None:
        sure_dk = 15.0
        varsayilanlar.append("uygulama süresi=15 dk")
    if oran is None:
        oran = 0.03
        varsayilanlar.append("konsantre orani=%3")
    _varsayim_uyarisi("kopuk_konsantresi", varsayilanlar)
    q = pozitif(uygulama_ldk_m2, "uygulama_ldk_m2")
    sure = pozitif(sure_dk, "sure_dk")
    oran = pozitif(oran, "oran")
    if oran >= 1.0:
        raise ValueError("oran 0 ile 1 arasinda olmalı")
    return sonuc_sonlu(alan * q * sure * oran, "köpük konsantresi miktarı")
