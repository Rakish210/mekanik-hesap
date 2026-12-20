"""Elektrik tesisat arayuz hesaplari (KATALOG.md 14. baslik, 20 hesap).

Dayanak: IEC 60364 (alcak gerilim tesisleri: 4-41 koruma, 4-43 asiri
akim, 5-52 kablo, 5-54 topraklama), IEC 62305 (paratoner/YKS),
TS EN 12464-1 (ic aydinlatma), EN 54-14 (yangin algilama tasarim),
EN 1838 (acil aydinlatma), EN 50173 (data kablolama), IEC 60831
(kompanzasyon kondansatoru), IEC 61537 (kablo tasiyi sistemi).
Tasima akimi tablolari, eszamanlilik katsayilari, aydinlatma duzey
secimi ve pratik kabuller projeye aittir. Bu fonksiyonlarin cogu yalnizca
tekil on hesap yapar; kisa devre dayanimi, acma suresi, selektivite, kablo
koruma koordinasyonu, doseme/ortam duzeltmeleri ve topraklama olcumleri
tam koruma tasarimi olarak kapsanmaz. Yetkin elektrik muhendisi ve guncel
mevzuatla teyit edilmeden uygulamaya esas alinmamali; degeri bilinmeyen
baslik [STANDART-TEYIT: TS HD 60364, IEC 60364] ile isaretlidir.
"""

import math
from typing import Optional, Union


DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. STANDART-TEYIT.md).


def _finite_float(value: float, name: str = "girdi") -> float:
    """Bool, donusturulemeyen, NaN ve sonsuz girdileri reddeder."""
    if isinstance(value, bool):
        raise ValueError(f"{name} sonlu bir sayi olmalidir")
    try:
        result = float(value)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{name} sayisal olmalidir") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} sonlu bir sayi olmalidir")
    return result


def _finite_int(value: float, name: str = "girdi") -> int:
    """Sonlu ve tam sayi olan girdiyi int'e cevirir."""
    number = _finite_float(value, name)
    if not number.is_integer():
        raise ValueError(f"{name} tam sayi olmalidir")
    return int(number)


def _finite_result(value, name: str = "hesap sonucu"):
    """Sayisal donus degerlerinde NaN/Inf olusmasini engeller."""
    values = value if isinstance(value, tuple) else (value,)
    for item in values:
        if isinstance(item, (int, float)) and not isinstance(item, bool):
            if not math.isfinite(_finite_float(item, name)):
                raise ValueError(f"{name} sonlu araligin disina cikti")
    return value


# Bakir iletken tasima akimi, A: PVC, 3 yuklu damar, 70 C iletken,
# 30 C hava / 20 C zemin referans kosullari. IEC 60364-5-52:2009+A1:2024
# Tablo B.52.4, referans doseme yontemi B2 (duvarda boru icinde cok damarlı kablo).
# Bu tek kolon yalnizca on secimdir; duzeltme katsayilari ve tesisat kosullari
# 523 ve Ek B tablolarina gore ayrica uygulanmalidir.
_KESIT_AKIM = (
    (1.5, 15.0),
    (2.5, 20.0),
    (4.0, 27.0),
    (6.0, 34.0),
    (10.0, 46.0),
    (16.0, 62.0),
    (25.0, 80.0),
    (35.0, 99.0),
    (50.0, 118.0),
    (70.0, 149.0),
    (95.0, 179.0),
    (120.0, 206.0),
    (150.0, 225.0),
    (185.0, 255.0),
    (240.0, 297.0),
    (300.0, 339.0),
)

# Sigorta/salter anma akim dizisi, A (pratik pano dizisi).
_ANMA = (
    6,
    10,
    13,
    16,
    20,
    25,
    32,
    40,
    50,
    63,
    80,
    100,
    125,
    160,
    200,
    250,
    315,
    400,
    500,
    630,
    800,
    1000,
    1250,
    1600,
    2000,
    2500,
    3200,
    4000,
    5000,
    6300,
)

# Trafo standart guc dizisi, kVA.
_TRAFO = (
    25,
    50,
    63,
    100,
    160,
    250,
    315,
    400,
    500,
    630,
    800,
    1000,
    1250,
    1600,
    2000,
    2500,
)

