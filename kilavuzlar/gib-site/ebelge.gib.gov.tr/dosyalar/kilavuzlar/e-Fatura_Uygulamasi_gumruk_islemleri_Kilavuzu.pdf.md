---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/e-Fatura_Uygulamasi_gumruk_islemleri_Kilavuzu.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 25
sha256: 979f3efe2fffb09851d24a1061e95a14adf29d58c0718ce8f671565918a273d4
boyut_bayt: 759244
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-FATURA UYGULAMASI
(Gümrük İşlemleri Kılavuzu)


         Ekim 2016
          ANKARA
        GELİR İDARESİ BAŞKANLIĞI
Denetim ve Uyum Yönetimi Daire Başkanlığı
  Versiyon          Yayım       Eklenen/Silinen/Değişen Bölüm                                       Açıklama
                    Tarihi
1.0              04.12.2015                         -                        Kılavuzun ilk yayımlanma zamanı
                                                                             İhracat faturası uygulama yanıtı eklendi, ihracat ve yolcu
                              İhracat faturası uygulama yanıtı eklendi,      beraber eşya GTB etiketleri belirlendi, aracı kurumların yolcu
1.1              24.08.2016                                                  beraber eşya gümrük onay zarfı aldığı posta kutusu
                              ihracat ve yolcu beraber eşya GTB etiketleri
                                                                             etikenlerinin standardı belirlendi.
1.2              14.10.2016


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                               Temmuz 2016
Versiyon : 1.1                                                                                                                3/25
Tanımlar ve Kısaltmalar ................................................................................................ 5

1 Giriş ........................................................................................................................... 7

2 İhracat Faturası .......................................................................................................... 7

2.1 İhracat Faturasının İş Akışı ve Roller ........................................................................ 7

2.2 Fatura ve Uygulama Yanıtı Formatı........................................................................ 10

3 Yolcu Beraberi Eşya İhracı Faturası ........................................................................... 15

3.1 Yolcu Beraberi Eşya İhracı Faturasının İş Akışı ve Roller ......................................... 15

3.2 Fatura ve Uygulama Yanıtı Formatı........................................................................ 19

4 EKLER ....................................................................................................................... 24

5 NOTLAR.................................................................................................................... 24


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                                Temmuz 2016
Versiyon : 1.1                                                                                                             4/25
Tanımlar ve Kısaltmalar
 BAŞKANLIK                 :    T.C. Maliye Bakanlığı Gelir İdaresi Başkanlığı


 e-Fatura                  :    Elektronik Fatura


 Gönderici Birim           :    e-Faturanın düzenlenmesinden ve gönderilmesinden sorumlu birim


 GÇB                       :    Gümrük Çıkış Belgesi


 GTB                       :    Gümrük ve Ticaret Bakanlığı


 HTTP                      :    (Hyper Text Transfer Protocol) Hiper Metin Transferi Protokolü


 HTTPS                     :    (Hyper Text Transfer Protocol Secure) Hiper Metin Transferi Protokolü –
                                Güvenli


 Merkez                    :    Gönderici Birim ile Posta Kutusu arasındaki iletişimi sağlayan ve denetleyen
                                birim


 Posta Kutusu              :    Gönderilen e-faturanın alınmasından sorumlu birim


 Schematron                :    XML şeması kontrol yazılımı


 SOAP                      :    (Simple Object Access Protocol) Basit Nesne Erişim Protokolü. Dağıtık
                                uygulamalarda ve web servislerinin haberleşmesinde kullanılmak üzere
                                tasarlanan, sunucu/istemci mantığına dayalı iletişim protokolü


 SSL                       :    (Secure Sockets Layer) Bilginin bütünlüğü ve gizliliği için, internet üzerinde iki
                                taraf arasında oluşan trafiğin şifrelenerek, gizliliğinin ve bütünlüğünün
                                korunmasını sağlayan bir protokol


 Şema                      :    XML dosyalarında taşınan verilerin nasıl yorumlanacağının belirtimi


 TCKN                      :    T.C. Kimlik Numarası


 VKN                       :    Vergi Kimlik Numarası


 Veritabanı                :    Çeşitli kaynaklardan elde edilen verilerin depolandığı veri yapısı


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                          Temmuz 2016
Versiyon : 1.1                                                                                       5/25
 VTYS                      :    Veritabanı Yönetim Sistemi


 W3C                       :    WWW Birliği


 Web Servisi               :    Bilgisayarlar arasında ağ üzerinden etkileşimi ve uyumluluğu sağlayan yazılım
                                sistemi


 WSDL                      :    (Web Services Description Language) Web Servislerinin tanımlandığı, erişim
                                ve işlev bilgilerinin detaylı olarak sunulduğu XML tabanlı metin işaretleme dili


 WS-I                      :    (Web Services Interoperability) Değişik web servis belirtimlerinin birlikte
                                çalışabilmesini sağlayan endüstri konsorsiyumu


 WS-I Basic Profile        :    SOAP, WSDL, UDDI gibi temel web servis belirtimlerinin birlikte
                                çalışabilmesini sağlayan profil


 XML                       :    (Extensible Markup Language) Verinin tanımlanması ve tarif edilmesi için
                                kullanılan genişletilebilir işaretleme dili


 XSD                       :    (XML Schema Definition) XML belgelerinin uyması gereken kuralların
                                belirlendiği metin işaretleme dili


 XSLT                      :    (Extensible     Stylesheet     Language       Transformations)   Genişletilebilir
                                Biçimlendirme Dili Dönüşümleri, XML dokümanlarını dönüştürmek için
                                kullanılan ve orijinal dokümanı değiştirmeden, yeni bir doküman
                                oluşturmaya olanak sağlayan XML tabanlı dil


 ZIP                       :    Veri sıkıştırma ve arşivleme formatı


 UBL                       :    (Universal Business Language) Evrensel İş Dili


 UBL-TR                    :    UBL Türkiye Özelleştirmesi


 Uygulama                  :    Elektronik Fatura Uygulaması


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                          Temmuz 2016
Versiyon : 1.1                                                                                   6/25
1 Giriş
Bu kılavuz, Elektronik Fatura Uygulamasında yolcu beraberi eşya ihracı ve ihracat faturalarını e-fatura
sistemine entegre etmek için uygulamaya ilişkin yazılım geliştireceklerin teknik konularda ihtiyaç
duyabilecekleri bilgileri vermek amacıyla hazırlanmıştır. Katma Değer Vergisi Genel Uygulama Tebliğinde
yer alan yolcu beraberi eşya istisnasından faydalanmak için verginin alıcıya iade edilmesi usullerinden
yalnızca yetki belgesine sahip aracı kurumlar tarafından iade yöntemini seçen mükellefler için
uygulanacaktır.

Kılavuzda ihracat ve yolcu beraberi eşya ihracı faturalarının elektronik olarak e-fatura sistemindeki
işleyişi ve iş akışı açıklanacak, yolcu beraberi eşya ihracı faturasında olması gereken ek bilgiler ve kurallar
anlatılacaktır.


2 İhracat Faturası
İhracat faturalarının e-fatura olarak düzenlenmesi zorunluluğu sadece Gümrük
Beyannamesi ekinde yer alan ihracat faturaları için geçerlidir.                        Diğer belgelerin (
Serbest Bölge İşlem Formu vb.) ekinde yer alan ihracat faturaları e-fatura kapsamında
değildir.


2.1         İhracat Faturasının İş Akışı ve Roller
İhracat faturasının elektronik gerçekleştirimi, kullanılan e-fatura formatının ek bilgilerle desteklenmiş
özelleşmiş halinin aşağıda tariflenen iş akışı ile yapılmasıdır.


