# Durum raporu

> Bu dosya `scripts/durum_raporu.py` tarafindan uretilir. Elle duzenlemeyin;
> sayilar kaynak dosyalardan okunur.

## Katalog

- Kategori sayisi: 15
- Katalog hesabi: 126

| Kategori | Bildirilen | Gercek |
|---|---:|---:|
| Isıtma | 14 | 14 |
| İklimlendirme | 12 | 12 |
| Havalandırma | 12 | 12 |
| Sıhhi Tesisat | 13 | 13 |
| Güneş Enerjisi | 5 | 5 |
| Havuz Tesisatı | 4 | 4 |
| Yangın Tesisatı | 10 | 10 |
| Doğalgaz | 8 | 8 |
| Asansör | 2 | 2 |
| Basınçlı Hava | 4 | 4 |
| Medikal Gaz | 5 | 5 |
| Temiz Oda | 4 | 4 |
| Yardımcı Hesaplar | 7 | 7 |
| Elektrik, Tesisat Arayüzü | 20 | 20 |
| Ek Hesaplar | 6 | 6 |

## Kod

- Genel (alt cizgisiz) fonksiyon sayisi: 213
- Dogrulanmamis olarak isaretli dosya sayisi: 16
  - `mekanik_hesap/asansor/asansor.py`
  - `mekanik_hesap/basincli_hava/basincli_hava.py`
  - `mekanik_hesap/ek/baca_cekis.py`
  - `mekanik_hesap/ek/lejyonella.py`
  - `mekanik_hesap/ek/sismik_aski.py`
  - `mekanik_hesap/elektrik/__init__.py`
  - `mekanik_hesap/elektrik/guc.py`
  - `mekanik_hesap/elektrik/kablo.py`
  - `mekanik_hesap/elektrik/koruma.py`
  - `mekanik_hesap/gaz/__init__.py`
  - `mekanik_hesap/hvac/havalandirma.py`
  - `mekanik_hesap/medikal/__init__.py`
  - `mekanik_hesap/su/havuz.py`
  - `mekanik_hesap/su/sihhi.py`
  - `mekanik_hesap/temiz_oda/__init__.py`
  - `mekanik_hesap/yangin/__init__.py`

## Dogrulama (STANDART-TEYIT.md'den)

| Olcut | Durum |
|---|---:|
| Tekil hedef kayıt | 88 / 88 |
| Kodda mevcut | 88 / 88 |
| Testlerde doğrudan fonksiyon çağrısı bulunan | 88 / 88 |
| Bağımsız matematiksel doğrulama (test örneklerinden ayrı kaynak/elle referans karşılaştırması) | 7 / 88 |
| Madde/baskı bazında standart doğrulaması | 0 / 88 |
| Projeye özel kullanım onayı | 0 / 88 |
