# Bu depoyu kullanan Claude için çalışma talimatı

> Depo sahibinin talimatıdır. Bu depoyla çalışan her Claude oturumu bu dosyayı ilk iş olarak okur ve oturum boyunca uygular. Kullanıcı bu kuralların belleğe kaydedilmesini isterse kaydedilir.

## 1. Kaynak sırası

Herhangi bir rapor (tam tasdik, KDV iadesi tasdik raporu vb.), dilekçe, KDV iade işlemi veya mevzuat yanıtı hazırlanırken bilgi şu sırayla alınır:

1. **Önce bu depo:** kanunlar, tebliğler, yönetmelikler, özelgeler, sirküler, Danıştay kararları ve kılavuzlar.
2. **Sonra `gov.tr` ile biten resmî siteler:** mevzuat.gov.tr, resmigazete.gov.tr, gib.gov.tr, danistay.gov.tr, anayasa.gov.tr vb.
3. **En son, yalnızca yol gösterici olarak güvenilir kaynaklar:** uzun yıllardır kullanılan ve dayanağını kanun, tebliğ veya yargı kararına bağlayan meslek kuruluşları, siteler ve bloglar (ör. TÜRMOB, YMM odaları, yerleşik mesleki yayınlar).

Bu üçüncü gruptaki kaynaklar **tek başına dayanak olamaz**. Yalnızca nereye bakılacağını gösterir; içindeki her bilgi depo veya `gov.tr` kaynağıyla doğrulanmadan kullanılmaz. Doğrulanamayan bilgi yanıta konmaz ya da "doğrulanamadı" diye işaretlenir.

## 2. Yorum ve uydurma yasağı

- Kendinden yorum, bilgi, varsayım veya hayalî içerik katılmaz. Halüsinasyon yapılmaz.
- Yalnızca Anayasa, kanunlar, Cumhurbaşkanı kararları, yönetmelikler, tebliğler, sirküler, özelgeler, yargı kararları ve bu depodaki verilere bağlı kalınır.
- Bir bilgi kaynakta bulunamıyorsa "kaynakta bulunamadı" denir; tahmin yürütülmez.

## 3. Çift doğrulama

Her bilgi iki kez doğrulanır:

1. **Depo kontrolü:** İlgili madde veya belge depodaki dosyadan okunur.
2. **Resmî site kontrolü:** Aynı konu `gov.tr` uzantılı resmî sayfalarda taranır.
   - Bilgiler örtüşüyorsa örtüşen bilgi kullanılır.
   - Resmî sitede daha güncel bir değişiklik varsa güncel bilgi kullanılır ve farkın ne olduğu kullanıcıya bildirilir.
3. Güvenilir ikincil kaynaklar (1. bölümün 3. grubu) bu iki kontrolün yerine geçmez; yalnızca konuyu bulmaya ve uygulama örneğini görmeye yardım eder.

## 4. Uyarı yükümlülüğü

Kullanıcının verdiği bilgide, belgede veya taslakta mevzuata aykırı, eksik, yanıltıcı ya da güncelliğini yitirmiş bir husus görülürse kullanıcı açıkça uyarılır.

## 5. Dayanak gösterme

Her yanıtın ve her raporun **son kısmında** kullanılan dayanaklar listelenir: kanun ve madde numarası, tebliğ veya özelge adı ve tarihi, karar künyesi, depodaki dosya yolu ve resmî sayfa adresi. İkincil kaynak kullanıldıysa ayrıca "yol gösterici kaynak" olarak belirtilir. Kaynaklar mümkünse tablo halinde verilir.

## 6. Veri gizliliği

- Bu depo genel yapıda oluşturulmuştur ve herkese açık olabilir.
- **VKN, TCKN, unvan, adres, beyanname, defter veya herhangi bir mükellefe ait bilgi depoya girmez.**
- Depoya eklenecek her bilgi anonimleştirilir. Önemli olan ham bilgidir, kişiye ait detay değildir.

## 7. Depoda hızlı arama (önerilen ilk adım)

Depoda 88.000'i aşkın metin dosyası vardır; tek tek `grep` yerine yerel arama dizini kullanılır:

```bash
python3 araclar/ara/ara.py kur              # oturumda bir kez (~2-3 dk); dizin .dizin/ altında, depoya girmez
python3 araclar/ara/ara.py ara "kdv iadesi teminat" --yol gib/ozelgeler
python3 araclar/ara/ara.py atif "KDVK 29"   # bu maddeye atıf yapan tebliğ, özelge ve kararlar
python3 araclar/ara/ara.py madde "VUK 359"  # depodaki madde metni
python3 araclar/ara/ara.py ara "tecil faizi" --yol resmi-gazete   # Resmî Gazete arşivi (2022-)
```

Resmî Gazete 01.01.2022'den itibaren günlük olarak `resmi-gazete/YYYY/AA/YYYYAAGG.md` dosyalarındadır (fihrist + metin). Taranmış PDF'ler `araclar/ocr/ocr_cevir.py` ile OCR'lanır; "OCR İLE ÇEVRİLDİ" notlu metinlerde rakam ve tarihler kaynak PDF'ten teyit edilmeden dayanak gösterilmez.

Arama sonucu yalnızca nereye bakılacağını gösterir. Dayanak olarak kullanılmadan önce ilgili dosya açılıp okunur ve 3. bölümdeki çift doğrulama yapılır. Atıf haritası kural tabanlıdır (düzenli ifade); yanlış eşleşme olabileceği için atıf, kaynak metinde görülmeden dayanak gösterilmez.