Uygulamayı kullanarak fatura düzenlemek isteyen mükellefler;

    1- e-fatura sistemine kayıtlı olmalıdır,

    2-    Düzenleyecekleri ihracat faturalarının alıcıları bilgilerini Gümrük ve Ticaret Bakanlığı olarak
         düzenleyeceklerdir,

    3- Düzenlenen faturalar Gümrük ve Ticaret Bakanlığı sisteminde görünecektir,


İhracat faturalarının elektronik ortamda işleyişi için gerekli 4 farklı rol vardır.

Söz konusu roller ve tanımları ilgili başlıklar altında yer almaktadır.


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                              Temmuz 2016
Versiyon : 1.1                                                                                         7/25
2.1.1 Fatura Düzenleyen

İhracatta mükelleflerin karşılaşabileceği özellikli durumlar ve sorunlara hızlı bir şekilde
aksiyon alınması gerekliliği, uygulamanın mobil araçlar vasıtasıyla da kullanımını önemli
hale getirmektir. Bu kapsamda GİB Portal uygulaması yeterli mobiliteye sahip
olmadığından ihracat işlemlerinde e-fatura düzenlemek zorunda olan mükelleflere
hizmet veremeyecektir. Bu nedenle e-fatura mükelleflerinden ihracat yapan ve GİB
portal uygulamasından yararlanan mükelleflerin ivedilikle alternatif yöntemleri tercih
etmesi gerekmektedir.


İhracat faturasını düzenleyen; standarda uygun olarak oluşturulan elektronik faturayı düzenleyen,
uygulamaya özel entegratör veya entegrasyon yolu ile dahil olmuş tüzel kişiliktir. Fatura düzenleyenin rol
tanımı aşağıdaki şekildedir:

        e-Faturayı ve sistem yanıtını;

             o    Oluşturmaya imkân verir/oluşturur,

             o    Elektronik olarak imzalar veya Mali Mühür ile onaylar,

             o    Saklar,

             o    Faturayı iletir,

             o    İhracat için faturada gereken ek bilgileri sağlar.

        Merkez’den gelen uygulama yanıtını ve sistem yanıtını;

             o    Alır,

             o    Veri aktarım protokolü ile belirtilen veri kurallarına uygunluğunu denetler,

             o    İşler,

             o    Elektronik imza veya Mali Mühür doğrulaması yapar,

             o    Saklar.

fatura düzenleyen tarafından oluşturulan belgeler, öngörülen şemalara, şema kurallarına, diğer veri
kurallarına ve standartlara uygun olmak zorundadır. Ayrıca fatura düzenleyen, kullandığı uygulama ile
ilgili her adımda loglama yapmak zorundadır.


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                           Temmuz 2016
Versiyon : 1.1                                                                                    8/25
2.1.2 Gümrük ve Ticaret Bakanlığı

Kendisine gelen ihracat faturalarını gümrük beyannamesi ekinde alan kurumdur. Gümrük ve Ticaret
Bakanlığı:

        İhracat faturasını;

             o    Elektronik ortamda sistemine alır,

             o    Gümrük Sistemine alınan fatura için, Gümrük ve Ticaret Bakanlığı tarafından 23 haneli
                  bir referans numarası üretilir.

             o    23 haneli bir referans numarası yükümlüye bildirilir.

             o    23 haneli bir referans numarası ile belge tarihi yükümlü tarafından gümrük
                  beyannamesinin 44 no’lu kutusunda “Belge Referans No” ve “Belge Tarihi” alanlarında
                  beyan edilecektir.

             o    Gümrük beyannamesinin tescilinden önce faturada değişiklik yapılması gerekmesi
                  halinde, değişiklik yapılacak olan fatura ve bu fatura için alınan referans numarası iptal
                  edilir. İptal edilen fatura için alınan referans numarası beyannamenin tescilinde
                  kullanılamaz.

             o    Gümrük beyannamesinin tescilinden sonra faturada değişiklik yapılması gerekmesi
                  halinde, gümrük idaresinin onayından sonra değişiklik yapılacak olan fatura ve bu
                  fatura için alınan referans numarası iptal edilir. İptal edilen fatura için alınan referans
                  numarası beyannamenin tescilinde kullanılamaz.

             o    Gümrük işlemleri mevzuat dahilinde tamamlanır.


2.1.3 Merkez

Faturaların elektronik belge olarak düzenlenmesi, elektronik olarak imzalanması veya Mali Mühür ile
onaylanması, saklanması, iletilmesi ile fatura bilgilerinin veri standartları ve formatına uygun biçimde
aktarılması ve muhatabı tarafından alınmasına ilişkin belirlenen usul ve esasları uygular ve denetler.
Merkezin rol tanımı ve sorumlulukları şu şekildedir:

        Veri aktarımında kullanılacak Veri Aktarım Protokolünün tasarımını yapar.

        Veri Aktarım Protokolü ile tanımlanan sistemin sunucu tarafının teknik altyapısının
         hazırlanmasından ve gerçekleştirilmesinden, iletişim protokolünde meydana gelebilecek
         değişikliklerin sunucu tarafına yansıtılmasından ve sunucu tarafının yönetiminden sorumludur.
        Kendisine gelen e-faturayı ve uygulama yanıtını;

             o    Alır,

e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                            Temmuz 2016
Versiyon : 1.1                                                                                       9/25
                  o   Fatura ve uygulama yanıtının, veri aktarım protokolü ile belirtilen veri kurallarına
                      uygunluğunu denetler,

                  o   İşler,

                  o   İlgili adrese iletir,

                  o   İlgili adrese sistem yanıtı oluşturur ve iletir.

         Kendisine gelen sistem yanıtını;

                  o   Alır,


                  o   Sistem yanıtının, veri aktarım protokolü ile belirtilen veri kurallarına uygunluğunu
                      denetler,

                  o   İşler,

                  o   İlgili adrese iletir.

Merkez, uygulama ile ilgili her adımda loglama yapar.

2.1.4 Alıcı Kurum

İhracat faturasındaki mal/hizmetleri satın alan kurumdur. İhracat e-faturasını kendi ülkesindeki işlemleri

için satıcı kurumdan talep edebilir.


2.2          Fatura ve Uygulama Yanıtı Formatı

2.2.1 Fatura Formatı

E-Fatura UBL TR 1.2 temel standardından farklı ihracat faturasında bulunması gereken bilgiler aşağıda
belirtilmiştir.


Fatura bilgilerinde ProfileID: IHRACAT girilmelidir.


AccountingCustomer Party                                        Alıcı/İnceleyen Gümrük
Diyagram
Kardinalite                    Zorunlu (1)

Açıklama                       Bu elemanda Gümrük ve Ticaret Bakanlığı bilgileri yer alacaktır.

Kullanım                       PartyIdentification/ID: schemeID niteliği VKN yazılarak değerine 1460415308vergi kimlik
                               numarası yazılacaktır.
                               PartyName/Name: GÜMRÜK VE TİCARET BAKANLIĞI BİLGİ İŞLEM DAİRESİ BAŞKANLIĞI

e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                       Temmuz 2016
Versiyon : 1.1                                                                                                  10/25
                       yazılacaktır.
                       Postal Adres: Gümrük ve Ticaret Bakanlığı iletişim adresi
                       PartyTaxScheme/TaxScheme/Name: Ulus değeri girilecektir.
                       <cac:AccountingCustomerParty>
