"""docs/DURUM.md dosyasini tek kaynaklardan uretir.

Kaynaklar:
- docs/KATALOG.md: kategori basliklari (declared sayi) ve madde listesi.
- mekanik_hesap/**/*.py: genel (alt cizgisiz) fonksiyonlar ve
  DOGRULAMA_DURUMU isaretli modüller.
- docs/STANDART-TEYIT.md: "Genel sonuc" tablosundaki dogrulama sayilari.

Kullanim:
  python scripts/durum_raporu.py          # docs/DURUM.md yazar
  python scripts/durum_raporu.py --check  # dosya guncel degilse hata verir
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KATALOG = ROOT / "docs" / "KATALOG.md"
STANDART = ROOT / "docs" / "STANDART-TEYIT.md"
PAKET = ROOT / "mekanik_hesap"
CIKTI = ROOT / "docs" / "DURUM.md"

_KATEGORI = re.compile(r"^## (\d+)\. (.+?) \((\d+)\)\s*$")
_MADDE = re.compile(r"^\d+\. \S")
_TABLO = re.compile(r"^\| (.+?) \| (\d+ / \d+) \|\s*$")
_DURUM = re.compile(r'^DOGRULAMA_DURUMU = "dogrulanmamis"', re.M)


def katalog_ozeti() -> tuple[list[tuple[str, int, int]], list[str]]:
    """Kategori adi, bildirilen sayi, gercek madde sayisi listesini dondurur."""
    kategoriler: list[tuple[str, int, int]] = []
    hatalar: list[str] = []
    aktif: tuple[str, int] | None = None
    gercek = 0

    def kapat() -> None:
        if aktif is not None:
            kategoriler.append((aktif[0], aktif[1], gercek))
            if aktif[1] != gercek:
                hatalar.append(
                    f"{aktif[0]}: basliktaki sayi {aktif[1]}, gercek madde {gercek}"
                )

    for satir in KATALOG.read_text(encoding="utf-8").splitlines():
        m = _KATEGORI.match(satir)
        if m:
            kapat()
            aktif = (m.group(2), int(m.group(3)))
            gercek = 0
        elif satir.startswith("## "):
            kapat()
            aktif = None
        elif aktif is not None and _MADDE.match(satir):
            gercek += 1
    kapat()
    return kategoriler, hatalar


def genel_fonksiyonlar() -> list[str]:
    """Genel API'deki (ozel olmayan modul, alt cizgisiz) fonksiyon adlarini dondurur."""
    adlar: list[str] = []
    for yol in sorted(PAKET.rglob("*.py")):
        if yol.name.startswith("_") and yol.name != "__init__.py":
            continue
        agac = ast.parse(yol.read_text(encoding="utf-8"))
        for dugum in agac.body:
            if isinstance(dugum, ast.FunctionDef) and not dugum.name.startswith("_"):
                adlar.append(f"{yol.relative_to(ROOT)}:{dugum.name}")
    return adlar


def isaretli_modüller() -> list[str]:
    """DOGRULAMA_DURUMU = 'dogrulanmamis' isaretli dosyalari dondurur."""
    return sorted(
        str(yol.relative_to(ROOT))
        for yol in PAKET.rglob("*.py")
        if _DURUM.search(yol.read_text(encoding="utf-8"))
    )


def standart_tablosu() -> list[tuple[str, str]]:
    """STANDART-TEYIT.md 'Genel sonuc' tablosundaki satirlari dondurur."""
    satirlar: list[tuple[str, str]] = []
    icerde = False
    for satir in STANDART.read_text(encoding="utf-8").splitlines():
        if satir.startswith("## Genel sonu"):
            icerde = True
            continue
        if icerde and satir.startswith("## "):
            break
        if icerde:
            m = _TABLO.match(satir)
            if m:
                satirlar.append((m.group(1), m.group(2)))
    return satirlar


def uret() -> tuple[str, list[str]]:
    kategoriler, hatalar = katalog_ozeti()
    fonksiyonlar = genel_fonksiyonlar()
    isaretliler = isaretli_modüller()
    tablo = standart_tablosu()

    satirlar = [
        "# Durum raporu",
        "",
        "> Bu dosya `scripts/durum_raporu.py` tarafindan uretilir. Elle duzenlemeyin;",
        "> sayilar kaynak dosyalardan okunur.",
        "",
        "## Katalog",
        "",
        f"- Kategori sayisi: {len(kategoriler)}",
        f"- Katalog hesabi: {sum(g for _, _, g in kategoriler)}",
        "",
        "| Kategori | Bildirilen | Gercek |",
        "|---|---:|---:|",
    ]
    satirlar += [
        f"| {ad} | {bildirilen} | {gercek} |" for ad, bildirilen, gercek in kategoriler
    ]
    satirlar += [
        "",
        "## Kod",
        "",
        f"- Genel (alt cizgisiz) fonksiyon sayisi: {len(fonksiyonlar)}",
        f"- Dogrulanmamis olarak isaretli modul sayisi: {len(isaretliler)}",
    ]
    satirlar += [f"  - `{yol}`" for yol in isaretliler]
    satirlar += [
        "",
        "## Dogrulama (STANDART-TEYIT.md'den)",
        "",
        "| Olcut | Durum |",
        "|---|---:|",
    ]
    satirlar += [f"| {ad} | {durum} |" for ad, durum in tablo]
    satirlar.append("")
    return "\n".join(satirlar), hatalar


def main(argv: list[str]) -> int:
    icerik, hatalar = uret()
    if hatalar:
        print("Katalog tutarsiz:", *hatalar, sep="\n  - ")
        return 1
    if "--check" in argv:
        mevcut = CIKTI.read_text(encoding="utf-8") if CIKTI.exists() else ""
        if mevcut != icerik:
            print(
                "docs/DURUM.md guncel degil. 'python scripts/durum_raporu.py' calistirin."
            )
            return 1
        print("docs/DURUM.md guncel.")
        return 0
    CIKTI.write_text(icerik, encoding="utf-8")
    print(f"Yazildi: {CIKTI.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