_BAKIR_RHO = (
    0.0225  # ohm.mm2/m, bakır iletken normal servis sıcaklığı (IEC 60364-5-52:2009)
)


def yuk_akimi(
    guc_w: float, gerilim_v: float = 400.0, faz: int = 3, cosfi: float = 0.8
) -> float:
    """Yuk akimi, A. 1 faz: I=P/(U cos); 3 faz: I=P/(kok3 U cos).

    Guc donusumleri ve akim-sigorta bagintisi IEC 60364 esaslidir.
    """
    p = _finite_float(guc_w)
    u = _finite_float(gerilim_v)
    cosf = _finite_float(cosfi)
    if p < 0 or u <= 0 or not (0 < cosf <= 1.0):
        raise ValueError("guc, gerilim ve cosfi gecerli olmali")
    phase = _finite_int(faz, "faz")
    if phase == 1:
        return _finite_result(p / (u * cosf), "yuk akimi")
    if phase == 3:
        return _finite_result(p / (math.sqrt(3.0) * u * cosf), "yuk akimi")
    raise ValueError("faz 1 veya 3 olmali")


def guc_ucgeni(
    p_kw: Optional[float] = None,
    s_kva: Optional[float] = None,
    q_kvar: Optional[float] = None,
    cosfi: Optional[float] = None,
) -> tuple[float, float, float, float]:
    """Aktif/gorunur/reaktif guc donusumu: (P_kW, S_kVA, Q_kVAr, cosfi).

    Verilen ikiden digerleri bulunur: S=kok(P2+Q2), cos=P/S.
    En az iki girdi verilmelidir.
    """
    vals = [p_kw, s_kva, q_kvar, cosfi]
    if sum(v is not None for v in vals) < 2:
        raise ValueError("en az iki girdi verilmelidir")
    p = _finite_float(p_kw) if p_kw is not None else None
    s = _finite_float(s_kva) if s_kva is not None else None
    q = _finite_float(q_kvar) if q_kvar is not None else None
    c = _finite_float(cosfi) if cosfi is not None else None
    if c is not None and not (0 < c <= 1.0):
        raise ValueError("cosfi (0,1] araliginda olmali")
    if p is not None and s is not None:
        if s <= 0 or p < 0 or p > s:
            raise ValueError("0 <= P <= S olmali")
        q = math.sqrt(max(s * s - p * p, 0.0))
        c = p / s if s else 1.0
    elif p is not None and q is not None:
        if p < 0 or q < 0:
            raise ValueError("P ve Q negatif olamaz")
        s = math.sqrt(p * p + q * q)
        c = p / s if s else 1.0
    elif s is not None and q is not None:
        if s <= 0 or q < 0 or q > s:
            raise ValueError("0 <= Q <= S olmali")
        p = math.sqrt(max(s * s - q * q, 0.0))
        c = p / s if s else 1.0
    elif p is not None and c is not None:
        if p < 0:
            raise ValueError("P negatif olamaz")
        s = p / c
        q = math.sqrt(max(s * s - p * p, 0.0))
    elif s is not None and c is not None:
        if s <= 0:
            raise ValueError("S pozitif olmali")
        p = s * c
        q = math.sqrt(max(s * s - p * p, 0.0))
    else:
        raise ValueError("bu girdi cifti desteklenmez")

    for supplied, calculated, name in (
        (p_kw, p, "P"),
        (s_kva, s, "S"),
        (q_kvar, q, "Q"),
        (cosfi, c, "cosfi"),
    ):
        if supplied is not None and not math.isclose(
            _finite_float(supplied, name), calculated, rel_tol=1e-9, abs_tol=1e-9
        ):
            raise ValueError(f"verilen {name} degeri diger girdilerle tutarsiz")
    return _finite_result((p, s, q, c), "guc ucgeni")


