---
tur: "Yeni Nesil ÖKC (ynokc.gib.gov.tr)"
baslik: "ÖKC TSM Merkezlerinin GIB Simülatörü Temin ve Kullanım Kılavuzu"
kaynak: "https://ynokc.gib.gov.tr/UploadedFiles/Files/gibsimulator.pdf"
gib_sayfa: "https://ynokc.gib.gov.tr/Home/PdfListeleme?Id=2003"
sayfa: 29
sha256: cb21365e2f7e0f8b381d6d67807cd536c6153fb11dc7308234e62c0fc1922ddc
boyut_bayt: 2732525
donusturme: "pdftotext"
alindi: 2026-12-16
---

# ÖKC TSM Merkezlerinin GIB Simülatörü Temin ve Kullanım Kılavuzu

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

YENĠ NESĠL ÖDEME KAYDEDĠCĠ CĠHAZLARA AĠT

          TSM MERKEZLERĠNĠN

            GĠB SĠMÜLATÖRÜ

      TEMĠN ve KULLANIM KILAVUZU


                 Sürüm 1.0


                1 KASIM 2016
            ĠÇĠNDEKĠLER

1.     TANIMLAR ve KISALTMALAR ............................................................................... 2
     1.1.     Tanımlar .................................................................................................................................. 2
     1.2.     Kısaltmalar .............................................................................................................................. 3
2.     ŞEKİLLER................................................................................................................ 4
3.     GİRİŞ ....................................................................................................................... 5
4.     GİB SİMÜLATÖRÜNÜN TEMİNİ ........................................................................... 6
5.     GİB SİMÜLATÖRÜNÜN KURULUMU VE KULLANIMA HAZIRLANMASI.......... 7
6.     MESAJLAŞMALARIN SAĞLANMASI ................................................................... 12
     6.1.     İlk Kayıt ve Veri Şifreleme Anahtarı Oluşturma ve Yenileme Gönderme Mesajı ............... 12
     6.2.     Parametre Belirleme Gönderme Mesajı ................................................................................ 13
     6.3.     ÖKC Fiş Gönderme Mesajı................................................................................................... 16
     6.4.     ÖKC Fiş İptal Gönderme Mesajı .......................................................................................... 17
     6.5.     Z Raporu Gönderme Mesajı .................................................................................................. 19
     6.6.     Olay Kaydı Gönderme Mesajı ............................................................................................. 20
     6.7.     İstatistik Gönderme Mesajı .................................................................................................. 22
     6.8.     Harici Bağlantı Bilgisi Gönderme Mesajı ............................................................................ 23
7.     PARAMETRE TABLOSU ....................................................................................... 25
8.     DONANIM VE İŞLETİM SİSTEMİ GEREKSİNİMLERİ....................................... 28


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                                                                             Sayfa 1
1.     TANIMLAR VE KISALTMALAR

1.1. Tanımlar

     Kavram                                           Tanımı

