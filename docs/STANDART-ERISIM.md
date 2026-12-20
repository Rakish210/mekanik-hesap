# Standart erişim kaydı

Bu belge, `STANDART-TEYIT.md` içinde atıf yapılan standart ve mevzuatın **internet üzerinden ne kadar erişilebildiğini** ve hangi kısmının kontrol edilebildiğini kaydeder. Kontrol tarihi: 20.12.2026. Burada yazılanlar **standart teyidi değildir**; yalnızca erişim durumu ve kısmi karşılaştırma sonucudur.

Kural: Ücretli ya da erişilemeyen metinler "doğrulandı" olarak işaretlenmez. Ikincil veya izinsiz kopyalar teyit kaynağı olarak kullanılmaz.

## Özet

| Kaynak | Erişim | Ne kontrol edildi | Durum |
|---|---|---|---|
| TBDY 2018 (Türkiye Bina Deprem Yönetmeliği) | Kısmi | Üniversite barındırdığı kopyada Bölüm 6.1–6.6 denklemleri ve Tablo 6.2 | Tablo 6.2 kodla birebir eşleşti (20/20). Resmi Gazete metni erişilemedi. |
| ASHRAE 62.1-2025 (+ Addendum a) | Kısmi (ücretsiz ek/errata) | Addendum "a" değişiklikleri | Değişiklik yalnızca süpermarket satırlarında; kodda kullanılmıyor. |
| ISO 7396-1 (tıbbi gaz) | Yalnızca katalog | Yayın bilgisi | Ücretli (CHF 227); metin okunamadı. |
| EN/DS 12845 (sprinkler) | Yalnızca katalog | Baskı/yıl bilgisi (DS/EN 12845:2020, 190 sayfa) | Ücretli; metin okunamadı. |
| DIN 1988-300 (boru çapı) | Yalnızca satış sayfası | — | Ücretli; metin okunamadı. |
| TS 13384, TS EN 671, TS EN 806, TS EN 12056, TS 7363, TS 11899, TS 2164, TS 498, TS 825, TS EN 13779, TS EN 12464-1, TS EN 12975, TS EN 15316 vb. | Erişilemedi | — | Ücretli TSE/CEN standartları; arama yalnızca satış ve üçüncü taraf kopyalara çıktı. Bunlar kullanılmadı. |
| ISO 14644-1/2/4 (temiz oda) | Erişilemedi | — | Metni açılamadı; yalnızca katalog kaydı önceki kontrolde var. |
| NFPA 13 (sprinkler) | Belirsiz | — | Eski "free access" programı arşivlenmiş; güncel ücretsiz okuma durumu doğrulanamadı. |
| IEC 60364 serisi, IEC 60534-1, IEC 61537, IEC 62305, EN 54-14, EN 1838, ISO 8100-32, ISO 1217, ISO 4190-1, ISO 8573, ISO 8100-30, DIN 19643, VDI 2052, ASHRAE 90.1, HTM 02-01 | Erişilemedi | — | Bu oturumda erişim denenmedi veya ücretli; metinleri okunmadı. |
| Binalarda Enerji Performansı Yönetmeliği, Binaların Yangından Korunması Hakkında Yönetmelik | Ücretsiz (Mevzuat) | Konsolide metin kontrol edilmedi | Erişilebilir; sonraki adımda kontrol edilebilir. |

## Ayrıntılar

### TBDY 2018

