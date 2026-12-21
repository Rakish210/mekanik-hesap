"""Şehir iklim verisi: kış/yaz tasarım sıcaklıkları (C).

Kaynak notu: değerler TS 825 Ek-A iklim bolgeleri ve MGM genel
iklim verilerine dayanır; projenin bagli oldugu idare/gaz dağıtım
sirketi değerleriyle TEYIT EDILMEDEN kullanılmaz. Bu yüzden tüm
değerler [SEHIR-TEYIT] işaretlidir. Emin olunmayan şehir
Eklenmez; yeni şehir yalnızca dayanak notuyla eklenir.
"""

# şehir -> (kis_tasarim_C, yaz_tasarim_C, kaynak_not) [SEHIR-TEYIT]
SEHIRLER = {
    "istanbul": (-3.0, 33.0, "TS 825 2. bölge kabulu [SEHIR-TEYIT]"),
    "ankara": (-12.0, 33.0, "TS 825 3. bölge kabulu [SEHIR-TEYIT]"),
    "izmir": (1.0, 36.0, "TS 825 1. bölge kabulu [SEHIR-TEYIT]"),
}


def sehirler() -> list[str]:
    """Kayitli şehir adlari listesi."""
    return sorted(SEHIRLER)


def tasarim_sicakligi(sehir: str) -> tuple[int | float, int | float, str]:
    """(kis_C, yaz_C, kaynak_not) döner. Bilinmeyen şehir KeyError."""
    ad = str(sehir).strip().lower()
    if ad not in SEHIRLER:
        raise KeyError(f"kayitli şehir degil [SEHIR-TEYIT]: {sehir!r}")
    return SEHIRLER[ad]


def kis_tasarim(sehir: str) -> int | float:
    """Kış dış tasarım sıcaklığı, C [SEHIR-TEYIT]."""
    return tasarim_sicakligi(sehir)[0]


def yaz_tasarim(sehir: str) -> int | float:
    """Yaz dış tasarım sıcaklığı, C [SEHIR-TEYIT]."""
    return tasarim_sicakligi(sehir)[1]
