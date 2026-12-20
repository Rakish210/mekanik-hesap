"""Guc ve yuk hesaplari: guc ucgeni, kompanzasyon, jenerator, UPS, trafo, aydinlatma, motor yol verme, pano isi, talep ve enerji.

Dayanak: IEC 60831, TS EN 12464-1, IEC 60364. Tum fonksiyonlar on hesaptir."""

import math

from mekanik_hesap._dogrulama import sonlu_hepsi, sonlu_sayi, sonuc_kontrol

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).


def guc_ucgeni(
    p_kw: float | None = None,
    s_kva: float | None = None,
    q_kvar: float | None = None,
    cosfi: float | None = None,
) -> tuple[float, float, float, float]:
    """Aktif/gorunur/reaktif guc donusumu: (P_kW, S_kVA, Q_kVAr, cosfi).

    Verilen ikiden digerleri bulunur: S=kok(P2+Q2), cos=P/S.
    En az iki girdi verilmelidir.
    """
    vals = [p_kw, s_kva, q_kvar, cosfi]
    if sum(v is not None for v in vals) < 2:
        raise ValueError("en az iki girdi verilmelidir")
    p = sonlu_sayi(p_kw) if p_kw is not None else None
    s = sonlu_sayi(s_kva) if s_kva is not None else None
    q = sonlu_sayi(q_kvar) if q_kvar is not None else None
    c = sonlu_sayi(cosfi) if cosfi is not None else None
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
            sonlu_sayi(supplied, name), calculated, rel_tol=1e-9, abs_tol=1e-9
        ):
            raise ValueError(f"verilen {name} degeri diger girdilerle tutarsiz")
    return sonuc_kontrol((p, s, q, c), "guc ucgeni")


def kompanzasyon(p_kw: float, cos_mevcut: float, cos_hedef: float = 0.95) -> float:
    """Kompanzasyon gucu, kVAr. Qc=P(tan1-tan2). IEC 60831 esasli.

    Hedef guc katsayisi dagitim sirketi sartina gore secilir
    (or. 0.95); kademe sayisi pano projesine aittir.
    """
    p = sonlu_sayi(p_kw)
    c1, c2 = sonlu_sayi(cos_mevcut), sonlu_sayi(cos_hedef)
    if p <= 0:
        raise ValueError("guc pozitif olmali")
    if not (0 < c1 < 1.0) or not (0 < c2 <= 1.0):
        raise ValueError("cos degerleri (0,1] araliginda olmali")
    if c2 <= c1:
        raise ValueError("hedef cos mevcuttan buyuk olmali")
    t1 = math.sqrt(1.0 - c1 * c1) / c1
    t2 = math.sqrt(1.0 - c2 * c2) / c2
    return sonuc_kontrol(p * (t1 - t2), "kompanzasyon gucu")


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
    p = sonlu_sayi(kurulu_kw)
    esz = sonlu_sayi(eszaman)
    cosf = sonlu_sayi(cosfi)
    pay = sonlu_sayi(kalkis_payi)
    if p <= 0 or not (0 < esz <= 1.0) or pay <= 0:
        raise ValueError("girisler gecerli olmali")
    if not (0 < cosf <= 1.0):
        raise ValueError("cosfi (0,1] araliginda olmali")
    return sonuc_kontrol(p * esz * pay / cosf, "jenerator gucu")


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
    s = sonlu_sayi(yuk_va)
    t = sonlu_sayi(otonomi_dk)
    ver = sonlu_sayi(verim)
    v = sonlu_sayi(aku_v)
    n = sonlu_sayi(hucre)
    if not sonlu_hepsi(s, t, ver, v, n):
        raise ValueError("UPS/akü girdileri sonlu sayılar olmalıdır")
    if s <= 0 or t <= 0 or v <= 0 or n <= 0 or not n.is_integer():
        raise ValueError(
            "yük, süre, akü gerilimi pozitif; seri akü sayısı pozitif tam sayı olmalıdır"
        )
    if not (0 < ver <= 1.0):
        raise ValueError("verim (0,1] aralığında olmalıdır")
    ups = s * 1.25 / 1000.0
    ah = s * (t / 60.0) / (v * n * ver)
    return sonuc_kontrol((ups, ah), "UPS/aku sonucu")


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


