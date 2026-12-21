"""Sabit tablolarin JSON veri dosyalarindan yuklenmesi.

Veri dosyaları ``mekanik_hesap/veri/<ad>.json`` konumundadir. Her dosya
su alanlara sahiptir: ``ad``, ``açıklama``, ``kapsayici`` ("dict",
"list" veya "tuple"), ``anahtar_tipi`` ("int", "str" veya null) ve
``veri``.
"""

from __future__ import annotations

import json
from importlib import resources
from typing import Any

__all__ = ["yukle"]


def _tuple_yap(deger: Any) -> Any:
    if isinstance(deger, list):
        return tuple(_tuple_yap(x) for x in deger)
    if isinstance(deger, dict):
        return {k: _tuple_yap(v) for k, v in deger.items()}
    return deger


def yukle(ad: str) -> Any:
    """``veri/<ad>.json`` dosyasini yukleyip orijinal Python yapisina cevirir."""
    metin = (resources.files("mekanik_hesap") / "veri" / f"{ad}.json").read_text(
        encoding="utf-8"
    )
    kayit = json.loads(metin)
    kapsayici = kayit["kapsayici"]
    veri = kayit["veri"]
    if kapsayici == "dict":
        if kayit["anahtar_tipi"] == "int":
            veri = {int(k): v for k, v in veri.items()}
        return {k: _tuple_yap(v) for k, v in veri.items()}
    if kapsayici == "list":
        return [_tuple_yap(x) for x in veri]
    return _tuple_yap(veri)
