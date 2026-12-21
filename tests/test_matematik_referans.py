"""Matematiksel referans testleri (yol haritasi adim 8a).

Her beklenen deger, kaynak bagintinin koddan AYRI olarak yazilmis ifadesiyle
elle hesaplanmistir. Bu testler standart teyidi degildir; yalnizca formulun
kodda dogru uygulandigini ve birimlerin tutarli oldugunu gosterir.
"""

from __future__ import annotations

import math
import warnings

import pytest

from mekanik_hesap import elektrik_hesap as el
from mekanik_hesap import gaz as gz
from mekanik_hesap import medikal as med
from mekanik_hesap import temiz_oda as to
from mekanik_hesap import yangin as yg
from mekanik_hesap.asansor.asansor import sefer_suresi, tasiyabilirlik
from mekanik_hesap.basincli_hava.basincli_hava import (
    basinc_kaybi as hava_basinc_kaybi,
)
from mekanik_hesap.basincli_hava.basincli_hava import (
    boru_capi as hava_boru_capi,
)
from mekanik_hesap.basincli_hava.basincli_hava import (
    kurutucu_secimi,
    tank_hacmi,
)
from mekanik_hesap.ek import baca_cekis, gurultu, yagmur_3d
from mekanik_hesap.ek.sismik_aski import max_aski_mesafe
from mekanik_hesap.gunes import gunes
from mekanik_hesap.hvac import havalandirma as hv
from mekanik_hesap.hvac import iklimlendirme as ik
from mekanik_hesap.hvac import isitma as ist
from mekanik_hesap.su import havuz, sihhi

REL = 1e-9


def near(a, b, rel=1e-6, abs_=1e-9):
    assert a == pytest.approx(b, rel=rel, abs=abs_)


# --------------------------------------------------------------- asansor
def test_sefer_suresi_rtt_formulu():
    # RTT = 2*H/v + S*t_kapi; H = 10*3.5, S = 2*10/3
    near(sefer_suresi(10, 3.5, 1.0, 10.0), 2 * 35 / 1.0 + (20 / 3) * 10.0)


def test_tasiyabilirlik_bagintisi():
    # C = 300 * P / RTT, P = kabin*doluluk
    near(tasiyabilirlik(15, 164.9, 13.1 / 15), 300 * 13.1 / 164.9)


# --------------------------------------------------------------- basincli hava
def test_tank_hacmi_ornegi():
    # V = Q * t * Patm / dP = 1 m3/min * 2 min * 1 bar / 5 bar = 0.4 m3 = 400 L
    near(tank_hacmi(1.0, 5.0, 2.0, 1.0), 400.0)


def test_boru_capi_serbest_hava_donusumu():
    # Q_hat = (100/3600) * 1.01325/8 ; d = sqrt(4 Q/(pi v))
    q = (100 / 3600) * 1.01325 / 8
    near(hava_boru_capi(100, 10.0, 8.0), math.sqrt(4 * q / (math.pi * 10)) * 1000)


def test_basinc_kaybi_izotermal_denklemi_cozumu():
    """Bagimsiz cozum: p1^2-p2^2 = K*(fL/D + 2 ln(p1/p2)), K = m^2 R T / A^2."""
    L, dmm, qn, p1b, f = 100.0, 50.0, 400.0, 8.0, 0.02
    r, t, pref = 287.05, 293.15, 101325.0
    m = pref / (r * t) * qn / 3600.0
    d = dmm / 1000.0
    a = math.pi * d * d / 4.0
    p1 = p1b * 1e5
    k = m * m * r * t / (a * a)

    def g(p2):  # sifir olan kok; kucuk fark icin pozitif/negatif isaret
        return (p1 * p1 - p2 * p2) - k * (f * L / d + 2.0 * math.log(p1 / p2))

    lo, hi = p1 * (1 - 1e-9), p1 * 0.05
    # g(lo) < 0 (kucuk fark), g(hi) > 0 -> ilk isaret degisimi
    assert g(lo) < 0 < g(hi)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if g(mid) < 0:
            lo = mid
        else:
            hi = mid
    p2 = 0.5 * (lo + hi)
    expected_bar = (p1 - p2) / 1e5
    near(hava_basinc_kaybi(L, dmm, qn, p1b, f), expected_bar, rel=1e-6)


