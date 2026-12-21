# Standart erişim kaydı

Bu belge, `STANDART-TEYIT.md` içinde atıf yapılan standart ve mevzuatın **internet üzerinden ne kadar erişilebildiğini** ve hangi kısmının kontrol edilebildiğini kaydeder. Kontrol tarihi: 21.12.2026. Burada yazılanlar **standart teyidi değildir**; yalnızca erişim durumu ve kısmi karşılaştırma sonucudur.

Kural: Ücretli ya da erişilemeyen metinler "doğrulandı" olarak işaretlenmez. İkincil veya izinsiz kopyalar teyit kaynağı olarak kullanılmaz.

## Özet

| Kaynak | Erişim | Ne kontrol edildi | Durum |
|---|---|---|---|
| TBDY 2018 (Türkiye Bina Deprem Yönetmeliği) | Resmî AFAD PDF'i erişilebilir | Bölüm 6.1.2, 6.2.1–6.2.5, Tablo 6.2 ve 6.3; PDF basılı sayfa 103–107 | Denklem 6.1/6.5, düşey yük 6.2.4, askı yükü 6.2.5 ve Tablo 6.2 kodla karşılaştırıldı; tablo 20/20 eşleşti. Bağlantı ve göreli yer değiştirme tasarımı kodda yok. |
| ASHRAE 62.1-2025 (+ Addendum a) | Kısmi (ücretsiz ek/errata) | Addendum "a" değişiklikleri | Değişiklik yalnızca süpermarket satırlarında; kodda kullanılmıyor. |
| ISO 7396-1 (tıbbi gaz) | Yalnızca katalog metaverisi | ISO 7396-1:2016 + Amd 1:2017; 4. baskı ISO 7396-1:2027 yaşam döngüsü | Tam metin ücretli/erişilemedi. 2027 baskısı 21.12.2026'da yayımlanmamış, "under publication" durumunda. |
| BS EN 12845 (sprinkler) | Yalnızca katalog metaverisi | BS EN 12845:2015+A2:2026; 30.09.2026 yayımı | Ücretli; Birleşik Krallık baskısıdır, Türkiye'deki TS EN ulusal benimsemesini kanıtlamaz. |
| DIN 1988-300 (boru çapı) | Yalnızca satış sayfası | — | Ücretli; metin okunamadı. |
| TS 13384, TS EN 671, TS EN 806, TS EN 12056, TS 7363, TS 11899, TS 2164, TS 498, TS 825, TS EN 13779, TS EN 12464-1, TS EN 12975, TS EN 15316 vb. | Erişilemedi | — | Ücretli TSE/CEN standartları; arama yalnızca satış ve üçüncü taraf kopyalara çıktı. Bunlar kullanılmadı. |
| ISO 14644-1/2/4 (temiz oda) | ISO yayıncı kataloğu; tam normatif metin ücretli | ISO 14644-1:2015, ISO 14644-2:2015, ISO 14644-4:2022 | ISO 14644-1:2015 sayfası Published/current gösteriyor; 2026 incelemesi 03.12.2026'da kapanmış ve yaşam döngüsü 90.92 (to be revised) ile 90.93 (confirmed) olaylarını birlikte listeliyor. Yeni baskı yayımlanmış değil; durum izlenmeli. |
| NFPA 13 (sprinkler) | Belirsiz | — | Eski "free access" programı arşivlenmiş; güncel ücretsiz okuma durumu doğrulanamadı. |
| IEC 60364-5-52:2009+A1:2024, IEC 60364-5-54:2011+A1:2021, IEC 62305 serisi, ISO 8100-1:2026, ISO 8100-32:2020, ASHRAE 62.1-2025, HTM 02-01:2026 ve diğer IEC/EN/ISO/DIN kaynakları | Kısmi/katalog metaverisi | İlgili resmî yayıncı kataloglarında baskı/yıl bilgileri | Tam normatif metinler bu kontrolde okunmadı; ilgili fonksiyon/madde eşleştirmesi ayrıca yapılmalıdır. |
| Binalarda Enerji Performansı Yönetmeliği | Ücretsiz (Mevzuat) | Bu kontrolde konsolide metin maddeleri incelenmedi | Erişilebilir; ayrı kontrol bekliyor. |
| Binaların Yangından Korunması Hakkında Yönetmelik (BYKHY) | Ücretsiz, resmî Mevzuat Bilgi Sistemi konsolide metni | Madde 90–98; özellikle 92(3),(7), 93(1)-(2), 94(5)-(6), 95(2),(5), 96(5), 98 | Hidrant/depo/dolap/pompa/sprinkler hükümleri okundu; ilgili ön hesapların kapsam sınırları ve eksik kontroller kayda geçirildi. |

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