GĠB Simülatörü GİB BS Mesajlaşma Yapısını GMP dokümanalarına göre simüle eden
                     ve kendi başına (stand-alone) çalışabilen uygulamayı ifade eder

      Dongle         GİB Simülatörünün çalışması için gerekli kullanıcıya özel lisans
                     dosyasını içeren ve USB arayüzü üzerinden kullanılan donanımı ifade
                     eder

      Lisans         GİB Simülatörü uygulamasının çalıştırılması için gerekli olan ve GİB
                     tarafından kullanıcıya özel tahsis edilen lisansı ifade eder

      Safenet        GİB Simülatörünün lisanslanması ve lisanslı olarak kullanılması için
     (Gemalto)       gerekli teknolojiyi üreten şirketi ifade eder

     ÖKC TSM         Yeni Nesil Ödeme Kaydedici Cihazlara yazılım-parametre yükleme,
     Merkezi         yazılım güncelleme, bu cihazları ve bu cihazlar ile birlikte veya
                     üzerinde gerçekleştirilen kartlı işlemleri yönetme, cihazlar ile ilgili
                     güvenli anahtar yönetimini gerçekleştirme, ön kontrol işlemlerini
                     yapma, banka uygulaması yazılım ve parametrelerini cihaza yükleme,
                     cihaz yaşam döngüsünü kontrol etme ve yönetme, YN ÖKC
                     mesajlarının GİB BS’ye ve üye işyeri anlaşması yapan kuruluşlara
                     GMP dokümanlarında belirlenen iletişim protokolleri çerçevesinde
                     aktarılmasını sağlama amacıyla YN ÖKC üreticileri tarafından veya bir
                     Dış Hizmet Sağlayıcısı tarafından kurulmuş terminal yönetim
                     merkezini ifade eder.

 ÖKC Üreticisi       Maliye Bakanlığı’ndan onay alan ve Yeni Nesil ÖKC ile ÖKC TSM
                     Merkezinden sorumlu olan üretici firma


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                     Sayfa 2
1.2. Kısaltmalar

   Kısaltma                                         KarĢılığı

      GİB            Gelir İdaresi Başkanlığı

    GİB BS           GİB Bilgi Sistemleri

     GMP             Gelir İdaresi Başkanlığı Mesajlaşma Protokolü

      TK             Teknik Kılavuz

     TSM             Trusted Service Manager

   YN ÖKC            Yeni Nesil Ödeme Kaydedici Cihaz

     BDK             Bağımsız Denetim Kuruluşları

     BDDK            Bankacılık Düzenleme ve Denetleme Kurumu


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                  Sayfa 3
2.       ġEKĠLLER

Şekil 1: Simülatör açılış ekranı ............................................................................................................... 7
Şekil 2 : GİB Port Bilgisi Güncelleme .................................................................................................... 8
Şekil 3: TSM IP ve Parametre Port Bilgisi Güncelleme ......................................................................... 8
Şekil 4 : Public Sertifika Girişleri ........................................................................................................... 9
Şekil 5 : Anahtar ve Terminal Seri No Bilgilerinin Görüntülenmesi...................................................... 9
Şekil 6 : Normal Mod / Sessiz Mod Ayrımı ......................................................................................... 10
Şekil 7 : Simülatör Log Kaydı .............................................................................................................. 11
Şekil 8 : İlk Kayıt ve Veri Şifreleme Anahtarı Oluşturma ve Yenileme Gönderme İstek Mesajı ........ 12
Şekil 9: İlk Kayıt ve Veri Şifreleme Anahtarı Oluşturma ve Yenileme Gönderme Cevap Mesajı ....... 13
Şekil 10: Parametre Girişi.................................................................................................................... .14
Şekil 11: Parametre Ekranı ................................................................................................................. 14
Şekil 12 : Parametre Gönderimi ............................................................................................................ 14
Şekil 13 : Parametre Belirleme Gönderme İstek Mesajı ....................................................................... 15
Şekil 14 : Parametre Belirleme Gönderme Cevap Mesajı .................................................................... 15
Şekil 15 : ÖKC Fiş Gönderme İstek Mesajı ........................................................................................ 16
Şekil 16 : ÖKC Fiş Gönderme Cevap Mesajı ....................................................................................... 17
Şekil 17 : ÖKC Fiş İptal Gönderme İstek Mesajı ................................................................................. 18
Şekil 18 : ÖKC Fiş İptal Gönderme Cevap Mesajı .............................................................................. 18
Şekil 19: Z Raporu Gönderme İstek Mesajı.......................................................................................... 19
Şekil 20: Z Raporu Gönderme Cevap Mesajı ....................................................................................... 20
Şekil 21 : Olay Kaydı Gönderme İstek Mesajı ..................................................................................... 21
Şekil 22 : Olay Kaydı Gönderme Cevap Mesajı ................................................................................... 21
Şekil 23 : İstatistik Gönderme İstek Mesajı ......................................................................................... 22
Şekil 24 : İstatistik Gönderme Cevap Mesajı........................................................................................ 23
Şekil 25 : Harici Bağlantı Bilgisi Gönderme İstek Mesajı .................................................................... 24
Şekil 26 : Harici Bağlantı Bilgisi Gönderme Cevap Mesajı ................................................................. 24


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                                                                     Sayfa 4
3.   GĠRĠġ

     Bu Kılavuz, GİB tarafından yayınlanmış olan “ÖKC TSM Merkezi Kılavuzu” ve
