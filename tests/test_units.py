"""units testleri."""

import math
import unittest

from mekanik_hesap.units import c_to_k, convert, k_to_c


class TestUnits(unittest.TestCase):
    def test_nonfinite_boolean_and_text_inputs_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True, "gecersiz")
        for value in invalid:
            for function in (
                lambda x: convert(x, "mm", "m"),
                c_to_k,
                k_to_c,
            ):
                with (
                    self.subTest(value=value, function=function),
                    self.assertRaises(ValueError),
                ):
                    function(value)

    def test_absolute_zero_is_enforced(self):
        with self.assertRaises(ValueError):
            c_to_k(-273.15)
        with self.assertRaises(ValueError):
            k_to_c(0.0)
        self.assertAlmostEqual(c_to_k(-273.14), 0.01, places=8)

    def test_overflowing_unit_conversion_is_rejected(self):
        with self.assertRaises(ValueError):
            convert(1e308, "km", "mm")

    def test_length(self):
        self.assertAlmostEqual(convert(1000, "mm", "m"), 1.0)
        self.assertAlmostEqual(convert(1, "m", "mm"), 1000.0)
        self.assertAlmostEqual(convert(1, "km", "m"), 1000.0)

    def test_pressure(self):
        self.assertAlmostEqual(convert(1, "bar", "kpa"), 100.0)
        self.assertAlmostEqual(convert(1, "bar", "pa"), 100000.0)
        self.assertAlmostEqual(convert(760, "mmhg", "kpa"), 101.325, places=2)

    def test_flow(self):
        self.assertAlmostEqual(convert(1, "m3h", "ls"), 1.0 / 3.6)
        self.assertAlmostEqual(convert(1, "m3s", "m3h"), 3600.0)

    def test_power_energy(self):
        self.assertAlmostEqual(convert(1, "kw", "w"), 1000.0)
        self.assertAlmostEqual(convert(1, "kwh", "kj"), 3600.0)
        self.assertAlmostEqual(convert(1, "kwh", "kcal"), 860.42, places=1)

    def test_temperature(self):
        self.assertAlmostEqual(c_to_k(0), 273.15)
        self.assertAlmostEqual(k_to_c(273.15), 0.0)

    def test_errors(self):
        with self.assertRaises(ValueError):
            convert(1, "mm", "bar")
        with self.assertRaises(ValueError):
            convert(1, "C", "K")
        with self.assertRaises(ValueError):
            convert(1, "yok", "m")


if __name__ == "__main__":
    unittest.main()
