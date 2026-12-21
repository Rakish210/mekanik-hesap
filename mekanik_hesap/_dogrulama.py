"""Ortak girdi ve sonuc dogrulama yardimcilari.

Tum hesap modulleri girdilerini bu modul uzerinden dogrular. Hata tipi her
zaman ValueError'dir; mesajlar kullanici girdisinin adini icerir.

- sonlu_hepsi: birden fazla degerin sonlu olup olmadigini bool dondurur.
- sonlu_sayi: bool, sayisal olmayan, NaN ve sonsuz degerleri reddeder.
- pozitif: sonlu ve > 0 olmali.
- negatif_olmayan: sonlu ve >= 0 olmali.
- tam_sayi: sonlu ve tam sayi olmali; int dondurur.
- pozitif_tam_sayi: tam sayi ve > 0 olmali.
- sonuc_sonlu: hesap sonucunu float olarak dondurur ve sonluluguna bakar.
- sonuc_kontrol: tuple veya tekil sayisal sonucu degistirmeden dogrular.
"""

from __future__ import annotations

import math
from typing import Any, TypeVar

_T = TypeVar("_T")


def sonlu_hepsi(*degerler: Any) -> bool:
    """Tum degerler float'a donusup sonluysa True; aksi halde False.

    Hata firlatmaz: cagiran kendi baglamina uygun ValueError mesajini verir.
    """
    for deger in degerler:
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
    """Bool, donusturulemeyen, NaN ve sonsuz girdileri reddeder."""
    if isinstance(deger, bool):
        raise ValueError(f"{ad} bool olamaz")
    try:
        sonuc = float(deger)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{ad} sayisal olmali") from exc
    if not math.isfinite(sonuc):
        raise ValueError(f"{ad} sonlu bir sayi olmali")
    return sonuc


def pozitif(deger: Any, ad: str = "girdi") -> float:
    """Sonlu ve sifirdan buyuk girdi."""
    sayi = sonlu_sayi(deger, ad)
    if sayi <= 0:
        raise ValueError(f"{ad} sonlu ve pozitif olmali")
    return sayi


def negatif_olmayan(deger: Any, ad: str = "girdi") -> float:
    """Sonlu ve sifir veya pozitif girdi."""
    sayi = sonlu_sayi(deger, ad)
    if sayi < 0:
        raise ValueError(f"{ad} negatif olamaz")
    return sayi


def tam_sayi(deger: Any, ad: str = "girdi") -> int:
    """Sonlu ve tam sayi girdi; int olarak dondurur."""
    sayi = sonlu_sayi(deger, ad)
    if not sayi.is_integer():
        raise ValueError(f"{ad} tam sayi olmali")
    return int(sayi)


def pozitif_tam_sayi(deger: Any, ad: str = "girdi") -> int:
    """Sonlu, tam ve sifirdan buyuk girdi; int olarak dondurur."""
    sayi = tam_sayi(deger, ad)
    if sayi <= 0:
        raise ValueError(f"{ad} sonlu ve pozitif olmali")
    return sayi


def sonuc_sonlu(deger: Any, ad: str = "hesap sonucu") -> float:
    """Bool dahil sayisal olmayan, NaN ve sonsuz hesap sonuclarini reddeder."""
    if isinstance(deger, bool):
        raise ValueError(f"{ad} bool olamaz")
    try:
        sonuc = float(deger)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{ad} sonlu olarak hesaplanamadi") from exc
    if not math.isfinite(sonuc):
        raise ValueError(f"{ad} sonlu degil; girdileri ve birimleri kontrol edin")
    return sonuc


def sonuc_kontrol(deger: _T, ad: str = "hesap sonucu") -> _T:
    """Tekil veya tuple sayisal sonuclarda NaN/sonsuz degeri engeller."""
    degerler = deger if isinstance(deger, tuple) else (deger,)
    for oge in degerler:
        if (
            isinstance(oge, int | float)
            and not isinstance(oge, bool)
            and not math.isfinite(sonlu_sayi(oge, ad))
        ):
            raise ValueError(f"{ad} sonlu araligin disina cikti")
    return deger
