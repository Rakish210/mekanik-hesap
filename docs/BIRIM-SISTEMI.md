# Birim sistemi karari

**Durum:** Kabul edildi (sonek konvansiyonu + baseline ratchet).

## Karar

1. **Birim sonek konvansiyonu.** Dimensional (birimli) bir public parametrenin
   adi, birimini belirten bir sonekle bitmeli veya bu soneki icermelidir:
   `debi_m3h`, `alan_m2`, `hiz_ms`, `dt_k`, `cap_mm`, `guc_kw`, `sure_dk`.
   Gecerli birim tokenleri `scripts/birim_denetimi.py` icindeki
   `BIRIM_TOKENLERI` kumesinde tanimlidir.
2. **pint reddedildi.** Gerekce: yeni calisma zamani bagimliligi getirir,
   her cagrida birim nesnesi zorunlu kilar (kirici API degisikligi) ve bu
   kod tabaninda birim soneki zaten yaygindir. Sonek konvansiyonu, mevcut
   API'yi bozmadan ayni hata sinifini (yanlis birim) gorunur kilar.
3. **Dahili hesap.** Her hesap fonksiyonu kendi girdi/cikti birimlerini
   docstring'de ve parametre adinda belirtir. Birim donusumleri
   `mekanik_hesap.units.convert` ile yapilir; sicaklik icin `c_to_k` /
   `k_to_c` kullanilir (fark ve mutlak deger karisikligi onlenir).
4. **Boyutsuz parametreler** (verim, cosfi, Re, adet, sayi, n gibi) birim
   soneki tasimak zorunda degildir. Adlari aciklayici olmali ve docstring'de
   "boyutsuz" belirtilmelidir.

## Ratchet (baseline) denetimi

- `scripts/birim_denetimi.py`, birim soneki olmayan public parametreleri
  listeler. Liste `docs/birim-taban.txt` ile karsilastirilir.
- Tabanda olmayan yeni bir ihlal CI'da hata verir.
- Taban, bilincli olarak `python scripts/birim_denetimi.py --update` ile
  yeniden yazilir. Bu degisiklik kod incelemesinde gorunur olmalidir.
- Taban kucultulmelidir: artik sonek tasiyan kayitlar denetim ciktisinda
  "tabandan silinebilir" olarak bildirilir.

## Kapsam disi

- Mevcut ~230 eski parametrenin (`Q`, `P`, `Dmm`, `t_soguk`, `kisi` vb.)
  yeniden adlandirilmasi bu adimda yapilmadi. Bu kirici bir degisikliktir
  ve sonraki bir surumde (0.x) deprecation uyarisi ile yapilmalidir.
