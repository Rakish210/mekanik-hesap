"""Ortak dogrulama yardimcilari testleri."""

import math
import unittest

from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    pozitif_tam_sayi,
    sonlu_hepsi,
    sonlu_sayi,
    sonuc_kontrol,
    sonuc_sonlu,
    tam_sayi,
)


class TestDogrulama(unittest.TestCase):
    def test_sonlu_sayi_kabul_ve_red(self):
        self.assertEqual(sonlu_sayi("2.5"), 2.5)
        for kotu in (True, "abc", None, math.nan, math.inf, -math.inf):
            with self.subTest(deger=kotu), self.assertRaises(ValueError):
                sonlu_sayi(kotu, "x")

    def test_pozitif(self):
        self.assertEqual(pozitif(3), 3.0)
        for kotu in (0, -1):
            with self.subTest(deger=kotu), self.assertRaises(ValueError):
                pozitif(kotu, "x")

    def test_negatif_olmayan(self):
        self.assertEqual(negatif_olmayan(0), 0.0)
        with self.assertRaises(ValueError):
            negatif_olmayan(-0.1, "x")

    def test_tam_sayi(self):
        self.assertEqual(tam_sayi(4.0), 4)
        with self.assertRaises(ValueError):
            tam_sayi(4.5, "adet")
        with self.assertRaises(ValueError):
            tam_sayi(True, "adet")

    def test_sonlu_hepsi(self):
        self.assertTrue(sonlu_hepsi())
        self.assertTrue(sonlu_hepsi(1, 2.5))
        self.assertFalse(sonlu_hepsi(1, True))
        self.assertFalse(sonlu_hepsi(1, math.nan))
        self.assertFalse(sonlu_hepsi("abc"))
        self.assertFalse(sonlu_hepsi(None, 1))

    def test_pozitif_tam_sayi(self):
        self.assertEqual(pozitif_tam_sayi(2.0), 2)
        for kotu in (0, -1, 1.5):
            with self.subTest(deger=kotu), self.assertRaises(ValueError):
                pozitif_tam_sayi(kotu, "adet")

    def test_sonuc_sonlu(self):
        self.assertEqual(sonuc_sonlu(1), 1.0)
        with self.assertRaises(ValueError):
            sonuc_sonlu(math.nan, "debi")
        with self.assertRaises(ValueError):
            sonuc_sonlu("x", "debi")
        with self.assertRaises(ValueError):
            sonuc_sonlu(True, "debi")

    def test_sonuc_kontrol_tuple_ve_tekil(self):
        self.assertEqual(sonuc_kontrol((1.0, 2.0)), (1.0, 2.0))
        self.assertEqual(sonuc_kontrol(3.0), 3.0)
        with self.assertRaises(ValueError):
            sonuc_kontrol((1.0, math.inf))
        self.assertEqual(sonuc_kontrol(True), True)


class TestIsiKaybiDogrulama(unittest.TestCase):
    def test_nan_girdi_reddedilir(self):
        from mekanik_hesap.hvac import isitma

        with self.assertRaises(ValueError):
            isitma.isi_kaybi_mahal([(1.0, 10.0)], 50.0, 1.0, math.nan, 0.0)
        with self.assertRaises(ValueError):
            isitma.isi_kaybi_mahal([(-1.0, 10.0)], 50.0, 1.0, 20.0, 0.0)
