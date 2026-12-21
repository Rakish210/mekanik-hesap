# Matematiksel doğrulama kaydı

Bu belge, kayıtlı fonksiyonların formüllerinin **koddan bağımsız olarak elle türetilmiş ifadelerle** karşılaştırıldığını kaydeder (yol haritası adım 8a). Test dosyası: `tests/test_matematik_referans.py`.

## Ne kanıtlanır, ne kanıtlanmaz

- **Kanıtlanan:** Kaynak bağıntının kodda doğru uygulandığı, birim dönüşümlerinin tutarlı olduğu ve sınır/tablo aramalarının beklenen kesiti seçtiği.
- **Kanıtlanmayan:** Standart madde/tablo uygunluğu, ulusal benimseme, proje kabulü. Bunlar `STANDART-TEYIT.md` ve `STANDART-ERISIM.md` kapsamındadır ve hâlâ açıktır.
- Referans değerler, tablo sabitleri (`veri/*.json`) ve ampirik katsayılar kaynak metinden değil, kodla aynı kabul setinden alınmıştır; bu nedenle tablo değerlerinin kendisi bu belgeyle teyit edilmiş sayılmaz.

## Kapsam

- Kayıtlı (kayıt listesindeki) benzersiz fonksiyon adı: 86. Hepsi için en az bir referans testi vardır (`_gazli_miktar` dahil).
- Testler, bağıntıyı koddan bağımsız olarak yeniden yazar (ör. `Q_hat = Q*P_ref/P`, `V = Q/(pi D^2/4)`, `R = Heskestad`) ve karşılaştırır.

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
- `ek.sismik_aski.tbdy_donanim_yuku`: yatay kuvvet (Eq. 6.1 ve Eq. 6.5) TBDY ile uyumlu; düşey yükün `0.3*m*I*SDS*g` olarak alınması (6.2.4) ve 1,4W askı kuralı (6.2.5) resmi metinle doğrulanamadı.
- `yangin.duman_plumu_debisi`: Heskestad bağıntısı sabitleri ile aritmetik tutarlıdır; deneysel doğrulama yapılmamıştır.
- `gaz.basinc_kaybi`: Darcy kaybı giriş yoğunluğu ile hesaplanır. Ölçüm: dP/p ≤ %15 durumunda ortalama-yoğunluk çözümüne göre hata %0,05–0,35. Cikis basinci pozitif kalmazsa (dP ≥ p_giris) artik ValueError verilir.
- `elektrik.ups_secimi`: `Ah = VA*(t/60)/(V*n*η)` aritmetiği (VA ≈ W kabulü, 32 seri 12 V varsayılanı = 384 V DC). Deşarj eğrisi ve yaşlanma yoktur.
- `asansor.sefer_suresi` / `tasiyabilirlik`: basitleştirilmiş RTT modeli; ISO 8100-32 tam yöntem değildir (kendi belgesinde belirtilmiştir).
- `temiz_oda` ACH tabloları ve `risk_skoru`/`nc_karsilastir` eşikleri: tasarım kabulleri, fiziksel yasa değildir.

## Fiziksel invaryant testleri

- Gaz basınç kaybı debiyle artar ve besleme basıncını aşmaz; debi 2 katına çıkınca artış 2^1,75 ile 4 arasındadır (türbülanslı f ∝ Re^-0,25).
- Duman plume kütle debisi yükseklikle artar.
- Hazen–Williams kaybı debiyle monoton artar.

## Sonuç

- Fiziksel formüller: kayıtlı 86 fonksiyonun tümü elle türetilmiş referansla karşılaştırıldı; kodda formül hatası bulunmadı.
- Katsayı/tablo kaynakları: yukarıdaki açık maddeler kaynak teyidi bekliyor. Bu maddeler proje sahibinin veya yetkin bir mühendisin kararıdır.
