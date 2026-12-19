# Changelog

## Unreleased

- CI'a Ruff lint, %85 branch coverage esigi ve source/wheel paket derleme kontrolleri eklendi.
- Geliştirme bagimliliklari ve test komutlari README/pyproject.toml ile eslestirildi.
- README'deki dogalgaz modulu tanimi, standart teyit durumunu abartmayacak sekilde duzeltildi.

- Yagmur suyu boru capi tablosu ust siniri asildiginda varsayilan DN 250 sonucu
  uretmek yerine acik hata verir; tablo siniri testlerle guvenceye alindi.
- Colebrook/Reynolds fonksiyonlarinda gecersiz fiziksel girdiler ve sonlu olmayan
  sayilar reddedilir; iterasyon siniri asildiginda yakinsamama hatasi bildirilir.
- Dogalgaz hizi ve basin kaybi hesaplarinda basinc, puruzluluk ve yerel kayip
  katsayilarinin dogrulamasi sikilastirildi.
- Baca cekisi hesabina mutlak sicaklik ve sonlu giris kontrolleri eklendi.
- README, katalog durumu ve standart teyit belgesi muhendislik kullanim sinirlarini
  daha acik ifade edecek sekilde guncellendi.

## 1.0.0

- gas/gaz modulleri birlestirildi: tek kaynak `mekanik_hesap/gaz/`.
  `mekanik_hesap.gas` geriye uyumluluk shim olarak korundu.
- KATALOG.md: Dogalgaz satiri tek modul olarak guncellendi.
- README.md: Ilk kanitli modul referansi `gaz/` olarak duzeltildi.
- CI/CD: GitHub Actions test workflow eklendi (.github/workflows/tests.yml).
- Versiyon 0.1.0 -> 1.0.0.

## 0.1.0

- 126 hesap, 15 kategori (`KATALOG.md`).
- 196 test (`tests/`, `unittest discover` ile yesil).
- Paket dagitimi: `pyproject.toml` (setuptools), `pip install -e .`.
