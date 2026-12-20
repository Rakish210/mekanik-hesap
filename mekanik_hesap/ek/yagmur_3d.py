"""Yagmur suyu boru agi hesabi (docs/KATALOG.md Ek, 6. hesap).

Dayanak: TS EN 12056-3 (yagmur suyu drenaji).
Q = A*i/3600 (L/s). Yagis siddeti MGM/yerel idareden secilir
[STANDART-TEYIT: TS EN 12056-3]. Cap tablosu pratik [STANDART-TEYIT: TS EN 12056-3].
"""

from typing import Union

from mekanik_hesap._dogrulama import sonlu_hepsi

# Debi aralığı -> ön seçim çapı, mm. Bu ampirik tablo yalnızca
# 25 L/s değerine kadar kullanılabilir; üstü için DIN/TS EN 12056-3
# proje geometrisi, yağış şiddeti ve hidrolik hat hesabı gerekir.
CAP_TABLOSU = ((2.0, 75.0), (5.0, 110.0), (9.0, 125.0), (14.0, 160.0), (25.0, 200.0))


def cati_debisi(alan_m2: Union[int, float], yagis_mm_h: float = 150.0) -> float:
    """Cati debisi, L/s. Q = A*i/3600."""
    alan, yagis = float(alan_m2), float(yagis_mm_h)
    if not sonlu_hepsi(alan) or not sonlu_hepsi(yagis) or alan <= 0 or yagis <= 0:
        raise ValueError("alan ve yagis sonlu ve pozitif olmali")
    return alan * yagis / 3600.0


def suzgec_dagilimi(
    alanlar_m2: list[Union[int, float]], yagis_mm_h: float = 150.0
) -> list[tuple[float, float]]:
    """Suzgec basina dusen alan listesi -> [(alan, debi_Ls)].

    Her suzgec kendi toplama alanini drene eder; esit dagilim
    kabulu yapilmaz.
    """
    dag = []
    for alan in alanlar_m2:
        dag.append((float(alan), cati_debisi(alan, yagis_mm_h)))
    if not dag:
        raise ValueError("suzgec listesi bos olamaz")
    return dag


def yagmur_boru_capi(debi_ls: Union[int, float]) -> float:
    """Tabloya göre ön seçim yağmur borusu çapı, mm.

    Yalnızca 0 < Q <= 25 L/s aralığı kapsanır. Tablo dışı debilerde
    makul görünen sabit bir çap döndürülmez; ayrıntılı hidrolik tasarım
    gerekir. Tablo değerleri TS EN 12056-3 uygunluğu olarak yorumlanmamalıdır.
    """
    debi = float(debi_ls)
    if not sonlu_hepsi(debi) or debi <= 0:
        raise ValueError("debi sonlu ve pozitif olmali")
    for sinir, cap in CAP_TABLOSU:
        if debi <= sinir:
            return cap
    raise ValueError(
        f"debi {CAP_TABLOSU[-1][0]:g} L/s tablo sinirini asiyor; "
        "daha kapsamli hidrolik boyutlandirma gereklidir"
    )


def ag_hesabi(alanlar_m2: list[Union[int, float]], yagis_mm_h: float = 150.0) -> dict:
    """Boru ağı ön seçimi -> dallar, toplam debi ve ana kol çapı.

    Her dalın ve ana kolun debisi ayrı ayrı tablo sınırına tabi tutulur.
    Toplam debi 25 L/s değerini aşarsa ana kol için ValueError yükselir;
    dallar uygun olsa bile tablo dışı ana kol çapı uydurulmaz.
    """
    dag = suzgec_dagilimi(alanlar_m2, yagis_mm_h)
    toplam = sum(debi for _, debi in dag)
    return {
        "branslar": [
            {"alan_m2": a, "debi_Ls": q, "cap": yagmur_boru_capi(q)} for a, q in dag
        ],
        "toplam_Ls": toplam,
        "ana_cap": yagmur_boru_capi(toplam),
    }
