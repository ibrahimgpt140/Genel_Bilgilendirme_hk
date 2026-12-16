---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "e-Fatura Uygulaması Zarf Şema Yapısına Ulaşmak İçin Tıklayınız..."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/Ek-1e-FaturaUygulamasiZarfSemaYapisi-v1.5.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/efaturamevzuat.html"
sayfa: 10
sha256: 120223264cb774efabc6a3bef2b250657da23214ff5b7e588e2bbe8520b9e751
boyut_bayt: 466311
donusturme: "pdftotext"
alindi: 2026-12-16
---

# e-Fatura Uygulaması Zarf Şema Yapısına Ulaşmak İçin Tıklayınız...

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-FATURA UYGULAMASI
                            (Zarf Şema Yapısı)


                                    Mart 2017
e-Fatura Uygulaması (Zarf Yapısı)   ANKARA       Mart 2017
Versiyon : 1.5                                       1/10
                                    GELİR İDARESİ BAŞKANLIĞI
                          Denetim ve Uyum Yönetimi Daire Başkanlığı


e-Fatura Uygulaması (Zarf Yapısı)                                     Mart 2017
Versiyon : 1.5                                                            2/10
Versiyon         Yayım          Eklenen/Silinen/Değişen               Açıklama
                 Tarihi                 Bölüm
1.0          05.03.2010                   --              Kılavuzun ilk yayım tarihi
                                                          Diğer dokümanlardaki
1.1          26.04.2010                   --              değişikliklere paralel olarak
                                                          versiyon numarası değiştirildi.
                                                          Sender elemanına ilişkin
1.2          14.03.2011                 Sayfa 7
                                                          açıklamalar genişletildi.
             14.03.2011                                   Receiver elemanına ilişkin
1.2                                     Sayfa 8
                                                          açıklamalar genişletildi.
                                                          DocumentIdentification
             14.03.2011
1.2                                     Sayfa 9           elemanına ilişkin açıklamalar
                                                          genişletildi.
             19.08.2013                                   Identifier elemanına ilişkin
1.3                                   Sayfa 7 - 8
                                                          güncelleme yapıldı.
                                                          UBL'e göre xsi:schemaLocation
             17.12.2014
                                        Sayfa 6           değişimi özeliği eklendi.
1.4
                                        Sayfa 9           UBL'e göre TypeVersion
                                                          değişimi özeliği eklendi.
             17.03.2017                                   Giriş kısmına irsaliye ile ilgili
1.5                                     Sayfa 1
                                                          açıklamalar eklendi.


e-Fatura Uygulaması (Zarf Yapısı)                                                Mart 2017
Versiyon : 1.5                                                                           3/10
1     Giriş ....................................................................................................................... 5

2     Şema Gösterimi ..................................................................................................... 5

3     Şema Metni ........................................................................................................... 5

    3.1      Başlık (StandardBusinessDocumentHeader) ................................................ 6

      3.1.1        Sender ...................................................................................................... 7

      3.1.2        Receiver: .................................................................................................. 8

      3.1.3        DocumentIdentification: .......................................................................... 9

    3.2      Paket (any) .................................................................................................. 10


e-Fatura Uygulaması (Zarf Yapısı)                                                                                      Mart 2017
Versiyon : 1.5                                                                                                                 4/10
1 Giriş
Bu kılavuz, Elektronik Fatura Uygulaması kapsamında, birimler arasında XML tabanlı
olarak gönderilen mesajların (Fatura, Uygulama Yanıtı, Sistem Yanıtı, İrsaliye, İrsaliye
Yanıtı) taşınması sırasında kullanılan Zarf’ın şema yapısını açıklamak amacıyla
hazırlanmıştır.


2 Şema Gösterimi
Elektronik Fatura Uygulamasında, taraflar arasında gönderilip alınan mesajların içine
koyulacağı Zarf’a (Standart Business Document Header-GS1)1 ait XML şema yapısı
aşağıda yer almaktadır.