def test_kurutucu_secimi_kapasite():
    near(kurutucu_secimi(100.0, 0.15), 115.0)


# --------------------------------------------------------------- ek
def test_baca_capi_ust_yuvarlama():
    d = math.sqrt(4 * (3600 / 3600) / math.pi / 4.0) * 1000  # 564.19 mm
    assert baca_cekis.baca_capi(3600, 4.0) == math.ceil(d / 10) * 10


def test_yogusma_esikleri():
    assert baca_cekis.yogusma_kontrol(50.0, "dogalgaz")[0] is True
    assert baca_cekis.yogusma_kontrol(60.0, "dogalgaz")[0] is False


def test_fan_guc_duzeyi_logaritmik_formul():
    near(
        gurultu.fan_guc_duzeyi(3600.0, 500.0),
        10 * math.log10(3600.0) + 20 * math.log10(500.0) - 8.0,
    )


def test_nc_karsilastir_donusumu():
    hedef, uygun, _ = gurultu.nc_karsilastir(40.0, "ofis")
    assert hedef == 35 and uygun is True  # NC ~ dBA - 7 = 33 <= 35
    hedef, uygun, _ = gurultu.nc_karsilastir(45.0, "ofis")
    assert hedef == 35 and uygun is False  # NC ~ 38 > 35


def test_kanal_degerlendirme_sinirlari():
    assert gurultu.kanal_degerlendirme(2.0)[0] == "sessiz"
    assert gurultu.kanal_degerlendirme(4.0)[0] == "kabul"
    assert gurultu.kanal_degerlendirme(6.0)[0] == "gurultulu"


def test_max_aski_mesafe_tablo_erisimi():
    assert max_aski_mesafe(15) > 0


def test_cati_debisi_birim_donusumu():
    # Q [L/s] = A [m2] * i [mm/h] / 3600
    near(yagmur_3d.cati_debisi(100.0, 150.0), 100 * 150 / 3600)


# --------------------------------------------------------------- elektrik
def test_guc_ucgeni_pisagor():
    p, s, q, c = el.guc_ucgeni(p_kw=8.0, s_kva=10.0)
    near(q, 6.0)
    near(c, 0.8)


def test_kompanzasyon_tan_farki():
    t1 = 0.75  # tan(acos 0.8)
    t2 = math.sqrt(1 - 0.95**2) / 0.95
    near(el.kompanzasyon(100.0, 0.8, 0.95), 100 * (t1 - t2))


def test_enerji_tuketimi():
    near(el.enerji_tuketim(10.0, 5.0, 2.0), 100.0)


def test_yuk_akimi_1f_3f():
    near(el.yuk_akimi(10000.0, 400.0, 1, 0.8), 10000 / (400 * 0.8))
    near(el.yuk_akimi(10000.0, 400.0, 3, 0.8), 10000 / (math.sqrt(3) * 400 * 0.8))


def test_gerilim_dusumu_yuzde():
    rho = 0.0225
    x = 8e-5
    cosf = 0.8
    sinf = math.sqrt(1 - cosf**2)
    du = math.sqrt(3) * 20 * 100 * (rho * cosf / 10 + x * sinf)
    near(el.gerilim_dusumu(20.0, 100.0, 10.0, 400.0, 3, cosf), du / 400 * 100)


def test_bakir_agirlik():
    # m = S[mm2] * L[m] * n * 8.96 g/cm3 -> kg : 10*100*3*8.96/1000
    near(el.bakir_agirlik(10.0, 100.0, 3), 26.88)


def test_tava_doluluk_alani():
    area = 2 * math.pi * (10 / 2) ** 2
    near(el.tava_doluluk([10.0, 10.0], 300.0, 60.0, 0.4), area / (300 * 60) * 100)


def test_busbar_kesit():
    near(el.busbar_kesit(100.0, 1.5), 100 / 1.5)


def test_topraklama_cubugu_dwight():
    rho, L, d = 100.0, 3.0, 0.016
    expected = rho / (2 * math.pi * L) * (math.log(8 * L / d) - 1)
    near(el.topraklama_cubugu(rho, L, 16.0), expected)


