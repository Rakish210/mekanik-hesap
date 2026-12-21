"""Elektrik arayuz hesaplari: dogrulama dallari ve formul testleri.

Beklenen degerler ilgili fonksiyon gövdesindeki formulden elle hesaplanmistir.
Bu testler regresyon ve girdi-denetim kapsamini saglar; standart teyidi
degildir (bkz. docs/STANDART-TEYIT.md).
"""

import math
import unittest

from mekanik_hesap.elektrik_hesap import (
    aydinlatma_armatur,
    bakir_agirlik,
    dedektor_sayisi,
    enerji_tuketim,
    es_potansiyel,
    gerilim_dusumu,
    guc_ucgeni,
    jenerator_gucu,
    kablo_kesit,
    kompanzasyon,
    motor_yol_verme,
    pano_isi,
    salter_ayari,
    sigorta_secimi,
    talep_guc,
    tava_doluluk,
    topraklama_elektrot,
    trafo_gucu,
    ups_secimi,
    yangin_zon,
    yuk_akimi,
)


class TestElektrikFormul(unittest.TestCase):
    def test_yuk_akimi_fazlar(self):
        self.assertAlmostEqual(
            yuk_akimi(10000.0, 400.0, 3, 0.8), 10000.0 / (math.sqrt(3) * 400.0 * 0.8)
        )
        self.assertAlmostEqual(yuk_akimi(1000.0, 230.0, 1, 1.0), 1000.0 / 230.0)
        with self.assertRaises(ValueError):
            yuk_akimi(1000.0, 230.0, 2)

    def test_guc_ucgeni(self):
        self.assertEqual(guc_ucgeni(p_kw=3.0, q_kvar=4.0), (3.0, 5.0, 4.0, 0.6))
        with self.assertRaises(ValueError):
            guc_ucgeni(p_kw=3.0)
        with self.assertRaises(ValueError):
            guc_ucgeni(p_kw=6.0, s_kva=5.0)

    def test_kablo_kesit_kademe(self):
        self.assertEqual(kablo_kesit(10.0), 1.5)
        self.assertEqual(kablo_kesit(16.0), 2.5)
        with self.assertRaises(ValueError):
            kablo_kesit(1000.0)

    def test_gerilim_dusumu_uzunlukla_artar(self):
        kisa = gerilim_dusumu(20.0, 50.0, 6.0)
        uzun = gerilim_dusumu(20.0, 100.0, 6.0)
        self.assertAlmostEqual(uzun, 2 * kisa, places=6)
        with self.assertRaises(ValueError):
            gerilim_dusumu(20.0, 100.0, 6.0, faz=2)

    def test_sigorta_secimi(self):
        self.assertEqual(sigorta_secimi(10.0), 10.0)
        with self.assertRaises(ValueError):
            sigorta_secimi(0.0)
        with self.assertRaises(ValueError):
            sigorta_secimi(10.0, tasima_akim_a=5.0)

    def test_topraklama_elektrot(self):
        self.assertEqual(topraklama_elektrot(100.0, 10.0), 10)
        self.assertEqual(topraklama_elektrot(100.0, 3.0), 34)
        with self.assertRaises(ValueError):
            topraklama_elektrot(0.0, 10.0)

    def test_aydinlatma_armatur(self):
        # ceil(500 * 100 / (10000 * 0.5 * 0.8)) = ceil(12.5) = 13
        self.assertEqual(aydinlatma_armatur(100.0, 500.0, 10000.0, 0.5, 0.8), 13)
        with self.assertRaises(ValueError):
            aydinlatma_armatur(100.0, 500.0, 10000.0, 0.0, 0.8)

    def test_kompanzasyon(self):
        t1 = math.sqrt(1.0 - 0.7**2) / 0.7
        t2 = math.sqrt(1.0 - 0.95**2) / 0.95
        self.assertAlmostEqual(kompanzasyon(100.0, 0.7, 0.95), 100.0 * (t1 - t2))
        with self.assertRaises(ValueError):
            kompanzasyon(100.0, 0.95, 0.7)

    def test_jenerator_gucu(self):
        # 100 * 0.7 * 1.25 / 0.8 = 109.375
        self.assertAlmostEqual(jenerator_gucu(100.0), 109.375)
        with self.assertRaises(ValueError):
            jenerator_gucu(100.0, cosfi=0.0)

    def test_ups_secimi(self):
        ups, ah = ups_secimi(1000.0)
        self.assertAlmostEqual(ups, 1.25)
        self.assertAlmostEqual(ah, 250.0 / (12.0 * 32.0 * 0.9), places=6)
        with self.assertRaises(ValueError):
            ups_secimi(1000.0, verim=2.0)
        with self.assertRaises(ValueError):
            ups_secimi(1000.0, hucre=0.0)

    def test_trafo_ve_salter(self):
        self.assertEqual(trafo_gucu(1000.0, 0.7), 800.0)
        ib = 1000.0 * 1000.0 / (math.sqrt(3) * 400.0)
        self.assertEqual(salter_ayari(1000.0, 400.0), 1600.0)
        self.assertGreaterEqual(salter_ayari(1000.0, 400.0), ib)
        with self.assertRaises(ValueError):
            trafo_gucu(0.0, 0.7)

    def test_bakir_agirlik(self):
        self.assertAlmostEqual(bakir_agirlik(10.0, 100.0, 3), 26.88)
        with self.assertRaises(ValueError):
            bakir_agirlik(0.0, 100.0, 3)

    def test_tava_doluluk_yuzde(self):
        # iki kablo 10 mm: alan 2*pi*5^2; tava 300x60; sonuc yuzde
        beklenen = 2 * math.pi * 25.0 / (300.0 * 60.0) * 100.0
        self.assertAlmostEqual(tava_doluluk([10.0, 10.0]), beklenen, places=9)
        with self.assertRaises(ValueError):
            tava_doluluk([200.0] * 10)

    def test_dedektor_ve_yangin_zon(self):
        self.assertEqual(dedektor_sayisi(120.0), 2)
        self.assertEqual(dedektor_sayisi(100.0, "isinim"), 4)
        self.assertEqual(yangin_zon(5000.0), 3)
        with self.assertRaises(ValueError):
            dedektor_sayisi(100.0, "bilinmeyen")
        with self.assertRaises(ValueError):
            yangin_zon(0.0)

    def test_motor_yol_verme(self):
        anma, kalkis = motor_yol_verme(10.0, 400.0, 0.85, 0.9, "dogrudan")
        self.assertAlmostEqual(anma, 10000.0 / (math.sqrt(3) * 400.0 * 0.85 * 0.9))
        self.assertAlmostEqual(kalkis, anma * 7.0)
        _, yildiz = motor_yol_verme(10.0, 400.0, 0.85, 0.9, "yildiz-ucgen")
        self.assertAlmostEqual(yildiz, anma * 2.5)
        with self.assertRaises(ValueError):
            motor_yol_verme(10.0, 400.0, 0.85, 0.9, "yanlis")

    def test_es_potansiyel(self):
        self.assertEqual(es_potansiyel(4.0), 6.0)
        self.assertEqual(es_potansiyel(20.0), 10.0)
        with self.assertRaises(ValueError):
            es_potansiyel(0.0)

    def test_pano_isi_debi_yeterliligi(self):
        p_kw, debi_gerekli = pano_isi(1000.0, dt_k=10.0)
        self.assertAlmostEqual(p_kw, 1.0)
        self.assertAlmostEqual(
            debi_gerekli, 1000.0 / (1.2 * 1.005 * 1000.0 * 10.0) * 3600.0
        )
        self.assertIsNotNone(pano_isi(1000.0, debi_m3h=1000.0, dt_k=10.0))
        with self.assertRaises(ValueError):
            pano_isi(1000.0, debi_m3h=100.0, dt_k=10.0)

    def test_talep_ve_enerji(self):
        self.assertEqual(talep_guc([10.0, 20.0], 0.7), (30.0, 21.0))
        self.assertEqual(talep_guc(10.0), (10.0, 7.0))
        with self.assertRaises(ValueError):
            talep_guc([10.0], 0.0)
        self.assertEqual(enerji_tuketim(2.0, 10.0, 3), 60.0)
        with self.assertRaises(ValueError):
            enerji_tuketim(-1.0, 10.0)
