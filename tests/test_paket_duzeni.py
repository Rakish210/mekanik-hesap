"""Paket klasörleri ve dışa aktarılan adlar için yapısal regresyon testleri."""

import importlib
import importlib.util
import unittest

import mekanik_hesap


class TestPaketDuzeni(unittest.TestCase):
    def test_gaz_tek_dogalgaz_paketidir(self):
        self.assertIsNotNone(importlib.util.find_spec("mekanik_hesap.gaz"))
        self.assertIsNone(importlib.util.find_spec("mekanik_hesap.gas"))
        self.assertIn("gaz", mekanik_hesap.__all__)
        self.assertNotIn("gas", mekanik_hesap.__all__)

    def test_yardimci_yapilar_mekanik_hesap_disinda_toplanmistir(self):
        for old_path in (
            "mekanik_hesap._dogrulama",
            "mekanik_hesap._veri",
            "mekanik_hesap.iklim_verisi",
            "mekanik_hesap.yardimci",
        ):
            self.assertIsNone(importlib.util.find_spec(old_path))

        for new_path in (
            "yardimci_veri._dogrulama",
            "yardimci_veri._veri",
            "yardimci_veri.iklim_verisi",
            "yardimci_veri.yardimci",
        ):
            self.assertIsNotNone(importlib.util.find_spec(new_path))

    def test_elektrik_hesap_mekanik_hesaptan_ayri_pakettir(self):
        self.assertIsNotNone(importlib.util.find_spec("elektrik_hesap"))
        self.assertIsNone(importlib.util.find_spec("mekanik_hesap.elektrik_hesap"))
        self.assertIsNone(importlib.util.find_spec("mekanik_hesap.elektrik"))
        elektrik_hesap = importlib.import_module("elektrik_hesap")
        self.assertEqual(elektrik_hesap.__name__, "elektrik_hesap")
        self.assertNotIn("elektrik_hesap", mekanik_hesap.__all__)


if __name__ == "__main__":
    unittest.main()