def test_paratoner_yaricapi():
    near(el.paratoner_yaricap(30.0, 45.0), math.sqrt(2 * 45 * 30 - 30**2))


def test_es_potansiyel_alt_siniri():
    assert el.es_potansiyel(10.0) == 6.0
    near(el.es_potansiyel(25.0), 12.5)


def test_yangin_zon_ve_dedektor():
    assert el.yangin_zon(5000.0, 2000.0) == 3
    assert el.dedektor_sayisi(130.0, "duman") == 3
    assert el.dedektor_sayisi(130.0, "isinim") == 5


def test_aydinlatma_armatur():
    assert el.aydinlatma_armatur(100.0, 500.0, 3000.0, 0.6, 0.8) == math.ceil(
        500 * 100 / (3000 * 0.6 * 0.8)
    )


def test_motor_yol_verme_akimlari():
    anma, kalkis = el.motor_yol_verme(10.0, 400.0, 0.85, 0.9, "dogrudan")
    near(anma, 10000 / (math.sqrt(3) * 400 * 0.85 * 0.9))
    near(kalkis, anma * 7.0)


def test_pano_isi_debisi():
    kw, debi = el.pano_isi(1000.0, None, 10.0)
    near(kw, 1.0)
    near(debi, 1000 / (1.2 * 1.005 * 1000 * 10) * 3600)


def test_talep_guc_toplami():
    kurulu, talep = el.talep_guc([10.0, 20.0, 30.0], 0.7)
    near(kurulu, 60.0)
    near(talep, 42.0)


def test_jenerator_gucu():
    near(el.jenerator_gucu(100.0, 0.7, 0.8, 1.25), 100 * 0.7 * 1.25 / 0.8)


def test_ups_secimi_aku():
    ups, ah = el.ups_secimi(1000.0, 15.0, 0.9, 12.0, 32.0)
    near(ups, 1.25)
    near(ah, 1000 * (15 / 60) / (12 * 32 * 0.9))


def test_acil_aydinlatma_armatur():
    adet, sure = el.acil_aydinlatma(1000.0, 1.0, 300.0, 3.0)
    assert adet == math.ceil(1000 / 300) and sure == 3.0


def test_data_limit_tablo():
    assert el.data_limit("ethernet") == 100.0


# --------------------------------------------------------------- gaz
def test_ttt_toplam_ornegi():
    toplam, detay = gz.ttt_toplam([(1.0, 2), (2.5, 3)])
    near(toplam, 9.5)
    assert detay == [2.0, 7.5]


def test_hbk_hiz_referans_donusum():
    # Q_gaz = Q_n * (p_ref/P) * (T_gaz/T_ref); V = Q_gaz/(pi D^2/4)
    d = 0.05
    area = math.pi * d * d / 4
    q_act = 100 * (1.01325 / 4) * (288.15 / 273.15) / 3600
    near(gz.hbk_hiz(100, 4, 50), q_act / area, rel=1e-4)


def test_isil_genlesme_formulu():
    near(gz.isil_genlesme(10.0, 1.2e-5, 50.0), 0.006)


def test_konsol_pmax_aritmetigi():
    # kaynak katsayisi teyit edilmedi; yalnizca aritmetik kontrol
    near(gz.konsol_pmax(1.0, 10.0, 2.0, 1.0), 885 * 1 * 10 / (2 * 1))


def test_gaz_yogunlugu_ideal():
    near(gz.gaz_yogunlugu(21.0), 1.293 * 0.6 * (1013.25 + 21.0) / 1013.25)


def test_gaz_boru_capi_ve_kayip_zarfi():
    # d = sqrt(K Q / (P v)); K = 378.04 (varsayilan)
    p_bar = (1013.25 + 21) / 1000
    d = math.sqrt(378.04 * 100 / (p_bar * 6.0))
    assert d < 80  # 78.06 mm -> bir ust standart dizin 80 mm
    assert gz.boru_capi(100, 21, 6.0) == 80.0


