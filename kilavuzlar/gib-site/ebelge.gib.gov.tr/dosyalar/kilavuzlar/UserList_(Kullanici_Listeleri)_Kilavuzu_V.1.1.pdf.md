---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/UserList_(Kullanici_Listeleri)_Kilavuzu_V.1.1.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 15
sha256: 3752e9491b51a357862dbd1d9beeeb8ec386f6926ee285f546c2eb4322e5b818
boyut_bayt: 667647
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

USER LIST
       (Kullanıcı Listesi)


                  Eylül 2026

                   ANKARA

          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
                             Eklenen/Silinen/Değişen
Versiyon    Yayım Tarihi             Bölüm                                       Açıklama

  1.0       02.04.2026                      --           Kılavuzun ilk yayım tarihi
  1.1       30.09.2026                “2.1 UserList”     İlgili bölüme test erişim adresleri eklenmiştir.
  1.1       30.09.2026             “3. USER TEMP LIST”   İlgili bölüm açıklamaları güncellenmiştir.


   User List (Kullanıcı Listesi)                                                                 Eylül/2026
   Versiyon : 1.1                                                                                     2/15
1. GİRİŞ VE TEMEL KAVRAMLAR ................................................................................................ 4

2. USER LIST ............................................................................................................................... 4

       2.1 UserList ........................................................................................................................ 4

   2.1.1 User ............................................................................................................................... 5

       2.1.1.1 Identifier ................................................................................................................ 6

       2.1.1.2 Title ........................................................................................................................ 6

       2.1.1.3 Type ....................................................................................................................... 6

       2.1.1.4 First Creation Time ................................................................................................ 6

       2.1.1.5 Account Type ......................................................................................................... 6

       2.1.1.6 Documents ............................................................................................................. 7

       2.1.1.6.1 Alias..................................................................................................................... 8

3. USER TEMP LIST ................................................................................................................... 10

       3.1 UserTempList ............................................................................................................. 13

   3.1.1 User ............................................................................................................................. 13

       3.1.1.1 Identifier .............................................................................................................. 13

       3.1.1.2 NewIdentifier ....................................................................................................... 14

       3.1.1.3 ClosureDate ......................................................................................................... 14

       3.1.1.4 Status ................................................................................................................... 14

       3.1.1.5 RegistrationCode ................................................................................................. 14

       3.1.1.6 RegistrationDescription ....................................................................................... 15


User List (Kullanıcı Listesi)
Eylül/2026
Versiyon : 1.1                                                                                                                      3/15
1. GİRİŞ VE TEMEL KAVRAMLAR

Bu Kılavuz, User List içerisinde yer alan mükelleflere ait e-Fatura ve e-İrsaliye etiket bilgilerinin
paylaşıldığı XML dosyasının açıklama ve kullanım şartları ile kardinaliteler hakkında bilgi
vermek ve örnek kullanım şekillerini göstermek amacı ile hazırlanmıştır.

XML içerisinde yer alan her bir elemana ilişkin yapılan açıklamalar sırasında aşağıdaki tablo
yapısı kullanılacaktır.

 [Ortak Eleman:           [Ortak Eleman: Türkçe karşılığı]
 UBL adı]
 Kardinalite              Bu bölümde elemanın XML içerisindeki sırası ve kardinaliteleri verilerek
                          sunulmaktadır. Kardinaliteler aşağıdaki şekilde olabilir:
                              Zorunlu (1): Eleman zorunlu ve mutlaka bir tane bulunmak
                                 zorundadır.
                              Zorunlu (1..n): Eleman zorunlu ve en az bir tane bulunmak
                                 zorundadır. Eleman birden fazla tekrarlayabilir.
                              Seçimli (0..1): Eleman seçimlidir ve en çok bir tane bulunabilir.
 Açıklama                 XML içerisindeki elemanın ne amaçla kullanıldığı hakkında açıklama bu
                          bölümde sunulmaktadır.
 Kullanım                 XML içerisindeki, Kimlik Bilgisi, Unvan ya da Ad Soyad Bilgisi, Mükellef
                          Tipi, İlk Eklenme Tarihi, Kullandığı Yöntem ve Etiket Bilgileri
                          elemanlarının kullanımına ilişkin kısıtlar detaylı olarak açıklanır.
 Örnek                    User List XML örneği bu bölümde sunulmaktadır.


