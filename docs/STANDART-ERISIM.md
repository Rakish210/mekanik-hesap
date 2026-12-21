# Standart erişim kaydı

Bu belge, `STANDART-TEYIT.md` içinde atıf yapılan standart ve mevzuatın **internet üzerinden ne kadar erişilebildiğini** ve hangi kısmının kontrol edilebildiğini kaydeder. Kontrol tarihi: 21.12.2026. Burada yazılanlar **standart teyidi değildir**; yalnızca erişim durumu ve kısmi karşılaştırma sonucudur.

Kural: Ücretli ya da erişilemeyen metinler "doğrulandı" olarak işaretlenmez. İkincil veya izinsiz kopyalar teyit kaynağı olarak kullanılmaz.

## Özet

| Kaynak | Erişim | Ne kontrol edildi | Durum |
|---|---|---|---|
| TBDY 2018 (Türkiye Bina Deprem Yönetmeliği) | Resmî AFAD PDF'i erişilebilir | Bölüm 6.1.2, 6.2.1–6.2.5, Tablo 6.2 ve 6.3; PDF basılı sayfa 103–107 | Denklem 6.1/6.5, düşey yük 6.2.4, askı yükü 6.2.5 ve Tablo 6.2 kodla karşılaştırıldı; tablo 20/20 eşleşti. Bağlantı ve göreli yer değiştirme tasarımı kodda yok. |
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

- **Birincil kaynak:** AFAD'ın yayımladığı resmî TBDY 2018 PDF'i erişilebilir ve bu kontrolde doğrudan incelendi: [AFAD – TBDY 2018, resmî PDF](https://www.afad.gov.tr/kurumlar/afad.gov.tr/2309/files/TBDY_2018.pdf). AFAD yönetmelik sayfası, düzenlemenin 18.03.2018'de yayımlandığını ve 01.01.2019'da yürürlüğe girdiğini belirtir.
- **Bölüm 6.1.2 (basılı sayfa 103):** Yapısal olmayan eleman/donanım yapıya sabit bağlanmalı; bağlantı elemanları Bölüm 6'daki eşdeğer deprem yüklerini ve yerdeğiştirmeleri karşılayacak kapasitede olmalı; sürtünmeden gelen ilave kapasite hesaba katılmamalıdır.
- **Denklem 6.1 (basılı sayfa 104):** `F_ie = m_e · A_ie · B_e / R_e`. Burada `A_ie`, DD-2 deprem yer hareketi altında donanımın döşemeye bağlandığı bölgeye etkiyen en büyük toplam ivmedir. `B_e` ve `R_e` donanım türü için Tablo 6.2'den alınır. `I` bina önem katsayısıdır; Denklem 6.1'de çarpan olarak değil, alt sınır ve düşey eşdeğer yük ifadelerinde kullanılır.
- **Denklem 6.5 (basılı sayfa 106):** `F_ie ≥ 0.3 · m_e · I · S_DS · g` alt sınırı. Kaynak, hesaplanan Denklem 6.1 kuvvetinin bu değerden küçük alınamayacağını açıkça söyler.
- **Tablo 6.2 (basılı sayfa 106):** Mekanik/elektrik donanımlar için 20 adet `B_e/R_e` çifti `mekanik_hesap/veri/tbdy_tablo_6_2.json` ile karşılaştırıldı; tüm 20 satır eşleşti. Bu karşılaştırma `tests/test_ek_sismik.py::test_tbdy_resmi_tablosundaki_20_katsayi_kaydi` regresyon testiyle sabitlendi.
- **Madde 6.2.4 (basılı sayfa 106):** İki dik yatay doğrultu ayrı yük durumlarıdır; sabit yükler ve servis yükleri ile `±0.3 · m_e · I · S_DS · g` düşey eşdeğer deprem yükü birlikte uygulanır.
- **Madde 6.2.5 (basılı sayfa 106):** Zincir/kablo gibi askı tipi bağlantıda yukarıdaki eşdeğer yükler yerine donanım ağırlığının `1.4` katı yatay ve düşey doğrultularda birlikte uygulanır.
- **Madde 6.3.1–6.3.2 (basılı sayfa 107):** Bağlantı noktaları farklı göreli hareket edebilen noktalar arasındaysa göreli yerdeğiştirme etkileri ayrıca hesaba katılmalıdır.
- **Kodla karşılaştırma:** `tbdy_donanim_yuku`, Denklem 6.1 ve 6.5'i, 6.2.4 düşey yük büyüklüğünü ve 6.2.5 askı yükünün `1.4W` büyüklüğünü uygular. Tablo 6.2'nin tüm 20 katsayı çifti kaynakla eşleşir. Yüksek `A_ie` durumunda Denklem 6.1'in, düşük durumda 6.5 alt sınırının seçildiği testlerle denetlenir.
- **Uygulama sınırı:** Kod `A_ie` değerini bina analizinden türetmez; tasarımcıdan m/s² cinsinden girdi olarak alır. `I` bina önem katsayısı ve donanım sınıfı proje için açıkça belirlenmelidir. Kod ankraj/bulon/dübel/kaynak kapasitesini, yük yolunu, 6.3 göreli yerdeğiştirmesini, boru/kanal esnek bağlantılarını, iki yatay doğrultu yük kombinasyonlarını veya sistem düzeyinde yapısal analizi çözmez. `sismik_kuvvet`, `aski_tasarim_yuku` ve DN askı aralığı tablosu, TBDY'nin tam tasarım yöntemi olarak sunulamaz.
- **Sonuç:** Bölüm 6.2'nin belirtilen denklem/tablo hükümleri ve kodun bunları sınırlı biçimde uygulayan kısmı resmî kaynakla karşılaştırıldı. Bu, tüm sismik askı/ankraj tasarımının, TS/ulusal diğer standartların veya projeye özel uygunluğun onayı değildir; modülün doğrulama durumu açık kalır.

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

- [AFAD – TBDY](https://afad.gov.tr/turkiye-bina-deprem-yonetmeligi) (yayım ve yürürlük metaverisi)
- [Resmi Gazete 18.03.2018](https://resmigazete.gov.tr/eskiler/2018/03/20180318M1-2.htm) (robots.txt nedeniyle açılamadı)
- [Aile Bakanlığı TBDY sayfası](https://www.aile.gov.tr/eyhgm/mevzuat/ulusal-mevzuat/yonetmelikler/turkiye-bina-deprem-yonetmeligi/) (yalnızca 6 madde)
- [Lexpera TBDY](https://www.lexpera.com.tr/mevzuat/yonetmelikler/turkiye-bina-deprem-yonetmeligi-1) (yalnızca 6 madde)
- [AFAD – TBDY 2018 resmî PDF](https://www.afad.gov.tr/kurumlar/afad.gov.tr/2309/files/TBDY_2018.pdf) (Bölüm 6, basılı sayfa 103–107 incelendi)
- [ASHRAE 62.1-2025 Addendum a](https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/62_1_2025_a_20260630.pdf)
- [ISO 7396-1:2016](https://www.iso.org/standard/60061.html)
- [DS/EN 12845 (GlobalSpec kataloğu)](https://standards.globalspec.com/std/14215686/ds-en-12845)
- [DIN 1988-300 (DIN Media)](https://www.dinmedia.de/en/standard/din-1988-300/151964210)
