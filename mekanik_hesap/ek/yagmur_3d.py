"""Yagmur suyu boru agi hesabi (docs/KATALOG.md Ek, 6. hesap).

Dayanak: TS EN 12056-3 (yagmur suyu drenaji).
Q = A*i/3600 (L/s). Yagis siddeti MGM/yerel idareden secilir
[STANDART-TEYIT: TS EN 12056-3]. Cap tablosu pratik [STANDART-TEYIT: TS EN 12056-3].
"""

from mekanik_hesap._dogrulama import pozitif, sonuc_sonlu

# Debi aralığı -> ön seçim çapı, mm. Bu ampirik tablo yalnızca
# 25 L/s değerine kadar kullanılabilir; üstü için DIN/TS EN 12056-3
# proje geometrisi, yağış şiddeti ve hidrolik hat hesabı gerekir.
CAP_TABLOSU = ((2.0, 75.0), (5.0, 110.0), (9.0, 125.0), (14.0, 160.0), (25.0, 200.0))


def cati_debisi(alan_m2: int | float, yagis_mm_h: float = 150.0) -> float:
    """Cati debisi, L/s. Q = A*i/3600."""
    alan = pozitif(alan_m2, "alan_m2")
    yagis = pozitif(yagis_mm_h, "yagis_mm_h")
    return sonuc_sonlu(alan * yagis / 3600.0, "cati yagmur suyu debisi")


def suzgec_dagilimi(
    alanlar_m2: list[int | float], yagis_mm_h: float = 150.0
) -> list[tuple[float, float]]:
    """Suzgec basina dusen alan listesi -> [(alan, debi_Ls)].

    Her suzgec kendi toplama alanini drene eder; esit dagilim
    kabulu yapilmaz.
    """
    if not alanlar_m2:
        raise ValueError("suzgec listesi bos olamaz")
    dag = []
    for sira, alan in enumerate(alanlar_m2, start=1):
        area = pozitif(alan, f"{sira}. suzgec alan_m2")
        flow = cati_debisi(area, yagis_mm_h)
        dag.append((area, flow))
    return dag


def yagmur_boru_capi(debi_ls: int | float) -> float:
    """Tabloya göre ön seçim yağmur borusu çapı, mm.

    Yalnızca 0 < Q <= 25 L/s aralığı kapsanır. Tablo dışı debilerde
    makul görünen sabit bir çap döndürülmez; ayrıntılı hidrolik tasarım
    gerekir. Tablo değerleri TS EN 12056-3 uygunluğu olarak yorumlanmamalıdır.
    """
    debi = pozitif(debi_ls, "debi_ls")
    for sinir, cap in CAP_TABLOSU:
        if debi <= sinir:
            return float(cap)
    raise ValueError(
        f"debi {CAP_TABLOSU[-1][0]:g} L/s tablo sinirini asiyor; "
        "daha kapsamli hidrolik boyutlandirma gereklidir"
    )


def ag_hesabi(alanlar_m2: list[int | float], yagis_mm_h: float = 150.0) -> dict:
    """Boru ağı ön seçimi -> dallar, toplam debi ve ana kol çapı.

    Her dalın ve ana kolun debisi ayrı ayrı tablo sınırına tabi tutulur.
    Toplam debi 25 L/s değerini aşarsa ana kol için ValueError yükselir;
    dallar uygun olsa bile tablo dışı ana kol çapı uydurulmaz.
    """
    dag = suzgec_dagilimi(alanlar_m2, yagis_mm_h)
    toplam = sonuc_sonlu(
        sum(debi for _, debi in dag), "yagmur ana kol toplam debisi"
    )
    return {
        "branslar": [
            {"alan_m2": a, "debi_Ls": q, "cap": yagmur_boru_capi(q)} for a, q in dag
        ],
        "toplam_Ls": toplam,
        "ana_cap": yagmur_boru_capi(toplam),
    }
