"""Temiz oda testleri (4 hesap + sinif/MACO)."""

import unittest

from mekanik_hesap.temiz_oda import (
    ach_debi,
    basinc_kacak_debi,
    hepa_sayisi,
    isi_nem_yuku,
    iso_ust_limit,
    maco,
    maco_yuzey_limiti,
    ornek_nokta,
    sinif_debisi,
)


class TestTemizOda(unittest.TestCase):
    def test_ach(self):
        self.assertAlmostEqual(ach_debi(100.0, 60.0), 6000.0)

    def test_sinif(self):
        self.assertAlmostEqual(sinif_debisi(100.0, "ISO7"), 6000.0)
        with self.assertRaises(ValueError):
            sinif_debisi(100.0, "ISO9X")

    def test_iso_limit(self):
        # ISO 14644-1:2015 Table 1, ISO Class 5 at 0.5 um.
        self.assertEqual(iso_ust_limit(5, 0.5), 3520.0)
        # Annex B, Example B.5.2: intermediate Class 7.5 at 0.5 um.
        self.assertEqual(iso_ust_limit(7.5, 0.5), 1110000.0)
        self.assertEqual(iso_ust_limit(7.5, 1.0), 263000.0)
        self.assertEqual(iso_ust_limit(8.5, 0.5, durum="operasyon"), 11100000.0)
        with self.assertRaises(ValueError):
            iso_ust_limit(8.5, 0.5)  # Class 8.5 is in-operation only.
        # Table E.1 marks these decimal-class/size combinations inappropriate.
        with self.assertRaises(ValueError):
            iso_ust_limit(1, 0.5)  # Table 1: not applicable.
        with self.assertRaises(ValueError):
            iso_ust_limit(2.5, 0.5)  # Table E.1: not applicable.
        # Formula E.1 is used for a particle size not listed in Table 1/E.1.
        self.assertEqual(iso_ust_limit(7.5, 0.4), 1770000.0)

    def test_nokta(self):
        # Table A.1: 100 m2 -> 16 locations; 50 m2 -> 10 locations.
        self.assertEqual(ornek_nokta(100.0), 16)
        self.assertEqual(ornek_nokta(50.0), 10)
        self.assertEqual(ornek_nokta(10.7), 6)
        self.assertEqual(ornek_nokta(1000.0), 27)
        # Annex A, A.4.3 / Formula A.1: 2,100 m2 -> ceil(56.7) = 57.
        self.assertEqual(ornek_nokta(2100.0), 57)

    def test_kacak(self):
        self.assertGreater(basinc_kacak_debi(0.02, 12.5), 0)
        with self.assertRaises(ValueError):
            basinc_kacak_debi(0.02, 12.5, cd=-0.65)
        with self.assertRaises(ValueError):
            basinc_kacak_debi(0.02, 12.5, cd=1.2)

    def test_hepa(self):
        self.assertEqual(hepa_sayisi(6000.0, 1000.0), 6)
        self.assertEqual(hepa_sayisi(6100.0, 1000.0), 7)
        with self.assertRaises(ValueError):
            hepa_sayisi(float("inf"), 1000.0)
        with self.assertRaises(ValueError):
            hepa_sayisi(6000.0, float("nan"))

    def test_yuk(self):
        duy, giz = isi_nem_yuku(3600.0, 5.0, 2.0)
        self.assertAlmostEqual(duy, 1.2 * 1.005 * 5.0, places=3)
        self.assertAlmostEqual(giz, 1.2 * 2.0 / 1000.0 * 2500.0, places=3)

    def test_maco(self):
        # TDDa=10mg, MBS=100kg, SF=1000, TDDb=20mg -> 50 000 mg
        self.assertAlmostEqual(maco(10.0, 20.0, 100.0), 50000.0)
        self.assertAlmostEqual(maco_yuzey_limiti(10.0, 20.0, 100.0, 50.0), 1000.0)
        # Eski parametre açıkça kullanımdan kaldırılır ve MACO kütlesini değiştirmez.
        with self.assertWarns(DeprecationWarning):
            self.assertAlmostEqual(
                maco(10.0, 20.0, 100.0, paylasilan_alan_m2=50.0), 50000.0
            )
        with self.assertRaises(ValueError):
            maco_yuzey_limiti(10.0, 20.0, 100.0, 0.0)

    def test_hatalar(self):
        for fn in (
            lambda: ach_debi(0, 20),
            lambda: ach_debi(float("nan"), 20),
            lambda: ach_debi(100, float("inf")),
            lambda: iso_ust_limit(10),
            lambda: ornek_nokta(0),
            lambda: basinc_kacak_debi(0, 12.5),
            lambda: hepa_sayisi(0),
            lambda: isi_nem_yuku(0),
            lambda: isi_nem_yuku(100, float("nan"), 2),
            lambda: isi_nem_yuku(100, 5, float("inf")),
            lambda: maco(0, 1, 1),
        ):
            with self.assertRaises(ValueError):
                fn()


if __name__ == "__main__":
    unittest.main()
