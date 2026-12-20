"""Havalandirma hesaplari (docs/KATALOG.md 3. baslik, 12 hesap).

Dayanak adaylari: EN 16798-1:2019 (ic ortam tasarim girdileri),
EN 16798-3:2017 (konut-disi havalandirma sistemleri), ASHRAE 62.1
(ic hava kalitesi), VDI 2052 (mutfak egzozu) ve EN 12101-13:2022
(basinc farkli duman kontrol sistemleri). EN 13779 geri cekilmis ve
EN 16798 serisiyle degistirilmistir. Ulusal TS benimseme ve madde
teyidi [STANDART-TEYIT] kapsamindadir. Kisi basi debi ve pratik
katsayilar proje kabulu olup standart degeri olarak sunulmaz.

Eski duman_zonu() ve merdiven_basinc() fonksiyonlari yalnizca kaba
ön tahmindir. Yeni duman_plumu_debisi() serbest eksenel Heskestad
plumu ve belirli bir duman tabakasi arayuzunu; merdiven_basinc_senaryosu()
ise açik kapi akisi ile kapali kapi sizintisini ayri senaryolar halinde
hesaplar. Bunlar EN 12101 tasarim, kabul testi veya yangin muhendisligi
analizinin yerini tutmaz; duvar/köşe plumu, duman rezervuari, makeup air,
basinc tahliye, kapi açma kuvveti, kontrol ve yedeklilik ayrica tasarlanir.
"""

import math
from typing import Union

from mekanik_hesap._dogrulama import sonlu_hepsi


DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).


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


def duman_plumu_debisi(
    yangin_gucu_kw: Union[int, float],
    yangin_alani_m2: Union[int, float],
    arayuz_yuksekligi_m: Union[int, float],
    duman_sicakligi_c: Union[int, float],
    konvektif_pay: float = 0.7,
    basinc_pa: float = 101325.0,
) -> dict[str, float]:
    """Serbest eksenel yangın plumu kütle ve hacim debisi.

    Heskestad korelasyonu kullanılır. Yangın alanından eşdeğer çap
    D=sqrt(4A/pi), sanal başlangıç z0=0.083 Q^(2/5)-1.02D ve ortalama
    alev yüksekliği L=0.235 Q^(2/5)-1.02D hesaplanır (Q toplam HRR, kW).
    Alev üstünde m_dot=0.071 Qc^(1/3)(z-z0)^(5/3)+0.00192 Qc;
    alev bölgesinde m_dot=0.0056 Qc z/L. Qc=konvektif_pay*Q.
    Çıkış hacim debisi, verilen duman sıcaklığındaki ideal gaz yoğunluğuyla
    bulunur. Sonuç (kg/s, m3/h) model debisidir; fan seçimi değildir.

    Model yalnızca serbest, yaklaşık eksenel plumu temsil eder. Duvar/köşe
    plumu, yangın büyüme eğrisi, duman tabakası sıcaklık gelişimi, radyasyon,
    duman rezervuarı, yangın söndürme ve egzoz/makeup-air eşleştirmesi dahil
    değildir. Heskestad: NIST TN 1889 Vol.1, Eq. (3.15)-(3.17);
    ayrıca Heskestad plume correlation.
    """
    hrr = float(yangin_gucu_kw)
    area_fire = float(yangin_alani_m2)
    z = float(arayuz_yuksekligi_m)
    smoke_temp_k = float(duman_sicakligi_c) + 273.15
    fraction = float(konvektif_pay)
    pressure = float(basinc_pa)
    values = (hrr, area_fire, z, smoke_temp_k, fraction, pressure)
    if not sonlu_hepsi(*values):
        raise ValueError("Yangın ve plume girdileri sonlu olmalıdır")
    if hrr <= 0 or area_fire <= 0 or z <= 0 or smoke_temp_k <= 0 or pressure <= 0:
        raise ValueError(
            "HRR, alan, yükseklik, mutlak sıcaklık ve basınç pozitif olmalıdır"
        )
    if not (0 < fraction <= 1.0):
        raise ValueError("Konvektif pay (0,1] aralığında olmalıdır")

    diameter = math.sqrt(4.0 * area_fire / math.pi)
    q_conv = hrr * fraction
    virtual_origin = 0.083 * hrr**0.4 - 1.02 * diameter
    flame_height = 0.235 * hrr**0.4 - 1.02 * diameter

    if flame_height > 0 and z <= flame_height:
        mass_flow = 0.0056 * q_conv * z / flame_height
    else:
        effective_height = z - virtual_origin
        if effective_height <= 0:
            raise ValueError(
                "Plume arayüzü Heskestad sanal başlangıcının üzerinde olmalıdır"
            )
        mass_flow = (
            0.071 * q_conv ** (1.0 / 3.0) * effective_height ** (5.0 / 3.0)
            + 0.00192 * q_conv
        )

    smoke_density = pressure / (287.05 * smoke_temp_k)
    volume_flow = mass_flow / smoke_density * 3600.0
    return {
        "kitle_debisi_kg_s": mass_flow,
        "hacim_debisi_m3_h": volume_flow,
        "alev_yuksekligi_m": flame_height,
        "sanal_baslangic_m": virtual_origin,
        "duman_yogunlugu_kg_m3": smoke_density,
    }