2. USER LIST
       2.1 UserList
Kılavuzda belirtilen elemanlar ve Türkçe karşılıkları aşağıdaki gibidir.


                       Elemanın Adı                               Türkçe Karşılığı
   1      User                                   Mükellef Bilgilerinin Bulunduğu Alandır.
   2      Identifier                             Mükellef Kimlik Numarası
   3      Title                                  Mükellef Unvan / Ad Soyad
   4      Type                                   Mükellef Tipi Kamu / Özel
   5      FirstCreationTime                      Mükellefin İlk Eklenme Tarihi
   6      AccountType                            Mükellefin Kullandığı Yöntem
   7      Documents                              e-Fatura / e-İrsaliye Etiket Bilgileri

User List (Kullanıcı Listesi)                                                             Eylül/2026
Versiyon : 1.1                                                                              4/15
Yukarıdaki tabloda yer alan elemanların her birine ait açıklamalar izleyen bölümde
yapılacaktır. Açıklama yöntemi olarak öncelikle elemanın adı, kullanım şekli, eleman veya
sınıfın XML’ deki kullanılma durumu ve örneklere yer verilecektir.
Userlistin test tarafındaki GB ve PK urlleri aşağıdaki gibidir;
     https://merkeztest.gib.gov.tr/EFaturaMerkez/newUserPkListxml.zip
     https://merkeztest.gib.gov.tr/EFaturaMerkez/newUserGbListxml.zip

2.1.1 User

 User
 Kardinalite               Zorunlu (1..n)
 Açıklama                  Mükellef bilgilerinin bulunduğu alandır.
 Kullanım                  Mükellefin kimlik ve etiket bilgilerinin bulunduğu alandır.
 Örnek                     <User>
                                  <Identifier>3900383669</Identifier>
                                  <Title>GELİR İDARESİ BAŞKANLIĞI</Title>
                                  <Type>KAMU</Type>
                                  <FirstCreationTime>2014-04-01T00:00:00</FirstCreationTime>
                                  <AccountType>ENTEGRASYON</AccountType>
                                  <Documents>
                                    <Document type="Invoice">
                                       <Alias>
                                         <Name>urn:mail:defaultgb@gib.gov.tr</Name>
                                         <CreationTime>2014-04-01T00:00:00</CreationTime>
                                       </Alias>
                                       <Alias>
                                         <Name>urn:mail:defaultgb@gmail.com</Name>
                                         <CreationTime>2014-04-01T00:00:00</CreationTime>
                                         <DeletionTime>2026-03-26T00:00:00</DeletionTime>
                                       </Alias>
                                    </Document>
                                    <Document type="DespatchAdvice">
                                       <Alias>
                                         <Name>urn:mail:irsaliyegb@gib.gov.tr</Name>
                                         <CreationTime>2014-04-01T00:00:00</CreationTime>
                                       </Alias>
                                       <Alias>
                                         <Name>urn:mail:defaultgb@ersamobilya.com</Name>
                                         <CreationTime>2014-04-01T00:00:00</CreationTime>
                                         <DeletionTime>2026-03-26T00:00:00</DeletionTime>
                                       </Alias>
                                    </Document>
                                  </Documents>
                                </User>

