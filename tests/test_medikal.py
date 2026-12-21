"""Medikal gaz testleri (5 hesap)."""

import math
import unittest

from mekanik_hesap.medikal import (
    manifold_ihtiyaci,
    medikal_boru_capi,
    medikal_hava_debisi,
    oksijen_debi,
    vakum_kapasitesi,
    zon_vana,
)


class TestMedikal(unittest.TestCase):
    def test_oksijen(self):
        self.assertAlmostEqual(oksijen_debi([(10, 10)], 0.3), 100 * 0.3)

    def test_manifold(self):
        top, adet = manifold_ihtiyaci(10.0, 7.0, 50.0, 200.0)
        self.assertAlmostEqual(top, 70.0)
        self.assertEqual(adet, 7)

    def test_vakum(self):
        self.assertAlmostEqual(vakum_kapasitesi(10, 40.0, 0.3), 120.0)

    def test_hava(self):
        self.assertAlmostEqual(medikal_hava_debisi(10, 50.0, 0.3), 150.0)

    def test_boru(self):
        self.assertGreater(medikal_boru_capi(100.0, 8.0), 0)
        with self.assertRaises(ValueError):
            medikal_boru_capi(0)

    def test_zon(self):
        priz, vana = zon_vana(45, 20)
        self.assertEqual((priz, vana), (45, 3))

    def test_hatalar(self):
        for fn in (
            lambda: oksijen_debi([(-1, 1)]),
            lambda: manifold_ihtiyaci(0),
            lambda: vakum_kapasitesi(0),
            lambda: medikal_hava_debisi(0),
            lambda: zon_vana(0),
        ):
            with self.assertRaises(ValueError):
                fn()

    def test_nan_ve_sonsuz_girdiler_reddedilir(self):
        gecersiz = (math.nan, math.inf, -math.inf, True, "gecersiz")
        for deger in gecersiz:
            with self.subTest(fonksiyon="oksijen_debi", deger=deger):
                with self.assertRaises(ValueError):
                    oksijen_debi([(deger, 1)])
            with self.subTest(fonksiyon="oksijen_debi_adet", deger=deger):
                with self.assertRaises(ValueError):
                    oksijen_debi([(1, deger)])
            with self.subTest(fonksiyon="manifold", deger=deger):
                with self.assertRaises(ValueError):
                    manifold_ihtiyaci(deger)
            with self.subTest(fonksiyon="vakum", deger=deger):
                with self.assertRaises(ValueError):
                    vakum_kapasitesi(deger)
            with self.subTest(fonksiyon="medikal_hava", deger=deger):
                with self.assertRaises(ValueError):
                    medikal_hava_debisi(deger)
            with self.subTest(fonksiyon="boru", deger=deger):
                with self.assertRaises(ValueError):
                    medikal_boru_capi(deger)
            with self.subTest(fonksiyon="zon", deger=deger):
                with self.assertRaises(ValueError):
                    zon_vana(deger)

    def test_eszamanlilik_sinirlari(self):
        for fn in (
            lambda: oksijen_debi([(1, 1)], math.nan),
            lambda: oksijen_debi([(1, 1)], 0),
            lambda: oksijen_debi([(1, 1)], 1.01),
            lambda: vakum_kapasitesi(1, 40, math.inf),
            lambda: medikal_hava_debisi(1, 50, -math.inf),
        ):
            with self.assertRaises(ValueError):
                fn()

    def test_tamsayi_girdiler_kesirli_degerleri_reddeder(self):
        for fn in (
            lambda: oksijen_debi([(10, 1.5)]),
            lambda: vakum_kapasitesi(1.5),
            lambda: medikal_hava_debisi(1.5),
            lambda: zon_vana(10, 2.5),
        ):
            with self.assertRaises(ValueError):
                fn()

    def test_ara_hesap_ve_sonuclarin_tasmasi_reddedilir(self):
        with self.assertRaises(ValueError):
            oksijen_debi([(1e308, 1e308)])
        with self.assertRaises(ValueError):
            manifold_ihtiyaci(1e308, 1e308)


if __name__ == "__main__":
    unittest.main()
