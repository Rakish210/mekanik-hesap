# STANDART-TEYIT — Fonksiyon bazlı mühendislik doğrulama kaydı

> **Durum: AÇIK / TAMAMLANMADI.** Kayıt listesi 89 başlıktır: 88 herkese açık hedef fonksiyon giriş noktası ve 1 özel yardımcı fonksiyon. Aynı kısa fonksiyon adı farklı modüllerde tekrar edebildiğinden 86 benzersiz kısa ad vardır. Kod varlığı, elle türetilmiş matematik testi, yayımlı kaynak örneğiyle bağımsız karşılaştırma ve standart doğrulaması ayrı ölçütlerdir.

## Durum sınıfları

- **Kodlanmış:** Fonksiyon kaynak kodunda mevcut.
- **Matematiksel olarak doğrulanmış:** Denklem, boyut/birim analizi ve bağımsız referans hesabı karşılaştırılmış; tolerans ve inceleme kaydı eklenmiş.
- **Standartla doğrulanmış:** Projede uygulanacak ülke/baskı/yıl, madde/tablo/ek ve zorunlu hükümler birincil nüshadan kontrol edilmiş.
- **Projede kullanılabilir:** Proje girdileri, sınır durumları, ekipman verileri, mevzuat, koordinasyon ve yetkin mühendis onayı tamamlanmış.

## Genel sonuç

| Ölçüt | Durum |
|---|---:|
| Kayıt başlığı (kamuya açık hedefler + özel yardımcı) | 89 / 89 |
| Kamuya açık hedef fonksiyon giriş noktası | 88 / 88 |
| Özel yardımcı fonksiyon kaydı | 1 / 1 |
| Benzersiz kısa fonksiyon adı | 86 / 86 |
| Kodda mevcut kamuya açık hedef giriş noktası | 88 / 88 |
| Testlerde doğrudan çağrısı bulunan benzersiz kısa ad | 86 / 86 |
| Elle türetilmiş formül referans testi bulunan benzersiz kısa ad | 86 / 86 (kaynak metin/madde teyidi değildir; bkz. MATEMATIK-DOGRULAMA.md) |
| Yayımlı kaynakta sayısal örnekle ayrıca karşılaştırılan hedef | 7 / 88 |
| Madde/baskı bazında standart doğrulaması | 0 / 88 |
| Projeye özel kullanım onayı | 0 / 88 |

**P0 mühendislik doğrulaması tamamlanmış değildir.** Test takımında 86 benzersiz fonksiyon adının tamamı doğrudan çağrılmaktadır. Asansör modülündeki `tasiyabilirlik` fonksiyonunun beş dakikalık kapasite bağıntısı ISO 8100-32:2020 Ek D örneğiyle; basınçlı hava modülündeki `tank_hacmi` fonksiyonunun bağıntısı CAGI Compressed Air & Gas Handbook 7. baskı, Bölüm 4, Şekil 4.28 örneğiyle; `boru_capi` fonksiyonunun serbest hava debisi dönüşümü ideal gaz bağıntısıyla; `basinc_kaybi` fonksiyonunun tam izotermal sıkıştırılabilir akış bağıntısı `fluids` teknik dokümantasyonuyla; elektrik modülündeki `gerilim_dusumu` fonksiyonunun normal servis sıcaklığı direnci ve reaktanslı gerilim düşümü bağıntısı IEC 60364-5-52:2009 Ek G ve Schneider Electrical Installation Guide formülüyle; `ups_secimi` fonksiyonunun akü kapasitesi ideal enerji dengesiyle; HVAC modülündeki `uc_yollu_kvs` fonksiyonunun su için Kv kapasitesi ve vana otoritesi IEC 60534-1:2023 ile üretici otorite tanımı üzerinden bağımsız sayısal olarak karşılaştırılmıştır. Bu nedenle yayımlı/harici bir kaynaktaki sayısal örnekle ayrıca karşılaştırılmış hedef sayısı 7/88'dir. Bu sayı, testlerde elle yeniden türetilmiş bağıntılarla kontrol edilen 86 benzersiz kısa fonksiyon adından farklı bir ölçüttür. UPS karşılaştırması yalnızca sabit güç/nominal DC gerilim/verim varsayımı altındaki `Ah=P*t/(V*η)` aritmetiğini doğrular; deşarj eğrisi, son gerilim, yaşlanma, sıcaklık ve üretici seçimi dahil gerçek akü boyutlandırmasını doğrulamaz. Vana kontrolü yalnızca su (SG≈1), türbülanslı akış ve tek kontrol edilen akış yolu içindir; üç yollu vananın her port/akış yolu için üretici karakteristiği ayrıca incelenmelidir. Bu kayıtlar yalnızca belirtilen formül ve örnek girdilerinin matematiksel karşılaştırmasını ifade eder; fonksiyonların tüm tasarım kabullerinin/standart uygunluğunun doğrulandığı anlamına gelmez. Kayıtlı 86 fonksiyonun tamamı için elle türetilmiş formül referansı `tests/test_matematik_referans.py` ile karşılaştırılmıştır; ayrıntı ve açık katsayı kararları `docs/MATEMATIK-DOGRULAMA.md` dosyasındadır. Bu, kaynak metin teyidi değildir. Madde/baskı bazında Türkiye'deki ulusal kabul ve proje uygunluğu tamamlanmadığından standart doğrulaması ve proje onayı 0/88 olarak kalır.

## Erişim kaydı

Hangi standartların internetten açılabildiği ve hangi kontrollerin yapıldığı için bkz. [STANDART-ERISIM.md](STANDART-ERISIM.md).

## Kapatma şartı

Her fonksiyonda kod formülü ve tüm giriş/çıkış birimleri, boyut analizi, özgün kaynak, standardın tam baskı/yıl bilgisi, madde/tablo/ek, tasarım kabulleri, geçerlilik aralığı, en az bir bağımsız referans hesabı ve toleransı, sınır durum testleri, inceleyen mühendis ve tarih bulunmalıdır. Kaynağa erişim yoksa kayıt açık kalır.

## Resmî kaynak kataloglarından doğrulanabilen baskı metaverisi (21.12.2026)

Bu bölüm yalnızca yayımlanma/baskı durumunu kaydeder. Standartların tam metni, madde hükümleri ve Türkiye'deki TS EN benimsemesi kontrol edilmeden fonksiyonlar standartla doğrulanmış sayılmaz.

