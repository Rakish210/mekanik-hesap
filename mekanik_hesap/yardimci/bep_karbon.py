"""Yardimci 7/7: BEP birincil enerji ve karbon onhesabi.

Dayanak: [STANDART-TEYIT]. Bagintilar basit ve seffaftir:
birincil_enerji = tuketim_kWh * cevrim_katsayi;
emisyon_kgCO2 = tuketim_kWh * emisyon_faktoru.
Katsayi ve faktorler pratik kabuldur; BEP hesabi ve ulusal
katsayilar ile TEYIT EDILMEDEN belgelendirmede kullanilmaz.
Standart uydurulmaz.
"""

from mekanik_hesap import _veri
from mekanik_hesap._dogrulama import negatif_olmayan, pozitif, sonuc_sonlu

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
    consumption = negatif_olmayan(tuketim_kwh, "tuketim_kwh")
    key = str(yakit).strip().lower()
    if cevrim is None:
        if key not in YAKIT_KATSAYI:
            raise ValueError(f"bilinmeyen yakit: {yakit!r}")
        factor = YAKIT_KATSAYI[key][0]
        if factor is None:
            raise ValueError(
                "Bu yakıt için birincil enerji katsayısı tanımlı değil; "
                "cevrim= değeri girilmelidir"
            )
        factor = pozitif(factor, "tablo cevrim katsayisi")
    else:
        factor = pozitif(cevrim, "cevrim")
    return sonuc_sonlu(consumption * factor, "birincil enerji")


def karbon_emisyon(
    tuketim_kwh: int | float,
    yakit: str = "dogalgaz",
    faktor: int | float | None = None,
) -> float:
    """Faktörün raporlama biriminde emisyon kütlesi.

    Dönüş değeri seçilen faktörün birimini taşır: kg CO2 veya kg CO2-eşd.
    Farklı gaz/raporlama sınırı kullanan faktörler tek toplamda birleştirilmemelidir.
    """
    consumption = negatif_olmayan(tuketim_kwh, "tuketim_kwh")
    key = str(yakit).strip().lower()
    if faktor is None:
        if key not in YAKIT_KATSAYI:
            raise ValueError(f"bilinmeyen yakit: {yakit!r}")
        factor = YAKIT_KATSAYI[key][1]
        if factor is None:
            raise ValueError(
                "Bu yakıt için evrensel emisyon faktörü tanımlı değil; "
                "raporlama sınırına uygun faktor= değeri girilmelidir"
            )
        factor = negatif_olmayan(factor, "tablo emisyon faktoru")
    else:
        factor = negatif_olmayan(faktor, "faktor")
    return sonuc_sonlu(consumption * factor, "karbon emisyonu")


def toplam_emisyon(kalemler_kwh: list[tuple[str, int | float]]) -> float:
    """Aynı emisyon birimi ve raporlama sınırındaki yakıt kalemlerinin toplamı.

    Farklı faktörlerin CO2/CO2-eşd. tanımları veya kapsamları uyuşmuyorsa
    bu fonksiyon kullanılmamalı; her kalem ayrı raporlanmalıdır.
    """
    toplam = 0.0
    for sira, kalem in enumerate(kalemler_kwh, start=1):
        try:
            yakit, tuketim = kalem
        except (TypeError, ValueError) as exc:
            raise ValueError(
                f"{sira}. emisyon kalemi (yakit, tuketim) ikilisi olmali"
            ) from exc
        line_emission = karbon_emisyon(tuketim, yakit)
        toplam = sonuc_sonlu(toplam + line_emission, "toplam karbon emisyonu")
    return toplam


def birim_alan_gosterge(deger: int | float, alan_m2: int | float) -> float:
    """m2 basina gosterge: deger / alan (kWh/m2 veya kgCO2/m2)."""
    value = negatif_olmayan(deger, "deger")
    area = pozitif(alan_m2, "alan_m2")
    return sonuc_sonlu(value / area, "birim alan gostergesi")