User List (Kullanıcı Listesi)                                                            Eylül/2026
Versiyon : 1.1                                                                             5/15
    2.1.1.1 Identifier
 Identifier
 Kardinalite               Zorunlu (1)
 Açıklama                  Kimlik numarası alanıdır.
 Kullanım                  Bu elemana VKN ise 10 hane, TCKN ise 11 hane yazılır.
 Örnek                     <Identifier>3900383669</Identifier>


     2.1.1.2 Title
 Title
 Kardinalite               Zorunlu (1)
 Açıklama                  Unvan alanıdır.
 Kullanım                  Bu elemana Mükellefin Unvan ya da Ad Soyad bilgisi girilir.
 Örnek                     <Title>Gelir İdaresi Başkanlığı</Title>


     2.1.1.3 Type
 Type
 Kardinalite               Zorunlu (1)
 Açıklama                  Mükellef Tipi alanıdır.
 Kullanım                  Bu elemana mükellefin “KAMU” ya da “OZEL” kurum olduğu bilgisi
                           yazılır.
 Örnek                     <Type>KAMU</Type>
                           <Type>OZEL</Type>

     2.1.1.4 First Creation Time
 FirstCreationTime
 Kardinalite       Zorunlu (1)
 Açıklama              Mükellefin ilk eklendiği tarihtir.
 Kullanım              Bu elemana mükellefin ilk eklenme tarihi bilgisi yazılır.
 Örnek                 <FirstCreationTime>2021-03-09T15:36:56</FirstCreationTime>


     2.1.1.5 Account Type
 AccountType
 Kardinalite           Zorunlu (1)
 Açıklama              Mükellefin kullandığı yöntemdir.
 Kullanım              Bu elemana mükellefin kullandığı yöntem yazılır. Bu yöntemler;
                       “GIBPORTAL”, “ENTEGRASYON” ve “OZELENTEGRASYON” yöntemidir.
 Örnek                 <AccountType>GIBPORTAL</AccountType>


User List (Kullanıcı Listesi)                                                            Eylül/2026
Versiyon : 1.1                                                                            6/15
     2.1.1.6 Documents
 Documents
 Kardinalite           Zorunlu (1) : Document
                       Zorunlu (1..n) : Alias
 Açıklama              Mükellefin etiket bilgilerinin yazıldığı alandır.
 Kullanım              Bu elemana mükellefin kullandığı e-Fatura ve e-İrsaliye etiket bilgileri ile
                       eklendiği ve silindiği tarih bilgileri yazılır.

                       Document: Fatura ya da İrsaliye etiket bilgilerini belirtir.
                       Alias: Etiket bilgilerinin yazıldığı alandır. Bknz. Alias

 Örnek                 <Documents>
                         <Document type="Invoice">
                           <Alias>
                             <Name>urn:mail:efaturagb@hotmail.com</Name>
                               <CreationTime>2021-03-11T18:25:55</CreationTime>
                           </Alias>
                           <Alias>
                             <Name> urn:mail:efaturagb@gmail.com</Name>
                               <CreationTime>2021-03-09T15:36:56</CreationTime>
                               <DeletionTime>2023-07-10T09:46:59</DeletionTime>
                           </Alias>
                         </Document>
                         <Document type="DespatchAdvice">
                           <Alias>
                             <Name>urn:mail:irsaliyegb@hotmail.com</Name>
                               <CreationTime>2025-06-30T14:51:42</CreationTime>
                           </Alias>
                           <Alias>
                             <Name>urn:mail:irsaliyegb@gmail.com</Name>
                               <CreationTime>2025-06-30T14:51:42</CreationTime>
                               <DeletionTime>2026-01-01T09:46:59</DeletionTime>
                           </Alias>
                         </Document>
                       </Documents>


User List (Kullanıcı Listesi)                                                            Eylül/2026
Versiyon : 1.1                                                                              7/15
     2.1.1.6.1 Alias
 Alias
 Kardinalite           Zorunlu (1) : Name
                       Zorunlu (1) : CreationTime
                       Seçimli (0..1) : DeletionTime
 Açıklama              Mükellefin etiket bilgilerinin yazıldığı alandır.
 Kullanım              Bu elemana mükellefin kullandığı e-Fatura ve e-İrsaliye etiket bilgileri ile
                       eklendiği ve silindiği tarih bilgileri yazılır.
                       Name: Fatura ya da İrsaliye etiket bilgilerini belirtir.
                       CreationTime: Etiketin açıldığı tarih bilgisini belirtir.
                       DeletionTime: Etiketin silindiği tarih bilgisini belirtir.

 Örnek                 <Documents>
                         <Document type="Invoice">
                           <Alias>
                             <Name>urn:mail:efaturagb@hotmail.com</Name>
                               <CreationTime>2021-03-11T18:25:55</CreationTime>
                           </Alias>
                           <Alias>
                             <Name> urn:mail:efaturagb@gmail.com</Name>
                               <CreationTime>2021-03-09T15:36:56</CreationTime>
                               <DeletionTime>2023-07-10T09:46:59</DeletionTime>
                           </Alias>
                         </Document>
                         <Document type="DespatchAdvice">
                           <Alias>
                             <Name>urn:mail:irsaliyegb@hotmail.com</Name>
                               <CreationTime>2025-06-30T14:51:42</CreationTime>
                           </Alias>
                           <Alias>
                             <Name>urn:mail:irsaliyegb@gmail.com</Name>
                               <CreationTime>2025-06-30T14:51:42</CreationTime>
                               <DeletionTime>2026-01-01T09:46:59</DeletionTime>
                           </Alias>
                         </Document>
                       </Documents>