Örnek                      <cac:Party>
                             <cbc:WebsiteURI/>
                             <cac:PartyIdentification>
                                <cbc:ID schemeID="VKN">1460415308</cbc:ID>
                             </cac:PartyIdentification>
                             <cac:PartyName>
                                <cbc:Name>Gümrük ve Ticaret Bakanlığı</cbc:Name>
                             </cac:PartyName>
                             <cac:PostalAddress>
                                <cbc:Room/>
                        <cbc:StreetName>Üniversiteler Mahallesi Dumlupınar Bulvarı</cbc:StreetName>
                                <cbc:BuildingName/>
                                <cbc:BuildingNumber>151</cbc:BuildingNumber>
                       <cbc:CitySubdivisionName>Çankaya</cbc:CitySubdivisionName>           <cbc:CityName>Ankara</cbc:CityName>
                                <cbc:PostalZone/>
                                <cbc:Region/>
                                <cac:Country>
                                  <cbc:Name>Türkiye</cbc:Name>
                                </cac:Country>
                             </cac:PostalAddress>
                             <cac:PartyTaxScheme>
                                <cac:TaxScheme>
                                  <cbc:Name>Ulus</cbc:Name>
                                </cac:TaxScheme>
                             </cac:PartyTaxScheme>
                           </cac:Party>
                       </cac:AccountingCustomerParty>


BuyerCustomerParty                                             Alıcı
Diyagram
Kardinalite            Zorunlu (1)

Açıklama               Bu elemanda alıcı yabancı firmanın bilgileri yer alacaktır.

Kullanım               PartyIdentification/ID: schemeID niteliği PARTYTYPE yazılarak değeri EXPORT yapılacaktır.
                       Postal Adres: Alıcının adres bilgileri
                       PartyName/Name: Alıcı kurumun ünvanı
                       Party/PartyTaxScheme/RegistrationName: İlgili ülkedeki kurumun resmi ünvanı
                       Party/PartyTaxScheme/CompanyID: İlgili ülkedeki kurumun vergi kayıt kodu
                       Party/PartyTaxScheme/TaxScheme/ID: VAT değeri girilecektir.
                       Party/PartyTaxScheme/TaxScheme/TaxTypeCode: VAT değeri girilecektir.
                         <cac:BuyerCustomerParty>
Örnek                      <cac:Party>
                             <cac:PartyIdentification>
                               <cbc:ID schemeID="PARTYTYPE">EXPORT</cbc:ID>
                             </cac:PartyIdentification>
                             <cac:PartyName>
                               <cbc:Name>İthalat yapan yabancı kurumun ünvanı</cbc:Name>
                             <cac:PostalAddress>
                               <cbc:CitySubdivisionName/>
                               <cbc:CityName>İthalat yapan yabancı kurumun ili</cbc:CityName>
                               <cac:Country>
                                 <cbc:Name>İthalat yapan yabancı kurumun ülkesi</cbc:Name>
                               </cac:Country>
                             </cac:PostalAddress>
                             <cac:PartyTaxScheme>
                                    <cbc:RegistrationName>Farthing Purchasing Consortium</cbc:RegistrationName>
                                    <cbc:CompanyID>175 269 2355</cbc:CompanyID>
                                    <cac:TaxScheme>
                                          <cbc:ID>VAT</cbc:ID>
                                          <cbc:TaxTypeCode>VAT</cbc:TaxTypeCode>
                                    </cac:TaxScheme>
                             </cac:PartyTaxScheme>
                           </cac:Party>
                         </cac:BuyerCustomerParty>


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                                       Temmuz 2016
Versiyon : 1.1                                                                                                                    11/25
2.3 Uygulama Yanıtı Formatı
E-Fatura UBL TR 1.2 temel standardından farklı ihracat faturasına dönülen uygulama yanıtında
bulunması gereken bilgiler senaryolara göre aşağıda belirtilmiştir.

GTB tarafından gönderilecek uygulama yanıtlarının zaman aşımı süresi yoktur. Entegratörler tarafından
ihracat faturasına yönelik GTB tarafından gönderilen uygulama yanıtları dönüş süresine bakılmaksızın
kabul edilmelidir.


Uygulama yanıtı bilgilerinde ProfileID: IHRACAT girilmelidir.

    Senaryo 1) E-fatura GTB sistemine düştükten ve faturadaki kalemlerin GTB tarafından kontrolü

         gerçekleştikten sonra uygun görülürse Gümrük Çıkış Beyannamesine konu edilip malların yurt

         dışı çıkışının gerçekleşmesi ve Gümrük Çıkış Beyannamesinin kapatılması durumunda;

         Eylem: GTB tarafından kabul uygulama yanıtı dönülecektir.


    Senaryo 2) Bir faturada mal kalemlerinden, bir kısmının yurt dışına çıkması ama bir kısmının

         henüz çıkmaması durumunda yurt dışına çıkmayan kalemlerin daha sonra çıkacağının belli

         olması durumunda;

       Örnek: Bir faturada yer alan 100 kalem maldan 70 kaleminin yurt dışına çıkması ama 30 kaleminin

henüz çıkmaması durumunda bu 30 kalemin daha sonra sonra çıkacağı belli ise;

         Eylem: GTB tarafından tüm kalemler çıktıktan sonra kabul uygulama yanıtı dönülecektir.


    Senaryo 3) E-fatura GTB sistemine düştükten sonra faturada yer alan kalemlerden hiçbirinin

         Gümrük Çıkış Beyannamesine konu edilmeden GTB tarafından kabul görmemesi durumunda;

         Eylem: GTB tarafından red uygulama yanıtı dönülecek, bu yanıt üzerine mükellef yeni bir

             faturadüzenleyerek tekrar gönderecektir.


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                       Temmuz 2016
Versiyon : 1.1                                                                                12/25
    Senaryo 4) E-fatura GTB sistemine düştükten sonra faturadaki kalemlerden bir kısmının Gümrük

        Çıkış Beyannamesine konu edilip yurt dışı çıkışı yapıldığı halde bir kısmının GTB tarafından kabul

        edilmemesi veya mükellefin bır kısım malın ihracatından vazgeçmek istemesi durumunda;

        Eylem: GTB tarafından kısmi iade uygulama yanıtı dönülecektir. ( Burada GTB tarafından

              dönülen kısmi iade uygulama yanıtı iade faturası gibi kabul edilecek ve kısmi iade

              uygulama yanıtının alıcının posta kutusuna düştüğü dönem defter kayıtlarına alınacaktır.)

              GTB tarafından ihracat faturasına ilişkin kısmi iade uygulama yanıtının bilinen uygulama

              yapısından farklılaşan yapı detayları aşağıdaki şekildedir.


ApplicationResponse                                                Ihracat Kısmi İade Uygulama Yanıtı


Diyagram

Kardinalite               Zorunlu (1)

Açıklama                  GTB tarafından ihracat yapan firmaya gidecek kısmi iade için bilgilerini içerir.

Kullanım                  ProfileID: IHRACAT girilmelidir.
                          Note: Seçimli. Onaylanan fatura bilgileri özeti
                          SenderParty: GTB bilgileri
                          SenderParty/PartyIdentification/ID: schemeID niteliği VKN
                           yazılarak değerine1460415308 vergi kimlik numarası yazılacaktır. Zorunlu
                          PartyName/Name: GÜMRÜK VE TİCARET BAKANLIĞI BİLGİ İŞLEM DAİRESİ BAŞKANLIĞI
                          yazılacaktır.
                          PartyTaxScheme/TaxScheme/Name: Ulus değeri girilecektir.
                          Postal Adres: Gümrük Ve Ticaret Bakanlığı adres bilgileri
                          ReceiverParty: İhracat yapan kurum bilgileri
                          DocumentResponse/Response/ResponseCode: IADE değeri olacaktır. Zorunlu.
                          DocumentResponse/DocumentReference/DocumentTypeCode: INVOICE değeri olacaktır.
                          DocumentResponse/LineResponse/LineReference/LineID:            Faturadaki   kalem     satırı
                          InvoiceLine/ID yazılacaktır.
                          DocumentResponse/LineResponse/Response/ResponseCode/ReferenceID:
                          schemeID="LineExtensionAmount” olarak belirtilerek iade veya kabule konu olan fatura kalem
                          satırının tutarı InvoiceLine/LineExtensionAmount yazılacaktır.
                          DocumentResponse/LineResponse/Response/ResponseCode: İade olan kalem için IADE, kabul
                          olan kalem için KABUL değeri olacaktır.
                          <?xml version="1.0" encoding="UTF-8"?>
