"""isitma, lejyonella, sihhi ve water modulleri: formul ve dogrulama testleri.

Beklenen degerler ilgili fonksiyon gövdesindeki formulden elle hesaplanmistir.
Bu testler regresyon ve girdi-denetim kapsamini saglar; standart teyidi
degildir (bkz. docs/STANDART-TEYIT.md).
"""

import math
import unittest

from mekanik_hesap import water
from mekanik_hesap.ek import lejyonella
from mekanik_hesap.hvac import isitma
from mekanik_hesap.su import sihhi

_SU = 1.161  # kWh/(m3*K) su omzullu isi (isitma modulu ile ayni)


class TestIsitmaFormul(unittest.TestCase):
    def test_radyator_secimi(self):
        # 1000 W * 1.15 = 1150 W; 1150 / 200 = 5.75 -> 6 dilim
        self.assertEqual(isitma.radyator_secimi(1000.0, 200.0), 6)
        with self.assertRaises(ValueError):
            isitma.radyator_secimi(1000.0, 0.0)

    def test_yerden_isitma_hatve_kademeleri(self):
        self.assertEqual(isitma.yerden_isitma_hatve(40.0), 30)
        self.assertEqual(isitma.yerden_isitma_hatve(60.0), 20)
        self.assertEqual(isitma.yerden_isitma_hatve(90.0), 15)
        self.assertEqual(isitma.yerden_isitma_hatve(120.0), 10)
        with self.assertRaises(ValueError):
            isitma.yerden_isitma_hatve(0.0)

    def test_boru_capi(self):
        # 10 m3/h = 0.002778 m3/s; D = sqrt(4 Q / (pi v)) = 59.5 mm -> 65 mm
        self.assertEqual(isitma.boru_capi(10.0, 1.0), 65.0)
        with self.assertRaises(ValueError):
            isitma.boru_capi(0.0, 1.0)

    def test_pompa_isitma(self):
        debi, basma_mss = isitma.pompa_isitma(100.0, dt_k=20.0, kayip_kpa=30.0)
        self.assertAlmostEqual(debi, 100.0 / (_SU * 20.0), places=9)
        self.assertAlmostEqual(basma_mss, 30.0 / 9.807, places=9)
        with self.assertRaises(ValueError):
            isitma.pompa_isitma(100.0, dt_k=0.0)

    def test_genlesme_tanki(self):
        # Ve = 1000 * 0.00043 * 80 = 34.4 L; V = Ve * (pmaks+1) / (pmaks-pmin)
        v = isitma.genlesme_tanki(1000.0, 10.0, 90.0, 1.5, 3.0)
        self.assertAlmostEqual(v, 34.4 * 4.0 / 1.5, places=6)
        with self.assertRaises(ValueError):
            isitma.genlesme_tanki(1000.0, 10.0, 90.0, 3.0, 1.5)

    def test_baca_cekisi(self):
        rho_dis = 353.0 / (273.15 + 10.0)
        rho_baca = 353.0 / (273.15 + 200.0)
        self.assertAlmostEqual(
            isitma.baca_cekisi(10.0, 10.0, 200.0), 9.81 * 10.0 * (rho_dis - rho_baca)
        )
        with self.assertRaises(ValueError):
            isitma.baca_cekisi(0.0, 10.0, 200.0)

    def test_uc_yollu_kvs_otorite(self):
        _, yeterli = isitma.uc_yollu_kvs(10.0, 0.5, 0.5, otorite_min=0.5)
        self.assertTrue(yeterli)  # otorite = 0.5 / (0.5 + 0.5) = 0.5
        _, yetersiz = isitma.uc_yollu_kvs(10.0, 0.5, 2.0, otorite_min=0.5)
        self.assertFalse(yetersiz)  # otorite = 0.2
        with self.assertRaises(ValueError):
            isitma.uc_yollu_kvs(10.0, 0.5, None)
        with self.assertRaises(ValueError):
            isitma.uc_yollu_kvs(10.0, 0.5, 0.5, otorite_min=1.5)

    def test_esanjor_kapasite(self):
        # 10 m3/h * 1.161 * (80 - 60) = 232.2 kW
        self.assertAlmostEqual(isitma.esanjor_kapasite(10.0, 80.0, 60.0), 232.2)
        with self.assertRaises(ValueError):
            isitma.esanjor_kapasite(10.0, 60.0, 60.0)

    def test_lmtd(self):
        self.assertAlmostEqual(isitma.lmtd(80.0, 60.0, 60.0, 40.0), 20.0)  # a == b
        self.assertAlmostEqual(
            isitma.lmtd(80.0, 60.0, 70.0, 40.0), (20.0 - 30.0) / math.log(20.0 / 30.0)
        )
        with self.assertRaises(ValueError):
            isitma.lmtd(60.0, 60.0, 70.0, 40.0)

    def test_yakit_tuketimi(self):
        # 100 kW * 3600 * 1 saat / (36000 kJ/birim * 0.9)
        self.assertAlmostEqual(
            isitma.yakit_tuketimi(100.0, 36000.0), 360000.0 / 32400.0
        )
        with self.assertRaises(ValueError):
            isitma.yakit_tuketimi(100.0, 36000.0, verim=0.0)

    def test_yalitim_kalinligi(self):
        # r = 1/0.25 - 0.17 = 3.83; d = 0.04 * 3.83
        self.assertAlmostEqual(isitma.yalitim_kalinligi(0.25, 0.04), 0.04 * 3.83)
        with self.assertRaises(ValueError):
            isitma.yalitim_kalinligi(10.0, 0.04)


