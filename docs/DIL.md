# Dil politikası

Bu doküman, kodda hangi dilin nerede kullanıldığını tanımlar. Yeni kod ve
değişiklikler bu kurallara uymalıdır.

## Kurallar

| Öğe | Dil | Örnek |
|---|---|---|
| Public fonksiyon, parametre ve modül adları | Türkçe, ASCII (`ı ğ ş ç ö ü` yok) | `devre_debisi`, `yol_katsayi`, `debi_m3h` |
| Özel (`_` ile başlayan) adlar | Türkçe, ASCII | `_tuple_yap`, `_SU_OMZGUL_ISI` |
| Sabit tablo anahtarları | Veri dosyasında Türkçe ASCII; anahtar tipi JSON'da belirtilir | `"nc_hedef"`, `"sehir_koord"` |
| Hata mesajları (`ValueError`, `DeprecationWarning`) | Türkçe, doğru karakterlerle | `"debi pozitif olmalı"` |
| Docstring ve yorumlar | Türkçe, doğru karakterlerle | `"""Devre debisi, kW -> m3/h."""` |
| Birim soneki | Küçük harf, `_` ile ayrılmış | `_m3h`, `_mm2`, `_dt_k` (bkz. `BIRIM-SISTEMI.md`) |
| Dayanak / standart referansı | Standart kodu olarak, Türkçe cümle içinde | `TS EN 12464-1`, `IEC 60364` |
| `CHANGELOG.md` ve dokümanlar | Türkçe, doğru karakterlerle | |
| Araç ve paket adları (`pyproject`, `pytest`, `ruff`, `mkdocs`) | İngilizce (araç adının kendisi) | |

Gerekçe: Kütüphanenin hedef kitlesi Türkçe konuşan mekanik tesisat
mühendisleridir; ancak paket, `pip` ve Python ekosistemiyle entegrasyon
için tanımlayıcılar ASCII kalır. Türkçe karakter içeren tanımlayıcı Python'da
geçerlidir ancak dağıtım, dosya sistemi ve bazı araçlarda sorun çıkarabilir.

## Mevcut durum

Politika, kodun bugünkü hâlini tanımlar. Eski bir ad bu kurallara uymuyorsa
yeni ad eklenmez; değişiklik dokunulan satırda yapılır. Bu dosya, politikanın
kendisi değiştiğinde güncellenir.

## Kontrol

- Örnekler `docs/kullanim.md` içinde yer alır; `tests/test_kullanim_belgeleri.py`
  bu örnekleri çalıştırır.
- Politika değişirse bu dosya ve `CHANGELOG.md` birlikte güncellenir.