def kablo_kesit(akim_a: float) -> float:
    """Kablo kesit on secimi, mm2. Akimi karsilayan ilk B2 referans kesiti.

    Tasima akimi dizisi IEC 60364-5-52:2009+A1:2024 Tablo B.52.4,
    PVC/3 yüklü damar/B2 referans kosullariyla eslestirilir. Ortam sicakligi,
    gruplanma, doseme, toprak termal ozdirenci, harmonikler ve diger duzeltme
    katsayilari uygulanmadigindan bu tek basina kablo secimi degildir.
    Bu sonuc tek basina kesin kablo secimi degildir; doseme yontemi, ortam sicakligi,
    gruplanma, yalitim, gerilim dusumu ve kisa devre termik dayanimi ayrica kontrol edilir.
    """
    i = _finite_float(akim_a)
    if i <= 0:
        raise ValueError("akim pozitif olmali")
    for kesit, kapasite in _KESIT_AKIM:
        if i <= kapasite:
            return _finite_float(kesit)
    raise ValueError("akim tablo araligini asiyor")


def gerilim_dusumu(
    akim_a: float,
    uzunluk_m: float,
    kesit_mm2: float,
    gerilim_v: float = 400.0,
    faz: int = 3,
    cosfi: float = 0.8,
    reaktans_ohm_m: float = 0.00008,
) -> float:
    """Bakır kabloda gerilim düşümü, %.

    ΔU = b*I*L*(ρ1*cosφ/S + X*sinφ)
    b=2 (tek faz), b=√3 (dengeli üç faz). Tek fazda gerilim_v
    faz-nötr, üç fazda faz-faz gerilimidir.

    ρ1=0,0225 Ω·mm²/m: IEC 60364-5-52:2009 Ek G'deki bakır iletken
    normal servis sıcaklığı direnci (20 °C özdirencinin 1,25 katı).
    X varsayılanı 0,08 mΩ/m'dir; daha doğru kablo/yerleşim verisi varsa
    reaktans_ohm_m ile verilmelidir. 50 mm² altındaki yaygın kablolarda
    X çoğu uygulamada ihmal edilebilir; bu değer genel bir ön kabuldür.

    Varsayım: dengeli yük, sabit akım ve tek hat uzunluğu. Motor kalkışı,
    harmonikler, dengesizlik, paralel kablolar, gerçek iletken sıcaklığı,
    kablo gruplaması ve ulusal/proje gerilim sınırları ayrıca incelenir.
    Alüminyum iletken için kullanılmamalıdır.
    """
    i = _finite_float(akim_a)
    l_m = _finite_float(uzunluk_m)
    s = _finite_float(kesit_mm2)
    u = _finite_float(gerilim_v)
    cosf = _finite_float(cosfi)
    x_ohm_m = _finite_float(reaktans_ohm_m)
    phase_value = _finite_float(faz)
    if not all(
        math.isfinite(value) for value in (i, l_m, s, u, cosf, x_ohm_m, phase_value)
    ):
        raise ValueError("Girişler sonlu sayılar olmalıdır")
    if i < 0 or l_m < 0 or s <= 0 or u <= 0 or x_ohm_m < 0 or not (0 < cosf <= 1.0):
        raise ValueError(
            "Akım/uzunluk negatif olamaz; kesit/gerilim pozitif, cosφ (0,1], X >= 0 olmalıdır"
        )
    if not phase_value.is_integer() or int(phase_value) not in (1, 3):
        raise ValueError("faz 1 veya 3 tam sayısı olmalıdır")

    sin_phi = math.sqrt(max(1.0 - cosf**2, 0.0))
    impedance_term = _BAKIR_RHO * cosf / s + x_ohm_m * sin_phi
    phase_factor = 2.0 if int(phase_value) == 1 else math.sqrt(3.0)
    delta_u_v = phase_factor * i * l_m * impedance_term
    return _finite_result(delta_u_v / u * 100.0, "gerilim dusumu")


