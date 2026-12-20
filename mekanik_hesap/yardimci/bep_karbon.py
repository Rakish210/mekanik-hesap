"""Yardimci 7/7: BEP birincil enerji ve karbon onhesabi.

Dayanak: [STANDART-TEYIT]. Bagintilar basit ve seffaftir:
birincil_enerji = tuketim_kWh * cevrim_katsayi;
emisyon_kgCO2 = tuketim_kWh * emisyon_faktoru.
Katsayi ve faktorler pratik kabuldur; BEP hesabi ve ulusal
katsayilar ile TEYIT EDILMEDEN belgelendirmede kullanilmaz.
Standart uydurulmaz.
"""

from typing import Optional, Union

from mekanik_hesap._dogrulama import sonlu_hepsi

# Yakıt -> (birincil enerji dönüşüm katsayısı, emisyon katsayısı).
# Emisyon katsayısı kg CO2/kWh veya kg CO2-eşd./kWh; yakıtın kaynağına
# ve raporlama sınırına göre değişir. "pelet" için evrensel varsayılan yoktur.
YAKIT_KATSAYI = {
    "elektrik": (1.788, 0.462),
    "dogalgaz": (1.0, 0.234),
    "lpg": (1.0, 0.277),
    "motorin": (1.0, 0.26676),
    "fueloil": (1.0, 0.330),
    "komur": (1.0, 0.34056),
    "pelet": (None, None),
}

# Kaynak ülkesi, veri yılı, katsayı tanımı ve yayımlanma kaydı ayrı tutulur.
# Elektrik faktörü 2024 tüketim noktasında dağıtım hattı bağlantısı içindir.
# Yakıt faktörleri aynı GHG sınırına sahip değildir; her kayıt açıklamasına bakın.
FAKTOR_METAVERISI = {
    "elektrik": {
        "ulke": "Türkiye",
        "birincil_enerji": {
            "deger": 1.788,
            "birim": "kWh_birincil/kWh_son",
            "veri_yili": 2020,
            "yayin_yili": 2022,
            "kaynak": "BEP-TR elektrik enerjisinin fosil kaynaklı birincil enerji dönüşüm katsayısı",
            "url": "https://webdosya.csb.gov.tr/db/meslekihizmetler/icerikler/elektrik-enerjisinin-birincil-enerji-ve-sera-gazi-salimi-katsayilari-agustos-2022den-sonra-20220825085911.pdf",
        },
        "emisyon": {
            "deger": 0.462,
            "birim": "kg CO2-eşd./kWh",
            "veri_yili": 2024,
            "yayin_tarihi": "2026-12-10",
            "kaynak": "ETKB-EVÇED-FRM-042 Rev.01, dağıtım hattından bağlı tüketim noktası",
            "url": "https://www.enerji.gov.tr/evced-cevre-ve-iklim-elektrik-uretim-tuketim-emisyon-faktorleri",
            "not": "İletim hattı bağlantısı için 0.433 kg CO2-eşd./kWh kullanılır; 0.462 evrensel şebeke faktörü değildir.",
        },
    },
    "dogalgaz": {
        "ulke": "Türkiye",
        "birincil_enerji": {
            "deger": 1.0,
            "birim": "kWh_birincil/kWh_son",
            "veri_yili": 2022,
            "kaynak": "Binalarda Enerji Performansı mevzuatı, Tablo 6.43",
            "url": "https://www.resmigazete.gov.tr/eskiler/2022/06/20220612-1-1.pdf",
        },
        "emisyon": {
            "deger": 0.234,
            "birim": "kg CO2/kWh",
            "veri_yili": 2022,
            "kaynak": "Binalarda Enerji Performansı mevzuatı, Tablo 6.43",
            "url": "https://www.resmigazete.gov.tr/eskiler/2022/06/20220612-1-1.pdf",
        },
    },
    "lpg": {
        "ulke": "Türkiye",
        "birincil_enerji": {
            "deger": 1.0,
            "birim": "kWh_birincil/kWh_son",
            "veri_yili": 2022,
            "kaynak": "Binalarda Enerji Performansı mevzuatı, Tablo 6.43",
            "url": "https://www.resmigazete.gov.tr/eskiler/2022/06/20220612-1-1.pdf",
        },
        "emisyon": {
            "deger": 0.277,
            "birim": "kg CO2/kWh",
            "veri_yili": 2022,
            "kaynak": "Binalarda Enerji Performansı mevzuatı, Tablo 6.43 (propan/metan/biyogaz kategorisi)",
            "url": "https://www.resmigazete.gov.tr/eskiler/2022/06/20220612-1-1.pdf",
        },
    },
    "motorin": {
        "ulke": "Küresel varsayılan; ulusal yakıt analizi değil",
        "birincil_enerji": {
            "deger": 1.0,
            "birim": "kWh_birincil/kWh_son",
            "veri_yili": 2006,
            "kaynak": "Son kullanım yakıt enerjisi; saha alt ısıl değeri esas alınır",
            "url": "https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf",
        },
        "emisyon": {
            "deger": 0.26676,
            "birim": "kg CO2/kWh (NCV)",
            "veri_yili": 2006,
            "kaynak": "IPCC 2006 Guidelines, Vol.2, Ch.2, Table 2.4: gas/diesel oil 74,100 kg CO2/TJ",
            "url": "https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf",
        },
    },
    "fueloil": {
        "ulke": "Türkiye",
        "birincil_enerji": {
            "deger": 1.0,
            "birim": "kWh_birincil/kWh_son",
            "veri_yili": 2022,
            "kaynak": "Binalarda Enerji Performansı mevzuatı, Tablo 6.43",
            "url": "https://www.resmigazete.gov.tr/eskiler/2022/06/20220612-1-1.pdf",
        },
        "emisyon": {
            "deger": 0.330,
            "birim": "kg CO2/kWh",
            "veri_yili": 2022,
            "kaynak": "Binalarda Enerji Performansı mevzuatı, Tablo 6.43",
            "url": "https://www.resmigazete.gov.tr/eskiler/2022/06/20220612-1-1.pdf",
        },
    },
    "komur": {
        "ulke": "Küresel varsayılan; bitümlü kömür kategorisi",
        "birincil_enerji": {
            "deger": 1.0,
            "birim": "kWh_birincil/kWh_son",
            "veri_yili": 2006,
            "kaynak": "Son kullanım yakıt enerjisi; kömür sınıfına özgü alt ısıl değer gerekir",
            "url": "https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf",
        },
        "emisyon": {
            "deger": 0.34056,
            "birim": "kg CO2/kWh (NCV)",
            "veri_yili": 2006,
            "kaynak": "IPCC 2006 Guidelines, Vol.2, Ch.2, Table 2.4: other bituminous coal 94,600 kg CO2/TJ",
            "url": "https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf",
        },
    },
    "pelet": {
        "ulke": "Yakıt ve raporlama sınırına bağlı",
        "birincil_enerji": {
            "deger": 1.0,
            "birim": "kWh_birincil/kWh_son",
            "veri_yili": None,
            "kaynak": "Yakıtın ölçülmüş alt ısıl değeri ve BEP/raporlama yöntemi gerekir",
        },
        "emisyon": {
            "deger": None,
            "birim": "kullanıcı tarafından tanımlanmalı",
            "veri_yili": None,
            "kaynak": "Biyojenik CO2'nin raporlanması ve CH4/N2O kapsamı proje envanter sınırına göre seçilmelidir; otomatik faktör atanmaz",
            "url": "https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf",
        },
    },
}


