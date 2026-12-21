# Matematiksel doğrulama kaydı

Bu belge, kayıtlı fonksiyonların formüllerinin **koddan bağımsız olarak elle türetilmiş ifadelerle** karşılaştırıldığını kaydeder (yol haritası adım 8a). Test dosyası: `tests/test_matematik_referans.py`.

## Ne kanıtlanır, ne kanıtlanmaz

- **Kanıtlanan:** Kaynak bağıntının kodda doğru uygulandığı, birim dönüşümlerinin tutarlı olduğu ve sınır/tablo aramalarının beklenen kesiti seçtiği.
- **Kanıtlanmayan:** Standart madde/tablo uygunluğu, ulusal benimseme, proje kabulü. Bunlar `STANDART-TEYIT.md` ve `STANDART-ERISIM.md` kapsamındadır ve hâlâ açıktır.
- Referans değerler, tablo sabitleri (`veri/*.json`) ve ampirik katsayılar kaynak metinden değil, kodla aynı kabul setinden alınmıştır; bu nedenle tablo değerlerinin kendisi bu belgeyle teyit edilmiş sayılmaz.

## Kapsam

- Kayıt listesi 89 bölüm başlığından oluşur: 88 herkese açık hesap giriş noktası ve 1 özel yardımcı (`_gazli_miktar`). Bunlar modül yolu ile ayrıldığında 88 hedef giriş noktası vardır; kısa fonksiyon adları tekrar edebildiği için 86 benzersiz kısa ad bulunur. Her benzersiz kısa ad için en az bir elle türetilmiş referans testi vardır.
- Testler, bağıntıyı koddan bağımsız olarak yeniden yazar (ör. `Q_hat = Q*P_ref/P`, `V = Q/(pi D^2/4)`, `R = Heskestad`) ve karşılaştırır.

## Medikal gaz hesapları — elle türetilmiş referanslar

Bu bölüm, `mekanik_hesap/medikal/__init__.py` içindeki altı hesap girişinin yalnızca kodda uygulanan basit bağıntılarını matematiksel açıdan kontrol eder. Referanslar yayımlı HTM/ISO sayısal örneği değildir; tasarım kabullerini veya mevzuat uygunluğunu doğrulamaz.

| Fonksiyon | Girdi örneği | Elle türetilmiş sonuç | Kontrol |
|---|---|---|---|
| `oksijen_debi` | `[(10, 2), (20, 1)], f=0,3` | `(10×2 + 20×1)×0,3 = 12 L/dk` | Aritmetik uyumlu |
| `manifold_ihtiyaci` | `10 m³/gün, 7 gün, 50 L, 200 bar` | `V=70 m³; V_tüp≈0,05×200=10 m³; ceil(70/10)=7 tüp` | İdeal gaz / 1 bar referanslı kaba hacim kabulüyle uyumlu |
| `vakum_kapasitesi` | `10 priz, 40 L/dk/priz, f=0,3` | `10×40×0,3 = 120 L/dk` | Aritmetik uyumlu |
| `medikal_hava_debisi` | `10 priz, 50 L/dk/priz, f=0,3` | `10×50×0,3 = 150 L/dk` | Aritmetik uyumlu |
| `medikal_boru_capi` | `Q=60 L/dk=0,001 m³/s, v=8 m/s` | `d=√(4×0,001/(π×8))=12,6156626101 mm` | Sabit sayısal referansla uyumlu |
| `zon_vana` | `45 priz, azami 20 priz/zon` | `ceil(45/20)=3 zon` | Tamsayı paketleme hesabı uyumlu |

**Varsayılan kullanım güvenliği:** Oksijen/vakum/medikal hava eşzamanlılıkları; manifold otonomisi ve tüp kabulleri; boru hızı; zon başına priz sınırı kullanıcı tarafından verilmezse artık RuntimeWarning oluşur. Değerler bu aşamada aritmetik geriye uyumluluk için korundu; uyarı, bunların HTM/ISO/TSE normatif değeri olduğunu göstermez.

**Fiziksel uygulama sınırı:** Manifold hesabı gerçek gaz sıkıştırılabilirliği (`Z`), dolum sıcaklığı, mutlak/gösterge basınç ayrımı ve kullanılabilir artık basıncı içermez. Boru çapı bağıntısı, debinin gerçek hat basıncı/sıcaklığı koşullarına ait hacimsel debi olduğunu varsayar; normal koşullarda verilen debiyi hatta dönüştürmez ve basınç kaybı hesaplamaz. Diğer debi fonksiyonlarında birim priz debileri ile `f=0,3` katsayısı salt giriş varsayımlarıdır.

