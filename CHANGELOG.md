# Changelog

## Unreleased

- Yol haritasi adim 8b: gaz basinc kaybi cikis basinci pozitif kalmazsa ValueError verir (onceden imkansiz sonuc donuyordu); yaklasimin hatasi mean-yogunluk cozumune gore olculdu (%0,05-0,35). `fan_guc_duzeyi` birimi belgelendi (m3/h ve m3/s esdegeri). Dogrulama belgelerindeki sayilar ve yollar 86 benzersiz fonksiyona gore duzeltildi; fiziksel invaryant testleri eklendi.
- Yol haritasi adim 8a: 86 kayitli fonksiyon icin elle turetilmis formul referans testleri (`tests/test_matematik_referans.py`) ve `docs/MATEMATIK-DOGRULAMA.md`. Fiziksel kontroller (Colebrook, su ozellikleri, doyma basinci, mesafe) bagimsiz olarak yapildi; kodda formul hatasi bulunmadi. Katsayi/tablo kaynak teyidi acik birakildi.
- Standart erisim kaydi `docs/STANDART-ERISIM.md`: TBDY 2018 Tablo 6.2 (20/20 satir) kopya metinle birebir eslesti; ASHRAE 62.1-2025 Addendum a etkisiz (kodda kullanilmayan supermarket satiri); ucretli/erisilemeyen standartlar acikca listelendi. Standart teyidi yapilmadi.
- Yol haritasi adim 7e: dil politikasi `docs/DIL.md` ile tanimlandi (public API ASCII Turkce adlar; hata mesajlari ve docstring'ler Turkce). Kullanim ornekleri `docs/kullanim.md` icinde; `tests/test_kullanim_belgeleri.py` ornekleri doctest ile calistirir. `mkdocs.yml` ve `README.md` bu sayfalara baglandi.
- Yol haritasi adim 7d: sabit tablolar koddan `mekanik_hesap/veri/*.json` dosyalarina tasindi (`NC_HEDEF`, `ASKI_MESAFE`, `TBDY_TABLO_6_2`, `_TRAFO`, `_KESIT_AKIM`, `_ANMA`, `CIHAZ_DEBI`, `_RHO`, `YAKIT_KATSAYI`, `FAKTOR_METAVERISI`, `SEHIR_KOORD`, `SINIF_KATSAYI`). Yukleyici `mekanik_hesap/_veri.py`; degerler tipleri dahil birebir ayni (dogrulandi). `units.py` donusum sabitleri kodda kaldi. `veri/*.json` paket verisi olarak wheel'e eklendi.
- Yol haritasi adim 7c: `elektrik/__init__.py` (703 satir) konu bazli alt modullere bolundu: `kablo.py`, `koruma.py`, `guc.py`. Tum 27 public fonksiyon `mekanik_hesap.elektrik` altindan hala erisilebilir; davranis degismedi. Birim taban dosya yollari guncellendi (29 kayit tasindi, yeni ihlal yok).

- Yol haritasi adim 7b: `mekanik_hesap.gas` kullanimdan kaldirildi. Paket artik `gas`'i yuklemez (`mekanik_hesap.gas` alani ve `__all__` girdisi kaldirildi); `import mekanik_hesap.gas` DeprecationWarning uretir ve 0.3'te silinecektir. Kullanim `mekanik_hesap.gaz` olmalidir.

- Yol haritasi adim 7a: ruff kural seti `E, F, W, B, I, SIM, UP` olarak genisletildi; ihlaller duzeltildi (yuzde-bicimleme f-string'e, kullanilmayan importlar kaldirildi). Mesajlar degismedi.

- Kapsam (yarim kalan): hvac/isitma, ek/lejyonella, su/sihhi, water icin formul ve dogrulama testleri (tests/test_kalan_kapsam.py). Bu dort modul %91-99 kapsama ulasti; toplam kapsam %94.
- Yarim kalan isaret tutarlilastirildi: can ve saglik guvenligiyle ilgili asansor, basincli hava, baca cekisi, lejyonella, havuz, sihhi tesisat ve duman kontrolu iceren hvac/havalandirma modulleri de `DOGRULAMA_DURUMU = "dogrulanmamis"` ile isaretlendi (toplam 13 modul).

- Kapsam: `hvac/havalandirma` (%75 -> %95), `hvac/iklimlendirme` (%74 -> %90), `elektrik` (%81 -> %88) icin formul ve dogrulama dallari testleri eklendi (tests/test_hvac_kapsam.py, tests/test_elektrik_kapsam.py). Toplam kapsam %92.
- Modul bazli coverage esigi %70'ten %80'e yukseltildi (en dusuk modul artik %83).

## 0.2.0

- Surum numarasi 1.0.0'dan 0.2.0'a cekildi: `1.0.0` kararli API ve dogrulanmis hesap garantisi ima ederdi; 88 fonksiyonun 0'i standart maddesiyle teyitli degil (bkz. docs/DURUM.md). Onceki 1.0.0 etiketi yayimlanmamis bir paket surumuydu ve geriye donuk olarak degistirilmedi.
- `py.typed` isaretcisi eklendi; tip bilgisi kullanicilara iletilir.
- Dokumantasyon: `mkdocs.yml` ile API referansi (mkdocstrings); CI'da `mkdocs build --strict`.
- `CONTRIBUTING.md` ve `SECURITY.md` eklendi.
- `.github/workflows/release.yml`: `vX.Y.Z` etiketiyle surum dogrulamasi, kontroller, dagitim denetimi (`twine check`) ve GitHub release olusturma. PyPI yayimi bilincli olarak kapsam disinda birakildi.
- `.gitignore` uretilen artefaktlari (coverage, dist, cache, site) kapsar.
- Adim 1-5 (yol haritasi) ve yapilmayan P2 maddeleri tamamlandi.

## Unreleased

- Yol haritasi adim 5: birim sistemi karari `docs/BIRIM-SISTEMI.md` ile kaydedildi (sonek konvansiyonu; pint reddedildi). `scripts/birim_denetimi.py` yeni birim soneksiz public parametreleri CI'da reddeder; eski ~230 kayit `docs/birim-taban.txt` ile dondurulmustur.

- Yol haritasi adim 4: dokumanlar `docs/` altina tasindi (KATALOG, STANDART-TEYIT, IZLENEBILIRLIK-MATRISI, *-INCELEME). Tum referanslar guncellendi.
- `docs/DURUM.md` `scripts/durum_raporu.py` ile katalog, fonksiyon ve isaretli modul sayilarindan uretilir; katalog basligindaki sayilar madde sayisiyla dogrulanir. README'deki elle yazilmis sayilar kaldirildi (eski '211 fonksiyon' tahmini yerine olculen 213). CI `--check` ile guncelligi denetler.

- Yol haritasi adim 3: dogrulama yardimcilari `mekanik_hesap/_dogrulama.py` icinde toplandi (sonlu_sayi, pozitif, negatif_olmayan, tam_sayi, pozitif_tam_sayi, sonuc_sonlu, sonuc_kontrol). yangin ve elektrik modullerindeki kopyalar kaldirildi; davranis korundu.
- `hvac.isitma.isi_kaybi_mahal` artik sonluluk ve negatiflik kontrolu yapiyor (daha once NaN/negatif girdiyi sessizce kabul ediyordu).
- Yol haritasi adim 3 (tamamlama): tum satir ici `math.isfinite` kontrolleri (14 modul, 64 yer) `_dogrulama.sonlu_hepsi` cagrisina tasindi. Mesajlar ilgili hesap baglamina gore korunmustur; hata tipi ValueError olarak kalmistir.
- `ek/yakit_tuketim.py` icindeki kullanilmayan type-ignore yorumu kaldirildi.

- Yol haritasi adim 1 (P0):
  - Guvenlik-kritik modullere (yangin, medikal, elektrik, temiz_oda, ek/sismik_aski, gaz) `DOGRULAMA_DURUMU = "dogrulanmamis"` isareti eklendi.
  - Dogalgaz hiz katsayisi (`gaz.hbk_hiz`, `boru_capi`) fiziksel turetmeyle hesaplanir hale getirildi: V = K0*(p_ref/P)*(T_gaz/T_ref)*Q/D^2. Varsayilan (p_ref=1,01325 bar, T_ref=0 C, T_gaz=15 C) muhafazakar 378,04 katsayisini verir; onceki davranis korunur. Q 15 C referansliysa `t_ref_c=15` (katsayi 358,36) kullanilir. Karar: hiz sinir kontrolunde muhafazakar taraf secildi.
  - Varsayilan tasarim degerleri (ornek: yangin C_CELIK=120, jokey orani %1) API'yi bozmamak icin korundu; kullanimda RuntimeWarning uyarisi zaten verilir.
  - `hvac/isitma.py` icindeki `_SU_OMZGUL_ISI` birim yorumu duzeltildi (kWh/m3K).

- CI'a Ruff lint, %85 branch coverage esigi ve source/wheel paket derleme kontrolleri eklendi.
- Geliştirme bagimliliklari ve test komutlari README/pyproject.toml ile eslestirildi.
- README'deki dogalgaz modulu tanimi, standart teyit durumunu abartmayacak sekilde duzeltildi.

- Yagmur suyu boru capi tablosu ust siniri asildiginda varsayilan DN 250 sonucu
  uretmek yerine acik hata verir; tablo siniri testlerle guvenceye alindi.
- Colebrook/Reynolds fonksiyonlarinda gecersiz fiziksel girdiler ve sonlu olmayan
  sayilar reddedilir; iterasyon siniri asildiginda yakinsamama hatasi bildirilir.
- Dogalgaz hizi ve basin kaybi hesaplarinda basinc, puruzluluk ve yerel kayip
  katsayilarinin dogrulamasi sikilastirildi.
- Baca cekisi hesabina mutlak sicaklik ve sonlu giris kontrolleri eklendi.
- README, katalog durumu ve standart teyit belgesi muhendislik kullanim sinirlarini
  daha acik ifade edecek sekilde guncellendi.

## 1.0.0

- gas/gaz modulleri birlestirildi: tek kaynak `mekanik_hesap/gaz/`.
  `mekanik_hesap.gas` geriye uyumluluk shim olarak korundu.
- KATALOG.md: Dogalgaz satiri tek modul olarak guncellendi.
- README.md: Ilk kanitli modul referansi `gaz/` olarak duzeltildi.
- CI/CD: GitHub Actions test workflow eklendi (.github/workflows/tests.yml).
- Versiyon 0.1.0 -> 1.0.0.

## 0.1.0

- 126 hesap, 15 kategori (`KATALOG.md`).
- 196 test (`tests/`, `unittest discover` ile yesil).
- Paket dagitimi: `pyproject.toml` (setuptools), `pip install -e .`.
