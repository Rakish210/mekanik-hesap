"""Ek: yakit tuketimi testleri."""

import math
import unittest

from mekanik_hesap.ek.yakit_tuketim import (
    YAKIT_HU,
    gunluk_tuketim,
    saatlik_tuketim,
    sezonluk_tuketim,
)


class TestYakit(unittest.TestCase):
    def test_saatlik(self):
        b, birim = saatlik_tuketim(100, 0.9)
        self.assertAlmostEqual(b, 100 / 0.9 / YAKIT_HU["dogalgaz"]["hu"])
        self.assertEqual(birim, "m3/h")

    def test_ozel_hu(self):
        b, _ = saatlik_tuketim(100, 1.0, hu_kwh=10.0)
        self.assertAlmostEqual(b, 10.0)

    def test_gun_sezon(self):
        self.assertAlmostEqual(gunluk_tuketim(10, 8), 80.0)
        self.assertAlmostEqual(sezonluk_tuketim(80, 150), 12000.0)
        self.assertAlmostEqual(sezonluk_tuketim(80, 150, 0.8), 9600.0)

    def test_nonfinite_boolean_inputs_and_overflow_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        for value in invalid:
            for name, function in (
                ("saatlik_guc", lambda x: saatlik_tuketim(x, 0.9)),
                ("saatlik_verim", lambda x: saatlik_tuketim(10.0, x)),
                ("saatlik_hu", lambda x: saatlik_tuketim(10.0, 0.9, hu_kwh=x)),
                ("gunluk_tuketim", lambda x: gunluk_tuketim(x, 8.0)),
                ("gunluk_saat", lambda x: gunluk_tuketim(10.0, x)),
                ("sezon_gunluk", lambda x: sezonluk_tuketim(x, 150.0)),
                ("sezon_gun", lambda x: sezonluk_tuketim(80.0, x)),
                ("sezon_eszaman", lambda x: sezonluk_tuketim(80.0, 150.0, x)),
            ):
                with (
                    self.subTest(field=name, value=value),
                    self.assertRaises(ValueError),
                ):
                    function(value)
        for function in (
            lambda: saatlik_tuketim(1e308, 1e-308, hu_kwh=1e-308),
            lambda: gunluk_tuketim(1e308, 1e308),
            lambda: sezonluk_tuketim(1e308, 1e308),
        ):
            with self.assertRaises(ValueError):
                function()

    def test_hatalar(self):
        for fn in (
            lambda: saatlik_tuketim(0, 0.9),
            lambda: saatlik_tuketim(10, 1.5),
            lambda: saatlik_tuketim(10, 0.9, yakit="bilinmez"),
            lambda: gunluk_tuketim(10, 0),
            lambda: sezonluk_tuketim(10, -5),
        ):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
