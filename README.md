# mekanik-hesap

Mekanik tesisat hesap kütüphanesi: TTT/HBK/ML/keşif hesap motoru ve testler.

## Kapsam

- Isıtma, iklimlendirme, havalandırma, sıhhi tesisat, güneş enerjisi, havuz tesisatı, yangın tesisatı, doğalgaz, asansör, basınçlı hava, medikal gaz, temiz oda, yardımcı hesaplar ve elektrik tesisatı arayüz hesapları.
- Tam hesap listesi: `KATALOG.md` (126 hesap, 15 kategori).
- Doğalgaz hesap modülü: `mekanik_hesap/gaz/`. Bu modüldeki hesapların standart teyit durumu `STANDART-TEYIT.md` dosyasında izlenir.

## Mühendislik güvenliği ve kullanım sınırları

Bu paket ön boyutlandırma ve mühendislik hesaplarını desteklemek amacıyla hazırlanmıştır. Tek başına mevzuata uygunluk, uygulama projesi veya imalat onayı sağlamaz. Varsayılan katsayılar, ampirik tablolar ve sadeleştirilmiş modeller her proje için geçerli değildir.

`STANDART-TEYIT.md` dosyasında listelenen hesapların standart maddeleri ve katsayıları henüz doğrudan kaynak metinleriyle bütünüyle doğrulanmamıştır. Bir modülün kodlanmış veya testlerden geçmiş olması, standartla doğrulandığı anlamına gelmez. Yangın, medikal gaz, elektrik koruması, duman kontrolü, temiz oda ve sismik sabitleme gibi can güvenliğiyle ilişkili konularda sonuçlar; yetkin mühendis tarafından güncel mevzuat, proje koşulları ve üretici verileriyle bağımsız olarak doğrulanmadan uygulamada kullanılmamalıdır.

## Doğrulama envanteri ve mevcut durum

Sayılar farklı envanterleri ifade eder ve birbirinin yerine kullanılmamalıdır:

- **126 katalog hesabı / 15 kategori:** `KATALOG.md` içindeki kullanıcıya dönük hesap başlıkları.
- **Yaklaşık 211 kaynak fonksiyonu:** Paket kaynak kodundaki fonksiyonların yaklaşık toplamı; yardımcı ve yeniden dışa aktarılan işlevler bu sayıyı etkileyebilir.
- **88 hedef fonksiyon:** `STANDART-TEYIT.md` içinde fonksiyon bazında izlenen doğrulama kapsamı.
- **7/88 kısmi bağımsız matematiksel karşılaştırma:** Yalnızca belirtilen denklem/örnek girdilerinin bağımsız kaynak veya elle hesapla sayısal karşılaştırmasıdır; bu fonksiyonların tüm tasarım kabullerini ya da genel doğruluğunu onaylamaz.
- **0/88 standart madde/baskı teyidi** ve **0/88 projeye özel kullanım onayı:** Bu aşamalar tamamlanmış değildir.

Testlerin geçmesi, kodun bulunması veya sınırlı bir örnek hesabın karşılaştırılması tek başına standart uygunluğu ya da projede kullanılabilirlik anlamına gelmez. Ayrıntılı kapsam ve her fonksiyonun durumu için `KATALOG.md` ve `STANDART-TEYIT.md` dosyalarına bakın.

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
ruff check mekanik_hesap tests
ruff format --check mekanik_hesap tests
mypy
coverage run -m pytest -q
coverage report -m
coverage json -o coverage.json && python scripts/check_module_coverage.py
python -m build
```

Coverage raporundaki toplam kapsam %85'in altına veya herhangi bir kaynak modülünün kapsamı %70'in altına düştüğünde CI başarısız olur. GitHub Actions bu kontrolleri Python 3.11 ve 3.12 üzerinde çalıştırır.

## Lisans

MIT. Ayrıntılar için `LICENSE` dosyasına bakın.

## Katkı kuralları

1. Her modül, dayandığı standardı dosya başında belirtir (örnek: `TS EN 12831`, `TS 7363`). Bilinmeyen standart uydurulmaz; `[STANDART-TEYIT]` ifadesi kullanılır.
2. Site içeriği veya site kodu depoya kopyalanmaz. Harici sitelerden metin, tablo ya da formül bloğu alınmaz. Yalnızca hesap adı listelenir; formül bağımsız bir kaynaktan (standart veya kaynak kitap) yeniden yazılır.
3. Her hesap fonksiyonunda açıklama metni (docstring), birim bilgisi, en az bir test ve bağımsız referans örneği bulunmalıdır.