def test_konsol_guvenlik_karsilastirmasi():
    assert gz.konsol_guvenli_mi(100.0, 4425.0) is True
    assert gz.konsol_guvenli_mi(5000.0, 4425.0) is False


def test_havalandirma_menfezi_ve_baca_kesiti():
    near(gz.havalandirma_menfezi(10.0, 3.0), 30.0)
    near(gz.baca_kesiti(10.0, 0.5), 5.0)


def test_alarm_zonu_yukari_yuvarlama():
    assert gz.alarm_zonu(9, 4) == 3


def test_sayac_secimi_tablo_siniri():
    assert gz.sayac_secimi(6.0) == "G4"
    assert gz.sayac_secimi(6.1) == "G6"


# --------------------------------------------------------------- gunes
def test_gunes_kolektor_ve_enerji():
    near(gunes.kolektor_alan(10.0, 4.5, 0.45), 10 / (4.5 * 0.45))
    near(gunes.gunluk_enerji(4, 50.0, 10.0, 60.0), 200 * 1.161 * 50 / 1000)


def test_gunes_boyler_pompa_genlesme():
    near(gunes.gunes_boyler(300.0, 0.6), 180.0)
    near(gunes.solar_pompa(10.0, 30.0), 300.0)
    ve = 1000 * 0.00043 * 80 * 1.3
    near(gunes.solar_genlesme(1000.0, 10.0, 90.0, 1.5, 3.0, 1.3), ve * 4 / 1.5)


def test_geri_odeme():
    near(gunes.geri_odeme(10000.0, 2000.0, 2.0), 2.5)


# --------------------------------------------------------------- hvac
def test_havalandirma_debileri():
    near(hv.taze_hava(10, 30.0), 300.0)
    near(hv.hava_degisim(100.0, 6.0), 600.0)
    near(hv.duman_zonu(100.0, 3.0, 6.0), 1800.0)
    near(hv.otopark_debi(10, 300.0), 3000.0)
    near(hv.siginak_debi(20, 10.0), 200.0)
    near(hv.merdiven_basinc(2, 2.0, 1.0), 2 * 2.0 * 1.0 * 3600)
    near(hv.tuvalet_egzoz(2, 1, 90.0, 50.0), 230.0)
    near(hv.endustriyel_egzoz(2.0, 0.5), 3600.0)
    near(hv.susturucu_kaybi(100.0, 10.0, 5.0), 400.0)


def test_kanal_basinc_kaybi_darcy():
    near(hv.kanal_basinc_kaybi(10.0, 0.2, 5.0), (0.02 * 10 / 0.2) * 1.2 * 25 / 2)


def test_fan_gucu_birim_donusumu():
    # 1 m3/s * 500 Pa / 0.6 = 833.3 W = 0.8333 kW
    near(hv.fan_gucu(3600.0, 500.0, 0.6), 0.8333333333, rel=1e-6)


def test_duman_plumu_kutle_akisi_arac():
    """Heskestad ifadesi, bagimsiz yazilmis; yalnizca aritmetik kontrol."""
    q = 1000.0
    a = 4.0
    z = 5.0
    dia = math.sqrt(4 * a / math.pi)
    z0 = 0.083 * q**0.4 - 1.02 * dia
    lf = 0.235 * q**0.4 - 1.02 * dia
    qc = 0.7 * q
    if z <= lf:
        m = 0.0056 * qc * z / lf
    else:
        m = 0.071 * qc ** (1 / 3) * (z - z0) ** (5 / 3) + 0.00192 * qc
    out = hv.duman_plumu_debisi(q, a, z, 20.0, 0.7)
    near(out["kitle_debisi_kg_s"], m)


def test_merdiven_basinc_senaryosu_kacak():
    out = hv.merdiven_basinc_senaryosu(1, 1.0, 2.0, 1.0, 1, 0.001, 50.0, 1.5)
    leak = 0.65 * 0.001 * math.sqrt(2 * 50 / 1.2) * 3600
    near(out["kapali_kapi_kacak_debisi_m3_h"], leak)
    near(out["acik_kapi_debisi_m3_h"], 7200.0)


