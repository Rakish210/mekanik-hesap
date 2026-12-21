"""Asansor testleri (2 hesap + tasiyabilirlik)."""

import math
import unittest

from mekanik_hesap.asansor.asansor import (
    sefer_suresi,
    tasiyabilirlik,
    tip_secimi,
)


class TestAsansor(unittest.TestCase):
    def test_bool_and_nonfinite_inputs_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        for value in invalid:
            for name, function in (
                ("kisi", lambda x: tip_secimi(kisi=x)),
                ("yuk", lambda x: tip_secimi(yuk_kg=x)),
                ("kat", lambda x: sefer_suresi(x, 3.0, 1.6)),
                ("kat_araligi", lambda x: sefer_suresi(10, x, 1.6)),
                ("hiz", lambda x: sefer_suresi(10, 3.0, x)),
                ("kapi_suresi", lambda x: sefer_suresi(10, 3.0, 1.6, x)),
                ("durak", lambda x: sefer_suresi(10, 3.0, 1.6, 10.0, x)),
                ("kabin_kisi", lambda x: tasiyabilirlik(x, 100.0)),
                ("rtt", lambda x: tasiyabilirlik(8, x)),
                ("doluluk", lambda x: tasiyabilirlik(8, 100.0, x)),
            ):
                with (
                    self.subTest(field=name, value=value),
                    self.assertRaises(ValueError),
                ):
                    function(value)

    def test_overflowing_results_are_rejected(self):
        with self.assertRaises(ValueError):
            sefer_suresi(10, 1e308, 1e-308, 1e308)
        with self.assertRaises(ValueError):
            tasiyabilirlik(8, 1e-308, 1.0)

    def test_tip(self):
        self.assertEqual(tip_secimi(kisi=5), (6.0, 450.0))
        self.assertEqual(tip_secimi(yuk_kg=600), (8.0, 630.0))
        with self.assertRaises(ValueError):
            tip_secimi(kisi=100)
        for args in (
            {"kisi": 4.5},
            {"kisi": 0},
            {"kisi": 5, "yuk_kg": 450},
            {"yuk_kg": float("nan")},
        ):
            with self.assertRaises(ValueError):
                tip_secimi(**args)

    def test_sefer(self):
        rtt = sefer_suresi(10, 3.0, 1.6, 10.0)
        self.assertAlmostEqual(rtt, 2 * 30 / 1.6 + (2 * 10 / 3) * 10.0)
        for args in (
            (1, 3, 1.6),
            (2.5, 3, 1.6),
            (2, float("nan"), 1.6),
            (2, 3, 1.6, -1),
            (2, 3, 1.6, 10, 0),
            (2, 3, 1.6, 10, 2.5),
            (2, 3, 1.6, 10, 3),
        ):
            with self.assertRaises(ValueError):
                sefer_suresi(*args)

    def test_tasiyabilirlik(self):
        p_m3h = tasiyabilirlik(8, 100)
        self.assertAlmostEqual(p_m3h, 8 * 0.7 * 300 / 100)

        # ISO 8100-32:2020 Annex D worked example: P_calc=13.1 and
        # RTT=164.9 s. Formula (8) gives the single-lift 5-minute capacity.
        self.assertAlmostEqual(
            tasiyabilirlik(15, 164.9, 13.1 / 15),
            300 * 13.1 / 164.9,
        )
        with self.assertRaises(ValueError):
            tasiyabilirlik(8, 0)
        with self.assertRaises(ValueError):
            tasiyabilirlik(8.5, 100)
        with self.assertRaises(ValueError):
            tasiyabilirlik(8, float("inf"))


if __name__ == "__main__":
    unittest.main()
