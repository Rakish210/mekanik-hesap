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

from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    pozitif_tam_sayi,
    sonlu_sayi,
    sonuc_sonlu,
    tam_sayi,
)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).

def taze_hava(kisi: int | float, qp_m3h: float = 30.0) -> float:
    """Taze hava debisi, m3/h. V = n*qp."""
    people = pozitif_tam_sayi(kisi, "kisi")
    unit_flow = pozitif(qp_m3h, "qp_m3h")
    return sonuc_sonlu(people * unit_flow, "taze hava debisi")


def hava_degisim(hacim_m3: int | float, ach: int | float) -> float:
    """Hava degisim debisi, m3/h. V = hacim*ACH."""
    volume = pozitif(hacim_m3, "hacim_m3")
    rate = pozitif(ach, "ach")
    return sonuc_sonlu(volume * rate, "hava degisim debisi")


def kanal_basinc_kaybi(
    uzunluk_m: int | float,
    cap_m: int | float,
    hiz_ms: int | float,
    rho: float = 1.2,
    lamda: float = 0.02,
    zeta: float = 0.0,
) -> float:
    """Kanal basinc kaybi, Pa. Darcy-Weisbach: (lamda*L/D + zeta)*rho*V2/2."""
    length = negatif_olmayan(uzunluk_m, "uzunluk_m")
    diameter = pozitif(cap_m, "cap_m")
    velocity = pozitif(hiz_ms, "hiz_ms")
    density = pozitif(rho, "rho")
    friction = negatif_olmayan(lamda, "lamda")
    local_loss = negatif_olmayan(zeta, "zeta")
    result = (friction * length / diameter + local_loss) * density * velocity**2 / 2.0
    return sonuc_sonlu(result, "kanal basinc kaybi")


def fan_gucu(debi_m3h: int | float, dp_pa: int | float, verim: float = 0.6) -> float:
    """Fan mil gucu, kW. P = V*dP/eta."""
    flow = pozitif(debi_m3h, "debi_m3h")
    pressure = negatif_olmayan(dp_pa, "dp_pa")
    efficiency = sonlu_sayi(verim, "verim")
    if not (0 < efficiency <= 1.0):
        raise ValueError("verim (0,1] araliginda olmali")
    result = flow / 3600.0 * pressure / efficiency / 1000.0
    return sonuc_sonlu(result, "fan gucu")


def duman_zonu(
    alan_m2: int | float, yukseklik_m: int | float, ach: float = 6.0
) -> float:
    """Kaba egzoz debisi tahmini, m3/h; yangin/duman muhendisligi tasarimi degildir."""
    area = pozitif(alan_m2, "alan_m2")
    height = pozitif(yukseklik_m, "yukseklik_m")
    air_changes = pozitif(ach, "ach")
    return sonuc_sonlu(area * height * air_changes, "duman zonu debisi")


def otopark_debi(arac_sayisi: int | float, q_arac_m3h: float = 300.0) -> float:
    """Otopark havalandirmasi icin kaba on debi, m3/h."""
    vehicles = pozitif_tam_sayi(arac_sayisi, "arac_sayisi")
    unit_flow = pozitif(q_arac_m3h, "q_arac_m3h")
    return sonuc_sonlu(vehicles * unit_flow, "otopark debisi")


def davlumbaz_debi(uzunluk_m: int | float, q_birim: float = 1000.0) -> float:
    """Mutfak davlumbaz egzoz debisi, m3/h. VDI 2052 esasli pratik."""
    length = pozitif(uzunluk_m, "uzunluk_m")
    unit_flow = pozitif(q_birim, "q_birim")
    return sonuc_sonlu(length * unit_flow, "davlumbaz debisi")


def siginak_debi(kisi: int | float, qp_m3h: float = 10.0) -> float:
    """Siginak icin kaba kisi-basi debi tahmini, m3/h."""
    people = pozitif_tam_sayi(kisi, "kisi")
    unit_flow = pozitif(qp_m3h, "qp_m3h")
    return sonuc_sonlu(people * unit_flow, "siginak debisi")


def merdiven_basinc(
    kapi_adet: int | float, kapi_alan_m2: float = 2.0, hiz_ms: float = 1.0
) -> float:
    """Acik kapi kesitinden gecen kaba debi, m3/h. V = n*A*v."""
    doors = pozitif_tam_sayi(kapi_adet, "kapi_adet")
    area = pozitif(kapi_alan_m2, "kapi_alan_m2")
    velocity = pozitif(hiz_ms, "hiz_ms")
    return sonuc_sonlu(doors * area * velocity * 3600.0, "merdiven acik kapi debisi")