def sigorta_secimi(yuk_akim_a: float, tasima_akim_a: Optional[float] = None) -> float:
    """Sigorta/salter secimi, A. Ib <= In sarti + standart dizi.

    IEC 60364-4-43 (Ib <= In <= Iz) esaslidir; Iz verilirse
    In <= Iz de saglanir, saglanmazsa ValueError verir.
    Trafolu salter acma egrisi (B/C/D) pano notunda secilir
    [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    ib = _finite_float(yuk_akim_a)
    if ib <= 0:
        raise ValueError("yuk akimi pozitif olmali")
    for anma in _ANMA:
        if anma >= ib:
            if tasima_akim_a is not None and anma > _finite_float(tasima_akim_a):
                raise ValueError("In <= Iz saglanmiyor, kesit buyutulur")
            return _finite_float(anma)
    raise ValueError("akim salter dizisini asiyor")


def kacak_akim(kullanim: str = "priz") -> float:
    """Kacak akim rolesi kademesi, mA. IEC 60364-4-41 esasli pratik.

    30 mA degeri bazi son devrelerde ek koruma icin yaygin bir gerekliliktir.
    300 mA degeri yalnizca bazi uygulamalarda yangin riskini azaltmaya yonelik
    secilebilir; evrensel yangin koruma veya elektrik carpmasina karsi ek koruma
    degeri degildir. RCD tipi (AC/A/F/B), secicilik ve koruma amaci projede
    belirlenmelidir [STANDART-TEYIT].
    """
    tablo = {
        "priz": 30.0,
        "aydinlatma": 30.0,
        "ana": 300.0,
        "yangin": 300.0,
        "santiye": 30.0,
    }
    key = str(kullanim).lower()
    if key not in tablo:
        raise ValueError("kullanim priz/aydinlatma/ana/yangin/santiye olmali")
    return tablo[key]


def topraklama_cubugu(
    zemin_ohm_m: float, boy_m: float = 3.0, cap_mm: float = 16.0
) -> float:
    """Tek dikey topraklama cubugu direnci, ohm (Dwight yaklasimi).

    R = rho/(2*pi*L) * [ln(8L/d)-1]; d cubuk capidir.
    Homojen zemin varsayimi kullanilir; tabakali zemin, gomulme derinligi,
    elektrot geometrisi ve saha olcumuyle teyit gerekir. Bu yalnizca on hesaptir.
    """
    rho = _finite_float(zemin_ohm_m)
    l_m = _finite_float(boy_m)
    d = _finite_float(cap_mm) / 1000.0
    if rho <= 0 or l_m <= 0 or d <= 0 or d >= l_m:
        raise ValueError(
            "ozdirenc/uzunluk pozitif olmali ve 0<cap<boy kosulu saglanmali"
        )
    # Tek dikey cubuk icin yaygin Dwight yaklasimi:
    # R = rho/(2*pi*L) * [ln(8L/d) - 1], d cubuk capidir.
    return _finite_result(
        rho / (2.0 * math.pi * l_m) * (math.log(8.0 * l_m / d) - 1.0),
        "topraklama cubugu direnci",
    )


def topraklama_elektrot(tek_direnc_ohm: float, hedef_ohm: float = 10.0) -> int:
    """Topraklama elektrot sayisi, adet. n=tavan(Rtek/Rhedef).

    Yalnizca cubuklar arasi mesafe yaklasik 4L'den buyuk oldugunda
    Rtek/n yaklasimi kabul edilebilir. Daha kisa aralikta karsilikli
    etki direnci artirir; bu fonksiyon aralik/verim hesabini yapmaz.
    Olcum ve topraklama sistemi etudu gerekir [STANDART-TEYIT].
    """
    r = _finite_float(tek_direnc_ohm)
    hedef = _finite_float(hedef_ohm)
    if r <= 0 or hedef <= 0:
        raise ValueError("direncler pozitif olmali")
    return int(math.ceil(r / hedef))


def paratoner_yaricap(yukseklik_m: float, kure_m: float = 45.0) -> float:
    """Paratoner (yuvarlanan kure) koruma yaricapi, m.

    Rp=kok(2Rh-h2). Kure yaricapi koruma sinifina gore secilir
    (or. 20/30/45/60 m); IEC 62305-3:2024 aday kaynaktir. LPS sinifi,
    geometri ve ulusal benimseme/madde uygunlugu ayrica teyit edilmelidir
    [STANDART-TEYIT].
    """
    h = _finite_float(yukseklik_m)
    r = _finite_float(kure_m)
    if h <= 0 or r <= 0 or h > r:
        raise ValueError("0 < h <= kure yaricapi olmali")
    return math.sqrt(2.0 * r * h - h * h)


def aydinlatma_armatur(
    alan_m2: float,
    lux: float,
    lamba_lumen: float,
    kullanim: float = 0.6,
    bakim: float = 0.8,
) -> int:
    """Aydinlatma armatur sayisi, adet. N=E A/(F UF MF).

    Aydinlik duzeyi TS EN 12464-1 tablosundan secilir
    (or. ofis 500 lx); kullanim/bakim katsayisi pratik
    [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    a = _finite_float(alan_m2)
    e = _finite_float(lux)
    f = _finite_float(lamba_lumen)
    uf, mf = _finite_float(kullanim), _finite_float(bakim)
    if a <= 0 or e <= 0 or f <= 0:
        raise ValueError("alan, lux ve lumen pozitif olmali")
    if not (0 < uf <= 1.0) or not (0 < mf <= 1.0):
        raise ValueError("katsayilar (0,1] araliginda olmali")
    return int(math.ceil(e * a / (f * uf * mf)))


def kompanzasyon(p_kw: float, cos_mevcut: float, cos_hedef: float = 0.95) -> float:
    """Kompanzasyon gucu, kVAr. Qc=P(tan1-tan2). IEC 60831 esasli.

    Hedef guc katsayisi dagitim sirketi sartina gore secilir
    (or. 0.95); kademe sayisi pano projesine aittir.
    """
    p = _finite_float(p_kw)
    c1, c2 = _finite_float(cos_mevcut), _finite_float(cos_hedef)
    if p <= 0:
        raise ValueError("guc pozitif olmali")
    if not (0 < c1 < 1.0) or not (0 < c2 <= 1.0):
        raise ValueError("cos degerleri (0,1] araliginda olmali")
    if c2 <= c1:
        raise ValueError("hedef cos mevcuttan buyuk olmali")
    t1 = math.sqrt(1.0 - c1 * c1) / c1
    t2 = math.sqrt(1.0 - c2 * c2) / c2
    return _finite_result(p * (t1 - t2), "kompanzasyon gucu")


def jenerator_gucu(
    kurulu_kw: float,
    eszaman: float = 0.7,
    cosfi: float = 0.8,
    kalkis_payi: float = 1.25,
) -> float:
    """Jenerator gucu, kVA. S=P esz k/cos.

    Eszamanlilik ve motor kalkis payi pratik kabul
    [STANDART-TEYIT: TS HD 60364, IEC 60364]; kritik yuk listesi projede teyit edilir.
    """
    p = _finite_float(kurulu_kw)
    esz = _finite_float(eszaman)
    cosf = _finite_float(cosfi)
    pay = _finite_float(kalkis_payi)
    if p <= 0 or not (0 < esz <= 1.0) or pay <= 0:
        raise ValueError("girisler gecerli olmali")
    if not (0 < cosf <= 1.0):
        raise ValueError("cosfi (0,1] araliginda olmali")
    return _finite_result(p * esz * pay / cosf, "jenerator gucu")


def ups_secimi(
    yuk_va: float,
    otonomi_dk: float = 15.0,
    verim: float = 0.9,
    aku_v: float = 12.0,
    hucre: float = 32.0,
) -> tuple[float, float]:
    """UPS ve aku: (ups_kVA, aku_Ah). UPS bir ust %25 payla secilir;
    aku Ah=VA*(t/60)/(V*seri_aku_adedi*verim) yaklasimidir.
    VA degerinin W yerine kullanilmasi guvenli tarafta basit onsecimdir;
    yuk guc faktoru, DC gerilim araligi, deşarj karakteristigi, sicaklik,
    yaslanma ve rezerv paylari akü üreticisi verileriyle ayrıca kontrol edilir.
    """
    s = _finite_float(yuk_va)
    t = _finite_float(otonomi_dk)
    ver = _finite_float(verim)
    v = _finite_float(aku_v)
    n = _finite_float(hucre)
    if not all(math.isfinite(x) for x in (s, t, ver, v, n)):
        raise ValueError("UPS/akü girdileri sonlu sayılar olmalıdır")
    if s <= 0 or t <= 0 or v <= 0 or n <= 0 or not n.is_integer():
        raise ValueError(
            "yük, süre, akü gerilimi pozitif; seri akü sayısı pozitif tam sayı olmalıdır"
        )
    if not (0 < ver <= 1.0):
        raise ValueError("verim (0,1] aralığında olmalıdır")
    ups = s * 1.25 / 1000.0
    ah = s * (t / 60.0) / (v * n * ver)
    return _finite_result((ups, ah), "UPS/aku sonucu")


def trafo_gucu(kurulu_kva: float, talep: float = 0.7) -> float:
    """Trafo gucu, kVA. Ihtiyac=kurulu*talep; bir ust standart secilir.

    Talep katsayisi yuk etudune aittir [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    k = _finite_float(kurulu_kva)
    t = _finite_float(talep)
    if k <= 0 or not (0 < t <= 1.0):
        raise ValueError("girisler gecerli olmali")
    ihtiyac = k * t
    for guc in _TRAFO:
        if guc >= ihtiyac:
            return _finite_float(guc)
    raise ValueError("guc trafo dizisini asiyor")


def salter_ayari(trafo_kva: float, gerilim_v: float = 400.0) -> float:
    """Trafo AG ana salter akimi, A. In=tavan(S/(kok3 U)) standart dizi.

    IEC 60364-4-43 esasli pratik onsecim; ayarlanabilir acma egrisi
    selektivite etudunde teyit edilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    s = _finite_float(trafo_kva)
    u = _finite_float(gerilim_v)
    if s <= 0 or u <= 0:
        raise ValueError("girisler pozitif olmali")
    ib = s * 1000.0 / (math.sqrt(3.0) * u)
    for anma in _ANMA:
        if anma >= ib:
            return _finite_float(anma)
    raise ValueError("akim salter dizisini asiyor")


def busbar_kesit(akim_a: float, yogunluk_a_mm2: float = 1.5) -> float:
    """Busbar kesiti, mm2. S=I/J. Bakir bara akim yogunlugu pratik
    kabul [STANDART-TEYIT: TS HD 60364, IEC 60364]; kisa devre dayanimi projede teyit edilir.
    """
    i = _finite_float(akim_a)
    j = _finite_float(yogunluk_a_mm2)
    if i <= 0 or j <= 0:
        raise ValueError("girisler pozitif olmali")
    return _finite_result(i / j, "bara kesiti")


def bakir_agirlik(kesit_mm2: float, uzunluk_m: float, damar: int = 3) -> float:
    """Kablo bakir agirligi, kg. m=kesit L damar 8.96/1000.

    Kesif/metraj pratigidir [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    s = _finite_float(kesit_mm2)
    l_m = _finite_float(uzunluk_m)
    n = _finite_int(damar, "damar")
    if s <= 0 or l_m < 0 or n <= 0:
        raise ValueError("girisler gecerli olmali")
    return _finite_result(s * l_m * n * 8.96 / 1000.0, "bakir agirlik")


def tava_doluluk(
    kablo_caplar_mm: list[float],
    tava_mm: float = 300.0,
    yukseklik_mm: float = 60.0,
    sinir: float = 0.4,
) -> float:
    """Kablo tavasi doluluk orani, %.

    sinir: izin verilen doluluk kesri (varsayilan %40). Bu sinir kod tarafinda
    uygulanir; asil kablo gruplama, isi dagilimi, montaj ve IEC 61537 uygunlugu
    proje/imalatci verileriyle ayrica kontrol edilmelidir.
    [STANDART-TEYIT: IEC 61537; baski/madde teyidi bekliyor]
    """
    caps = [_finite_float(c) for c in kablo_caplar_mm]
    if not caps or any(c <= 0 for c in caps):
        raise ValueError("cap listesi gecerli olmali")
    w = _finite_float(tava_mm)
    h = _finite_float(yukseklik_mm)
    lim = _finite_float(sinir)
    if (
        not all(math.isfinite(x) for x in (w, h, lim, *caps))
        or w <= 0
        or h <= 0
        or not (0 < lim <= 1.0)
    ):
        raise ValueError("tava olculeri ve sinir sonlu/gecerli olmali")
    kablo_alan = sum(math.pi * (c / 2.0) ** 2 for c in caps)
    doluluk = kablo_alan / (w * h)
    if doluluk > lim + 1e-12:
        raise ValueError(
            f"kablo tavasi dolulugu siniri asiyor: %{doluluk * 100.0:.2f} "
            f"> %{lim * 100.0:.2f}"
        )
    return doluluk * 100.0


def dedektor_sayisi(alan_m2: float, tip: str = "duman") -> int:
    """Dedektor adedi icin kaba alan on tahmini.

    60/30 m2 degerleri yalnizca degistirilebilir yazilim kabulleridir;
    EN 54-14'te tum projelere uygulanabilen sabit dedektor kapsama alanlari
    olarak yorumlanamaz. Tavan yuksekligi/geometrisi, kirisler, hava akisi,
    engeller, dedektor tipi ve ulusal uygulama kurallariyla yerlesim yapilmalidir.
    """
    a = _finite_float(alan_m2)
    if a <= 0:
        raise ValueError("alan pozitif olmali")
    tablo = {"duman": 60.0, "isinim": 30.0, "kombine": 60.0}
    key = str(tip).lower()
    if key not in tablo:
        raise ValueError("tip duman/isinim/kombine olmali")
    return int(math.ceil(a / tablo[key]))


def yangin_zon(alan_m2: float, zon_max_m2: float = 2000.0) -> int:
    """Yangin alarm zonu icin kaba alan bolmesi.

    2000 m2 varsayimi degistirilebilir bir on kabul olup tek basina EN 54-14
    uygunlugu veya zon tasarimi kaniti degildir. Cihaz/loop kapasitesi, kablo
    uzunlugu, kat/yangin bolmesi sinirlari ve alarm stratejisi kontrol edilmelidir.
    """
    a = _finite_float(alan_m2)
    z = _finite_float(zon_max_m2)
    if a <= 0 or z <= 0:
        raise ValueError("girisler pozitif olmali")
    return int(math.ceil(a / z))


def acil_aydinlatma(
    alan_m2: float, lux: float = 1.0, armatur_lumen: float = 300.0, sure_h: float = 3.0
) -> tuple[int, float]:
    """Acil aydinlatma: (armatur_adet, aku_sure_h).

    Aydinlik EN 1838 esasli pratik (kacis hatti 1 lx)
    [STANDART-TEYIT: EN 1838, EN 50172]; sure sinifi (1/3 h) projede secilir. Yalnizca alan/lumen oranindan armatür yeri, kacis yolu fotometrisi, uniformluk, engeller ve isaretleme tasarimi cikartilamaz.
    """
    a = _finite_float(alan_m2)
    e = _finite_float(lux)
    f = _finite_float(armatur_lumen)
    sure = _finite_float(sure_h)
    if a <= 0 or e <= 0 or f <= 0 or sure <= 0:
        raise ValueError("girisler pozitif olmali")
    return int(math.ceil(e * a / f)), sure


def motor_yol_verme(
    guc_kw: float,
    gerilim_v: float = 400.0,
    cosfi: float = 0.85,
    verim: float = 0.9,
    tip: str = "dogrudan",
) -> tuple[float, float]:
    """Motor yol verme: (anma_A, kalkis_A). Kalkis katsayisi: dogrudan
    7, yildiz-ucgen 2.5, soft-starter 3.5, surucu 1.5 yalnizca kaba
    tahmin katsayilaridir; standart tarafindan garanti edilmez. Kalkis akimi,
    moment-yuk egrisi, yol verici ayari ve koruma koordinasyonu motor/yol verici
    katalog verileriyle projede teyit edilmelidir.
    """
    p = _finite_float(guc_kw)
    u = _finite_float(gerilim_v)
    if p <= 0 or u <= 0:
        raise ValueError("guc ve gerilim pozitif olmali")
    if not (0 < _finite_float(cosfi) <= 1.0) or not (0 < _finite_float(verim) <= 1.0):
        raise ValueError("cosfi ve verim (0,1] araliginda olmali")
    katsayi = {"dogrudan": 7.0, "yildiz-ucgen": 2.5, "soft": 3.5, "surucu": 1.5}
    key = str(tip).lower()
    if key not in katsayi:
        raise ValueError("tip dogrudan/yildiz-ucgen/soft/surucu olmali")
    anma = (
        p * 1000.0 / (math.sqrt(3.0) * u * _finite_float(cosfi) * _finite_float(verim))
    )
    return anma, anma * katsayi[key]


def es_potansiyel(ana_kesit_mm2: float) -> float:
    """Es potansiyel baglanti kesiti, mm2. S/2, en az 6 mm2.

    IEC 60364-5-54 esasli pratik; ana topraklama barasi projede
    teyit edilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    s = _finite_float(ana_kesit_mm2)
    if s <= 0:
        raise ValueError("kesit pozitif olmali")
    return max(6.0, s / 2.0)


def data_limit(protokol: str = "ethernet") -> float:
    """Data hattina iliskin kaba uzunluk kabulleri, m.

    Ethernet/RS-485/USB/HDMI/fiber/KNX degerleri ayni standarda ait degildir;
    protokol surumu, hiz, kablo kategorisi, topoloji ve aktif cihazlar sonucu
    degistirir. Ozellikle HDMI ve fiber icin tek bir evrensel azami uzunluk yoktur.
    Bu tablo uygunluk siniri veya standart garantisi olarak kullanilamaz.
    """
    tablo = {
        "ethernet": 100.0,
        "rs485": 1200.0,
        "usb2": 5.0,
        "hdmi": 15.0,
        "fiber": 2000.0,
        "knx": 1000.0,
    }
    key = str(protokol).lower()
    if key not in tablo:
        raise ValueError("protokol ethernet/rs485/usb2/hdmi/fiber/knx olmali")
    return tablo[key]


def pano_isi(
    kayip_w: float, debi_m3h: Optional[float] = None, dt_k: float = 10.0
) -> tuple[float, float]:
    """Pano isi yuku ve fan: (kayip_kW, gerekli_debi_m3h).

    Q=P/(rho cp dT)*3600; rho=1.2 kg/m3, cp=1.005 kJ/(kg K).
    debi_m3h verilirse mevcut fan debisi kabul edilir ve yetersizse hata
    verilir; bu parametre artık sessizce yok sayılmaz. Hava yogunlugu ve
    sicaklik artisi tasarim kabulleridir; pano kayip dagilimi, IP derecesi,
    filtre kirlenmesi, rakim ve uretici isinma limitleri ayrica kontrol edilir.
    """
    p = _finite_float(kayip_w)
    dt = _finite_float(dt_k)
    if not math.isfinite(p) or not math.isfinite(dt) or p < 0 or dt <= 0:
        raise ValueError("kayip sonlu/non-negatif, dt sonlu/pozitif olmali")
    gerekli_debi = p / (1.2 * 1.005 * 1000.0 * dt) * 3600.0
    if debi_m3h is not None:
        mevcut_debi = _finite_float(debi_m3h)
        if not math.isfinite(mevcut_debi) or mevcut_debi < 0:
            raise ValueError("mevcut fan debisi sonlu ve negatif olmayan olmali")
        if mevcut_debi + 1e-9 < gerekli_debi:
            raise ValueError(
                f"mevcut fan debisi yetersiz: {mevcut_debi:.3f} < "
                f"{gerekli_debi:.3f} m3/h"
            )
    return _finite_result((p / 1000.0, gerekli_debi), "pano isi sonucu")


def talep_guc(
    kalemler_kw: Union[float, list[float]], eszaman: float = 0.7
) -> tuple[float, float]:
    """Talep guc, kW. Talep=kurulu*eszaman.

    Eszamanlilik katsayisi yuk tipine gore secilir, pratik kabul
    [STANDART-TEYIT: TS HD 60364, IEC 60364]; dagitim sirketi sarti projede teyit edilir.
    """
    if isinstance(kalemler_kw, (int, float)):
        kalemler = [_finite_float(kalemler_kw)]
    else:
        kalemler = [_finite_float(x) for x in kalemler_kw]
    if not kalemler or any(x < 0 for x in kalemler):
        raise ValueError("kalemler gecerli olmali")
    esz = _finite_float(eszaman)
    if not (0 < esz <= 1.0):
        raise ValueError("eszaman (0,1] araliginda olmali")
    kurulu = sum(kalemler)
    return kurulu, kurulu * esz


def enerji_tuketim(guc_kw: float, sure_h: float, adet: float = 1) -> float:
    """Enerji tuketimi, kWh. E=P t n (kesif/fatura onhesabi)."""
    p = _finite_float(guc_kw)
    t = _finite_float(sure_h)
    n = _finite_float(adet)
    if p < 0 or t < 0 or n <= 0:
        raise ValueError("girisler gecerli olmali")
    return _finite_result(p * t * n, "enerji tuketimi")