def faktor_metaverisi(yakit: str) -> dict:
    """Yakıt faktörlerinin ülke, veri yılı, birim ve kaynak metaverisini döndürür."""
    import copy

    key = str(yakit).strip().lower()
    if key not in FAKTOR_METAVERISI:
        raise ValueError("Bilinmeyen yakıt: %r" % (yakit,))
    return copy.deepcopy(FAKTOR_METAVERISI[key])


def yakitlar() -> list[str]:
    """Kayitli yakit adlari listesi."""
    return sorted(YAKIT_KATSAYI)


def birincil_enerji(
    tuketim_kwh: Union[int, float],
    yakit: str = "dogalgaz",
    cevrim: Optional[Union[int, float]] = None,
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
            raise ValueError("bilinmeyen yakit: %r" % (yakit,))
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
    tuketim_kwh: Union[int, float],
    yakit: str = "dogalgaz",
    faktor: Optional[Union[int, float]] = None,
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
            raise ValueError("bilinmeyen yakit: %r" % (yakit,))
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


def toplam_emisyon(kalemler_kwh: list[tuple[str, Union[int, float]]]) -> float:
    """Aynı emisyon birimi ve raporlama sınırındaki yakıt kalemlerinin toplamı.

    Farklı faktörlerin CO2/CO2-eşd. tanımları veya kapsamları uyuşmuyorsa
    bu fonksiyon kullanılmamalı; her kalem ayrı raporlanmalıdır.
    """
    toplam = 0.0
    for yakit, kwh in kalemler_kwh:
        toplam += karbon_emisyon(kwh, yakit)
    return toplam


def birim_alan_gosterge(deger: Union[int, float], alan_m2: Union[int, float]) -> float:
    """m2 basina gosterge: deger / alan (kWh/m2 veya kgCO2/m2)."""
    d, a = float(deger), float(alan_m2)
    if d < 0 or a <= 0:
        raise ValueError("girisler gecerli olmali")
    return d / a