User List (Kullanıcı Listesi)                                                            Eylül/2026
Versiyon : 1.1                                                                             8/15
User List Örnek xml yapısı aşağıdaki gibidir.

<UserList>
  <User>
    <Identifier>3900383669</Identifier>
    <Title>GELİR İDARESİ BAŞKANLIĞI</Title>
    <Type>KAMU</Type>
    <FirstCreationTime>2014-04-01T00:00:00</FirstCreationTime>
    <AccountType>ENTEGRASYON</AccountType>
    <Documents>
      <Document type="Invoice">
         <Alias>
           <Name>urn:mail:defaultgb@gib.gov.tr</Name>
           <CreationTime>2014-04-01T00:00:00</CreationTime>
         </Alias>
         <Alias>
           <Name>urn:mail:defaultgb@gmail.com</Name>
           <CreationTime>2014-04-01T00:00:00</CreationTime>
           <DeletionTime>2026-03-26T00:00:00</DeletionTime>
         </Alias>
      </Document>
      <Document type="DespatchAdvice">
         <Alias>
           <Name>urn:mail:irsaliyegb@gib.gov.tr</Name>
           <CreationTime>2014-04-01T00:00:00</CreationTime>
         </Alias>
         <Alias>
           <Name>urn:mail:irsaliyegb@gmail.com</Name>
           <CreationTime>2014-04-01T00:00:00</CreationTime>
           <DeletionTime>2026-03-26T00:00:00</DeletionTime>
         </Alias>
      </Document>
    </Documents>
  </User>
</UserList>


User List (Kullanıcı Listesi)                                    Eylül/2026
Versiyon : 1.1                                                     9/15
3. USER TEMP LIST

509 Sıra No.lu Vergi Usul Kanunu Genel Tebliğinde yer alan düzenlemeler kapsamında
hesapları kapatılan mükelleflerin bilgilerinin ve sicil entegrasyonu işlemlerinin sonuçlarının
takip edilebilmesi amacıyla aşağıda kullanım detaylarına yer verilen “UserTempList”
oluşturulmuştur.

UsertempListe ait test url bilgisi aşağıdaki gibidir;

     https://merkeztest.gib.gov.tr/EFaturaMerkez/newUserTempListxml.zip

Yukarıda belirtilen durumlara ait kayıtların özel entegratörler tarafından takip edilebilmesi
amacıyla “UserTempList”e girdiği tarihi takip eden 7 gün boyunca söz konusu kayıtlar belirtilen
listede kalmaya devam edecektir. “UserTempList”de yer alan mükelleflerin bağlı olduğu özel
entegratörlerin, “ClosureDate” elemanında yazan tarih/zaman itibarıyla mükellefin tüm e-
Belge hesaplarını kapatma yükümlülüğü bulunmaktadır. Bu yükümlülük ile ilgili yapılması
gereken kontroller aşağıda açıklanmıştır.

  “Status” elemanının değeri “1”, “3” ve “5” olan kayıtların “RegistrationCode” alanının
      değerinin boş olması veya “096” ve “083“ olması durumunda; özel entegratörlerin,
      “ClosureDate” elemanında yazan tarih/zaman itibarıyla mükellefin tüm e-Belge
      hesaplarını kapatarak belge düzenleme engeli getirmesi gerekmektedir. Özel
      entegratörler hesapları kapatılan mükelleflerin e-Arşiv Uygulamaları kapsamında
      Başkanlığa gönderilmesi gereken e-Arşiv Raporlarını, kapatma tarihinden (ClosureDate)
      itibaren 24 saat içinde (Bu kapsamda sadece belge tarihi (IssueDate), kapatılma
      tarihinden (ClosureDate) önceki veya aynı tarihli olan belgelere ait bilgiler gönderilebilir.)
      göndermek zorundadır.


  “Status” elemanının değeri “1”, “3” ve “5” olan kayıtların “RegistrationCode” alanının
      değerinin dolu olması ancak “096” ve “083“ değerlerinden farklı değerler alması
      durumunda; özel entegratörler, “ClosureDate” elemanında yazan tarih/zaman itibarıyla
      mükellefin tüm e-Belge hesaplarını aşağıda belirtilen süre boyunca takip ederek süre
      bitimi itibarıyla kapatacaktır.