3 Şema Metni
Zarf şeması iki kesimden oluşmaktadır. Bunlar, “Başlık” (StandardBusinessDocument)
ve belgenin içine konulacağı “Paket” (any) kesimidir.


1
    http://www.gs1.org/gsmp/kc/ecom/xml/xml_sbdh

e-Fatura Uygulaması (Zarf Yapısı)                                             Mart 2017
Versiyon : 1.5                                                                     5/10
StandartBusinessDocument elemanın xsi:schemaLocation özeliği kullanılan UBL
versiyonuna göre değişmektedir. xsi:schemaLocation'da UBL 2.0 için
"PackageProxy.xsd" yazılmalıdır. UBL 2.1 içinse "PackageProxy_1_2.xsd" yazılmalıdır.


3.1 Başlık (StandardBusinessDocumentHeader)

Zarf’ın ilk kesimi olan “Başlık”a (StandardBusinessDocumentHeader) ait XML şema
yapısı aşağıda yer almaktadır.

StandardBusinessDocumentHeader               Başlık


Kardinalite      Zorunlu (1)
                 HeaderVersion: Versiyon değeri için “1.0” yazılacaktır.
                 Sender: Zarf’ı gönderen tarafa ait bilgiler bu alana yazılacaktır. Bknz.
                 Sender.
Açıklama
                 Receiver: Zarf’ı alan tarafa ait bilgiler, bu alana yazılacaktır. Bknz.
                 Receiver.
                 DocumentIdentification: Bu alana, Zarf’a ait bilgiler yazılacaktır. Bknz
                 DocumentIdentification.


e-Fatura Uygulaması (Zarf Yapısı)                                              Mart 2017
Versiyon : 1.5                                                                      6/10
3.1.1 Sender

Zarf’ı gönderen tarafa ait bilgiler, bu elemana yazılacaktır.

Sender                                   Gönderici


Kardinalite Zorunlu (1…∞)
            Identifier: Bu eleman gönderici tarafı e-fatura uygulamasında
            tanımlayan biricik (unique) değeri içermektedir. Bu değer etiket(alias)
            olarak adlandırılır.
            Contact: ContactTypeIdentifier elemanına VKN_TCKN yazılması
            durumunda zarfı gönderen tarafın TCKN veya VKN’si bu elemana
            yazılacaktır. ContactTypeIdentifier elemanına UNVAN veya diğer
            başlıkların yazılması durumunda ise ilgili bilgi yazılacaktır.
         2
Açıklama    EmailAdress: Zarfı gönderen tarafın e-posta adresi bu elemana
            yazılabilecektir.
            FaxNumber: Zarfı gönderenin fax numarası yazılabilecektir.
            TelephoneNumber: Bu elemana zarfı gönderenin telefon numarası
            yazılabilecektir.
            ContactTypeIdentifier: Bu elemana VKN_TCKN değeri mutlaka
            yazılmalıdır. ContactInformation elemanın tekrarlaması durumunda ek
            bilgi olarak UNVAN ve diğer başlıklar yazılabilir.


e-Fatura Uygulaması (Zarf Yapısı)                                         Mart 2017
Versiyon : 1.5                                                                 7/10
3.1.2 Receiver

Zarf’ı alan tarafa ait bilgiler, bu alana yazılacaktır.

Receiver                                    Alıcı


Kardinalite          Zorunlu (1…∞)
                     Identifier: Bu eleman alıcı tarafı e-fatura uygulamasında
                     tanımlayan biricik (unique) değeri içermektedir. Bu değer
                     etiket(alias) olarak adlandırılır.
                     Contact: ContactTypeIdentifier elemanına VKN_TCKN yazılması
                     durumunda zarfı alan tarafın TCKN veya VKN’si bu elemana
                     yazılacaktır. ContactTypeIdentifier elemanına UNVAN ve ya diğer
                     başlıkların yazılması durumunda ilgili bilgi yazılacaktır.