# --------------------------------------------------------------- iklimlendirme
def test_iklimlendirme_toplamlari():
    near(ik.sogutma_yuku([100.0, 200.0], 0.1), 330.0)
    assert ik.fancoil_secimi(5000.0, [3000.0, 5000.0, 8000.0], 1.1) == 8000.0
    near(ik.santral_debi(10.0, 8.0), 10 * 3600 / (1.206 * 8.0), rel=1e-3)
    near(ik.vrf_dagilimi([10.0, 20.0], 0.9), 27.0)
    near(ik.chiller_kapasite(100.0, 0.1), 110.0)
    qrej, debi = ik.kule_kapasite(100.0, 20.0, 5.0)
    near(qrej, 120.0)
    near(debi, 120.0 / (1.161 * 5.0))
    near(ik.nem_miktari(1000.0, 2.0, 1.2), 2.4)
    assert ik.soguk_su_boru(10.0, 1.5) == 50
    assert ik.kondens_drenaj(5.0) == 20
    assert ik.kondens_drenaj(100.0) == 40
    alan, cap = ik.kanal_kesiti(3600.0, 5.0)
    near(alan, 0.2)
    near(cap, math.sqrt(4 * 0.2 / math.pi) * 1000)
    assert ik.menfez_adet(1000.0, 300.0) == 4
    near(ik.taze_hava_orani(200.0, 1000.0), 20.0)


# --------------------------------------------------------------- isitma
def test_isi_kaybi_mahal_bilesenleri():
    toplam, iletim, hav = ist.isi_kaybi_mahal([(0.5, 20.0)], 100.0, 0.5, 20.0, -5.0)
    near(iletim, 0.5 * 20 * 25.0)
    near(hav, 0.34 * 100 * 0.5 * 25.0)
    near(toplam, iletim + hav)


def test_isitma_secimleri():
    assert ist.radyator_secimi(1000.0, 150.0, 1.15) == 8
    assert ist.yerden_isitma_hatve(60.0) == 20
    assert ist.yerden_isitma_hatve(120.0) == 10
    near(ist.devre_debisi(11610.0, 8.0), 1.25)
    assert ist.boru_capi(1.0, 1.0) == 20


def test_pompa_ve_genlesme():
    debi, basma = ist.pompa_isitma(11.61, 20.0, 30.0)
    near(debi, 0.5)
    near(basma, 30.0 / 9.807)
    near(ist.genlesme_tanki(100.0, 10.0, 90.0, 1.5, 3.0), 3.44 * 4 / 1.5)


def test_kazan_ve_baca_cekisi():
    near(ist.kazan_kapasitesi(100.0, 0.15, 10.0), 125.0)
    rd = 353 / (273.15 + 10)
    rb = 353 / (273.15 + 200)
    near(ist.baca_cekisi(10.0, 10.0, 200.0), 9.81 * 10 * (rd - rb))


def test_vana_kv_ve_otorite():
    near(ist.balans_kv(10.0, 1.0), 10.0)
    kvs, ok = ist.uc_yollu_kvs(10.0, 0.5, 0.5)
    near(kvs, 10 / math.sqrt(0.5))
    assert ok is True


def test_esanjor_ve_lmtd():
    near(ist.esanjor_kapasite(10.0, 60.0, 50.0), 10 * 1.161 * 10)
    a, b = 50.0, 30.0
    near(ist.lmtd(100.0, 50.0, 70.0, 40.0), (a - b) / math.log(a / b))


def test_yakit_ve_yalitim():
    near(ist.yakit_tuketimi(100.0, 10.0, 0.9, 1.0), 100 * 3600 / (10 * 0.9))
    near(ist.yalitim_kalinligi(0.5, 0.04, 0.17), 0.04 * (2 - 0.17))


def test_zon_debi_dagilimi():
    toplam, oranlar, debiler = ist.zon_debi_dagilimi([10.0, 30.0], 8.0)
    near(toplam, 40.0)
    near(oranlar[0], 0.25)
    near(debiler[1], 30 * 1000 / (1161 * 8))


