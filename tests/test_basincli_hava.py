"""Basincli hava testleri (4 hesap)."""

import math
import unittest

from mekanik_hesap.basincli_hava.basincli_hava import (
    basinc_kaybi,
    boru_capi,
    kompresor_secimi,
    kurutucu_secimi,
    tank_hacmi,
    tuketim_toplam,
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
        # Independent benchmark generated from the complete isothermal
        # ideal-gas pipe-flow relation (including the acceleration term):
        # p1=8 bar(a), p2=7.9 bar(a), L=100 m, D=50 mm, f_D=0.02.
        # The corresponding free-air flow at 20 °C / 1.01325 bar(a) is
        # 403.3402287718 m3/h.
        self.assertAlmostEqual(
            basinc_kaybi(100.0, 50.0, 403.3402287718, 8.0, 0.02),
            0.1,
            places=8,
        )
        self.assertGreater(basinc_kaybi(100, 40, 200), basinc_kaybi(50, 40, 200))
        # At equal free-air flow, lowering absolute inlet pressure increases
        # line velocity and pressure loss.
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

    def test_nonfinite_boolean_and_fractional_count_inputs_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        checks = (
            ("tuketim", lambda x: tuketim_toplam([(x, 1)])),
            ("adet", lambda x: tuketim_toplam([(1.0, x)])),
            ("eszamanlilik", lambda x: tuketim_toplam([(1.0, 1)], eszamanlilik=x)),
            ("kacak", lambda x: tuketim_toplam([(1.0, 1)], kacak_pay=x)),
            ("kompresor_debi", lambda x: kompresor_secimi(x)),
            ("kompresor_yedek", lambda x: kompresor_secimi(10.0, x)),
            ("tank_debi", lambda x: tank_hacmi(x)),
            ("tank_dp", lambda x: tank_hacmi(1.0, dp_bar=x)),
            ("tank_sure", lambda x: tank_hacmi(1.0, bos_sure_dk=x)),
            ("tank_atmosfer", lambda x: tank_hacmi(1.0, p_atm_bar=x)),
            ("boru_debi", lambda x: boru_capi(x)),
            ("boru_hiz", lambda x: boru_capi(100.0, hiz_ms=x)),
            ("boru_basinc", lambda x: boru_capi(100.0, p_mutlak_bar=x)),
            ("kayip_uzunluk", lambda x: basinc_kaybi(x, 50.0, 100.0)),
            ("kayip_cap", lambda x: basinc_kaybi(100.0, x, 100.0)),
            ("kayip_debi", lambda x: basinc_kaybi(100.0, 50.0, x)),
            ("kayip_basinc", lambda x: basinc_kaybi(100.0, 50.0, 100.0, x)),
            ("kayip_katsayi", lambda x: basinc_kaybi(100.0, 50.0, 100.0, katsayi=x)),
            ("kurutucu_debi", kurutucu_secimi),
            ("kurutucu_artirim", lambda x: kurutucu_secimi(100.0, x)),
        )
        for value in invalid:
            for name, function in checks:
                with (
                    self.subTest(function=name, value=value),
                    self.assertRaises(ValueError),
                ):
                    function(value)
        with self.assertRaises(ValueError):
            tuketim_toplam([(1.0, 1.5)])

    def test_overflowing_intermediate_and_result_values_are_rejected(self):
        for function in (
            lambda: tuketim_toplam([(1e308, 1e308)]),
            lambda: kompresor_secimi(1e308, 1e308),
            lambda: tank_hacmi(1e308, 1e-308, 1e308, 1e308),
            lambda: boru_capi(1e308, hiz_ms=1e-308, p_mutlak_bar=1e-308),
            lambda: basinc_kaybi(100.0, 0.001, 1e308, 1e-308),
            lambda: basinc_kaybi(100.0, 50.0, 1e-200, 8.0),
            lambda: kurutucu_secimi(1e308, 1e308),
        ):
            with self.assertRaises(ValueError):
                function()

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
