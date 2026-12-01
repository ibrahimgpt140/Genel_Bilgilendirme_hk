# Yerel arama ve atıf haritası

`ara.py`, depodaki tüm `.md` ve `.txt` dosyalarını SQLite FTS5 ile dizinler ve metinlerdeki kanun/madde/Danıştay karar atıflarını düzenli ifadelerle çıkarır. Yapay zekâ ya da dış hizmet kullanmaz; yalnızca Python 3 standart kütüphanesi gerekir.

| Komut | İşlev |
|---|---|
| `kur` | Dizini sıfırdan kurar (88 bin dosya ≈ 2-3 dk, ≈ 270 MB). |
| `kur --guncelle` | Yalnız yeni, değişen ve silinen dosyaları işler. |
| `ara "<ifade>" [-n 20] [--yol klasör] [--yil 2020-2026] [--kisa]` | BM25 sıralı tam metin arama; tırnak = tam ifade, `iade*` = önek, `veya` / `degil` işleçleri. |
| `atif "<hedef>" [--yol klasör]` | Hedefe atıf yapan belgeler: `"KDVK 29"`, `"3065 29"`, `"GVK gecici 67"`, `3065`, `"E2020/6223"`. |
| `madde "<kanun madde>"` | Depodaki madde dosyasını bulur ve metni yazar. |
| `atiflari <dosya>` | Bir belgenin içindeki tüm atıfları listeler. |
| `durum` | Belge/atıf sayıları ve en çok atıf alan maddeler. |

Türkçe karakter ve büyük/küçük harf duyarsızdır (İ/ı/I/i, ş/s, ğ/g, ç/c, ö/o, ü/u).

**Sınırlar.** Atıf çıkarma kural tabanlıdır: "Kanunun 29 uncu maddesi" gibi kanun adı geçmeyen ifadeler en yakın önceki kanuna bağlanır ve tırnak içi alıntılarda yanlış eşleşebilir. Atıf listesi araştırma başlangıcıdır; dayanak gösterilmeden önce kaynak metin okunur (bkz. `CLAUDE.md` 3. ve 7. bölüm). `.pdf`, `.doc`, `.xls` dosyaları doğrudan dizine girmez; Word, Excel ve PowerPoint dosyaları `araclar/donustur/office_md.py` ile yanlarına `<dosya>.md` olarak çevrildiği, taranmış PDF metinleri de `araclar/ocr/ocr_cevir.py` ile metne döküldüğü için aranabilir.

`.dizin/` klasörü `.gitignore`'dadır; dizin her makinede yerelde kurulur.
