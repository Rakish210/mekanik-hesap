"""Gunes enerjisi testleri (5 hesap)."""

import math
import unittest

from mekanik_hesap.gunes.gunes import (
    geri_odeme,
    gunes_boyler,
    gunluk_enerji,
    kolektor_alan,
    solar_genlesme,
    solar_pompa,
)


class TestGunes(unittest.TestCase):
    def test_nonfinite_and_boolean_inputs_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        checks = (
            ("kolektor_alan", kolektor_alan),
            ("gunluk_enerji", gunluk_enerji),
            ("gunes_boyler", gunes_boyler),
            ("solar_pompa", solar_pompa),
            ("solar_genlesme", solar_genlesme),
            ("geri_odeme", lambda x: geri_odeme(x, 1.0, 1.0)),
        )
        for value in invalid:
            for name, function in checks:
                with (
                    self.subTest(function=name, value=value),
                    self.assertRaises(ValueError),
                ):
                    function(value)

    def test_fractional_person_count_is_rejected(self):
        with self.assertRaises(ValueError):
            gunluk_enerji(2.5)

    def test_overflow_results_are_rejected(self):
        for function in (
            lambda: kolektor_alan(1e308, 1e-308, 1e-308),
            lambda: gunluk_enerji(10**20, 1e308, 0.0, 1e308),
            lambda: solar_pompa(1e308, 1e308),
            lambda: solar_genlesme(1e308, 10.0, 1e308, 1.0, 1.0000000001, 1e308),
        ):
            with self.assertRaises(ValueError):
                function()

    def test_alan(self):
        self.assertAlmostEqual(kolektor_alan(10, 5, 0.5), 4.0)

    def test_gunluk(self):
        self.assertAlmostEqual(gunluk_enerji(4, 50, 10, 60), 200 * 1.161 * 50 / 1000.0)

    def test_boyler(self):
        self.assertEqual(gunes_boyler(200, 0.6), 120.0)

    def test_pompa(self):
        self.assertEqual(solar_pompa(10), 300.0)

    def test_genlesme(self):
        self.assertGreater(solar_genlesme(100), 0)

    def test_odeme(self):
        self.assertAlmostEqual(geri_odeme(10000, 2000, 2.5), 2.0)

    def test_hatalar(self):
        for fn in (
            lambda: kolektor_alan(0, 5, 0.5),
            lambda: gunluk_enerji(0, 50, 10, 60),
            lambda: solar_pompa(-1),
            lambda: geri_odeme(1, 0, 1),
        ):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
