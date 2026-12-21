# Katkıda bulunma

Bu depo mekanik tesisat hesapları içerir. Hesap hataları can ve mal güvenliğini etkileyebilir; bu nedenle katkılar aşağıdaki kurallara uymalıdır.

## Ortam kurulumu

```bash
pip install -e ".[dev]"
```

Araç sürümleri (`ruff==0.6.9`, `mypy==1.11.2`) pre-commit ile aynı tutulur; sürümü yükseltmeden önce her iki yer birlikte güncellenmelidir.

## Kontrolleri çalıştırma

Bir değişiklik göndermeden önce aşağıdaki komutlar yerel olarak geçmelidir:

```bash
ruff check mekanik_hesap tests scripts
ruff format --check mekanik_hesap tests
mypy
python scripts/durum_raporu.py --check
python scripts/birim_denetimi.py
coverage run -m pytest -q
coverage json -o coverage.json && python scripts/check_module_coverage.py
python -m build
```

`docs/DURUM.md` değiştiyse `python scripts/durum_raporu.py` ile yeniden üretin.

## Hesap eklerken / değiştirirken

1. **Standart kaynağı.** Her modül, dayandığı standardı dosya başında belirtir (örnek: `TS EN 12831`). Bilinmeyen standart uydurulmaz; `[STANDART-TEYIT]` yazılır.
2. **Kopyalama yok.** Harici sitelerden metin, tablo veya formül kopyalanmaz. Formül bağımsız bir kaynaktan (standart veya kaynak kitap) yeniden yazılır.
3. **Docstring ve birim.** Her public fonksiyonun docstring'i ve birimleri olmalıdır (Google stili).
4. **Test ve bağımsız referans.** Her hesap için en az bir test ve mümkünse bağımsız bir referans örneği bulunmalıdır.
5. **Birim soneki.** Birimli parametreler birim soneki taşır (`docs/BIRIM-SISTEMI.md`). Boyutsuz parametreler docstring'de "boyutsuz" olarak belirtilir.
6. **Doğrulama yardımcıları.** Girdi kontrolleri `mekanik_hesap/_dogrulama.py` içindeki yardımcılarla yapılır; satır içi `math.isfinite` kullanılmaz.
7. **Doğrulama durumu.** Standart teyidi tamamlanmamış bir modül `DOGRULAMA_DURUMU = "dogrulanmamis"` işaretiyle kalır. Standart teyidi tamamlanmadan bu işaret kaldırılmaz.

## Taban listeleri

- `docs/birim-taban.txt` (birim soneki olmayan eski parametreler) yalnızca **küçültülmelidir**. Yeni bir kayıt eklemek için gerekçe ve kod incelemesi gerekir. Taban `python scripts/birim_denetimi.py --update` ile yeniden yazılır.
- Taban dışı yeni bir birim ihlali CI'da hata verir.

## Sürüm

Sürüm numarası `pyproject.toml` içinde tutulur. Kararlı API garantisi verilmeden önce `1.0.0` etiketi kullanılmaz. Yayım, `vX.Y.Z` etiketi itilerek otomatik yapılır (`.github/workflows/release.yml`).

## Dil

Kullanıcıya dönük metinler (hata mesajları, docstring'ler ve dokümanlar) doğru Türkçe karakterlerle yazılır. Kod tanımlayıcıları ASCII olmalıdır; açıklama ve yorum metinlerinde Türkçe karakterler kullanılmalıdır.
