"""Elektrik tesisat arayüz hesapları (docs/KATALOG.md 14. başlık, 20 hesap).

Hesaplar konu bazında alt modullere bölünmüştür: kablo, koruma, güç.
Tüm fonksiyonlar bu pakette dışarı acik kalir (geriye uyumluluk).
"""

from mekanik_hesap.elektrik.guc import (  # noqa: F401
    aydinlatma_armatur,
    data_limit,
    enerji_tuketim,
    guc_ucgeni,
    jenerator_gucu,
    kompanzasyon,
    motor_yol_verme,
    pano_isi,
    talep_guc,
    trafo_gucu,
    ups_secimi,
)
from mekanik_hesap.elektrik.kablo import (  # noqa: F401
    bakir_agirlik,
    busbar_kesit,
    gerilim_dusumu,
    kablo_kesit,
    tava_doluluk,
    yuk_akimi,
)
from mekanik_hesap.elektrik.koruma import (  # noqa: F401
    acil_aydinlatma,
    dedektor_sayisi,
    es_potansiyel,
    kacak_akim,
    paratoner_yaricap,
    salter_ayari,
    sigorta_secimi,
    topraklama_cubugu,
    topraklama_elektrot,
    yangin_zon,
)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baskı teyidi ve proje onayı tamamlanmadı; üretim veya
# uygulama kararlarında kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).

__all__ = [
    "yuk_akimi",
    "kablo_kesit",
    "gerilim_dusumu",
    "bakir_agirlik",
    "tava_doluluk",
    "busbar_kesit",
    "sigorta_secimi",
    "salter_ayari",
    "kacak_akim",
    "topraklama_cubugu",
    "topraklama_elektrot",
    "paratoner_yaricap",
    "es_potansiyel",
    "dedektor_sayisi",
    "yangin_zon",
    "acil_aydinlatma",
    "guc_ucgeni",
    "kompanzasyon",
    "jenerator_gucu",
    "ups_secimi",
    "trafo_gucu",
    "aydinlatma_armatur",
    "motor_yol_verme",
    "pano_isi",
    "talep_guc",
    "enerji_tuketim",
    "data_limit",
]