def duman_plumu_debisi(
    yangin_gucu_kw: int | float,
    yangin_alani_m2: int | float,
    arayuz_yuksekligi_m: int | float,
    duman_sicakligi_c: int | float,
    konvektif_pay: float = 0.7,
    basinc_pa: float = 101325.0,
) -> dict[str, float]:
    """Serbest eksenel yangin plumu kütle ve hacim debisi (Heskestad modeli)."""
    hrr = pozitif(yangin_gucu_kw, "yangin_gucu_kw")
    area_fire = pozitif(yangin_alani_m2, "yangin_alani_m2")
    z = pozitif(arayuz_yuksekligi_m, "arayuz_yuksekligi_m")
    smoke_temp_c = sonlu_sayi(duman_sicakligi_c, "duman_sicakligi_c")
    smoke_temp_k = sonuc_sonlu(smoke_temp_c + 273.15, "mutlak duman sicakligi")
    fraction = sonlu_sayi(konvektif_pay, "konvektif_pay")
    pressure = pozitif(basinc_pa, "basinc_pa")
    if smoke_temp_k <= 0:
        raise ValueError("Dumanin mutlak sicakligi pozitif olmali")
    if not (0 < fraction <= 1.0):
        raise ValueError("Konvektif pay (0,1] araliginda olmalidir")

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
                "Plume arayuzu Heskestad sanal baslangicinin uzerinde olmalidir"
            )
        mass_flow = (
            0.071 * q_conv ** (1.0 / 3.0) * effective_height ** (5.0 / 3.0)
            + 0.00192 * q_conv
        )

    smoke_density = pressure / (287.05 * smoke_temp_k)
    volume_flow = mass_flow / smoke_density * 3600.0
    return {
        "kitle_debisi_kg_s": sonuc_sonlu(mass_flow, "plume kitle debisi"),
        "hacim_debisi_m3_h": sonuc_sonlu(volume_flow, "plume hacim debisi"),
        "alev_yuksekligi_m": sonuc_sonlu(flame_height, "alev yuksekligi"),
        "sanal_baslangic_m": sonuc_sonlu(virtual_origin, "sanal baslangic"),
        "duman_yogunlugu_kg_m3": sonuc_sonlu(smoke_density, "duman yogunlugu"),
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
    """Kapı durumu senaryosuyla merdiven basınçlandırma ön hesabı."""
    open_count = tam_sayi(acik_kapi_adet, "acik_kapi_adet")
    closed_count = tam_sayi(kapali_kapi_adet, "kapali_kapi_adet")
    if open_count < 0 or closed_count < 0 or open_count + closed_count == 0:
        raise ValueError(
            (
                "Kapi adetleri negatif olmayan tam sayilar olmali; en az biri pozitif olmali"
            )
        )

    open_width = sonlu_sayi(acik_kapi_genislik_m, "acik_kapi_genislik_m")
    open_height = sonlu_sayi(acik_kapi_yukseklik_m, "acik_kapi_yukseklik_m")
    open_velocity = sonlu_sayi(acik_kapi_hiz_ms, "acik_kapi_hiz_ms")
    leak_area = sonlu_sayi(kapali_kapi_sizinti_alani_m2, "kapali_kapi_sizinti_alani_m2")
    pressure = sonlu_sayi(hedef_basinc_pa, "hedef_basinc_pa")
    door_area = sonlu_sayi(kapali_kapi_net_alan_m2, "kapali_kapi_net_alan_m2")
    discharge = sonlu_sayi(cd, "cd")
    density = pozitif(rho_kg_m3, "rho_kg_m3")
    margin = negatif_olmayan(yedek_payi, "yedek_payi")

    if open_count and (open_width <= 0 or open_height <= 0 or open_velocity <= 0):
        raise ValueError("Acik kapi genisligi, yuksekligi ve hizi pozitif olmalidir")
    if closed_count and (leak_area <= 0 or door_area <= 0 or pressure <= 0):
        raise ValueError(
            "Kapali kapi icin sizinti alani, kapi alani ve basinc pozitif olmalidir"
        )
    if not (0 < discharge <= 1.0):
        raise ValueError("Cd (0,1] araliginda olmalidir")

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
    values = {
        "acik_kapi_debisi_m3_h": open_flow,
        "kapali_kapi_kacak_debisi_m3_h": leakage_flow,
        "toplam_debi_m3_h": total_flow,
        "yedekli_fan_debisi_m3_h": design_flow,
        "kapali_kapi_basinc_kuvveti_N": door_pressure_force,
        "hedef_basinc_pa": pressure,
    }
    return {key: sonuc_sonlu(value, key) for key, value in values.items()}


def tuvalet_egzoz(
    klozet: int = 1, pisuvar: int = 0, q_klozet: float = 90.0, q_pisuvar: float = 50.0
) -> float:
    """Tuvalet/banyo egzoz debisi, m3/h."""
    wc_count = tam_sayi(klozet, "klozet")
    urinal_count = tam_sayi(pisuvar, "pisuvar")
    if wc_count < 0 or urinal_count < 0:
        raise ValueError("Cihaz adetleri negatif olamaz")
    wc_flow = negatif_olmayan(q_klozet, "q_klozet")
    urinal_flow = negatif_olmayan(q_pisuvar, "q_pisuvar")
    result = wc_count * wc_flow + urinal_count * urinal_flow
    return sonuc_sonlu(result, "tuvalet egzoz debisi")


def endustriyel_egzoz(alan_m2: int | float, v_capture_ms: int | float) -> float:
    """Endustriyel egzoz debisi, m3/h. V = A*v_yakalama."""
    area = pozitif(alan_m2, "alan_m2")
    velocity = pozitif(v_capture_ms, "v_capture_ms")
    return sonuc_sonlu(area * velocity * 3600.0, "endustriyel egzoz debisi")


def susturucu_kaybi(
    dp_katalog_pa: int | float,
    v_tasarim_ms: int | float,
    v_katalog_ms: int | float,
) -> float:
    """Susturucu basinc kaybi, Pa. dP ~ v2 olcekleme (dinamik basinc)."""
    dp = negatif_olmayan(dp_katalog_pa, "dp_katalog_pa")
    design_velocity = pozitif(v_tasarim_ms, "v_tasarim_ms")
    catalogue_velocity = pozitif(v_katalog_ms, "v_katalog_ms")
    result = dp * (design_velocity / catalogue_velocity) ** 2
    return sonuc_sonlu(result, "susturucu basinc kaybi")
