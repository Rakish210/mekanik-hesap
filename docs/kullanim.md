# Kullanım örnekleri

Bu sayfadaki örnekler `tests/test_kullanim_belgeleri.py` tarafından
çalıştırılır; çıktılar gerçek kodla uyumludur. Sonuçlar mühendislik
ön hesabıdır; üretim kararı için dayanak doğrulaması gerekir
(bkz. `STANDART-TEYIT.md`).

## Su özellikleri

```python
>>> from mekanik_hesap import water
>>> round(water.density(20), 2)
998.21
>>> round(water.dyn_viscosity(20), 4)
0.001

```

## Isıtma devresi debisi

```python
>>> from mekanik_hesap.hvac import isitma
>>> round(isitma.devre_debisi(10000), 3)
1.077

```

## Kablo kesiti

```python
>>> from mekanik_hesap.elektrik import kablo
>>> kablo.kablo_kesit(40)
10.0

```

## Şehirler arası mesafe (tablodan)

```python
>>> from mekanik_hesap.yardimci import mesafe
>>> len(mesafe.sehirler()) > 0
True
>>> mesafe.sehirler()[0]
'adana'
>>> round(mesafe.kus_ucusu_km(41.01, 28.98, 39.93, 32.86), 2)
349.45

```

## Hata davranışı

Geçersiz girdi `ValueError` ile reddedilir:

```python
>>> try:
...     water.density(float("nan"))
... except ValueError:
...     print("reddedildi")
reddedildi

```