**Sonuç:** Altı fonksiyonun basit aritmetik/formül uygulaması örnek girdilerinde tutarlıdır. Bu, yayımlı normatif bir örnekle bağımsız doğrulama değildir; HTM 02-01:2026 Part A, ISO 7396-1'in geçerli baskısı/değişiklikleri ve Türkiye'deki TS/TS EN benimsemesi madde/tablo bazında henüz incelenmemiştir. Ayrıntılı varsayım ve standart sınırları için `STANDART-TEYIT.md` içindeki medikal gaz kaydına bakın.

## Yangın mevzuatı sayısal dönüşümleri — BYKHY

Bu karşılaştırma, resmî konsolide BYKHY hükümlerinin ön hesapta kullanılan birim dönüşümlerini kontrol eder; TS EN 12845/671 ürün ve sistem tasarımını doğrulamaz.

| Kaynak hükmü | Bağımsız dönüşüm | Kod karşılığı |
|---|---|---|
| Madde 95(2): en az 1900 L/dk | 1900 × 60 / 1000 = 114 m³/h | `hidrant_hatti` varsayılan tasarım debisi 1900 L/dk; daha düşük değer reddedilir |
| Madde 95(2): hidrant çıkışında 700 kPa | 700000 / (1000 × 9,80665) = 71,3801349 mSS | `_HIDRANT_ARTIK_MIN_MSS`; daha düşük artık basınç girdisi reddedilir |
| Madde 95(5): ring olmayan boru en az 100 mm | Asgari çap doğrudan 100 mm | Tek-hat/ring olmayan ön hesapta daha küçük çap reddedilir; ring sistem hesabı kapsam dışıdır |
| Madde 92(7): yalnız çevre hidrant sistemi 1900 L/dk × 90 dk | 114 m³/h × 1,5 h = 171 m³ | `su_deposu(114, 90)` |
| Madde 7(12) kapsamındaki dış hidrant: 5700 L/dk × 60 dk | 342 m³/h × 1 h = 342 m³ | `su_deposu(342, 60)` |

**Sınırlar:** BYKHY Madde 92(3) depo süresini tehlike sınıfına göre 30/60/90 dakika belirler; fonksiyon bu sınıfı seçmez. Madde 92(4)-(5) çoklu sulu sistemlerin birlikte debi ve hidrolik hesapla değerlendirilmesini ister; basit `Q×t` fonksiyonu sistemlerin debilerini birleştirmez. Madde 93'teki pompa eğrisi ve yedeklilik koşulları, Madde 94'teki hortum tipine göre yangın dolabı basınç/debileri, Madde 96(5)'teki TS EN 12845 tasarım şartı da bu aritmetik testlerin kapsamı değildir. Bu nedenle sayısal dönüşümün doğrulanması tüm yangın sisteminin mevzuata uygun olduğu anlamına gelmez. Kaynak ve madde açıklamaları `STANDART-TEYIT.md` içindedir.

## Fiziksel temel kontrolleri (bağımsız çözümlerle)

| Büyüklük | Kod | Referans | Sonuç |
|---|---|---|---|
| Colebrook f (Re=1e5, eps/D=1e-4) | 0.018514 | Colebrook artığı ≈ 0 (elle çözüm) | Uyumlu. Haaland 0.018265 (%1,3 fark, beklenen). |
| Su yoğunluğu 20 °C | 998.21 kg/m3 | Literatür ~998.2 | Uyumlu |
| Su dinamik viskozite 20 °C | 1.002 mPa·s | Literatür 1.002 | Uyumlu |
| Su doyma basıncı 20 °C / 100 °C | 2.339 / 101.42 kPa | Literatür 2.339 / 101.42 | Uyumlu |
| Ankara–İstanbul kuş uçuşu | 349.5 km | Haversine (yaklaşık koordinatlarla) | Uyumlu |

## Açık kalan fiziksel/kaynak kararları (değiştirilmedi)

Bu maddelerde kod matematiksel olarak tutarlıdır ama **katsayının kaynağı teyit edilmemiştir**; değer değişikliği bir mühendislik kararı gerektirir:

- `gurultu.fan_guc_duzeyi`: `LwA = 10log Q + 20log P - 8` (Q m3/h, P Pa). Birim açıkça belgelendi; m3/s eşdeğeri `10log Q_m3s + 20log P + 27,56`. Sabit ampirik; kaynak katalog teyidi açık.
- `gaz.konsol_pmax`: `885*A*D/(L*EF)` sabiti (885) kaynağı teyit edilmemiş.
- `elektrik.kablo_kesit` / `_KESIT_AKIM`: tablo değerleri (ör. 10 mm² → 46 A) IEC 60364-5-52 Tablo B.52.4 ile karşılaştırılmadı; erişilemediği için kaynak teyidi yapılmadı.
- `ek.sismik_aski.tbdy_donanim_yuku`: AFAD'ın resmî TBDY 2018 PDF'i, Bölüm 6 basılı sayfa 104 ve 106–107 ile karşılaştırıldı. Denklem 6.1 `F_ie=m_e*A_ie*B_e/R_e`, Denklem 6.5 alt sınırı `0.3*m_e*I*S_DS*g`, Madde 6.2.4 düşey eşdeğer yük büyüklüğü ve Madde 6.2.5 askı tipi bağlantı için `1.4W` kuralı kodla eşleşir. Tablo 6.2'deki 20 `Be/Re` çifti JSON verisiyle birebir karşılaştırıldı ve testle sabitlendi. Ancak `A_ie` bina analizinden alınan girdidir; bağlantı/ankraj kapasitesi, yük yolu ve 6.3 göreli yerdeğiştirme tahkiki kodda yoktur. `bina_onem` ve donanım türünün açık seçilmesi gerekir; belirtilmezse kod artık varsayılan uyarısı verir. Bu nedenle formül/table match = tamamlandı; tüm modülün TBDY/uygulama uygunluğu = açık.
- `yangin.hidrant_hatti` ve `yangin.su_deposu`: BYKHY Madde 92(3),(7) ve 95(2),(5)'teki debi/süre/basınç/çap hükümlerinin birim dönüşümleri kod ve testlerle karşılaştırıldı. Bu karşılaştırma hidrolik ağ, ring sistem, pompa eğrisi/yedekliliği, tehlike sınıfı veya sprinkler/dolap/ajan tasarımını doğrulamaz.
- `yangin.duman_plumu_debisi`: Heskestad bağıntısı sabitleri ile aritmetik tutarlıdır; deneysel doğrulama yapılmamıştır.
- `gaz.basinc_kaybi`: Darcy kaybı giriş yoğunluğu ile hesaplanır. Ölçüm: dP/p ≤ %15 durumunda ortalama-yoğunluk çözümüne göre hata %0,05–0,35. Çıkış basıncı pozitif kalmazsa (dP ≥ p_giris) artık ValueError verilir.
- `elektrik.ups_secimi`: `Ah = VA*(t/60)/(V*n*η)` aritmetiği (VA ≈ W kabulü, 32 seri 12 V varsayılanı = 384 V DC). Deşarj eğrisi ve yaşlanma yoktur.
- `asansor.sefer_suresi` / `tasiyabilirlik`: basitleştirilmiş RTT modeli; ISO 8100-32 tam yöntem değildir (kendi belgesinde belirtilmiştir).
- `temiz_oda` ACH tabloları ve `risk_skoru`/`nc_karsilastir` eşikleri: tasarım kabulleri, fiziksel yasa değildir.

## Fiziksel invaryant testleri

- Gaz basınç kaybı debiyle artar ve besleme basıncını aşmaz; debi 2 katına çıkınca artış 2^1,75 ile 4 arasındadır (türbülanslı f ∝ Re^-0,25).
- Duman plume kütle debisi yükseklikle artar.
- Hazen–Williams kaybı debiyle monoton artar.

## Sonuç

- Elle türetilmiş referans test kapsamı: 86 benzersiz kısa fonksiyon adının tümü karşılaştırıldı. Bu test kapsamı, 88 kamuya açık hedef giriş noktasının her birinin aynı standartta/sahada doğrulandığı veya 88 hedefin her biri için bağımsız yayımlanmış sayısal örnek bulunduğu anlamına gelmez.
- Yayımlı/harici kaynakta sayısal örnekle ayrıca karşılaştırıldığı kayıtlı hedef sayısı `STANDART-TEYIT.md` içinde 7/88'dir. Standart madde/baskı teyidi 0/88'dir.
- Katsayı/tablo kaynakları: yukarıdaki açık maddeler kaynak teyidi bekliyor. Bu maddeler proje sahibinin veya yetkin bir mühendisin kararıdır.
