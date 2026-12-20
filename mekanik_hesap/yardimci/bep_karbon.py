"""Yardimci 7/7: BEP birincil enerji ve karbon onhesabi.

Dayanak: [STANDART-TEYIT]. Bagintilar basit ve seffaftir:
birincil_enerji = tuketim_kWh * cevrim_katsayi;
emisyon_kgCO2 = tuketim_kWh * emisyon_faktoru.
Katsayi ve faktorler pratik kabuldur; BEP hesabi ve ulusal
katsayilar ile TEYIT EDILMEDEN belgelendirmede kullanilmaz.
Standart uydurulmaz.
"""

from mekanik_hesap import _veri
from mekanik_hesap._dogrulama import sonlu_hepsi

# Yakıt -> (birincil enerji dönüşüm katsayısı, emisyon katsayısı).
# Emisyon katsayısı kg CO2/kWh veya kg CO2-eşd./kWh; yakıtın kaynağına
# ve raporlama sınırına göre değişir. "pelet" için evrensel varsayılan yoktur.
YAKIT_KATSAYI = _veri.yukle("yakit_katsayi")

# Kaynak ülkesi, veri yılı, katsayı tanımı ve yayımlanma kaydı ayrı tutulur.
# Elektrik faktörü 2024 tüketim noktasında dağıtım hattı bağlantısı içindir.
# Yakıt faktörleri aynı GHG sınırına sahip değildir; her kayıt açıklamasına bakın.
FAKTOR_METAVERISI = _veri.yukle("faktor_metaverisi")


def faktor_metaverisi(yakit: str) -> dict:
    """Yakıt faktörlerinin ülke, veri yılı, birim ve kaynak metaverisini döndürür."""
    import copy

    key = str(yakit).strip().lower()
    if key not in FAKTOR_METAVERISI:
        raise ValueError(f"Bilinmeyen yakıt: {yakit!r}")
    return copy.deepcopy(FAKTOR_METAVERISI[key])


def yakitlar() -> list[str]:
    """Kayitli yakit adlari listesi."""
    return sorted(YAKIT_KATSAYI)


def birincil_enerji(
    tuketim_kwh: int | float,
    yakit: str = "dogalgaz",
    cevrim: int | float | None = None,
) -> float:
    """Birincil enerji, kWh. tuketim * cevrim_katsayi.

    cevrim verilirse tablo yerine kullanilir.
    """
    t = float(tuketim_kwh)
    if not sonlu_hepsi(t) or t < 0:
        raise ValueError("Tüketim sonlu ve negatif olmayan olmalıdır")
    key = str(yakit).strip().lower()
    if cevrim is None:
        if key not in YAKIT_KATSAYI:
            raise ValueError(f"bilinmeyen yakit: {yakit!r}")
        k = YAKIT_KATSAYI[key][0]
        if k is None:
            raise ValueError(
                "Bu yakıt için birincil enerji katsayısı tanımlı değil; "
                "cevrim= değeri girilmelidir"
            )
    else:
        k = float(cevrim)
        if not sonlu_hepsi(k) or k <= 0:
            raise ValueError("Çevrim katsayısı sonlu ve pozitif olmalıdır")
    return t * k


def karbon_emisyon(
    tuketim_kwh: int | float,
    yakit: str = "dogalgaz",
    faktor: int | float | None = None,
) -> float:
    """Faktörün raporlama biriminde emisyon kütlesi.

    Dönüş değeri seçilen faktörün birimini taşır: kg CO2 veya kg CO2-eşd.
    Farklı gaz/raporlama sınırı kullanan faktörler tek toplamda birleştirilmemelidir.
    """
    t = float(tuketim_kwh)
    if not sonlu_hepsi(t) or t < 0:
        raise ValueError("Tüketim sonlu ve negatif olmayan bir değer olmalıdır")
    key = str(yakit).strip().lower()
    if faktor is None:
        if key not in YAKIT_KATSAYI:
            raise ValueError(f"bilinmeyen yakit: {yakit!r}")
        f = YAKIT_KATSAYI[key][1]
        if f is None:
            raise ValueError(
                "Bu yakıt için evrensel emisyon faktörü tanımlı değil; "
                "raporlama sınırına uygun faktor= değeri girilmelidir"
            )
    else:
        f = float(faktor)
        if not sonlu_hepsi(f) or f < 0:
            raise ValueError("Emisyon faktörü sonlu ve negatif olmayan olmalıdır")
    return t * f


def toplam_emisyon(kalemler_kwh: list[tuple[str, int | float]]) -> float:
    """Aynı emisyon birimi ve raporlama sınırındaki yakıt kalemlerinin toplamı.

    Farklı faktörlerin CO2/CO2-eşd. tanımları veya kapsamları uyuşmuyorsa
    bu fonksiyon kullanılmamalı; her kalem ayrı raporlanmalıdır.
    """
    toplam = 0.0
    for yakit, kwh in kalemler_kwh:
        toplam += karbon_emisyon(kwh, yakit)
    return toplam


def birim_alan_gosterge(deger: int | float, alan_m2: int | float) -> float:
    """m2 basina gosterge: deger / alan (kWh/m2 veya kgCO2/m2)."""
    d, a = float(deger), float(alan_m2)
    if d < 0 or a <= 0:
        raise ValueError("girisler gecerli olmali")
    return d / a