Örnek                     <ApplicationResponse
                                xmlns:ext="urn:oasis:names:specification:ubl:schema:xsd:CommonExtensionComponents-2"
                                xmlns:ds="http://www.w3.org/2000/09/xmldsig#" xmlns:xades="http://uri.etsi.org/01903/v1.3.2#"
                                xsi:schemaLocation="urn:oasis:names:specification:ubl:schema:xsd:ApplicationResponse-2 UBL-ApplicationResponse-
                          2.1.xsd"
                                xmlns="urn:oasis:names:specification:ubl:schema:xsd:ApplicationResponse-2"
                                xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2"
                                xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"
                                xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
                                <ext:UBLExtensions>
                                       <ext:UBLExtension>
                                             <ext:ExtensionContent>
                                        imza alanları olacaktır.
                                       </ext:ExtensionContent>
                                       </ext:UBLExtension>
                                </ext:UBLExtensions>
                                <cbc:UBLVersionID>2.1</cbc:UBLVersionID>
                                <cbc:CustomizationID>TR1.2</cbc:CustomizationID>
                                <cbc:ProfileID>IHRACAT</cbc:ProfileID>
                                <cbc:ID>GIB2009000000002</cbc:ID>
                                <cbc:UUID>c9ad1370-3581-11de-b418-0800200c9a66</cbc:UUID>
                                <cbc:IssueDate>2009-01-06</cbc:IssueDate>
                                <cbc:IssueTime>14:42:00</cbc:IssueTime>
                                <cac:SenderParty>


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                                            Temmuz 2016
Versiyon : 1.1                                                                                                                          13/25
                                 <cbc:WebsiteURI/>
                                 <cac:PartyIdentification>
                                       <cbc:ID schemeID="VKN">1460415308</cbc:ID>
                                 </cac:PartyIdentification>
                                 <cac:PartyName>
                             <cbc:Name>GÜMRÜK VE TİCARET BAKANLIĞI BİLGİ İŞLEM DAİRESİ BAŞKANLIĞI</cbc:Name>
                                 </cac:PartyName>
                                 <cac:PostalAddress>
                                       <cbc:StreetName>Üniversiteler Mahallesi Dumlupınar Bulvarı</cbc:StreetName>
                                       <cbc:BuildingNumber>151</cbc:BuildingNumber>
                                       <cbc:CitySubdivisionName>Çankaya</cbc:CitySubdivisionName>
                                       <cbc:CityName>Ankara</cbc:CityName>
                                       <cac:Country>
                                             <cbc:Name>Türkiye</cbc:Name>
                                       </cac:Country>
                                 </cac:PostalAddress>
                                 <cac:PartyTaxScheme>
                                       <cac:TaxScheme>
                                             <cbc:Name>Ulus</cbc:Name>
                                       </cac:TaxScheme>
                                 </cac:PartyTaxScheme>
                           </cac:SenderParty>
                           <cac:ReceiverParty>
                                 <cbc:WebsiteURI>http://www.aaa.com.tr/</cbc:WebsiteURI>
                                 <cac:PartyIdentification>
                                       <cbc:ID schemeID="VKN">1288331521</cbc:ID>
                                 </cac:PartyIdentification>
                                 <cac:PartyName>
                                       <cbc:Name>AAA Anonim Şirketi</cbc:Name>
                                 </cac:PartyName>
                                 <cac:PostalAddress>
                                       <cbc:ID>1234567890</cbc:ID>
                                       <cbc:StreetName>Papatya Caddesi Yasemin Sokak</cbc:StreetName>
                                       <cbc:BuildingNumber>21</cbc:BuildingNumber>
                                       <cbc:CitySubdivisionName>Beşiktaş</cbc:CitySubdivisionName>
                                       <cbc:CityName>İstanbul</cbc:CityName>
                                       <cbc:PostalZone>34100</cbc:PostalZone>
                                       <cac:Country>
                                             <cbc:Name>Türkiye</cbc:Name>
                                       </cac:Country>
                                 </cac:PostalAddress>
                                 <cac:PartyTaxScheme>
                                       <cac:TaxScheme>
                                             <cbc:Name>Büyük Mükellefler</cbc:Name>
                                       </cac:TaxScheme>
                                 </cac:PartyTaxScheme>
                                 <cac:Contact>
                                       <cbc:Telephone>(212) 925 51515</cbc:Telephone>
                                       <cbc:Telefax>(212) 925505015</cbc:Telefax>
                                       <cbc:ElectronicMail>aa@aaa.com.tr</cbc:ElectronicMail>
                                 </cac:Contact>
                           </cac:ReceiverParty>
                           <cac:DocumentResponse>
                                 <cac:Response>
                                       <cbc:ReferenceID>12345678910</cbc:ReferenceID>
                                       <cbc:ResponseCode>IADE</cbc:ResponseCode>
                                       <cbc:Description>Gümrük İade</cbc:Description>
                                 </cac:Response>
                                 <cac:DocumentReference>
                                       <cbc:ID>İadeye konu olan Fatura UUID(ETTN) yazılacaktır</cbc:ID>
                                       <cbc:IssueDate>2009-01-05</cbc:IssueDate>
                                       <cbc:DocumentTypeCode>INVOICE</cbc:DocumentTypeCode>
                                       <cbc:DocumentType>INVOICE</cbc:DocumentType>
                                 </cac:DocumentReference>
                                 <cac:LineResponse>
                                       <cac:LineReference>
                                             <cbc:LineID>1</cbc:LineID>
                                       </cac:LineReference>
                                       <cac:Response>
                                             <cbc:ReferenceID schemeID="LineExtensionAmount">111</cbc:ReferenceID>
                           <cbc:ResponseCode>IADE</cbc:ResponseCode>
                                             <cbc:Description>Tartımda olmaması nedeniyle</cbc:Description>
                                       </cac:Response>
                                 </cac:LineResponse>
                                 <cac:LineResponse>
                                       <cac:LineReference>
                                             <cbc:LineID>2</cbc:LineID>
                                       </cac:LineReference>
                                       <cac:Response>
                                             <cbc:ReferenceID schemeID="LineExtensionAmount">222</cbc:ReferenceID>
                                             <cbc:ResponseCode>KABUL</cbc:ResponseCode>
                                             <cbc:Description></cbc:Description>
                                       </cac:Response>
                                 </cac:LineResponse>
                                 <cac:LineResponse>
                                       <cac:LineReference>
                                             <cbc:LineID>3</cbc:LineID>
                                       </cac:LineReference>
                                       <cac:Response>
                                             <cbc:ReferenceID schemeID="LineExtensionAmount">333</cbc:ReferenceID>
                           <cbc:ResponseCode>IADE</cbc:ResponseCode>
                                             <cbc:Description>Tartımda olmaması nedeniyle</cbc:Description>
                                       </cac:Response>
                                 </cac:LineResponse>


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                                      Temmuz 2016
Versiyon : 1.1                                                                                                             14/25
                                       <cac:LineResponse>
                                             <cac:LineReference>
                                                   <cbc:LineID>4</cbc:LineID>
                                             </cac:LineReference>
                                             <cac:Response>
                                                   <cbc:ReferenceID schemeID="LineExtensionAmount">444</cbc:ReferenceID>
                                                   <cbc:ResponseCode>KABUL</cbc:ResponseCode>
                                                   <cbc:Description></cbc:Description>
                                             </cac:Response>
                                       </cac:LineResponse>
                                       <cac:LineResponse>
                                             <cac:LineReference>
                                                   <cbc:LineID>5</cbc:LineID>
                                             </cac:LineReference>
                                             <cac:Response>
                                                   <cbc:ReferenceID schemeID="LineExtensionAmount">555</cbc:ReferenceID>
                                                   <cbc:ResponseCode>KABUL</cbc:ResponseCode>
                                                   <cbc:Description></cbc:Description>
                                             </cac:Response>
                                       </cac:LineResponse>
                                </cac:DocumentResponse>
                           </ApplicationResponse>


    Senaryo 5) Bir faturada n kalem mal gösterildiği halde GÇB’de daha fazla kalem mal çıkartılmak

         isteniyorsa;

