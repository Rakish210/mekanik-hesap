# Birim sistemi kararı

**Durum:** Kabul edildi (sonek uzlaşımı + başlangıç tabanı denetimi).

## Karar

1. **Birim soneki uzlaşımı.** Boyutlu (birimli) bir public parametrenin adı, birimini belirten bir sonekle bitmeli veya bu soneki içermelidir:
   `debi_m3h`, `alan_m2`, `hiz_ms`, `dt_k`, `cap_mm`, `guc_kw`, `sure_dk`.
   Geçerli birim belirteçleri `scripts/birim_denetimi.py` içindeki
   `BIRIM_TOKENLERI` kümesinde tanımlıdır.
2. **pint reddedildi.** Gerekçe: yeni çalışma zamanı bağımlılığı getirir,
   her çağrıda birim nesnesi zorunlu kılar (kırıcı API değişikliği) ve bu
   kod tabanında birim soneki zaten yaygındır. Sonek uzlaşımı, mevcut
   API'yi bozmadan aynı hata sınıfını (yanlış birim) görünür kılar.
3. **Dahili hesap.** Her hesap fonksiyonu kendi girdi/çıktı birimlerini
   docstring'de ve parametre adında belirtir. Birim dönüşümleri
   `mekanik_hesap.units.convert` ile yapılır; sıcaklık için `c_to_k` /
   `k_to_c` kullanılır (fark ve mutlak değer karışıklığı önlenir).
4. **Boyutsuz parametreler** (verim, cosfi, Re, adet, sayı, n gibi) birim
   soneki taşımak zorunda değildir. Adları açıklayıcı olmalı ve docstring'de
   "boyutsuz" belirtilmelidir.

## Artımlı taban (baseline) denetimi

- `scripts/birim_denetimi.py`, birim soneki olmayan public parametreleri
  listeler. Liste `docs/birim-taban.txt` ile karşılaştırılır.
- Taban dışı yeni bir ihlal CI'da hata verir.
- Taban, bilinçli olarak `python scripts/birim_denetimi.py --update` ile
  yeniden yazılır. Bu değişiklik kod incelemesinde görünür olmalıdır.
- Taban küçültülmelidir: artık sonek taşıyan kayıtlar denetim çıktısında
  "tabandan silinebilir" olarak bildirilir.

## Kapsam dışı

- Mevcut yaklaşık 230 eski parametrenin (`Q`, `P`, `Dmm`, `t_soguk`, `kisi` vb.)
  yeniden adlandırılması bu adımda yapılmadı. Bu kırıcı bir değişikliktir
  ve sonraki bir sürümde (0.x) deprecation uyarısı ile yapılmalıdır.