- **Medikal gaz:** ISO 7396-1:2016 (3. baskı) ve Amd 1:2017 yayımlıdır. ISO kataloğunda 4. baskı (ISO 7396-1:2027) 21.12.2026 itibarıyla aşama 60.00 "under publication" durumundadır; beklenen yayım tarihi 2027-01'dir ve henüz yayımlanmış değildir. NHS England'ın yenilenmiş HTM 02-01 Part A (tasarım, kurulum, validasyon ve doğrulama) ve Part B (işletme yönetimi) bölümleri 19.08.2026'da yayımlanmıştır. HTM İngiltere rehberidir; Türkiye'deki TSE/TS EN kabulünü kanıtlamaz. [HTM 02-01, NHS England 2026](https://www.england.nhs.uk/publication/health-technical-memorandum-02-01-medical-gas-pipeline-systems/) · [ISO 7396-1:2016](https://www.iso.org/standard/60061.html) · [Amd 1:2017](https://www.iso.org/standard/72456.html) · [4. baskı yaşam döngüsü](https://www.iso.org/standard/87169.html)
- **Temiz oda:** Yayımlanmış baskı ISO 14644-1:2015 (2. baskı) olup ISO sayfa özetinde 2021'de teyit edildiği ve sürümün güncel kaldığı belirtilir. Aynı yaşam döngüsü kaydı 2026-07-15'te yeni sistematik inceleme başlatıldığını ve 2026-12-03'te inceleme kapanışını gösterir; 90.92 (revizyon) ve 90.93 (teyit) durum kodları sayfada tarihsiz olası sonuçlar olarak birlikte listelenir. Bu nedenle 2026 incelemesinin nihai kararını katalog sayfasından tek başına belirlemek mümkün değildir; yeni baskı yayımlanmış görünmez ve durum TSE/ISO kaydı üzerinden ayrıca teyit edilmelidir. Standart parçacık konsantrasyonuna göre sınıflandırmayı ele alır; evrensel ACH tablosu vermez. [ISO 14644-1:2015 ve yaşam döngüsü](https://www.iso.org/standard/14644-1)
- **Gazlı söndürme:** ISO 14520-1:2023 (4. baskı) genel hükümler; HFC-227ea/FM-200 için ISO 14520-9:2019; FK-5-1-12/Novec için ISO 14520-5:2024 yayımlanmıştır. ISO 14520-1 CO₂'yi kapsamaz. [14520-1:2023](https://www.iso.org/standard/79444.html) · [14520-9:2019](https://www.iso.org/standard/74524.html) · [14520-5:2024](https://www.iso.org/standard/85067.html)
- **CO₂ söndürme:** ayrı standart ISO 6183:2022 (3. baskı) yayımlanmıştır. [ISO 6183:2022](https://www.iso.org/standard/74513.html)
- **Sprinkler:** BSI kataloğunda BS EN 12845:2015+A2:2026 güncel baskı olarak görünür; yayım tarihi 30.09.2026'dır. Bu, Birleşik Krallık baskı kaydıdır ve Türkiye'deki TS EN benimsemesini kanıtlamaz. [BS EN 12845:2015+A2:2026](https://knowledge.bsigroup.com/products/fixed-firefighting-systems-automatic-sprinkler-systems-design-installation-and-maintenance-4)
- **Asansör güvenlik kuralları:** ISO 8100-1:2026 (2. baskı), 2026-03'te yayımlanmış ve 2026-05'te düzeltilmiş sürümü listelenmiştir; ISO 8100-1:2019'un yerini alır. Katalog kapsamı güvenli yapım/montaj kurallarıdır; trafik analizi için ISO 8100-32:2020 ayrı dokümandır ve 2025 sistematik incelemesinde teyit edilerek yürürlükte kalmıştır. ISO 8100-1'in kendi kapsamı deprem koşullu asansörleri ve itfaiyeci kontrolüyle yangın amaçlı kullanım senaryolarını ayrıca şartnamelememektedir. Türkiye'deki TS EN benimsemesi/uygulama şartı ayrıca teyit edilmelidir. [ISO 8100-1:2026](https://www.iso.org/standard/80553.html) · [ISO 8100-32:2020](https://www.iso.org/standard/73084.html)
- **Kablo seçimi ve tesisatı:** IEC 60364-5-52:2009+AMD1:2024 konsolide sürümü 3.1 baskı olarak 2024-11-22 tarihinde yayımlanmış ve IEC kataloğunda geçerli gösterilmiştir. 4. baskı çalışması komite taslağı aşamasındadır; öngörülen yayım 2029-06-29'dur. Türkiye'de kullanılacak TS HD/TS EN ulusal benimsemesi ve tablo baskısı ayrıca belirlenmelidir. [IEC 60364-5-52:2009+AMD1:2024](https://webstore.iec.ch/en/publication/103734)
- **Duman kontrolü / basınç farkı sistemleri:** BS EN 12101-13:2022, BSI kataloğunda güncel olup PDS tasarım-hesap, montaj, kabul ve rutin test kapsamındadır. Tek bir merdiven basınçlandırma debisi bağıntısı bu sistem tasarımının yerine geçmez. [BS EN 12101-13:2022](https://knowledge.bsigroup.com/products/smoke-and-heat-control-systems-pressure-differential-systems-pds-design-and-calculation-methods-installation-acceptance-testing-routine-testing-and-maintenance-1)

- **Deprem mevzuatı:** TBDY 18.03.2018 tarihli Resmî Gazete'de yayımlanmış ve 01.01.2019'da yürürlüğe girmiştir. Bu, mekanik tesisat askı/ankraj formülünü doğrulamaz. [AFAD – TBDY](https://afad.gov.tr/turkiye-bina-deprem-yonetmeligi) · [Resmî Gazete](https://www.resmigazete.gov.tr/eskiler/2018/03/20180318M1-2.htm)
- **Yangın mevzuatı:** yürürlükteki konsolide metin ve proje tarihindeki değişiklikler Mevzuat Bilgi Sistemi'nden kontrol edilmelidir. [Binaların Yangından Korunması Hakkında Yönetmelik](https://www.mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe?MevzuatNo=200712937&MevzuatTertip=5)
- **Alçak gerilim tesisleri – aşırı akım:** IEC 60364-4-43:2023, 4. baskı (2023-07), IEC katalog kaydında geçerli durumdadır. Eski baskı atfı tek başına güncel madde numarası sayılmamalıdır. [IEC 60364-4-43:2023](https://webstore.iec.ch/en/publication/28432)
- **Kablo sistemleri:** IEC 60364-5-52:2009 + AMD1:2024 konsolide baskı 3.1, 2024-11-22 tarihinde yayımlanmış ve katalogda geçerli görünmektedir; 4. baskı geliştirme aşamasındadır. [IEC 60364-5-52:2009+AMD1:2024](https://webstore.iec.ch/en/publication/103734)
- **Topraklama ve koruma iletkenleri:** IEC 60364-5-54:2011 + AMD1:2021 konsolide metni, 3. baskı ve değişiklik 1'i içerir. [IEC 60364-5-54:2011+AMD1:2021](https://webstore.iec.ch/en/publication/68865)
- **Yıldırımdan korunma:** IEC 62305 serisinin 1, 2 ve 3. bölümlerinin 2024 baskıları yayımlanmış; IEC 62305-2:2024 için 2026-10 düzeltmesi (COR2:2026) da katalogda listelenmiştir. Rolling-sphere yaklaşımı ve risk/koruma sınıfı seçimi ilgili güncel bölümün tam nüshasından incelenmelidir. [Part 1:2024](https://webstore.iec.ch/en/publication/27136) · [Part 2:2024](https://webstore.iec.ch/en/publication/28137) · [Part 3:2024](https://webstore.iec.ch/en/publication/33680)
- **Sprinkler:** BSI kayıtlarında BS EN 12845:2015+A2:2026, 30.09.2026 tarihinde yayımlanmış güncel Birleşik Krallık baskısı olarak görünmektedir. Bu kayıt Türkiye'deki TS EN baskısının aynı değişiklikleri içerdiğini kanıtlamaz; TSE ulusal benimseme ayrıca kontrol edilmelidir. [BS EN 12845:2015+A2:2026](https://knowledge.bsigroup.com/products/fixed-firefighting-systems-automatic-sprinkler-systems-design-installation-and-maintenance-4)
- **Havalandırma:** ANSI/ASHRAE 62.1-2025 güncel yayımlanmış baskıdır; minimum havalandırma ve kabul edilebilir iç hava kalitesi kapsamındadır. Duman kontrolü/merdiven basınçlandırma yerine kullanılamaz.
- **Bina havalandırması:** EN 16798-1:2019 iç ortam tasarım girdileri ve EN 16798-3:2017 konut-dışı havalandırma/iklimlendirme sistemi performans gereklilikleri için güncel EN kaynak adaylarıdır. EN 13779:2007 geri çekilmiş ve EN 16798-3:2017 ile değiştirilmiştir (DIN kayıtları). ASHRAE 62.1-2025 ayrı bir Amerikan IAQ standardıdır; EN 12101 duman kontrolünün yerine geçmez. Türkiye'deki TS EN baskısı ve ulusal ek/benimseme ayrıca kontrol edilmelidir. [DIN EN 16798-1:2022-03](https://www.dinmedia.de/en/standard/din-en-16798-1/349622591) · [DIN EN 16798-3:2017-11](https://www.dinmedia.de/en/standard/din-en-16798-3/265595146) · [BSI EN 16798-1:2019](https://knowledge.bsigroup.com/products/energy-performance-of-buildings-ventilation-for-buildings-indoor-environmental-input-parameters-for-design-and-assessment-of-energy-performance-of-buildings-addressing-indoor-air-quality-thermal-environment-lighting-and-acoustics-module) [ASHRAE 62.1-2025](https://ashrae.org/technical-resources/bookstore/standards-62-1-62-2)
- **Basınç farkı ile duman kontrolü:** BS EN 12101-13:2022 basınç diferansiyel sistemlerinin tasarım, hesap, montaj ve testini; BS EN 12101-6:2022 ise sistem kit/bileşenlerini kapsar. Basit `merdiven_basinc` debi denklemi bu standartlara uygun sistem tasarımı değildir. Türkiye'deki ulusal benimseme ve proje kriterleri ayrıca doğrulanmalıdır. [BS EN 12101-13:2022](https://knowledge.bsigroup.com/products/smoke-and-heat-control-systems-pressure-differential-systems-pds-design-and-calculation-methods-installation-acceptance-testing-routine-testing-and-maintenance-1) · [BS EN 12101-6:2022](https://knowledge.bsigroup.com/products/smoke-and-heat-control-systems-specification-for-pressure-differential-systems-kits-1)
- **Havuz suyu arıtımı:** DIN 19643-1…-4 için 2023-06 sürümleri; DIN 19643-2/A1 ve -3/A1 için 2026-07 değişiklikleri DIN kataloğunda güncel olarak listelenmektedir. Bu, basit devir süresi/filtre debisi kabullerini tek başına doğrulamaz. [DIN 19643 arama/katalog durumu](https://www.din.de/en/meta/search/61764%21search?query=DIN+19643)

Resmi katalog metaverisi, standardın tam metni/madde hükümlerinin incelendiği anlamına gelmez. Telifli standart nüshaları ve TSE ulusal benimseme kayıtları ilgili proje sürümü üzerinden kontrol edilmelidir.

## Kapsam dışındaki iki temiz oda yardımcı hesabı — kaynakla karşılaştırılmış

Aşağıdaki iki yardımcı fonksiyon katalogdaki 88 fonksiyonluk teyit listesinde değildir; ancak ISO sınıflandırma/kalifikasyon hesabına doğrudan etki ettikleri için ayrıca incelenip test edilmiştir.

### `mekanik_hesap.temiz_oda.iso_ust_limit`

- **Kaynak:** ISO 14644-1:2015, Tablo 1 (tam sayı sınıfları ve listelenen parçacık çapları), Ek E Tablo E.1 (0,5 artımlı ara sınıflar), Ek E.2 Formül E.1 (tabloda listelenmeyen ara parçacık çapları).
- **Uygulama:** Tam sayı sınıfı + standart çap için Tablo 1; ara sınıf + standart çap için Tablo E.1; listelenmemiş çap için (C_n=10^N(0,1/D)^{2,08}) ve en çok üç anlamlı basamağa yuvarlama. Standartta uygulanamaz/uygunsuz olarak işaretlenen kombinasyonlar ValueError üretir.
- **Bağımsız karşılaştırma örnekleri:** ISO 5 / 0,5 µm = 3 520 parçacık/m³; ISO 7,5 / 0,5 µm = 1 110 000 parçacık/m³ (Ek B, B.5.2); ISO 7,5 / 0,4 µm = 1 770 000 parçacık/m³ (Ek E.2 Formül E.1, sayısal hesap); ISO 2,5 / 0,5 µm Tablo E.1'de uygulanamaz olduğundan hata.
- **Test:** `tests/test_temiz_oda.py::test_iso_limit`.
- **Sınır:** ISO Class 8.5 yalnızca in-operation durumunda uygulanabilir; fonksiyon bunu `durum="operasyon"` parametresiyle zorunlu kılar. Bu, sahadaki partikül ölçüm prosedürü, cihaz kalibrasyonu veya temiz oda uygunluk sertifikası değildir.

### `mekanik_hesap.temiz_oda.ornek_nokta`

- **Kaynak:** ISO 14644-1:2015, Ek A A.4.1 / Tablo A.1; 1 000 m² üzeri için Ek A A.4.3 / Formül A.1.
- **Uygulama:** 1 000 m²'ye kadar Tablo A.1'in eşik tablosu ve arada kalan alanlarda üst eşiğe yuvarlama; 1 000 m² üzeri (N_L=\lceil27A/1000\rceil).
- **Bağımsız karşılaştırma örnekleri:** 50 m² = 10 nokta; 100 m² = 16 nokta; 10,7 m² = 6 nokta; 1 000 m² = 27 nokta; 2 100 m² = 57 nokta (Ek A ve Ek B, B.6).
- **Test:** `tests/test_temiz_oda.py::test_nokta`.
- **Sınır:** Örnekleme noktası sayısı tek başına sınıflandırma/kalifikasyon değildir. Noktaların eşit alan bölümlerine yerleştirilmesi, kritik konumlar, numune hacmi ve kalibrasyon gibi Ek A hükümleri de gerekir.

**Bu iki yardımcı hesabın kaynak karşılaştırması tamamlanmıştır. 88 fonksiyonluk ana listedeki sayıma dahil değildir ve ana listenin doğrulama yüzdesini artırmaz.** Ulusal TS EN benimsemesi ve proje uygulama uygunluğu ayrıca teyit edilmelidir.

## 88 fonksiyonun tekil doğrulama kayıtları

### mekanik_hesap/asansor/asansor.py

**Güncel kaynak metaverisi ve kapsam (20.12.2026):**
- **Trafik hesabı:** ISO 8100-32:2020, Madde 7; tek liftin yukarı yönlü taşıma kapasitesi Formül (8), RTT Formül (12), duruş kaybı Formüller (14)–(16), olası durak ve ortalama dönüş katı Formüller (17)–(18). ISO kataloğu bu baskıyı 2025 incelemesinde teyit edilmiş güncel baskı olarak göstermektedir. [ISO katalog kaydı](https://www.iso.org/standard/73084.html) · [formüller için standart önizlemesi](https://previewnorm.com/iso/ISO%208100-32-2020%20PDF.pdf#page=24).
- **Kabin/kuyu boyutları:** ISO 8100-30:2019; ISO katalog kaydında 2025'te teyit edilmiştir. ISO 4190-1:2010 geri çekilmiş ve ISO 8100-30:2019 ile değiştirilmiştir. [ISO 8100-30:2019](https://www.iso.org/standard/73082.html) · [geri çekilmiş ISO 4190-1:2010](https://www.iso.org/standard/43194.html).
- **Asansör güvenliği:** ISO 8100-1:2026, Mart 2026'da yayımlanmış ve ISO 8100-1:2019'un yerini almıştır. Türkiye'de uygulanacak TS/EN/TS ISO ulusal kabulü, geçiş hükümleri ve proje tarihi ayrıca doğrulanmalıdır; uluslararası ISO baskısı otomatik olarak Türkiye'de yürürlükteki ulusal standardın yerine yazılamaz. [ISO 8100-1:2026](https://www.iso.org/standard/80553.html).
- **Kapsam uyarısı:** `tip_secimi()` bu 88 fonksiyonluk kayıt listesinin dışındaki yardımcı seçim fonksiyonudur. `_TIP` listesi yaygın nominal eşleştirmelerin sınırlı bir alt kümesidir; ISO standardının eksiksiz/zorunlu tip tablosu olduğu kanıtlanmamıştır. Üretici kataloğu, kabin kullanılabilir alanı ve ulusal mevzuat ayrıca kontrol edilmelidir.

#### `sefer_suresi`

- **Kod:** Mevcut. İmza: `def sefer_suresi( kat: int, kat_arasi_m: float, hiz_ms: float, kapi_sure_s: float = 10.0, durak_sayisi: Optional[Union[int, float]] = None, ) -> float:`
- **Regresyon testi:** `tests/test_asansor.py` içinde `sefer_suresi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kodun gerçek hesabı):** `RTT ≈ 2*R/v + S*t_kapi` [s]; `R = kat*kat_arasi_m` toplam modellenen yükselme [m], `S` durak sayısı, `v` [m/s], `t_kapi` [s]. Durak verilmezse `S=2*kat/3` kabul edilir.
- **Standartla karşılaştırma:** ISO 8100-32:2020 Madde 7 Formül (12) RTT'yi `2*H*t_v + (S+1)*t_s + 2*P_calc*t_p` olarak kurar. Buradaki kod; ortalama en yüksek dönüş katını, standart olası durak hesabını, tek kat uçuş süresini/duruş kayıplarını ve yolcu aktarım süresini içermez. Dolayısıyla mevcut yaklaşım ISO formülü değildir ve yalnızca kaba ön tahmin olabilir.
- **Bağımsız referans hesabı:** Yapılmadı; mevcut test kodun kendi basitleştirilmiş bağıntısını regresyon olarak kontrol eder.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `tasiyabilirlik`

- **Kod:** Mevcut. İmza: `def tasiyabilirlik( kabin_kisi: float, sefer_sure_s: float, doluluk: float = 0.7 ) -> float:`
- **Regresyon ve bağımsız referans testi:** `tests/test_asansor.py::TestAsansor.test_tasiyabilirlik` içinde ISO 8100-32:2020 Ek D.4 örneğinden türetilen sayısal karşılaştırma eklendi.
- **Formül ve birim:** Tek liftin beş dakikalık yukarı yönlü taşıma kapasitesi `C_h = 300*P_calc/RTT` [kişi/5 dk]. Kod `P_calc` değerini `kabin_kisi*doluluk` kabulüyle tahmin eder.
- **Kaynak:** ISO 8100-32:2020 Madde 7, Formül (8); Ek D.4'te RTT = 164,9 s ve `P_calc = 13,1` örneği bulunur. [ISO resmi katalog kaydı](https://www.iso.org/standard/73084.html) · [Ek D örneğinin yayımlandığı ulusal standart nüshası](https://www.imanor.gov.ma/wp-content/uploads/2021/05/10.8.150-ISO-8100-32.pdf#page=44).
- **Bağımsız sayısal karşılaştırma:** `300*13,1/164,9 = 23,8326` kişi/5 dk. Testte `kabin_kisi=15` ve `doluluk=13,1/15` verilerek kodun aynı `P_calc=13,1` için sonucu karşılaştırılır. Bu, taşıma kapasitesi bağıntısının matematiksel kontrolüdür; `doluluk=0,70` varsayımını standart değeri yapmaz.
- **Sınırlar:** Ortalama yolcu sayısının bina trafiğinden türetilmesi, RTT'nin doğru hesaplanması, karma trafik ve grup asansör simülasyonu bu fonksiyonun kapsamı dışındadır. 0,70 varsayılanı proje kabülüdür.
- **Sonuç:** Kodlanmış = evet; kapasite bağıntısının matematiksel kontrolü = evet; Türkiye'deki TS/EN ulusal benimseme ve proje standardı doğrulaması = açık; proje onayı = hayır.


### mekanik_hesap/basincli_hava/basincli_hava.py

**Kaynak ve kapsam (20.12.2026):** ISO 1217 kompresör hacimsel debi performans deneyini, ISO 8573 basınçlı hava saflık sınıflarını kapsar; bu standartlar tank hacmi bağıntısının doğrudan kaynağı değildir. `tank_hacmi` genel mühendislik bağıntısı CAGI Compressed Air & Gas Handbook, 7. baskı (2021), Bölüm 4, Şekil 4.27–4.28 ile karşılaştırılmıştır. Basınçlı kap tasarım standardı veya Türkiye'de geçerli ulusal mevzuat uygunluğu bu kayıt kapsamında teyit edilmemiştir. [CAGI Handbook, Chapter 4](https://www.cagi.org/assets/documents/pdfs/handbook/Chapter_4_handbook_Final2021.pdf#page=54).

#### `tank_hacmi`

- **Kod:** Mevcut. İmza: `def tank_hacmi( debi_m3min: float, dp_bar: float = 1.0, bos_sure_dk: float = 2.0, p_atm_bar: float = 1.0, ) -> float:`
- **Regresyon ve bağımsız referans testi:** `tests/test_basincli_hava.py::TestBasincliHava.test_tank_cagi_reference` CAGI el kitabındaki SI'ye çevrilmiş örneği karşılaştırır.
- **Formül ve birim:** `V = Q_free*t*P_atm/ΔP` [m³]; litre için ×1000. `Q_free` serbest hava tüketimi [m³/min], `t` [min], `P_atm` mutlak atmosfer basıncı [bar(a)], `ΔP=P1−P2` tankın izin verilen basınç farkı [bar].
- **Bağımsız referans:** CAGI örneği: 62 cfm, 15 s, 100→85 psig, `P_atm=14.5 psia`; sonuç yaklaşık 14.98 ft³ = 424.28 L. Test, girdileri SI'ye dönüştürerek aynı sonucu denetler.
- **Kabuller/geçerlilik:** İdeal gaz ve yaklaşık sabit sıcaklık; hesap aralığında kompresörün tanka hava beslemediği varsayılır. Kompresör eşzamanlı besliyorsa net serbest hava debisi (talep−besleme) kullanılmalıdır. `p_atm_bar=1.0` varsayılanı yaklaşık kabuldür; rakım/yerel atmosfer basıncı farklıysa gerçek mutlak değer girilmelidir. Basınçlı kap mekanik tasarımı, emniyet donanımı, çevrim sıklığı ve mevzuat uygunluğu kapsam dışıdır.
- **Bağımsız matematiksel sonuç:** Formülün bu örnek için kodla hesaplanan SI sonucu 424.28 L; matematiksel karşılaştırma = tamamlandı.
- **Standart/proje sonucu:** Doğrudan tank boyutlandırma standardı veya TSE ulusal baskı teyidi yapılmadı; standart doğrulama = hayır; proje onayı = hayır.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama (bağıntı örnek karşılaştırması) = evet; standart doğrulama = hayır; proje onayı = hayır.

#### `boru_capi`

- **Kod:** Mevcut; `debi_m3h` girişi 20 °C ve 1,01325 bar(a) serbest hava referans debisidir.
- **Regresyon ve bağımsız referans testi:** `tests/test_basincli_hava.py::TestBasincliHava.test_boru` ideal gaz bağıntısıyla sayısal karşılaştırma ve basınç etkisi testini içerir.
- **Formül ve birim:** Aynı sıcaklık varsayımında `Q_hat = Q_free*(P_ref/P_hat)` [m³/s]; `P_ref=1,01325 bar(a)`, `P_hat` hat mutlak basıncıdır. Dairesel boru için `d=sqrt(4*Q_hat/(π*v))` [m], çıktı mm'ye çevrilir.
- **Bağımsız kaynak:** İdeal gaz denkleminden `P₁V₁/T₁=P₂V₂/T₂`; aynı sıcaklıkta debi dönüşümü `Q₂=Q₁P₁/P₂` olur. Atlas Copco Compressed Air Manual, 9. baskı, Bölüm 1.2.6, FAD referans koşulunu 1 bar(a), 20 °C olarak tanımlar ve Normal/FAD farkını açıklar. Kodun kullandığı 1,01325 bar referansı modülün `basinc_kaybi` serbest hava referansı ile tutarlı olacak şekilde sabitlenmiştir. [Atlas Copco Compressed Air Manual, 9th ed.](https://www.atlascopco.com/content/dam/atlas-copco/compressor-technique/compressor-technique-service/documents/Compressed-Air-Manual-9th-edition.pdf#page=15).
- **Bağımsız sayısal karşılaştırma:** `Q_free=100 m³/h`, `P_hat=8 bar(a)`, `v=10 m/s` için `Q_hat=(100/3600)*(1,01325/8)=0,00351823 m³/s` ve `d=21,16494 mm`. Test sonucu bu bağımsız sayısal değere sabitlenmiştir.
- **Kabuller/geçerlilik:** Hat sıcaklığı da 20 °C varsayılır; sıcaklık farklıysa ideal gaz denklemindeki `T_hat/T_ref` çarpanı eklenmelidir. Bu yalnızca hızdan çap ön seçimidir; basınç kaybı, yerel elemanlar, akustik/boğulma, ticari iç çap ve ekipman gereklilikleri ayrıca denetlenir.
- **Sonuç:** Kodlanmış = evet; serbest hava dönüşümünün matematiksel kontrolü = evet; Türkiye'de uygulanacak standart ve proje doğrulaması = açık; proje onayı = hayır.

#### `basinc_kaybi`

- **Kod:** Mevcut. Giriş `debi_m3h`, 20 °C ve 1,01325 bar(a) referansındaki serbest hava debisidir; `katsayi` sabit Darcy sürtünme faktörüdür.
- **Formül ve birim:** `m_dot² = A²*(p1²−p2²)/(R*T*(f*L/D + 2*ln(p1/p2)))`; çıktı `Δp=p1−p2` [bar]. Basınçlar mutlak [Pa], `A` [m²], `L,D` [m], `R` [J/(kg·K)], `T` [K], `m_dot` [kg/s]. Denklemde `2 ln(p1/p2)` ivmelenme terimi bulunur; çıkış basıncı bu tam bağıntıdan altsonik dalda sayısal çözülür.
- **Kaynak:** `fluids` 1.3.1 `isothermal_gas` dokümantasyonu tam ideal-gaz bağıntısını açıkça verir ve temel kaynak olarak Rennels & Hudson, *Pipe Flow: A Practical and Comprehensive Guide* (Wiley, 2012) atfeder. [Denklem ve varsayımlar](https://fluids.readthedocs.io/fluids.compressible.html#fluids.compressible.isothermal_gas).
- **Bağımsız sayısal karşılaştırma:** `p1=8 bar(a)`, `p2=7,9 bar(a)`, `L=100 m`, `D=50 mm`, `f=0,02` için bağıntıdan bulunan serbest hava debisi `403,3402287718 m³/h` olur. `tests/test_basincli_hava.py::TestBasincliHava.test_kayip` aynı debiyle kod çıktısının `Δp=0,1 bar` olduğunu doğrular.
- **Sınırlar:** Sabit `f`, ideal gaz, sabit 20 °C, yatay/düz boru; yerel kayıplar, kot farkı, sıcaklık değişimi ve gerçek gaz Z faktörü hariç. Kritik/boğulmuş akışta fonksiyon hata verir. `f` gerçek pürüzlülük ve Reynolds sayısına göre ayrıca belirlenmelidir.
- **Sonuç:** Kodlanmış = evet; tam izotermal bağıntının sayısal örnek kontrolü = tamamlandı; standart doğrulama = hayır; proje onayı = hayır.

#### `kurutucu_secimi`

- **Kod:** Mevcut. İmza: `def kurutucu_secimi(debi_nm3h: float, artirim: float = 0.15) -> float:`
- **Regresyon testi:** `tests/test_basincli_hava.py` içinde `kurutucu_secimi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Kurutucu/filtre kapasitesi, Nm3/h. Kapasite = debi*(1+artirim). Ciy noktasi sinifi projeye gore secilir [STANDART-TEYIT: TS EN 13443, ISO 8573].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/ek/baca_cekis.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Baca cekisi ve yogusma kontrolu (KATALOG.md Ek, 2. hesap). Dayanak: TS 13384 (baca tasarimi; cekis ve kesit hesabi). Cekis: dp = p/R * (1/Tdis - 1/Tbaca) * g * H. Yogusma esikleri pratik kabul [STANDART-TEYIT: TS 13384, TS 7363]; uretici ve TS 13384 sartlari esastir.

#### `yogusma_kontrol`

- **Kod:** Mevcut. İmza: `def yogusma_kontrol( t_baca_c: Union[int, float], yakit: str = "dogalgaz" ) -> tuple[bool, str]:`
- **Regresyon testi:** `tests/test_ek_baca.py` içinde `yogusma_kontrol` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Yogusma riski -> (risk: bool, aciklama). Esikler yalnizca yaklasik tarama degeridir; gercek su/asit ciy noktasi, yakit bilesimi ve kazan/baca uretici verileriyle belirlenmelidir. [STANDART-TEYIT: TS 13384, TS 7363]: dogalgaz ~55 C, siviyakit ~130 C.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `baca_capi`

- **Kod:** Mevcut. İmza: `def baca_capi(debi_m3h: Union[int, float], hiz_ms: float = 4.0) -> float:`
- **Regresyon testi:** `tests/test_ek_baca.py` içinde `baca_capi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Baca ic capi, mm; bir ust 10 mm'ye yuvarlanir. Hiz kabulu pratik [STANDART-TEYIT: TS 13384, TS 7363]; TS 13384 basin kaybi sarti saglanmalidir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/ek/gurultu.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Gurultu ve NC karsilastirmasi (KATALOG.md Ek, 4. hesap). Fan ses gucu ampirik kestirimdir [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook]; uretici oktaiv bant verisi esastir. NC hedefleri pratik [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook].

#### `fan_guc_duzeyi`

- **Kod:** Mevcut. İmza: `def fan_guc_duzeyi(debi_m3h: Union[int, float], basinc_pa: Union[int, float]) -> float:`
- **Regresyon testi:** `tests/test_ek_gurultu.py` içinde `fan_guc_duzeyi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Fan ses guc duzeyi kestirimi, dBA. LwA = 10*log10(Q) + 20*log10(P) - 8 (Q: m3/h, P: Pa). Ampirik [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook]; ayni sinif fanlar icin kiyaslama.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `kanal_degerlendirme`

- **Kod:** Mevcut. İmza: `def kanal_degerlendirme(hiz_ms: Union[int, float]) -> tuple[str, str]:`
- **Regresyon testi:** `tests/test_ek_gurultu.py` içinde `kanal_degerlendirme` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Kanal hizina gore gurultu degerlendirmesi [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook]. -> (durum, aciklama). Sinir: 3 m/s sessiz, 5 m/s kabul.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `nc_karsilastir`

- **Kod:** Mevcut. İmza: `def nc_karsilastir( olculen_dba: Union[int, float], mahal: str = "ofis" ) -> tuple[int, bool, str]:`
- **Regresyon testi:** `tests/test_ek_gurultu.py` içinde `nc_karsilastir` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Olculen dBA'yi mahal NC hedefine karsilastir. Yaklasik cevrim NC ~ dBA - 7 [STANDART-TEYIT: TS ISO 3744, ASHRAE Handbook]. -> (hedef_NC, uygun: bool, aciklama).
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/ek/sismik_aski.py

**Modül kapsamı:** Dört public giriş: `tbdy_donanim_yuku`, `sismik_kuvvet`, `aski_tasarim_yuku`, `max_aski_mesafe`. Kaynak/dayanak ve işlevler aynı doğrulama seviyesinde değildir; aşağıda ayrılmıştır.

#### `tbdy_donanim_yuku`

- **Kod:** Mevcut. Sabit bağlantı ve askı tipi bağlantı ayrı ele alınır. İmza: `tbdy_donanim_yuku(agirlik_kg, baglanti_tipi, donanim_tipi, kat_ivmesi_ms2, sds, bina_onem)`.
- **Birincil kaynak:** AFAD, Türkiye Bina Deprem Yönetmeliği (TBDY 2018), Bölüm 6; [resmî PDF](https://www.afad.gov.tr/kurumlar/afad.gov.tr/2309/files/TBDY_2018.pdf). Kontrol edilen basılı sayfalar 103–107'dir.
- **Denklem 6.1 / Madde 6.2.1 (basılı s.104):** `F_ie = m_e · A_ie · B_e / R_e`. `m_e) donanımın çalışır durumdaki kütlesi; `A_ie) DD-2 altında donanımın döşemeye bağlandığı bölgeye etkiyen en büyük toplam ivme; `B_e) büyütme katsayısı ve `R_e) donanım davranış katsayısıdır. `B_e/R_e) mekanik/elektrik donanımları için Tablo 6.2'den seçilir. Denklem 6.1'in kendisinde `I) çarpanı yoktur; bina önem katsayısı Denklem 6.5 ve Madde 6.2.4'te kullanılır.
- **Denklem 6.5 / Madde 6.2.3 (basılı s.106):** Denklem 6.1 kuvveti `0.3 · m_e · I · S_DS · g) alt sınırından küçük alınamaz. Kodda `max(F_6.1, F_6.5)` seçimi yapılır.
- **Tablo 6.2 (basılı s.106):** Mekanik/elektrik donanım sınıflarının 20 adet `B_e/R_e) çifti resmî tabloyla karşılaştırıldı; `mekanik_hesap/veri/tbdy_tablo_6_2.json` içindeki 20/20 değer eşleşti. `tests/test_ek_sismik.py::test_tbdy_resmi_tablosundaki_20_katsayi_kaydi` karşılaştırmayı regresyon testiyle sabitler.
- **Madde 6.2.4 (basılı s.106):** İki dik yatay deprem doğrultusu ayrı yük durumlarıdır. Donanımın sabit ve servis yükleri ile `±0.3 · m_e · I · S_DS · g) düşey eşdeğer deprem yükü birlikte uygulanır. Kod, düşey yük büyüklüğünü döndürür; yük kombinasyonlarını veya yön işaretli yük durumlarını oluşturmaz.
- **Madde 6.2.5 (basılı s.106):** Zincir/kablo gibi askı tipi bağlantıda eşdeğer deprem yükleri yerine donanım ağırlığının `1.4) katı yatay ve düşey doğrultularda birlikte uygulanır. Kod her iki doğrultu için `1.4W) büyüklüğünü raporlar.
- **Madde 6.1.2 (basılı s.103) ve 6.3.1–6.3.2 (basılı s.107):** Bağlantı elemanları yükleri ve yerdeğiştirmeleri aktaracak kapasitede olmalı; farklı hareket edebilen bağlantı noktaları arasında göreli yerdeğiştirme etkileri hesaba katılmalıdır. Fonksiyon ankraj/bulon/dübel/kaynak kapasitesi, kesintisiz yük yolu, sürtünme katkısı, bağlantı detayları veya göreli yerdeğiştirme tahkiki yapmaz.
- **Girdiler ve kabuller:** `A_ie) yapısal analizden alınan m/s² girdisidir; kod bina modeli veya kat ivmesi hesabı yapmaz. `S_DS) ve `I) proje/bina parametreleridir. Donanım sınıfı Tablo 6.2'ye göre açıkça seçilmelidir. `donanim_tipi) veya `bina_onem) girilmezse kod artık varsayılanı (`diger_mekanik_elektrik), `I=1.0)) RuntimeWarning ile bildirir; bu varsayılanlar tasarımcı seçiminin yerine geçmez.
- **Test ve bağımsız kontrol:** `tests/test_ek_sismik.py::test_tbdy_sabit_baglanti` alt sınırın belirleyici olduğu durumu; `test_tbdy_eq_61_hesaplanan_yuk_alt_sinir_asar` Denklem 6.1'in belirleyici olduğu durumu; `test_tbdy_asili_baglanti` 1.4W durumunu denetler. 20 tablo çiftinin kaydı ayrıca karşılaştırılır.
- **Sonuç:** Denklem 6.1, Denklem 6.5, Tablo 6.2, Madde 6.2.4 ve 6.2.5'in bu fonksiyonda kullanılan bağıntı/değerleri resmî metinle karşılaştırıldı ve testlendi. **Bu, Bölüm 6'nın tamamının veya projenin TBDY'ye uygun olduğunun doğrulaması değildir.** 6.1.2 bağlantı tasarımı ve 6.3 yerdeğiştirme tahkiki kapsam dışıdır; `DOGRULAMA_DURUMU` açık kalır, proje onayı yoktur.

#### `sismik_kuvvet`

- **Kod:** Mevcut; eski sadeleştirilmiş arayüzdür.
- **Kod bağıntısı:** `W · S_DS · I / R_p). Bu ifade TBDY 2018 Denklem 6.1'in yerine geçmez; denklemde gerekli `A_ie), Tablo 6.2 `B_e/R_e) çifti ve Denklem 6.5 alt sınırı bu fonksiyonun imzasında/uygulamasında bulunmaz.
- **Sonuç:** Yalnızca kaba tarama/eğitim yaklaşımıdır; TBDY ile doğrulanmış tasarım kuvveti olarak kullanılmamalıdır.

#### `aski_tasarim_yuku`

- **Kod:** Mevcut; `(W, sismik_kuvvet(...), vektörel bileşke)) döndürür.
- **Sınır:** Bina analizinden `A_ie), ekipman sınıfına göre `B_e/R_e), TBDY alt sınırı ve bağlantı yön/yer değiştirme tahkikini yapmaz. Düşey yükü ağırlık, yatay yükü eski `sismik_kuvvet) yaklaşımından alır.
- **Sonuç:** Geometrik/aritmetik ön hesap; TBDY 2018 Bölüm 6 tasarımı değildir.

#### `max_aski_mesafe`

- **Kod:** Mevcut. DN anahtarına göre `mekanik_hesap/veri/aski_mesafe.json) tablosundan değer döndürür.
- **Kaynak:** Kod yorumu TS 498 ve Eurocode 8'e atıf yapar; ancak kullanılan her DN–mesafe değerini bağlayan güncel baskı/madde/tablo bu kontrolde bulunamadı. TBDY Tablo 6.2, bu DN askı aralığı tablosunun kaynağı değildir.
- **Test:** `tests/test_ek_sismik.py::test_mesafe) örnek ve sınır girdilerini denetler; kaynak değer doğrulaması değildir.
- **Sonuç:** Kodlanmış = evet; matematiksel lookup = evet; kaynak/tablo doğrulaması = açık; proje onayı = yok.

### mekanik_hesap/ek/yagmur_3d.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Yagmur suyu boru agi hesabi (KATALOG.md Ek, 6. hesap). Dayanak: TS EN 12056-3 (yagmur suyu drenaji). Q = A*i/3600 (L/s). Yagis siddeti MGM/yerel idareden secilir [STANDART-TEYIT: TS EN 12056-3]. Cap tablosu pratik [STANDART-TEYIT: TS EN 12056-3].

#### `yagmur_boru_capi`

- **Kod:** Mevcut. İmza: `def yagmur_boru_capi(debi_ls: Union[int, float]) -> float:`
- **Regresyon testi:** `tests/test_ek_yagmur.py` içinde `yagmur_boru_capi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Debiye gore yagmur boru capi, mm [STANDART-TEYIT: TS EN 12056-3].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### elektrik_hesap (guc.py, kablo.py, koruma.py)

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Elektrik tesisat arayuz hesaplari (KATALOG.md 14. baslik, 20 hesap). Dayanak: IEC 60364 (alcak gerilim tesisleri: 4-41 koruma, 4-43 asiri akim, 5-52 kablo, 5-54 topraklama), IEC 62305 (paratoner/YKS), TS EN 12464-1 (ic aydinlatma), EN 54-14 (yangin algilama tasarim), EN 1838 (acil aydinlatma), EN 50173 (data kablolama), IEC 60831 (kompanzasyon kondansatoru), IEC 61537 (kablo tasiyi sistemi). Tasima akimi tablolari, eszamanlilik katsayilari, aydinlatma duzey secimi ve pratik kabuller projeye aittir. Bu fonksiyonlarin cogu yalnizca tekil on hesap yapar; kisa devre dayanimi, acma suresi, selektivite, kablo koruma koordinasyonu, doseme/ortam duzeltmeleri ve topraklama olcumleri tam koruma tasarimi olarak kapsanmaz. Yetkin elektrik muhendisi ve guncel mevzuatla teyit edilmeden uygulamaya esas alinmamali; degeri bilinmeyen baslik [STANDART-TEYIT: TS HD 60364, IEC 60364] ile isaretlidir.

#### `gerilim_dusumu`

- **Kod:** Mevcut. Bakır iletken, tek faz veya dengeli üç faz gerilim düşümü yüzde olarak hesaplanır.
- **Kaynak ve baskı:** IEC 60364-5-52:2009 Ek G; gerilim düşümü formülü, normal servis sıcaklığında bakır özdirenci `ρ1=0,0225 Ω·mm²/m` (20 °C değerinin 1,25 katı) ve varsayılan reaktans `λ=0,08 mΩ/m`. Bu uluslararası baskının Türkiye'de yürürlükteki TS HD/TS IEC benimsemesi ayrıca kontrol edilmelidir. [IEC 60364-5-52:2009 metin özeti](https://standards.isodoc.my/iec/IEC%2060364-5-52-2009%20PDF.pdf#page=76) · [Schneider Electrical Installation Guide, G20](https://download.se.com/files?p_Doc_Ref=Elektrik_Kurulum_Kilavuzu_G_H&p_File_Name=Electrical+Installation+Guide+2018+G-H.pdf&p_enDocType=User+guide#page=21).
- **Formül ve birim:** `ΔU=b*I*L*(ρ1*cosφ/S + λ*sinφ)`; `b=2` tek faz, `b=√3` dengeli üç faz. `I` [A], `L` [m], `ρ1` [Ω·mm²/m], `S` [mm²], `λ` [Ω/m], çıktı `100*ΔU/U_n` [%].
- **Bağımsız sayısal karşılaştırma:** `I=20 A`, `L=50 m`, `S=2,5 mm²`, `U_n=400 V`, `cosφ=0,8`, `ρ1=0,0225`, `λ=0,00008 Ω/m` için `ΔU=12,553904 V`, yani `3,138476 %`. `tests/test_elektrik.py::TestElektrik.test_gerilim_dusumu` bu sonuçla bağımsız sabit beklenen değeri karşılaştırır ve reaktansın artışını kontrol eder.
- **Önceki davranışa etkisi:** 20 °C bakır özdirenci `0,0178` ve reaktanssız model aynı örneği yaklaşık `2,466440 %` veriyordu. Servis sıcaklığı düzeltmesi ve reaktans eklendiğinde sonuç yaklaşık %27,2 artar.
- **Sınırlar:** Bakır iletken, sabit akım, dengeli yük, tek hat uzunluğu ve sabit cosφ varsayılır. İletken sıcaklığı/yalıtım, kablo yerleşimi, harmonikler, dengesizlik, kalkış rejimi ve gerçek üretici R/X verileri projede ele alınmalıdır. Alüminyum kablo için bu fonksiyon kullanılmamalıdır.
- **Sonuç:** Kodlanmış = evet; formülün bağımsız sayısal kontrolü = tamamlandı; Türkiye'deki ulusal standardın güncel baskısı ve proje uygunluğu = açık; standart doğrulama = hayır; proje onayı = hayır.

#### `kablo_kesit`

- **Kod:** Mevcut. İmza: `def kablo_kesit(akim_a: float) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `kablo_kesit` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Kablo kesit tayini, mm2. Akimi karsilayan ilk standart kesit. Tasima akimi dizisi IEC 60364-5-52 esasli pratik [STANDART-TEYIT: TS HD 60364, IEC 60364]; duzeltme katsayilari projede teyit edilir. Bu sonuc tek basina kesin kablo secimi degildir; doseme yontemi, ortam sicakligi, gruplanma, yalitim, gerilim dusumu ve kisa devre termik dayanimi ayrica kontrol edilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `gerilim_dusumu`

- **Kod:** Mevcut. İmza: `def gerilim_dusumu( akim_a: float, uzunluk_m: float, kesit_mm2: float, gerilim_v: float = 400.0, faz: int = 3, cosfi: float = 0.8, ) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `gerilim_dusumu` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Gerilim dusumu, %. Tek faz: 2 rho L I cos/S; 3 faz: kok3 ... IEC 60364-5-52 ek G esasli pratik baginti [STANDART-TEYIT: TS HD 60364, IEC 60364]; reaktans dusumu ihmal edilmistir (aydinlatma/priz hatti pratigi). Sinir deger (%3 aydinlatma, %5 kuvvet) projede teyit edilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `sigorta_secimi`

- **Kod:** Mevcut. İmza: `def sigorta_secimi(yuk_akim_a: float, tasima_akim_a: Optional[float] = None) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `sigorta_secimi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Sigorta/salter secimi, A. Ib <= In sarti + standart dizi. IEC 60364-4-43 (Ib <= In <= Iz) esaslidir; Iz verilirse In <= Iz de saglanir, saglanmazsa ValueError verir. Trafolu salter acma egrisi (B/C/D) pano notunda secilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `kacak_akim`

- **Kod:** Mevcut. İmza: `def kacak_akim(kullanim: str = "priz") -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `kacak_akim` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Kacak akim rolesi kademesi, mA. IEC 60364-4-41 esasli pratik. priz/isitici devresi: 30; ana dagitim/yangin koruma: 300. Tip (AC/A/F/B) yuk tipine gore secilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `topraklama_cubugu`

- **Kod:** Mevcut. İmza: `def topraklama_cubugu( zemin_ohm_m: float, boy_m: float = 3.0, cap_mm: float = 16.0 ) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `topraklama_cubugu` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Tek topraklama cubugu direnci, ohm. R=rho/(2 pi L) ln(4L/d). IEC 60364-5-54 esasli klasik baginti; zemin ozdirenci olcumle teyit edilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `topraklama_elektrot`

- **Kod:** Mevcut. İmza: `def topraklama_elektrot(tek_direnc_ohm: float, hedef_ohm: float = 10.0) -> int:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `topraklama_elektrot` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Topraklama elektrot sayisi, adet. n=tavan(Rtek/Rhedef). Paralel verim katsayisi ihmal edilmistir (pratik onsecim); olcumle teyit edilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `paratoner_yaricap`

- **Kod:** Mevcut. İmza: `def paratoner_yaricap(yukseklik_m: float, kure_m: float = 45.0) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `paratoner_yaricap` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Paratoner (yuvarlanan kure) koruma yaricapi, m. Rp=kok(2Rh-h2). Kure yaricapi koruma sinifina gore secilir (or. 20/30/45/60 m); IEC 62305 esasli pratik [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `aydinlatma_armatur`

- **Kod:** Mevcut. İmza: `def aydinlatma_armatur( alan_m2: float, lux: float, lamba_lumen: float, kullanim: float = 0.6, bakim: float = 0.8, ) -> int:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `aydinlatma_armatur` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Aydinlatma armatur sayisi, adet. N=E A/(F UF MF). Aydinlik duzeyi TS EN 12464-1 tablosundan secilir (or. ofis 500 lx); kullanim/bakim katsayisi pratik [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `jenerator_gucu`

- **Kod:** Mevcut. İmza: `def jenerator_gucu( kurulu_kw: float, eszaman: float = 0.7, cosfi: float = 0.8, kalkis_payi: float = 1.25, ) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `jenerator_gucu` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Jenerator gucu, kVA. S=P esz k/cos. Eszamanlilik ve motor kalkis payi pratik kabul [STANDART-TEYIT: TS HD 60364, IEC 60364]; kritik yuk listesi projede teyit edilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `ups_secimi`
- **Bağımsız enerji dengesi kontrolü:** `P=10 000 W` (10 kVA girişte PF=1 kabulü), `t=15/60 h`, `V_{DC}=32×12=384 V`, `η=0,90`; `Ah=P*t/(V_DC*η)=7,233796 Ah`. `tests/test_elektrik.py::TestElektrik.test_ups` sabit referans değeriyle karşılaştırır. Bu, VA değerini W yerine almanın PF=1 varsayımına dayalı üst sınır tahmini olduğunu gösterir; gerçek yük PF'si ve UPS DC giriş karakteristiği ayrıca ele alınmalıdır.
- **Sınır:** Akü üreticisinin sabit güç deşarj tabloları, son gerilim, sıcaklık, yaşlanma, kapasite rezervi ve seri/paralel batarya düzeni olmadan bu değer gerçek akü seçimi değildir.

- **Kod:** Mevcut. İmza: `def ups_secimi( yuk_va: float, otonomi_dk: float = 15.0, verim: float = 0.9, aku_v: float = 12.0, hucre: float = 32.0, ) -> tuple[float, float]:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `ups_secimi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** UPS ve aku: (ups_kVA, aku_Ah). UPS bir ust %25 payla secilir; aku Ah=VA*(t/60)/(V*seri_aku_adedi*verim) yaklasimidir. VA degerinin W yerine kullanilmasi guvenli tarafta basit onsecimdir; yuk guc faktoru, DC gerilim araligi, deşarj karakteristigi, sicaklik, yaslanma ve rezerv paylari akü üreticisi verileriyle ayrıca kontrol edilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `trafo_gucu`

- **Kod:** Mevcut. İmza: `def trafo_gucu(kurulu_kva: float, talep: float = 0.7) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `trafo_gucu` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Trafo gucu, kVA. Ihtiyac=kurulu*talep; bir ust standart secilir. Talep katsayisi yuk etudune aittir [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `salter_ayari`

- **Kod:** Mevcut. İmza: `def salter_ayari(trafo_kva: float, gerilim_v: float = 400.0) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `salter_ayari` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Trafo AG ana salter akimi, A. In=tavan(S/(kok3 U)) standart dizi. IEC 60364-4-43 esasli pratik onsecim; ayarlanabilir acma egrisi selektivite etudunde teyit edilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `busbar_kesit`

- **Kod:** Mevcut. İmza: `def busbar_kesit(akim_a: float, yogunluk_a_mm2: float = 1.5) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `busbar_kesit` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Busbar kesiti, mm2. S=I/J. Bakir bara akim yogunlugu pratik kabul [STANDART-TEYIT: TS HD 60364, IEC 60364]; kisa devre dayanimi projede teyit edilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `bakir_agirlik`

- **Kod:** Mevcut. İmza: `def bakir_agirlik(kesit_mm2: float, uzunluk_m: float, damar: int = 3) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `bakir_agirlik` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Kablo bakir agirligi, kg. m=kesit L damar 8.96/1000. Kesif/metraj pratigidir [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `tava_doluluk`

- **Kod:** Mevcut. İmza: `def tava_doluluk( kablo_caplar_mm: list[float], tava_mm: float = 300.0, yukseklik_mm: float = 60.0, sinir: float = 0.4, ) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `tava_doluluk` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Kablo tavasi doluluk orani, %. Doluluk=kablo alani/tava alani. %40 sinir IEC 61537 esasli pratik kabul [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `dedektor_sayisi`

- **Kod:** Mevcut. İmza: `def dedektor_sayisi(alan_m2: float, tip: str = "duman") -> int:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `dedektor_sayisi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Yangin dedektor sayisi, adet. Duman: 60 m2, isinim: 30 m2 kapsama pratik kabul [STANDART-TEYIT: TS HD 60364, IEC 60364]; EN 54-14 yerlesim kurallarina gore teyit edilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `yangin_zon`

- **Kod:** Mevcut. İmza: `def yangin_zon(alan_m2: float, zon_max_m2: float = 2000.0) -> int:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `yangin_zon` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Yangin alarm zon sayisi, adet. Zon alani EN 54-14 esasli pratik (2000 m2) [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `acil_aydinlatma`

- **Kod:** Mevcut. İmza: `def acil_aydinlatma( alan_m2: float, lux: float = 1.0, armatur_lumen: float = 300.0, sure_h: float = 3.0 ) -> tuple[int, float]:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `acil_aydinlatma` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Acil aydinlatma: (armatur_adet, aku_sure_h). Aydinlik EN 1838 esasli pratik (kacis hatti 1 lx) [STANDART-TEYIT: TS HD 60364, IEC 60364]; sure sinifi (1/3 h) projede secilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `motor_yol_verme`

- **Kod:** Mevcut. İmza: `def motor_yol_verme( guc_kw: float, gerilim_v: float = 400.0, cosfi: float = 0.85, verim: float = 0.9, tip: str = "dogrudan", ) -> tuple[float, float]:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `motor_yol_verme` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Motor yol verme: (anma_A, kalkis_A). Kalkis katsayisi: dogrudan 7, yildiz-ucgen 2.5, soft-starter 3.5, surucu 1.5 pratik kabul [STANDART-TEYIT: TS HD 60364, IEC 60364]; IEC 60947-4-1 kontaktor secimi projede teyit edilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `es_potansiyel`

- **Kod:** Mevcut. İmza: `def es_potansiyel(ana_kesit_mm2: float) -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `es_potansiyel` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Es potansiyel baglanti kesiti, mm2. S/2, en az 6 mm2. IEC 60364-5-54 esasli pratik; ana topraklama barasi projede teyit edilir [STANDART-TEYIT: TS HD 60364, IEC 60364].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `data_limit`

- **Kod:** Mevcut. İmza: `def data_limit(protokol: str = "ethernet") -> float:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `data_limit` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Data hatti uzunluk siniri, m. EN 50173 esasli pratik tablo [STANDART-TEYIT: TS HD 60364, IEC 60364]; kablo sinifi projede teyit edilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `pano_isi`

- **Kod:** Mevcut. İmza: `def pano_isi( kayip_w: float, debi_m3h: Optional[float] = None, dt_k: float = 10.0 ) -> tuple[float, float]:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `pano_isi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Pano isi yuku ve fan: (kW, gerekli_debi_m3h). Q=P/(rho cp dT)*3600; rho=1.2, cp=1.005. dT pratik kabul [STANDART-TEYIT: TS HD 60364, IEC 60364]; filtre/klima secimi pano projesine aittir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `talep_guc`

- **Kod:** Mevcut. İmza: `def talep_guc( kalemler_kw: Union[float, list[float]], eszaman: float = 0.7 ) -> tuple[float, float]:`
- **Regresyon testi:** `tests/test_elektrik.py` içinde `talep_guc` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Talep guc, kW. Talep=kurulu*eszaman. Eszamanlilik katsayisi yuk tipine gore secilir, pratik kabul [STANDART-TEYIT: TS HD 60364, IEC 60364]; dagitim sirketi sarti projede teyit edilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/gaz/__init__.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Dogalgaz hesap motoru: TTT, HBK-hiz, isil genlesme, konsol, basin kaybi, boru capi, sayac, baca ve havalandirma menfezi, alarm/selenoid zonu (KATALOG.md 8. baslik). Dayanak: TS 7363 (ic tesisat), TS 13384 (baca). Basin kaybi Darcy-Weisbach ile gaz yogunlugu uzerinden bulunur (fizik tabanli; colebrook modulu kullanilir). TTT/HBK-hiz/isil-genlesme/konsol formulleri kaynak modulden alinmistir.

#### `konsol_guvenli_mi`

- **Kod:** Mevcut. İmza: `def konsol_guvenli_mi(F: Union[int, float], Pmax: Union[int, float]) -> bool:`
- **Regresyon testi:** `tests/test_gaz.py` içinde `konsol_guvenli_mi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Tasiyici yuk guvenlik kontrolu.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `basinc_kaybi`

- **Kod:** Mevcut. İmza: `def basinc_kaybi( uzunluk_m: Union[int, float], debi_m3h: Union[int, float], cap_mm: Union[int, float], basinc_mbar: Union[int, float], puruzluluk_mm: Union[int, float] = 0.05, zeta: Union[int, float] = 2.0, ) -> float:`
- **Regresyon testi:** `tests/test_gaz.py` içinde `basinc_kaybi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Boru basin kaybi, mbar. Darcy-Weisbach + colebrook surtunmesi. Kademe (21/50/300 mbar) yogunluk uzerinden dikkate alinir. Puruzluluk ve yerel kayip katsayisi pratik [STANDART-TEYIT: TS 7363, TS 13384].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `boru_capi`

- **Kod:** Mevcut. İmza: `def boru_capi( debi_m3h: Union[int, float], basinc_mbar: Union[int, float], hiz_sinir_ms: float = 6.0, ) -> float:`
- **Regresyon testi:** `tests/test_gaz.py` içinde `boru_capi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** HBK boru capi, mm; bir ust standart capa yuvarlanir. V = 378*Q/(P*D2) bagintisindan hiz sinirini saglayan cap. Hiz siniri TS 7363 esasli pratik [STANDART-TEYIT: TS 7363, TS 13384].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Açık referans koşulu uyuşmazlığı:** Kodda ve `hbk_hiz()` fonksiyonunda `378*Q/(P_abs*D²)` kullanılır. Çinigaz'ın bulunan 2019 şartname nüshası bu katsayıyı `Q=1,013 bar ve 15 °C` ile tanımlarken, Samgaz'ın bulunan iç tesisat şartnamesinde `353,677*Q/(D²*P₂)` verilir. Debi referans sıcaklığı ve boru içi gerçek gaz sıcaklığı açıkça eşlenmeden bu sabitler birbirinin yerine kullanılamaz. Bu fark yerel dağıtım şirketinin güncel şartnamesi/ölçüm bazında teyit edilmelidir. [Çinigaz şartnamesi](https://www.etimaden.gov.tr/storage/tenders/2019/07/uULqM4lCZEsBYfM1xDYDMoDkjiyy8KdTTwyprcCS.pdf#page=10) · [Samgaz iç tesisat şartnamesi](https://samgaz.com.tr/Dosya/ae8fd78c-c8d5-4175-9dad-4b02e938b49b.pdf#page=192).
- **Test bağımsızlığı:** Mevcut `test_boru_capi` seçilen çapı aynı `hbk_hiz()` bağıntısıyla kontrol eder; bu, katsayının fiziksel/referans koşulu doğrulaması değildir. Ayrı bir standart örneği veya ideal-gaz kütle/hacim dönüşümüyle bağımsız test henüz yoktur.
- **Karar:** 378 katsayısı mevcut kaynak belirsizliği nedeniyle bu turda değiştirilmedi; fonksiyon matematiksel/standart doğrulama sayısına dahil edilmedi.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `havalandirma_menfezi`

- **Kod:** Mevcut. İmza: `def havalandirma_menfezi( guc_kw: Union[int, float], katsayi_cm2_kw: float = 3.0 ) -> float:`
- **Regresyon testi:** `tests/test_gaz.py` içinde `havalandirma_menfezi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Havalandirma menfez alani, cm2. A = P*k. Katsayi TS 7363 esasli pratik kabul [STANDART-TEYIT: TS 7363, TS 13384]; alt/ust menfez dagilimi ve yerlesim sarti dagitim sirketi onayina tabidir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `baca_kesiti`

- **Kod:** Mevcut. İmza: `def baca_kesiti(guc_kw: Union[int, float], katsayi_cm2_kw: float = 0.5) -> float:`
- **Regresyon testi:** `tests/test_gaz.py` içinde `baca_kesiti` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Baca kesit alani, cm2. A = P*k (TS 13384 esasli pratik). Katsayi ve cekis sarti proje/baca raporuna gore teyit edilir [STANDART-TEYIT: TS 7363, TS 13384].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `alarm_zonu`

- **Kod:** Mevcut. İmza: `def alarm_zonu(cihaz_adet: int, zon_kapasite: int = 4) -> int:`
- **Regresyon testi:** `tests/test_gaz.py` içinde `alarm_zonu` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Gaz alarm/selenoid vana zon sayisi. Pratik zon kapasitesi [STANDART-TEYIT: TS 7363, TS 13384]; yerlesim ve vana tipi projeye aittir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/gunes/gunes.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Gunes enerjisi hesaplari (KATALOG.md 5. baslik, 5 hesap). Dayanak: TS EN 12975 (gunes kolektorleri), TS EN 12976 (fabrika yapimi sistemler), TS EN 12977 (ozel sistemler). Isinim ve verim kabulleri yoresel katalog/olcum ile netlestirilir [STANDART-TEYIT: TS EN 12975, TS EN 15316-4-3].

#### `gunes_boyler`

- **Kod:** Mevcut. İmza: `def gunes_boyler(gunluk_l: float, gunes_karsilama: float = 0.6) -> float:`
- **Regresyon testi:** `tests/test_gunes.py` içinde `gunes_boyler` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Gunes destekli boyler hacmi, L. Gunluk tuketimin karsilama oranina gore pratik secim [STANDART-TEYIT: TS EN 12975, TS EN 15316-4-3].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `solar_pompa`

- **Kod:** Mevcut. İmza: `def solar_pompa(alan_m2: float, ozgul_debi_l_h_m2: float = 30.0) -> float:`
- **Regresyon testi:** `tests/test_gunes.py` içinde `solar_pompa` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Solar cevre pompa debisi, L/h. V_dot = A*q_ozgul. Katalog araligi pratik [STANDART-TEYIT: TS EN 12975, TS EN 15316-4-3].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `solar_genlesme`

- **Kod:** Mevcut. İmza: `def solar_genlesme( sistem_hacmi_l: float, t_soguk: float = 10.0, t_sicak: float = 90.0, p_min_bar: float = 1.5, p_maks_bar: float = 3.0, antifriz_katsayi: float = 1.3, ) -> float:`
- **Regresyon testi:** `tests/test_gunes.py` içinde `solar_genlesme` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Solar genlesme kabi nominal hacmi, L. Su genlesmesi ve antifriz katsayisiyla pratik [STANDART-TEYIT: TS EN 12975, TS EN 15316-4-3].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/hvac/havalandirma.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** EN 16798-1:2019, EN 16798-3:2017, ASHRAE 62.1, VDI 2052 ve EN 12101-13:2022. EN 13779 geri çekilmiş aday standarttır; ulusal TS EN benimsemesi ve madde teyidi yapılmadı. Duman tahliyesi ve merdiven basinc landirmasi fonksiyonlari yalnizca basit debi tahminleridir. Duman tabakasi, yangin senaryosu, kapi acilma kuvveti, sizinti alanlari, basinc kademesi, fan/enerji yedekliligi ve kontrol senaryolari hesaplanmaz; EN 12101 tasarimi yerine kullanilamaz.

#### `taze_hava`

- **Kod:** Mevcut. İmza: `def taze_hava(kisi: Union[int, float], qp_m3h: float = 30.0) -> float:`
- **Regresyon testi:** `tests/test_hvac_havalandirma.py` içinde `taze_hava` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Taze hava debisi, m3/h. V = n*qp. TS EN 13779 / ASHRAE 62.1. qp varsayilani pratiktir [STANDART-TEYIT: TS EN 13779, ASHRAE 62.1]; mahale gore secilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `duman_zonu`

- **Kod:** Mevcut. İmza: `def duman_zonu( alan_m2: Union[int, float], yukseklik_m: Union[int, float], ach: float = 6.0 ) -> float:`
- **Regresyon testi:** `tests/test_hvac_havalandirma.py` içinde `duman_zonu` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Kaba egzoz debisi tahmini, m3/h; yangin/duman muhendisligi tasarimi degildir. ACH kabulu duman tabakasi ve yangin senaryosu hesabini temsil etmez.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `otopark_debi`

- **Kod:** Mevcut. İmza: `def otopark_debi(arac_sayisi: Union[int, float], q_arac_m3h: float = 300.0) -> float:`
- **Regresyon testi:** `tests/test_hvac_havalandirma.py` içinde `otopark_debi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Otopark havalandirma debisi, m3/h. Pratik birim debi [STANDART-TEYIT: TS EN 13779, ASHRAE 62.1].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `siginak_debi`

- **Kod:** Mevcut. İmza: `def siginak_debi(kisi: Union[int, float], qp_m3h: float = 10.0) -> float:`
- **Regresyon testi:** `tests/test_hvac_havalandirma.py` içinde `siginak_debi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Standart durumu:** Varsayılan 10 m³/(h·kişi) değeri EN 16798 veya ASHRAE 62.1'den türetilmiş değildir; ilgili ulusal sığınak mevzuatı/proje şartı ayrıca araştırılmalıdır.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Siginak havalandirma debisi, m3/h. Pratik birim debi [STANDART-TEYIT: TS EN 13779, ASHRAE 62.1].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `merdiven_basinc`

- **Kod:** Mevcut. İmza: `def merdiven_basinc( kapi_adet: Union[int, float], kapi_alan_m2: float = 2.0, hiz_ms: float = 1.0 ) -> float:`
- **Regresyon testi:** `tests/test_hvac_havalandirma.py` içinde `merdiven_basinc` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Standart durumu:** EN 12101-13:2022 basınç farkı sistemi tasarım/hesap kaynağı, EN 12101-6:2022 kit/bileşen kaynağı olarak adaydır; bu fonksiyon yalnızca açık kapı akışını hesaplar, standart uyumunu kanıtlamaz.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Merdiven basinclandirma debisi, m3/h. V = n*A*v. EN 12101 ailesi. Hiz ve kapi kabulleri pratiktir [STANDART-TEYIT: TS EN 13779, ASHRAE 62.1]. Bu yalnizca net acikliktan gecen kaba debidir; basinclandirma sisteminin sizinti, kapi kuvveti, basinc farki, fan ve kontrol tasarimini yapmaz.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `tuvalet_egzoz`

- **Kod:** Mevcut. İmza: `def tuvalet_egzoz( klozet: int = 1, pisuvar: int = 0, q_klozet: float = 90.0, q_pisuvar: float = 50.0 ) -> float:`
- **Regresyon testi:** `tests/test_hvac_havalandirma.py` içinde `tuvalet_egzoz` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Tuvalet/banyo egzoz debisi, m3/h. Pratik birim debi [STANDART-TEYIT: TS EN 13779, ASHRAE 62.1].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/hvac/iklimlendirme.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Iklimlendirme hesaplari (KATALOG.md 2. baslik, 12 hesap). Dayanak: ASHRAE Handbook Fundamentals (sogutma yuku bilesen toplami), TS EN 13779 (hava debileri). Katalog karsilastirmalari ve dagitim katsayilari pratik/ampiriktir, [STANDART-TEYIT: TS EN 13779, ASHRAE Handbook] ile isaretlidir.

#### `fancoil_secimi`

- **Kod:** Mevcut. İmza: `def fancoil_secimi( q_oda_w: Union[int, float], katalog_w: list[Union[int, float]], emniyet: float = 1.1 ) -> float:`
- **Regresyon testi:** `tests/test_hvac_iklimlendirme.py` içinde `fancoil_secimi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Fancoil secimi: yuku karsilayan ilk katalog cihazi, W. [STANDART-TEYIT: TS EN 13779, ASHRAE Handbook]: uretici katalog eslestirmesi pratiktir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `kondens_drenaj`

- **Kod:** Mevcut. İmza: `def kondens_drenaj(q_kw: Union[int, float]) -> int:`
- **Regresyon testi:** `tests/test_hvac_iklimlendirme.py` içinde `kondens_drenaj` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Kondens drenaj capi, mm. Pratik tablo [STANDART-TEYIT: TS EN 13779, ASHRAE Handbook].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `menfez_adet`

- **Kod:** Mevcut. İmza: `def menfez_adet(debi_m3h: Union[int, float], menfez_m3h: Union[int, float]) -> int:`
- **Regresyon testi:** `tests/test_hvac_iklimlendirme.py` içinde `menfez_adet` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Menfez/difuzor adedi. Pratik katalog eslestirme [STANDART-TEYIT: TS EN 13779, ASHRAE Handbook].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/hvac/isitma.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Isitma hesaplari (KATALOG.md 1. baslik, 14 hesap). Dayanak: TS EN 12831 (isitma yuku), TS 825 (yalitim), TS 2164 (kalorifer tesisati esaslari), TS EN 1264 (yerden isitma), TS EN 12828 (kapali isitma sistemleri). Pratik/ampirik bagintilar ayrica isaretlidir; katsayisi bilinmeyen basliga [STANDART-TEYIT: TS EN 12831, TS 2164] yazilir, standart uydurulmaz.

#### `baca_cekisi`

- **Kod:** Mevcut. İmza: `def baca_cekisi( yukseklik_m: Union[int, float], t_dis_c: Union[int, float], t_baca_c: Union[int, float], ) -> float:`
- **Regresyon testi:** `tests/test_hvac_isitma.py` içinde `baca_cekisi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Baca cekisi (tabii cekis), Pa. Fizik: dP = H*g*(rho_dis-rho_baca). [STANDART-TEYIT: TS EN 12831, TS 2164]: baca kesit tayini pratik katsayilari icin.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `uc_yollu_kvs`

- **Kod:** Mevcut. İmza: `def uc_yollu_kvs( debi_m3h: Union[int, float], dp_vana_bar: Union[int, float], dp_diger_bar: Union[int, float] | None = None, otorite_min: float = 0.25, ) -> tuple[float, bool]:`
- **Regresyon testi:** `tests/test_hvac_isitma.py` içinde `uc_yollu_kvs` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Uc yollu vana Kvs ve otorite kontrolu. dp_vana_bar vana uzerindeki basinc kaybi, dp_diger_bar devrenin kalanindaki basinc kaybidir. Otorite = dp_vana/(dp_vana+dp_diger). Devre kaybi verilmezse gercek otorite hesaplanamayacagindan ValueError. Donus: (Kvs, otorite_esigi_saglandi).
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Kaynak:** IEC 60534-1:2023, Madde 3.3.6.1: su için Kv, 1 bar statik basınç kaybındaki m³/h debisidir; gerçek basınç farkı için `Kv=Q*sqrt(1 bar/Δp)` (SG≈1). [IEC 60534-1:2023 preview](https://cdn.standards.iteh.ai/sist-preview/21845/21743842f00d430f9d16513ab3301d37/IEC-60534-1-2023.pdf#page=13).
- **Otorite tanımı:** `a=Δp_vana/(Δp_vana+Δp_kalan)`; Siemens kontrol vanası teknik notunda toplam kontrollü kol basınç kaybına oran olarak tanımlanır. [Siemens Valve Authority](https://sid.siemens.com/api/khub/documents/m3P5wV~P6hce6~UZfNsRmQ/content#page=6).
- **Bağımsız sayısal karşılaştırma:** `Q=2 m³/h`, `Δp_vana=0,1 bar` için `Kv=2/sqrt(0,1)=6,324555`; `Δp_kalan=0,2 bar` için otorite `0,1/(0,1+0,2)=0,333333`. Test `tests/test_hvac_isitma.py::test_balans_kv` ve `::test_uc_yollu` sabit değerlerle karşılaştırır.
- **Sınırlar:** SG≈1 (su), türbülanslı akış ve aynı kontrol edilen tek akış yolu varsayımı; glikol/başka akışkan için yoğunluk düzeltmesi, üç yollu vananın her port için üretici Kv eğrisi ve sistem hidronik kontrolü ayrıca gerekir.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/medikal/__init__.py

**Modül kapsamı ve kaynak durumu:** Altı herkese açık fonksiyon bulunur. Kod docstring'lerinde önceki HTM 02-01 atfı baskı yılı belirtilmeden kullanılmıştı. NHS England, HTM 02-01'in yenilenmiş Part A (tasarım, kurulum, validasyon ve doğrulama) ve Part B (işletme yönetimi) bölümlerini 19.08.2026'da yayımlamıştır. Bu, İngiltere sağlık tesisleri için kılavuzdur; Türkiye'de TSE/TS EN kabulü veya mevzuat dayanağı yerine geçmez. ISO 7396-1:2016 (3. baskı) ve Amd 1:2017 yayımlıdır; ISO 7396-1'in 4. baskısı 21.12.2026 itibarıyla 60.00 "under publication" aşamasındadır, beklenen yayım tarihi 2027-01'dir. Bu nedenle 4. baskı henüz yayımlanmış yürürlükteki metin olarak kullanılmamıştır.

**Modülün sonuç sınırı:** Fonksiyonlar terminal debi tahmini, basit tüp hacim yaklaşımı, ideal süreklilik bağıntısı ve sayısal zon adet tahmini sağlar. Kaynak istasyonu kapasite/yedeklilik tasarımı, gaz saflığı, tedarik güvenliği, hat basınç kaybı, boru şebekesi, alarm ve izleme, kaynak değişimi, terminal basıncı, validasyon/test/devreye alma veya hastane tesisatı onayı sağlamaz.

| Fonksiyon | Kodda uygulanan denklem | Matematiksel inceleme | Açık tasarım / standart girdileri |
|---|---|---|---|
| `oksijen_debi` | `Q = Σ(q_i × n_i) × f`, L/dk | Toplama ve boyutsuz eşzamanlılık katsayısı çarpımı aritmetik olarak tutarlı. | Birim terminal debileri, klinik alan/terminal envanteri ve `f=0,3` proje/standart tablosundan gelmeli; varsayılan katsayı teyit edilmedi. |
| `manifold_ihtiyaci` | `V_toplam = q_günlük × t_otonomi`; `V_tüp ≈ V_su × p_dolum / 1 bar`; `N = ceil(V_toplam/V_tüp)` | İdeal gaz, sabit sıcaklık ve yaklaşık 1 bar referans kabulü altındaki kaba hacim aritmetiği tutarlı. | 7 gün, 50 L, 200 bar varsayımları; basıncın mutlak/gösterge tanımı, artık kullanılabilir basınç, sıcaklık, sıkıştırılabilirlik (`Z`), tüp/banka yedekliliği ve talep senaryosu teyit edilmedi. |
| `vakum_kapasitesi` | `Q_vakum = N_priz × q_birim × f`, L/dk | Verilen priz debileri ve katsayı için doğrusal çarpım tutarlı. | 40 L/dk/priz ve `f=0,3` klinik/HTM talep senaryosu ve kaynak kapasitesiyle teyit edilmedi; sızıntı, yedeklilik ve basınç seviyesi yok. |
| `medikal_hava_debisi` | `Q_hava = N_priz × q_birim × f`, L/dk | Verilen priz debileri ve katsayı için doğrusal çarpım tutarlı. | 50 L/dk/priz, `f=0,3` ve ayrıca bahsedilen %10-20 kompresör rezervi kaynak hükümleri/proje talebiyle teyit edilmedi; kompresör ve kurutucu seçimi yapılmıyor. |
| `medikal_boru_capi` | `d = √(4Q/(πv))`, mm | Süreklilik denkleminden teorik çap; `Q` gerçek hat koşullarındaki hacimsel debi ise boyutsal olarak tutarlı. | 8 m/s varsayılanı doğrulanmış limit değildir. Debinin referans koşulu/hat basıncı-sıcaklığı ve gaz türüyle gerçek debiye dönüşümü, basınç kaybı, fittings, boru pürüzlülüğü, nominal çap ve terminal basıncı yok. |
| `zon_vana` | `N_zon = ceil(N_priz / N_azami)` | Sabit azami adet kabulüyle tamsayı paketleme hesabı doğru. | Varsayılan 20 priz/zon bir tasarım sınırı olarak teyit edilmedi. Bölüm/mahal zonlaması, alan vanası ve alarm paneli yerleşimi, klinik risk ve ulusal hükümler yok. |

#### `oksijen_debi`

- **Kod:** Mevcut. İmza: `def oksijen_debi(kalemler, eszamanlilik=0.3)`.
- **Elle türetilmiş örnek:** `(10 L/dk × 2 + 20 L/dk × 1) × 0,3 = 12 L/dk`. Test: `tests/test_matematik_referans.py::test_medikal_debiler`.
- **Sonuç:** Formülün verilen girdiler için aritmetik uygulaması tutarlı; 10/20 L/dk birim değerleri ve %30 katsayı normatif değer olarak doğrulanmadı.

#### `manifold_ihtiyaci`

- **Kod:** Mevcut. İmza: `def manifold_ihtiyaci(gunluk_m3, otonomi_gun=7.0, tup_su_hacmi_l=50.0, dolum_bar=200.0)`.
- **Elle türetilmiş örnek:** `10 m³/gün × 7 gün = 70 m³`; yaklaşık bir tüp kullanılabilir gazı `50 L × 200 bar / 1 bar = 10 m³`; `ceil(70/10)=7 tüp`.
- **Kritik sınır:** Bu hesap, 200 bar değerini 1 bar referansına göre basit ideal gaz oranı gibi ele alır. Tüp basıncı gösterge basıncıysa mutlak basınca çevrilmesi; kullanılabilir son basınç, sıcaklık ve gerçek gaz sıkıştırılabilirliği dikkate alınması gerekir. Yedi günlük otonomi, 50 L tüp ve 200 bar dolum, standart zorunluluğu olarak doğrulanmamıştır.

#### `vakum_kapasitesi`

- **Kod:** Mevcut. İmza: `def vakum_kapasitesi(priz_adet, birim_l_dk=40.0, eszaman=0.3)`.
- **Elle türetilmiş örnek:** `10 × 40 × 0,3 = 120 L/dk`.
- **Sonuç:** Verilen varsayımlar için aritmetik tutarlı; terminal çekişi, simultane kullanım, vakum seviyesi, sızıntı ve pompa yedekliliği standartla teyit edilmedi.

#### `medikal_hava_debisi`

- **Kod:** Mevcut. İmza: `def medikal_hava_debisi(priz_adet, birim_l_dk=50.0, eszaman=0.3)`.
- **Elle türetilmiş örnek:** `10 × 50 × 0,3 = 150 L/dk`.
- **Sonuç:** Verilen varsayımlar için aritmetik tutarlı; priz debisi, simultane kullanım ve %10-20 rezerv bir standart/proje girdisi olarak teyit edilmedi.

#### `medikal_boru_capi`

- **Kod:** Mevcut. İmza: `def medikal_boru_capi(debi_l_dk, hiz_ms=8.0)`.
- **Elle türetilmiş örnek:** `60 L/dk = 0,001 m³/s`; `d=√(4×0,001/(π×8))=0,0126157 m=12,6157 mm`.
- **Sonuç:** Gerçek hat koşullarındaki debi ve seçilen hız için teorik iç çap matematiksel olarak tutarlı. Standart nominal çap, boru sürtünmesi, fittings ve basınç düşümü hesabı değildir; 8 m/s kabulü doğrulanmadı.

#### `zon_vana`

- **Kod:** Mevcut. İmza: `def zon_vana(priz_adet, zon_max_priz=20)`.
- **Elle türetilmiş örnek:** `ceil(45/20)=3 zon`.
- **Sonuç:** Sabit adet eşiğine göre sayım doğru; 20 priz/zon eşiği ve gerçek alan vanası/alan alarmı yerleşimi standart ve proje verileriyle teyit edilmedi.

**Bağımsızlık ve doğrulama sonucu:** Altı fonksiyonun yukarıdaki örnekleri elle yeniden türetilmiş aritmetik kontrollerdir; yayımlı standarttan alınmış normatif sayısal örnek değildir. Modül için yayımlı standart örneğiyle bağımsız sayısal karşılaştırma **0/6**, madde/baskı bazında standart doğrulaması **0/6**, Türkiye'deki TS/TS EN benimseme teyidi **yok**, proje onayı **yok** olarak kalır. Modül işareti `DOGRULAMA_DURUMU = "dogrulanmamis"` korunur.

**Başlıca kaynaklar:**
- NHS England, *HTM 02-01: Medical gas pipeline systems*, Part A (Design, installation, validation and verification) ve Part B (Operational management), 19.08.2026. [Resmî yayın kaydı](https://www.england.nhs.uk/publication/health-technical-memorandum-02-01-medical-gas-pipeline-systems/)
- ISO 7396-1:2016, 3. baskı, [yayıncı kaydı](https://www.iso.org/standard/60061.html); Amd 1:2017, [yayıncı kaydı](https://www.iso.org/standard/72456.html).
- ISO 7396-1, 4. baskı, beklenen yayın 2027-01; 21.12.2026 itibarıyla aşama 60.00 "under publication". [Yaşam döngüsü kaydı](https://www.iso.org/standard/87169.html).

### mekanik_hesap/su/havuz.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Havuz tesisati hesaplari (KATALOG.md 6. baslik, 4 hesap). Dayanak: TS EN 15288 (yuzme havuzlari guvenlik), TS EN 13451 (havuz donanimi). Devir suresi, filtrasyon hizi ve isitma kabulleri tip secimidir [STANDART-TEYIT: DIN 19643, TS 11899]; isletme sartnamesi ile netlestirilir.

#### `devir_debisi`

- **Kod:** Mevcut. İmza: `def devir_debisi(hacim_m3: float, devir_saat: float = 6.0) -> float:`
- **Regresyon testi:** `tests/test_su_havuz.py` içinde `devir_debisi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Havuz devir debisi, m3/h. Q = V/T. Devir suresi tip secimidir [STANDART-TEYIT: DIN 19643, TS 11899] (ozel/kamu havuzu farkli).
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `filtre_pompa`

- **Kod:** Mevcut. İmza: `def filtre_pompa( debir_m3h: float, filtrasyon_hizi: float = 30.0 ) -> tuple[float, float]:`
- **Regresyon testi:** `tests/test_su_havuz.py` içinde `filtre_pompa` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Filtre alani (m2) ve pompa debisi (m3/h) onerisi. A = Q/v_f. Filtrasyon hizi kum filtre pratigi [STANDART-TEYIT: DIN 19643, TS 11899]; katalog ile dogrulanir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `kapali_havuz_havalandirma`

- **Kod:** Mevcut. İmza: `def kapali_havuz_havalandirma( havuz_alani_m2: float, q_birim_m3h_m2: float = 10.0 ) -> float:`
- **Regresyon testi:** `tests/test_su_havuz.py` içinde `kapali_havuz_havalandirma` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Kapali havuz havalandirma/nem alma debisi, m3/h. Pratik birim debi ile on secim [STANDART-TEYIT: DIN 19643, TS 11899]; nem yuku buharlasma hesabiyla netlestirilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/su/sihhi.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Sihhi tesisat hesaplari (KATALOG.md 4. baslik, 13 hesap). Dayanak: TS EN 806 (bina ici temiz su tesisati), DIN 1988 (boru capi tayini ve hiz sinirlari), TS EN 12056 (pis su ve yagmur suyu drenaji). Mahal tuketim ve cihaz birim debi katalog degerleri projeye gore secilir [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056]; standart uydurulmaz.

#### `temiz_su_boru_capi`

- **Kod:** Mevcut. İmza: `def temiz_su_boru_capi(debi_ls: Union[int, float], hiz_ms: float = 1.5) -> float:`
- **Regresyon testi:** `tests/test_su_sihhi.py` içinde `temiz_su_boru_capi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Temiz su boru capi, mm; bir ust standart capa yuvarlanir. Q = A*v bagintisi. Hiz siniri DIN 1988 esasli pratik (dagitimda ~1.0-2.0 m/s); secim projeye aittir [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `pis_su_boru_cap`

- **Kod:** Mevcut. İmza: `def pis_su_boru_cap(debi_ls: Union[int, float], egim_oran: float = 0.02) -> float:`
- **Regresyon testi:** `tests/test_su_sihhi.py` içinde `pis_su_boru_cap` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Pis su boru capi, mm. TS EN 12056 esasli pratik secim. [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056]: parsel ici minimum cap ve egim tablosu icin; burada debi araligina gore cap onerilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `yagmur_suyu`

- **Kod:** Mevcut. İmza: `def yagmur_suyu(alan_m2: Union[int, float], yagis_mm_h: float = 150.0) -> float:`
- **Regresyon testi:** `tests/test_su_sihhi.py` içinde `yagmur_suyu` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Yagmur suyu debisi, L/s. Q = A*i/3600. TS EN 12056. Yagis siddeti yerel idare/MGM verisinden secilir [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056]; varsayilan pratiktir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `fosseptik`

- **Kod:** Mevcut. İmza: `def fosseptik( kisi: Union[int, float], gun: float = 1.0, kisi_basi_l: float = 120.0 ) -> float:`
- **Regresyon testi:** `tests/test_su_sihhi.py` içinde `fosseptik` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Fosseptik hacmi, L. V = n*q*t. [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056]: sizdirmazlik ve bolme sartlari yerel idare onayina tabidir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `boyler`

- **Kod:** Mevcut. İmza: `def boyler( kisi: Union[int, float], kisi_basi_l: float = 50.0, t_soguk: float = 10.0, t_sicak: float = 60.0, isitma_saati: float = 2.0, ) -> tuple[float, float]:`
- **Regresyon testi:** `tests/test_su_sihhi.py` içinde `boyler` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Boyler: (hacim_L, isitici_kW). Hacim kisi basina pratik; guc Q = m*c*dT/t. [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056]: kisi basi tuketim icin.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `yumusatma`

- **Kod:** Mevcut. İmza: `def yumusatma( debi_m3h: Union[int, float], sertlik_giris_fr: float = 30.0, sertlik_cikis_fr: float = 5.0, calisma_saat: float = 8.0, recine_kapasite_m3fr: float = 50.0, ) -> float:`
- **Regresyon testi:** `tests/test_su_sihhi.py` içinde `yumusatma` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Su yumusatma: gunluk tuz yukune gore recine hacmi, L. Yuzeyel hesap: tutulan sertlik = Q*t*(gin-gout); recine_L = tutulan / kapasite * 1000. Katalog degerleri pratik [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `basinc_dusurucu_kademe`

- **Kod:** Mevcut. İmza: `def basinc_dusurucu_kademe( p_giris_bar: Union[int, float], p_cikis_bar: Union[int, float], kademe_oran: float = 2.5, ) -> int:`
- **Regresyon testi:** `tests/test_su_sihhi.py` içinde `basinc_dusurucu_kademe` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Basinc dusurucu kademe sayisi. Tek kademe orani sinirli pratik kabul [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056]; donus int kademe.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `bahce_sulama`

- **Kod:** Mevcut. İmza: `def bahce_sulama( alan_m2: Union[int, float], sulama_mm_gun: float = 5.0, sulama_saat: float = 2.0, zon_sayisi: int = 1, ) -> tuple[float, float, float]:`
- **Regresyon testi:** `tests/test_su_sihhi.py` içinde `bahce_sulama` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Bahce sulama: (gunluk_m3, debi_m3h, zon_debi_m3h). Gunluk su = alan * sulama yuksekligi; debi sulama suresine bolunur. Sulama normu iklimsel pratik [STANDART-TEYIT: TS EN 806, DIN 1988, TS EN 12056].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/temiz_oda/__init__.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Temiz oda hesaplari (KATALOG.md 12. baslik, 4 hesap). Dayanak: ISO 14644-1 (siniflandirma), ISO 14644-2 (izleme), ISO 14644-4 (tasarim). ACH tablosu, basinc kademesi, HEPA birim debisi ve ic yuk kabulleri pratik olup [STANDART-TEYIT: ISO 14644-1/2/4] ile isaretlidir; GMP/urun sinifi gereksinimi projede teyit edilir. ACH tablosu ISO sinifini tek basina belirlemez; partikül olcumleri, filtre son direnci, hava dagilimi, geri kazanim suresi ve proses kaynaklari ayrica tasarlanmalidir. MACO (izin verilen azami tasima) temizlik validasyonu bagintisidir; guvenlik faktoru urune gore secilir [STANDART-TEYIT: ISO 14644-1/2/4].

#### `sinif_debisi`

- **Kod:** Mevcut. İmza: `def sinif_debisi(hacim_m3: Union[int, float], iso_sinif: str = "ISO7") -> float:`
- **Regresyon testi:** `tests/test_temiz_oda.py` içinde `sinif_debisi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Sinifa gore besleme debisi, m3/h. ACH tablosu pratik [STANDART-TEYIT: ISO 14644-1/2/4].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `basinc_kacak_debi`

- **Kod:** Mevcut. İmza: `def basinc_kacak_debi( aciklik_m2: Union[int, float], dp_pa: float = 12.5, rho: float = RHO_HAVA, cd: float = 0.65, ) -> float:`
- **Regresyon testi:** `tests/test_temiz_oda.py` içinde `basinc_kacak_debi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Fark basincta kacis debisi, m3/h. Q = Cd*A*kok(2 dp/rho). Basinc kademesi (or. 10-15 Pa) ve Cd pratik kabul [STANDART-TEYIT: ISO 14644-1/2/4]; kapi/derz sizdirmazligina gore teyit edilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `hepa_sayisi`

- **Kod:** Mevcut. İmza: `def hepa_sayisi(debi_m3h: Union[int, float], birim_m3h: float = 1000.0) -> int:`
- **Regresyon testi:** `tests/test_temiz_oda.py` içinde `hepa_sayisi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** HEPA filtre adedi. Adet = tavan(debi/birim). Birim kapasite katalog degeridir [STANDART-TEYIT: ISO 14644-1/2/4].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `isi_nem_yuku`

- **Kod:** Mevcut. İmza: `def isi_nem_yuku( debi_m3h: Union[int, float], dt_k: float = 5.0, dn_g_kg: float = 2.0 ) -> tuple[float, float]:`
- **Regresyon testi:** `tests/test_temiz_oda.py` içinde `isi_nem_yuku` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Sicaklik ve nem kontrol yuku: (duyulur_kW, gizli_kW). Duyulur = rho*cp*Q*dT/3600; gizli = rho*Q*dn*h_fg/3600, h_fg = 2500 kJ/kg. dT ve nem farki proje kabuludur [STANDART-TEYIT: ISO 14644-1/2/4].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `maco`

- **Kod:** Mevcut. İmza: `def maco( onceki_gunluk_doz_mg: Union[int, float], sonraki_gunluk_doz_mg: Union[int, float], parti_buyuklugu_kg: Union[int, float], paylasilan_alan_m2: Optional[Union[int, float]] = None, guvenlik: float = 1000.0, sonraki_parti_kg: Optional[Union[int, float]] = None, ) -> float:`
- **Regresyon testi:** `tests/test_temiz_oda.py` içinde `maco` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** MACO, mg. MACO = TDDa*MBS / (SF*TDDb). TDD: gunluk terapotik doz; MBS: sonraki parti buyuklugu (kg); SF: guvenlik faktoru (oral 1000 pratik). Doz ve SF urune gore secilir [STANDART-TEYIT: ISO 14644-1/2/4]; validasyon protokolunde teyit edilir. paylasilan_alan_m2 parametresi eski API uyumlulugu icin tutulur ve MACO kutle sonucuna dahil edilmez; alan basina yuzey limiti ayri hesaplanmalidir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.


### mekanik_hesap/yangin/__init__.py

**Modülün beyan ettiği kaynak/dayanak (aday kaynak; henüz doğrulanmadı):** Yangin tesisati hesaplari (KATALOG.md 7. baslik, 10 hesap). Dayanak: TS EN 12845 (sprinkler), TS EN 671 (yangin dolabi), TS EN 14384 (hidrant), TS EN 15004 (gazli sondurme), BYKHY m.95 (hidrant alani). Hidrolik kayip Hazen-Williams ile hesaplanir; C katsayisi ve diger pratik kabuller ayrica isaretlidir. Bu modul on hesap/egitim amaclidir: sprinkler zon debisi ve adet tahmini hidrolik ag hesabinin; pompa ve depo fonksiyonlari da onayli yangin pompasi seciminin yerine gecmez. Gazli sondurme hesaplari nozul, irtifa/sicaklik, sizdirmazlik ve tahliye/personel guvenligi tasarimini kapsamaz. Yetkin yangin tesisati muhendisi ve guncel mevzuatla teyit edilmeden uygulama/imalat icin kullanilamaz. Katsayisi bilinmeyen basliga [STANDART-TEYIT: TS EN 12845, TS EN 671] yazilir, standart uydurulmaz.

#### `sprinkler_zon`

- **Kod:** Mevcut. İmza: `def sprinkler_zon( zon_alani_m2: Union[int, float], yogunluk_mm_dk: Union[int, float], k_faktor: Union[int, float] = 80.0, basinc_bar: Union[int, float] = 1.0, ) -> tuple[float, int]:`
- **Regresyon testi:** `tests/test_yangin.py` içinde `sprinkler_zon` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Islak/kuru boru zon hesabi: (zon_debi_Ldk, sprinkler_sayisi). Debi = alan * tasarim yogunlugu; sprinkler sayisi debi / tekil debiye yuvarlanir. Bu yalnizca toplam debi ve kaba adet gostergesidir; hidrolik tasarim alani, tehlike sinifi, sprinkler yerlesimi ve en elverissiz alan borulama hesabini yapmaz. [STANDART-TEYIT: TS EN 12845, TS EN 671].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `dolap_debi`

- **Kod:** Mevcut. İmza: `def dolap_debi( dolap_adet: int, birim_debi_ldk: float = 100.0, es_zaman: int = 2 ) -> float:`
- **Regresyon testi:** `tests/test_yangin.py` içinde `dolap_debi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Yangin dolabi debisi, L/dk. TS EN 671 esasli pratik. Birim debi ve es zamanli dolap sayisi pratik kabul [STANDART-TEYIT: TS EN 12845, TS EN 671]; hortum boyu TS EN 671-1 (20/25/30 m) projede secilir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `hidrant_hatti`

- **Kod:** Mevcut. İmza: `def hidrant_hatti( hidrant_adet: int, birim_debi_ldk: float = 1900.0 / 12, uzunluk_m: Union[int, float] = 100.0, cap_mm: Union[int, float] = 100.0, statik_mss: float = 10.0, artik_mss: float = 70.0, ) -> tuple[float, float]:`
- **Regresyon testi:** `tests/test_yangin.py` içinde `hidrant_hatti` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Hidrant hatti: (toplam_debi_Ldk, pompa_basinci_mSS). Birim debi ve artik basinc BYKHY m.95 esasli pratik kabul [STANDART-TEYIT: TS EN 12845, TS EN 671]; kayip Hazen-Williams ile bulunur.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `pompa_secimi`

- **Kod:** Mevcut. İmza: `def pompa_secimi( debi_m3h: Union[int, float], basinc_mss: Union[int, float], jokey_oran: float = 0.01 ) -> tuple[float, float, float]:`
- **Regresyon testi:** `tests/test_yangin.py` içinde `pompa_secimi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Yangin pompasi: (ana_debi_m3h, ana_basinc_mSS, jokey_debi_m3h). Ana pompa debi+basinci verilen degerlerden aktarilir; jokey pompa debisi yalnizca girilen orandan tahmin edilir. Pompa egrisi, test debileri, yedeklilik, motor gucu ve kontrol ekipmani secimi yapilmaz. Pratik kabul [STANDART-TEYIT: TS EN 12845, TS EN 671]; nihai secim projeye aittir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `su_deposu`

- **Kod:** Mevcut. İmza: `def su_deposu(debi_m3h: Union[int, float], sure_dk: float = 60.0) -> float:`
- **Regresyon testi:** `tests/test_yangin.py` içinde `su_deposu` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Yangın su deposu (rezerv) hacmi, m³. V = Q*t. Süre kabulü projeye/BYKHY'ye göre seçilir [STANDART-TEYIT: TS EN 12845, TS EN 671].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `_gazli_miktar`

- **Kod:** Mevcut. İmza: `def _gazli_miktar( hacim_m3: Union[int, float], konsantrasyon: Union[int, float], ozgul_hacim: Union[int, float], ) -> float:`
- **Regresyon testi:** `tests/test_yangin.py` içinde `_gazli_miktar` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Genel toplam basma gazlı söndürme bağıntısı, kg. W = V*C / (S*(100-C)). Konsantrasyon ve özgül hacim gaz tipine göre kaynak metninden seçilmelidir. Bu bağıntı oda sızdırmazlığı, yükseklik/sıcaklık düzeltmeleri, boşalma süresi, nozul hidroliği veya personel maruziyet güvenliğini hesaplamaz. [STANDART-TEYIT: TS EN 15004 ilgili bolum].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `fm200`

- **Kod:** Mevcut. İmza: `def fm200( hacim_m3: Union[int, float], konsantrasyon: float = 8.7, ozgul_hacim: float = 0.1373, nozul_kapsama_m2: float = 30.0, alan_m2: float = 0.0, ) -> tuple[float, int]:`
- **Regresyon testi:** `tests/test_yangin.py` içinde `fm200` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** FM200 (HFC-227ea) miktarı: (kg, nozul_adet). TS EN 15004-5. Konsantrasyon ve nozul kapsama alanı proje/CPD değeridir [STANDART-TEYIT: TS EN 12845, TS EN 671]; alan verilmezse nozul 1 döner.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `co2_miktar`

- **Kod:** Mevcut. İmza: `def co2_miktar(hacim_m3: Union[int, float], faktor_kg_m3: float = 1.2) -> float:`
- **Regresyon testi:** `tests/test_yangin.py` içinde `co2_miktar` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** CO₂ söndürme miktarı, kg. Toplam basma için pratik faktör [STANDART-TEYIT: TS EN 12845, TS EN 671]; yüksek/alçak basınç seçimi projeye aittir.
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `novec1230`

- **Kod:** Mevcut. İmza: `def novec1230( hacim_m3: Union[int, float], konsantrasyon: float = 5.6, ozgul_hacim: float = 0.0733 ) -> float:`
- **Regresyon testi:** `tests/test_yangin.py` içinde `novec1230` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Novec 1230 (FK-5-1-12) miktarı, kg. TS EN 15004-2. Konsantrasyon proje/CPD değeridir [STANDART-TEYIT: TS EN 12845, TS EN 671].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

#### `kopuk_konsantresi`

- **Kod:** Mevcut. İmza: `def kopuk_konsantresi( alan_m2: Union[int, float], uygulama_ldk_m2: float = 6.5, sure_dk: float = 15.0, oran: float = 0.03, ) -> float:`
- **Regresyon testi:** `tests/test_yangin.py` içinde `kopuk_konsantresi` için doğrudan çağrı ve örnek bulunmaktadır. Bu test, bağımsız kaynak/madde teyidi yerine geçmez.
- **Formül ve birim (kod dokstringi beyanı; bağımsız teyit değildir):** Köpük konsantresi miktarı, L. V = A*q*t*oran. Uygulama yoğunluğu, süre ve karışım oranı tehlike sınıfına göre seçilir [STANDART-TEYIT: TS EN 12845, TS EN 671].
- **Kaynak:** Modül açıklamasındaki aday kaynak; özgün kaynak sayfası/bölümü henüz doğrulanmadı.
- **Standart baskısı/yılı:** Tam nüsha ve TSE/EN ulusal benimseme kaydı üzerinden doğrulanmadı.
- **Madde/tablo/ek:** Doğrulanmadı.
- **Kabuller ve geçerlilik aralığı:** Dokstring/varsayılanlar ön bilgi sağlar; doğrulanmış sayısal geçerlilik zarfı oluşturulmadı.
- **Bağımsız referans hesabı:** Yapılmadı; bekliyor.
- **Sonuç:** Kodlanmış = evet; matematiksel doğrulama = hayır; standart doğrulama = hayır; proje onayı = hayır.

---

88 hedef fonksiyonun envanteri ve kayıt şablonu tamamdır. Yedi hedef fonksiyon için yalnızca tanımlanmış denklem/örnek girdileri düzeyinde kısmi bağımsız matematiksel karşılaştırma yapılmıştır (7/88); bunlar tüm fonksiyon davranışının, tasarım kabullerinin veya standart uygunluğunun doğrulandığı anlamına gelmez. Kalan 81 hedef için bağımsız matematiksel karşılaştırma yapılmamıştır. 88 hedefin tamamında Türkiye'de uygulanacak standart baskısı/maddesi teyidi 0/88 ve projeye özel kullanım onayı 0/88 olarak açık durumdadır. Bu ayrım güvenlik gerekçesiyle korunur.


## Standart baskısı kontrolü — ek teyit kaydı (21.12.2026)

Bu ek kayıt, 19.12.2026 tarihli metaveri özetini yeni bulunan yayıncı katalog kayıtlarıyla tamamlar. **Uluslararası yayın durumu ile Türkiye'deki TS/TS EN kabulü birbirinden ayrıdır.** TSE'nin çevrimiçi standart kataloğu bu incelemede sorgulanabilir sonuç vermedi; bu nedenle aşağıdaki ulusal kabul durumları teyitsiz bırakılmıştır.

| Alan | Uluslararası kaynakta teyit edilen durum | Türkiye'de TS/TS EN kabulü | Uygulama sınırı / açık iş |
|---|---|---|---|
| Medikal gaz boru sistemleri | ISO 7396-1:2016 (3. baskı) ve Amd 1:2017 yayımlanmış. ISO 7396-1:2027, 21.12.2026 itibarıyla aşama 60.00 "under publication"; beklenen yayın 2027-01. NHS England yenilenmiş HTM 02-01 Part A/B'yi 19.08.2026'da yayımladı (İngiltere rehberi). | TSE kayıt numarası, yürürlük ve değişikliklerin kabulü teyitsiz. | Proje tarihindeki yürürlükteki ulusal baskı belirlenmeden ISO 7396-1:2016/Amd 1:2017 tek başına yerel mevzuat kabulü sayılmamalı. HTM 02-01:2026 da İngiltere sağlık rehberidir; Türkiye TSE/TS EN benimsemesinin yerine geçmez. Yeni ISO baskısı yayımlandığında tekrar kontrol edilmeli. [ISO 7396-1 katalog/lifecycle](https://www.iso.org/standard/87169.html) · [2016 baskısı](https://www.iso.org/standard/60061.html) · [Amd 1:2017](https://www.iso.org/standard/72456.html) |
| Alçak gerilim tesislerinin genel esasları | IEC 60364-1:2025, 6. baskı, 05.09.2025 tarihinde yayımlanmış ve IEC kataloğunda geçerli. Eski IEC 60364-1:2005 baskısı 2025-09-05 tarihinde geri çekilmiş. | TS HD/TS IEC karşılığı, ulusal farklılıklar ve yürürlük tarihi teyitsiz. | Bu bilgi serinin diğer bölümlerinin 2025 baskısına geçtiğini göstermez. Her hesap için ilgili bölüm (ör. kablo, koruma, topraklama) kendi baskı ve değişiklikleriyle ayrı incelenmeli. [IEC 60364-1:2025](https://webstore.iec.ch/en/publication/63699) · [Eski IEC 60364-1:2005 lifecycle](https://webstore.iec.ch/en/publication/1865) |
| Temiz oda sınıflandırması | ISO 14644-1:2015, 2. baskı; ISO tarafından 2021'de gözden geçirilip teyit edilmiş ve katalogda güncel sürüm olarak listeleniyor. | TS EN ISO benimseme numarası, yürürlük ve ulusal ek durumu teyitsiz. | Kapsam parçacık konsantrasyonuna göre hava temizliği sınıflandırmasıdır. ACH, HEPA seçimi, basınç kademesi, mikrobiyolojik kalite veya proses validasyonunun tümünü tek başına tanımlamaz. [ISO 14644-1:2015](https://www.iso.org/standard/14644-1) |
| Pozitif deplasmanlı kompresör kabul testleri | ISO 1217:2009 (4. baskı) ve Amd 1:2016 yayımlanmış. ISO kataloğu 5. baskı için yeni çalışma kalemi (ISO/AWI 1217) gösteriyor; yeni baskı henüz yayımlanmış değil. | TS EN ISO kabulü, değişiklik ve yürürlük teyitsiz. | ISO 1217 performans/kabul test yöntemidir; kompresör kapasite seçiminin tüm sistem tasarım koşullarını tek başına belirlemez. [ISO 1217:2009](https://www.iso.org/standard/44769.html) · [ISO/AWI 1217 çalışma kaydı](https://www.iso.org/standard/93261.html) |
| Sprinkler sistemleri | BSI kataloğunda BS EN 12845:2015+A2:2026, 30.09.2026 tarihinde yayımlanmış Birleşik Krallık baskısı olarak listeleniyor. | Bu BSI kaydı TS EN 12845'in aynı A2 değişikliğini içerdiğini kanıtlamaz. TSE ulusal kayıt teyitsiz. | Projede uygulanacak TS EN baskısı TSE'den ve ilgili yangın mevzuatından ayrıca doğrulanmalı; BS baskısı otomatik olarak Türkiye'de yürürlükte kabul edilmemeli. [BSI BS EN 12845:2015+A2:2026](https://knowledge.bsigroup.com/products/fixed-firefighting-systems-automatic-sprinkler-systems-design-installation-and-maintenance-4) |

### Bu adımın sonuç sınırı

- Yukarıdaki kayıtlar **yayıncı kataloglarında baskı ve yaşam döngüsü metaverisi** teyididir; standartların tam metin hükümleri, tablo değerleri veya formülleri incelenmiş değildir.
- TSE ulusal benimseme/yürürlük kaydı teyit edilemediğinden, Türkiye için TS/TS EN baskı ve madde bazlı doğrulama sayısı değişmemiştir: **0/88**.
- Belirli madde/tablo numaraları yalnızca standardın lisanslı/tam nüshası ve uygulanacak ulusal baskı karşılaştırılarak yazılmalıdır. Bu aşamada madde numarası tahmin edilmemiştir.
- Bir sonraki incelemede yangın, elektrik ve medikal gaz için TSE kayıt numarası, tadil/ düzeltme listesi, yürürlük/iptal tarihi ve mevzuat atfı resmi kayıt üzerinden belgeye bağlanmalıdır.