def trafo_gucu(kurulu_kva: float, talep: float = 0.7) -> float:
    """Trafo gucu, kVA. Ihtiyac=kurulu*talep; bir ust standart secilir.

    Talep katsayisi yuk etudune aittir [STANDART-TEYIT: TS HD 60364, IEC 60364].
    """
    k = sonlu_sayi(kurulu_kva)
    t = sonlu_sayi(talep)
    if k <= 0 or not (0 < t <= 1.0):
        raise ValueError("girisler gecerli olmali")
    ihtiyac = k * t
    for guc in _TRAFO:
        if guc >= ihtiyac:
            return sonlu_sayi(guc)
    raise ValueError("guc trafo dizisini asiyor")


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
    a = sonlu_sayi(alan_m2)
    e = sonlu_sayi(lux)
    f = sonlu_sayi(lamba_lumen)
    uf, mf = sonlu_sayi(kullanim), sonlu_sayi(bakim)
    if a <= 0 or e <= 0 or f <= 0:
        raise ValueError("alan, lux ve lumen pozitif olmali")
    if not (0 < uf <= 1.0) or not (0 < mf <= 1.0):
        raise ValueError("katsayilar (0,1] araliginda olmali")
    return int(math.ceil(e * a / (f * uf * mf)))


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
    p = sonlu_sayi(guc_kw)
    u = sonlu_sayi(gerilim_v)
    if p <= 0 or u <= 0:
        raise ValueError("guc ve gerilim pozitif olmali")
    if not (0 < sonlu_sayi(cosfi) <= 1.0) or not (0 < sonlu_sayi(verim) <= 1.0):
        raise ValueError("cosfi ve verim (0,1] araliginda olmali")
    katsayi = {"dogrudan": 7.0, "yildiz-ucgen": 2.5, "soft": 3.5, "surucu": 1.5}
    key = str(tip).lower()
    if key not in katsayi:
        raise ValueError("tip dogrudan/yildiz-ucgen/soft/surucu olmali")
    anma = p * 1000.0 / (math.sqrt(3.0) * u * sonlu_sayi(cosfi) * sonlu_sayi(verim))
    return anma, anma * katsayi[key]


def pano_isi(
    kayip_w: float, debi_m3h: float | None = None, dt_k: float = 10.0
) -> tuple[float, float]:
    """Pano isi yuku ve fan: (kayip_kW, gerekli_debi_m3h).

    Q=P/(rho cp dT)*3600; rho=1.2 kg/m3, cp=1.005 kJ/(kg K).
    debi_m3h verilirse mevcut fan debisi kabul edilir ve yetersizse hata
    verilir; bu parametre artık sessizce yok sayılmaz. Hava yogunlugu ve
    sicaklik artisi tasarim kabulleridir; pano kayip dagilimi, IP derecesi,
    filtre kirlenmesi, rakim ve uretici isinma limitleri ayrica kontrol edilir.
    """
    p = sonlu_sayi(kayip_w)
    dt = sonlu_sayi(dt_k)
    if not sonlu_hepsi(p) or not sonlu_hepsi(dt) or p < 0 or dt <= 0:
        raise ValueError("kayip sonlu/non-negatif, dt sonlu/pozitif olmali")
    gerekli_debi = p / (1.2 * 1.005 * 1000.0 * dt) * 3600.0
    if debi_m3h is not None:
        mevcut_debi = sonlu_sayi(debi_m3h)
        if not sonlu_hepsi(mevcut_debi) or mevcut_debi < 0:
            raise ValueError("mevcut fan debisi sonlu ve negatif olmayan olmali")
        if mevcut_debi + 1e-9 < gerekli_debi:
            raise ValueError(
                f"mevcut fan debisi yetersiz: {mevcut_debi:.3f} < "
                f"{gerekli_debi:.3f} m3/h"
            )
    return sonuc_kontrol((p / 1000.0, gerekli_debi), "pano isi sonucu")


def talep_guc(
    kalemler_kw: float | list[float], eszaman: float = 0.7
) -> tuple[float, float]:
    """Talep guc, kW. Talep=kurulu*eszaman.

    Eszamanlilik katsayisi yuk tipine gore secilir, pratik kabul
    [STANDART-TEYIT: TS HD 60364, IEC 60364]; dagitim sirketi sarti projede teyit edilir.
    """
    if isinstance(kalemler_kw, int | float):
        kalemler = [sonlu_sayi(kalemler_kw)]
    else:
        kalemler = [sonlu_sayi(x) for x in kalemler_kw]
    if not kalemler or any(x < 0 for x in kalemler):
        raise ValueError("kalemler gecerli olmali")
    esz = sonlu_sayi(eszaman)
    if not (0 < esz <= 1.0):
        raise ValueError("eszaman (0,1] araliginda olmali")
    kurulu = sum(kalemler)
    return kurulu, kurulu * esz


def enerji_tuketim(guc_kw: float, sure_h: float, adet: float = 1) -> float:
    """Enerji tuketimi, kWh. E=P t n (kesif/fatura onhesabi)."""
    p = sonlu_sayi(guc_kw)
    t = sonlu_sayi(sure_h)
    n = sonlu_sayi(adet)
    if p < 0 or t < 0 or n <= 0:
        raise ValueError("girisler gecerli olmali")
    return sonuc_kontrol(p * t * n, "enerji tuketimi")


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
