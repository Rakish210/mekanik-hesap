# Durum raporu

> Bu dosya `scripts/durum_raporu.py` tarafından üretilir. Elle düzenlemeyin;
> sayılar kaynak dosyalardan okunur.

## Katalog

- Kategori sayısı: 15
- Katalog hesabı: 126

| Kategori | Bildirilen | Gerçek |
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

- Genel (alt çizgisiz) fonksiyon sayısı: 213
- Doğrulanmamış olarak işaretli dosya sayısı: 17
  - `mekanik_hesap/asansor/asansor.py`
  - `mekanik_hesap/basincli_hava/basincli_hava.py`
  - `mekanik_hesap/ek/baca_cekis.py`
  - `mekanik_hesap/ek/lejyonella.py`
  - `mekanik_hesap/ek/sismik_aski.py`
  - `mekanik_hesap/elektrik_hesap/__init__.py`
  - `mekanik_hesap/elektrik_hesap/guc.py`
  - `mekanik_hesap/elektrik_hesap/kablo.py`
  - `mekanik_hesap/elektrik_hesap/koruma.py`
  - `mekanik_hesap/gaz/__init__.py`
  - `mekanik_hesap/gunes/gunes.py`
  - `mekanik_hesap/hvac/havalandirma.py`
  - `mekanik_hesap/medikal/__init__.py`
  - `mekanik_hesap/su/havuz.py`
  - `mekanik_hesap/su/sihhi.py`
  - `mekanik_hesap/temiz_oda/__init__.py`
  - `mekanik_hesap/yangin/__init__.py`

## Doğrulama (STANDART-TEYIT.md'den)

| Ölçüt | Durum |
|---|---:|
| Kayıt başlığı (kamuya açık hedefler + özel yardımcı) | 89 / 89 |
| Kamuya açık hedef fonksiyon giriş noktası | 88 / 88 |
| Özel yardımcı fonksiyon kaydı | 1 / 1 |
| Benzersiz kısa fonksiyon adı | 86 / 86 |
| Kodda mevcut kamuya açık hedef giriş noktası | 88 / 88 |
| Testlerde doğrudan çağrısı bulunan benzersiz kısa ad | 86 / 86 |
| Yayımlı kaynakta sayısal örnekle ayrıca karşılaştırılan hedef | 7 / 88 |
| Madde/baskı bazında standart doğrulaması | 0 / 88 |
| Projeye özel kullanım onayı | 0 / 88 |
