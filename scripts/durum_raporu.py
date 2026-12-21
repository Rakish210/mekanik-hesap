"""docs/DURUM.md dosyasını tek kaynaklardan üretir.

Kaynaklar:
- docs/KATALOG.md: kategori başlıkları (bildirilen sayı) ve madde listesi.
- mekanik_hesap/**/*.py, elektrik_hesap/**/*.py ve yardimci_veri/**/*.py:
  genel (alt çizgisiz) fonksiyonlar ve DOGRULAMA_DURUMU işaretli modüller.
- docs/STANDART-TEYIT.md: "Genel sonuç" tablosundaki doğrulama sayıları.

Kullanim:
  python scripts/durum_raporu.py          # docs/DURUM.md yazar
  python scripts/durum_raporu.py --check  # dosya güncel değilse hata verir
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KATALOG = ROOT / "docs" / "KATALOG.md"
STANDART = ROOT / "docs" / "STANDART-TEYIT.md"
PAKETLER = (ROOT / "mekanik_hesap", ROOT / "elektrik_hesap", ROOT / "yardimci_veri")
CIKTI = ROOT / "docs" / "DURUM.md"

_KATEGORI = re.compile(r"^## (\d+)\. (.+?) \((\d+)\)\s*$")
_MADDE = re.compile(r"^\d+\. \S")
_TABLO = re.compile(r"^\| (.+?) \| (\d+ / \d+) \|\s*$")
_DURUM = re.compile(r'^DOGRULAMA_DURUMU = "dogrulanmamis"', re.M)


def katalog_ozeti() -> tuple[list[tuple[str, int, int]], list[str]]:
    """Kategori adı, bildirilen sayı, gerçek madde sayısı listesini döndürür."""
    kategoriler: list[tuple[str, int, int]] = []
    hatalar: list[str] = []
    aktif: tuple[str, int] | None = None
    gercek = 0

    def kapat() -> None:
        if aktif is not None:
            kategoriler.append((aktif[0], aktif[1], gercek))
            if aktif[1] != gercek:
                hatalar.append(
                    f"{aktif[0]}: başlıktaki sayı {aktif[1]}, gerçek madde {gercek}"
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
    """Genel API'deki (özel olmayan modül, alt çizgisiz) fonksiyon adlarını döndürür."""
    adlar: list[str] = []
    for yol in sorted(y for paket in PAKETLER for y in paket.rglob("*.py")):
        if yol.name.startswith("_") and yol.name != "__init__.py":
            continue
        agac = ast.parse(yol.read_text(encoding="utf-8"))
        for dugum in agac.body:
            if isinstance(dugum, ast.FunctionDef) and not dugum.name.startswith("_"):
                adlar.append(f"{yol.relative_to(ROOT)}:{dugum.name}")
    return adlar


def isaretli_moduller() -> list[str]:
    """DOGRULAMA_DURUMU = 'dogrulanmamis' işaretli dosyaları döndürür."""
    return sorted(
        str(yol.relative_to(ROOT))
        for yol in (y for paket in PAKETLER for y in paket.rglob("*.py"))
        if _DURUM.search(yol.read_text(encoding="utf-8"))
    )


def standart_tablosu() -> list[tuple[str, str]]:
    """STANDART-TEYIT.md 'Genel sonuç' tablosundaki satırları döndürür."""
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
    isaretliler = isaretli_moduller()
    tablo = standart_tablosu()

    satirlar = [
        "# Durum raporu",
        "",
        "> Bu dosya `scripts/durum_raporu.py` tarafından üretilir. Elle düzenlemeyin;",
        "> sayılar kaynak dosyalardan okunur.",
        "",
        "## Katalog",
        "",
        f"- Kategori sayısı: {len(kategoriler)}",
        f"- Katalog hesabı: {sum(g for _, _, g in kategoriler)}",
        "",
        "| Kategori | Bildirilen | Gerçek |",
        "|---|---:|---:|",
    ]
    satirlar += [
        f"| {ad} | {bildirilen} | {gercek} |" for ad, bildirilen, gercek in kategoriler
    ]
    satirlar += [
        "",
        "## Kod",
        "",
        f"- Genel (alt çizgisiz) fonksiyon sayısı: {len(fonksiyonlar)}",
        f"- Doğrulanmamış olarak işaretli dosya sayısı: {len(isaretliler)}",
    ]
    satirlar += [f"  - `{yol}`" for yol in isaretliler]
    satirlar += [
        "",
        "## Doğrulama (STANDART-TEYIT.md'den)",
        "",
        "| Ölçüt | Durum |",
        "|---|---:|",
    ]
    satirlar += [f"| {ad} | {durum} |" for ad, durum in tablo]
    satirlar.append("")
    return "\n".join(satirlar), hatalar


def main(argv: list[str]) -> int:
    icerik, hatalar = uret()
    if hatalar:
        print("Katalog tutarsız:", *hatalar, sep="\n  - ")
        return 1
    if "--check" in argv:
        mevcut = CIKTI.read_text(encoding="utf-8") if CIKTI.exists() else ""
        if mevcut != icerik:
            print(
                "docs/DURUM.md güncel değil. 'python scripts/durum_raporu.py' çalıştırın."
            )
            return 1
        print("docs/DURUM.md güncel.")
        return 0
    CIKTI.write_text(icerik, encoding="utf-8")
    print(f"Yazıldı: {CIKTI.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