# --------------------------------------------------------------- medikal
def test_medikal_debiler():
    near(med.oksijen_debi([(10, 2), (20, 1)], 0.3), 12.0)
    toplam, adet = med.manifold_ihtiyaci(10.0, 7.0, 50.0, 200.0)
    near(toplam, 70.0)
    assert adet == 7
    near(med.vakum_kapasitesi(10, 40.0, 0.3), 120.0)
    near(med.medikal_hava_debisi(10, 50.0, 0.3), 150.0)
    # Bağımsız sayısal referans: 60 L/dk = 0,001 m³/s, v=8 m/s.
    # d = sqrt(4Q/(pi*v)) = 12,6156626101 mm.
    near(med.medikal_boru_capi(60.0, 8.0), 12.6156626101)
    assert med.zon_vana(45, 20) == (45, 3)


# --------------------------------------------------------------- su
def test_havuz_hesaplari():
    near(havuz.havuz_hacim(25, 10, 1.5), 375.0)
    near(havuz.devir_debisi(375.0, 6.0), 62.5)
    assert havuz.filtre_pompa(60.0, 30.0) == (60.0, 2.0)
    near(havuz.havuz_isitma(375.0, 10.0, 24.0), 375 * 1.161 * 10 / 24)
    near(havuz.kapali_havuz_havalandirma(100.0, 10.0), 1000.0)


def test_sihhi_hesaplari():
    near(sihhi.cihaz_toplam_debi([("lavabo", 2)]), 0.2)
    d = math.sqrt(4 * 0.001 / math.pi / 1.5) * 1000
    assert sihhi.temiz_su_boru_capi(1.0, 1.5) == 32
    assert d < 32
    basma_m, bar = sihhi.hidrofor(5.0, 10.0, 3.0, 2.0)[1:]
    near(basma_m, 33.4)
    near(bar, 33.4 / 10.2)
    near(sihhi.su_deposu(100.0, 150.0, 2.0), 30000.0)
    assert sihhi.pis_su_boru_cap(3.0) == 125.0
    near(sihhi.yagmur_suyu(100.0, 150.0), 100 * 150 / 3600)
    near(sihhi.yag_tutucu(2.0, 3.0), 360.0)
    near(sihhi.fosseptik(10, 1.0, 120.0), 1200.0)
    near(
        sihhi.dalgic_pompa(10.0, 20.0, 0.6), 1000 * 9.81 * (10 / 3600) * 20 / 0.6 / 1000
    )
    near(sihhi.sicak_su_sirkulasyon(11.61, 5.0), 2.0)
    hacim, guc = sihhi.boyler(10, 50.0, 10.0, 60.0, 2.0)
    near(hacim, 500.0)
    near(guc, 500 * 1.161 * 50 / 1000 / 2)
    near(sihhi.yumusatma(10.0, 30.0, 5.0, 8.0, 50.0), 10 * 8 * 25 / 50 * 1000)
    assert sihhi.basinc_dusurucu_kademe(10.0, 1.0, 2.5) == 3
    g, d, z = sihhi.bahce_sulama(100.0, 5.0, 2.0, 2)
    near(g, 0.5)
    near(d, 0.25)
    near(z, 0.125)


# --------------------------------------------------------------- temiz oda
def test_temiz_oda_debi_ve_limit():
    near(to.ach_debi(100.0, 20.0), 2000.0)
    near(to.sinif_debisi(100.0, "ISO7"), 6000.0)
    assert to.iso_ust_limit(5, 0.5) == 3520
    assert to.iso_ust_limit(6, 0.5) == 35200
    # Formul E.1: Cn = 10^N (0.1/D)^2.08, 0.25 um; 3 anlamli hane
    raw = 10**7 * (0.1 / 0.25) ** 2.08
    near(to.iso_ust_limit(7, 0.25), float(f"{raw:.3g}"), rel=1e-9)
    assert to.ornek_nokta(2000.0) == math.ceil(27 * 2000 / 1000)


def test_temiz_oda_kacak_ve_yuk():
    q = 0.65 * 0.01 * math.sqrt(2 * 12.5 / 1.2) * 3600
    near(to.basinc_kacak_debi(0.01, 12.5, 1.2, 0.65), q)
    near(to.hepa_sayisi(2500.0, 1000.0), 3.0)
    duy, giz = to.isi_nem_yuku(1000.0, 5.0, 2.0)
    near(duy, 1.2 * 1.005 * (1000 / 3600) * 5)
    near(giz, 1.2 * (1000 / 3600) * 0.002 * 2500)