“ÖKC TSM Merkezlerinin Başvuru, Test, Denetim ve Onay Teknik Kılavuzu”nda belirtilen
ve ÖKC TSM Merkezlerinin Onay Denetimi faaliyetleri içerisinde yer alan “Güvenli
Haberleşme Denetimi Adımları”nda BDK’lar tarafından kullanılacak olan, ÖKC TSM
Merkezlerinin kendi sistemlerini kontrol etmek için de kullanabilecekleri GİB Simülatörünün
temin ve kullanım detaylarını açıklamaktadır.


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                  Sayfa 5
4.    GĠB SĠMÜLATÖRÜNÜN TEMĠNĠ

      GİB Simülatörünün temini ÖKC Üretici firmaları tarafından aşağıdaki esaslarda
sağlanacaktır.

         ÖKC Üreticisi firma simülatör temini için GİB’e resmi olarak ve yazılı surette
           başvurmalıdır.
         Başvuru aşamasını tamamlayan ÖKC Üreticisi firma, GİB simülatörünün
           çalıştırılabilmesi için gerekli olan lisans donglelarını Safenet (Gemalto) Türkiye1
           temsilcisinden temin edilmelidir.
         ÖKC Üreticisi firma, Safenet           (Gemalto) Türkiye       temsilcisinden temin ettiği
           dongle’ları lisans yüklenmek üzere GİB’e elden teslim eder.
         ÖKC Üreticisinin teslim ettiği donglelara gerekli lisans dosyaları GİB tarafından
           yazılır ve lisanslanmış dongellar ile CD’ye yazılmış olarak GİB Simülatörü
           uygulaması ÖKC Üreticisi firmaya elden teslim edilir.


      GİB Simülatörü kurulumu bu kılavuzun ilerleyen bölümlerinde belirtilen minimum
donanıma sahip bir PC’ye sağlanarak, uygulama GİB’den temin edilen lisans dongelı ile
çalıştırılabilecektir. GİB simülatörü uygulaması ilişkilendirildiği lisans dongle’ı için özel
olacaktır ve farklı bir lisans dongle’ı ile çalıştırılamayacaktır. ÖKC Üreticisi firmalar farklı
kullanıcıları için farklı donglelar ile ayrı GİB simülatörü kurulum CD’leri temin
edebileceklerdir.


1
  Lisans dağıtımı için destek sağlayacak reseller partner bilgilerine aşağıdaki bağlantıdan ulaşılabilir.
