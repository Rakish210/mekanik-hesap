# mekanik-hesap

Mekanik tesisat hesap kütüphanesi: TTT/HBK/ML/keşif hesap motoru + test.

## Kapsam

- Isıtma, iklimlendirme, havalandırma, sıhhi tesisat, güneş, havuz,
  yangın, doğalgaz, asansör, basınçlı hava, medikal gaz, temiz oda,
  yardımcı hesaplar, elektrik (tesisat ara yuz hesaplari).
- Tam liste: `KATALOG.md` (126 hesap, 15 kategori).
- Doğalgaz hesap modulu: `mekanik_hesap/gaz/`. Bu modüldeki her hesap icin de standart teyit durumu `STANDART-TEYIT.md` dosyasında izlenir.

## Mühendislik güvenliği ve kullanim sınırları

Bu paket ön boyutlandırma ve mühendislik hesaplarini destekleme amaci tasir; tek basina
mevzuata uygunluk, uygulama projesi veya imalat onayi saglamaz. Varsayilan katsayılar,
ampirik tablolar ve sadeleştirilmiş modeller her proje icin gecerli degildir.

STANDART-TEYIT.md dosyasında listelenen hesaplarin standart maddeleri ve katsayılari
henüz doğrudan kaynak metinleriyle dogrulanmamistir. Bir modulun kodlanmis veya testten
geçmiş olmasi, standartla dogrulandigi anlamına gelmez. Yangın, medikal gaz, elektrik
koruması, duman kontrolü, temiz oda ve sismik sabitleme gibi can güvenliğiyle iliskili
konularda sonuclar yetkin mühendis tarafindan güncel mevzuat, proje koşulları ve üreticii
verileriyle bağımsız olarak dogrulanmadan uygulamada kullanılmamalıdır.

## Kurulum

```bash
pip install -e .
```

Geliştirme ve kalite araçları:

```bash
pip install -e ".[dev]"
```

## Hizli ornek

```python
from mekanik_hesap.gaz import sayac_secimi

print(sayac_secimi(6.1))  # G6
```

## Test ve kalite kontrolleri

```bash
ruff check mekanik_hesap tests
coverage run -m pytest -q
coverage report -m
python -m build
```

Coverage raporundaki toplam kapsam %85'in altına düştüğünde CI başarısız olur.
GitHub Actions bu kontrolleri Python 3.11 ve 3.12 uzerinde çalıştırır.

## Lisans

MIT. `LICENSE` dosyasina bakin.

## Katkı kuralı

1. Her modul, dayandığı standardi dosya basinda yazar
   (ornek: `TS EN 12831`, `TS 7363`). Bilinmeyen standart
   uydurulmaz; `[STANDART-TEYIT]` yazilir.
2. Site içeriği ve site kodu dosyaya girmez: harici sitelerden
   metin, tablo, formül bloğu kopyalanmaz. Sadece hesap adı
   listelenir; formul, bağımsız kaynaktan (standart/kaynak kitap)
   yeniden yazilir.
3. Her hesap fonksiyonu: docstring + birim + bir test + bağımsız referans ornegi.
