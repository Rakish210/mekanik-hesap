"""Havalandirma modulu testleri: 12 hesap."""

import unittest

from mekanik_hesap.hvac import havalandirma as H

SHELTER_FN = [n for n in ("siginak_debi",) if hasattr(H, n)][0]


class TestHavalandirma(unittest.TestCase):
    def test_taze_hava(self):
        self.assertAlmostEqual(H.taze_hava(10), 300.0)

    def test_hava_degisim(self):
        self.assertAlmostEqual(H.hava_degisim(200.0, 3.0), 600.0)

    def test_kanal_kaybi(self):
        dp = H.kanal_basinc_kaybi(10.0, 0.3, 5.0, 1.2, 0.02, 2.5)
        self.assertAlmostEqual(dp, (0.02 * 10.0 / 0.3 + 2.5) * 15.0)

    def test_fan(self):
        self.assertAlmostEqual(
            H.fan_gucu(1000.0, 500.0, 0.6), 1000.0 / 3600.0 * 500.0 / 0.6 / 1000.0
        )

    def test_duman(self):
        self.assertAlmostEqual(H.duman_zonu(100.0, 3.0), 1800.0)

    def test_otopark(self):
        self.assertAlmostEqual(H.otopark_debi(20), 6000.0)

    def test_davlumbaz(self):
        self.assertAlmostEqual(H.davlumbaz_debi(3.0), 3000.0)

    def test_duman_plumu_senaryosu(self):
        result = H.duman_plumu_debisi(
            yangin_gucu_kw=1000.0,
            yangin_alani_m2=1.0,
            arayuz_yuksekligi_m=5.0,
            duman_sicakligi_c=200.0,
            konvektif_pay=0.7,
        )
        self.assertAlmostEqual(result["alev_yuksekligi_m"], 2.5735522518)
        self.assertAlmostEqual(result["kitle_debisi_kg_s"], 10.0608148762)
        self.assertGreater(result["hacim_debisi_m3_h"], 0)
        with self.assertRaises(ValueError):
            H.duman_plumu_debisi(1000, 1, -0.01, 200, 0.7)

    def test_merdiven_basinc_senaryosu(self):
        result = H.merdiven_basinc_senaryosu(
            acik_kapi_adet=1,
            acik_kapi_genislik_m=0.9,
            acik_kapi_yukseklik_m=2.1,
            acik_kapi_hiz_ms=1.0,
            kapali_kapi_adet=5,
            kapali_kapi_sizinti_alani_m2=0.01,
            hedef_basinc_pa=50.0,
            kapali_kapi_net_alan_m2=1.89,
            yedek_payi=0.15,
        )
        self.assertAlmostEqual(result["acik_kapi_debisi_m3_h"], 6804.0)
        self.assertGreater(result["kapali_kapi_kacak_debisi_m3_h"], 0)
        self.assertGreater(
            result["yedekli_fan_debisi_m3_h"], result["toplam_debi_m3_h"]
        )
        self.assertAlmostEqual(result["kapali_kapi_basinc_kuvveti_N"], 94.5)
        with self.assertRaises(ValueError):
            H.merdiven_basinc_senaryosu(0, 0, 0, 0, 0, 0, 0, 0)

    def test_siginak(self):
        self.assertAlmostEqual(H.siginak_debi(50, 10.0), 500.0)
        with self.assertRaises(ValueError):
            H.siginak_debi(0, 10.0)

    def test_merdiven(self):
        self.assertAlmostEqual(H.merdiven_basinc(2), 14400.0)

    def test_tuvalet(self):
        self.assertAlmostEqual(H.tuvalet_egzoz(2, 1), 230.0)

    def test_endustriyel(self):
        self.assertAlmostEqual(H.endustriyel_egzoz(2.0, 0.5), 3600.0)

    def test_susturucu(self):
        self.assertAlmostEqual(H.susturucu_kaybi(50.0, 6.0, 4.0), 112.5)


if __name__ == "__main__":
    unittest.main()
