"""gaz (FAZ 4 ekleri) testleri."""

import math
import unittest

from mekanik_hesap import gaz as gas
from mekanik_hesap.gaz import (
    alarm_zonu,
    baca_kesiti,
    basinc_kaybi,
    boru_capi,
    gaz_yogunlugu,
    havalandirma_menfezi,
    hbk_hiz,
    isil_genlesme,
    konsol_guvenli_mi,
    konsol_pmax,
    sayac_secimi,
    ttt_toplam,
)


class TestGaz(unittest.TestCase):
    def test_nonfinite_and_boolean_inputs_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        checks = (
            ("ttt_birim", lambda x: ttt_toplam([(x, 1)])),
            ("ttt_adet", lambda x: ttt_toplam([(1.0, x)])),
            ("hbk_debi", lambda x: hbk_hiz(x, 1.1, 25.0)),
            ("hbk_basinc", lambda x: hbk_hiz(10.0, x, 25.0)),
            ("genlesme", lambda x: isil_genlesme(x, 1.2e-5, 30.0)),
            ("konsol_kapasite", lambda x: konsol_pmax(x, 5.0, 0.5, 1.5)),
            ("konsol_yuk", lambda x: konsol_guvenli_mi(x, 100.0)),
            ("gaz_yogunlugu", gaz_yogunlugu),
            ("basinc_kaybi", lambda x: basinc_kaybi(x, 10.0, 50.0, 21.0)),
            ("boru_capi", lambda x: boru_capi(x, 21.0)),
            ("sayac_secimi", sayac_secimi),
            ("menfez", havalandirma_menfezi),
            ("baca", baca_kesiti),
            ("alarm_adet", alarm_zonu),
        )
        for value in invalid:
            for name, function in checks:
                with (
                    self.subTest(function=name, value=value),
                    self.assertRaises(ValueError),
                ):
                    function(value)

    def test_integer_counts_and_overflow_are_rejected(self):
        with self.assertRaises(ValueError):
            ttt_toplam([(1.0, 1.5)])
        with self.assertRaises(ValueError):
            alarm_zonu(4.5, 4)
        with self.assertRaises(ValueError):
            ttt_toplam([(1e308, 1e308)])
        with self.assertRaises(ValueError):
            konsol_pmax(1e308, 1e308, 1.0, 1.0)
        with self.assertRaises(ValueError):
            hbk_hiz(1e308, 1e-308, 25.0)

    def test_ttt_genlesme_konsol(self):
        self.assertEqual(ttt_toplam([(2.0, 3), (1.5, 2)]), (9.0, [6.0, 3.0]))
        self.assertAlmostEqual(isil_genlesme(10.0, 1.2e-5, 30.0), 0.0036)
        self.assertGreater(konsol_pmax(10.0, 5.0, 0.5, 1.5), 0.0)
        for fn in (
            lambda: ttt_toplam([(1.0, 1.5)]),
            lambda: ttt_toplam([(float("nan"), 1)]),
            lambda: isil_genlesme(float("inf"), 1.2e-5, 30),
            lambda: isil_genlesme(10, 0, 30),
            lambda: konsol_pmax(-1, 5, 0.5, 1.5),
            lambda: konsol_pmax(float("nan"), 5, 0.5, 1.5),
        ):
            with self.assertRaises(ValueError):
                fn()

    def test_konsol_guvenli_mi(self):
        self.assertTrue(konsol_guvenli_mi(90.0, 100.0))
        self.assertFalse(konsol_guvenli_mi(100.0, 100.0))
        self.assertFalse(konsol_guvenli_mi(110.0, 100.0))
        with self.assertRaises(ValueError):
            konsol_guvenli_mi(-1.0, 100.0)
        with self.assertRaises(ValueError):
            konsol_guvenli_mi(10.0, float("nan"))

    def test_yogunluk(self):
        r21 = gaz_yogunlugu(21.0)
        r300 = gaz_yogunlugu(300.0)
        self.assertTrue(0.7 < r21 < r300 < 1.1, (r21, r300))

    def test_kayip_kademeler(self):
        k21 = basinc_kaybi(20.0, 10.0, 50.0, 21.0)
        k300 = basinc_kaybi(20.0, 10.0, 50.0, 300.0)
        self.assertTrue(0 <= k300 <= k21, (k21, k300))

    def test_boru_capi(self):
        self.assertEqual(boru_capi(10.0, 21.0), 25.0)
        # Secilen cap hiz sinirini saglamali (gas.hbk_hiz ile tutarli)
        from mekanik_hesap.gaz import hbk_hiz

        cap = boru_capi(10.0, 21.0)
        p_bar = (1013.25 + 21.0) / 1000.0
        self.assertLessEqual(hbk_hiz(10.0, p_bar, cap), 6.0)

    def test_sayac(self):
        self.assertEqual(sayac_secimi(4.0), "G4")
        self.assertEqual(sayac_secimi(6.0), "G4")
        self.assertEqual(sayac_secimi(6.1), "G6")
        with self.assertRaises(ValueError):
            sayac_secimi(500.0)
        with self.assertRaises(ValueError):
            sayac_secimi(float("nan"))

    def test_menfez_baca(self):
        self.assertAlmostEqual(havalandirma_menfezi(24.0), 72.0)
        self.assertAlmostEqual(baca_kesiti(24.0), 12.0)
        for fn in (
            lambda: havalandirma_menfezi(float("nan")),
            lambda: havalandirma_menfezi(24.0, float("inf")),
            lambda: baca_kesiti(float("inf")),
            lambda: baca_kesiti(24.0, float("nan")),
        ):
            with self.assertRaises(ValueError):
                fn()

    def test_alarm_zonu(self):
        self.assertEqual(alarm_zonu(5), 2)
        self.assertEqual(alarm_zonu(4), 1)
        for args in ((4.5, 4), (4, 2.5), (float("nan"), 4), (4, float("inf"))):
            with self.assertRaises(ValueError):
                alarm_zonu(*args)

    def test_gas_reexport(self):
        self.assertEqual(gas.sayac_secimi(4.0), "G4")
        self.assertAlmostEqual(gas.havalandirma_menfezi(24.0), 72.0)

    def test_errors(self):
        for fn in (
            lambda: gaz_yogunlugu(0),
            lambda: basinc_kaybi(20.0, 10.0, 0, 21.0),
            lambda: basinc_kaybi(20.0, 0.0, 50.0, -1.0),
            lambda: basinc_kaybi(20.0, 10.0, 50.0, 21.0, puruzluluk_mm=-0.1),
            lambda: basinc_kaybi(20.0, 10.0, 50.0, 21.0, zeta=-1.0),
            lambda: hbk_hiz(-1.0, 21.0, 25.0),
            lambda: boru_capi(-1, 21.0),
            lambda: havalandirma_menfezi(0),
            lambda: alarm_zonu(0),
        ):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