https://safenet.gemalto.com/partners/mikrobeta/


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                               Sayfa 6
5.   GĠB SĠMÜLATÖRÜNÜN KURULUMU VE KULLANIMA HAZIRLANMASI

     Simülatörün kurulumu aşağıda belirlenen adımlara göre yapılır.

     1. GİB Simülatörünün çalıştırılacağı ve ÖKC TSM Merkezi uygulamasının çalıştığı /
        eriştiği PC’ninUSB arayüzünden geçerli lisans dongle’ının bağlantısı sağlanır.
     2. GİB tarafından verilen CD içerisindeki “Kurulum.exe” isimli kurulum uygulaması
        çalıştırılır. GİB simülatör kurulumu standart olarak C:/ diski altında “GİB
        Simülatör” klasörü oluşturularak gerçekleştirilmektedir.
     3. Kurulum tamamlandıktan sonra, “C:/GİB simülatör” dizini içerisinde ki “GİB
        Simülatör.exe” isimli uygulama çalıştırılır. Uygulama çalıştığında Şekil 1’deki
        ekranın açıldığı izlenir.


                                Şekil 1: Simülatör açılış ekranı

     4. ÖKC TSM Merkezi uygulamasının GİB Simülatörüne bağlanmak için kullanacağı
        “GİB Port” numarası ekranda ilgili alana girilir ve “Port Güncelle” butonuna
        basılır. (Şekil 2)


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                   Sayfa 7
                             Şekil 2 : GİB Port Bilgisi Güncelleme

     5. Simülatör bu GİB Porttan gelen bir bağlantıyı kabul ettiği zaman “Bağlanan ÖKC”
        kısmında ÖKC TSM Merkezi üzerinden GİB Simülatörü ile bağlantısı sağlayanYN
        ÖKC sayısı gösterilecektir. Anlık bağlantı olmadığı durumlarda bu alan “0” değerine
        sahiptir.
     6. GİB Simülatörünün ÖKC TSM Merkezine parametre gönderimi için bağlantı
        sağlanacak ÖKC TSM Merkezi uygulaması TSM IP bilgisi ve Parametre Port bilgisi
        girilir. (Şekil 3)


                     Şekil 3: TSM IP ve Parametre Port Bilgisi Güncelleme

     7. Test yapılacak ÖKC TSM Merkezine göre ekrandaki alandan TK-1 ve TK-2 seçimi
        yapılır. Seçim yapıldıktan sonra GİB Test Public, ÖKC Public ve GİB Test Sign
        Public alanlarının yanındaki butonlar yardımıyla sertifikalar yüklenir. Sertifikalar
        şifreli ise şifre sorulan kutucuk çıktığında sertifikaya ait şifre girilir. Eğer sertifika

Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                        Sayfa 8
        şifresiz ise kutucuk boş bırakılabilir. GİB Test Public ve GİB Test Sign Public
        Sertifikaları KAMU SM’den temin edilebilir. (Şekil 4)


                             Şekil 4 : Public Sertifika Girişleri


     8. Sertifikalardaki anahtarlar yüklendikten sonra ilgili anahtar alanları ve ÖKC
        sertifikasının ait olduğu cihazın Terminal Seri No bilgisi simülatör tarafından
        otomatik olarak doldurulur. (Şekil 5)


             Şekil 5 : Anahtar ve Terminal Seri No Bilgilerinin Görüntülenmesi


     9. Normal Mod seçeneği, simülatörde default olarak gelir. Normal Modda simülatör
        ÖKC TSM Merkezinden yönlendirilen YN ÖKC mesajlarına işleyiş dahilinde cevap
        döner. Sessis Mod seçeneği ise, GİB BS tarafında time out oluşması durumlarını test

Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                  Sayfa 9
        etmek için kullanılacak moddur.     Sessiz mod seçili olduğunda, Bekleme (ms)
        alanına girilen süre zarfında simülatörün ÖKC TSM Merkezi mesajlarına cevap
        dönmemesi sağlanır. (Şekil 6)


                        Şekil 6 : Normal Mod / Sessiz Mod Ayrımı


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                Sayfa 10
     10. GİB simülatörü ile gerçekleştirilen işlemlere ait bilgiler uygulamanın sağ kısmında
          yer alan bilgi ekranından izlenebilmektedir. Simülatör bilgi ekranı çıktısı uygulama
          menüsünden Dosya  Kaydet seçenekleri izlenerek metin dosyası olarak
          kaydedilebilir. GİB simülaötürünün kendisi, uygulamanın çalıştırıldığı her bir gün
          için,   günlük   olarak   YYAAGG_ID.txt       isim   formatı   ile   otomatik   log
          oluşturmaktadır. Otomatik loglar, GİB simülatör uygulamasının çalıştığı dizin
          altında, “GİB Simulatör Logs” klasöründe kayıt altına alınır. (Şekil 7)


                               Şekil 7 : Simülatör Log Kaydı


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                   Sayfa 11
6.     MESAJLAġMALARIN SAĞLANMASI

6.1. Ġlk Kayıt ve Veri ġifreleme Anahtarı OluĢturma ve Yenileme Gönderme Mesajı

     1. YN ÖKC menüsünden ilklendirme işlemi başlatılır.
     2. YN ÖKC tarafından başlatılan ilklendirme mesajı ÖKC TSM Merkezine gelir, ÖKC
        TSM Merkezi tarafından simülatöre yönlendirilir.
     3. Simülatör gönderilen mesajı karşılar. Mesaj başarılı bir şekilde iletildiği takdirde
        Simülatör tarafından açılır. Uzunluk, LRC ve imza bilgisi kontrol edildikten sonra
        başarılı istek için Terminal ID bilgisi üretilir ve ekranda ilgili alanda görüntülenir.
        (Şekil 8)


     Şekil 8 : İlk Kayıt ve Veri Şifreleme Anahtarı Oluşturma ve Yenileme Gönderme İstek
                                             Mesajı


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                    Sayfa 12
    4. ÖKC TSM Merkezine dönülen cevap simülatörün bilgilendirme ekranında
       görüntülenir. (Şekil 9)


   Şekil 9: İlk Kayıt ve Veri Şifreleme Anahtarı Oluşturma ve Yenileme Gönderme Cevap
                                           Mesajı


