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

    def test_tank_cagi_reference(self):
        # CAGI Handbook 7th ed. (2021), Ch. 4, Fig. 4.28:
        # 62 cfm free air for 15 s; receiver falls 100 -> 85 psig;
        # atmospheric pressure is 14.5 psia (site about 300 ft above sea level).
        cfm_to_m3min = 0.028316846592
        psi_to_bar = 0.0689475729
        flow_m3min = 62.0 * cfm_to_m3min
        pressure_drop_bar = 15.0 * psi_to_bar
        atmosphere_bar = 14.5 * psi_to_bar
        expected_l = (0.25 * 62.0 * 14.5 / 15.0) * 28.316846592
        self.assertAlmostEqual(
            tank_hacmi(flow_m3min, pressure_drop_bar, 0.25, atmosphere_bar),
            expected_l,
        )

    def test_boru(self):
        import math

        # Ideal-gas conversion from 20 °C / 1.01325 bar(a) free air
        # to the same-temperature line volume at 8 bar(a).
        # Independently evaluated from Q_line=Q_free*P_ref/P_line
        # and d=sqrt(4*Q_line/(pi*v)).
        self.assertAlmostEqual(boru_capi(100, 10.0, 8.0), 21.1649438989)
        self.assertGreater(boru_capi(100, 10.0, 6.0), boru_capi(100, 10.0, 8.0))
        for args in (
            (0, 10.0, 8.0),
            (100, float("nan"), 8.0),
            (100, 10.0, float("inf")),
        ):
            with self.assertRaises(ValueError):
                boru_capi(*args)

    def test_kayip(self):
        import math

        uzunluk, cap_mm, debi, basinc_bar, surtunme = 50.0, 40.0, 200.0, 8.0, 0.02
        cap_m = cap_mm / 1000.0
        p1_pa = basinc_bar * 100000.0
        rho_ref = 101325.0 / (287.05 * 293.15)
        mass_flow = rho_ref * debi / 3600.0
        area = math.pi * cap_m**2 / 4.0
        mass_flux = mass_flow / area
        p2_square = p1_pa**2 - surtunme * uzunluk / cap_m * mass_flux**2 * 287.05 * 293.15
        beklenen = (p1_pa - math.sqrt(p2_square)) / 100000.0
        self.assertAlmostEqual(
            basinc_kaybi(uzunluk, cap_mm, debi, basinc_bar, surtunme), beklenen
        )
        self.assertGreater(basinc_kaybi(100, 40, 200), basinc_kaybi(50, 40, 200))
        # Aynı serbest debide giriş mutlak basıncı düştükçe hız ve kayıp artar.
        self.assertGreater(
            basinc_kaybi(50, 40, 200, 6.0),
            basinc_kaybi(50, 40, 200, 8.0),
        )
        with self.assertRaises(ValueError):
            basinc_kaybi(50, 40, 200, katsayi=1.2)
        with self.assertRaises(ValueError):
            basinc_kaybi(10000, 10, 200, 1.01)

    def test_kurutucu(self):
        self.assertAlmostEqual(kurutucu_secimi(100), 115.0)

    def test_hatalar(self):
        for fn in (
            lambda: tuketim_toplam([(-1, 1)]),
            lambda: tuketim_toplam([(float("nan"), 1)]),
            lambda: tuketim_toplam([(1, float("inf"))]),
            lambda: tuketim_toplam([(1, 1)], eszamanlilik=float("nan")),
            lambda: tuketim_toplam([(1, 1)], kacak_pay=float("inf")),
            lambda: kompresor_secimi(0),
            lambda: kompresor_secimi(float("nan")),
            lambda: kompresor_secimi(100, float("inf")),
            lambda: tank_hacmi(1, 0),
            lambda: tank_hacmi(float("nan")),
            lambda: tank_hacmi(1, p_atm_bar=-1),
            lambda: tank_hacmi(1, p_atm_bar=float("inf")),
            lambda: kurutucu_secimi(0),
            lambda: kurutucu_secimi(100, float("nan")),
            lambda: kurutucu_secimi(100, -0.1),
        ):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