class TestLejyonellaFormul(unittest.TestCase):
    def test_risk_skoru_bilesenleri(self):
        skor, _ = lejyonella.risk_skoru(35.0, 1.0, 0.5)
        self.assertEqual(skor, 40.0)
        skor, _ = lejyonella.risk_skoru(22.0, 4.0, 1.5)
        self.assertEqual(skor, 20.0 + 15.0 + 15.0)
        skor, _ = lejyonella.risk_skoru(55.0, 10.0, 3.0)
        self.assertEqual(skor, 10.0 + 30.0 + 30.0)

    def test_risk_skoru_ust_sinir_ve_sifir(self):
        self.assertEqual(lejyonella.risk_skoru(35.0, 10.0, 5.0)[0], 100.0)
        self.assertEqual(lejyonella.risk_skoru(70.0, 0.0, 0.0)[0], 0.0)

    def test_risk_skoru_hata(self):
        with self.assertRaises(ValueError):
            lejyonella.risk_skoru(35.0, -1.0, 0.0)


class TestSihhiFormul(unittest.TestCase):
    def test_cihaz_toplam_debi(self):
        ad, debi = next(iter(sihhi.CIHAZ_DEBI.items()))
        self.assertAlmostEqual(sihhi.cihaz_toplam_debi([(ad, 2)]), 2 * debi)
        with self.assertRaises(ValueError):
            sihhi.cihaz_toplam_debi([("olmayan_cihaz", 1)])
        with self.assertRaises(ValueError):
            sihhi.cihaz_toplam_debi([(ad, -1)])

    def test_temiz_su_boru_capi(self):
        # 10 L/s = 0.01 m3/s; D = sqrt(4Q/(pi v)) = 92.1 mm -> 100 mm
        self.assertEqual(sihhi.temiz_su_boru_capi(10.0, 1.5), 100.0)
        with self.assertRaises(ValueError):
            sihhi.temiz_su_boru_capi(0.0)

    def test_pis_su_boru_cap_kademeleri(self):
        self.assertEqual(sihhi.pis_su_boru_cap(2.0), 110.0)
        self.assertEqual(sihhi.pis_su_boru_cap(5.0), 125.0)
        self.assertEqual(sihhi.pis_su_boru_cap(10.0), 160.0)
        self.assertEqual(sihhi.pis_su_boru_cap(20.0), 200.0)
        with self.assertRaises(ValueError):
            sihhi.pis_su_boru_cap(0.0)

    def test_yag_tutucu(self):
        self.assertAlmostEqual(sihhi.yag_tutucu(2.0, 3.0), 2.0 * 3.0 * 60.0)
        with self.assertRaises(ValueError):
            sihhi.yag_tutucu(0.0)

    def test_dalgic_pompa(self):
        # 1000 * 9.81 * (10/3600) * 20 / 0.6 / 1000 kW
        self.assertAlmostEqual(
            sihhi.dalgic_pompa(10.0, 20.0, 0.6), 9.81 * (10.0 / 3600.0) * 20.0 / 0.6
        )
        with self.assertRaises(ValueError):
            sihhi.dalgic_pompa(10.0, 20.0, 0.0)

    def test_sicak_su_sirkulasyon(self):
        self.assertAlmostEqual(
            sihhi.sicak_su_sirkulasyon(10.0, 5.0), 10.0 / (1.161 * 5.0)
        )
        with self.assertRaises(ValueError):
            sihhi.sicak_su_sirkulasyon(10.0, 0.0)

    def test_boyler(self):
        hacim, guc = sihhi.boyler(10.0, 50.0, 10.0, 60.0, 2.0)
        self.assertAlmostEqual(hacim, 500.0)
        self.assertAlmostEqual(guc, 500.0 * 1.161 * 50.0 / 1000.0 / 2.0)
        with self.assertRaises(ValueError):
            sihhi.boyler(0.0)

    def test_basinc_dusurucu_kademe(self):
        # ceil(ln(10/1) / ln(2.5)) = ceil(2.51) = 3
        self.assertEqual(sihhi.basinc_dusurucu_kademe(10.0, 1.0, 2.5), 3)
        self.assertEqual(sihhi.basinc_dusurucu_kademe(1.0, 2.0, 2.5), 1)
        with self.assertRaises(ValueError):
            sihhi.basinc_dusurucu_kademe(10.0, 1.0, 1.0)

    def test_bahce_sulama(self):
        gunluk, debi, zon_debi = sihhi.bahce_sulama(100.0, 5.0, 2.0, 2)
        self.assertAlmostEqual(gunluk, 0.5)
        self.assertAlmostEqual(debi, 0.25)
        self.assertAlmostEqual(zon_debi, 0.125)
        with self.assertRaises(ValueError):
            sihhi.bahce_sulama(100.0, 5.0, 2.0, 0)