def test_maco_formulu():
    near(to.maco(10.0, 20.0, 100.0, guvenlik=1000.0), 10 * 100 * 1e6 / (1000 * 20))
    near(
        to.maco_yuzey_limiti(10.0, 20.0, 100.0, 5.0, 1000.0),
        10 * 100 * 1e6 / (1000 * 20) / 5,
    )


# --------------------------------------------------------------- yangin
def test_hazen_williams_formulu():
    q = 360 / 3600
    d = 0.1
    expected = 10.67 * 100 * q**1.852 / (120**1.852 * d**4.871)
    near(yg.hazen_williams_kayip(100.0, 360.0, 100.0, 120), expected)


def test_sprinkler_debi_ve_zon():
    near(yg.sprinkler_debi(80.0, 1.0), 80.0)
    near(yg.sprinkler_debi(115.0, 4.0), 230.0)
    debi, adet = yg.sprinkler_zon(100.0, 5.0, 12.0)
    near(debi, 500.0)
    assert adet == 9


def test_dolap_ve_hidrant():
    near(yg.dolap_debi(3, 100.0, 2), 200.0)
    toplam, basinc = yg.hidrant_hatti(2, 1900.0, 100.0, 100.0, 10.0, c_hazen=120)
    q = 1900 * 0.06
    kayip = 10.67 * 100 * (q / 3600) ** 1.852 / (120**1.852 * 0.1**4.871)
    near(basinc, 10.0 + kayip + 700000 / (1000 * 9.80665))


def test_pompa_su_deposu():
    ana, basma, jokey = yg.pompa_secimi(114.0, 80.0, 0.01)
    near(jokey, 1.14)
    near(yg.su_deposu(114.0, 60.0), 114.0)


def test_gazli_sondurme_ve_kopuk():
    near(yg.fm200(100.0, 8.7, 0.1373, 30.0, 60.0)[0], 100 * 8.7 / (0.1373 * 91.3))
    assert yg.fm200(100.0, 8.7, 0.1373, 30.0, 60.0)[1] == 2
    near(yg.novec1230(100.0, 5.6, 0.0733), 100 * 5.6 / (0.0733 * 94.4))
    near(yg.co2_miktar(100.0, 0.6), 60.0)
    near(yg.kopuk_konsantresi(100.0, 6.5, 15.0, 0.03), 292.5)
    with pytest.raises(ValueError):
        yg.co2_miktar(100.0)


def test_varsayim_uyarisi_fm200():
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        yg.fm200(100.0)
    assert any(issubclass(x.category, RuntimeWarning) for x in w)


# --------------------------------------------------------------- sismik / koruma
def test_tbdy_donanim_yuku_denklemleri():
    """TBDY 2018 Eq. 6.1: F = m*A*Be/Re ; Eq. 6.5: Fmin = 0.3*m*I*SDS*g."""
    from mekanik_hesap.ek.sismik_aski import tbdy_donanim_yuku

    m, a, sds, imp = 100.0, 5.0, 1.0, 1.0
    be, re = 2.5, 6.0  # sac_metal_hvac (Tablo 6.2)
    out = tbdy_donanim_yuku(m, "sabit", "sac_metal_hvac", a, sds, imp)
    f_hes = m * a * be / re
    f_min = 0.3 * m * imp * sds * 9.80665
    near(out["yatay_hesap_N"], f_hes)
    near(out["yatay_alt_sinir_N"], f_min)
    near(out["yatay_tasarim_N"], max(f_hes, f_min))
    near(out["agirlik_N"], m * 9.80665)
    # Askı tipi baglanti: 1.4 W
    out_a = tbdy_donanim_yuku(m, "aski")
    near(out_a["yatay_hesap_N"], 1.4 * m * 9.80665)


