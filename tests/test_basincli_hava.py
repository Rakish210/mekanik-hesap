"""Basincli hava testleri (4 hesap)."""

import unittest

from mekanik_hesap.basincli_hava.basincli_hava import (
    tuketim_toplam,
    kompresor_secimi,
    tank_hacmi,
    boru_capi,
    basinc_kaybi,
    kurutucu_secimi,
)


class TestBasincliHava(unittest.TestCase):
    def test_tuketim(self):
        self.assertAlmostEqual(tuketim_toplam([(10, 2)], 0.7, 0.1), 20 * 0.7 * 1.1)

    def test_kompresor(self):
        self.assertAlmostEqual(kompresor_secimi(100), 110.0)

    def test_tank(self):
        self.assertAlmostEqual(tank_hacmi(2.0, 1.0, 2.0), 4000.0)

    def test_boru(self):
        self.assertGreater(boru_capi(100, 10.0, 8.0), 0)
        with self.assertRaises(ValueError):
            boru_capi(0)

    def test_kayip(self):
        import math

        uzunluk, cap_mm, debi, basinc_bar, surtunme = 50.0, 40.0, 200.0, 8.0, 0.02
        cap_m = cap_mm / 1000.0
        p_pa = basinc_bar * 100000.0
        q_gercek = debi / 3600.0 * 101325.0 / p_pa
        rho = p_pa / (287.05 * 293.15)
        hiz = q_gercek / (math.pi * cap_m**2 / 4.0)
        beklenen = surtunme * uzunluk / cap_m * rho * hiz**2 / 2.0 / 100000.0
        self.assertAlmostEqual(
            basinc_kaybi(uzunluk, cap_mm, debi, basinc_bar, surtunme), beklenen
        )
        self.assertGreater(basinc_kaybi(100, 40, 200), basinc_kaybi(50, 40, 200))
        with self.assertRaises(ValueError):
            basinc_kaybi(50, 40, 200, katsayi=1.2)

    def test_kurutucu(self):
        self.assertAlmostEqual(kurutucu_secimi(100), 115.0)

    def test_hatalar(self):
        for fn in (
            lambda: tuketim_toplam([(-1, 1)]),
            lambda: kompresor_secimi(0),
            lambda: tank_hacmi(1, 0),
            lambda: kurutucu_secimi(0),
        ):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
