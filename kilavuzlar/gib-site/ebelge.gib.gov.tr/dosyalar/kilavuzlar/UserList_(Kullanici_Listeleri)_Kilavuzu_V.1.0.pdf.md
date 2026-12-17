---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/UserList_(Kullanici_Listeleri)_Kilavuzu_V.1.0.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 13
sha256: a5681392a940c15290d17df1674a5531dc4789696511fdb2e0b05988ced649a9
boyut_bayt: 639334
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

USER LIST
       (Kullanıcı Listesi)


                  Nisan 2026

                   ANKARA

          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
                                   Eklenen/Silinen/Değişen
Versiyon     Yayım Tarihi                  Bölüm                                    Açıklama

  1.0        02.04.2026                      --              Kılavuzun ilk yayım tarihi


   User List (Kullanıcı Listesi)                                                               Nisan/2026
   Versiyon : 1.0                                                                                2/13
1. GİRİŞ VE TEMEL KAVRAMLAR ................................................................................................ 4

2. USER LIST ............................................................................................................................... 4

       2.1 UserList ........................................................................................................................ 4

   2.1.1 User ............................................................................................................................... 5

       2.1.1.1 Identifier ................................................................................................................ 6

       2.1.1.2 Title ........................................................................................................................ 6

       2.1.1.3 Type ....................................................................................................................... 6

       2.1.1.4 First Creation Time ................................................................................................ 6

       2.1.1.5 AccountType .......................................................................................................... 6

       2.1.1.6 Documents ............................................................................................................. 7

       2.1.1.6.1 Alias..................................................................................................................... 8

3. USER TEMP LIST ................................................................................................................... 10

       3.1 UserTempList ............................................................................................................. 10

   3.1.1 User ............................................................................................................................. 11

       3.1.1.1 Identifier .............................................................................................................. 11

       3.1.1.2 NewIdentifier ....................................................................................................... 11

       3.1.1.3 ClosureDate ......................................................................................................... 12

       3.1.1.4 Status ................................................................................................................... 12

       3.1.1.5 RegistrationCode ................................................................................................. 12

       3.1.1.6 RegistrationDescription ....................................................................................... 12


User List (Kullanıcı Listesi)                                                                                                  Nisan/2026
Versiyon : 1.0                                                                                                                      3/13
1. GİRİŞ VE TEMEL KAVRAMLAR

Bu Kılavuz, User List içerisinde yer alan mükelleflere ait e-Fatura ve e-İrsaliye etiket bilgilerinin
paylaşıldığı XML dosyasının açıklama ve kullanım şartları ile kardinaliteler hakkında bilgi
vermek ve örnek kullanım şekillerini göstermek amacı ile hazırlanmıştır.

XML içerisinde yer alan her bir elemana ilişkin yapılan açıklamalar sırasında aşağıdaki tablo
yapısı kullanılacaktır.

 [Ortak Eleman:             [Ortak Eleman: Türkçe karşılığı]
 UBL adı]
 Kardinalite                Bu bölümde elemanın XML içerisindeki sırası ve kardinaliteleri verilerek
                            sunulmaktadır. Kardinaliteler aşağıdaki şekilde olabilir:
                                Zorunlu (1): Eleman zorunlu ve mutlaka bir tane bulunmak
                                   zorundadır.
                                Zorunlu (1..n): Eleman zorunlu ve en az bir tane bulunmak
                                   zorundadır. Eleman birden fazla tekrarlayabilir.
                                Seçimli (0..1): Eleman seçimlidir ve en çok bir tane bulunabilir.
 Açıklama                   XML içerisindeki elemanın ne amaçla kullanıldığı hakkında açıklama bu
                            bölümde sunulmaktadır.
 Kullanım                   XML içerisindeki, Kimlik Bilgisi, Unvan ya da Ad Soyad Bilgisi, Mükellef
                            Tipi, İlk Eklenme Tarihi, Kullandığı Yöntem ve Etiket Bilgileri
                            elemanlarının kullanımına ilişkin kısıtlar detaylı olarak açıklanır.
 Örnek                      User List XML örneği bu bölümde sunulmaktadır.