- ISO katalog kaydı: 3. baskı ISO 7396-1:2016 ve Amd 1:2017. 4. baskı ISO 7396-1:2027, 21.12.2026 itibarıyla "under publication" aşamasında ve beklenen yayım tarihi 2027-01; henüz yayımlanmış değil. Tam normatif metin ücretlidir ve okunmadı.
- NHS England'ın HTM 02-01 Part A (tasarım, kurulum, validasyon ve doğrulama) ve Part B (işletme yönetimi) bölümleri 19.08.2026'da yayımlanmıştır. Bu İngiltere rehberidir; Türkiye'deki TSE/TS EN ulusal benimsemesini kanıtlamaz.
- `medikal/__init__.py` içindeki birim priz debileri, eşzamanlılık, otonomi, boru hızı ve zon varsayımları proje girdisi olarak kalır; ISO/HTM tam metni ve TSE kabulü incelenmeden teyit edilmiş sayılmaz.

### Temiz odalar — ISO 14644 serisi

- ISO 14644-1:2015, 2. baskı, ISO ürün sayfasında yayımlı/current olarak listelenir. Sayfa kapsamı, 0,1–5 µm eşik parçacık boyutlarında havada asılı parçacık konsantrasyonu ile temiz oda/temiz bölge sınıflandırmasıdır. Parçacıkların fiziksel, kimyasal, radyolojik veya canlı/viable niteliklerini sınıflandırmaz.
- ISO yaşam döngüsü sayfası 2026-07-15'te sistematik incelemenin başladığını ve 2026-12-03'te kapandığını gösterir; ardından hem 90.92 "International Standard to be revised" hem 90.93 "International Standard confirmed" olay kayıtlarını listeler. Sayfanın üst özeti hâlâ Published/current der; bu iki yaşam döngüsü olayının sonucu belirsiz göründüğünden ISO katalog durumu tekrar kontrol edilmelidir. 21.12.2026 itibarıyla yeni baskı yayımlanmış değildir.
- ISO 14644-1 sınıflandırma standardı ACH, HEPA debisi, basınç kademesi, HVAC tasarımı, GMP sınıfı veya MACO/HBEL kararını tek başına vermez. ISO 14644-2 izleme, ISO 14644-4 tasarım kapsamındadır; tam metinleri bu incelemede okunmadı.
- `temiz_oda/__init__.py` içindeki ISO partikül konsantrasyonu ve örnekleme noktası hesapları Tablo 1, Tablo A.1, Ek A Formül A.1 ve Ek E Tablo E.1/Formül E.1 ile kod düzeyinde karşılaştırılmıştır. ACH, kaçak debisi, HEPA birim kapasitesi, ısı/nem farkı ve MACO güvenlik faktörü proje kabulleridir ve artık parametre atlandığında RuntimeWarning üretir.

### Sprinkler — BS EN 12845

- BSI katalog kaydında BS EN 12845:2015+A2:2026, 30.09.2026 yayım tarihiyle güncel Birleşik Krallık baskısı olarak listelenir. Tam metin ücretlidir ve burada okunmadı. Bu kayıt Türkiye'deki TS EN baskısının aynı değişiklikleri içerdiğini kanıtlamaz. `mekanik_hesap/yangin/__init__.py` içindeki sprinkler debisi bağıntısı K√p formunda ön hesaptır; başlık yerleşimi, tehlike sınıfı, tasarım alanı/yoğunluk, en elverişsiz hidrolik ağ, boru ve pompa hesabı ayrı doğrulanmalıdır.

