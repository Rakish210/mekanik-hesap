# Katkida bulunma

Bu depo mekanik tesisat hesaplari icerir. Hesap hatalari can ve mal guvenligini etkileyebilir; bu nedenle katkilar asagidaki kurallara uymalidir.

## Ortam kurulumu

```bash
pip install -e ".[dev]"
```

Arac surumleri (`ruff==0.6.9`, `mypy==1.11.2`) pre-commit ile ayni tutulur; surumu yukseltmeden once her iki yer birlikte guncellenmelidir.

## Kontrolleri calistirma

Bir degisiklik gondermeden once asagidaki komutlar yerel olarak gecmelidir:

```bash
ruff check mekanik_hesap tests scripts
ruff format --check mekanik_hesap tests
mypy
python scripts/durum_raporu.py --check
python scripts/birim_denetimi.py
coverage run -m pytest -q
coverage json -o coverage.json && python scripts/check_module_coverage.py
python -m build
```

`docs/DURUM.md` degistiyse `python scripts/durum_raporu.py` ile yeniden uretin.

## Hesap eklerken / degistirirken

1. **Standart kaynagi.** Her modul, dayandigi standardi dosya basinda belirtir (ornek: `TS EN 12831`). Bilinmeyen standart uydurulmaz; `[STANDART-TEYIT]` yazilir.
2. **Kopyalama yok.** Harici sitelerden metin, tablo veya formul kopyalanmaz. Formul bagimsiz bir kaynaktan (standart veya kaynak kitap) yeniden yazilir.
3. **Docstring ve birim.** Her public fonksiyonun docstring'i ve birimleri olmalidir (Google stili).
4. **Test ve bagimsiz referans.** Her hesap icin en az bir test ve mumkunse bagimsiz bir referans ornegi bulunmalidir.
5. **Birim soneki.** Birimli parametreler birim soneki tasir (`docs/BIRIM-SISTEMI.md`). Boyutsuz parametreler docstring'de "boyutsuz" olarak belirtilir.
6. **Dogrulama yardimcilari.** Girdi kontrolleri `mekanik_hesap/_dogrulama.py` icindeki yardimcilarla yapilir; satir ici `math.isfinite` kullanilmaz.
7. **Dogrulama durumu.** Standart teyidi tamamlanmamis bir modul `DOGRULAMA_DURUMU = "dogrulanmamis"` isaretiyle kalir. Standart teyidi tamamlanmadan bu isaret kaldirilmaz.

## Taban listeleri

- `docs/birim-taban.txt` (birim soneksiz eski parametreler) yalnizca **kuculmelidir**. Yeni bir kayit eklemek icin bir gerekce ve kod incelemesi gerekir. Taban `python scripts/birim_denetimi.py --update` ile yeniden yazilir.
- Taban disi yeni bir birim ihlali CI'da hata verir.

## Surum

Surum numarasi `pyproject.toml` icinde tutulur. Kararli API garantisi verilmeden once `1.0.0` etiketi kullanilmaz. Yayim, `vX.Y.Z` etiketi itilerek otomatik yapilir (`.github/workflows/release.yml`).

## Dil

Kullaniciya donuk metinler (hata mesajlari, docstring, dokumanlar) Turkcedir. Kod tanimlayicilari ve yorumlari da Turkce ASCII kullanabilir; ayni dosyada tutarli olunmalidir.