6.2. Parametre Belirleme Gönderme Mesajı

    1. Simülatör ekranından “Parametre Giriş” butonu yardımıyla açılan “Parametre
       Bilgileri Giriş” ekranı ile cihaza tanımlanması gereken parametre girişleri yapılır veya
       mevcut parametreler değiştirilebilir. (Şekil 10 ve Şekil 11) Parametre yönetimi için
       bu Kılavuzun 6. Bölümünde yer alan Parametre Tablosu dikkate alınmalıdır.


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                    Sayfa 13
         Şekil 10: Parametre Girişi                      Şekil 11: Parametre Ekranı
    2. Oluşturulan parametre bloğu, Terminal ID alanında belirtilen YN ÖKC için
       “Parametre Gönder” butonuyla ÖKC TSM Merkezine gönderilir. (Şekil 12)


                              Şekil 12 : Parametre Gönderimi


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                Sayfa 14
    3. Parametre gönderimi başarılı ise Simülatör bilgilendirme ekranından        ÖKC TSM
       Merkezine iletilen istek mesajı izlenir. (Şekil 13)


                     Şekil 13 : Parametre Belirleme Gönderme İstek Mesajı

    4. ÖKC TSM Merkezi parametre mesajını başarılı bir şekilde almış ise simülatöre cevap
       mesajını gönderir, cevap mesajı detayı Simülatör bilgi ekranından izlenir. (Şekil 14)


                  Şekil 14 : Parametre Belirleme Gönderme Cevap Mesajı


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                    Sayfa 15
6.3. ÖKC FiĢ Gönderme Mesajı

    1. YN ÖKC üzerinden satış işlemi gerçekleştirilerek satış fişi gönderim mesajı ÖKC
       TSM Merkezi üzerinden simülatöre gönderilir.
    2. Simülatör gönderilen mesajı karşılar. Mesaj başarılı bir şekilde iletildiği taktirde
       Simülatör tarafından açılır. Uzunluk, LRC ve imza bilgisi kontrol edildikten sonra
       başarılı istek, ekranda ilgili alanda görüntülenir. (Şekil 15)


                         Şekil 15 : ÖKC Fiş Gönderme İstek Mesajı


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                 Sayfa 16
    3. ÖKC TSM Merkezine dönülen cevap simülatörün bilgilendirme ekranında
       görüntülenir. (Şekil 16)


                         Şekil 16 : ÖKC Fiş Gönderme Cevap Mesajı

    Uygulama Notu : Gerçekleştirilecek testlerde Satış Fişi gönderimine ait parametre
    değerleri yönetilerek senaryo çeşitliliği sağlanabilir.

