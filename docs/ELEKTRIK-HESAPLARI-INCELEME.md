# Elektrik Hesapları — Teknik İnceleme ve Doğrulama Kaydı

**İnceleme tarihi:** 20.12.2026  
**İncelenen dal:** `main`  
**İncelenen kapsam:** `mekanik_hesap/elektrik_hesap/__init__.py`, `tests/test_elektrik.py`  
**Kapsam notu:** Katalogda 20 başlık vardır; kaynak modülde bunları oluşturan **27 public fonksiyon** bulunur. Bu kayıt yazılım ve formül incelemesidir; ulusal standart uygunluk veya projeye özel mühendislik onayı değildir.

## 1. Kapsam

Modül ve test dosyası bütün olarak okundu. Girdi/çıktı birimleri, formüller, varsayılanlar, sınır davranışları ve test karşılıkları incelendi.

## 2. Düzeltmeler

- Kablo akım taşıma tablosu IEC 60364-5-52 Tablo B.52.4'ün B2 sütununa geçirildi: PVC, bakır, üç yüklü damar, 70 °C iletken, 30 °C hava / 20 °C zemin. Önceki yorumda B.52.2 (iki yüklü iletken) yazarken üç yüklü damar denmesi tutarsızdı. B2 çok damarlı kablonun duvarda boru içinde döşenmesine karşılık gelir. Düzeltme katsayıları uygulanmadığı için sonuç yalnızca ön seçimdir.
- Tek dikey topraklama çubuğu bağıntısı Dwight yaklaşımıyla (R=\frac{\rho}{2\pi L}[\ln(8L/d)-1]) olarak düzeltildi. Homojen zemin varsayımı geçerlidir; saha ölçümü gerekir.
- Güç üçgeninde fazla girdiler artık hesaplanan sonuçla karşılaştırılır; tutarsız veri sessizce yok sayılmaz.
- Sayısal dönüşümler NaN/Inf/bool ve dönüştürülemeyen girdileri reddeder. Faz ve damar sayısında kesirli tam sayı girdileri reddedilir. Seçilmiş hesap sonuçlarında taşma denetimi vardır.
- Sigorta/şalter ve trafo ön seçim dizileri ara anma değerleriyle genişletildi; üretici serileri, kesme kapasitesi ve koruma koordinasyonu ayrıca kontrol edilir.
- 30 mA ek koruma ile bazı yangın risk azaltma uygulamalarında kullanılan 300 mA ayrıştırıldı; 300 mA evrensel koruma değeri değildir.
- Dedektör kapsama ve yangın zonu alan kabulleri standarttan gelen sabit limitler olarak sunulmaz.
- Data hattı uzunlukları protokol/kablo/hız/topolojiye bağlı kaba kabullerdir.
- Motor yol verme katsayıları kaba tahmindir; üretici eğrileriyle teyit gerekir.

## 3. Fonksiyon envanteri (27 public fonksiyon)

