"""Medikal gaz testleri (5 hesap)."""

import math
import unittest
import warnings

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

    def test_proje_kabulu_olan_varsayilanlar_uyari_uretir(self):
        calls = (
            lambda: oksijen_debi([(10.0, 1)]),
            lambda: manifold_ihtiyaci(1.0),
            lambda: vakum_kapasitesi(1),
            lambda: medikal_hava_debisi(1),
            lambda: medikal_boru_capi(60.0),
            lambda: zon_vana(10),
        )
        for call in calls:
            with self.subTest(call=call), self.assertWarns(RuntimeWarning):
                call()

    def test_acik_proje_girdileri_uyari_uretmez(self):
        calls = (
            lambda: oksijen_debi([(10.0, 1)], 0.25),
            lambda: manifold_ihtiyaci(1.0, 2.0, 50.0, 200.0),
            lambda: vakum_kapasitesi(1, 40.0, 0.25),
            lambda: medikal_hava_debisi(1, 50.0, 0.25),
            lambda: medikal_boru_capi(60.0, 5.0),
            lambda: zon_vana(10, 12),
        )
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            for call in calls:
                call()
        self.assertEqual(caught, [])

    def test_nan_ve_sonsuz_girdiler_reddedilir(self):
        gecersiz = (math.nan, math.inf, -math.inf, True, "gecersiz")
        kontroller = (
            ("oksijen_debi", lambda x: oksijen_debi([(x, 1)])),
            ("oksijen_debi_adet", lambda x: oksijen_debi([(1, x)])),
            ("manifold", manifold_ihtiyaci),
            ("vakum", vakum_kapasitesi),
            ("medikal_hava", medikal_hava_debisi),
            ("boru", medikal_boru_capi),
            ("zon", zon_vana),
        )
        for deger in gecersiz:
            for ad, fonksiyon in kontroller:
                with (
                    self.subTest(fonksiyon=ad, deger=deger),
                    self.assertRaises(ValueError),
                ):
                    fonksiyon(deger)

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
