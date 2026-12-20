# Dil politikasi

Bu dokuman kodda hangi dilin nerede kullanildigini tanimlar. Yeni kod ve
degisiklikler bu kurallara uymalidir.

## Kurallar

| Oge | Dil | Ornek |
|---|---|---|
| Public fonksiyon, parametre ve modul adlari | Turkce, ASCII (`ı ğ ş ç ö ü` yok) | `devre_debisi`, `yol_katsayi`, `debi_m3h` |
| Ozel (`_` ile baslayan) adlar | Turkce, ASCII | `_tuple_yap`, `_SU_OMZGUL_ISI` |
| Sabit tablo anahtarlari | Veri dosyasinda Turkce ASCII; anahtar tipi JSON'da belirtilir | `"nc_hedef"`, `"sehir_koord"` |
| Hata mesajlari (`ValueError`, `DeprecationWarning`) | Turkce | `"debi pozitif olmali"` |
| Docstring ve yorumlar | Turkce | `"""Devre debisi, kW -> m3/h."""` |
| Birim soneki | Kucuk harf, `_` ile ayrilmis | `_m3h`, `_mm2`, `_dt_k` (bkz. `BIRIM-SISTEMI.md`) |
| Dayanak / standart referansi | Standart kodu olarak, Turkce cumle icinde | `TS EN 12464-1`, `IEC 60364` |
| `CHANGELOG.md` ve dokumanlar | Turkce | |
| Arac ve paket adlari (`pyproject`, `pytest`, `ruff`, `mkdocs`) | Ingilizce (arac adinin kendisi) | |

Gerekce: Kutuphanenin hedef kitlesi Turkce konusan mekanik tesisat
muhendisleridir; ancak paket, `pip` ve Python ekosistemiyle entegrasyon
icin tanimlayicilar ASCII kalir. Turkce karakter iceren tanimlayici Python'da
gecerlidir ancak dagitim, dosya sistemi ve bazi araclarda sorun cikarir.

## Mevcut durum

Politika, kodun bugunku halini tanimlar. Eski bir ad bu kurallara uymuyorsa
yeni ad eklenmez; degisiklik dokunulan satirda yapilir. Bu dosya, politikanin
kendisi degistiginde guncellenir.

## Kontrol

- Ornekler `docs/kullanim.md` icinde yer alir; `tests/test_kullanim_belgeleri.py`
  bu ornekleri calistirir.
- Politika degisirse bu dosya ve `CHANGELOG.md` birlikte guncellenir.