6.4. ÖKC FiĢ Ġptal Gönderme Mesajı

    1. YN ÖKC üzerinden satış iptal işlemi gerçekleştirilerek satış iptal fişi gönderim mesajı
       ÖKC TSM Merkezi üzerinden simülatöre gönderilir.
    2. Simülatör gönderilen mesajı karşılar. Mesaj başarılı bir şekilde iletildiği taktirde
       Simülatör tarafından açılır. Uzunluk, LRC ve imza bilgisi kontrol edildikten sonra
       başarılı istek, ekranda ilgili alanda görüntülenir. (Şekil 17)


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                   Sayfa 17
                       Şekil 17 : ÖKC Fiş İptal Gönderme İstek Mesajı

    3. ÖKC TSM Merkezine dönülen cevap simülatörün bilgilendirme ekranında
       görüntülenir. (Şekil 18)


                      Şekil 18 : ÖKC Fiş İptal Gönderme Cevap Mesajı

    Uygulama Notu : Gerçekleştirilecek testlerde Satış İptal Fişi gönderimine ait parametre
    değerleri yönetilerek senaryo çeşitliliği sağlanabilir.
Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                Sayfa 18
6.5. Z Raporu Gönderme Mesajı

    1. YN ÖKC üzerinden satış işlemi gerçekleştirilerek Z raporu gönderim mesajı ÖKC
       TSM Merkezi üzerinden simülatöre gönderilir.
    2. Simülatör gönderilen mesajı karşılar. Mesaj başarılı bir şekilde iletildiği taktirde
       Simülatör tarafından açılır. Uzunluk, LRC ve imza bilgisi kontrol edildikten sonra
       başarılı istek, ekranda ilgili alanda görüntülenir. (Şekil 19)


                          Şekil 19: Z Raporu Gönderme İstek Mesajı


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                 Sayfa 19
    3. ÖKC TSM Merkezine dönülen cevap simülatörün bilgilendirme ekranında
       görüntülenir. (Şekil 20)


                         Şekil 20: Z Raporu Gönderme Cevap Mesajı

    Uygulama Notu : Gerçekleştirilecek testlerde Z raporu gönderimine ait parametre
    değerleri yönetilerek senaryo çeşitliliği sağlanabilir.

6.6. Olay Kaydı Gönderme Mesajı

    1. YN ÖKC üzerinden satış işlemi gerçekleştirilerek Olay Kaydı gönderim mesajı ÖKC
       TSM Merkezi üzerinden simülatöre gönderilir.
    2. Simülatör gönderilen mesajı karşılar. Mesaj başarılı bir şekilde iletildiği taktirde
       Simülatör tarafından açılır. Uzunluk, LRC ve imza bilgisi kontrol edildikten sonra
       başarılı istek, ekranda ilgili alanda görüntülenir. (Şekil 21)


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                 Sayfa 20
                        Şekil 21 : Olay Kaydı Gönderme İstek Mesajı


    3. ÖKC TSM Merkezine dönülen cevap simülatörün bilgilendirme ekranında
       görüntülenir. (Şekil 22)


                       Şekil 22 : Olay Kaydı Gönderme Cevap Mesajı

    Uygulama Notu : Gerçekleştirilecek testlerde Olay Kaydı gönderimine ait parametre
    değerleri yönetilerek senaryo çeşitliliği sağlanabilir.


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                Sayfa 21
6.7. Ġstatistik Gönderme Mesajı

    1. YN ÖKC üzerinden satış işlemi gerçekleştirilerek istatistik gönderim mesajı ÖKC
       TSM Merkezi üzerinden simülatöre gönderilir.
    2. Simülatör gönderilen mesajı karşılar. Mesaj başarılı bir şekilde iletildiği taktirde
       Simülatör tarafından açılır. Uzunluk, LRC ve imza bilgisi kontrol edildikten sonra
       başarılı istek, ekranda ilgili alanda görüntülenir. (Şekil 23)


                         Şekil 23 : İstatistik Gönderme İstek Mesajı


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                 Sayfa 22
    3. ÖKC TSM Merkezine dönülen cevap simülatörün bilgilendirme ekranında
       görüntülenir. (Şekil 24)


                         Şekil 24 : İstatistik Gönderme Cevap Mesajı

    Uygulama Notu : Gerçekleştirilecek testlerde İstatistik gönderimine ait parametre
    değerleri yönetilerek senaryo çeşitliliği sağlanabilir.

