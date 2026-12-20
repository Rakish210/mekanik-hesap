"""Ek: sismik aski testleri."""

import math
import unittest

from mekanik_hesap.ek.sismik_aski import (
    sismik_kuvvet,
    aski_tasarim_yuku,
    max_aski_mesafe,
    tbdy_donanim_yuku,
)


class TestSismik(unittest.TestCase):
    def test_kuvvet(self):
        f = sismik_kuvvet(100, 1.0)
        self.assertAlmostEqual(f, 100 * 9.81 / 2.5)

    def test_tasarim_yuku(self):
        d, y, b = aski_tasarim_yuku(100, 1.0)
        self.assertAlmostEqual(d, 981.0)
        self.assertAlmostEqual(b, math.sqrt(d**2 + y**2))

    def test_tbdy_sabit_baglanti(self):
        result = tbdy_donanim_yuku(
            agirlik_kg=100.0,
            baglanti_tipi="sabit",
            donanim_tipi="motor_pompa_kompresor",
            kat_ivmesi_ms2=3.0,
            sds=0.8,
            bina_onem=1.0,
        )
        self.assertAlmostEqual(result["yatay_hesap_N"], 120.0)
        self.assertAlmostEqual(result["yatay_alt_sinir_N"], 0.3 * 100.0 * 0.8 * 9.80665)
        self.assertEqual(result["yatay_tasarim_N"], result["yatay_alt_sinir_N"])
        self.assertEqual((result["Be"], result["Re"]), (1.0, 2.5))

    def test_tbdy_asili_baglanti(self):
        result = tbdy_donanim_yuku(100.0, baglanti_tipi="aski")
        self.assertAlmostEqual(result["yatay_tasarim_N"], 1.4 * 100.0 * 9.80665)
        self.assertEqual(result["yatay_tasarim_N"], result["dusey_yuk_mutlak_N"])

    def test_tbdy_hatalar(self):
        for fn in (
            lambda: tbdy_donanim_yuku(0, kat_ivmesi_ms2=2, sds=0.8),
            lambda: tbdy_donanim_yuku(
                100, donanim_tipi="bilinmeyen", kat_ivmesi_ms2=2, sds=0.8
            ),
            lambda: tbdy_donanim_yuku(100, kat_ivmesi_ms2=None, sds=0.8),
        ):
            with self.assertRaises(ValueError):
                fn()

    def test_mesafe(self):
        self.assertEqual(max_aski_mesafe(100), 4.0)
        with self.assertRaises(ValueError):
            max_aski_mesafe(999)

    def test_hatalar(self):
        for fn in (lambda: sismik_kuvvet(0, 1.0), lambda: sismik_kuvvet(10, -1.0)):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
