"""Ek: sismik aski testleri."""

import math
import unittest
import warnings

from mekanik_hesap.ek.sismik_aski import (
    TBDY_TABLO_6_2,
    aski_tasarim_yuku,
    max_aski_mesafe,
    sismik_kuvvet,
    tbdy_donanim_yuku,
)


class TestSismik(unittest.TestCase):
    def test_nonfinite_and_boolean_inputs_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        for value in invalid:
            for function in (
                lambda x: sismik_kuvvet(x, 1.0),
                lambda x: aski_tasarim_yuku(x, 1.0),
                lambda x: tbdy_donanim_yuku(x, baglanti_tipi="aski"),
                lambda x: tbdy_donanim_yuku(
                    100.0,
                    kat_ivmesi_ms2=x,
                    sds=0.8,
                ),
            ):
                with (
                    self.subTest(value=value, function=function),
                    self.assertRaises(ValueError),
                ):
                    function(value)

    def test_fractional_nominal_diameter_is_rejected(self):
        with self.assertRaises(ValueError):
            max_aski_mesafe(100.5)

    def test_overflow_results_are_rejected(self):
        with self.assertRaises(ValueError):
            tbdy_donanim_yuku(1e308, baglanti_tipi="aski")
        with self.assertRaises(ValueError):
            sismik_kuvvet(1e308, 1e308, 1e308, 1e-308)

    def test_kuvvet(self):
        f = sismik_kuvvet(100, 1.0)
        self.assertAlmostEqual(f, 100 * 9.81 / 2.5)

    def test_tasarim_yuku(self):
        d, y, b = aski_tasarim_yuku(100, 1.0)
        self.assertAlmostEqual(d, 981.0)
        self.assertAlmostEqual(b, math.sqrt(d**2 + y**2))

    def test_tbdy_sabit_baglanti(self):
        result = tbdy_donanim_yuku(
            agirlik_kg=100.0,
            baglanti_tipi="sabit",
            donanim_tipi="motor_pompa_kompresor",
            kat_ivmesi_ms2=3.0,
            sds=0.8,
            bina_onem=1.0,
        )
        self.assertAlmostEqual(result["yatay_hesap_N"], 120.0)
        self.assertAlmostEqual(result["yatay_alt_sinir_N"], 0.3 * 100.0 * 0.8 * 9.80665)
        self.assertEqual(result["yatay_tasarim_N"], result["yatay_alt_sinir_N"])
        self.assertEqual((result["Be"], result["Re"]), (1.0, 2.5))

    def test_tbdy_resmi_tablosundaki_20_katsayi_kaydi(self):
        expected = {
            "sac_metal_hvac": (2.5, 6.0),
            "esnek_malzeme_mekanik": (1.0, 2.5),
            "motor_pompa_kompresor": (1.0, 2.5),
            "asansor": (1.0, 2.5),
            "jenerator_transformator": (1.0, 2.5),
            "ince_sac_kontrol_paneli": (2.5, 6.0),
            "haberlesme_bilgisayar_kontrol": (1.0, 2.5),
            "cati_baca_kule_agirlik_merkezi_alti": (2.5, 3.0),
            "cati_baca_kule_agirlik_merkezi_ustu": (1.0, 2.5),
            "aydinlatma": (1.0, 1.5),
            "diger_mekanik_elektrik": (1.0, 1.5),
            "titreşim_yalitimi_uygulanmis": (2.5, 2.5),
            "icinden_yalitilmis": (2.5, 2.0),
            "yalitimli_aski_sistemi": (2.5, 2.5),
            "dusuk_sekil_degistirme_borusu": (2.5, 3.0),
            "yuksek_sekil_degistirme_kaynakli_kanal": (2.5, 9.0),
            "yuksek_sekil_degistirme_mekanik_baglantili_kanal": (2.5, 6.0),
            "dusuk_sekil_degistirme_kanal": (2.5, 3.0),
            "rijit_baglanti_su_borusu_kablo_tavasi": (1.0, 2.5),
            "asili_kablo_tavasi": (2.5, 6.0),
        }
        self.assertEqual(TBDY_TABLO_6_2, expected)

    def test_tbdy_eq_61_hesaplanan_yuk_alt_siniri_asar(self):
        result = tbdy_donanim_yuku(
            agirlik_kg=100.0,
            donanim_tipi="sac_metal_hvac",
            kat_ivmesi_ms2=10.0,
            sds=0.8,
            bina_onem=1.0,
        )
        self.assertAlmostEqual(result["yatay_hesap_N"], 100.0 * 10.0 * 2.5 / 6.0)
        self.assertGreater(result["yatay_hesap_N"], result["yatay_alt_sinir_N"])
        self.assertEqual(result["yatay_tasarim_N"], result["yatay_hesap_N"])

    def test_tbdy_implicit_defaults_emit_warnings(self):
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            result = tbdy_donanim_yuku(
                agirlik_kg=100.0,
                kat_ivmesi_ms2=10.0,
                sds=0.8,
            )
        self.assertEqual(len(caught), 2)
        self.assertTrue(all(item.category is RuntimeWarning for item in caught))
        self.assertTrue(any("donanim_tipi" in str(item.message) for item in caught))
        self.assertTrue(any("bina_onem" in str(item.message) for item in caught))
        self.assertAlmostEqual(result["yatay_hesap_N"], 100.0 * 10.0 / 1.5)

    def test_tbdy_asili_baglanti(self):
        result = tbdy_donanim_yuku(100.0, baglanti_tipi="aski")
        self.assertAlmostEqual(result["yatay_tasarim_N"], 1.4 * 100.0 * 9.80665)
        self.assertEqual(result["yatay_tasarim_N"], result["dusey_yuk_mutlak_N"])

    def test_tbdy_hatalar(self):
        for fn in (
            lambda: tbdy_donanim_yuku(0, kat_ivmesi_ms2=2, sds=0.8),
            lambda: tbdy_donanim_yuku(
                100, donanim_tipi="bilinmeyen", kat_ivmesi_ms2=2, sds=0.8
            ),
            lambda: tbdy_donanim_yuku(100, kat_ivmesi_ms2=None, sds=0.8),
        ):
            with self.assertRaises(ValueError):
                fn()

    def test_mesafe(self):
        self.assertEqual(max_aski_mesafe(100), 4.0)
        with self.assertRaises(ValueError):
            max_aski_mesafe(999)

    def test_hatalar(self):
        for fn in (lambda: sismik_kuvvet(0, 1.0), lambda: sismik_kuvvet(10, -1.0)):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
