"""Asansör ön boyutlandırma ve trafik tahminleri (docs/KATALOG.md 9. başlık).

Kaynak kapsamı ve baskı durumu:
- Trafik planlaması: ISO 8100-32:2020 (özellikle saf yukarı yönlü trafik
  için hesap yöntemi). Bu modüldeki basitleştirilmiş RTT hesabı standardın
  tam yöntemi değildir.
- Kabin/kuyu boyut serisi: ISO 8100-30:2019; bu baskı, geri çekilmiş
  ISO 4190-1:2010'un yerini almıştır.
- Güvenlik: ISO 8100-1:2026 uluslararası yeni baskıdır. Türkiye'de uygulanacak
  TS/EN ulusal kabulü, yürürlük tarihi ve proje mevzuatı ayrıca teyit edilmelidir.

Bu modül ön tahmin içindir; üretici seçimi, trafik simülasyonu, mevzuat
uygunluğu veya nihai asansör tasarımının yerine geçmez.
"""

from typing import Optional, Union

from mekanik_hesap._dogrulama import sonlu_hepsi


DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baski teyidi ve proje onayi tamamlanmadi; uretim veya
# uygulama kararlarinda kullanilmamalidir (bkz. docs/STANDART-TEYIT.md).

# Yaygın nominal eşleştirmelerden oluşan sınırlı ön seçim listesi; standartta zorunlu/tam liste değildir.
# (kişi, nominal yük_kg). Nihai kabin ölçüsü ve kullanılabilir alan üretici kataloğundan doğrulanır.
_TIP: list[tuple[int, int]] = [(4, 320), (6, 450), (8, 630), (10, 800), (13, 1000)]


def tip_secimi(
    kisi: Optional[Union[int, float]] = None, yuk_kg: Optional[Union[int, float]] = None
) -> tuple[float, float]:
    """Ön kabin kapasitesi seçimi: (kişi, nominal yük_kg).

    Yalnızca _TIP içindeki yaygın seçeneklerden üst kapasiteyi döndürür.
    Liste, ISO 8100-30:2019'un eksiksiz veya zorunlu tip tablosu değildir;
    kabin kullanılabilir alanı, erişilebilirlik, gerçek ölçüler ve üretici
    ürün gamı ayrıca kontrol edilmelidir.
    """
    if kisi is None and yuk_kg is None:
        raise ValueError("Kişi sayısı veya yük verilmelidir")
    if kisi is not None and yuk_kg is not None:
        raise ValueError("Kişi sayısı ve yük aynı anda verilemez")
    people = 0.0
    load = 0.0
    if kisi is not None:
        people = float(kisi)
        if not sonlu_hepsi(people) or people <= 0 or not people.is_integer():
            raise ValueError("Kişi sayısı sonlu, pozitif ve tam sayı olmalıdır")
    elif yuk_kg is not None:
        load = float(yuk_kg)
        if not sonlu_hepsi(load) or load <= 0:
            raise ValueError("Yük sonlu ve pozitif olmalıdır")
    for kisi_t, yuk_t in _TIP:
        if kisi is not None and people <= kisi_t:
            return float(kisi_t), float(yuk_t)
        if kisi is None and yuk_kg is not None and load <= yuk_t:
            return float(kisi_t), float(yuk_t)
    raise ValueError("kapasite tip dizisini asiyor")


def sefer_suresi(
    kat: int,
    kat_arasi_m: float,
    hiz_ms: float,
    kapi_sure_s: float = 10.0,
    durak_sayisi: Optional[Union[int, float]] = None,
) -> float:
    """Basitleştirilmiş tek sefer süresi ön tahmini (s).

    Bu fonksiyonun yaklaşık bağıntısı RTT ≈ 2*R/v + S*t_kapi biçimindedir:
    R = kat*kat_arasi_m toplam modellenen yükselme, S = durak sayısıdır.
    Durak sayısı verilmezse S = 2*kat/3 kabul edilir.

    Bu, ISO 8100-32:2020 Madde 7 / Formül (12)'deki RTT yöntemi değildir.
    Standart yöntem ortalama en yüksek dönüş katını, olası durak sayısını,
    kat uçuş süresini, duruş kayıplarını ve yolcu aktarım süresini içerir.
    Buradaki yaklaşım ivmelenme/yavaşlama, kapı açma-kapama çevrimi,
    başlangıç/gecikme, yolcu aktarımı ve trafik dağılımını ayrıştırmaz.
    Yalnızca kaba ön tahmin olarak kullanılmalı; trafik tasarımı veya
    standart uygunluğu iddiası için kullanılmamalıdır.
    """
    floors = float(kat)
    spacing = float(kat_arasi_m)
    speed = float(hiz_ms)
    door_time = float(kapi_sure_s)
    if (
        not sonlu_hepsi(floors, spacing, speed, door_time)
        or not floors.is_integer()
        or floors < 2
        or spacing <= 0
        or speed <= 0
        or door_time < 0
    ):
        raise ValueError(
            "Kat sayısı tam sayı ve >=2; kat aralığı/hız pozitif; kapı süresi negatif olmayan ve tümü sonlu olmalıdır"
        )
    kat_n = int(floors)
    h_m = kat_n * spacing
    if durak_sayisi is None:
        stops = 2.0 * kat_n / 3.0
    else:
        stops_value = float(durak_sayisi)
        if (
            not sonlu_hepsi(stops_value)
            or not stops_value.is_integer()
            or stops_value < 1
            or stops_value > kat_n
        ):
            raise ValueError(
                "Durak sayısı 1 ile kat sayısı arasında tam sayı olmalıdır"
            )
        stops = stops_value
    return 2.0 * h_m / speed + stops * door_time


def tasiyabilirlik(
    kabin_kisi: float, sefer_sure_s: float, doluluk: float = 0.7
) -> float:
    """Beş dakikalık yukarı yönlü taşıma kapasitesi ön tahmini (kişi/5 dk).

    C_h = 300*P_calc/RTT bağıntısı ISO 8100-32:2020 Madde 7, Formül (8)
    ile uyumludur. Bu fonksiyon P_calc değerini kabin_kisi*doluluk olarak
    tahmin eder. Varsayılan 0,70 doluluk evrensel bir standart değeri değil,
    değiştirilebilir bir tasarım kabulüdür. RTT'nin doğru trafik modeliyle
    hesaplanması gerekir; bu modüldeki sefer_suresi() çıktısı yalnızca kaba
    ön tahmindir. Karma trafik ve karmaşık sistemler için uygun trafik
    analizi/simülasyonu gerekir.
    """
    kab = float(kabin_kisi)
    rtt = float(sefer_sure_s)
    dol = float(doluluk)
    if (
        not sonlu_hepsi(kab, rtt, dol)
        or kab <= 0
        or not kab.is_integer()
        or rtt <= 0
        or not (0 < dol <= 1.0)
    ):
        raise ValueError(
            "Kabin kişi sayısı pozitif tam sayı; RTT pozitif; doluluk (0,1] ve tümü sonlu olmalıdır"
        )
    return kab * dol * 300.0 / rtt