2. USER LIST
        2.1 UserList
Kılavuzda belirtilen elemanlar ve Türkçe karşılıkları aşağıdaki gibidir.


                        Elemanın Adı                                Türkçe Karşılığı
    1      User                                    Mükellef Bilgilerinin Bulunduğu Alandır.
    2      Identifier                              Mükellef Kimlik Numarası
    3      Title                                   Mükellef Unvan / Ad Soyad
    4      Type                                    Mükellef Tipi Kamu / Özel
    5      FirstCreationTime                       Mükellefin İlk Eklenme Tarihi
    6      AccountType                             Mükellefin Kullandığı Yöntem
    7      Documents                               e-Fatura / e-İrsaliye Etiket Bilgileri

User List (Kullanıcı Listesi)                                                               Nisan/2026
Versiyon : 1.0                                                                                4/13
Yukarıdaki tabloda yer alan elemanların her birine ait açıklamalar izleyen bölümde
yapılacaktır. Açıklama yöntemi olarak öncelikle elemanın adı, kullanım şekli, eleman veya
sınıfın XML’ deki kullanılma durumu ve örneklere yer verilecektir.


2.1.1 User

 User
 Kardinalite                    Zorunlu (1..n)
 Açıklama                       Mükellef bilgilerinin bulunduğu alandır.
 Kullanım                       Mükellefin Kimlik ve Etiket bilgilerinin bulunduğu alandır.
 Örnek                          <User>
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


User List (Kullanıcı Listesi)                                                                 Nisan/2026
Versiyon : 1.0                                                                                   5/13
     2.1.1.1 Identifier
 Identifier
 Kardinalite                    Zorunlu (1)
 Açıklama                       Kimlik Numarası alanıdır.
 Kullanım                       Bu elemana VKN ise 10 hane, TCKN ise 11 hane yazılır.
 Örnek                          <Identifier>3900383669</Identifier>


     2.1.1.2 Title
 Title
 Kardinalite                    Zorunlu (1)
 Açıklama                       Unvan alanıdır.
 Kullanım                       Bu elemana Mükellefin Unvan ya da Ad Soyad bilgisi girilir.
 Örnek                          <Title>Gelir İdaresi Başkanlığı</Title>


     2.1.1.3 Type
 Title
 Kardinalite                    Zorunlu (1)
 Açıklama                       Mükellef Tipi alanıdır.
 Kullanım                       Bu elemana mükellefin “KAMU” ya da “OZEL” kurum olduğu bilgisi
                                yazılır.
 Örnek                          <Type>KAMU</Type>
                                <Type>OZEL</Type>

     2.1.1.4 First Creation Time
 Title
 Kardinalite             Zorunlu (1)
 Açıklama                Mükellefin ilk eklendiği tarihtir.
 Kullanım                Bu elemana mükellefin ilk eklenme tarihi Bilgisi yazılır.
 Örnek                   <FirstCreationTime>2021-03-09T15:36:56</FirstCreationTime>


     2.1.1.5 AccountType
 Title
 Kardinalite             Zorunlu (1)
 Açıklama                Mükellefin kullandığı yöntemdir.
 Kullanım                Bu elemana mükellefin kullandığı yöntem yazılır. Bu yöntemler;
                         “GIBPORTAL”, “ENTEGRASYON” ve “OZELENTEGRASYON” yöntemidir.
 Örnek                   <AccountType>GIBPORTAL</AccountType>


User List (Kullanıcı Listesi)                                                                 Nisan/2026
Versiyon : 1.0                                                                                  6/13
     2.1.1.6 Documents
 Title
 Kardinalite             Zorunlu (1) : Document
                         Zorunlu (1..n) : Alias
 Açıklama                Mükellefin etiket bilgilerinin yazıldığı alandır.
 Kullanım                Bu elemana mükellefin kullandığı e-Fatura ve e-İrsaliye Etiket Bilgileri ile
                         Eklendiği ve Silindiği Tarih bilgileri yazılır.

                         Document : Fatura ya da İrsaliye etiket bilgilerini belirtir.
                         Alias : Etiket bilgilerinin yazıldığı alandır. Bknz. Alias
 Örnek                   <Documents>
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