Örnek: Bir faturada 100 kalem mal gösterildiği halde GÇB’de 130 kalem mal çıkartılmak isteniyorsa;

         Eylem:100 kalemlik fatura kabul edilip GTB sisteminde yer alan belge numarasıyla eşleştirilerek

              GÇB’de gösterilecek. Ek olarak çıkartılmak istenen 30 kalem için ise ihracatçı tarafından ayrı

              bir fatura düzenlenip bu fatura için alınan belge numarası aynı GÇB’ye eklenecektir. Her

              fatura için kabul uygulama yanıtı dönülecektir.


2.4 Zarf Yapısı
İhracat faturası gönderen firmalar hali hazırda kullanılan e-fatura zarf yapısından farklı olarak zarf içinde
aşağıdaki bilgileri yazmalıdır.

Zarf receiver bilgileri aşağıdaki şekilde olmalıdır.

<sh:Receiver>

         <sh:Identifier>urn:mail:ihracatpk@gtb.gov.tr</sh:Identifier>

         <sh:ContactInformation>

                   <sh:Contact>GÜMRÜK VE TĠCARET BAKANLIĞI BĠLGĠ ĠġLEM DAĠRESĠ BAġKANLIĞI</sh:Contact>

                   <sh:ContactTypeIdentifier>UNVAN</sh:ContactTypeIdentifier>

         </sh:ContactInformation>

         <sh:ContactInformation>

                   <sh:Contact>1460415308</sh:Contact>

                   <sh:ContactTypeIdentifier>VKN_TCKN</sh:ContactTypeIdentifier>

         </sh:ContactInformation>


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                                            Temmuz 2016
Versiyon : 1.1                                                                                                                   15/25
</sh:Receiver>


Aracı kurumlara gelen uygulama yanıtı zarf yapısında uygulama yanıtı zarf yapısından farklı olarak zarf
içinde aşağıdaki bilgiler olacaktır.

<sh:Sender>

         <sh:Identifier>urn:mail:ihracatpk@gtb.gov.tr</sh:Identifier>

         <sh:ContactInformation>

                   <sh:Contact>1460415308</sh:Contact>

                   <sh:ContactTypeIdentifier>VKN_TCKN</sh:ContactTypeIdentifier>

         </sh:ContactInformation>

</sh:Sender>


3 Yolcu Beraberi Eşya İhracı Faturası
3.1 Yolcu Beraberi Eşya İhracı Faturasının İş Akışı ve
   Roller
Yolcu beraberi eşya ihracının elektronik gerçekleştirimi, kullanılan e-fatura formatının ek bilgilerle
desteklenmiş özelleşmiş halinin aşağıda tariflenen iş akışı ile yapılmasıdır.


    1- Şekil-1'de işlemin iş akışı tariflenmiş olup, uygulamayı kullanarak fatura düzenlemek isteyen
         mükellefler; e-fatura sistemine kayıtlı olmalıdır,

    2-    Düzenleyecekleri yolcu beraberi eşya ihracı faturalarının alıcıları bilgilerini Gümrük ve Ticaret
         Bakanlığı olarak düzenleyeceklerdir,

    3- Düzenlenen faturalar onay için Gümrük çıkış memurunun önüne düşecektir,

    4-    Onaylanan faturalar ile ilgili uygulama yanıtı vergi iade ödemesi için ilgili yetki belgeli aracı
         kurumların sistemine düşecektir.

Yolcu beraber eşya faturalarının elektronik ortamda işleyişi için gerekli 5 farklı rol vardır. (Şekil-1)

Söz konusu roller ve tanımları aşağıda ilgili başlıklar altında yer almaktadır.


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                               Temmuz 2016
Versiyon : 1.1                                                                                         16/25
                     1

                                  1                             2

           Alışveriş Firması                            GİB
                                                                 3
                                                        Merke
                                                                                     Gümrük
          (Fatura Düzenleyen)
                                                        z
                                                    4                                   2


            Yetkili Aracı Kurum


                           Şekil-1: Yolcu Beraber Eşya Kapsamında Roller ve İşleyiş


3.1.1 Fatura Düzenleyen

Yolcu beraber eşyanın elektronik olarak gönderimi kapsamında fatura düzenleyen; standarda uygun
olarak oluşturulan elektronik faturayı düzenleyen, uygulamaya özel entegratör veya entegrasyon yolu ile
dahil olmuş tüzel kişiliktir. Fatura düzenleyenin rol tanımı aşağıdaki şekildedir:

        e-Faturayı ve sistem yanıtını;

e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                               Temmuz 2016
Versiyon : 1.1                                                                                      17/25
             o    Oluşturmaya imkân verir/oluşturur,

             o    Elektronik olarak imzalar veya Mali Mühür ile onaylar,

             o    Saklar,

             o    Faturayı iletir,

             o    Yolcu beraberi eşya ihracı için faturada gereken ek bilgileri sağlar.

        Merkez’den gelen uygulama yanıtını ve sistem yanıtını;

             o    Alır,

             o    Veri aktarım protokolü ile belirtilen veri kurallarına uygunluğunu denetler,

             o    İşler,

             o    Elektronik imza veya Mali Mühür doğrulaması yapar,

             o    Saklar.

        Fatura düzenleyen(mağaza) ile aracı kurumlar arasında çevrimiçi ve gerçek zamanlı bir bağlantı
         bulunmalıdır. Böylece iptal/iade edilen ürünlere ait faturaların yetki verilmiş aracı kurumlar
         tarafından iadesinin yapılması engellenecek ve haksız yere KDV iadesi yapılmasının önüne
         geçilebilecektir.

        Faturalarını gerçek zamanlı olarak entegratöre/özel entegratöre iletir. Böylece alış veriş ve yurt
         dışı çıkışları aynı gün olan yolcuların sorun yaşaması engellenmiş olacaktır.

        Sistemlerinde bir sorun olması durumunda kullanılmak üzere yeterli miktarda kağıt fatura
         bulundurur. Sorun ortaya çıktığında kağıt ortamında fatura keser. Kağıt ortamında kestiği
         faturalar için daha sonra e-fatura üzerinden fatura kesmemelidir.

Fatura düzenleyen tarafından oluşturulan belgeler, öngörülen şemalara, şema kurallarına, diğer veri
kurallarına ve standartlara uygun olmak zorundadır. Ayrıca fatura düzenleyen, kullandığı uygulama ile
ilgili her adımda loglama yapmak zorundadır.


3.1.2 Gümrük ve Ticaret Bakanlığı

