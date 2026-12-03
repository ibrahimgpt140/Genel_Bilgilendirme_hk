# Günlük tarama denetimi

`denetle.py`, günlük mevzuat görevinin o gün depoya yazdıklarını denetler. **Hiçbir dosyayı değiştirmez**, yalnızca rapor üretir.
Her gün "Mevzuat tarama denetimi" zamanlanmış görevi tarafından çalıştırılır.

```
python3 araclar/denetim/denetle.py --tarih GG.AA.YYYY --cevrimici 40 --rapor /tmp/denetim.md
```

| Kontrol | Ne bakılır | Seviye |
|---|---|---|
| Görev çalıştı mı | O gün "Günlük mevzuat güncellemesi" commit'i var mı; aynı gün birden çok çalışma; yalnızca durum dosyası değişen boş commit | HATA / BİLGİ |
| Commit mesajı doğru mu | Mesajdaki "RG N gün", "GİB N kayıt", "KAYSİS N yeni" sayıları commit'teki dosyalarla tutuyor mu | UYARI |
| Betik hataları | `araclar/mevzuat/_durum.json`, `gib/_durum.json` içindeki hata sayısı ve son tarama tarihi | HATA |
| Dosya bütünlüğü | Bozuk Türkçe karakter, hata sayfası kaydedilmesi, boş/çok kısa metin, HTML artığı, eksik başlık satırları | HATA / UYARI |
| Künye doğruluğu | Belge başlığındaki RG tarih/sayısı Resmî Gazete fihristiyle aynı mı; yeni belgenin başlığı o günün fihristinde var mı; AYM esas/karar numarası dosya adıyla aynı mı | KRİTİK / UYARI |
| SGK KAYSİS | Çift kontrol sonucu, başlıktaki tarihin metinde geçmesi, `dizin.csv` ↔ dosya eşleşmesi, mükerrer kayıt | HATA / UYARI |
| OCR kalitesi | OCR'lı metinlerde okunur kelime oranı (%60 altı) | UYARI |
| Kişisel veri | T.C. kimlik no (sağlama algoritmasıyla) ve VKN; resmî yayında geçenler ayrıca sayılır | KRİTİK / BİLGİ |
| Dizin/README | GUNLUK-mevzuat.md'de anılan dosyalar var mı; README'deki "(N kayıt)" sayıları | HATA / UYARI |
| Resmî siteyle karşılaştırma | Yeni/değişen mevzuat.gov.tr metinlerinden örneklem yeniden indirilip karşılaştırılır; PDF'lerde SHA-256; RG günlerinde fihristteki her madde depoda var mı; son 7 günde depoda olmayan RG günü | KRİTİK / HATA / UYARI |

OCR geçmiş arşiv commit'lerinde binlerce dosya değiştiği için bunlardan en çok 300 dosyalık örneklem alınır (`--ornek-ocr`).
Depo `--filter=blob:none` ile klonlanmışsa gereken dosyalar toplu indirilir.
