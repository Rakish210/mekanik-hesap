"""Ek: baca cekisi testleri."""

import math
import unittest

from mekanik_hesap.ek.baca_cekis import baca_capi, cekis, yogusma_kontrol


class TestBaca(unittest.TestCase):
    def test_cekis(self):
        dp = cekis(10, 180, 0)
        self.assertGreater(dp, 20.0)
        self.assertLess(dp, 120.0)
        self.assertGreater(cekis(20, 180, 0), dp)

    def test_yogusma(self):
        risk, _ = yogusma_kontrol(40)
        self.assertTrue(risk)
        risk, _ = yogusma_kontrol(180)
        self.assertFalse(risk)
        with self.assertRaises(ValueError):
            yogusma_kontrol(100, yakit="bilinmez")

    def test_cap(self):
        self.assertEqual(baca_capi(3600, 4.0), 570.0)
        with self.assertRaises(ValueError):
            baca_capi(-1)

    def test_nonfinite_boolean_inputs_and_overflow_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        for value in invalid:
            for name, function in (
                ("cekis_yukseklik", lambda x: cekis(x, 180.0, 0.0)),
                ("cekis_baca_sicakligi", lambda x: cekis(10.0, x, 0.0)),
                ("cekis_dis_sicakligi", lambda x: cekis(10.0, 180.0, x)),
                ("cekis_basinc", lambda x: cekis(10.0, 180.0, 0.0, x)),
                ("yogusma_sicakligi", yogusma_kontrol),
                ("baca_debi", baca_capi),
                ("baca_hiz", lambda x: baca_capi(100.0, x)),
            ):
                with (
                    self.subTest(field=name, value=value),
                    self.assertRaises(ValueError),
                ):
                    function(value)
        for function in (
            lambda: cekis(1e308, 1e308, 0.0),
            lambda: baca_capi(1e308, 1e-308),
        ):
            with self.assertRaises(ValueError):
                function()

    def test_hatalar(self):
        for fn in (
            lambda: cekis(0, 180, 0),
            lambda: cekis(10, 10, 20),
            lambda: cekis(10, -300, 0),
            lambda: cekis(10, 180, 0, float("nan")),
        ):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
