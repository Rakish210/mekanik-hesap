# mekanik-hesap

Mekanik tesisat hesap kütüphanesi: TTT/HBK/ML/keşif hesap motoru ve testler.

## Kapsam

- Isıtma, iklimlendirme, havalandırma, sıhhi tesisat, güneş enerjisi, havuz tesisatı, yangın tesisatı, doğalgaz, asansör, basınçlı hava, medikal gaz, temiz oda, yardımcı hesaplar ve elektrik tesisatı arayüz hesapları.
- Tam hesap listesi: `docs/KATALOG.md`.
- Kullanım örnekleri: `docs/kullanim.md`. Dil politikası: `docs/DIL.md`.
- Doğalgaz hesap modülü: `mekanik_hesap/gaz/`. Bu modüldeki hesapların standart teyit durumu `docs/STANDART-TEYIT.md` dosyasında izlenir.

## Mühendislik güvenliği ve kullanım sınırları

Bu paket ön boyutlandırma ve mühendislik hesaplarını desteklemek amacıyla hazırlanmıştır. Tek başına mevzuata uygunluk, uygulama projesi veya imalat onayı sağlamaz. Varsayılan katsayılar, ampirik tablolar ve sadeleştirilmiş modeller her proje için geçerli değildir.

`docs/STANDART-TEYIT.md` dosyasında listelenen hesapların standart maddeleri ve katsayıları henüz doğrudan kaynak metinleriyle bütünüyle doğrulanmamıştır. Bir modülün kodlanmış veya testlerden geçmiş olması, standartla doğrulandığı anlamına gelmez. Yangın, medikal gaz, elektrik koruması, duman kontrolü, temiz oda ve sismik sabitleme gibi can güvenliğiyle ilişkili konularda sonuçlar; yetkin mühendis tarafından güncel mevzuat, proje koşulları ve üretici verileriyle bağımsız olarak doğrulanmadan uygulamada kullanılmamalıdır.

## Doğrulama envanteri ve mevcut durum

Sayılar `docs/DURUM.md` dosyasında kaynak dosyalardan otomatik üretilir (`python scripts/durum_raporu.py`). Farklı envanterler (katalog hesabı, genel fonksiyon, doğrulama kapsamı) birbirinin yerine kullanılmamalıdır. Ayrıntılı fonksiyon bazlı durum için `docs/STANDART-TEYIT.md` ve `docs/KATALOG.md` dosyalarına bakın.

Testlerin geçmesi, kodun bulunması veya sınırlı bir örnek hesabın karşılaştırılması tek başına standart uygunluğu ya da projede kullanılabilirlik anlamına gelmez. Ayrıntılı kapsam ve her fonksiyonun durumu için `docs/KATALOG.md` ve `docs/STANDART-TEYIT.md` dosyalarına bakın.

## Paket yapısı

Depo iki ayrı Python paket dizini içerir:

- `mekanik_hesap/`: mekanik tesisat hesapları
- `elektrik_hesap/`: elektrik tesisat hesapları (`import elektrik_hesap`)

Elektrik hesapları, `mekanik_hesap` paketinin alt modülü değildir.

## Kurulum

```bash
pip install -e .
```

Geliştirme ve kalite araçları:

```bash
pip install -e ".[dev]"
```

## Hızlı örnek

```python
from mekanik_hesap.gaz import sayac_secimi

print(sayac_secimi(6.1))  # G6
```

## Test ve kalite kontrolleri

```bash
ruff check mekanik_hesap elektrik_hesap tests
ruff format --check mekanik_hesap elektrik_hesap tests
mypy
python scripts/durum_raporu.py --check
coverage run -m pytest -q
coverage report -m
coverage json -o coverage.json && python scripts/check_module_coverage.py
python -m build
```

Coverage raporundaki toplam kapsam %85'in altına veya herhangi bir kaynak modülünün kapsamı %80'in altına düştüğünde CI başarısız olur. GitHub Actions bu kontrolleri Python 3.11 ve 3.12 üzerinde çalıştırır.

## Lisans

MIT. Ayrıntılar için `LICENSE` dosyasına bakın.

## Katkı ve güvenlik

- Katkı kuralları: `CONTRIBUTING.md`
- Güvenlik ve hatalı sonuç bildirimi: `SECURITY.md`
- API referansı: `mkdocs build --strict -d site` ile üretilir (`mkdocs.yml`).

## Katkı kuralları

1. Her modül, dayandığı standardı dosya başında belirtir (örnek: `TS EN 12831`, `TS 7363`). Bilinmeyen standart uydurulmaz; `[STANDART-TEYIT]` ifadesi kullanılır.
2. Site içeriği veya site kodu depoya kopyalanmaz. Harici sitelerden metin, tablo ya da formül bloğu alınmaz. Yalnızca hesap adı listelenir; formül bağımsız bir kaynaktan (standart veya kaynak kitap) yeniden yazılır.
3. Birimli parametreler birim soneki taşır (`docs/BIRIM-SISTEMI.md`).
4. Her hesap fonksiyonunda açıklama metni (docstring), birim bilgisi, en az bir test ve bağımsız referans örneği bulunmalıdır.