User List (Kullanıcı Listesi)                                                            Eylül/2026
Versiyon : 1.1                                                                            10/15
     Bu durumda olan kullanıcıların düzenlediği e-Belge işlemleri için;

        “ClosureDate” elemanında yazan tarihten başlamak kaydıyla 7 gün boyunca
           “ClosureDate”ten önceki tarihlere belge düzenleme imkânı sağlanacaktır.
        Düzenlenecek belgede yer alan “IssueDate”, “ClosureDate”ten sonraki bir tarih ise
           e-Belge düzenlenmesine izin verilmeyecektir.
        “ClosureDate” elemanında yazan tarihi takip eden 7. günün sonunda
           “UserTempList” den kullanıcı kaydı çıkarılan mükelleflerin e-Belge hesapları
           kapatılacaktır. Örneğin; “ClosureDate” elemanında yazan tarihin “1.8.2026” olması
           durumunda kullanıcının e-Belge hesapları “9.8.2026” tarihi saat 00.00’da
           kapatılmalıdır.

     Bu durumda olan kullanıcılara düzenlenen e-Fatura ve e-İrsaliye işlemleri için;

        “ClosureDate” elemanında yazan tarihten başlamak kaydıyla 7 gün boyunca
           “ClosureDate”ten önceki tarihlere e-Fatura ve e-İrsaliye düzenleme imkânı
           sağlanacaktır.
        Düzenlenecek belgede yer alan “IssueDate” tarihi “ClosureDate”ten sonraki bir tarih
           ise e-Fatura kullanıcısı olan ve “ClosureDate” itibarıyla kapanan mükellef için e-
           Fatura düzenlenemeyecek, gerekmesi halinde e-Arşiv Fatura düzenlenebilecektir.
        Düzenlenecek belgede yer alan “IssueDate”, “ClosureDate”ten sonraki bir tarih ise
           e-İrsaliye kullanıcısı olan ve “ClosureDate” itibarıyla kapanan mükellef için sanal
           alıcılı e-İrsaliye düzenlenmesi gerekmektedir.
        “ClosureDate” elemanında yazan tarihi takip eden 7. günün sonunda
           “UserTempLıst” den kullanıcı kaydı çıkarılan mükelleflerin e-Belge hesapları
           kapatılacaktır. Örneğin; “ClosureDate” elemanında yazan tarih “1.8.2026” olması
           durumunda kullanıcının e-Belge hesapları “9.8.2026” tarihi saat 00:00’da
           kapatılmalıdır.
  “Status” elemanının değeri “1”, “3” ve “5” olan kayıtların “RegistrationCode” alanının
      değerinin “058” ve “094” olması durumunda; nevi değişikliği sonucu mükellefin
      “NewIdentifier” alanında bulunan vergi kimlik numarası ya da Türkiye Cumhuriyeti Kimlik
      Numarası hali hazırda eski neviye bağlı özel entegratörlerin hesaplarına Başkanlık


User List (Kullanıcı Listesi)                                                          Eylül/2026
Versiyon : 1.1                                                                           11/15
      tarafından bağlanacaktır. Bu işlemler için özel entegratörlerin, Başkanlığa kullanıcı açma
      zarfı (HR-xml) göndermesine gerek bulunmamaktadır.
  “RegistrationCode” alanının değerinin “016” ve “073” olması durumunda unvan
      değişikliği işlemi Başkanlığımız tarafından yapılarak “UserList” güncellenecektir. Bu
      değişikliğin takip edilerek özel entegratölerin kullanıcı hesaplarındaki unvanların
      güncellenmesi gerekmektedir.
  “UserTempLıst”de “RegistrationCode” alanının değeri boş olan kayıtlarda yer alan
      mükelleflerin tekrar hesaplarının açılması durumunda, söz konusu mükellefin bilgileri,
      hesapları kapanmadan önceki bilgileri içerecek şekilde “UserList” içinde yayımlanacaktır.
      Özel entegratörlerin, daha önce kendisine bağlı olan ve e-Belge hesapları tekrar açılan
      mükellefler için kullanıcı açma (HR-xml) işlemlerini tekrar yapmalarına gerek
      bulunmamaktadır.
