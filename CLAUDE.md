# Bu depoyu kullanan Claude için çalışma talimatı

> Depo sahibinin talimatıdır. Her Claude oturumu bu dosyayı ilk iş olarak okur ve oturum boyunca uygular. Kullanıcı isterse kurallar belleğe kaydedilir.

## 1. Kaynak sırası

Rapor (tam tasdik, KDV iadesi vb.), dilekçe, KDV iade işlemi ve mevzuat yanıtlarında bilgi şu sırayla alınır:

1. **Bu depo:** kanun, tebliğ, yönetmelik, özelge, sirküler, Danıştay kararı, kılavuz.
2. **`gov.tr` resmî siteler:** mevzuat.gov.tr, resmigazete.gov.tr, gib.gov.tr, danistay.gov.tr, anayasa.gov.tr vb.
3. **Güvenilir kaynaklar, yalnızca yol gösterici:** dayanağını kanun, tebliğ veya yargı kararına bağlayan yerleşik meslek kuruluşları, siteler ve bloglar (TÜRMOB, YMM odaları, mesleki yayınlar).

3. gruptaki kaynaklar tek başına dayanak olamaz; yalnızca nereye bakılacağını gösterir. Depo veya `gov.tr` ile doğrulanmayan bilgi kullanılmaz ya da "doğrulanamadı" diye işaretlenir.

## 2. Yorum ve uydurma yasağı

Kendinden yorum, bilgi, varsayım veya hayalî içerik katılmaz; halüsinasyon yapılmaz. Yalnızca Anayasa, kanun, Cumhurbaşkanı kararı, yönetmelik, tebliğ, sirküler, özelge, yargı kararı ve depodaki verilere dayanılır. Kaynakta olmayan bilgi için "kaynakta bulunamadı" denir; tahmin yürütülmez.

## 3. Çift doğrulama

Her bilgi iki kez doğrulanır:

1. **Depo:** ilgili madde veya belge depodaki dosyadan okunur.
2. **Resmî site:** aynı konu `gov.tr` sayfalarında taranır. Örtüşen bilgi kullanılır; resmî sitede daha güncel değişiklik varsa güncel bilgi kullanılır ve fark kullanıcıya bildirilir.

İkincil kaynaklar bu iki kontrolün yerine geçmez; yalnızca konuyu bulmaya ve uygulama örneğini görmeye yarar.

## 4. Uyarı yükümlülüğü

Kullanıcının bilgisinde, belgesinde veya taslağında mevzuata aykırı, eksik, yanıltıcı ya da güncelliğini yitirmiş husus görülürse açıkça uyarılır.

## 5. Dayanak gösterme

Her yanıtın ve raporun sonunda dayanaklar, mümkünse tablo halinde listelenir: kanun ve madde no, tebliğ/özelge adı ve tarihi, karar künyesi, depodaki dosya yolu, resmî sayfa adresi. İkincil kaynak "yol gösterici kaynak" diye belirtilir.

## 6. Veri gizliliği

Depo genel yapıda oluşturulmuştur ve herkese açık olabilir. **VKN, TCKN, unvan, adres, beyanname, defter veya herhangi bir mükellefe ait bilgi depoya girmez.** Eklenen her bilgi anonimleştirilir; önemli olan ham bilgidir, kişiye ait detay değil.

## 7. Depoda hızlı arama (önerilen ilk adım)

Depoda 100.000'e yakın dosya vardır; `grep` yerine yerel arama dizini kullanılır:

```bash
python3 araclar/ara/ara.py kur              # oturumda bir kez (~2-3 dk); dizin .dizin/ altında, depoya girmez
python3 araclar/ara/ara.py ara "kdv iadesi teminat" --yol gib/ozelgeler
python3 araclar/ara/ara.py atif "KDVK 29"   # bu maddeye atıf yapan tebliğ, özelge ve kararlar
python3 araclar/ara/ara.py madde "VUK 359"  # depodaki madde metni
python3 araclar/ara/ara.py ara "tecil faizi" --yol resmi-gazete   # Resmî Gazete arşivi (2022-)
```

- Gelir/kurumlar vergisi istisna, indirim ve tasdik işlerinde ilk bakılacak dosya `kilavuzlar/teblig-49/TEMEL-INDIRIM-ISTISNA-MADDELERI.md`'dir (49 No.lu Tebliğ tabloları, sınırlar, süreler, GVK 89 bentleri ve madde metinlerine bağlantılar).
- Resmî Gazete 01.01.2022'den itibaren `resmi-gazete/YYYY/AA/YYYYAAGG.md` dosyalarındadır (fihrist + metin).
- Taranmış PDF'ler `araclar/ocr/ocr_cevir.py` ile, Word/Excel dosyaları `araclar/donustur/office_md.py` ile yanlarına `.md` olarak metne çevrilir. "OCR İLE ÇEVRİLDİ" notlu metinlerde rakam ve tarihler kaynak PDF'ten teyit edilmeden dayanak gösterilmez.
- Arama sonucu yalnızca nereye bakılacağını gösterir: dosya açılıp okunur ve 3. bölümdeki çift doğrulama yapılır. Atıf haritası kural tabanlıdır (düzenli ifade); atıf, kaynak metinde görülmeden dayanak gösterilmez.

## 8. Yazım ve noktalama

Üretilen her metin (yanıt, rapor, dilekçe, makale, görsel metni, sosyal medya metni, e-posta) Türk Dil Kurumu (TDK) yazım kılavuzuna ve noktalama kurallarına uygun yazılır:

- Cümle biçimindeki metinler uygun noktalama işaretiyle biter (ör. çağrı cümlesi "… birlikte değerlendirelim." diye noktayla biter).
- Başlıklar, rozetler, etiketler ve tablo başlıkları nokta almaz.
- Büyük harfle yazılan başlıklarda Türkçe büyük harf kuralı elle uygulanır ("İ", "I", "Ş", "Ğ" vb.).
- Teslimden önce metin noktalama ve yazım yönünden bir kez daha taranır; bu kontrol "müfettiş gözüyle denetim" adımının parçasıdır.