Kendisine onay için gelen yolcu beraberi eşya ihracı faturalarını ve satın alınan malı gümrük memurları
aracılığıyla kontrol etme ve kontrol sonucuna göre onay işlemi yapan kurumdur. Gümrük ve Ticaret
Bakanlığı:

        Gelen yolcu beraberi eşya ihracı faturasını;

             o    Sorgular,

             o    Fatura bilgilerini ve alınan malı kontrol eder,


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                           Temmuz 2016
Versiyon : 1.1                                                                                    18/25
             o    Faturayı onaylar

        Kağıt ortamında gelen faturaları da onaylayabilmektedir.

             Sistemde bir sorun yaşandığında kaşe ile onay yapıp, sistemtekrar çalışır olduğunda aynı
             faturanın sistem üzerinden onayını yapar.
Onaylanan her fatura için ilgili yetki belgeli aracı kuruma uygulama yanıtı gidecektir.


3.1.3 Merkez

Faturaların elektronik belge olarak düzenlenmesi, elektronik olarak imzalanması veya Mali Mühür ile
onaylanması, saklanması, iletilmesi ile fatura bilgilerinin veri standartları ve formatına uygun biçimde
aktarılması ve muhatabı tarafından alınmasına ilişkin belirlenen usul ve esasları uygular ve denetler.
Merkezin rol tanımı ve sorumlulukları şu şekildedir:

        Veri aktarımında kullanılacak Veri Aktarım Protokolünün tasarımını yapar.

        Veri Aktarım Protokolü ile tanımlanan sistemin sunucu tarafının teknik altyapısının
         hazırlanmasından ve gerçekleştirilmesinden, iletişim protokolünde meydana gelebilecek
         değişikliklerin sunucu tarafına yansıtılmasından ve sunucu tarafının yönetiminden sorumludur.
        Kendisine gelen e-faturayı ve uygulama yanıtını;

             o    Alır,


             o    Fatura ve uygulama yanıtının, veri aktarım protokolü ile belirtilen veri kurallarına
                  uygunluğunu denetler,

             o    İşler,

             o    İlgili adrese iletir,

             o    İlgili adrese sistem yanıtı oluşturur ve iletir.

        Kendisine gelen sistem yanıtını;

             o    Alır,


             o    Sistem yanıtının, veri aktarım protokolü ile belirtilen veri kurallarına uygunluğunu
                  denetler,

             o    İşler,

             o    İlgili adrese iletir.

Merkez, uygulama ile ilgili her adımda loglama yapmak zorundadır.


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                           Temmuz 2016
Versiyon : 1.1                                                                                  19/25
3.1.4 Yetkili Aracı Kurum

Türkiye'de ikamet etmeyen yolculara KDV iadesi yapmak üzere yetki belgesi almış aracı firmalardır. E-

Fatura kapsamında

           Gümrük ve Ticaret Bakanlığı tarafından gümrük memuru aracılığıyla gönderilen uygulama

            yanıtını alır.

           Uygulama yanıtı içindeki bilgileri kontrol ederek göre yolcuya KDV iadesi ödemesi yapar.


3.1.5 Türkiye'de ikamet etmeyen yolcu

KDV iadesi alabilmek için aldığı mallar için fatura düzenletme ve pasaport ve isim bilgilerini fatura

düzenleyene verme zorunluluğu vardır. Yetkili aracı kurumlardan gümrük onayından sonra iadesini

alabilir.


3.2            Fatura ve Uygulama Yanıtı Formatı
3.2.1 Fatura Formatı

E-Fatura UBL TR 1.2 temel standardından farklı olarak yolcu beraber eşya faturasında farklı bulunması
gereken bilgiler aşağıda belirtilmiştir.


Fatura bilgilerinde ProfileID: YOLCUBERABERFATURA girilmelidir.


AccountingCustomer Party                                      Alıcı
Diyagram
Kardinalite                  Zorunlu (1)

Açıklama                     Bu elemanda Gümrük ve Ticaret Bakanlığı bilgileri yer alacaktır.

Kullanım                     PartyIdentification/ID: schemeID niteliği VKN yazılarak değerine 1460415308 vergi kimlik
                             numarası yazılacaktır.
                             PartyName/Name: GÜMRÜK VE TİCARET BAKANLIĞI BİLGİ İŞLEM DAİRESİ BAŞKANLIĞI
                             yazılacaktır.
                             Postal Adres: Gümrük ve Ticaret Bakanlığı iletişim adresi
                             PartyTaxScheme/TaxScheme/Name: Ulus değeri girilecektir.
                             <cac:AccountingCustomerParty>
Örnek                         <cac:Party>


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                      Temmuz 2016
Versiyon : 1.1                                                                                                 20/25
                          <cbc:WebsiteURI/>
                          <cac:PartyIdentification>
                            <cbc:ID schemeID="VKN">1460415308</cbc:ID>
                           </cac:PartyIdentification>
                           <cac:PartyName>
                            <cbc:Name>GÜMRÜK VE TİCARET BAKANLIĞI BİLGİ İŞLEM DAİRESİ BAŞKANLIĞI</cbc:Name>
                           </cac:PartyName>
                           <cac:PostalAddress>
                              <cbc:Room/>
                              <cbc:StreetName>Üniversiteler Mahallesi Dumlupınar Bulvarı</cbc:StreetName>
                              <cbc:BuildingName/>
                              <cbc:BuildingNumber>151</cbc:BuildingNumber>
                              <cbc:CitySubdivisionName>Çankaya</cbc:CitySubdivisionName>
                              <cbc:CityName>Ankara</cbc:CityName>
                              <cbc:PostalZone/>
                              <cbc:Region/>
                              <cac:Country>
                                <cbc:Name>Türkiye</cbc:Name>
                              </cac:Country>
                           </cac:PostalAddress>
                           <cac:PartyTaxScheme>
                              <cac:TaxScheme>
                                <cbc:Name>Ulus</cbc:Name>
                              </cac:TaxScheme>
                          </cac:PartyTaxScheme>
                        </cac:Party>
                       </cac:AccountingCustomerParty>


BuyerCustomerParty                                            Turist Bilgileri
Diyagram
Kardinalite            Zorunlu (1)

Açıklama               Bu elemanda alışverişi yapan turistin bilgileri yer alacaktır.

Kullanım               PartyIdentification/ID: schemeID niteliği PARTYTYPE yazılarak değeri TAXFREE yapılacaktır.
                       Postal Adres: Turist'in adres bilgileri
                       Person: Turistin kimlik bilgileri
                       Person/FirstName: Turistin adı zorunludur.
                       Person/FamilyName: Turistin soyadı zorunludur.
                       Person/NationalityID: Turistin uyruğu (Pasaportunda belirtilen ülke) zorunludur. ISO 3166 – 1-
                       alpha- 2 Ülke Kodları Listesinden Değer Girilmelidir.
                       Person/FinancialAccount: Turist banka hesap bilgileri. Seçimlidir.
                       IdentityDocumentReference: Pasaport bilgileri
                       IdentityDocumentReference/ID: Pasaport numarası zorunludur.
                       IdentityDocumentReference/IssueDate:Pasaportun verildiği tarih zorunludur.               Tarih
                       yazılamıyorsa 1111-11-11 sabit değeri yazılabilir.

                         <cac:BuyerCustomerParty>