6.8. Harici Bağlantı Bilgisi Gönderme Mesajı

    1. YN ÖKC üzerinden satış işlemi gerçekleştirilerek Harici Bağlantı Bilgisi gönderim
       mesajı ÖKC TSM Merkezi üzerinden simülatöre gönderilir.
    2. Simülatör gönderilen mesajı karşılar. Mesaj başarılı bir şekilde iletildiği taktirde
       Simülatör tarafından açılır. Uzunluk, LRC ve imza bilgisi kontrol edildikten sonra
       başarılı istek, ekranda ilgili alanda görüntülenir. (Şekil 25)


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                 Sayfa 23
                  Şekil 25 : Harici Bağlantı Bilgisi Gönderme İstek Mesajı


    3. ÖKC TSM Merkezine dönülen cevap simülatörün bilgilendirme ekranında
       görüntülenir. (Şekil 26)


                 Şekil 26 : Harici Bağlantı Bilgisi Gönderme Cevap Mesajı

    Uygulama Notu : Gerçekleştirilecek testlerde Harici Bağlantı Bilgisi gönderimine ait
    parametre değerleri yönetilerek senaryo çeşitliliği sağlanabilir.


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                Sayfa 24
7.     PARAMETRE TABLOSU

 Alan Adı                                 Tip       Açıklama

                                                    İş günü adedi olarak belirlenecektir.
 GİB'e Bağlanmadan Açık Kalma
                                          BCD(2) 9999 girilmesi durumunda bu süre
 Süresi
                                                 sınırsız kabul edilecektir.

                                                    Terminal durumunu gösterir.
                                                    Kullanılacak durum kodları şunlardır:
                                                    KK-KAPALI
                                                    SK-SORUNLU KAPALI
                                                    FF-FRAUD
                                                    AA-AKTIF
 Terminal Statüsü                         BCD(2) GK-GEÇICI KAPALI
                                                 IS-ISLEMDE
                                                    DE-DEGISIMDE
                                                    AR-ARIZALI
                                                    AG-BEKLEME
                                                    OP-DEG.-ARZ. ISLEM
                                                    UK-ULASILAMAYAN POS

 “Z” Raporu Gönderme Saati                BCD(2) SSDD şeklinde girilecektir.

                                                 Olumsuz cevap alındığında veya
                                                 cevap alınamadığı durumda “Z”
                                                 raporu mesajının otomatik
                                                 gönderilmesi için yapılacak tekrar
 “Z” Raporu Tekrar Deneme Adedi                  adedi. 99 değeri sınırsız olarak kabul
                                          BCD(1)
                                                 edilecektir. Bu adet tamamlandıktan
                                                 sonra cihazın çalışmaya devam
                                                 etmesi için mükellef tarafından
                                                 işleme devam edilmesi için müdahale
                                                 gerekecektir.

 “Z” Raporu Tekrar Deneme Aralığı         BCD(3) Saniye cinsinden tekrarlama aralığı.

 Olay Kaydı Gönderme Saati                BCD(2) SSDD şeklinde girilecektir.

                                                 Olumsuz cevap alındığında veya
 Olay Kaydı Tekrar Deneme Adedi           BCD(1) cevap alınamadığı durumda Olay
                                                 Kaydı mesajının otomatik
                                                 gönderilmesi için yapılacak tekrar

Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                  Sayfa 25
                                                    adedi. 99 değeri sınırsız olarak kabul
                                                    edilecektir.


 Olay Kaydı Tekrar Deneme Aralığı         BCD(3) Saniye cinsinden tekrarlama aralığı.

                                                    SSDD şeklinde girilecektir.
 Fiş Gönderme Saati                       BCD(2) 9999 girilmesi durumunda fişler anlık
                                                 olarak gönderilecektir.

                                                 Olumsuz cevap alındığında veya
                                                 cevap alınamadığı durumda Fiş
                                                 Gönderme ve Fiş İptal mesajlarının
 Fiş Gönderme Tekrar DenemeAdedi          BCD(1)
                                                 otomatik gönderilmesi için yapılacak
                                                 tekrar adedi. 99 değeri sınırsız olarak
                                                 kabul edilecektir.

 Fiş Gönderme Tekrar Deneme Aralığı       BCD(3) Saniye cinsinden tekrarlama aralığı.

 İstatistik Bilgileri Gönderme Saati      BCD(2) SSDD şeklinde girilecektir.

                                                 Olumsuz cevap alındığında veya
                                                 cevap alınamadığı durumda İstatistik
                                                 Bilgileri mesajının otomatik
 İstatistik Bilgileri Gönderme Tekrar            gönderilmesi için yapılacak tekrar
                                          BCD(1)
 Deneme Adedi                                    adedi. 99 değeri sınırsız olarak kabul
                                                 edilecektir. Bu adet tamamlandıktan
                                                 sonra cihaz çalışmaya devam
                                                 edecektir.

 İstatistik Bilgileri Gönderme Aralığı    BCD(3) Saniye cinsinden tekrarlama aralığı

                                                 Bu seviyenin altındaki kritiklik
 Olay Kaydı Kritiklik Seviyesi -
                                          BCD(1) değerine sahip olaylar için olay
 Minimum
                                                 bildirimi yapılmaz.

                                                    Bu seviye ve üstündeki olaylar için
 Olay Kaydı Kritiklik Seviyesi - Eşik     BCD(1)
                                                    anında olay bildirimi yapılır.

                                                 Simetrik Anahtarların Yenileme
                                                 Periyodunu gösteren alandır. Buraya
                                                 girilen değere eşit mesaj sayısına
 Simetrik Anahtar Yenileme Periyodu       BCD(2)
                                                 ulaşıldığında Simetrik Anahtarlar
                                                 yenilenir. Tübitak’tan gönderilecek
                                                 tavsiye kararı uygulanacaktır.


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                  Sayfa 26
                                                 Sıra Numarası Maksimum Fark
                                                 Değeri GİB tarafından parametrik
                                                 olaran yönetilen sayısal bir değerdir.
                                                 GİB’e gelen mesajın sıra numarası ile
 Sıra Numarası Maksimum Fark Değeri       BCD(3) bir önce gelen mesajın sıra numarası
                                                 kontrol edilirken bu iki sıra numarası
                                                 arasındaki farkın alabileceği en fazla
                                                 değer Sıra Numarası Maksimum Fark
                                                 Değeri’dir.

 TDK Anahtar Oluşturma İsteği Tekrar
                                          BCD(3) Saniye cinsinden tekrarlama aralığı.
 Deneme Aralığı

                                                 Olumsuz cevap alındığında veya
                                                 cevap alınamadığı durumda TDK
 TDK Anahtar Oluşturma İsteği Tekrar             Anahtar Oluşturma İsteği
                                          BCD(1)
 Deneme Adedi                                    mesajlarının otomatik gönderilmesi
                                                 için yapılacak tekrar adedi. 99 değeri
                                                 sınırsız olarak kabul edilecektir.

 KDV1 Oranı                               BCD(2) Onbinde değer olarak girilecektir.

 KDV2 Oranı                               BCD(2) Onbinde değer olarak girilecektir.

 KDV3 Oranı                               BCD(2) Onbinde değer olarak girilecektir.

 KDV4 Oranı                               BCD(2) Onbinde değer olarak girilecektir.

 KDV5 Oranı                               BCD(2) Onbinde değer olarak girilecektir.

 KDV6 Oranı                               BCD(2) Onbinde değer olarak girilecektir.

 KDV7 Oranı                               BCD(2) Onbinde değer olarak girilecektir.

 KDV8 Oranı                               BCD(2) Onbinde değer olarak girilecektir.

                                                    Aşağıdaki blok bu alanda belirtilen
 Ürün Grubu Adedi                         BCD(2)
                                                    adet kadar tekrarlanacaktır.

                                                    Bu kodlar GİB tarafından
          Ürün Grup Kodu                  BCD(2)
                                                    belirlenmelidir

          Ürün KDV İndeksi                BCD(2) KDV 1-8 indeksini gösterecektir.


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                 Sayfa 27
8.         DONANIM VE ĠġLETĠM SĠSTEMĠ GEREKSĠNĠMLERĠ

      GİB simülatörünün çalıştırılacağı PC için donanım ve işletim sistemi isterleri aşağıdaki
gibidir;

              Minimum 2 GHz işlemci,
              Minimum 1 GB RAM,
              Minimum 100 MB boş disk alanı,
              1920x1080 ve üzeri ekran çözünürlüğü,
              Windows 7 Professional veya Windows 7 Ultimate işletim sistemi


Yeni Nesil Ödeme Kaydedici Cihazlara Ait TSM Merkezlerinin GİB Simülatörü Temin ve Kullanım
Kılavuzu Sürüm 1.0                                                                   Sayfa 28
