"""HVAC havalandirma ve iklimlendirme: dogrulama dallari ve formul testleri.

Beklenen degerler ilgili fonksiyonun docstring'indeki formulden elle
hesaplanmistir. Bu testler regresyon ve girdi-denetim kapsamini saglar;
standart teyidi degildir (bkz. docs/STANDART-TEYIT.md).
"""

import math
import unittest

from mekanik_hesap.hvac import havalandirma as H
from mekanik_hesap.hvac import iklimlendirme as I


class TestHavalandirmaFormul(unittest.TestCase):
    def test_taze_hava_ve_hata(self):
        self.assertAlmostEqual(H.taze_hava(4, 30.0), 120.0)
        with self.assertRaises(ValueError):
            H.taze_hava(0)

    def test_hava_degisim_hata(self):
        with self.assertRaises(ValueError):
            H.hava_degisim(-1.0, 3.0)

    def test_kanal_basinc_kaybi(self):
        # (0.02*10/0.3 + 2.5) * 1.2 * 5^2 / 2 = 47.5
        self.assertAlmostEqual(
            H.kanal_basinc_kaybi(10.0, 0.3, 5.0, 1.2, 0.02, 2.5), 47.5
        )
        for args in ((-1.0, 0.3, 5.0), (10.0, 0.0, 5.0), (10.0, 0.3, 0.0)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                H.kanal_basinc_kaybi(*args)

    def test_fan_gucu(self):
        # 3600 m3/h = 1 m3/s; P = 1 * 100 / 0.5 / 1000 = 0.2 kW
        self.assertAlmostEqual(H.fan_gucu(3600.0, 100.0, 0.5), 0.2)
        with self.assertRaises(ValueError):
            H.fan_gucu(3600.0, 100.0, 0.0)
        with self.assertRaises(ValueError):
            H.fan_gucu(0.0, 100.0)

    def test_duman_zonu_ve_otopark_davlumbaz_merdiven(self):
        self.assertAlmostEqual(H.duman_zonu(100.0, 3.0, 6.0), 1800.0)
        self.assertAlmostEqual(H.otopark_debi(10), 3000.0)
        self.assertAlmostEqual(H.davlumbaz_debi(2.0), 2000.0)
        # kapi_adet * A(2 m2) * v(1 m/s) = 4 m3/s = 14400 m3/h
        self.assertAlmostEqual(H.merdiven_basinc(2), 2 * 2.0 * 1.0 * 3600.0)
        for fn, arg in (
            (H.duman_zonu, (0.0, 3.0)),
            (H.otopark_debi, (0,)),
            (H.davlumbaz_debi, (0.0,)),
            (H.merdiven_basinc, (0,)),
        ):
            with self.subTest(fn=fn.__name__), self.assertRaises(ValueError):
                fn(*arg)

    def test_tuvalet_ve_endustriyel_egzoz(self):
        self.assertAlmostEqual(H.tuvalet_egzoz(2, 1), 2 * 90.0 + 50.0)
        self.assertAlmostEqual(H.endustriyel_egzoz(2.0, 0.5), 2.0 * 0.5 * 3600.0)
        with self.assertRaises(ValueError):
            H.tuvalet_egzoz(-1)
        with self.assertRaises(ValueError):
            H.endustriyel_egzoz(0.0, 0.5)

    def test_susturucu_kaybi_olcekleme(self):
        # dP = dp_katalog * (v_tasarim / v_katalog)^2
        self.assertAlmostEqual(H.susturucu_kaybi(100.0, 4.0, 2.0), 400.0)
        with self.assertRaises(ValueError):
            H.susturucu_kaybi(100.0, 0.0, 2.0)

    def test_duman_plumu_alev_bolgesi(self):
        # Q=1000 kW, A=1 m2: D=sqrt(4/pi); L=0.235*Q^0.4 - 1.02*D
        q = 1000.0
        d = math.sqrt(4.0 / math.pi)
        alev = 0.235 * q**0.4 - 1.02 * d
        z = 1.0
        self.assertLess(z, alev)
        sonuc = H.duman_plumu_debisi(q, 1.0, z, 20.0, 0.7)
        beklenen = 0.0056 * (0.7 * q) * z / alev
        self.assertAlmostEqual(sonuc["kitle_debisi_kg_s"], beklenen, places=6)
        self.assertAlmostEqual(sonuc["alev_yuksekligi_m"], alev, places=6)
        self.assertGreater(sonuc["hacim_debisi_m3_h"], 0.0)

    def test_duman_plumu_ust_bolge_ve_hata(self):
        q = 1000.0
        sonuc_dusuk = H.duman_plumu_debisi(q, 1.0, 5.0, 20.0)["kitle_debisi_kg_s"]
        sonuc_yuksek = H.duman_plumu_debisi(q, 1.0, 10.0, 20.0)["kitle_debisi_kg_s"]
        self.assertGreater(sonuc_yuksek, sonuc_dusuk)
        with self.assertRaises(ValueError):
            H.duman_plumu_debisi(q, 1.0, 5.0, 20.0, konvektif_pay=0.0)
        with self.assertRaises(ValueError):
            H.duman_plumu_debisi(math.nan, 1.0, 5.0, 20.0)

    def test_nonfinite_and_boolean_inputs_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        checks = (
            ("taze_hava", lambda x: H.taze_hava(x)),
            ("hava_degisim", lambda x: H.hava_degisim(x, 2.0)),
            ("kanal_basinc_kaybi", lambda x: H.kanal_basinc_kaybi(10.0, 0.3, x)),
            ("fan_gucu", lambda x: H.fan_gucu(1000.0, x)),
            ("duman_zonu", lambda x: H.duman_zonu(x, 3.0)),
            ("otopark_debi", lambda x: H.otopark_debi(x)),
            ("davlumbaz_debi", lambda x: H.davlumbaz_debi(x)),
            ("siginak_debi", lambda x: H.siginak_debi(x)),
            ("merdiven_basinc", lambda x: H.merdiven_basinc(x)),
            ("tuvalet_egzoz", lambda x: H.tuvalet_egzoz(1, 0, x)),
            ("endustriyel_egzoz", lambda x: H.endustriyel_egzoz(x, 1.0)),
            ("susturucu_kaybi", lambda x: H.susturucu_kaybi(x, 1.0, 1.0)),
        )
        for value in invalid:
            for name, function in checks:
                with (
                    self.subTest(function=name, value=value),
                    self.assertRaises(ValueError),
                ):
                    function(value)

    def test_integer_counts_must_not_be_fractional(self):
        for function in (
            lambda: H.taze_hava(2.5),
            lambda: H.otopark_debi(2.5),
            lambda: H.siginak_debi(2.5),
            lambda: H.merdiven_basinc(2.5),
            lambda: H.tuvalet_egzoz(1.5),
            lambda: H.merdiven_basinc_senaryosu(1.5, 1.0, 2.0, 1.0, 0, 0.0, 50.0, 1.0),
        ):
            with self.assertRaises(ValueError):
                function()

    def test_merdiven_basinc_senaryosu_girdi_denetimi(self):
        with self.assertRaises(ValueError):
            H.merdiven_basinc_senaryosu(1, 1.0, 2.0, 1.0, 0, 0.0, 50.0, 1.0, cd=0.0)


class TestIklimlendirmeFormul(unittest.TestCase):
    def test_nonfinite_and_boolean_inputs_are_rejected(self):
        invalid = (math.nan, math.inf, -math.inf, True)
        checks = (
            ("sogutma_yuku", lambda x: I.sogutma_yuku([x])),
            ("fancoil_secimi", lambda x: I.fancoil_secimi(x, [1000.0])),
            ("santral_debi", lambda x: I.santral_debi(10.0, x)),
            ("vrf_dagilimi", lambda x: I.vrf_dagilimi([x])),
            ("chiller_kapasite", lambda x: I.chiller_kapasite(10.0, x)),
            ("kule_kapasite", lambda x: I.kule_kapasite(10.0, x)),
            ("nem_miktari", lambda x: I.nem_miktari(10.0, x)),
            ("soguk_su_boru", lambda x: I.soguk_su_boru(x)),
            ("kondens_drenaj", I.kondens_drenaj),
            ("kanal_kesiti", lambda x: I.kanal_kesiti(x)),
            ("menfez_adet", lambda x: I.menfez_adet(x, 100.0)),
            ("taze_hava_orani", lambda x: I.taze_hava_orani(x, 100.0)),
        )
        for value in invalid:
            for name, function in checks:
                with (
                    self.subTest(function=name, value=value),
                    self.assertRaises(ValueError),
                ):
                    function(value)

    def test_overflow_outputs_are_rejected(self):
        with self.assertRaises(ValueError):
            I.sogutma_yuku([1e308, 1e308])
        with self.assertRaises(ValueError):
            I.vrf_dagilimi([1e308, 1e308])
        with self.assertRaises(ValueError):
            I.chiller_kapasite(1e308, 1e308)

    def test_sogutma_yuku(self):
        self.assertAlmostEqual(I.sogutma_yuku([1000.0, 500.0]), 1650.0)
        with self.assertRaises(ValueError):
            I.sogutma_yuku([])

    def test_fancoil_secimi_ilk_yeterli(self):
        # yuk 1500 W * 1.1 = 1650 W; ilk yeterli katalog cihazi 1800 W
        self.assertAlmostEqual(
            I.fancoil_secimi(1500.0, [1000.0, 1800.0, 2500.0]), 1800.0
        )

    def test_santral_debi_dogrusallik(self):
        temel = I.santral_debi(10.0, dt_k=8.0)
        self.assertAlmostEqual(I.santral_debi(20.0, dt_k=8.0), 2 * temel, places=6)
        self.assertAlmostEqual(I.santral_debi(10.0, dt_k=16.0), temel / 2, places=6)

    def test_vrf_ve_chiller(self):
        self.assertAlmostEqual(I.vrf_dagilimi([10.0, 10.0]), 18.0)
        self.assertAlmostEqual(I.chiller_kapasite(1000.0), 1100.0)
        with self.assertRaises(ValueError):
            I.vrf_dagilimi([10.0], diversity=0.0)

    def test_kule_kapasite(self):
        qrej, debi = I.kule_kapasite(1000.0, 200.0, dt_k=5.0)
        self.assertAlmostEqual(qrej, 1200.0)
        self.assertGreater(debi, 0.0)
        with self.assertRaises(ValueError):
            I.kule_kapasite(0.0, 200.0)

    def test_nem_miktari(self):
        # 1000 m3/h * 1.2 kg/m3 * 2 g/kg / 1000 = 2.4 kg/h
        self.assertAlmostEqual(I.nem_miktari(1000.0, 2.0), 2.4)
        with self.assertRaises(ValueError):
            I.nem_miktari(0.0, 2.0)

    def test_soguk_su_boru_yuvarlama(self):
        self.assertEqual(I.soguk_su_boru(10.0, 1.0), 65.0)
        with self.assertRaises(ValueError):
            I.soguk_su_boru(10.0, 0.0)

    def test_kondens_drenaj_kademeleri(self):
        self.assertEqual(I.kondens_drenaj(5), 20)
        self.assertEqual(I.kondens_drenaj(10), 25)
        self.assertEqual(I.kondens_drenaj(50), 32)
        self.assertEqual(I.kondens_drenaj(100), 40)
        with self.assertRaises(ValueError):
            I.kondens_drenaj(0)

    def test_kanal_kesiti(self):
        alan, cap = I.kanal_kesiti(3600.0, 5.0)
        self.assertAlmostEqual(alan, 0.2)
        self.assertAlmostEqual(cap, math.sqrt(0.8 / math.pi) * 1000.0, places=6)
        with self.assertRaises(ValueError):
            I.kanal_kesiti(0.0, 5.0)

    def test_menfez_ve_taze_hava_orani(self):
        self.assertEqual(I.menfez_adet(1000.0, 300.0), 4)
        self.assertAlmostEqual(I.taze_hava_orani(100.0, 400.0), 25.0)
        with self.assertRaises(ValueError):
            I.menfez_adet(0.0, 300.0)