Örnek                      <cac:Party>
                             <cac:PartyIdentification>
                               <cbc:ID schemeID="PARTYTYPE">TAXFREE</cbc:ID>
                             </cac:PartyIdentification>
                             <cac:PostalAddress>
                               <cbc:CitySubdivisionName></cbc:CitySubdivisionName>
                               <cbc:CityName>Turist şehri</cbc:CityName>
                               <cac:Country>
                                 <cbc:Name>Turist ikametgah ülkesi</cbc:Name>
                               </cac:Country>
                             </cac:PostalAddress>
                             <cac:Person>
                               <cbc:FirstName>Turist Ad</cbc:FirstName>
                               <cbc:FamilyName>Turist Soyad</cbc:FamilyName>
                               <cbc:NationalityID>ZW</cbc:NationalityID>
                               <cac:FinancialAccount>
                                 <cbc:ID>Turist banka hesap no</cbc:ID>
                                 <cbc:CurrencyCode></cbc:CurrencyCode>
                                 <cbc:PaymentNote>Açıklama</cbc:PaymentNote>
                                 <cac:FinancialInstitutionBranch>
                                    <cbc:Name>Şube adı</cbc:Name>
                                    <cac:FinancialInstitution>
                                      <cbc:Name>Banka adı</cbc:Name>
                                    </cac:FinancialInstitution>
                                 </cac:FinancialInstitutionBranch>
                               </cac:FinancialAccount>
                               <cac:IdentityDocumentReference>
                                 <cbc:ID>Pasaport No</cbc:ID>
                                 <cbc:IssueDate>2014-01-14</cbc:IssueDate>
                               </cac:IdentityDocumentReference>


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                               Temmuz 2016
Versiyon : 1.1                                                                                                      21/25
                               </cac:Person>
                             </cac:Party>
                           </cac:BuyerCustomerParty>


TaxRepresentativeParty                                         Aracı Kurum Bilgileri

Diyagram

Kardinalite               Zorunlu (1)

Açıklama                  Bu elemanda alışverişi yapan turistin bilgileri yer alacaktır.

Kullanım                  PartyIdentification/ID: schemeID niteliği ARACIKURUMVKN yazılarak aracı kurumun
                          verginosunun yazılması zorunludur. schemeID niteliği ARACIKURUMETIKET yazılarak aracı
                          kurumun posta kutusu etiketinin yazılması zorunludur. Yolcu beraber eşya onayını almada
                          kullanılacak aracı kurum posta kutusu etiketlerinin gümrük onay mesajları ile gelen faturaları
                          ayrıştırmak              isteyen               aracı             kurumlar                 için
                          urn:mail:yolcuberaberpk@sirketkisaad.com.tr olarak tanımlanması
                          uygun olacaktır. Bu ş ekilde tanım yapıldığ ında bu etikete yanlış lıkla
                          gönderilen fatura zarfları otomatik reddilebilir.

                          PartyName/Name: Aracı kurumun unvanı.

                          Postal Adres: Aracı kurumun adres bilgileri
                           <cac:TaxRepresentativeParty>
Örnek                        <cac:PartyIdentification>
                               <cbc:ID schemeID="ARACIKURUMVKN">1231231231</cbc:ID>
                             </cac:PartyIdentification>
                             <cac:PartyIdentification>
                               <cbc:ID schemeID="ARACIKURUMETIKET">urn:mail:yolcuberaberpk@a.com.tr</cbc:ID>
                             </cac:PartyIdentification>
                             <cac:PartyName>
                               <cbc:Name>Aracı kurum Unvanı</cbc:Name>
                             </cac:PartyName>
                             <cac:PostalAddress>
                               <cbc:CitySubdivisionName></cbc:CitySubdivisionName>
                               <cbc:CityName></cbc:CityName>
                               <cac:Country>
                                  <cbc:Name></cbc:Name>
                               </cac:Country>
                             </cac:PostalAddress>
                           </cac:TaxRepresentativeParty>


3.2.2 Uygulama Yanıtı

Gümrük memuru tarafından faturanın onaylanmasının ardından aracı kuruma gidecek uygulama yanıtı
UBL TR 1.2 de bulunacak uygulama yanıtından farklı olarak aşağıdaki bilgileri içerecektir.


ApplicationResponse                                            Yolcu Beraber Eşya Uygulama Yanıtı


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                                Temmuz 2016
Versiyon : 1.1                                                                                                       22/25
Diyagram

Kardinalite            Zorunlu (1)
                       Aracı kuruma KDV iade için gidecek bilgileri içerir. Uygulama yanıtı olmasına
Açıklama               rağmen bu işlemde kullanılan yanıtta imza aranmamalıdır.
Kullanım               ProfileID: YOLCUBERABERFATURA girilmelidir.
                       Note: Seçimli. Onaylanan fatura bilgileri özeti
                       SenderParty: Onaylayan bilgileri
                       SenderParty/EndpointID: Gümrük Çıkış Kapı no. Zorunlu
                       SenderParty/PartyIdentification/ID: schemeID niteliği VKN
                        yazılarak değerine 1460415308 vergi kimlik numarası yazılacaktır. Zorunlu
                       PartyName/Name: GÜMRÜK VE TİCARET BAKANLIĞI BİLGİ İŞLEM DAİRESİ BAŞKANLIĞI
                       yazılacaktır.
                       PartyTaxScheme/TaxScheme/Name: Ulus değeri girilecektir.
                       Postal Adres: Gümrük Ve Ticaret Bakanlığı adres bilgileri
                       ReceiverParty: Aracı kurum bilgileri
                       ReceiverParty/PartyIdentification/ID: schemeID niteliği VKN yazılarak fatura belirtilen aracı
                       kurumun vergi numarası yazılacaktır. Zorunlu
                       ReceiverParty/PostalAddress: Fatura belirtilen aracı kurumun adresi
                       DocumentResponse/Response/ResponseCode: GUMRUKONAY değeri olacaktır. Zorunlu.
                       DocumentResponse/DocumentReference/DocumentTypeCode: INVOICE değeri olacaktır.
                       DocumentResponse/DocumentReference/Attachment/EmbeddedDocumentBinaryObject:
                       mimeCode="application/zip"                                            encodingCode="Base64"
                       characterSetCode="UTF-8"
                       filename=FATURA_NUMARASI(UUID).zip
                       nitelik değerleri ile birlikte ilgili zip formatında yolcu beraber eşya faturanın base64 hali
                       bulunacaktır.
                       DocumentResponse/LineResponse/ResponseCode: GUMRUKONAY değeri olacaktır.
                       <ApplicationResponse
