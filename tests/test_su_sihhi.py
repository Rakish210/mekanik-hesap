"""Sihhi tesisat testleri (13 hesap)."""

import math
import unittest

from mekanik_hesap.su.sihhi import (
    bahce_sulama,
    basinc_dusurucu_kademe,
    boyler,
    cihaz_toplam_debi,
    dalgic_pompa,
    fosseptik,
    hidrofor,
    pis_su_boru_cap,
    sicak_su_sirkulasyon,
    su_deposu,
    temiz_su_boru_capi,
    yag_tutucu,
    yagmur_suyu,
    yumusatma,
)


class TestSihhi(unittest.TestCase):
    def test_nonfinite_and_boolean_inputs_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        checks = (
            ("cihaz_toplam_debi", lambda x: cihaz_toplam_debi([("lavabo", x)])),
            ("temiz_su_boru_capi", temiz_su_boru_capi),
            ("hidrofor", lambda x: hidrofor(x, 10.0, 5.0)),
            ("su_deposu", su_deposu),
            ("pis_su_boru_cap", pis_su_boru_cap),
            ("yagmur_suyu", yagmur_suyu),
            ("yag_tutucu", yag_tutucu),
            ("fosseptik", fosseptik),
            ("dalgic_pompa", lambda x: dalgic_pompa(x, 5.0)),
            ("sicak_su_sirkulasyon", sicak_su_sirkulasyon),
            ("boyler", boyler),
            ("yumusatma", yumusatma),
            ("basinc_dusurucu_kademe", lambda x: basinc_dusurucu_kademe(x, 2.0)),
            ("bahce_sulama", bahce_sulama),
        )
        for value in invalid:
            for name, function in checks:
                with (
                    self.subTest(function=name, value=value),
                    self.assertRaises(ValueError),
                ):
                    function(value)

    def test_integer_counts_reject_fractional_values(self):
        for function in (
            lambda: cihaz_toplam_debi([("lavabo", 1.5)]),
            lambda: su_deposu(1.5),
            lambda: fosseptik(1.5),
            lambda: bahce_sulama(100.0, zon_sayisi=1.5),
        ):
            with self.assertRaises(ValueError):
                function()

    def test_overflow_results_are_rejected(self):
        for function in (
            lambda: yagmur_suyu(1e308, 1e308),
            lambda: su_deposu(10**20, 1e308, 1e308),
            lambda: hidrofor(1e308, 1e308, 1e308, 1e308),
            lambda: bahce_sulama(1e308, 1e308, 1e-308, 1),
        ):
            with self.assertRaises(ValueError):
                function()

    def test_cihaz(self):
        self.assertAlmostEqual(cihaz_toplam_debi([("lavabo", 2), ("klozet", 1)]), 0.35)
        with self.assertRaises(ValueError):
            cihaz_toplam_debi([("bilinmez", 1)])

    def test_boru(self):
        self.assertEqual(temiz_su_boru_capi(0.5, 1.5), 25.0)
        with self.assertRaises(ValueError):
            temiz_su_boru_capi(0, 1.5)

    def test_hidrofor(self):
        q, h, b = hidrofor(5, 20, 10, 2.0)
        self.assertAlmostEqual(h, 20 + 10 + 2.0 * 10.2)
        self.assertAlmostEqual(b, h / 10.2)

    def test_depo(self):
        self.assertEqual(su_deposu(10, 150, 1), 1500.0)

    def test_pis_su(self):
        self.assertEqual(pis_su_boru_cap(2.0), 110.0)
        self.assertEqual(pis_su_boru_cap(8.0), 160.0)

    def test_yagmur(self):
        self.assertAlmostEqual(yagmur_suyu(100, 150), 100 * 150 / 3600.0)

    def test_yag_fos(self):
        self.assertAlmostEqual(yag_tutucu(1.0, 3.0), 180.0)
        self.assertAlmostEqual(fosseptik(10), 1200.0)

    def test_pompa_sirk(self):
        self.assertGreater(dalgic_pompa(10, 8), 0)
        self.assertAlmostEqual(sicak_su_sirkulasyon(5, 5), 5 / (1.161 * 5))

    def test_boyler(self):
        hac, guc = boyler(4, 50, 10, 60, 2.0)
        self.assertEqual(hac, 200.0)
        self.assertGreater(guc, 0)

    def test_yumusatma(self):
        self.assertGreater(yumusatma(2, 30, 5, 8), 0)
        with self.assertRaises(ValueError):
            yumusatma(2, 5, 5, 8)

    def test_kademe(self):
        self.assertEqual(basinc_dusurucu_kademe(10, 3), 2)
        self.assertEqual(basinc_dusurucu_kademe(3, 4), 1)

    def test_sulama(self):
        gun, deb, zon = bahce_sulama(1000, 5, 2, 2)
        self.assertAlmostEqual(gun, 5.0)
        self.assertAlmostEqual(deb, 2.5)
        self.assertAlmostEqual(zon, 1.25)

    def test_hatalar(self):
        for fn in (
            lambda: su_deposu(0),
            lambda: yagmur_suyu(-1),
            lambda: fosseptik(-2),
        ):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