“RegistrationCode” ve “RegistrationDescription” alanlarında yer alabilecek bilgiler aşağıdaki
tabloda yer almaktadır.
                                İşlem
           İşlem Adı                                         İşlem Türü Açıklama
                                 Türü
    TERK                         005    Terk
    TERK                        007     Ölüm/Tasfiye/Ort.Boz. Halinde Terk
    TERK                        009     Vir Terk
    TERK                        010     Resen Terk
    TERK                        044     6102 sayılı Kanunun Geçici 7. Maddesine Göre Terk
    TERK                        045     İflas Terk
    TERK                        078     670 sayılı KHK Kapsamına Göre Terk
                                        Elektronik Tescil Olan Tüzel Kişinin İlk Yoklamada
    TERK                        079
                                        Bulunamadığından Terk
    TERK                        083     153/A Kapsamında Meslek Mensubunun Terki
                                        İnteraktif Vergi Dairesi Üzerinden Mükellefiyet Tesisinde İlk
    TERK                        084
                                        Yoklamada Bulunamadığından Terk
                                        Elden/Posta Yolu ile İşe Başlama Bildirimi Mükellefiyet
    TERK                        085
                                        Tesisinde İlk Yoklamada Bulunamadığından Terk
    TERK                        096     160/A Kapsamında Terk
    BİRLEŞME                    055     Birleşme Halinde Terk
    BİRLEŞME                    056     Devir Halinde Terk
    BÖLÜNME                     057     Tam Bölünme Halinde Terk
    NEVİ DEĞİŞİKLİĞİ            058     Nevi Değişikliği Halinde Terk
    NEVİ DEĞİŞİKLİĞİ            094     Nevi Değişikliği
    UNVAN DEĞİŞİKLİĞİ           016     Ünvan Değişikliği
    UNVAN DEĞİŞİKLİĞİ           073     Mernisten Nüfus Durum Güncellemesi
User List (Kullanıcı Listesi)                                                             Eylül/2026
Versiyon : 1.1                                                                              12/15
     3.1 UserTempList
Kılavuzda belirtilen elemanlar ve Türkçe karşılıkları aşağıdaki gibidir.

                    Elemanın Adı                                 Türkçe Karşılığı
     1    User                               Mükellef Bilgi Alanı
     2    Identifier                         Mükellef Kimlik Numarası
     3    NewIdentifier                      Yeni Mükellef Kimlik Numarası
     4    ClosureDate                        Mükellef e-Belge Hesaplarının Sonlandırıldığı Tarih
     5    Status                             Mükellefin Durumu
          RegistrationCode                   Mükellefin Başkanlık Sicil Kayıtlarında Yer Alan
     6
                                             Değişiklik Kodu
          RegistrationDescription            Mükellefin Başkanlık Sicil Kayıtlarında Yer Alan
     7
                                             Değişikliğin Açıklaması


Yukarıdaki tabloda yer alan elemanların her birine ait açıklamalar izleyen bölümde
yapılacaktır. Açıklama yöntemi olarak öncelikle elemanın adı, kullanım şekli, eleman veya
sınıfın XML’ deki kullanılma durumu ve örneklere yer verilecektir.
3.1.1 User

 User
 Kardinalite               Zorunlu (1..n)
 Açıklama                  Mükellef bilgilerinin bulunduğu alandır.
 Kullanım                  Mükellefin kimlik ve sicil bilgilerinin bulunduğu alandır.
 Örnek                     <User>
                               <Identifier>3900383669</Identifier>
                               <NewIdentifier></NewIdentifier>
                               <ClosureDate>20260826</ClosureDate>
                               <Status>1</Status>
                               <RegistrationCode>103010</RegistrationCode>
                               <RegistrationDescription>Resen Terk</RegistrationDescription>
                             </User>

     3.1.1.1 Identifier
 Identifier
 Kardinalite               Zorunlu (1)
 Açıklama                  Kimlik Numarası alanıdır.
 Kullanım                  Bu elemana VKN ise 10 hane, TCKN ise 11 hane yazılır.
 Örnek                     <Identifier>3900383669</Identifier>