def merdiven_basinc_senaryosu(
    acik_kapi_adet: int,
    acik_kapi_genislik_m: float,
    acik_kapi_yukseklik_m: float,
    acik_kapi_hiz_ms: float,
    kapali_kapi_adet: int,
    kapali_kapi_sizinti_alani_m2: float,
    hedef_basinc_pa: float,
    kapali_kapi_net_alan_m2: float,
    cd: float = 0.65,
    rho_kg_m3: float = 1.2,
    yedek_payi: float = 0.0,
) -> dict[str, float]:
    """Kapı durumu senaryosuyla merdiven basınçlandırma ön hesabı.

    Açık kapı debisi: N_open * W * H * v. Kapalı kapı kaçak debisi:
    N_closed * Cd * A_leak * sqrt(2*DeltaP/rho). İki debi toplanır;
    yedek_payi yalnızca son debiye uygulanır. Kapalı kapı başına basınç
    kuvveti DeltaP * net door area olarak raporlanır.

    Etkin kaçak alanı bir kapı için girilir. Açık/kapalı kapı adetleri,
    tasarım yangın senaryosundan seçilmelidir. EN 12101-13:2022 sistem
    tasarımı yerine geçmez; koridor/şaft kaçakları, relief damper, kapı
    kapatıcı/kol kuvveti, fan eğrisi, basınç kontrolü, açma-kapama geçişi,
    enerji yedekliliği ve kabul testleri dahil değildir.
    """
    open_count = int(acik_kapi_adet)
    closed_count = int(kapali_kapi_adet)
    open_width = float(acik_kapi_genislik_m)
    open_height = float(acik_kapi_yukseklik_m)
    open_velocity = float(acik_kapi_hiz_ms)
    leak_area = float(kapali_kapi_sizinti_alani_m2)
    pressure = float(hedef_basinc_pa)
    door_area = float(kapali_kapi_net_alan_m2)
    discharge = float(cd)
    density = float(rho_kg_m3)
    margin = float(yedek_payi)

    numeric = (
        open_width,
        open_height,
        open_velocity,
        leak_area,
        pressure,
        door_area,
        discharge,
        density,
        margin,
    )
    if not sonlu_hepsi(*numeric):
        raise ValueError("Kapı ve basınç girdileri sonlu olmalıdır")
    if open_count < 0 or closed_count < 0 or open_count + closed_count == 0:
        raise ValueError("En az bir açık veya kapalı kapı senaryoda bulunmalıdır")
    if open_count and (open_width <= 0 or open_height <= 0 or open_velocity <= 0):
        raise ValueError(
            "Açık kapı genişliği, yüksekliği ve tasarım hızı pozitif olmalıdır"
        )
    if closed_count and (leak_area <= 0 or door_area <= 0 or pressure <= 0):
        raise ValueError(
            "Kapalı kapı adedi varsa kaçak alanı, kapı alanı ve basınç pozitif olmalıdır"
        )
    if not (0 < discharge <= 1.0) or density <= 0 or margin < 0:
        raise ValueError(
            "Cd (0,1], yoğunluk pozitif ve yedek payı negatif olmayan olmalıdır"
        )

    open_flow = open_count * open_width * open_height * open_velocity * 3600.0
    leakage_flow = (
        closed_count
        * discharge
        * leak_area
        * math.sqrt(2.0 * pressure / density)
        * 3600.0
        if closed_count
        else 0.0
    )
    total_flow = open_flow + leakage_flow
    design_flow = total_flow * (1.0 + margin)
    door_pressure_force = pressure * door_area if closed_count else 0.0
    return {
        "acik_kapi_debisi_m3_h": open_flow,
        "kapali_kapi_kacak_debisi_m3_h": leakage_flow,
        "toplam_debi_m3_h": total_flow,
        "yedekli_fan_debisi_m3_h": design_flow,
        "kapali_kapi_basinc_kuvveti_N": door_pressure_force,
        "hedef_basinc_pa": pressure,
    }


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
