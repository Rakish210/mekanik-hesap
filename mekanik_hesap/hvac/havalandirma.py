"""Havalandirma hesaplari (KATALOG.md 3. baslik, 12 hesap).

Dayanak adaylari: EN 16798-1:2019 (ic ortam tasarim girdileri),
EN 16798-3:2017 (konut-disi havalandirma sistemleri), ASHRAE 62.1
(ic hava kalitesi), VDI 2052 (mutfak egzozu) ve EN 12101-13:2022
(basinc farkli duman kontrol sistemleri). EN 13779 geri cekilmis ve
EN 16798 serisiyle degistirilmistir. Ulusal TS benimseme ve madde
teyidi [STANDART-TEYIT] kapsamindadir. Kisi basi debi ve pratik
katsayilar proje kabulu olup standart degeri olarak sunulmaz.

Duman tahliyesi ve merdiven basinc landirmasi fonksiyonlari yalnizca
basit debi tahminleridir. Duman tabakasi, yangin senaryosu, kapi acilma
kuvveti, sizinti alanlari, basinc kademesi, fan/enerji yedekliligi ve
kontrol senaryolari hesaplanmaz; EN 12101 tasarimi yerine kullanilamaz.
"""

from typing import Union


def taze_hava(kisi: Union[int, float], qp_m3h: float = 30.0) -> float:
    """Taze hava debisi, m3/h. V = n*qp.

    qp varsayilani 30 m3/(h kisi) kaba on kabuludur; EN 16798-1:2019
    ic ortam kategorileri ve proje tasarim kosullariyla secilmelidir.
    Universal/standart zorunlu debi degildir [STANDART-TEYIT].
    """
    if float(kisi) <= 0 or float(qp_m3h) <= 0:
        raise ValueError("kisi ve birim debi pozitif olmali")
    return float(kisi) * float(qp_m3h)


def hava_degisim(hacim_m3: Union[int, float], ach: Union[int, float]) -> float:
    """Hava degisim debisi, m3/h. V = hacim*ACH."""
    if float(hacim_m3) <= 0 or float(ach) <= 0:
        raise ValueError("hacim ve ACH pozitif olmali")
    return float(hacim_m3) * float(ach)


def kanal_basinc_kaybi(
    uzunluk_m: Union[int, float],
    cap_m: Union[int, float],
    hiz_ms: Union[int, float],
    rho: float = 1.2,
    lamda: float = 0.02,
    zeta: float = 0.0,
) -> float:
    """Kanal basinc kaybi, Pa. Darcy-Weisbach: (lamda*L/D + zeta)*rho*V2/2."""
    l_m, d_m, v = float(uzunluk_m), float(cap_m), float(hiz_ms)
    if l_m < 0 or d_m <= 0 or v <= 0:
        raise ValueError("girisler gecerli olmali")
    return (float(lamda) * l_m / d_m + float(zeta)) * float(rho) * v * v / 2.0


def fan_gucu(
    debi_m3h: Union[int, float], dp_pa: Union[int, float], verim: float = 0.6
) -> float:
    """Fan mil gucu, kW. P = V*dP/eta."""
    debi, dp = float(debi_m3h), float(dp_pa)
    if debi <= 0 or dp < 0 or not (0 < float(verim) <= 1.0):
        raise ValueError("girisler gecerli olmali")
    return debi / 3600.0 * dp / float(verim) / 1000.0


def duman_zonu(
    alan_m2: Union[int, float], yukseklik_m: Union[int, float], ach: float = 6.0
) -> float:
    """Kaba egzoz debisi tahmini, m3/h; yangin/duman muhendisligi tasarimi degildir.

    ACH kabulu duman tabakasi ve yangin senaryosu hesabini temsil etmez.
    """
    if float(alan_m2) <= 0 or float(yukseklik_m) <= 0 or float(ach) <= 0:
        raise ValueError("girisler pozitif olmali")
    return float(alan_m2) * float(yukseklik_m) * float(ach)


