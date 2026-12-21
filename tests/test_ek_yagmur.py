"""Ek: yagmur agi testleri."""

import math
import unittest

from mekanik_hesap.ek.yagmur_3d import (
    ag_hesabi,
    cati_debisi,
    suzgec_dagilimi,
    yagmur_boru_capi,
)


class TestYagmur(unittest.TestCase):
    def test_nonfinite_and_boolean_inputs_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        for value in invalid:
            for function in (
                lambda x: cati_debisi(x, 150.0),
                lambda x: cati_debisi(100.0, x),
                lambda x: suzgec_dagilimi([x], 150.0),
                yagmur_boru_capi,
                lambda x: ag_hesabi([x], 150.0),
            ):
                with (
                    self.subTest(value=value, function=function),
                    self.assertRaises(ValueError),
                ):
                    function(value)

    def test_overflow_results_are_rejected(self):
        with self.assertRaises(ValueError):
            cati_debisi(1e308, 1e308)
        with self.assertRaises(ValueError):
            ag_hesabi([1e308, 1e308], 1e308)

    def test_debi(self):
        self.assertAlmostEqual(cati_debisi(360, 150), 15.0)

    def test_dagilim(self):
        dag = suzgec_dagilimi([100, 200])
        self.assertEqual(len(dag), 2)
        self.assertAlmostEqual(dag[0][1] * 2, dag[1][1])
        with self.assertRaises(ValueError):
            suzgec_dagilimi([])

    def test_cap(self):
        self.assertEqual(yagmur_boru_capi(1.5), 75.0)
        self.assertEqual(yagmur_boru_capi(15.0), 200.0)
        self.assertEqual(yagmur_boru_capi(25.0), 200.0)
        for gecersiz in (0, 25.0001, 100.0, float("nan")):
            with self.assertRaises(ValueError):
                yagmur_boru_capi(gecersiz)

    def test_ag(self):
        ag = ag_hesabi([100, 200], 150)
        self.assertAlmostEqual(ag["toplam_Ls"], 12.5)
        self.assertEqual(len(ag["branslar"]), 2)
        self.assertEqual(ag["ana_cap"], yagmur_boru_capi(12.5))
        # Her dal 25 L/s altında olsa da toplam ana kol 25 L/s'yi aşarsa reddedilir.
        with self.assertRaises(ValueError):
            ag_hesabi([600.0, 600.0], 150.0)


if __name__ == "__main__":
    unittest.main()
