# Değişiklik günlüğü

## Henüz yayımlanmamış

- Paket yapısı: Kullanımdan kalkmış `mekanik_hesap/gas/` klasörü tamamen kaldırıldı; doğalgaz hesaplarının tek modülü `mekanik_hesap/gaz/` olarak kaldı.
- Elektrik hesapları `elektrik_hesap/` klasörüne, `mekanik_hesap/` ile aynı seviyeye taşındı. Dışa aktarılan API yolu `elektrik_hesap`; eski `mekanik_hesap.elektrik` paketi kaldırıldı.


- Yol haritası adım 8b: Gaz basınç kaybı hesabı, çıkış basıncı pozitif kalmazsa ValueError verir (önceden imkânsız sonuç dönüyordu); yaklaşımın hatası ortalama yoğunluk çözümüne göre ölçüldü (%0,05-0,35). `fan_guc_duzeyi` birimi belgelendi (m3/h ve m3/s eşdeğeri). Doğrulama belgelerindeki sayılar ve yollar 86 benzersiz fonksiyona göre düzeltildi; fiziksel değişmezlik testleri eklendi.
- Yol haritası adım 8a: 86 kayıtlı fonksiyon için elle türetilmiş formül referans testleri (`tests/test_matematik_referans.py`) ve `docs/MATEMATIK-DOGRULAMA.md`. Fiziksel kontroller (Colebrook, su özellikleri, doyma basıncı, mesafe) bağımsız olarak yapıldı; kodda formül hatası bulunmadı. Katsayı/tablo kaynak teyidi açık bırakıldı.
- Standart erişim kaydı `docs/STANDART-ERISIM.md`: TBDY 2018 Tablo 6.2 (20/20 satır) kopya metinle birebir eşleşti; ASHRAE 62.1-2025 Addendum a etkisiz (kodda kullanılmayan süpermarket satırı); ücretli/erişilemeyen standartlar açıkça listelendi. Standart teyidi yapılmadı.
- Yol haritası adım 7e: Dil politikası `docs/DIL.md` ile tanımlandı (public API için ASCII Türkçe adlar; hata mesajları ve docstring'ler Türkçe). Kullanım örnekleri `docs/kullanim.md` içinde; `tests/test_kullanim_belgeleri.py` örnekleri doctest ile çalıştırır. `mkdocs.yml` ve `README.md` bu sayfalara bağlandı.
- Yol haritası adım 7d: Sabit tablolar koddan `mekanik_hesap/veri/*.json` dosyalarına taşındı (`NC_HEDEF`, `ASKI_MESAFE`, `TBDY_TABLO_6_2`, `_TRAFO`, `_KESIT_AKIM`, `_ANMA`, `CIHAZ_DEBI`, `_RHO`, `YAKIT_KATSAYI`, `FAKTOR_METAVERISI`, `SEHIR_KOORD`, `SINIF_KATSAYI`). Yükleyici `mekanik_hesap/_veri.py`; değerler, tipleri dâhil, birebir aynı (doğrulandı). `units.py` dönüşüm sabitleri kodda kaldı. `veri/*.json` paket verisi olarak wheel'e eklendi.
- Yol haritası adım 7c: `elektrik/__init__.py` (703 satır) konu bazlı alt modüllere bölündü: `kablo.py`, `koruma.py`, `guc.py`. Tüm 27 public fonksiyon `elektrik_hesap` altından hâlâ erişilebilir; davranış değişmedi. Birim taban dosya yolları güncellendi (29 kayıt taşındı, yeni ihlal yok).

- Yol haritası adım 7b: `mekanik_hesap.gas` için kullanımdan kaldırma uyarısı eklendi; sonraki paket temizliğinde uyumluluk klasörü tamamen kaldırıldı. Doğalgaz API'si `mekanik_hesap.gaz` olarak kalır.

- Yol haritası adım 7a: Ruff kural seti `E, F, W, B, I, SIM, UP` olarak genişletildi; ihlaller düzeltildi (yüzde biçimleme f-string'e, kullanılmayan importlar kaldırıldı). Mesajlar değişmedi.

- Kapsam (yarım kalan): hvac/isitma, ek/lejyonella, su/sihhi, water için formül ve doğrulama testleri (`tests/test_kalan_kapsam.py`). Bu dört modül %91-99 kapsama ulaştı; toplam kapsam %94.
- Yarım kalan işaret tutarlılaştırıldı: can ve sağlık güvenliğiyle ilgili asansör, basınçlı hava, baca çekişi, lejyonella, havuz, sıhhi tesisat ve duman kontrolü içeren hvac/havalandırma modülleri de `DOGRULAMA_DURUMU = "dogrulanmamis"` ile işaretlendi (toplam 13 modül).

- Kapsam: `hvac/havalandirma` (%75 -> %95), `hvac/iklimlendirme` (%74 -> %90), `elektrik` (%81 -> %88) için formül ve doğrulama dalları testleri eklendi (`tests/test_hvac_kapsam.py`, `tests/test_elektrik_kapsam.py`). Toplam kapsam %92.
- Modül bazlı coverage eşiği %70'ten %80'e yükseltildi (en düşük modül artık %83).

## 0.2.0

- Sürüm numarası 1.0.0'dan 0.2.0'a çekildi: `1.0.0` kararlı API ve doğrulanmış hesap garantisi ima ederdi; 88 fonksiyonun 0'ı standart maddesiyle teyitli değil (bkz. `docs/DURUM.md`). Önceki 1.0.0 etiketi yayımlanmamış bir paket sürümüydü ve geriye dönük olarak değiştirilmedi.
- `py.typed` işaretçisi eklendi; tip bilgisi kullanıcılara iletilir.
- Dokümantasyon: `mkdocs.yml` ile API referansı (mkdocstrings); CI'da `mkdocs build --strict`.
- `CONTRIBUTING.md` ve `SECURITY.md` eklendi.
- `.github/workflows/release.yml`: `vX.Y.Z` etiketiyle sürüm doğrulaması, kontroller, dağıtım denetimi (`twine check`) ve GitHub release oluşturma. PyPI yayımı bilinçli olarak kapsam dışında bırakıldı.
- `.gitignore` üretilen artefaktları (coverage, dist, cache, site) kapsar.
- Adım 1-5 (yol haritası) ve yapılmayan P2 maddeleri tamamlandı.

## Henüz yayımlanmamış

- Yol haritası adım 5: Birim sistemi kararı `docs/BIRIM-SISTEMI.md` ile kaydedildi (sonek uzlaşımı; pint reddedildi). `scripts/birim_denetimi.py` yeni, birim soneki olmayan public parametreleri CI'da reddeder; eski yaklaşık 230 kayıt `docs/birim-taban.txt` ile dondurulmuştur.

- Yol haritası adım 4: Dokümanlar `docs/` altına taşındı (KATALOG, STANDART-TEYIT, IZLENEBILIRLIK-MATRISI, *-INCELEME). Tüm referanslar güncellendi.
- `docs/DURUM.md` `scripts/durum_raporu.py` ile katalog, fonksiyon ve işaretli modül sayılarından üretilir; katalog başlığındaki sayılar madde sayısıyla doğrulanır. README'deki elle yazılmış sayılar kaldırıldı (eski '211 fonksiyon' tahmini yerine ölçülen 213). CI `--check` ile güncelliği denetler.

- Yol haritası adım 3: Doğrulama yardımcıları `mekanik_hesap/_dogrulama.py` içinde toplandı (`sonlu_sayi`, `pozitif`, `negatif_olmayan`, `tam_sayi`, `pozitif_tam_sayi`, `sonuc_sonlu`, `sonuc_kontrol`). yangın ve elektrik modüllerindeki kopyalar kaldırıldı; davranış korundu.
- `hvac.isitma.isi_kaybi_mahal` artık sonluluk ve negatiflik kontrolü yapıyor (daha önce NaN/negatif girdiyi sessizce kabul ediyordu).
- Yol haritası adım 3 (tamamlama): Tüm satır içi `math.isfinite` kontrolleri (14 modül, 64 yer) `_dogrulama.sonlu_hepsi` çağrısına taşındı. Mesajlar ilgili hesap bağlamına göre korunmuştur; hata tipi ValueError olarak kalmıştır.
- `ek/yakit_tuketim.py` içindeki kullanılmayan type-ignore yorumu kaldırıldı.

- Yol haritası adım 1 (P0):
  - Güvenlik açısından kritik modüllere (yangın, medikal, elektrik, temiz_oda, ek/sismik_aski, gaz) `DOGRULAMA_DURUMU = "dogrulanmamis"` işareti eklendi.
  - Doğalgaz hız katsayısı (`gaz.hbk_hiz`, `boru_capi`) fiziksel türetmeyle hesaplanır hâle getirildi: V = K0*(p_ref/P)*(T_gaz/T_ref)*Q/D^2. Varsayılan (p_ref=1,01325 bar, T_ref=0 °C, T_gaz=15 °C) muhafazakâr 378,04 katsayısını verir; önceki davranış korunur. Q 15 °C referanslıysa `t_ref_c=15` (katsayı 358,36) kullanılır. Karar: hız sınırı kontrolünde muhafazakâr taraf seçildi.
  - Varsayılan tasarım değerleri (örnek: yangın C_CELIK=120, jokey oranı %1) API'yi bozmamak için korundu; kullanımda RuntimeWarning uyarısı zaten verilir.
  - `hvac/isitma.py` içindeki `_SU_OMZGUL_ISI` birim yorumu düzeltildi (kWh/m3K).

- CI'ye Ruff lint, %85 branch coverage eşiği ve source/wheel paket derleme kontrolleri eklendi.
- Geliştirme bağımlılıkları ve test komutları README/pyproject.toml ile eşleştirildi.
- README'deki doğalgaz modülü tanımı, standart teyit durumunu abartmayacak şekilde düzeltildi.

- Yağmur suyu boru çapı tablosu üst sınırı aşıldığında varsayılan DN 250 sonucu
  üretmek yerine açık hata verir; tablo sınırı testlerle güvenceye alındı.
- Colebrook/Reynolds fonksiyonlarında geçersiz fiziksel girdiler ve sonlu olmayan
  sayılar reddedilir; iterasyon sınırı aşıldığında yakınsamama hatası bildirilir.
- Doğalgaz hızı ve basınç kaybı hesaplarında basınç, pürüzlülük ve yerel kayıp
  katsayılarının doğrulaması sıkılaştırıldı.
- Baca çekişi hesabına mutlak sıcaklık ve sonlu giriş kontrolleri eklendi.
- README, katalog durumu ve standart teyit belgesi mühendislik kullanım sınırlarını
  daha açık ifade edecek şekilde güncellendi.

## 1.0.0

- gas/gaz modülleri birleştirildi: tek kaynak `mekanik_hesap/gaz/`.
  `mekanik_hesap.gas` geriye uyumluluk shim olarak korundu.
- KATALOG.md: Doğalgaz satırı tek modül olarak güncellendi.
- README.md: İlk kanıtlı modül referansı `gaz/` olarak düzeltildi.
- CI/CD: GitHub Actions test workflow eklendi (`.github/workflows/tests.yml`).
- Sürüm 0.1.0 -> 1.0.0.

## 0.1.0

- 126 hesap, 15 kategori (`KATALOG.md`).
- 196 test (`tests/`, `unittest discover` ile başarılı).
- Paket dağıtımı: `pyproject.toml` (setuptools), `pip install -e .`.
