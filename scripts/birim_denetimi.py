"""Public API parametrelerinde birim soneki denetimi (ratchet).

Kural (docs/BIRIM-SISTEMI.md): dimensional bir parametrenin adi birim
sonekiyle bitmeli veya icermeli (ornek: debi_m3h, alan_m2, dt_k).
Eski, sonek icermeyen parametreler docs/birim-taban.txt icinde dondurulur;
yeni eklenen veya yeniden adlandirilan parametreler bu listede yoksa
denetim başarısız olur. Taban listesi zamanla kuculmelidir.

Kullanim:
  python scripts/birim_denetimi.py            # denetle (CI)
  python scripts/birim_denetimi.py --update   # tabani mevcut duruma gore yeniden yaz
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAKETLER = (ROOT / "mekanik_hesap", ROOT / "elektrik_hesap")
TABAN = ROOT / "docs" / "birim-taban.txt"

# Birim tokenleri: parametre adinin '_' ile ayrilmis parcalarindan biri olmali.
BIRIM_TOKENLERI = {
    "m",
    "cm",
    "mm",
    "dm",
    "km",
    "m2",
    "cm2",
    "mm2",
    "m3",
    "m3h",
    "m3s",
    "ls",
    "lmin",
    "l",
    "lt",
    "ldk",
    "dk",
    "s",
    "h",
    "saat",
    "gun",
    "yil",
    "ms",
    "mps",
    "kg",
    "mg",
    "kw",
    "w",
    "kva",
    "kwh",
    "kj",
    "j",
    "kcal",
    "pa",
    "kpa",
    "bar",
    "mbar",
    "mss",
    "mmhg",
    "c",
    "k",
    "deg",
    "ohm",
    "a",
    "v",
    "hz",
    "kv",
    "lux",
    "pct",
}


def _birim_var(ad: str) -> bool:
    return bool(set(ad.lower().split("_")) & BIRIM_TOKENLERI)


def ihlaller() -> list[str]:
    """Birim soneki olmayan public parametrelerin 'dosya:fonksiyon:parametre' listesi."""
    sonuc: list[str] = []
    for yol in sorted(y for paket in PAKETLER for y in paket.rglob("*.py")):
        if yol.name.startswith("_") and yol.name != "__init__.py":
            continue
        agac = ast.parse(yol.read_text(encoding="utf-8"))
        for dugum in agac.body:
            if not isinstance(dugum, ast.FunctionDef) or dugum.name.startswith("_"):
                continue
            args = dugum.args.posonlyargs + dugum.args.args + dugum.args.kwonlyargs
            for arg in args:
                if arg.arg in ("self", "cls") or _birim_var(arg.arg):
                    continue
                sonuc.append(
                    f"{yol.relative_to(ROOT).as_posix()}:{dugum.name}:{arg.arg}"
                )
    return sonuc


def taban_oku() -> set[str]:
    if not TABAN.exists():
        return set()
    return {
        satir.strip()
        for satir in TABAN.read_text(encoding="utf-8").splitlines()
        if satir.strip() and not satir.startswith("#")
    }


def main(argv: list[str]) -> int:
    mevcut = sorted(set(ihlaller()))
    if "--update" in argv:
        baslik = (
            "# Birim soneki olmayan public parametreler (dondurulmuş taban).\n"
            "# Yeni parametreler birim soneki tasimali; bu liste yalnizca kucultulmelidir.\n"
            "# Uretim: python scripts/birim_denetimi.py --update\n"
        )
        TABAN.write_text(baslik + "\n".join(mevcut) + "\n", encoding="utf-8")
        print(f"Taban yazıldı: {len(mevcut)} kayit")
        return 0

    taban = taban_oku()
    yeni = sorted(set(mevcut) - taban)
    temizlenen = sorted(taban - set(mevcut))
    if temizlenen:
        print(
            f"Bilgi: {len(temizlenen)} taban kaydi artik sonek tasiyor; tabandan silinebilir."
        )
    if yeni:
        print("Birim soneki olmayan yeni public parametreler:")
        for kayit in yeni:
            print(f"  - {kayit}")
        print("Parametreye birim soneki ekleyin (docs/BIRIM-SISTEMI.md).")
        return 1
    print(f"Birim denetimi gecti ({len(mevcut)} taban kaydi, yeni ihlal yok).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