Açıklama             EmailAdress: Zarfı alan tarafın e-posta adresi bu elemana
                     yazılabilecektir.
                     FaxNumber: Zarfı alan tarafın fax numarası yazılabilecektir.
                     TelephoneNumber: Bu elemana zarfı alan tarafın telefon numarası
                     yazılabilecektir.
                     ContactTypeIdentifier: Bu elemana VKN_TCKN değeri mutlaka
                     yazılmalıdır.     ContactInformation       elemanın        tekrarlaması
                     durumunda ek bilgi olarak UNVAN ve diğer başlıklar yazılabilir


e-Fatura Uygulaması (Zarf Yapısı)                                                 Mart 2017
Versiyon : 1.5                                                                         8/10
3.1.3     DocumentIdentification:

Bu alana, zarf’a ait bilgiler yazılacaktır.
DocumentIdentification                          Zarf Bilgisi


Kardinalite             Zorunlu (1)
                        Standard: Zarf içerisinde kullanılan doküman standartını belirtir.
                        Belirtilen standarta göre, mesajın içerisinde kullanılan etiketlerin
                        doğruluğunun kontrol edilebilmesini sağlar. Bu elemana “UBL-
                        TR” yazılacaktır.
                        TypeVersion: Bu elemana UBL 2.0 için “1.0” değeri yazılacaktır.
                        UBL 2.1 için "1.2" değeri yazılacaktır.
                        InstanceIdentifier: Bu elemanda gönderici (zarfı düzenleyen)
                        tarafın oluşturacağı ve e-fatura uygulaması içerisinde biricik
                        (unique) olması zorunlu olan GUID formatındaki alfanümerik
                        değer bulunacaktır.
                        Type: Bu elemana zarfın türü yazılacaktır. (“SENDERENVELOPE”,
Açıklama                “POSTBOXENVELOPE” veya “SYSTEMENVELOPE”)
                        MultipleType: Mevcut durumda zarfın içerisine farklı türde
                        belge konulmasına izin verilmemektedir. Zarfın içerisine
                        birbirinden farklı türde belge konulmasına izin verilmesi halinde,
                        bu eleman “True” değerini alır, eğer tek türde doküman
                        içeriyorsa “False” değerini alır. Örneğin, aynı zarf içerisinde hem
                        uygulama yanıtı, hem de iade faturası gönderiliyorsa bu
                        elemanın alacağı değerin “True” olması gerekmektedir, eğer
                        birden çok uygulama yanıtı gönderiliyorsa “False” değerini
                        alması gerekmektedir.
                        CreationDateAndTime: Bu elemana zarfın oluşturulma tarihi ve
                        zamanı yazılacaktır. Bu değer “Xs:dateTime” tipinde olacaktır.


e-Fatura Uygulaması (Zarf Yapısı)                                                 Mart 2017
Versiyon : 1.5                                                                         9/10
3.2 Paket (any)

Zarf şeması üzerinde “any” olarak gösterilen kısımda yer alacak XML şeması,
aşağıdaki gibi olmalıdır:
Package                                 Paket


Kardinalite      Zorunlu (1)
                 ElementType: Bu elemana gönderilecek belgenin türü yazılacaktır.
                 ElementCount: Bu elemana “ElementList”de yer alan eleman sayısı
                 yazılacaktır.
Açıklama         ElementList: Bu eleman gönderilecek XML belgelerinin listesini içerir.
                 “ElementType”da yer alan belge türü (Invoice, DespatchAdvice,
                 ReceiptAdvice ya da ApplicationResponse) hangisi ise; bu alanda yer
                 alan tüm elemanların belge türü de bunun aynısı olmalıdır.


e-Fatura Uygulaması (Zarf Yapısı)                                             Mart 2017
Versiyon : 1.5                                                                   10/10
