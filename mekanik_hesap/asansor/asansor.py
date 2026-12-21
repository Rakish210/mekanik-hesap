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

from mekanik_hesap._dogrulama import (
    negatif_olmayan,
    pozitif,
    pozitif_tam_sayi,
    sonlu_sayi,
    sonuc_sonlu,
    tam_sayi,
)

DOGRULAMA_DURUMU = "dogrulanmamis"
# Standart madde/baskı teyidi ve proje onayı tamamlanmadi; üretim veya
# uygulama kararlarında kullanılmamalıdır (bkz. docs/STANDART-TEYIT.md).

# Yaygın nominal eşleştirmelerden oluşan sınırlı ön seçim listesi; standartta zorunlu/tam liste değildir.
# (kişi, nominal yük_kg). Nihai kabin ölçüsü ve kullanılabilir alan üretici kataloğundan doğrulanır.
_TIP: list[tuple[int, int]] = [(4, 320), (6, 450), (8, 630), (10, 800), (13, 1000)]


def tip_secimi(
    kisi: int | float | None = None, yuk_kg: int | float | None = None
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
    if kisi is not None:
        people = pozitif_tam_sayi(kisi, "kisi")
        load = None
    else:
        people = None
        load = pozitif(yuk_kg, "yuk_kg")
    for people_capacity, nominal_load in _TIP:
        if people is not None and people <= people_capacity:
            return float(people_capacity), float(nominal_load)
        if load is not None and load <= nominal_load:
            return float(people_capacity), float(nominal_load)
    raise ValueError("kapasite tip dizisini aşıyor")


def sefer_suresi(
    kat: int,
    kat_arasi_m: float,
    hiz_ms: float,
    kapi_sure_s: float = 10.0,
    durak_sayisi: int | float | None = None,
) -> float:
    """Basitleştirilmiş tek sefer süresi ön tahmini (s).

    Bu fonksiyonun yaklaşık bağıntısı RTT ≈ 2*R/v + S*t_kapı biçimindedir:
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
    floors = pozitif_tam_sayi(kat, "kat")
    if floors < 2:
        raise ValueError("kat sayısı en az 2 olmalı")
    spacing = pozitif(kat_arasi_m, "kat_arasi_m")
    speed = pozitif(hiz_ms, "hiz_ms")
    door_time = negatif_olmayan(kapi_sure_s, "kapi_sure_s")
    total_height = sonuc_sonlu(floors * spacing, "asansör yuksekligi")
    if durak_sayisi is None:
        stops = 2.0 * floors / 3.0
    else:
        stops = tam_sayi(durak_sayisi, "durak_sayisi")
        if stops < 1 or stops > floors:
            raise ValueError("durak sayısı 1 ile kat sayısı arasinda olmalı")
    travel_time = sonuc_sonlu(2.0 * total_height / speed, "asansör seyahat süresi")
    door_cycle_time = sonuc_sonlu(stops * door_time, "kapı çevrim süresi")
    return sonuc_sonlu(travel_time + door_cycle_time, "asansör sefer süresi")


def tasiyabilirlik(
    kabin_kisi: float, sefer_sure_s: float, doluluk: float = 0.7
) -> float:
    """Beş dakikalık yukarı yönlü taşıma kapasitesi ön tahmini (kişi/5 dk).

    C_h = 300*P_calc/RTT bağıntısı ISO 8100-32:2020 Madde 7, Formül (8)
    ile uyumludur. Bu fonksiyon P_calc değerini kabin_kişi*doluluk olarak
    tahmin eder. Varsayılan 0,70 doluluk evrensel bir standart değeri değil,
    değiştirilebilir bir tasarım kabulüdür. RTT'nin doğru trafik modeliyle
    hesaplanması gerekir; bu modüldeki sefer_süresi() çıktısı yalnızca kaba
    ön tahmindir. Karma trafik ve karmaşık sistemler için uygun trafik
    analizi/simülasyonu gerekir.
    """
    passengers = pozitif_tam_sayi(kabin_kisi, "kabin_kisi")
    round_trip_time = pozitif(sefer_sure_s, "sefer_sure_s")
    occupancy = sonlu_sayi(doluluk, "doluluk")
    if not (0 < occupancy <= 1.0):
        raise ValueError("doluluk (0,1] aralığında olmalı")
    transported_passengers = sonuc_sonlu(passengers * occupancy, "hesaplanan yolcu")
    return sonuc_sonlu(
        transported_passengers * 300.0 / round_trip_time,
        "bes dakikalik asansör taşıma kapasitesi",
    )
