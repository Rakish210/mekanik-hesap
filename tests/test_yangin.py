"""yangin testleri."""

import unittest
import warnings

from mekanik_hesap.yangin import (
    _gazli_miktar,
    co2_miktar,
    dolap_debi,
    fm200,
    hazen_williams_kayip,
    hidrant_hatti,
    kopuk_konsantresi,
    novec1230,
    pompa_secimi,
    sprinkler_debi,
    sprinkler_zon,
    su_deposu,
)


class TestYangin(unittest.TestCase):
    def test_hazen_williams(self):
        # Bagimsiz sayisal referans: SI Hazen-Williams bagintisi.
        hf = hazen_williams_kayip(100.0, 60.0, 100.0)
        self.assertAlmostEqual(hf, 5.693569627031754, places=9)
        self.assertEqual(hazen_williams_kayip(0.0, 60.0, 100.0), 0.0)
        for args in (
            (float("nan"), 60.0, 100.0),
            (100.0, float("inf"), 100.0),
            (100.0, 60.0, float("nan")),
            (100.0, 60.0, 100.0, float("inf")),
            (True, 60.0, 100.0),
        ):
            with self.subTest(args=args), self.assertRaises(ValueError):
                hazen_williams_kayip(*args)

    def test_sprinkler(self):
        self.assertAlmostEqual(sprinkler_debi(80.0, 1.0), 80.0)
        self.assertAlmostEqual(sprinkler_debi(80.0, 4.0), 160.0)
        with self.assertRaises(ValueError):
            sprinkler_debi(1e308, 1e308)
        for args in ((float("nan"), 1.0), (80.0, float("inf")), (True, 1.0)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                sprinkler_debi(*args)

    def test_zon(self):
        debi, adet = sprinkler_zon(100.0, 5.0, 12.0)
        self.assertAlmostEqual(debi, 500.0)
        self.assertEqual(adet, 9)
        with self.assertRaises(ValueError):
            sprinkler_zon(1e308, 1e308, 1.0)
        for args in (
            (True, 5.0, 12.0),
            (0.0, 5.0, 12.0),
            (100.0, 0.0, 12.0),
            (100.0, 5.0, 0.0),
            (float("nan"), 5.0, 12.0),
            (100.0, float("inf"), 12.0),
            (100.0, 5.0, float("nan")),
        ):
            with self.subTest(args=args), self.assertRaises(ValueError):
                sprinkler_zon(*args)

    def test_dolap(self):
        self.assertAlmostEqual(dolap_debi(5), 200.0)
        self.assertAlmostEqual(dolap_debi(1), 100.0)
        for kwargs in (
            {"dolap_adet": 0},
            {"dolap_adet": -1},
            {"dolap_adet": 1.5},
            {"dolap_adet": True},
            {"dolap_adet": 2, "es_zaman": 1.5},
            {"dolap_adet": 2, "birim_debi_ldk": float("nan")},
            {"dolap_adet": 2, "birim_debi_ldk": float("inf")},
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                dolap_debi(**kwargs)

    def test_hidrant(self):
        debi, basinc = hidrant_hatti(2)
        self.assertAlmostEqual(debi, 1900.0)
        self.assertGreaterEqual(basinc, 10.0 + 700000.0 / (1000.0 * 9.80665))
        # Hidrant adedi toplam sistem tasarim debisini carpmaz.
        self.assertAlmostEqual(hidrant_hatti(4)[0], 1900.0)
        self.assertAlmostEqual(hidrant_hatti(2, toplam_debi_ldk=2200.0)[0], 2200.0)
        # Basinc bilesenleri ve hat geometrisi sinir kontrolleri.
        minimum_artik_mss = 700000.0 / (1000.0 * 9.80665)
        tek_hat_basinc = hidrant_hatti(2, statik_mss=0.0)[1]
        self.assertAlmostEqual(
            tek_hat_basinc - minimum_artik_mss,
            hazen_williams_kayip(100.0, 1900.0 * 0.06, 100.0),
        )
        self.assertGreaterEqual(tek_hat_basinc, minimum_artik_mss)
        for kwargs in (
            {"toplam_debi_ldk": 0.0},
            {"toplam_debi_ldk": 1899.0},
            {"toplam_debi_ldk": -1.0},
            {"toplam_debi_ldk": float("inf")},
            {"toplam_debi_ldk": float("nan")},
            {"statik_mss": -0.1},
            {"statik_mss": float("nan")},
            {"artik_mss": -0.1},
            {"artik_mss": 1.0},
            {"artik_mss": float("inf")},
            {"uzunluk_m": -1.0},
            {"cap_mm": 0.0},
            {"cap_mm": 99.9},
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                hidrant_hatti(2, **kwargs)
        with self.assertRaises((TypeError, ValueError)):
            hidrant_hatti(1.5)

    def test_pompa_depo(self):
        debi, basinc, jokey = pompa_secimi(60.0, 80.0)
        self.assertAlmostEqual(jokey, 0.6)
        self.assertAlmostEqual(su_deposu(60.0, 60.0), 60.0)
        # BYKHY m.92(7): yalnız çevre hidrant sistemi 1900 L/dk x 90 dk.
        self.assertAlmostEqual(su_deposu(114.0, 90.0), 171.0)
        # m.7(12) kapsamındaki özel alanlar: 5700 L/dk x 60 dk.
        self.assertAlmostEqual(su_deposu(342.0, 60.0), 342.0)
        with self.assertRaises(ValueError):
            su_deposu(1e308, 1e308)
        for fn in (
            lambda: pompa_secimi(float("nan"), 80.0),
            lambda: pompa_secimi(60.0, float("inf")),
            lambda: pompa_secimi(60.0, 80.0, float("nan")),
            lambda: pompa_secimi(60.0, 80.0, 0.0),
            lambda: pompa_secimi(60.0, 80.0, 1.0),
            lambda: su_deposu(float("inf"), 60.0),
            lambda: su_deposu(60.0, float("nan")),
        ):
            with self.assertRaises(ValueError):
                fn()

    def test_gazli(self):
        # Genel toplam-basma bagintisi icin ayri cebirsel referans.
        self.assertAlmostEqual(
            _gazli_miktar(100.0, 10.0, 0.1), 100.0 * 10.0 / (0.1 * 90.0)
        )
        m, n = fm200(100.0, konsantrasyon=8.7, ozgul_hacim=0.1373, alan_m2=60.0)
        self.assertTrue(m > 0 and n == 2)
        with self.assertWarns(RuntimeWarning) as fm_warning:
            fm_default, _ = fm200(100.0)
        self.assertIn("0.1373 m3/kg", str(fm_warning.warning))
        self.assertAlmostEqual(fm_default, _gazli_miktar(100.0, 8.7, 0.1373))
        with self.assertWarns(RuntimeWarning) as novec_warning:
            novec_default = novec1230(100.0)
        self.assertIn("0.0733 m3/kg", str(novec_warning.warning))
        self.assertAlmostEqual(novec_default, _gazli_miktar(100.0, 5.6, 0.0733))
        # Acik proje girdileri verildiginde varsayim uyarisi uretilmez.
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            self.assertTrue(novec1230(100.0, 5.6, 0.0733) > 0)
        for kwargs in (
            {"alan_m2": -1.0},
            {"alan_m2": float("nan")},
            {"alan_m2": 60.0, "nozul_kapsama_m2": 0.0},
            {"alan_m2": 60.0, "nozul_kapsama_m2": float("inf")},
            {"konsantrasyon": 100.0},
            {"ozgul_hacim": float("nan")},
        ):
            params = {"konsantrasyon": 8.7, "ozgul_hacim": 0.1373, **kwargs}
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                fm200(100.0, **params)
        self.assertEqual(caught, [])
        for args in (
            (True, 10.0, 0.1),
            (100.0, True, 0.1),
            (100.0, 10.0, True),
            (float("nan"), 10.0, 0.1),
            (100.0, float("inf"), 0.1),
            (100.0, 10.0, float("nan")),
            (100.0, 0.0, 0.1),
            (100.0, 100.0, 0.1),
        ):
            with self.subTest(args=args), self.assertRaises(ValueError):
                _gazli_miktar(*args)
        with self.assertRaises(ValueError):
            co2_miktar(100.0)
        self.assertAlmostEqual(co2_miktar(100.0, faktor_kg_m3=1.2), 120.0)
        with self.assertRaises(ValueError):
            co2_miktar(1e308, faktor_kg_m3=1e308)
        for hacim, faktor in (
            (0.0, 1.2),
            (-1.0, 1.2),
            (float("nan"), 1.2),
            (100.0, 0.0),
            (100.0, -1.2),
            (100.0, float("inf")),
            (100.0, float("nan")),
        ):
            with (
                self.subTest(hacim=hacim, faktor=faktor),
                self.assertRaises(ValueError),
            ):
                co2_miktar(hacim, faktor_kg_m3=faktor)
        self.assertTrue(novec1230(100.0, 5.6, 0.0733) > 0)

    def test_kopuk(self):
        v = kopuk_konsantresi(100.0)
        self.assertAlmostEqual(v, 100.0 * 6.5 * 15.0 * 0.03)
        self.assertAlmostEqual(kopuk_konsantresi(100.0, 4.0, 10.0, 0.06), 240.0)
        with self.assertRaises(ValueError):
            kopuk_konsantresi(1e308, 1e308, 1e308, 0.5)
        for kwargs in (
            {"alan_m2": float("nan")},
            {"alan_m2": 100.0, "uygulama_ldk_m2": float("inf")},
            {"alan_m2": 100.0, "sure_dk": float("nan")},
            {"alan_m2": 100.0, "oran": float("inf")},
            {"alan_m2": True},
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                kopuk_konsantresi(**kwargs)

    def test_preliminary_defaults_warn_and_explicit_inputs_do_not(self):
        default_calls = (
            lambda: hazen_williams_kayip(100.0, 60.0, 100.0),
            lambda: dolap_debi(2),
            lambda: hidrant_hatti(2),
            lambda: pompa_secimi(60.0, 80.0),
            lambda: su_deposu(60.0),
            lambda: kopuk_konsantresi(100.0),
            lambda: fm200(100.0, 8.7, 0.1373, alan_m2=60.0),
        )
        for call in default_calls:
            with self.subTest(call=call), self.assertWarns(RuntimeWarning):
                call()

        explicit_calls = (
            lambda: hazen_williams_kayip(100.0, 60.0, 100.0, c=120.0),
            lambda: dolap_debi(2, 100.0, 2),
            lambda: hidrant_hatti(2, 1900.0, 100.0, 100.0, 10.0, c_hazen=120.0),
            lambda: pompa_secimi(60.0, 80.0, 0.01),
            lambda: su_deposu(60.0, 60.0),
            lambda: kopuk_konsantresi(100.0, 6.5, 15.0, 0.03),
            lambda: fm200(100.0, 8.7, 0.1373, nozul_kapsama_m2=30.0, alan_m2=60.0),
        )
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            for call in explicit_calls:
                call()
        self.assertEqual(caught, [])

    def test_errors(self):
        for fn in (
            lambda: sprinkler_debi(0, 1.0),
            lambda: su_deposu(-5, 60.0),
            lambda: hidrant_hatti(0),
            lambda: co2_miktar(0),
        ):
            with self.assertRaises((ValueError, KeyError)):
                fn()


if __name__ == "__main__":
    unittest.main()
