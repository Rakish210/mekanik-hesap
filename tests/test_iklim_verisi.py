"""iklim_verisi testleri."""

import unittest

from yardimci_veri.iklim_verisi import (
    kis_tasarim,
    sehirler,
    tasarim_sicakligi,
    yaz_tasarim,
)
from yardimci_veri import _veri


class TestIklimVerisi(unittest.TestCase):
    def test_sehirler_81_il_icerir(self):
        liste = sehirler()
        self.assertEqual(len(liste), 81)
        self.assertEqual(len(set(liste)), 81)
        self.assertEqual(set(liste), set(_veri.yukle("sehir_koord")))

    def test_degerler_isaretli(self):
        for sehir in sehirler():
            kis, yaz, not_ = tasarim_sicakligi(sehir)
            self.assertLess(kis, yaz)
            self.assertIn("SEHIR-TEYIT", not_)

    def test_turkce_il_adi_ve_ascii_anahtar(self):
        self.assertEqual(tasarim_sicakligi("Şanlıurfa"), tasarim_sicakligi("sanliurfa"))
        self.assertEqual(tasarim_sicakligi("İstanbul"), tasarim_sicakligi("istanbul"))

    def test_fonksiyonlar(self):
        self.assertTrue(kis_tasarim("ankara") < kis_tasarim("izmir"))
        self.assertTrue(yaz_tasarim("istanbul") > 0)

    def test_bilinmeyen(self):
        with self.assertRaises(KeyError):
            tasarim_sicakligi("bilinmeyen-sehir")


if __name__ == "__main__":
    unittest.main()
