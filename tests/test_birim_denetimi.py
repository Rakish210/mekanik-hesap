"""Birim soneki denetimi testleri."""

import importlib.util
import unittest
from pathlib import Path

_SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "birim_denetimi.py"


def _modul():
    spec = importlib.util.spec_from_file_location("birim_denetimi", _SCRIPT)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


class TestBirimDenetimi(unittest.TestCase):
    def test_birim_soneki_taninir(self):
        modul = _modul()
        self.assertTrue(modul._birim_var("debi_m3h"))
        self.assertTrue(modul._birim_var("A_cm2"))
        self.assertTrue(modul._birim_var("t_c"))
        self.assertFalse(modul._birim_var("verim"))
        self.assertFalse(modul._birim_var("adet"))

    def test_repo_tabana_uyar(self):
        """Yeni birim soneksiz parametre eklenirse bu test ve CI basarisiz olur."""
        modul = _modul()
        yeni = set(modul.ihlaller()) - modul.taban_oku()
        self.assertEqual(sorted(yeni), [], "birim soneki eksik yeni parametreler")