- **Resmi Gazete (18.03.2018, 30364):** robots.txt nedeniyle açılamadı.
- **Aile Bakanlığı ve Lexpera sayfaları:** yalnızca 6 madde içeriyor (kapsam, dayanak, yürürlük = 01.01.2019). Teknik metin ekte, ek bir .docx/.pdf dosyasında.
- **Üniversite barındırdığı kopya (ITU, `e-deprem.pdf`):** Bölüm 6.2 "Eşdeğer Deprem Yükleri" ve şu denklemler okundu (metin PDF'ten bozuk çıktığı için yalnızca yapı olarak):
  - Denklem 6.1: `F_ie = m_e · A_ie · B_e / R_e · I`
  - Denklem 6.2–6.3: `A_ie` tanımı (doğrusal analiz ve modal)
  - Denklem 6.4: `T_e = 2π√(m_e / k_e)`, bu durumda `B_e = 1`
  - Denklem 6.5: `F_ie ≥ 0.3 · m_e · I · S_DS · g` (minimum kuvvet)
  - Denklem 6.6: göreli kat ötelemesi sınırı
  - **Tablo 6.2 (Be, Re):** 20 satırın tamamı `mekanik_hesap/veri/tbdy_tablo_6_2.json` ile birebir eşleşti.
- **Kısıt:** Bu kopyanın resmi nüsha ile aynı olduğu doğrulanamadı. Denklemlerin kodla (`ek/sismik_aski.py`) karşılaştırması bu turda yapılmadı; özellikle 6.5 minimum kuvvet kuralının kodda olup olmadığı açık.
- **Sonuç:** Tablo 6.2 için kısmi teyit var; denklemler için resmi metin teyidi bekliyor.

### ASHRAE 62.1-2025

- Ücretsiz yayımlanan Addendum a (30.06.2026) incelendi. Değişiklikler yalnızca süpermarket satırlarında (Tablo 6-1, K-1, N-1). Tablo 6.2.2.1 değişmemiş.
- `hvac/havalandirma.py` içinde ASHRAE 62.1 yalnızca tuvalet/banyo egzoz pratik kabulü için atıf yapıyor; süpermarket değeri kullanılmıyor. Etki yok.
- Kaynağın resmi PDF'i değil, özet okumadır; değerler orijinalden teyit edilmelidir (metinde üstü çizili değerler kaybolmuştu).

### ISO 7396-1 (tıbbi gaz)

- Katalog: 3. baskı 2016, Amd 1:2017. Sayfa ücretli (CHF 227), ücretsiz tam metin yok. 4. baskı (FDIS) henüz yayımlanmamış.
- `medikal/__init__.py` modülü zaten "pratik kabul" olarak işaretli; değişiklik gerekmiyor.

### DS/EN 12845

- Katalog metadatası: 2020 baskı, 190 sayfa, ücretli tam metin. Yangın modülünde (`yangin/__init__.py`) atıf "STANDART-TEYIT" ile işaretli.

### Ücretli ve erişilemeyen metinler

Aşağıdakiler bu oturumda açılamadı veya ücretli bulundu. Bunların madde ve tablo teyidi için **proje sahibinin ya da yetkin bir mühendisin** standart nüshasına erişmesi gerekir:

- TSE/TS (TS 13384, TS EN 671, TS EN 806, TS EN 12056, TS 7363, TS 11899, TS 2164, TS 498, TS 825, TS EN 13779, TS EN 12464-1, TS EN 12975, TS EN 15316)
- CEN/ISO/IEC: ISO 14644-1/2/4, ISO 14520, ISO 6183, ISO 8100-30/32, ISO 1217, ISO 4190-1, ISO 8573, IEC 60364 serisi, IEC 60534-1, IEC 61537, IEC 62305, EN 54-14, EN 1838, EN 12101, EN 50173
- DIN 1988-300, DIN 19643, VDI 2052
- NFPA 13 (ücretsiz okuma durumu doğrulanamadı)
- ASHRAE 90.1, HTM 02-01

**Not:** TS 825 için bir üniversite sunucusunda standardın izinsiz kopyası bulundu. Telif hakkı nedeniyle bu kopya kullanılmadı ve bağlantısı belgeye eklenmedi.

## Sonraki adımlar (öneri)

1. TBDY 2018 resmi ekini (Resmi Gazete veya AFAD) bulup 6.2 denklemlerini ve 6.5 minimum kuvvet kuralını kodla karşılaştırmak.
2. Mevzuat kaynaklı (Binalarda Enerji Performansı, Yangından Korunma) metinleri konsolide haliyle kontrol etmek.
3. Ücretli standartlar için proje sahibinin nüsha erişimi; teyit edilen madde numaraları `STANDART-TEYIT.md` içine işlenir.

## Kaynaklar

- [AFAD – TBDY](https://afad.gov.tr/turkiye-bina-deprem-yonetmeligi) (erişildi: yalnızca arama sonucu; sayfa içeriği açılamadı)
- [Resmi Gazete 18.03.2018](https://resmigazete.gov.tr/eskiler/2018/03/20180318M1-2.htm) (robots.txt nedeniyle açılamadı)
- [Aile Bakanlığı TBDY sayfası](https://www.aile.gov.tr/eyhgm/mevzuat/ulusal-mevzuat/yonetmelikler/turkiye-bina-deprem-yonetmeligi/) (yalnızca 6 madde)
- [Lexpera TBDY](https://www.lexpera.com.tr/mevzuat/yonetmelikler/turkiye-bina-deprem-yonetmeligi-1) (yalnızca 6 madde)
- [ITU e-deprem.pdf (TBDY kopyası, üniversite barındırması)](https://web.itu.edu.tr/yamanhak/ders/uyg/e-deprem.pdf)
- [ASHRAE 62.1-2025 Addendum a](https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/62_1_2025_a_20260630.pdf)
- [ISO 7396-1:2016](https://www.iso.org/standard/60061.html)
- [DS/EN 12845 (GlobalSpec kataloğu)](https://standards.globalspec.com/std/14215686/ds-en-12845)
- [DIN 1988-300 (DIN Media)](https://www.dinmedia.de/en/standard/din-1988-300/151964210)