Örnek                  xmlns:ext="urn:oasis:names:specification:ubl:schema:xsd:CommonExtensionComponents-2"
                              xmlns:ds="http://www.w3.org/2000/09/xmldsig#" xmlns:xades="http://uri.etsi.org/01903/v1.3.2#"
                       xsi:schemaLocation="urn:oasis:names:specification:ubl:schema:xsd:ApplicationResponse-2 ../xsdrt/maindoc/UBL-
                       ApplicationResponse-2.1.xsd"
                       xmlns="urn:oasis:names:specification:ubl:schema:xsd:ApplicationResponse-2"
                       xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2"
                       xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"
                              xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
                              <cbc:UBLVersionID>2.0</cbc:UBLVersionID>
                              <cbc:CustomizationID>TR1.0</cbc:CustomizationID>
                              <cbc:ProfileID>YOLCUBERABERFATURA</cbc:ProfileID>
                              <cbc:ID>0lhta0zjke11zh</cbc:ID>
                              <cbc:UUID>5C2365EA-077B-4835-B19F-4B9CAF1256A2</cbc:UUID>
                              <cbc:IssueDate>2014-03-27</cbc:IssueDate>
                              <cbc:IssueTime>15:44:22</cbc:IssueTime>
                       <cbc:Note>Belge gümrük tarafından onaylanmıştır.</cbc:Note>
                       <cbc:Note>Satıcı VKN:1111111157</cbc:Note>
                       <cbc:Note>Fatura No:GIB2015000000181</cbc:Note>
                       <cbc:Note>Fatura Tarihi:2015-08-07</cbc:Note>
                       <cbc:Note>Ödenecek Tutar:118.0</cbc:Note>
                       <cbc:Note>Pasaport No:FR-U 274555</cbc:Note>
                       <cbc:Note>Yolcu Ad Soyad:John Doe</cbc:Note>
                       <cbc:Note>Kapı No:A101</cbc:Note>
                       <cbc:Note>Vergi Tutar:18</cbc:Note>
                              <cac:SenderParty>
                                    <cbc:EndpointID>Gümrük Çıkış Kapı no</cbc:EndpointID>
                                    <cac:PartyIdentification>
                                           <cbc:ID schemeID="VKN">1460415308</cbc:ID>
                                    </cac:PartyIdentification>
                       <cac:PartyName>
                       <cbc:Name>GÜMRÜK VE TİCARET BAKANLIĞI BİLGİ İŞLEM DAİRESİ BAŞKANLIĞI</cbc:Name>
                       </cac:PartyName>
                                    <cac:PostalAddress>
                       <cbc:CitySubdivisionName/>
                                           <cbc:CityName>Ankara</cbc:CityName>
                                           <cac:Country>
                                                 <cbc:Name>Türkiye</cbc:Name>
                                           </cac:Country>
                                    </cac:PostalAddress>
                              </cac:SenderParty>
                              <cac:ReceiverParty>
                                    <cac:PartyIdentification>
                                           <cbc:ID schemeID="VKN">1231231231</cbc:ID>
                                    </cac:PartyIdentification>
                                    <cac:PostalAddress>
                                           <cbc:CitySubdivisionName>-</cbc:CitySubdivisionName>
                                           <cbc:CityName>Ankara</cbc:CityName>
                                           <cac:Country>
                                                 <cbc:Name>Türkiye</cbc:Name>
                                           </cac:Country>


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                                          Temmuz 2016
Versiyon : 1.1                                                                                                                        23/25
                                       </cac:PostalAddress>
                                </cac:ReceiverParty>
                                <cac:DocumentResponse>
                                       <cac:Response>
                                             <cbc:ReferenceID>0lhta0zjke11zi</cbc:ReferenceID>
                                             <cbc:ResponseCode>GUMRUKONAY</cbc:ResponseCode>
                                             <cbc:Description>Alindi</cbc:Description>
                                       </cac:Response>
                                       <cac:DocumentReference>
                                             <cbc:ID>05AB3E33-A4AD-4135-8413-5FD264CA0AAA</cbc:ID>
                                             <cbc:IssueDate>2014-03-26</cbc:IssueDate>
                                             <cbc:DocumentTypeCode>INVOICE</cbc:DocumentTypeCode>
                                             <cbc:DocumentType>INVOICE</cbc:DocumentType>
                                             <cbc:DocumentDescription>Onaylanan yolcu beraber eşya faturasının aslı</cbc:DocumentDescription>
                                             <cac:Attachment>
                                                   <cbc:EmbeddedDocumentBinaryObject
                                                         mimeCode="application/zip" encodingCode="Base64"
                                                         characterSetCode="UTF-8" filename="91BD2213-767A-47E4-9C76-
                           5C6F212A637F.zip">PD..</cbc:EmbeddedDocumentBinaryObject>
                                             </cac:Attachment>
                                       </cac:DocumentReference>
                                       <cac:LineResponse>
                                             <cac:LineReference>
                                                   <cbc:LineID/>
                                             </cac:LineReference>
                                             <cac:Response>
                                                   <cbc:ReferenceID>0lhta0zjke11zj</cbc:ReferenceID>
                                                   <cbc:ResponseCode>GUMRUKONAY</cbc:ResponseCode>
                                                   <cbc:Description>Alindi</cbc:Description>
                                             </cac:Response>
                                       </cac:LineResponse>
                                </cac:DocumentResponse>
                           </ApplicationResponse>


3.2.3 Zarf Yapısı

Yolcu beraber eşya faturası bulunan zarfta hali hazırda kullanılan e-fatura zarf yapısından farklı olarak
zarf içinde aşağıdaki bilgiler yazılmalıdır.

Zarf receiver bilgileri aşağıdaki şekilde olmalıdır.

<sh:Receiver>

         <sh:Identifier>urn:mail:yolcuberaberpk@gtb.gov.tr</sh:Identifier>

         <sh:ContactInformation>

                   <sh:Contact>GÜMRÜK VE TĠCARET BAKANLIĞI BĠLGĠ ĠġLEMDAĠRESĠ BAġKANLIĞI</sh:Contact>

                   <sh:ContactTypeIdentifier>UNVAN</sh:ContactTypeIdentifier>

         </sh:ContactInformation>

         <sh:ContactInformation>

                   <sh:Contact>1460415308</sh:Contact>

                   <sh:ContactTypeIdentifier>VKN_TCKN</sh:ContactTypeIdentifier>

         </sh:ContactInformation>

</sh:Receiver>


Aracı kurumlara gelen uygulama yanıtı zarf yapısında uygulama yanıtı zarf yapısından farklı olarak zarf
içinde aşağıdaki bilgiler olacaktır.

<sh:StandardBusinessDocumentHeader>

         <sh:HeaderVersion>1.2</sh:HeaderVersion>

         <sh:Sender>

                   <sh:Identifier>urn:mail:yolcuberaberpk@gtb.gov.tr</sh:Identifier>


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                                             Temmuz 2016
Versiyon : 1.1                                                                                                                           24/25
                    <sh:ContactInformation>

                             <sh:Contact>1460415308</sh:Contact>

                             <sh:ContactTypeIdentifier>VKN_TCKN</sh:ContactTypeIdentifier>

                    </sh:ContactInformation>

         </sh:Sender>

         <sh:Receiver>

                    <sh:Identifier>Faturada belirtilen aracı kurumun pk etiketi</sh:Identifier>

                    <sh:ContactInformation>

                             <sh:Contact>Faturada belirtilen aracı kurumun vergi numarası</sh:Contact>

                             <sh:ContactTypeIdentifier>VKN_TCKN</sh:ContactTypeIdentifier>

                    </sh:ContactInformation>

         </sh:Receiver>

         <sh:DocumentIdentification>

                    <sh:Standard>UBLTR</sh:Standard>

                    <sh:TypeVersion>1.2</sh:TypeVersion>

                    <sh:InstanceIdentifier>ZARF UUID numarası</sh:InstanceIdentifier>

                    <sh:Type>POSTBOXENVELOPE</sh:Type>

                    <sh:CreationDateAndTime>Zarfın oluĢturulduğu tarih</sh:CreationDateAndTime>

         </sh:DocumentIdentification>

</sh:StandardBusinessDocumentHeader>


Not: Aracı kurumlar yolcu beraber eşya uygulama yanıtlarını almak için belirleyecekleri posta kutusu
etiketlerine        fatura             zarflarının       gelmesini         istemiyorlarsa         bu         etiketleri
urn:mail:yolcuberaberpk@sirketkisaad.com.tr olarak tanımlanması uygun olacaktır. Bu şekilde tanım
yapıldığında bu etikete yanlışlıkla gönderilen fatura zarfları sistem yanıtıyla otomatik reddilebilir.
Uygulama         yanıtları      için        de       birden        fazla   özel      entegratör        kullanacaklarsa
urn:mail:yolcuberaberpk@sirketkisaad.com.tr               etiket      formatındaki    sirketkisaad.com.tr      kısmını
çeşitlendirerek yapabilirler.


4 EKLER


e-Fatura Uygulaması (Gümrük İşlemleri Kılavuzu)                                                    Temmuz 2016
Versiyon : 1.1                                                                                               25/25
