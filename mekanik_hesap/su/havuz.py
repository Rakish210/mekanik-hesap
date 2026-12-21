"""Havuz tesisatı hesapları (docs/KATALOG.md 6. başlık, 4 hesap).

Dayanak: TS EN 15288 (yüzme havuzlari güvenlik),
TS EN 13451 (havuz donanımı). Devir süresi, filtrasyon hızı
ve ısıtma kabulleri tip seçimidir [STANDART-TEYIT: DIN 19643, TS 11899]; işletme
şartnamesi ile netlestirilir.
"""

from mekanik_hesap._dogrulama import pozitif, sonuc_sonlu

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baskı teyidi ve proje onayı tamamlanmadı; üretim veya
# uygulama kararlarında kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).


def havuz_hacim(uzunluk_m: float, genislik_m: float, derinlik_m: float) -> float:
    """Havuz su hacmi, m3. V = L*B*h_ort."""
    length = pozitif(uzunluk_m, "uzunluk_m")
    width = pozitif(genislik_m, "genislik_m")
    depth = pozitif(derinlik_m, "derinlik_m")
    return sonuc_sonlu(length * width * depth, "havuz hacmi")


def devir_debisi(hacim_m3: float, devir_saat: float = 6.0) -> float:
    """Havuz devir debisi, m3/h. Q = V/T. Devir süresi tip
    seçimidir [STANDART-TEYIT: DIN 19643, TS 11899] (özel/kamu havuzu farklı)."""
    volume = pozitif(hacim_m3, "hacim_m3")
    turnover = pozitif(devir_saat, "devir_saat")
    return sonuc_sonlu(volume / turnover, "havuz devir debisi")


def filtre_pompa(
    debir_m3h: float, filtrasyon_hizi: float = 30.0
) -> tuple[float, float]:
    """Filtre alanı (m2) ve pompa debisi (m3/h) önerisi.

    A = Q/v_f. Filtrasyon hızı kum filtre pratiği
    [STANDART-TEYIT: DIN 19643, TS 11899]; katalog ile doğrulanır.
    """
    flow = pozitif(debir_m3h, "debir_m3h")
    filter_velocity = pozitif(filtrasyon_hizi, "filtrasyon_hizi")
    filter_area = sonuc_sonlu(flow / filter_velocity, "filtre alanı")
    return flow, filter_area


def havuz_isitma(hacim_m3: float, dt_k: float, isitma_saati: float = 24.0) -> float:
    """Havuz suyu ilk ısıtma yükü, kW. Q = V*1.161*dT/t."""
    volume = pozitif(hacim_m3, "hacim_m3")
    delta_t = pozitif(dt_k, "dt_k")
    duration = pozitif(isitma_saati, "isitma_saati")
    return sonuc_sonlu(volume * 1.161 * delta_t / duration, "havuz ısıtma yükü")


def kapali_havuz_havalandirma(
    havuz_alani_m2: float, q_birim_m3h_m2: float = 10.0
) -> float:
    """Kapalı havuz havalandırma/nem alma debisi, m3/h.

    Pratik birim debi ile ön seçim [STANDART-TEYIT: DIN 19643, TS 11899]; nem yükü
    buharlasma hesabiyla netlestirilir.
    """
    area = pozitif(havuz_alani_m2, "havuz_alani_m2")
    unit_flow = pozitif(q_birim_m3h_m2, "q_birim_m3h_m2")
    return sonuc_sonlu(area * unit_flow, "kapalı havuz havalandırma debisi")