User List (Kullanıcı Listesi)                                                             Nisan/2026
Versiyon : 1.0                                                                               7/13
     2.1.1.6.1 Alias
 Title
 Kardinalite             Zorunlu (1) : Name
                         Zorunlu (1) : CreationTime
                         Seçimli (0..1) : DeletionTime
 Açıklama                Mükellefin etiket bilgilerinin yazıldığı alandır.
 Kullanım                Bu elemana mükellefin kullandığı e-Fatura ve e-İrsaliye Etiket Bilgileri ile
                         Eklendiği ve Silindiği Tarih bilgileri yazılır.
                         Name : Fatura ya da İrsaliye etiket bilgilerini belirtir.
                         CreationTime : Etiketin açıldığı tarih bilgisini belirtir.
                         DeletionTime : Etiketin silindiği tarih bilgisini belirtir.
 Örnek                   <Documents>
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


User List (Kullanıcı Listesi)                                                              Nisan/2026
Versiyon : 1.0                                                                                8/13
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


User List (Kullanıcı Listesi)                                    Nisan/2026
Versiyon : 1.0                                                      9/13
3. USER TEMP LIST

509 Sıra No.lu Vergi Usul Kanunu Genel Tebliğinde yer alan düzenlemeler kapsamında
hesapları kapatılan mükelleflerin bilgilerinin ve sicil entegrasyonu işlemlerinin sonuçlarının (e-
Belge uygulamalarında sicil entegrasyonu süreci tamamlandığında kullanılacaktır.) takip
edilebilmesi        amacıyla    aşağıda   kullanım   detaylarına    yer    verilen    “UserTempLıst”
oluşturulmuştur.

“UserTempLıst”de yer alan kayıtlar listeye girdiği tarihi takip eden 7 gün boyunca belirtilen
listede kalmaya devam edecektir.

“UserTempLıst”de yer alan mükelleflerin bağlı olduğu özel entegratörlerin, “ClosureDate”
elemanında yazan tarih/zaman itibarıyla mükellefin tüm e-Belge hesaplarını kapatma
yükümlülüğü bulunmaktadır. Özel entegratörler, hesapları kapatılan mükelleflerin e-Arşiv
Uygulamaları kapsamında Başkanlığa gönderilmesi gereken e-Arşiv Raporlarını, kapatma
tarihinden (ClosureDate) itibaren 24 saat içinde (Bu kapsamda sadece belge tarihi (IssueDate)
kapatılma tarihinden (ClosureDate) önceki veya aynı tarihli olan belgelere ait bilgiler
gönderilebilir.) göndermek zorundadır.

“UserTempLıst”de yer alan mükelleflerin tekrar hesaplarının açılması durumunda, söz konusu
mükellefin bilgileri, hesapları kapanmadan önceki bilgileri içerecek şekilde “UserList” içinde
yayımlanacaktır. Özel entegratörlerin, daha önce kendisine bağlı olan ve e-Belge hesapları
tekrar açılan mükellefler için kullanıcı açma (HR-XML) işlemlerini tekrar yapmalarına gerek
bulunmamaktadır.

        3.1 UserTempList
Kılavuzda belirtilen elemanlar ve Türkçe karşılıkları aşağıdaki gibidir.

                        Elemanın Adı                               Türkçe Karşılığı
    1      User                                  Mükellef Bilgi Alanı
    2      Identifier                            Mükellef Kimlik Numarası
    3      NewIdentifier                         Yeni Mükellef Kimlik Numarası
    4      ClosureDate                           Mükellef e-Belge Hesaplarının Sonlandırıldığı
                                                 Tarih
    5      Status                                Mükellefin Durumu

User List (Kullanıcı Listesi)                                                             Nisan/2026
Versiyon : 1.0                                                                              10/13
          RegistrationCode                             Mükellef e-Belge Hesaplarının Sonlandırılma
    6
                                                       Kodu
          RegistrationDescription                      Mükellef e-Belge Hesaplarının Sonlandırılma
    7
                                                       Gerekçesi