### Binaların Yangından Korunması Hakkında Yönetmelik (BYKHY)

- **Birincil kaynak:** Mevzuat Bilgi Sistemi'ndeki [resmî konsolide yönetmelik metni](https://mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe?MevzuatNo=200712937&MevzuatTertip=5&MevzuatTur=21). Kontrol edilen hükümler Madde 90–98'dir; sayfa yürürlükteki konsolide metni gösterir.
- **Madde 90:** Sabit söndürme sistemleri ilgili mevzuat/standartlara göre tasarlanmalı, tesis edilmeli ve işletilmeli; yetkili merci tarafından kontrol edilip onaylanmalıdır.
- **Madde 92(3):** Depo süreleri düşük/orta/yüksek tehlike sınıfları için sırasıyla 30/60/90 dakikadır. Madde 92(4)-(5), çoklu sulu söndürme sistemlerinde hidrolik hesap veya Ek-8 tablolarıyla toplam debi/süre ilişkisinin kullanılmasını öngörür.
- **Madde 92(7):** Yalnız çevre hidrant sistemi varsa en az 1900 L/dk debi 90 dakika sağlanmalıdır. Madde 7(12) kapsamındaki alanlarda dış hidrant sistemi için en az 5700 L/dk debi 60 dakika depolanmalıdır.
- **Madde 93(1)-(2):** Yangın pompalarında kapalı vana yüksekliği, %150 debi noktasındaki basma yüksekliği ve %130 anma debisi koşulları; pompa yedekliliği ile ilgili hükümler bulunur. Bu koşullar bir tek debi/basınç sayısı ile doğrulanamaz.
- **Madde 94(5)-(6):** İtfaiye su alma ağzı olmayan, yarı-sert yuvarlak hortumlu dolap senaryosunda 100 L/dk ve 400 kPa; yassı hortumlu dolap senaryosunda 400 L/dk ve en az 400 kPa tasarım koşulları bulunur. Hortum sınıfı, personel ve sistem düzeni önemlidir.
- **Madde 95(2),(5):** Hidrant tasarım debisi en az 1900 L/dk ve çıkış basıncı 700 kPa'dır; debi tehlike sınıfına göre artırılır. Ring olmayan hidrant su besleme hattında en düşük boru çapı 100 mm olmalı ve hidrolik hesapla belirlenmelidir.
- **Madde 96(5):** Sprinkler tasarımı TS EN 12845'e göre yapılır. Düşük ve Orta Tehlike-1 alanlarında standart başlık en çok 21 m² alanı koruyacak şekilde yerleştirilebilir; bu sınır diğer tehlike sınıflarına otomatik genellenemez.
- **Madde 98:** Köpüklü ve gazlı sabit söndürme sistemleri uygun, güncel, sertifikalı ve ilgili standartlara göre tasarlanmalıdır.

**Bu kontrolden doğan kod değişikliği:** `hidrant_hatti`, tek-hat/ring olmayan ön hesap kapsamı için Madde 95(2),(5)'teki 1900 L/dk, 700 kPa ve 100 mm alt sınırlarını artık reddedici girdi kontrolleri olarak uygular. `su_deposu` genel Q×t hesabıdır; tehlike/sistem tipini otomatik seçmez ve 60 dakika varsayılanı uyarıyla kullanılır. Testler 1900×90 ve 5700×60 dakika örnek hacimlerini doğrular. Tam pompa eğrisi/yedekliliği, ring hidrolik ağı, sprinkler tasarımı, dolap hortum/basınç senaryoları ve gazlı/köpüklü ajan sistem tasarımı kapsam dışıdır.

### Ücretli ve erişilemeyen metinler

Aşağıdakiler bu oturumda açılamadı veya ücretli bulundu. Bunların madde ve tablo teyidi için **proje sahibinin ya da yetkin bir mühendisin** standart nüshasına erişmesi gerekir:

- TSE/TS (TS 13384, TS EN 671, TS EN 806, TS EN 12056, TS 7363, TS 11899, TS 2164, TS 498, TS 825, TS EN 13779, TS EN 12464-1, TS EN 12975, TS EN 15316)
- CEN/ISO/IEC: ISO 14644-1/2/4, ISO 14520, ISO 6183, ISO 8100-30/32, ISO 1217, ISO 4190-1, ISO 8573, IEC 60364 serisi, IEC 60534-1, IEC 61537, IEC 62305, EN 54-14, EN 1838, EN 12101, EN 50173
- DIN 1988-300, DIN 19643, VDI 2052
- NFPA 13 (ücretsiz okuma durumu doğrulanamadı)
- ASHRAE 90.1, HTM 02-01

**Not:** TS 825 için bir üniversite sunucusunda standardın izinsiz kopyası bulundu. Telif hakkı nedeniyle bu kopya kullanılmadı ve bağlantısı belgeye eklenmedi.

## Sonraki adımlar (öneri)

1. Ücretli ISO/IEC/EN/TSE metinlerine proje sahibinin lisanslı erişimi sağlandığında, her fonksiyon için tam baskı, ulusal benimseme ve ilgili madde/tablo nüshadan kontrol edilmeli.
2. Türkiye'de uygulanacak TS EN/TS baskıları, TSE katalog kaydı ve proje tarihindeki geçiş hükümleri üzerinden ayrı doğrulanmalı; BSI/DIN/IEC/ISO yayın metaverisi tek başına ulusal kabul değildir.
3. Yangın, medikal gaz, temiz oda, elektrik koruması ve tesisat sismik sabitleme hesapları için formül kontrolünün ötesinde sistem tasarımı, üretici verisi ve proje özelinde yetkin mühendis incelemesi tamamlanmalı.

## Kaynaklar

- [AFAD – TBDY](https://afad.gov.tr/turkiye-bina-deprem-yonetmeligi) (yayım ve yürürlük metaverisi)
- [Resmi Gazete 18.03.2018](https://resmigazete.gov.tr/eskiler/2018/03/20180318M1-2.htm) (robots.txt nedeniyle açılamadı)
- [Aile Bakanlığı TBDY sayfası](https://www.aile.gov.tr/eyhgm/mevzuat/ulusal-mevzuat/yonetmelikler/turkiye-bina-deprem-yonetmeligi/) (yalnızca 6 madde)
- [Lexpera TBDY](https://www.lexpera.com.tr/mevzuat/yonetmelikler/turkiye-bina-deprem-yonetmeligi-1) (yalnızca 6 madde)
- [AFAD – TBDY 2018 resmî PDF](https://www.afad.gov.tr/kurumlar/afad.gov.tr/2309/files/TBDY_2018.pdf) (Bölüm 6, basılı sayfa 103–107 incelendi)
- [Mevzuat Bilgi Sistemi – BYKHY konsolide metin](https://mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe?MevzuatNo=200712937&MevzuatTertip=5&MevzuatTur=21) (Madde 90–98 incelendi)
- [ISO 14644-1:2015, resmî ürün ve yaşam döngüsü kaydı](https://www.iso.org/standard/14644-1) (kapsam, güncel yayın ve 2026 inceleme olayları)
- [ASHRAE 62.1-2025 Addendum a](https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/62_1_2025_a_20260630.pdf)
- [ISO 7396-1:2016](https://www.iso.org/standard/60061.html) · [ISO 7396-1:2027 yaşam döngüsü](https://www.iso.org/standard/87169.html) · [NHS England HTM 02-01 (19.08.2026)](https://www.england.nhs.uk/publication/health-technical-memorandum-02-01-medical-gas-pipeline-systems/)
- [BS EN 12845:2015+A2:2026 (BSI)](https://knowledge.bsigroup.com/products/fixed-firefighting-systems-automatic-sprinkler-systems-design-installation-and-maintenance-4)
- [DIN 1988-300 (DIN Media)](https://www.dinmedia.de/en/standard/din-1988-300/151964210) · [IEC 60364-5-52:2009+A1:2024](https://webstore.iec.ch/en/publication/103734) · [IEC 62305-3:2024](https://webstore.iec.ch/en/publication/33680) · [ISO 8100-1:2026](https://www.iso.org/standard/80553.html) · [ISO 8100-32:2020](https://www.iso.org/standard/73084.html)