def test_elektrik_koruma_degerleri():
    assert el.sigorta_secimi(16.0) == 16.0  # tablo: 16 A >= 16 A
    assert el.sigorta_secimi(17.0) == 20.0
    # Ib = 1000 kVA / (sqrt3 * 400 V) = 1443.4 A -> ilk standart salter 1600 A
    assert el.salter_ayari(1000.0, 400.0) == 1600.0
    assert el.kacak_akim("priz") == 30.0
    assert el.topraklama_elektrot(100.0, 10.0) == 10
    # ihtiyac = 1000 * 0.7 = 700 kVA -> ilk trafo 800 kVA
    assert el.trafo_gucu(1000.0, 0.7) == 800.0


# --------------------------------------------------------------- tablo aramalari
def test_kablo_kesit_tablo_siniri():
    # Kapasite tablosu: ilk kesit, akimi tasiyabilen en kucuk kesittir.
    assert el.kablo_kesit(40.0) == 10.0  # 10 mm2: 46 A
    assert el.kablo_kesit(47.0) == 16.0  # 16 mm2: 62 A
    with pytest.raises(ValueError):
        el.kablo_kesit(1e6)


def test_yagmur_boru_capi_tablo_monoton():
    from mekanik_hesap.ek import yagmur_3d as y

    caps = [y.yagmur_boru_capi(q) for q in (0.5, 2.0, 5.0, 10.0, 20.0, 25.0)]
    assert caps == sorted(caps)
    with pytest.raises(ValueError):
        y.yagmur_boru_capi(30.0)


def test_gazli_miktar_formulu_dogrudan():
    from mekanik_hesap.yangin import _gazli_miktar

    # W = V*C / (S*(100-C))
    near(_gazli_miktar(100.0, 8.7, 0.1373), 100 * 8.7 / (0.1373 * 91.3))


# --------------------------------------------------------------- fiziksel invaryantlar
def test_gaz_basinc_kaybi_fiziksel_sinirlar():
    # Basinc kaybi debiyle artar ve besleme basincini asamaz.
    dp1 = gz.basinc_kaybi(100.0, 20.0, 100.0, 21.0)
    dp2 = gz.basinc_kaybi(100.0, 40.0, 100.0, 21.0)
    assert 0 < dp1 < dp2
    with pytest.raises(ValueError):
        gz.basinc_kaybi(500.0, 2000.0, 100.0, 21.0)


def test_gaz_basinc_kaybi_mean_yogunluk_referansi():
    # Dusuk basincli dagitimda giris-yogunlugu yaklasimi, ayri bir
    # mean-yogunluk cozumuyle %0,4'ten az farklidir (L=300, Q=50, DN100, 21 mbar).
    ref = 1.0937
    near(gz.basinc_kaybi(300.0, 50.0, 100.0, 21.0), ref, rel=5e-3)


def test_darcy_debi_bagimliligi_fiziksel_aralik():
    # dP ~ f(Re) * Q^2; f turbulansta Re ile azalir (f ~ Re^-0.25), bu yuzden
    # 2 kat debide artis 2^1.75 ~ 3,36 ile 4 (sabit f) arasinda kalmali.
    a = gz.basinc_kaybi(200.0, 20.0, 100.0, 50.0)
    b = gz.basinc_kaybi(200.0, 40.0, 100.0, 50.0)
    assert 2**1.7 < b / a < 4.0


def test_fan_guc_duzeyi_birim_esdegerligi():
    q_h, p = 3600.0, 500.0
    m3h_form = gurultu.fan_guc_duzeyi(q_h, p)
    m3s_form = 10 * math.log10(q_h / 3600.0) + 20 * math.log10(p) + 27.56
    near(m3h_form, m3s_form, abs_=0.01)


def test_hazen_kayip_debi_monoton():
    a = yg.hazen_williams_kayip(100.0, 100.0, 100.0, 120)
    b = yg.hazen_williams_kayip(100.0, 200.0, 100.0, 120)
    assert b > a > 0


def test_duman_plumu_yukseklikle_artar():
    lo = hv.duman_plumu_debisi(1000.0, 4.0, 6.0, 20.0, 0.7)["kitle_debisi_kg_s"]
    hi = hv.duman_plumu_debisi(1000.0, 4.0, 12.0, 20.0, 0.7)["kitle_debisi_kg_s"]
    assert hi > lo > 0
