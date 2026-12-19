"""colebrook testleri."""

import unittest

from mekanik_hesap.colebrook import reynolds, haaland, colebrook


class TestColebrook(unittest.TestCase):
    def test_reynolds(self):
        Re = reynolds(1000.0, 1.0, 0.1, 0.001)
        self.assertAlmostEqual(Re, 100000.0)

    def test_haaland_range(self):
        f = haaland(100000.0, 0.000045, 0.1)
        self.assertTrue(0.018 < f < 0.022, f)

    def test_colebrook_matches_haaland(self):
        # Haaland, Colebrook'un acik yaklasigidir; 3 basamak uyum yeter.
        f_h = haaland(100000.0, 0.000045, 0.1)
        f_c = colebrook(100000.0, 0.000045, 0.1)
        self.assertAlmostEqual(f_c, f_h, places=3)

    def test_laminar(self):
        self.assertAlmostEqual(colebrook(1000.0, 0.000045, 0.1), 0.064)

    def test_zero_velocity(self):
        self.assertEqual(reynolds(1000.0, 0.0, 0.1, 0.001), 0.0)
        with self.assertRaises(RuntimeError):
            colebrook(100000.0, 0.000045, 0.1, max_iter=1)

    def test_invalid_inputs(self):
        for fn in (
            lambda: haaland(1000.0, 0.000045, 0.1),
            lambda: colebrook(0, 0.000045, 0.1),
            lambda: colebrook(1000, -0.1, 0.1),
            lambda: colebrook(1000, 0.000045, -0.1),
            lambda: colebrook(100000, 0.000045, 0.1, tol=0),
            lambda: colebrook(100000, 0.000045, 0.1, max_iter=0),
            lambda: reynolds(1000.0, 1.0, 0.0, 0.001),
            lambda: reynolds(1000.0, -1.0, 0.1, 0.001),
            lambda: reynolds(1000.0, float("nan"), 0.1, 0.001),
        ):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