Yukarıdaki tabloda yer alan elemanların her birine ait açıklamalar izleyen bölümde
yapılacaktır. Açıklama yöntemi olarak öncelikle elemanın adı, kullanım şekli, eleman veya
sınıfın XML’ deki kullanılma durumu ve örneklere yer verilecektir.
3.1.1 User

 User
 Kardinalite                    Zorunlu (1..n)
 Açıklama                       Mükellef bilgilerinin bulunduğu alandır.
 Kullanım                       Mükellefin Kimlik ve Sicil bilgilerinin bulunduğu alandır.
 Örnek                          <User>
                                    <Identifier>3900383669</Identifier>
                                    <NewIdentifier></NewIdentifier>
                                    <ClosureDate>20260326</ClosureDate>
                                    <Status>1</Status>
                                    <RegistrationCode>861</RegistrationCode>
                                    <RegistrationDescription>bu bir denemedir</RegistrationDescription>
                                  </User>


        3.1.1.1 Identifier
 Identifier
 Kardinalite                    Zorunlu (1)
 Açıklama                       Kimlik Numarası alanıdır.
 Kullanım                       Bu elemana VKN ise 10 hane, TCKN ise 11 hane yazılır.
 Örnek                          <Identifier>3900383669</Identifier>


        3.1.1.2 NewIdentifier
 NewIdentifier
 Kardinalite                    Zorunlu (1)
 Açıklama                       Mükellefin sicilde nevi değişikliği, bölünme veya birleşme vb.
                                durumlarda yeni kimlik numarasının yazıldığı alandır.
 Kullanım                       Bu elemana VKN ise 10 hane, TCKN ise 11 hane yazılır.
 Örnek                          <NewIdentifier>3900383669</ NewIdentifier >


User List (Kullanıcı Listesi)                                                                     Nisan/2026
Versiyon : 1.0                                                                                       11/13
     3.1.1.3 ClosureDate
 ClosureDate
 Kardinalite                    Zorunlu (1)
 Açıklama                       Mükellefin e-Belge hesaplarının sonlandırıldığı tarih bilgisinin yazıldığı
                                alandır.
 Kullanım                       Tarih bilgisi girilir.
 Örnek                          <ClosureDate>20260316</ClosureDate>


     3.1.1.4 Status
 Status
 Kardinalite                    Zorunlu (1)
 Açıklama                       Mükellefin durumunun belirtildiği alandır. Bu alanın değeri 1
                                olduğunda, ilgili kullanıcıların tüm e-Belge hesapları kapatılmalıdır.
 Kullanım                       Bu elaman 1 gelecektir.
 Örnek                          <Status>1</Status>


     3.1.1.5 RegistrationCode
 RegistrationCode
 Kardinalite                    Zorunlu (1)
 Açıklama                       Mükellefin e-Belge hesaplarının sonlandırıldığına yönelik sicil durum
                                kodunun belirtildiği alandır.
 Kullanım                       Bu elamana sicil durum kodu yazılacaktır.
 Örnek                          <RegistrationCode></RegistrationCode>


     3.1.1.6 RegistrationDescription
 RegistrationCode
 Kardinalite                    Zorunlu (1)
 Açıklama                       Mükellefin e-Belge hesaplarının sonlandırıldığına ilişkin sicil durum
                                kodu açıklamasının belirtildiği alandır.
 Kullanım                       Bu elaman sicil durum kodu açıklaması yazılacaktır.
 Örnek                          <RegistrationDescription></RegistrationDescription>


User List (Kullanıcı Listesi)                                                                  Nisan/2026
Versiyon : 1.0                                                                                   12/13
User Temp List Örnek xml yapısı aşağıdaki gibidir.

<UserTempList>
  <User>
    <Identifier>3900383669</Identifier>
    <NewIdentifier></NewIdentifier>
    <ClosureDate>20260326</ClosureDate>
    <Status>1</Status>
    <RegistrationCode></RegistrationCode>
    <RegistrationDescription></RegistrationDescription>
  </User>
</UserTempList>


User List (Kullanıcı Listesi)                             Nisan/2026
Versiyon : 1.0                                              13/13