def otopark_debi(arac_sayisi: Union[int, float], q_arac_m3h: float = 300.0) -> float:
    """Otopark havalandirmasi icin kaba on debi, m3/h.

    q_arac varsayilani standart degildir. CO/NO2 emisyonu, doluluk,
    trafik profili, algilama-kontrol stratejisi, jet fan akisi ve yangin
    senaryosu ayri tasarlanmalidir; proje/mevzuat kontrolu olmadan kullanilmaz.
    """
    if float(arac_sayisi) <= 0 or float(q_arac_m3h) <= 0:
        raise ValueError("girisler pozitif olmali")
    return float(arac_sayisi) * float(q_arac_m3h)


def davlumbaz_debi(uzunluk_m: Union[int, float], q_birim: float = 1000.0) -> float:
    """Mutfak davlumbaz egzoz debisi, m3/h. VDI 2052 esasli pratik."""
    if float(uzunluk_m) <= 0 or float(q_birim) <= 0:
        raise ValueError("girisler pozitif olmali")
    return float(uzunluk_m) * float(q_birim)


def siginak_debi(kisi: Union[int, float], qp_m3h: float = 10.0) -> float:
    """Siginak icin kaba kisi-basi debi tahmini, m3/h.

    10 m3/(h kisi) varsayilani siginak standardi veya mevzuat onayi degildir.
    Siginak yonetmeligi, korunma senaryosu, filtreleme, enerji/yedeklilik,
    pozitif/negatif basinc ve otonomi sartlari proje bazinda kontrol edilir.
    """
    if float(kisi) <= 0 or float(qp_m3h) <= 0:
        raise ValueError("girisler pozitif olmali")
    return float(kisi) * float(qp_m3h)


def merdiven_basinc(
    kapi_adet: Union[int, float], kapi_alan_m2: float = 2.0, hiz_ms: float = 1.0
) -> float:
    """Acik kapi kesitinden gecen kaba debi, m3/h. V = n*A*v.

    EN 12101-13:2022 basinc farkli sistemlerin tasarim/hesap standardi icin
    aday kaynaktir; EN 12101-6:2022 kit/bilesen sartlarini ele alir.
    Bu baginti yalnizca acik kapi hizini kullanir; kapali kapi sizintisi,
    hedef basinc, kapi acma kuvveti, basinc tahliye, fan secimi/yedekliligi
    ve kontrol senaryolari dahil degildir [STANDART-TEYIT].
    """
    if float(kapi_adet) <= 0 or float(kapi_alan_m2) <= 0 or float(hiz_ms) <= 0:
        raise ValueError("girisler pozitif olmali")
    return float(kapi_adet) * float(kapi_alan_m2) * float(hiz_ms) * 3600.0


def tuvalet_egzoz(
    klozet: int = 1, pisuvar: int = 0, q_klozet: float = 90.0, q_pisuvar: float = 50.0
) -> float:
    """Tuvalet/banyo egzoz debisi, m3/h. Pratik birim debi [STANDART-TEYIT: TS EN 13779, ASHRAE 62.1]."""
    if int(klozet) < 0 or int(pisuvar) < 0:
        raise ValueError("adetler negatif olamaz")
    return int(klozet) * float(q_klozet) + int(pisuvar) * float(q_pisuvar)


def endustriyel_egzoz(
    alan_m2: Union[int, float], v_capture_ms: Union[int, float]
) -> float:
    """Endustriyel egzoz debisi, m3/h. V = A*v_yakalama."""
    if float(alan_m2) <= 0 or float(v_capture_ms) <= 0:
        raise ValueError("girisler pozitif olmali")
    return float(alan_m2) * float(v_capture_ms) * 3600.0


def susturucu_kaybi(
    dp_katalog_pa: Union[int, float],
    v_tasarim_ms: Union[int, float],
    v_katalog_ms: Union[int, float],
) -> float:
    """Susturucu basinc kaybi, Pa. dP ~ v2 olcekleme (dinamik basinc)."""
    dp, v_t, v_k = (float(dp_katalog_pa), float(v_tasarim_ms), float(v_katalog_ms))
    if dp < 0 or v_t <= 0 or v_k <= 0:
        raise ValueError("girisler gecerli olmali")
    return dp * (v_t / v_k) ** 2