class TestWaterInterpolasyon(unittest.TestCase):
    def test_doygunluk_basinci_tablo_noktalari(self):
        for i in range(1, len(water._T) - 1):
            with self.subTest(t=water._T[i]):
                self.assertAlmostEqual(
                    water.sat_pressure(water._T[i]), water._PSAT[i], places=6
                )

    def test_doygunluk_basinci_aralik_ici_monoton(self):
        self.assertLess(water.sat_pressure(10.0), water.sat_pressure(50.0))

    def test_lin_dogrusal_interpolasyon(self):
        ys = [float(i) for i in range(len(water._T))]  # ys[i] = i
        orta = (water._T[2] + water._T[3]) / 2.0
        self.assertAlmostEqual(water._lin(orta, ys), 2.5)
        self.assertEqual(water._lin(water._T[-1] + 1.0, ys), ys[-1])


class TestGasKullanimdanKaldirma(unittest.TestCase):
    def test_gas_shim_uyari_uretir(self):
        import importlib
        import sys
        import warnings

        sys.modules.pop("mekanik_hesap.gas", None)
        with warnings.catch_warnings(record=True) as kayitlar:
            warnings.simplefilter("always")
            importlib.import_module("mekanik_hesap.gas")
        self.assertTrue(
            any(issubclass(k.category, DeprecationWarning) for k in kayitlar)
        )

    def test_paket_gas_olmadan_yuklenir(self):
        import mekanik_hesap

        self.assertNotIn("gas", mekanik_hesap.__all__)
