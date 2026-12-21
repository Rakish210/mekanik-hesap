"""Yardımcı 4/7: bilimsel hesap makinesi fonksiyonları.

Dayanak: temel matematik tanımları [STANDART-TEYIT]. Bağıntılar
şeffaf ve birimsizdir; açı fonksiyonları derece alir. Dış
kaynak ve site içeriği yoktur.
"""

import math


def us_al(taban: int | float, us: int | float) -> float:
    """Üst alma: taban**us."""
    return float(taban) ** float(us)


def kok(deger: int | float, derece: int | float = 2.0) -> float:
    """n. dereceden kök. değer >= 0, derece > 0 olmalı."""
    x, n = float(deger), float(derece)
    if x < 0 or n <= 0:
        raise ValueError("değer >= 0, derece > 0 olmalı")
    return x ** (1.0 / n)


def log10(deger: int | float) -> float:
    """10 tabaninda logaritma. değer > 0 olmalı."""
    x = float(deger)
    if x <= 0:
        raise ValueError("değer pozitif olmalı")
    return math.log10(x)


def ln(deger: int | float) -> float:
    """Doğal logaritma. değer > 0 olmalı."""
    x = float(deger)
    if x <= 0:
        raise ValueError("değer pozitif olmalı")
    return math.log(x)


def exp(deger: int | float) -> float:
    """Ustel fonksiyon: e**değer."""
    return math.exp(float(deger))


def sin_deg(aci_deg: int | float) -> float:
    """Sinüs, açı derece."""
    return math.sin(math.radians(float(aci_deg)))


def cos_deg(aci_deg: int | float) -> float:
    """Kosinüs, açı derece."""
    return math.cos(math.radians(float(aci_deg)))


def tan_deg(aci_deg: int | float) -> float:
    """Tanjant, açı derece."""
    return math.tan(math.radians(float(aci_deg)))


def faktoriyel(n: int | float) -> float:
    """Faktoriyel. n negatif olmayan tam sayı olmalı."""
    k = int(n)
    if k != float(n) or k < 0:
        raise ValueError("n negatif olmayan tam sayı olmalı")
    return float(math.factorial(k))


def yuzde(parca: int | float, butun: int | float) -> float:
    """Yüzde: parça/bütün*100. bütün sıfır olamaz."""
    p, b = float(parca), float(butun)
    if b == 0:
        raise ValueError("bütün sıfır olamaz")
    return p / b * 100.0


def hipotenus(a: int | float, b: int | float) -> float:
    """Dik kenarlardan hipotenus: kök(a2+b2)."""
    return math.hypot(float(a), float(b))


def deg_to_rad(aci_deg: int | float) -> float:
    """Dereceyi radyana çevirir."""
    return math.radians(float(aci_deg))


def rad_to_deg(aci_rad: int | float) -> float:
    """Radyanı dereceye çevirir."""
    return math.degrees(float(aci_rad))
