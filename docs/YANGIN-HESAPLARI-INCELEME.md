# Yangın Hesapları — Bağımsız Formül İnceleme Kaydı

> **Durum: İLK TEKNİK TARAMA / TASARIM ONAYI DEĞİL.** Bu kayıt, yangın modülündeki 12 fonksiyonu ve testleri inceler. Denklem/arithmetic karşılaştırmaları tam standart uygunluğunu veya gerçek sistem tasarımını kanıtlamaz.

**İnceleme tarihi:** 20.12.2026  
**Kaynak kod:** mekanik_hesap/yangin/__init__.py  
**Testler:** tests/test_yangin.py

## 1. Bağımsız matematiksel kontroller

### 1.1 Hazen–Williams

Kod formülü: hf = 10.67 L Q^1.852 / (C^1.852 D^4.871); L metre, Q m³/s, D metre, sonuç mSS.

USDA NRCS National Engineering Handbook SI formunu 10.704 (Q/C)^1.85 L/D^4.87 olarak verir. Katsayı ve üslerdeki küçük farklar yuvarlatılmış ampirik form varyantlarıyla uyumludur. Kodun m³/h → m³/s ve mm → m dönüşümü boyutsal olarak tutarlıdır. [USDA NRCS, National Engineering Handbook, Chapter 4, eq. 4-27](https://directives.nrcs.usda.gov/sites/default/files2/1720463089/Chapter%204%20-%20Pipe%20Flow.pdf)

**Bağımsız örnek:** L=100 m, Q=60 m³/h, D=100 mm, C=120 için sonuç **5.69357 mSS**. Bu yalnızca tek boru parçasının sürtünme kaybıdır; fittings, vana, kot farkı, hız basıncı ve ağ çözümü dahil değildir.

**Açık risk:** Varsayılan C=120 tüm çelik boruların her yaş/kaplama/işletme koşuluna uygulanabilecek evrensel bir değer değildir. İç çap ve C proje/boru malzemesine göre belirlenmelidir.

### 1.2 Sprinkler K-faktörü bağıntısı

q=K√p ve p=(q/K)² bağıntıları FM Global yangın koruma hidrolik veri sayfasında aynı birim sistemiyle verilir. [FM Global, DS 3-0, eq. 4](https://www.fm.com/FMAApi/data/ApprovalStandardsDownload?itemId=%7B09F5A114-C4E1-4E07-97C0-9A28F317604F%7D#page=18)

**Bağımsız örnek:** K=80 L/dk/bar^0.5 ve p=4 bar için q=160 L/dk. Kod sonucu doğrudur. Bu tek sprinkler boşalma bağıntısıdır; gerekli basınç, K-faktörü, sprinkler tipi, yerleşim/koruma alanı ve tasarım yoğunluğu seçimini doğrulamaz.

### 1.3 Sprinkler zon ön hesabı

Kod alan×yoğunluk ile zon debisini, ardından bu debiyi tek sprinkler debisine bölerek başlık sayısını hesaplar. NFPA density/area yaklaşımı belirli bir uzak/işletme tasarım alanını, o alandaki sprinklerlerin çalıştığı kabulünü ve hidrolik açıdan en elverişsiz alanın seçimini gerektirir. [NFPA, Basics of Fire Sprinkler Calculations](https://www.nfpa.org/news-blogs-and-articles/blogs/2023/01/30/basics-of-fire-sprinkler-calculations-part-1)

**Örnek aritmetik:** 100 m² × 5 L/dk/m² = 500 L/dk; K=80 ve p=1 bar için tek başlık debisi 80 L/dk, kaba bölüm sonucu 7 başlıktır.

**Kritik sınırlama:** zon_alani_m2 gerçek zonun toplam alanıysa tasarım alanı yerine tüm zonu kullanabilir. Başlık adedi normalde tasarım alanı/başlık kapsama alanı ve gerçek yerleşimle belirlenir; başlık debileri de hidrolik ağda aynı basınçta olmak zorunda değildir. Fonksiyon tam sprinkler hidrolik hesabı değildir.

## 2. Kritik bulgular

### YF-01 — Hidrant debisi varsayılanı mevzuattaki toplam tasarım debisiyle uyuşmuyor

BYKHY Madde 95(2), hidrant sistemi tasarım debisini **en az 1.900 L/dak toplam sistem debisi** olarak tanımlar; tehlike sınıfına göre artırılabileceğini ve hidrant çıkışında 700 kPa basınç gerektiğini belirtir. [Mevzuat Bilgi Sistemi, BYKHY Madde 95](https://www.mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe?MevzuatNo=200712937&MevzuatTertip=5)

Kod varsayılanı birim_debi_ldk=1900/12 ve toplam=hidrant_adet×birim_debi biçimindedir. Bu, yönetmelikteki toplam sistem debisini hidrant başına 12'ye bölünmüş sabit değere dönüştürür; Madde 95'in söylediği bu değildir.

**Hesapla gösterim:** hidrant_hatti(2) varsayılan debisi yaklaşık **316.67 L/dak** (19 m³/h) üretir. Bu, 1.900 L/dak minimum toplam sistem tasarım debisinin yaklaşık **%16.7**'sidir. Fonksiyon çıktısı yönetmelik minimumunu temsil etmiyor.

Ayrıca artik_mss=70 varsayımı 700 kPa ile aynı değildir: 700 kPa yaklaşık **71.38 mSS**'ye karşılık gelir (ρ=1000 kg/m³, g=9.80665 m/s²). Hidrant çıkış basıncı ve statik kot/şebeke basıncı ayrıştırılmalı; hidrolik hesap gerçek boru iç çapı, malzeme, ring/ağ konfigürasyonu ve eşzamanlı çalışma senaryosunu kapsamalıdır.

**Durum:** Kritik uygunsuzluk riski; varsayılan hidrant hesabı tasarım için kullanılmamalı. BYKHY Madde 95 ile tam tasarım eşleştirmesi yapılmadan standart uygunluğu verilmez.

### YF-02 — CO₂ miktarı sabit 1.2 kg/m³ katsayısıyla güvenilir tasarım hesabı değildir

co2_miktar(V)=1.2V yalnızca sabit bir hacim çarpanıdır. CO₂ toplam basma miktarı tehlike türü (yüzey/derin oturmalı), gerekli tasarım konsantrasyonu, korunan net hacim, açıklık/sızıntı ve sistem türü gibi tasarım değişkenlerine bağlıdır. NFPA 12:2025 yüzey yangınlarında yanıcı malzeme ve gerekli konsantrasyona göre miktarın belirlenmesini; derin oturmalı yangınlarda farklı tasarım konsantrasyonu ve tutma süresini ele alır. [NFPA 12:2025](https://previewnorm.com/nfpa/NFPA%2012-2025%20PDF.pdf)

**Durum:** 1.2 kg/m³ için uygulanabilir, bağımsız ve genel bir standart dayanağı doğrulanamadı. Fonksiyon yalnızca kaba sabit-katsayı aritmetiğidir; CO₂ sistem tasarımı olarak sunulmamalı.

### YF-03 — FM-200 ve FK-5-1-12 özgül hacimleri sıcaklığa bağlıdır

Ortak _gazli_miktar bağıntısı, sıvılaştırılmış halokarbon ajanlar için ISO 14520-1'de verilen kütle bağıntısının cebirsel biçimiyle uyumludur. Ancak ozgul_hacim sabit varsayılan parametredir ve sıcaklık girdisi yoktur.

ISO 14520-9:2019, HFC-227ea özgül hacmini S=k1+k2T ile tanımlar (k1=0.1269, k2=0.000513) ve miktarı tasarım sıcaklığı/konsantrasyonuna göre verir. [ISO 14520-9:2019, Table 3](https://cdn.standards.iteh.ai/samples/74524/4b2afc60c742467794205bc8a063c0dc/ISO-14520-9-2019.pdf#page=7)

ISO 14520-5:2024, FK-5-1-12 için de sıcaklığa bağlı özgül hacim ve konsantrasyon tabloları verir. [ISO 14520-5:2024, Table 3](https://cdn.standards.iteh.ai/samples/85067/00e422ec6c7d4b7f8309f3548895e719/ISO-14520-5-2024.pdf#page=7)

Kod varsayılanları yaklaşık 20–25 °C referans koşullarını temsil ediyor görünse de bu sıcaklık kullanıcıdan alınmıyor. Net tehlike hacmi, yükseklik/irtifa düzeltmesi, gerekli tasarım konsantrasyonunun yakıt/tehlike sınıfına göre seçimi, boşalma süresi, nozul/boru hidrolikleri ve personel güvenliği de hesapta yok.

**Durum:** Denklem sınıfı uygun ajanlar için kısmi cebirsel doğruluk; tam sistem tasarımı doğrulanmamış. Sıcaklık ve ajan/tehlike sınıfı girdileri olmadan varsayılan miktar tasarım sonucu sayılamaz.

### YF-04 — Köpük konsantresi girdileri evrensel değil

Kod V_konsantre=A×q×t×oran hesaplar. Bu, q'nun köpük çözeltisi uygulama debisi (L/dk/m²), t'nin dakika ve oranın hacimsel konsantre oranı olduğu varsayımıyla aritmetik olarak tutarlıdır. Ancak varsayılan 6.5 L/dk/m², 15 dakika ve %3 oranı her yakıt, tehlike, köpük tipi ve uygulama yöntemi için geçerli değildir. ANSUL tasarım kılavuzu, konsantre oranının ürünün listelenmiş konsantrasyonuna ve oransal ekipman performansına bağlı olduğunu vurgular. [ANSUL Foam Systems Design and Applications Manual, 2025](https://docs.johnsoncontrols.com/specialhazards/api/khub/documents/KRrtOdLtZQqsd1IVgCORbw/content#page=41)

**Durum:** Sadece koşullu hacim hesabı; tasarım yoğunluğu/süre/oran kaynağı ve su+konsantre çözeltisi debisi ayrıca doğrulanmalı.

## 3. Diğer fonksiyonların değerlendirmesi

| Fonksiyon | İnceleme sonucu | Tasarım için açık kalan |
|---|---|---|
| dolap_debi | min(adet, eşzamanlı)×birim_debi aritmetiği doğru. | Varsayılan 100 L/dk ve 2 eşzamanlı dolap artık uyarıyla kullanılır; uygulanabilir BYKHY/TS EN 671 maddesi ve bina senaryosu ayrıca doğrulanmalıdır. Hortum boyu hesaplanmaz, proje girdisidir. |
| pompa_secimi | Ana debi/basıncı aynen aktarır; jokey debisini girilen oranla hesaplar. | Bu bir pompa seçimi değildir; pompa eğrisi, test debileri, yedeklilik, motor/sürücü ve kontrol şartları yoktur. %1 jokey varsayımı uyarıyla kullanılır ve standart şartı olarak sunulmaz. |
| su_deposu | V=Q×t birim dönüşümü doğru. | Süre ve eşzamanlı sistem talepleri mevzuat/tehlike sınıfı/su kaynağına göre belirlenmeli. |
| fm200 | Ortak halokarbon kütle bağıntısı cebirsel olarak doğru. | Varsayılan %8.7 evrensel değil; net hacim, sıcaklık, irtifa, yakıt sınıfı, boşalma ve nozul hidrolikleri eksik. |
| novec1230 | Ortak halokarbon kütle bağıntısı cebirsel olarak doğru. | Varsayılan %5.6 ve özgül hacim ajan/tehlike/sıcaklık özelinde doğrulanmalı; üretici ve standart tasarım girdileri eksik. |
| sprinkler_debi | K-faktörü bağıntısı bağımsız kaynakla karşılaştırıldı. | Tasarım basıncı ve K-faktörü seçimi yapılmıyor. |
| sprinkler_zon | Alan×yoğunluk ve tavan bölme işlemi aritmetik olarak tutarlı. | Uzak tasarım alanı, başlık kapsama alanı/yerleşimi ve hidrolik ağ hesabı yok. |

## 4. Mevcut testlerin yeterliliği

tests/test_yangin.py fonksiyonların çalıştığını ve birkaç temel aritmetik ilişkiyi kontrol ediyor; bağımsız mühendislik doğrulama paketi değil:

- Hazen–Williams testi yalnızca 0–20 mSS aralığını kontrol ediyor; bağımsız beklenen değer assertion'ı yok.
- Sprinkler testi K bağıntısının iki noktasını kontrol ediyor; basınç/akış sınırları ve yerleşim kontrolü yok.
- Hidrant testi yalnızca debinin pozitif olduğunu ve basıncın 70 mSS'den büyük olduğunu kontrol ediyor; BYKHY 1.900 L/dak toplam debi şartını yakalamıyor.
- Gaz testleri _gazli_miktar için kendi cebirsel ifadesini tekrar ediyor; standart tablo değerine ve sıcaklık girdisine karşı bağımsız test değil.
- CO₂ testi yalnızca 100×1.2 aritmetiğini doğruluyor; katsayının mühendislik dayanağını test etmiyor.
- Köpük testi fonksiyonun kendi varsayılan parametrelerini tekrar ediyor; uygulama oranı/süre/konsantre yüzdesinin kaynağını doğrulamıyor.
- NaN/sonsuz değerler, bool, sınır değerler, gerçek birim hataları ve tutarsız parametre kombinasyonları için kapsamlı testler görünmüyor.

## 5. Kapanış durumu ve önerilen düzeltme sırası

1. **Öncelik 0:** hidrant_hatti varsayılan debi modelini BYKHY Madde 95 toplam sistem debisi ve 700 kPa çıkış şartına göre yeniden tasarlamak; eski varsayılanı sessizce korumamak.
2. **Öncelik 0:** co2_miktar fonksiyonunun sabit 1.2 kg/m³ varsayımının tasarım hesabı olmadığını API'de açıkça belirtmek; uygun standart/üretici tabloları ve tehlike girdileri olmadan tasarım miktarı iddiasını kaldırmak.
3. **Öncelik 1:** FM-200 ve FK-5-1-12 hesaplarına tasarım sıcaklığı, net hacim, ajan/tehlike sınıfı ve gerekli düzeltme girdilerini eklemek; üretici onaylı nozul/boru hesaplarını kapsam dışı tutmak.
4. **Öncelik 1:** sprinkler zon girdisinin uzak tasarım alanı mı yoksa zon toplam alanı mı olduğunu API'de ayırmak; başlık adedini kapsama/yerleşim girdileri olmadan hesaplanmış gibi göstermemek.
5. **Öncelik 1:** yangın dolabı ve köpük parametrelerinin kaynaklarını/uygulanabilirlik aralıklarını belgelemek; pompa ve depo fonksiyonlarını ön boyutlandırma sınırında tutmak.
6. Her düzeltme için standardın lisanslı tam nüshası, uygulanacak TS/EN baskısı, madde/tablo, bağımsız referans örneği ve yetkin mühendis incelemesi gerekir.

**Sonuç:** Yangın modülünde 12 fonksiyonun kodu incelendi; Hazen–Williams ve sprinkler K bağıntısı için bağımsız sayısal karşılaştırma yapıldı. Hidrant varsayılanı mevzuattaki toplam tasarım debisiyle açıkça uyumsuz; CO₂ sabit katsayısı tasarım için temellendirilemedi; gazlı söndürme ve köpük hesapları eksik tasarım girdileri nedeniyle yalnızca ön hesap seviyesinde. Yangın modülüne standart uygunluğu veya projede kullanım onayı verilmemiştir.


## 6. İlk kritik düzeltme — 20.12.2026

İnceleme bulguları üzerine iki güvenli API düzeltmesi doğrudan `main` dalına işlendi:

- `hidrant_hatti`: varsayılan `birim_debi_ldk=1900/12` kaldırıldı. Parametre `toplam_debi_ldk` olarak adlandırıldı ve varsayılan toplam sistem debisi 1.900 L/dak yapıldı. Debi artık hidrant adediyle çarpılmıyor. 700 kPa çıkış basıncının mSS karşılığı (ρ=1000 kg/m³, g=9.80665 m/s²) varsayılan artık basınç girdisine taşındı. Bu hâlâ tek-hat ön tahminidir; ring/ağ hidrolik hesabı değildir.
- `co2_miktar`: doğrulanmamış 1.2 kg/m³ varsayılanı kaldırıldı. Katsayı açıkça verilmezse fonksiyon `ValueError` üretir. Açık katsayı verilse bile fonksiyon yalnızca hacim×katsayı aritmetiğidir; ISO 6183 sistem tasarımı değildir. ISO 6183:2022'nin yayımlanmış üçüncü baskı olduğu ve sabit CO₂ sistemlerinin tasarım, kurulum, test, bakım ve güvenliğini kapsadığı ISO kataloğundan teyit edildi. [ISO 6183:2022](https://www.iso.org/standard/74513.html)

Testler hidrant toplam debisinin hidrant adedinden bağımsız kaldığını, açık toplam debi girdisini ve CO₂ katsayısı verilmeden hata üretildiğini kapsayacak şekilde güncellendi.

**Önemli API değişikliği:** `hidrant_hatti(..., birim_debi_ldk=...)` kullanan çağrılar `toplam_debi_ldk=...` biçimine geçirilmelidir. `co2_miktar(hacim)` çağrıları artık açıkça belirlenmiş `faktor_kg_m3` vermelidir; rastgele katsayıyla üretim hesabı yapılmamalıdır.

Bu düzeltmeler mevzuata/standarda tam uygunluk veya proje tasarım onayı anlamına gelmez. Tam hidrolik ağ hesabı, ulusal standart baskısı ve yetkin mühendis kontrolü hâlâ gereklidir.


## 7. Gazlı söndürme girdilerinin güvenli API sınırı — 20.12.2026

FM-200 (HFC-227ea) ve FK-5-1-12 fonksiyonlarında daha önce varsayılan olarak kullanılan konsantrasyon ve özgül hacim değerleri, bütün tehlike/yakıt sınıfları ve tasarım sıcaklıkları için geçerli oldukları kanıtlanmış değerler değildir. ISO 14520-9:2019 ve ISO 14520-5:2024 baskı metaverisi tek başına seçilen tasarım konsantrasyonunu, sıcaklığı, ulusal TS EN benimsemesini veya proje uygunluğunu doğrulamaz.

Bu nedenle API'de şu değişiklikler yapıldı:

- `fm200` artık `konsantrasyon` ve `ozgul_hacim` girdilerini açıkça ister; sessiz %8.7 / 0.1373 varsayılanları kaldırıldı.
- `novec1230` artık `konsantrasyon` ve `ozgul_hacim` girdilerini açıkça ister; sessiz %5.6 / 0.0733 varsayılanları kaldırıldı.
- Ortak `_gazli_miktar` fonksiyonu hacim, konsantrasyon ve özgül hacim için NaN/sonsuz değerleri reddeder.
- Fonksiyon dokümantasyonları sıcaklık/irtifa düzeltmesi, boşalma süresi, nozul/boru hidrolikleri ve personel güvenliğinin hesaplanmadığını açıkça belirtir.
- FM-200 fonksiyonundaki alan verilmediğinde dönen tek nozul değeri yalnızca yer tutucudur; seçilmiş gerçek nozul adedi olarak yorumlanmamalıdır.

**API değişikliği:** `fm200(hacim)` ve `novec1230(hacim)` çağrıları artık eksik argüman nedeniyle hata verir. Çağıran kod, uygulanabilir standart/üretici dokümanı ve proje tasarım koşullarıyla belirlenmiş `konsantrasyon` ve `ozgul_hacim` değerlerini açıkça sağlamalıdır. Eski sayısal değerlerin testlerde açıkça geçirilmesi, bu değerlerin tasarım için onaylandığı anlamına gelmez.

Bu değişiklikler gazlı söndürme sistem tasarımını tamamlamaz; yalnızca doğrulanmamış varsayılanları kaldırır ve sayısal giriş doğrulamasını güçlendirir. Yetkin tasarımcı incelemesi ve lisanslı standart/üretici verileri gereklidir.


## 8. Sprinkler alanı ve başlık adedi API düzeltmesi — 20.12.2026

Önceki `sprinkler_zon` uygulaması, tasarım alanı × yoğunluk ile bulunan toplam debiyi tek sprinkler debisine bölerek başlık adedi üretiyordu. Bu yöntem, başlık kapsama alanı ve geometrik yerleşim girdilerini içermediğinden gerçek başlık adedi olarak yorumlanamaz; ayrıca tüm başlıkların aynı basınçta çalıştığı varsayımını örtük biçimde taşıyordu.

API şu şekilde değiştirildi:

- `zon_alani_m2` yerine anlamı açık `tasarim_alani_m2` kullanılır.
- `baslik_kapsama_alani_m2` artık zorunlu girdidir.
- Debi yalnızca `tasarim_alani_m2 × yogunluk_mm_dk` ile hesaplanır (1 mm/dk = 1 L/dk/m²).
- Kaba başlık adedi `ceil(tasarim_alani_m2 / baslik_kapsama_alani_m2)` olarak hesaplanır; tek başlık K-faktörü debisine bölme yöntemi kaldırıldı.
- Alan, yoğunluk ve kapsama girdilerinde sonlu/pozitif değer doğrulaması eklendi.

**API değişikliği:** `sprinkler_zon(100, 5)` çağrıları artık `sprinkler_zon(100, 5, baslik_kapsama_alani_m2=...)` biçiminde açık kapsama alanı vermelidir. Yeni adet sonucu da yalnızca geometrik ön tahmindir; tehlike sınıfı, gerçek başlık yerleşimi, engeller, tasarım standardı alanı ve hidrolik açıdan en elverişsiz bölge hesabı değildir.

Testlerde 100 m² alan ve 12 m²/başlık açık kapsama girdisiyle 9 başlık geometrik tahmini ve geçersiz/sonlu olmayan girdiler kontrol edilir. Önceki gazlı söndürme değişikliğinden sonra eski imzayla kalmış `novec1230(100.0)` test çağrısı da zorunlu parametreleri açıkça verecek şekilde düzeltildi.

Bu değişiklik standart uygunluğu veya sprinkler sistem tasarım onayı değildir. Uygulanabilir TS EN baskısı, tehlike sınıfı, tasarım alanı, başlık aralıkları/yerleşimi ve hidrolik ağ hesabı ayrıca doğrulanmalıdır.


## 9. Gazlı söndürme varsayılan girdileri — uyarıyla geri yükleme — 20.12.2026

Kullanıcının tasarım girdilerini bilmemesi hâlinde fonksiyonun hiç çalışmaması yerine, önceki referans kabuller ön hesap amacıyla geri yüklendi. Varsayılan değerler sessiz kullanılmaz; ilgili parametrelerden biri veya ikisi atlandığında Python `RuntimeWarning` üretilir.

- `fm200`: konsantrasyon girilmezse %8.7; özgül hacim girilmezse 0.1373 m3/kg.
- `novec1230`: konsantrasyon girilmezse %5.6; özgül hacim girilmezse 0.0733 m3/kg.
- Kullanıcı her iki değeri veya yalnızca değiştirmek istediği değeri açıkça verebilir. Açıkça verilen değerler için varsayım uyarısı üretilmez.
- Varsayım kullanıldığında uyarıda değerler ve tasarım sıcaklığı, tehlike/yakıt sınıfı, uygulanabilir standart ve ajan üreticisi verileriyle doğrulama gereği bildirilir.

**Önemli:** Bu sayılar evrensel standart değerleri veya tasarım onayı değildir. Referans/ön hesap kabulleridir. Gerçek sistem miktarı; ajan, tehlike/yakıt sınıfı, net korunan hacim, tasarım sıcaklığı, irtifa ve uygulanabilir standart/üretici tasarım verileriyle belirlenmelidir. Sıcaklık/irtifa düzeltmesi, boşalma süresi, nozul-boru hidrolikleri ve personel güvenliği fonksiyon kapsamına dahil değildir.

Bu değişiklik, bölüm 7'deki zorunlu parametre API kararını günceller: parametreler artık atlanabilir, ancak atlanan her parametre için ilgili referans kabul ve çalışma zamanı uyarısı devreye girer. Standart uygunluğu veya uygulama onayı anlamına gelmez.

## 10. Ortak sayısal girdi ve sonuç güvenliği — 20.12.2026

Yangın modülü fonksiyonlarında sayısal girdiler ortak bir doğrulama katmanına alındı. Sonlu olmayan değerler (NaN/sonsuz), bool değerleri, pozitif olması gereken alanlarda sıfır/negatif değerler ve tam sayı olması gereken adetlerde kesirli değerler reddedilir. Sıfıra izin verilen Hazen-Williams uzunluk/debi ve hidrant statik/artık basınç girdileri ayrı olarak ele alınır.

Ayrıca aritmetik taşma sonucu oluşabilecek sonsuz/temsil edilemeyen hesap sonuçları sessizce döndürülmez; açık ValueError ile bildirilir. Bu koruma, fiziksel uygulanabilirlik veya standart uygunluğu kontrolü değildir; yalnızca sayısal API güvenliğidir.

Güncellenen testler Hazen-Williams için bağımsız SI sayısal referansı (100 m, 60 m3/h, 100 mm, C=120 -> 5.693569627 mSS), NaN/sonsuz/bool ve taşma durumlarını; diğer fonksiyonlarda da girdi sınırları ve taşma durumlarını kapsar. Bu testlerin CI'da başarılı olduğu, ilgili GitHub Actions çalışması tamamlanmadan iddia edilmez.

Modülde KATALOG.md ile eşleşen 10 yangın hesabı, bunların kullandığı 1 public Hazen-Williams yardımcı fonksiyonu ve 1 private ortak gaz bağıntısı bulunur. Bu sayısal doğrulamalar, yangın tesisatı standartlarına veya projeye özel tasarım onayı vermez. Uygulanabilir TS EN/TSE baskıları, mevzuat maddeleri, üretici verileri, hidrolik ağ/nozul tasarımı ve yetkin mühendis incelemesi ayrı gerekliliklerdir.

## 11. Ön hesap varsayımlarının açıkça uyarılması — 20.12.2026

Yangın modülü içinde proje/tehlike sınıfına göre seçilmesi gereken bazı pratik varsayımlar sessiz varsayılan olmaktan çıkarıldı. Parametre atlandığında eski referans değeri korunur ancak RuntimeWarning verilir; kullanıcı açık değer girdiğinde bu varsayım uyarısı üretilmez.

- Hazen-Williams: C=120 çelik boru kabulü.
- Yangın dolabı: 100 L/dk birim debi ve 2 eşzamanlı dolap.
- Hidrant hattı: 1900 L/dk BYKHY minimum kabulü ile birlikte, verilmezse 100 m hat, 100 mm çap, 10 mSS statik yükseklik ve C=120 Hazen-Williams katsayısı. C değeri c_hazen girdisiyle açıkça verilebilir.
- Pompa: %1 jokey debi oranı.
- Su deposu: 60 dakika rezerv süresi.
- FM-200 nozul adedi ön tahmini: alan verildiğinde, verilmemiş kapsama alanı için 30 m2/nozul.
- Köpük: 6.5 L/dk/m2 uygulama yoğunluğu, 15 dakika süre ve %3 konsantre oranı.

Bu değerler standartların evrensel zorunlu değerleri değildir. Uyarılar kullanıcıyı proje verisi ve uygulanabilir standart/üretici talimatına yönlendirir; fonksiyonların ön hesap niteliğini değiştirmez. Varsayılan ve açık girdilerin uyarı davranışı için test eklendi.
