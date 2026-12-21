"""Ortak girdi ve sonuç doğrulama yardimcilari.

Tüm hesap modulleri girdilerini bu modul uzerinden doğrular. Hata tipi her
zaman ValueError'dir; mesajlar kullanıcı girdisinin adini icerir.

- sonlu_hepsi: birden fazla değerin sonlu olup olmadığını bool döndürür.
- sonlu_sayi: bool, sayısal olmayan, NaN ve sonsuz değerleri reddeder.
- pozitif: sonlu ve > 0 olmalı.
- negatif_olmayan: sonlu ve >= 0 olmalı.
- tam_sayi: sonlu ve tam sayi olmalı; int döndürür.
- pozitif_tam_sayi: tam sayi ve > 0 olmalı.
- sonuc_sonlu: hesap sonucunu float olarak döndürür ve sonluluğuna bakar.
- sonuc_kontrol: tuple veya tekil sayısal sonucu degistirmeden doğrular.
"""

from __future__ import annotations

import math
from typing import Any, TypeVar

_T = TypeVar("_T")


def sonlu_hepsi(*değerler: Any) -> bool:
    """Tüm değerler float'a dönüşüp sonluysa True; aksi halde False.

    Hata firlatmaz: cagiran kendi baglamina uygun ValueError mesajini verir.
    """
    for deger in değerler:
        if isinstance(deger, bool):
            return False
        try:
            sayi = float(deger)
        except (TypeError, ValueError, OverflowError):
            return False
        if not math.isfinite(sayi):
            return False
    return True


def sonlu_sayi(deger: Any, ad: str = "girdi") -> float:
    """Bool, dönüştürülemeyen, NaN ve sonsuz girdileri reddeder."""
    if isinstance(deger, bool):
        raise ValueError(f"{ad} bool olamaz")
    try:
        sonuc = float(deger)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{ad} sayısal olmalı") from exc
    if not math.isfinite(sonuc):
        raise ValueError(f"{ad} sonlu bir sayi olmalı")
    return sonuc


def pozitif(deger: Any, ad: str = "girdi") -> float:
    """Sonlu ve sifirdan büyük girdi."""
    sayi = sonlu_sayi(deger, ad)
    if sayi <= 0:
        raise ValueError(f"{ad} sonlu ve pozitif olmalı")
    return sayi


def negatif_olmayan(deger: Any, ad: str = "girdi") -> float:
    """Sonlu ve sifir veya pozitif girdi."""
    sayi = sonlu_sayi(deger, ad)
    if sayi < 0:
        raise ValueError(f"{ad} negatif olamaz")
    return sayi


def tam_sayi(deger: Any, ad: str = "girdi") -> int:
    """Sonlu ve tam sayi girdi; int olarak döndürür."""
    sayi = sonlu_sayi(deger, ad)
    if not sayi.is_integer():
        raise ValueError(f"{ad} tam sayi olmalı")
    return int(sayi)


def pozitif_tam_sayi(deger: Any, ad: str = "girdi") -> int:
    """Sonlu, tam ve sifirdan büyük girdi; int olarak döndürür."""
    sayi = tam_sayi(deger, ad)
    if sayi <= 0:
        raise ValueError(f"{ad} sonlu ve pozitif olmalı")
    return sayi


def sonuc_sonlu(deger: Any, ad: str = "hesap sonucu") -> float:
    """Bool dâhil sayısal olmayan, NaN ve sonsuz hesap sonuçlarıni reddeder."""
    if isinstance(deger, bool):
        raise ValueError(f"{ad} bool olamaz")
    try:
        sonuc = float(deger)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{ad} sonlu olarak hesaplanamadı") from exc
    if not math.isfinite(sonuc):
        raise ValueError(f"{ad} sonlu değil; girdileri ve birimleri kontrol edin")
    return sonuc


def sonuc_kontrol(deger: _T, ad: str = "hesap sonucu") -> _T:
    """Tekil veya tuple sayısal sonuçlarda NaN/sonsuz değeri engeller."""
    değerler = deger if isinstance(deger, tuple) else (deger,)
    for oge in değerler:
        if (
            isinstance(oge, int | float)
            and not isinstance(oge, bool)
            and not math.isfinite(sonlu_sayi(oge, ad))
        ):
            raise ValueError(f"{ad} sonlu araligin disina çıktı")
    return deger