User List (Kullanıcı Listesi)                                                           Eylül/2026
Versiyon : 1.1                                                                            13/15
     3.1.1.2 NewIdentifier
 NewIdentifier
 Kardinalite               Zorunlu (1)
 Açıklama                  Mükellefin sicilde nevi değişikliği halinde yeni nevinin kimlik
                           numarasının yazıldığı alandır.
 Kullanım                  Bu elemana VKN ise 10 hane, TCKN ise 11 hane yazılır.
 Örnek                     <NewIdentifier>3900383669</ NewIdentifier >

     3.1.1.3 ClosureDate
 ClosureDate
 Kardinalite               Zorunlu (1)
 Açıklama                  e-Belge hesaplarının sonlandırıldığı tarih bilgisinin yazıldığı alandır.
 Kullanım                  Tarih bilgisi girilir.
 Örnek                     <ClosureDate>20260316</ClosureDate>


     3.1.1.4 Status
 Status
 Kardinalite               Zorunlu (1)
 Açıklama                  Mükellefin durumunun belirtildiği alandır.
                           Bu eleman 1, 3 ve 5 değerleri alabilir.
                           “1” Değeri: Başkanlık tarafından 509 Sıra No.lu VUK Genel Tebliğ
                           kapsamında başvurusu olan ve e-Belge hesapları kapatılan
                           mükellefleri tanımlar.
                           “3” Değeri: Başkanlık tarafından 507 Sıra No.lu VUK Genel Tebliğ
                           kapsamında başvurusu olan ve e-Belge hesapları kapatılan
                           mükellefleri tanımlar.
                           “5” Değeri: Başkanlık tarafından 509 Sıra No.lu VUK Genel Tebliğ ve
                           507 Sıra No.lu VUK Genel Tebliğ kapsamında başvurusu olan ve e-
                           Belge hesapları kapatılan mükellefleri tanımlar.
 Kullanım                  Bu elaman 1, 3 ve 5 gelecektir.
 Örnek                     <Status>1</Status>


     3.1.1.5 RegistrationCode
 RegistrationCode
 Kardinalite               Zorunlu (1)
 Açıklama                  Mükellefin e-Belge hesap tanımlarında değişiklik yapılmasını
                           gerektiren Başkanlık sicil durum kodunun belirtildiği alandır.
 Kullanım                  Bu elamana sicil durum kodu yazılacaktır. “RegistrationCode”
                           alanında dönen (6) haneli değerin ilk (3) hanesi “101 - Gerçek Kişi”,
                           “102 - Adi Ortaklık” ve “103 - Tüzel Kişi” bilgisini, son (3) hanesi sicil
                           işlem türü bilgisini ifade eder.
 Örnek                     <RegistrationCode>103010</RegistrationCode>

User List (Kullanıcı Listesi)                                                               Eylül/2026
Versiyon : 1.1                                                                               14/15
     3.1.1.6 RegistrationDescription
 RegistrationCode
 Kardinalite               Zorunlu (1)
 Açıklama                  Mükellefin e-Belge hesap tanımlarında değişiklik yapılmasını
                           gerektiren Başkanlık sicil işlem türü açıklamasının belirtildiği alandır.
 Kullanım                  Bu elaman sicil durum kodu açıklaması yazılacaktır.
 Örnek                     <RegistrationDescription>Resen Terk</RegistrationDescription>


User Temp List Örnek xml yapısı aşağıdaki gibidir.

<UserTempList>
  <User>
    <Identifier>3900383669</Identifier>
    <NewIdentifier></NewIdentifier>
    <ClosureDate>20260826</ClosureDate>
    <Status>1</Status>
    <RegistrationCode>103010</RegistrationCode>
    <RegistrationDescription>Resen Terk</RegistrationDescription>
  </User>
</UserTempList>


User List (Kullanıcı Listesi)                                                             Eylül/2026
Versiyon : 1.1                                                                               15/15
