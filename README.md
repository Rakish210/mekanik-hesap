# mekanik-hesap

Mekanik tesisat hesap kutuphanesi: TTT/HBK/ML/kesif hesap motoru + test.

## Kapsam

- Isitma, iklimlendirme, havalandirma, sihhi tesisat, gunes, havuz,
  yangin, dogalgaz, asansor, basincli hava, medikal gaz, temiz oda,
  yardimci hesaplar, elektrik (tesisat ara yuz hesaplari).
- Tam liste: `KATALOG.md` (126 hesap, 15 kategori).
- Dogalgaz hesap modulu: `mekanik_hesap/gaz/`. Bu moduldaki her hesap icin de standart teyit durumu `STANDART-TEYIT.md` dosyasinda izlenir.

## Muhendislik guvenligi ve kullanim sinirlari

Bu paket on boyutlandirma ve muhendislik hesaplarini destekleme amaci tasir; tek basina
mevzuata uygunluk, uygulama projesi veya imalat onayi saglamaz. Varsayilan katsayilar,
ampirik tablolar ve sadelestirilmis modeller her proje icin gecerli degildir.

STANDART-TEYIT.md dosyasinda listelenen hesaplarin standart maddeleri ve katsayilari
henuz dogrudan kaynak metinleriyle dogrulanmamistir. Bir modulun kodlanmis veya testten
gecmis olmasi, standartla dogrulandigi anlamina gelmez. Yangin, medikal gaz, elektrik
korumasi, duman kontrolu, temiz oda ve sismik sabitleme gibi can guvenligiyle iliskili
konularda sonuclar yetkin muhendis tarafindan guncel mevzuat, proje kosullari ve uretici
verileriyle bagimsiz olarak dogrulanmadan uygulamada kullanilmamalidir.

## Kurulum

```bash
pip install -e .
```

Gelistirme ve kalite araclari:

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

Coverage raporundaki toplam kapsam %85'in altina dustugunde CI basarisiz olur.
GitHub Actions bu kontrolleri Python 3.11 ve 3.12 uzerinde calistirir.

## Lisans

MIT. `LICENSE` dosyasina bakin.

## Katki kurali

1. Her modul, dayandigi standardi dosya basinda yazar
   (ornek: `TS EN 12831`, `TS 7363`). Bilinmeyen standart
   uydurulmaz; `[STANDART-TEYIT]` yazilir.
2. Site icerigi ve site kodu dosyaya girmez: harici sitelerden
   metin, tablo, formul blogu kopyalanmaz. Sadece hesap adi
   listelenir; formul, bagimsiz kaynaktan (standart/kaynak kitap)
   yeniden yazilir.
3. Her hesap fonksiyonu: docstring + birim + bir test + bagimsiz referans ornegi.