| Fonksiyon | Çıktı | Yöntem | Temel sınır |
|---|---|---|---|
| `yuk_akimi` | A | Tek/üç faz güç-akım bağıntısı | Faz 1 veya 3 |
| `guc_ucgeni` | kW, kVA, kVAr, cosφ | Güç üçgeni | Girdiler tutarlı olmalı |
| `kablo_kesit` | mm² | B2 referans akım tablosu | Ön seçim; düzeltme katsayıları yok |
| `gerilim_dusumu` | % | R-X empedans yaklaşımı | Dengeli yük, bakır |
| `sigorta_secimi` | A | (I_b\le I_n\le I_z) | Kısa devre/selektivite yok |
| `kacak_akim` | mA | Kullanım etiketi → kaba değer | RCD tipi/koordinasyonu proje girdisi |
| `topraklama_cubugu` | Ω | Dwight tek çubuk yaklaşımı | Homojen zemin |
| `topraklama_elektrot` | adet | (\lceil R_{tek}/R_{hedef}\rceil) | Çubuk etkileşimi yok |
| `paratoner_yaricap` | m | Yuvarlanan küre geometrisi | LPS sınıfı/geometri gerekir |
| `aydinlatma_armatur` | adet | (EA/(F UF MF)) | Fotometrik yerleşim değil |
| `kompanzasyon` | kVAr | (P(\tan\varphi_1-\tan\varphi_2)) | Harmonik/rezonans etüdü yok |
| `jenerator_gucu` | kVA | Talep × kalkış payı / cosφ | Geçici rejim/yük adımları yok |
| `ups_secimi` | kVA, Ah | %25 pay ve enerji dengesi | Akü deşarj eğrisi/yaşlanma yok |
| `trafo_gucu` | kVA | Talep katsayısı × kurulu güç | Termik/arıza etüdü yok |
| `salter_ayari` | A | Trafo akımı, üst anma | Kısa devre/selektivite yok |
| `busbar_kesit` | mm² | (I/J) | Isınma/kısa devre dayanımı yok |
| `bakir_agirlik` | kg | Kesit × uzunluk × damar × yoğunluk | Metraj yaklaşımı |
| `tava_doluluk` | % | Kablo alanı / tava kesiti | Isıl kapasite yok |
| `dedektor_sayisi` | adet | Kaba alan kabulü | Yerleşim tasarımı değil |
| `yangin_zon` | adet | Alan / varsayılan zon alanı | Zon tasarımı değil |
| `acil_aydinlatma` | adet, h | Alan-lumen oranı ve süre | Fotometrik hesap değil |
| `motor_yol_verme` | A, A | Anma akımı × kaba katsayı | Üretici eğrisi gerekir |
| `es_potansiyel` | mm² | Ana kesitin yarısı, en az 6 mm² | Bağlantı türü/mevzuat teyidi |
| `data_limit` | m | Protokol → yaklaşık limit | Evrensel limit değil |
| `pano_isi` | kW, m³/h | (P/(\rho c_p\Delta T)\times3600) | Pano üreticisi sınırları |
| `talep_guc` | kW, kW | Toplam kurulu güç × eşzamanlılık | Yük profili gerekir |
| `enerji_tuketim` | kWh | (Ptn) | Sabit güç/süre |

## 4. Teknik kaynaklar ve açık teyitler

1. IEC 60364-5-52:2009+A1:2024, Edition 3.1 (2024-11): [IEC yayını önizlemesi](https://assets.vde-verlag.de/iec-normen/preview-pdf/info_iec60364-5-52%7Bed3.1%7Den.pdf). B.52.2 iki yüklü, B.52.4 üç yüklü iletken tablosudur; 523 akım taşıma, 525 gerilim düşümü konularını kapsar.
2. [Tablo B.52.4 teknik dökümü](https://www.ti-soft.com/en/support/help/electricaldesign/standards/iec-60364-5-52/current-carrying-capacity/table_b_52_4) B2 değerleri için ikincil kaynaktır. Uygulama öncesi lisanslı standart nüshası ve ulusal kabul teyit edilmelidir.
3. [ITU-T K.107](https://www.itu.int/rec/dologin_pub.asp?id=T-REC-K.107-201511-I%21%21PDF-E&lang=e&type=items) dikey çubuk için (ho/(2\pi L)[\ln(8L/d)-1]) yaklaşımını verir.
4. [Electrical Installation Guide](https://www.electrical-installation.org/enwiki/Additional_measure_of_protection_against_direct_contact) 30 mA RCD'nin ek koruma uygulamalarını açıklar.
5. [CEN/TS 54-14:2018 metni](https://zakon.isu.net.ua/sites/default/files/normdocs/dstu_cen_ts_54-14_2021_1.pdf) dedektör yerleşiminde yarıçap, aralık, tavan geometrisi, engeller ve hava hareketinin birlikte ele alınmasını gösterir.

**Açık teyitler:** Türkiye'deki güncel TS HD/TS EN kabul baskıları, ulusal ekler ve madde numaraları; 27 fonksiyonun projeye özel varsayımları. Bu kayıt bunlara uygunluk veya uygulama onayı vermez.

## 5. Test kapsamı

Testlere B2 tablosu sınırları, güç üçgeni tutarlılığı, Dwight çubuk bağıntısı, NaN/Inf ve kesirli tam sayı girdileri için regresyonlar eklendi.

**CI doğrulaması:** [GitHub Actions run 50617974853](https://github.com/Rakish210/mekanik-hesap/actions/runs/50617974853) tamamlandı ve başarılı sonuçlandı. Python 3.11 ve 3.12 işlerinin her ikisinde paket kurulumu, Ruff lint, pytest, branch coverage eşiği ve kaynak/wheel paket oluşturma adımları başarılıdır.
