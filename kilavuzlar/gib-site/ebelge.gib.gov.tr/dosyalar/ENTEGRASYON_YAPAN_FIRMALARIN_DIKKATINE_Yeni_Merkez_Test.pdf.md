---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "Bilgi İşlem Sistem Entegrasyonu Yapan Mükelleflerin Dikkatine!"
kaynak: "https://ebelge.gib.gov.tr/dosyalar/ENTEGRASYON_YAPAN_FIRMALARIN_DIKKATINE_Yeni_Merkez_Test.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 2
sha256: fd20825773157ce81f024a94262efda097e2a9504304a00d8e10fcada8758778
boyut_bayt: 443376
donusturme: "pdftotext"
alindi: 2026-12-16
---

# Bilgi İşlem Sistem Entegrasyonu Yapan Mükelleflerin Dikkatine!

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

ENTEGRASYON YAPAN FİRMALARIN DİKKATİNE


                                                                                           4.11.2024


        Başkanlığımız https://ebelge.gib.gov.tr/anasayfa.html internet adresinde 29.5.2024 tarihinde
yapılan duyuruda, e-Fatura ve e-İrsaliye belgelerinde kullanılan Gönderici Birim ile Posta Kutusu
arasındaki iletişimi sağlayan ve denetleyen birim olan merkez uygulamanın yenileme çalışmaları
kapsamında yeni merkezi uygulamanın test ortamına atıldığı, mevcut test ortamında yer alan kullanıcı
ve etiket bilgileri kullanılarak söz konusu uygulamanın test edilmesi gerektiği belirtilmiştir.

         Konu hakkında Başkanlığımız sistemlerinde yapılan kontrollerde e-fatura ve e-irsaliye
uygulamalarını bilgi işlem sistemleri entegrasyonu yöntemi ile kullanan mükelleflerin birçoğunun
belirtilen test ortamında gerekli testleri yapmadığı görülmüştür.

        Yeni merkez uygulamanın yenileme çalışmalarına yönelik yazılım geliştirmesinin sonuna
gelinmiş olup uygulamaya geçiş yapılacak tarih daha sonra Başkanlığımızca duyurulacaktır.

         Bu kapsamda e-fatura ve e-irsaliye uygulamalarını bilgi işlem sistemleri entegrasyonu yöntemi
ile kullanan mükelleflerin yeni merkez uygulamanın devreye alınacağı tarihe kadar sistemlerini uyumlu
hale getirmesi, uygulamayı aşağıda belirtilen adres ve test adımlarıyla test etmesi ve testlerin
tamamlandığına dair test bilgileri ile birlikte 29.11.2024 tarihine kadar efatura@gelirler.gov.tr
adresine dönüş yapması önem arz etmektedir.

       Önemli Not: Entegrasyon yapan mükelleflerin testlerini GIB Portal üzerinden değil, test
ortamında kendi Vergi Kimlik Numaralarından kendi Vergi Kimlik Numaralarına e-fatura ya da e-irsaliye
göndererek yapması gerekmektedir.


MERKEZ TEST URL BİLGİLERİ


Yeni Merkez Test Adresi

Uç Nokta          : https://merkeztest.gib.gov.tr/EFaturaMerkez/services/EFatura

WSDL Adres        : https://merkeztest.gib.gov.tr/EFaturaMerkez/services/EFatura/EFatura.wsdl


User List Test Adresi

GB UserList Adres : https://merkeztest.gib.gov.tr/EFaturaMerkez/newUserGbListxml.zip

PK UserList Adres : https://merkeztest.gib.gov.tr/EFaturaMerkez/newUserPkListxml.zip
    Test Adımları


    1.1. Entegrasyon yapan firmaların, şema ve schematron kontrolünden geçmiş onaylı e-Fatura ve e-
         İrsaliye içeren zarfı Merkez Birime başarılı şekilde göndermesi
    1.2. SENDERENVELOPE, POSTBOXENVELOPE, SYSTEMENVELOPE ve zarflarının gönderilmesi
    1.3. Firmaların, Merkez Biriminden gelen ve gönderilen zarfa ilişkin durum bilgisini içeren sistem
         yanıtını başarılı şekilde alabilmesi
    1.4. Firmaların, Merkez biriminden gelen ve başarılı şekilde alınan sistem yanıtında, gönderilen
         zarfın durumunu ZARF BAŞARI İLE İŞLENDİ şeklinde görebilmelidir.
    1.5. Firmaların, Posta kutusu hesabına göndermiş olduğu zarfı ve içerisindeki belgeleri
         görebilmelidir.
    1.6. Firmaların, Posta kutusu biriminden gelen ve göndermiş olduğu zarfa ilişkin durum bilgisini
         içeren sistem yanıtını başarılı şekilde alabilmeli ve göndermiş olduğu zarfa işleyebilmelidir.
    1.7. Adımlar tamamlandığında göndermiş olduğu zarfı WebServisin getApplicationResponse
         metodu ile sorguladığında durum kodu olarak BAŞARIYLA TAMAMLANDI yanıtını alabilmelidir.


    Testlerin tamamlanması

    Yukarıda belirtilen adımları tamamlayan kurumlar, testleri tamamladıktan sonra
efatura@gelirler.gov.tr adresine gönderecekleri bir e-posta ile başkanlığa bildirmeleri gerekmektedir.

    Duyurulur.
