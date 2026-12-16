---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/e-Gider_Pusulasi_Teknik_Kilavuzu_V.1.0.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 21
sha256: 82015d46061b26b1fcda8b663d62f7fc92a8e3ce50df60b78be9666a52978743
boyut_bayt: 1406749
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-GİDER PUSULASI
       TEKNİK KILAVUZU


                  Kasım 2025
                   ANKARA
          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
             Yayım
Versiyon                   Eklenen/Silinen/Değişen Bölüm                 Açıklama
              Tarihi
  1.0      17.11.2025                   --                 Kılavuzun ilk yayım tarihi


e-Gider Pusulası Teknik Kılavuzu                                                    Kasım/2025
Versiyon : 1.0                                                                         2 / 21
İçindekiler
1.Giriş ............................................................................................................................... 4
2. e-Gider Pusulası Raporu Veri Formatı ............................................................................ 4
   2.1.XSD Gösterimi ..................................................................................................................... 5
   2.2 e-Gider Pusulası Belgesi Elemanları-Genel ........................................................................... 6
3. Elektronik Gider Pusulası Belgesi ................................................................................... 7
   3.1. Gider Pusulası Belgesi Elemanları-Detay ............................................................................. 7
      3.1.1 UBLExtensions....................................................................................................................................... 7
      3.1.2 UBLVersionID ........................................................................................................................................ 8
      3.1.3 CustomizationID ................................................................................................................................... 8
      3.1.4 ProfileID ................................................................................................................................................ 8
      3.1.5 ID ........................................................................................................................................................... 9
      3.1.6 CopyIndicator ........................................................................................................................................ 9
      3.1.7 UUID ...................................................................................................................................................... 9
      3.1.8 IssueDate .............................................................................................................................................. 9
      3.1.9 IssueTime ............................................................................................................................................ 10
      3.1.10 CreditNoteTypeCode ........................................................................................................................ 10
      3.1.11 Note................................................................................................................................................... 10
      3.1.12 BillingReferance ................................................................................................................................ 11
      3.1.13 AdditionalDocumentReference ........................................................................................................ 12
      3.1.14 Signature ........................................................................................................................................... 13
      3.1.15 AccountingSupplierParty .................................................................................................................. 14
      3.1.16 AccountingCustomerParty ............................................................................................................... 15
      3.1.17 BuyerCustomerParty ........................................................................................................................ 16
      3.1.18 Delivery ............................................................................................................................................. 17
      3.1.19 TaxTotal ............................................................................................................................................ 18
      3.1.20 LegalMonetaryTotal ......................................................................................................................... 19
      3.1.21 CreditNoteLine .................................................................................................................................. 20

4. e-Gider Pusulası Standardı .......................................................................................... 21
5. e-Gider Pusulası Uygulamasına Dâhil Olabilecek Mükellefler ....................................... 21


e-Gider Pusulası Teknik Kılavuzu                                                                                                                      Kasım/2025
Versiyon : 1.0                                                                                                                                           3 / 21
1.Giriş
509 Sıra Numaralı Vergi Usul Kanunu Genel Tebliği ile getirilen e-Gider Pusulası Uygulaması
kapsamında gider pusulası belgesinin ve buna ait e-Arşiv Raporunun oluşturulması, mali
mühür ile zaman damgalı şekilde imzalanması ve oluşturulan raporların Başkanlık sistemine
aktarılması süreçleri bu kılavuzda açıklanmıştır. Bu kılavuz, e-Gider Pusulası Uygulamasına
ilişkin yazılım geliştireceklerin teknik konularda ihtiyaç duyabilecekleri bilgilerin açıklanması
amacıyla hazırlanmıştır. Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible
Markup Language-Genişletilebilir İşaretleme Dili) ve adı geçen diğer kavramlar hakkında temel
düzeyde bilgi sahibi olunması gerekmektedir. Kılavuzda verilen örnekler, şema yapısında yer
alan elemanların kullanım şeklini gösterme amacıyla hazırlanmış olup, mükelleflerin
hazırlayacağı raporlarda elemanların kullanımı bakımından bağlayıcı değildir.


2. e-Gider Pusulası Raporu Veri Formatı
Bu kılavuz, gider pusulası belgesinde geçen elemanlara ait XSD, tanımlama, kullanım şekilleri,
kardinaliteler hakkında bilgi vermek ve örnek kullanım şekillerini göstermek amacı ile
hazırlanmıştır. Kılavuz içerisinde gider pusulası belgesine ilişkin her bir eleman açıklanırken
aşağıdaki tablo yapısı kullanılmıştır.


      [Eleman: UBL adı]       [Eleman: Türkçe karşılığı]
      Diyagram                Bu satırda anlatılan elemanın diyagramı sunulmaktadır.
      Kardinalite             Bu bölümde elemanın kardinalitesi sunulmaktadır. Kardinaliteler
                              aşağıdaki şekilde olabilir:
                              Zorunlu(1): Eleman zorunlu ve mutlaka bir tane bulunmak
                              zorundadır.
                              Zorunlu(1..n): Eleman zorunlu ve en az bir tane bulunmak
                              zorundadır. Eleman birden fazla tekrarlayabilir.
                              Seçimli(0..1): Eleman seçimlidir ve en çok bir tane bulunabilir.
                              Seçimli(0..n): Eleman seçimlidir ve birden fazla tekrarlayabilir.
                              Bağımlı(1): Eleman seçimlidir ve mutlaka 1 tane bulunabilir.
                              Bağımlı(0..1): Eleman bağımlıdır ve en çok bir tane bulunabilir.
                              Bağımlı(0..n):Eleman bağımlıdır ve birden fazla tekrarlayabilir.
      Açıklama                Elemanın ne amaçla kullanıldığı bu bölümde açıklanmaktadır.
      Kullanım                Elemanın nasıl kullanılacağı, diğer elemanlar arasındaki ilişkiler,
                              elemanın veri tipi, elemandaki kısıtlar detaylı olarak bu bölümde
                              açıklanır. Karmaşık elemanların gösterdiği ortak
                              sınıflar ayrıca “Bknz.” ile referans verilmektedir.
      Örnek                    Eleman için bir veya daha çok XML örneği bu bölümde
                               sunulmaktadır.

e-Gider Pusulası Teknik Kılavuzu                                                       Kasım/2025
Versiyon : 1.0                                                                            4 / 21
2.1.XSD Gösterimi

e-Gider Pusulası belgesinin raporuna ait XSD şemasının ana elemanlarının gösterimi aşağıdaki
gibidir.


e-Gider Pusulası Teknik Kılavuzu                                                Kasım/2025
Versiyon : 1.0                                                                     5 / 21
2.2 e-Gider Pusulası Belgesi Elemanları-Genel

e-Gider Pusulası Belgesine ait XSD şemasında yer alan ana elemanların Türkçe karşılıkları ve
içeriğine ilişkin açıklamalar aşağıdaki tabloda yer almaktadır.


  No              Eleman Adı          Türkçe Karşılığı                        İçerik
   1   UBLExtensions               UBL Genişletme        UBL Genişletme Alanı – Bu alanda XAdES
                                   Alanı                 formatında     Elektronik İmza  bilgileri
                                                         bulunmaktadır.
   2   UBLVersionID                UBL Versiyon          UBL Versiyon Numarası
                                   Numarası
   3   CustomizationID             Özelleştirme          UBL Özelleştirme Numarası
                                   Numarası
   4   ProfileID                   Senaryo               Kullanılan Senaryo
   5   ID                          Gider Pusulası        Gider Pusulasına Ait Numara
                                   Numarası
   6   CopyIndicator               Asıl / Suret          Gider Pusulasının Asıl veya Suret Bilgisi
   7   UUID                        Evrensel Tekil        Gider Pusulasının Evrensel Tekliğini Sağlayan
                                   Tanımlama             Numara
                                   Numarası (ETTN)
   8   IssueDate                   Düzenleme Tarihi      Gider Pusulasının Düzenleme Tarihi
   9   IssueTime                   Düzenleme             Gider Pusulasının Düzenleme Zamanı
                                   Zamanı
  10   CreditNoteTypeCode          Tip Kodu              Gider Pusulasının Tip Kodu
  11   Note                        Not                   Gider Pusulası ile İlgili Genel Açıklamalar
  12   BillingReference            Referans Belge        İadeye Konu Fatura Bilgileri
  13   AdditionalDocumentRefer     İlave                 Gider Pusulasına Eklenmek İstenen Diğer Belge
       ence                        Doküman/Bilgiler      veya Bilgileri
  14   Signature                   Mali Mühür/           Mali Mühür ve/veya Elektronik İmza ile Bunlara
                                   Elektronik İmza       Ait Sertifika Bilgileri
  15   AccountingSupplierParty     Gider Pusulası        Gider Pusulasında Mal Temin Eden Taraf Bilgileri
                                   Düzenleyen taraf
  16   AccountingCustomerParty     Alıcı             Gider Pusulasında Malı Satın Alan Taraf Bilgileri
  17   BuyerCustomerParty          Alıcı             Gider Pusulası Belgesinin Düzenlendiği Alıcı
                                                     Adına İşlem Yapan Taraf Bilgileri
  18   Delivery                    Gönderim,         Gider Pusulası Belgesinde Kargo Firmasının
                                   Taşıma, Sevkiyat Vergi Kimlik Numarası, Unvanı ve Kargo Yetki
                                   Bilgileri         Belge Numarası Bilgileri
  19   TaxTotal                    Toplam Vergi      Vergi Bilgileri ve Toplamlar
  20   LegalMonetaryTotal          Parasal Toplamlar Tutarların Toplamları
  21   CreditNoteLine              Gider Pusulası    Gider Pusulasındaki Kalemlerin Bilgileri
                                   kalemleri


e-Gider Pusulası Teknik Kılavuzu                                                        Kasım/2025
Versiyon : 1.0                                                                             6 / 21
3. Elektronik Gider Pusulası Belgesi

3.1. Gider Pusulası Belgesi Elemanları-Detay

       3.1.1 UBLExtensions

        UBLExtensions          UBL Genişletme Alanı
        Diyagram


        Kardinalite           Zorunlu (1)
        Açıklama              Bu alana XAdES formatında mali mühür/ elektronik imza bilgileri
                              yazılacaktır.
        Kullanım              Bknz. Ortak Sınıflar: UBLExtension
        Örnek                 <ext:UBLExtensions>
                               <ext:UBLExtension>
                              <ext:ExtensionContent>
                              <ds:Signature Id="h12345">
                              <ds:SignedInfo>
                              <ds:CanonicalizationMethod
                              Algorithm="http://www.w3.org/TR/2001/REC-xml-
                              c14n20010315#WithComments"/>
                              <ds:SignatureMethod Algorithm="
                              http://www.w3.org/2000/09/xmldsig#rsa-sha1"/>
                              <ds:Reference URI="">
                              <ds:Transforms>
                              <ds:Transform
                              Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-signature"/>
                              </ds:Transforms>
                              <ds:DigestMethod
                              Algorithm="http://www.w3.org/2000/09/xmldsig#sha1"/>
                              <ds:DigestValue>UjBsR09EbGhjZ0dTQUxNQUFBUUNBRU1tQ1p0dU1GU
                              XhEUzhi</ds:DigestValue>
                              </ds:Reference>
                              <ds:Reference URI="12345KeyInfo ">
                              <ds:DigestMethod
                              Algorithm="http://www.w3.org/2000/09/xmldsig#sha1"/>
                              <ds:DigestValue>UjBsR09EbGhjZ0dTQUxNQUFBUUNBRU1tQ1p0dU1GU
                              XhEUzhi</ds:DigestValue>
                              </ds:Reference>
                              </ds:SignedInfo>
                              <ds:SignatureValue>UjBsR09EbGhjZ0dTQUxNQUFBUUNBRU1tQ1p0dU1
                              GUXhEUzhi</ds:SignatureValue>
                              <ds:KeyInfo Id="h12345KeyInfo">
                              <ds:X509Data>
                              <ds:X509Certificate>UjBsR09EbGhjZ0dTQUxNQUFBUUNBRU1tQ1p0dU1
                              GUXhEUzhi</ds:X509Certificate>
                              </ds:X509Data>
                              <ds:KeyValue>
                              <ds:RSAKeyValue>


e-Gider Pusulası Teknik Kılavuzu                                                    Kasım/2025
Versiyon : 1.0                                                                         7 / 21
                              <ds:Modulus>UjBsR09EbGhjZ0dTQUxNQUFBUUNBRU1tQ1p0dU1GUXhE
                              Uzhi</ds:Modulus>
                              <ds:Exponent>AQAB</ds:Exponent>
                              </ds:RSAKeyValue>
                              </ds:KeyValue>
                              </ds:KeyInfo>
                              </ds:Signature>
                              </ext:ExtensionContent>
                              </ext:UBLExtension>
                              </ext:UBLExtensions>


       3.1.2 UBLVersionID

        UBLVersionID           UBL Versiyon Numarası
        Diyagram

        Kardinalite           Zorunlu (1)
        Açıklama              XSD dokümanının UBL sürümü yazılacaktır.
        Kullanım              Bu değer için “2.1” kullanılacaktır.
        Örnek                 <cbc:UBLVersionID>2.1</cbc:UBLVersionID>


       3.1.3 CustomizationID

        CustomizationID        Özelleştirme Numarası
        Diyagram

        Kardinalite           Zorunlu (1)
        Açıklama              UBL’ in özelleştirme numarasıdır.
        Kullanım              Bu değer için “TR1.2.1” kullanılacaktır.
        Örnek                 <cbc:CustomizationID>TR1.2.1</cbc:CustomizationID>


       3.1.4 ProfileID

        ProfileID              Senaryo
        Diyagram

        Kardinalite           Zorunlu (1)
        Açıklama              Bu elemana belgenin gider pusulası olduğunu belirtir “GIDERPUSULASI”
                              yazılacaktır.
        Kullanım              GIDERPUSULASI girilecektir.
        Örnek                 <cbc:ProfileID>GIDERPUSULASI</cbc: ProfileID>


e-Gider Pusulası Teknik Kılavuzu                                                    Kasım/2025
Versiyon : 1.0                                                                         8 / 21
       3.1.5 ID

        ID                     Gider Pusulası Belgesi Numarası
         Diyagram

        Kardinalite           Zorunlu (1)
        Açıklama              Üç haneli alfa numerik birim kod ile 13 haneli müteselsil numaranın
                              birleşiminden meydana gelen Gider Pusulası Belgesi Numarası bu elemana
                              yazılacaktır. Müteselsil numaranın ilk dört hanesi gider pusulasının
                              düzenlendiği yılı kalan dokuz hane ise müteselsil numarayı ifade
                              etmektedir. Gider Pusulası Belgesi düzenleyen bünyesinde aynı Gider
                              Pusulası Belgesi numarası birden fazla kullanılamaz.
        Kullanım              AlphaNumeric
        Örnek                 <cbc:ID>GIP2025000000001</cbc:ID>


       3.1.6 CopyIndicator

        CopyIndicator          Asıl/Suret
        Diyagram

        Kardinalite           Zorunlu (1)
        Açıklama              Bu elemanda düzenlenen Gider Pusulası Belgesinin asıl veya suret olduğu
                              gösterilecektir.
        Kullanım              Asıl ise “false”, suret ise “true”
        Örnek                 <cbc:CopyIndicator>false</cbc:CopyIndicator>


       3.1.7 UUID

        UUID                   Evrensel Tekil Tanımlama Numarası
        Diyagram

        Kardinalite           Zorunlu (1)
        Açıklama              Evrensel Tekil Tanımlama Numarası (ETTN), düzenlenen gider pusulasının
                              evrensel eşsizliğini sağlayan numaradır. Bu numara gider pusulası belgesi
                              düzenleyen tarafından standartlara uygun olarak üretilecektir.
        Kullanım              GUID formatı
        Örnek                 <cbc:UUID>e093a490-dd99-11dd-ad8b-0800200c9a66</cbc:UUID>


       3.1.8 IssueDate

        IssueDate              Düzenlenme Tarihi
         Diyagram

        Kardinalite           Zorunlu (1)

e-Gider Pusulası Teknik Kılavuzu                                                      Kasım/2025
Versiyon : 1.0                                                                           9 / 21
        Açıklama              Bu elemana Gider Pusulası Belgesinin düzenleme tarihi yazılacaktır.
        Kullanım              Yıl-Ay-Gün (YYYY-AA-GG)
        Örnek                 <cbc:IssueDate>2021-04-27</cbc:IssueDate>


       3.1.9 IssueTime

        IssueTime                  Düzenlenme Zamanı
        Diyagram

        Kardinalite           Zorunlu (1)
        Açıklama              Bu elemana Gider Pusulası Belgesinin düzenleme saati yazılacaktır.
        Kullanım              Saat:Dakika:Saniye
        Örnek                 <cbc:IssueTime>14:50:00</cbc:IssueTime>


       3.1.10 CreditNoteTypeCode

        CreditNoteTypeCode CreditNote Tipi Kodu
        Diyagram

        Kardinalite           Zorunlu (1)
        Açıklama              KDV mükellefi olmayanlardan satın alınan mal veya hizmetler için
                              düzenlenecek e-Gider Pusulasında bu alana “SATIS” yazılacaktır.
                              Nihai tüketicilere satılan malların iadesi için düzenlenecek e-Gider
                              Pusulasında bu alana “IADE” yazılacaktır.
        Kullanım              SATIS, IADE
        Örnek                 <cbc:CreditNoteTypeCode>SATIS</cbc:CreditNoteTypeCode>
                              <cbc:CreditNoteTypeCode>IADE</cbc:CreditNoteTypeCode>


       3.1.11 Note

        Note                   Açıklama
        Diyagram


        Kardinalite           Seçimli (0…n)
        Açıklama              Yer verilmek istenen genel açıklamalar için bu eleman kullanılacaktır.
                              Birden fazla açıklama yapılmak istenmesi halinde elemanın tekrar kullanımı
                              mümkündür.
        Kullanım              Serbest Metin
        Örnek                 <cbc:Note>….</cbc:Note>


e-Gider Pusulası Teknik Kılavuzu                                                       Kasım/2025
Versiyon : 1.0                                                                            10 / 21
       3.1.12 BillingReferance

        BillingReference       Fatura Dokümanı Referansı
        Diyagram


        Kardinalite           Seçimli (0…n)
        Açıklama              Nihai tüketicilere satılan malların iadesi için düzenlenecek e-Gider
                              Pusulasında iade edilen ürüne ilişkin düzenlenen belgeye ait belge
                              numarasının bu elemanın altındaki “InvoiceDocumentReference”
                              elemanına yazılması zorunludur.

                              ID alanındaki schemeID FATURANO ya da OKCSERINO yazılarak
                              DocumentDescription alanına EARSIV_FATURA veya SATIS_FISI
                              yazılmalıdır.

                              Önemli Not: Bu eleman şema kuralları gereği seçimlik olarak
                              kullanılmaktadır. e-Gider Pusulası Belgesini düzenleyenler bu alana doğru
                              bilgileri yazmakla yükümlüdür.
        Kullanım              Serbest Metin
        Örnek                 <cbc:Note>….</cbc:Note>


e-Gider Pusulası Teknik Kılavuzu                                                      Kasım/2025
Versiyon : 1.0                                                                           11 / 21
       3.1.13 AdditionalDocumentReference

        AdditionalDocumentReference        İlave Doküman/Bilgiler
        Diyagram


        Kardinalite           Zorunlu (1…n)
        Açıklama              Gider Pusulası Belgesine eklenmek istenen diğer bilgiler için bu eleman
                              kullanılabilecektir. Bu alan aşağıdaki kullanımlar için çoklanacaktır.
        Kullanım              Bknz. Ortak Sınıflar: DocumentReference
        Örnek                 <cac:AdditionalDocumentReference>
                               <cbc:ID>01jal3f6t71000</cbc:ID>
                               <cbc:IssueDate>2025-03-29</cbc:IssueDate>
                               <cbc:DocumentType>XSLT</cbc:DocumentType>
                               <cac:Attachment>
                               <cbc:EmbeddedDocumentBinaryObject mimeCode="application/xml"
                              encodingCode="Base64" characterSetCode="UTF-8"
                              filename="GIB2025000000008.xslt">
                              PD…….
                               </cbc:EmbeddedDocumentBinaryObject>
                               </cac:Attachment>
                              </cac:AdditionalDocumentReference>


e-Gider Pusulası Teknik Kılavuzu                                                   Kasım/2025
Versiyon : 1.0                                                                        12 / 21
       3.1.14 Signature

        Signature              Mali Mühür/İmza
        Diyagram


        Kardinalite           Zorunlu (1…n)
        Açıklama              Bu elemanda kullanılan mali mühür ve/veya elektronik imza ile sertifikalara
                              ilişkin bilgilere yer verilecektir.
        Kullanım              Bknz. Ortak Sınıflar: Signature
        Örnek                 <cac:Signature>
                              <cbc:ID>1288331521</cbc:ID>
                              <cac:SignatoryParty>
                              <cac:PartyIdentification>
                              <cbc:ID schemeID="VKN">9205121120</cbc:ID>
                              </cac:PartyIdentification>
                              <cac:PostalAddress>
                              <cbc:StreetName>Ihlamur Mahallesi Selvi
                              Caddesi Sedir Sokak</cbc:StreetName>
                              <cbc:BuildingNumber>
                              75/A</cbc:BuildingNumber>
                              <cbc:CitySubdivisionName>
                              Kızılay</cbc:CitySubdivisionName>
                              <cbc:CityName>Ankara</cbc:CityName>
                              <cbc:PostalZone>06100</cbc:PostalZone>
                              <cac:Country>
                              <cbc:Name>Türkiye</cbc:Name>
                              </cac:Country>
                              </cac:PostalAddress>
                              </cac:SignatoryParty>
                               <cac:DigitalSignatureAttachment>
                              <cac:ExternalReference>
                              <cbc:URI>#12345</cbc:URI>
                              </cac:ExternalReference>
                              </cac:DigitalSignatureAttachment>
                              </cac:Signature>


e-Gider Pusulası Teknik Kılavuzu                                                       Kasım/2025
Versiyon : 1.0                                                                            13 / 21
       3.1.15 AccountingSupplierParty

        AccountingSupplierParty Düzenleyen Taraf
        Diyagram


        Kardinalite                Zorunlu (1)
        Açıklama                   Gider Pusulası Belgesini düzenleyen taraf için bu eleman
                                   kullanılacaktır.

                                   Ayrıca bu eleman altında “AgentParty” alanına, e-Gider Pusulası
                                   Belgesini düzenleyenler tarafından alıcıya iletilen; iade kodunu
                                   üreten uygulama/platform adının açık hali ya da SMS gönderme
                                   konusunda hizmet aldıkları operator bilgisi yazılmalıdır.
        Kullanım                   Bknz. Ortak Sınıflar: SupplierParty
        Örnek                      <cac:AccountingSupplierParty>
                                       <cac:Party>

                                   <cbc:WebsiteURI>https://www.aaa.com.tr</cbc:WebsiteURI>
                                         <cac:PartyIdentification>
                                            <cbc:ID schemeID="VKN">1234567890</cbc:ID>
                                         </cac:PartyIdentification>
                                         <cac:PartyName>
                                            <cbc:Name>AAA Anonim Şirketi</cbc:Name>
                                         </cac:PartyName>
                                         <cac:PostalAddress>
                                            <cbc:Room>1</cbc:Room>
                                            <cbc:StreetName>Cadde/Sokak</cbc:StreetName>
                                            <cbc:BuildingName>Bina Adı</cbc:BuildingName>
                                            <cbc:BuildingNumber>Bina No</cbc:BuildingNumber>
                                   <cbc:CitySubdivisionName>İlçe</cbc:CitySubdivisionName>
                                            <cbc:CityName>İl</cbc:CityName>
                                            <cbc:PostalZone>Posta Kodu</cbc:PostalZone>
                                            <cbc:Region>Bölge</cbc:Region>
                                            <cbc:District>Mahalle</cbc:District>
                                            <cac:Country>
                                              <cbc:IdentificationCode>TR</cbc:IdentificationCode>
                                              <cbc:Name>TÜRKİYE</cbc:Name>
                                            </cac:Country>
                                         </cac:PostalAddress>
                                         <cac:PartyTaxScheme>
                                            <cac:TaxScheme>
                                              <cbc:Name>Vergi Dairesi</cbc:Name>
                                            </cac:TaxScheme>
                                         </cac:PartyTaxScheme>
                                         <cac:Contact>
                                            <cbc:Telephone>5555555555</cbc:Telephone>
                                   <cbc:ElectronicMail>mail@mail.com</cbc:ElectronicMail>
                                         </cac:Contact>


e-Gider Pusulası Teknik Kılavuzu                                                   Kasım/2025
Versiyon : 1.0                                                                        14 / 21
                                         <cac:AgentParty>
                                            <!-- Belgeyi düzenleyen mükelefin çalışmış olduğu
                                   Operatör Bilgisi -->
                                            <cac:PartyIdentification>
                                              <cbc:ID schemeID="VKN">0987654321</cbc:ID>
                                            </cac:PartyIdentification>
                                            <cac:PartyName>
                                              <cbc:Name>Operatör Unvanı</cbc:Name>
                                            </cac:PartyName>
                                            <cac:PostalAddress>
                                   <cbc:CitySubdivisionName>İlçe</cbc:CitySubdivisionName>
                                              <cbc:CityName>İl</cbc:CityName>
                                              <cac:Country>
                                                 <cbc:Name>TÜRKİYE</cbc:Name>
                                              </cac:Country>
                                            </cac:PostalAddress>
                                         </cac:AgentParty>
                                       </cac:Party>
                                     </cac:AccountingSupplierParty>

       3.1.16 AccountingCustomerParty

        AccountingCustomerParty Alıcı Taraf
        Diyagram


        Kardinalite                 Zorunlu (1)
        Açıklama                    Gider Pusulası Belgesinin düzenlendiği taraf için bu eleman
                                    kullanılacaktır.

                                    e-Gider Pusulası “SATIS” belge tipinde, çıktısının muhatabı
                                    tarafından ıslak imza ile imzalanarak düzenlenmesi yerine alıcının
                                    telefonuna gönderilen SMS KODU yazılmalıdır.

                                    e-Gider Pusulası “IADE” belge tipinde, çıktısının muhatabı
                                    tarafından ıslak imza ile imzalanarak düzenlenmesi yerine, yüz yüze
                                    yapılan iade işlemlerinde alıcının telefonuna gönderilen SMS ya da
                                    İADE KODU, kargo aracılığıyla yapılan iade işlemlerinde ise İADE
                                    KODU yazılmalıdır.

                                    Bu alan altında yer alan;

                                    “Contact”/”Telephone” alanına alıcının telefon bilgisi (SMS ya da
                                    İade Kodu gönderilen telefon bilgisi),

                                    “Contact”/”Name” alanına “SMS” ya da “IADEKODU” yazılarak
                                    “Contact”/”ID” alanına SMS Kodu ya da İade Kodu yazılmalıdır.


e-Gider Pusulası Teknik Kılavuzu                                                     Kasım/2025
Versiyon : 1.0                                                                          15 / 21
        Kullanım                      Bknz. Ortak Sınıflar: CustomerParty
        Örnek                         <cac:AccountingCustomerParty>
                                      <cac:Party>
                                      <cbc:WebsiteURI/>
                                      <cac:PartyIdentification>
                                      <cbc:ID schemeID="TCKN">14604153088</cbc:ID>
                                      </cac:PartyIdentification>
                                      <cac:PostalAddress>
                                      <cbc:StreetName></cbc:StreetName>
                                      <cbc:CitySubdivisionName>Merkez</cbc:CitySubdivisionName>
                                      <cbc:CityName>Niğde</cbc:CityName>
                                      <cbc:Region> </cbc:Region>
                                      <cac:Country>
                                      <cbc:Name>Türkiye</cbc:Name>
                                      </cac:Country>
                                      </cac:PostalAddress>
                                      <cac:Person>
                                      <cbc:FirstName> </cbc:FirstName>
                                      <cbc:FamilyName> </cbc:FamilyName>
                                      </cac:Person>
                                      </cac:Party>
                                      </cac:AccountingCustomerParty>


       3.1.17 BuyerCustomerParty

        BuyerCustomerParty                                 Alıcı Taraf
        Diyagram


        Kardinalite                Seçimli (1)
        Açıklama                   İade edilecek ürüne ait faturada alıcı olarak yer alan kişi haricinde
                                   başka biri tarafından iade işlemi talep ediliyorsa;

                                   İade edilecek ürün için düzenlenen faturada alıcı olarak yer alan kişi
                                   bilgileri e-gider pusulasında “AccountingCustomerParty” alanına, alıcı
                                   adına ürünü iade eden kişi bilgileri ise bu alana yazılacaktır.

                                   Bu alan altında yer alan;

                                   “Contact”/”Telephone” alanına alıcı adına ürünü iade edenin telefon
                                   bilgisi (SMS ya da İade Kodu gönderilen telefon bilgisi),

                                   “Contact”/”Name” alanına “SMS” ya da “IADEKODU” yazılarak
                                   “Contact”/”ID” alanına SMS Kodu ya da İade Kodu yazılmalıdır.


        Kullanım                   Bknz. Ortak Sınıflar: CustomerParty
        Örnek                      <cac:BuyerCustomerParty>


e-Gider Pusulası Teknik Kılavuzu                                                        Kasım/2025
Versiyon : 1.0                                                                             16 / 21
                                   <cac:Party>
                                   <cbc:WebsiteURI/>
                                   <cac:PartyIdentification>
                                   <cbc:ID schemeID="TCKN">14604153090</cbc:ID>
                                   </cac:PartyIdentification>
                                   <cac:PostalAddress>
                                   <cbc:StreetName></cbc:StreetName>
                                   <cbc:CitySubdivisionName>Merkez</cbc:CitySubdivisionName>
                                   <cbc:CityName>Niğde</cbc:CityName>
                                   <cbc:Region> </cbc:Region>
                                   <cac:Country>
                                   <cbc:Name>Türkiye</cbc:Name>
                                   </cac:Country>
                                   </cac:PostalAddress>
                                   <cac:Person>
                                   <cbc:FirstName> </cbc:FirstName>
                                   <cbc:FamilyName> </cbc:FamilyName>
                                   </cac:Person>
                                   </cac:Party>
                                   </cac:BuyerCustomerParty>


       3.1.18 Delivery

       Delivery                       Gönderim, Taşıma, Sevkiyat Bilgileri
        Diyagram


        Kardinalite                   Seçimli(0..n)
        Açıklama                      Ürün iade işleminin kargo üzerinden gerçekleştirilmesi
                                      durumunda, e-Gider Pusulası Belgesinde “IADE” tipi ile oluşturulan
                                      belgede bu alanın altında “DeliveryParty” alanına Kargo Firmasının
                                      Vergi Kimlik Numarası, Unvanı ve Kargo Yetki Belge Numarası
                                      bilgilerinin yazılması zorunludur.
                                      Önemli Not: Bu eleman şema kuralları gereği seçimlik olarak


e-Gider Pusulası Teknik Kılavuzu                                                       Kasım/2025
Versiyon : 1.0                                                                            17 / 21
                                      kullanılmaktadır. Ürün iade işleminin kargo üzerinden
                                      gerçekleştirilmesi durumunda e-Gider Pusulası Belgesini
                                      düzenleyenler bu alana doğru bilgileri yazmakla yükümlüdür.
        Kullanım                      Bknz. Ortak Sınıflar: Delivery
        Örnek                         <cac:Delivery>
                                           <cac:DeliveryParty>
                                             <cbc:IndustryClassificationCode
                                      name="YETKIBELGENO">Kargo Firması Yetki Belgesi
                                               Numarası</cbc:IndustryClassificationCode>
                                             <cac:PartyIdentification>
                                               <cbc:ID schemeID="VKN">0123456789</cbc:ID>
                                             </cac:PartyIdentification>
                                             <cac:PartyName>
                                               <cbc:Name>Kargo Firması Unvanı</cbc:Name>
                                             </cac:PartyName>
                                             <cac:PostalAddress>
                                      <cbc:CitySubdivisionName>İlçe</cbc:CitySubdivisionName>
                                               <cbc:CityName>İl</cbc:CityName>
                                               <cac:Country>
                                                 <cbc:Name>Ülke</cbc:Name>
                                               </cac:Country>
                                             </cac:PostalAddress>
                                           </cac:DeliveryParty>
                                        </cac:Delivery>


       3.1.19 TaxTotal

       TaxTotal                Toplam Vergi
        Diyagram


        Kardinalite           Zorunlu (1…n)
        Açıklama              Bu elemana vergi ve diğer yasal yükümlülükler ile ilgili bilgiler yazılacaktır.
        Kullanım              Bknz. Ortak Sınıflar: TaxTotal
        Örnek                 <cac:TaxTotal>
                               <cbc:TaxAmount currencyID="TRY">175</cbc:TaxAmount>
                               <cac:TaxSubtotal>
                               <cbc:TaxableAmount
                              currencyID="TRY">1750</cbc:TaxableAmount>
                               <cbc:TaxAmount currencyID="TRY">175</cbc:TaxAmount>
                              <cbc:CalculationSequenceNumeric>1</cbc:CalculationSequenceNumeric
                              >
                               <cbc:Percent>10</cbc:Percent>
                               <cac:TaxCategory>
                               <cac:TaxScheme>

e-Gider Pusulası Teknik Kılavuzu                                                           Kasım/2025
Versiyon : 1.0                                                                                18 / 21
                               <cbc:Name>Katma Değer Vergisi</cbc:Name>
                               <cbc:TaxTypeCode>0015</cbc:TaxTypeCode>
                               </cac:TaxScheme>
                               </cac:TaxCategory>
                               </cac:TaxSubtotal>
                               </cac:TaxTotal>


       3.1.20 LegalMonetaryTotal

       LegalMonetaryTotal Parasal Toplamlar
        Diyagram


        Kardinalite           Zorunlu (1)
        Açıklama              Bu elemanda tutarların toplamları yer alacaktır.
        Kullanım              Bknz. Ortak Sınıflar: LegalMonetaryTotal
        Örnek                 <cac:LegalMonetaryTotal>
                                  <cbc:LineExtensionAmount
                              currencyID="TRY">1750</cbc:LineExtensionAmount>
                                  <cbc:TaxExclusiveAmount
                              currencyID="TRY">1750</cbc:TaxExclusiveAmount>
                                  <cbc:TaxInclusiveAmount
                              currencyID="TRY">1925</cbc:TaxInclusiveAmount>
                                  <cbc:PayableAmount
                              currencyID="TRY">1925</cbc:PayableAmount>
                                </cac:LegalMonetaryTotal>


e-Gider Pusulası Teknik Kılavuzu                                                 Kasım/2025
Versiyon : 1.0                                                                      19 / 21
       3.1.21 CreditNoteLine

       CreditNoteLine         Kalem Bilgileri
        Diyagram


        Kardinalite           Zorunlu (1…n)
        Açıklama              Bu elemanda gider pusulası belgesinde yer alan kalemlere ait bilgiler yer
                              alacaktır.
        Kullanım              Bknz. Ortak Sınıflar: CreditNoteLine
        Örnek                 <cac:CreditNoteLine>
                                  <cbc:ID>1</cbc:ID>
                                               <cbc:CreditedQuantity
                              unitCode="C62">1</cbc:CreditedQuantity>
                                               <cbc:LineExtensionAmount
                              currencyID="TRY">1750</cbc:LineExtensionAmount>
                                               <cac:TaxTotal>
                                  <cbc:TaxAmount currencyID="TRY">175</cbc:TaxAmount>
                                  <cac:TaxSubtotal>
                                    <cbc:TaxableAmount
                              currencyID="TRY">1750</cbc:TaxableAmount>
                                    <cbc:TaxAmount currencyID="TRY">175</cbc:TaxAmount>
                                                       <cbc:Percent>10</cbc:Percent>
                                    <cac:TaxCategory>
                                        <cac:TaxScheme>
                                          <cbc:TaxTypeCode>0015</cbc:TaxTypeCode>
                                        </cac:TaxScheme>
                                    </cac:TaxCategory>
                                  </cac:TaxSubtotal>
                                 </cac:TaxTotal>
                                  <cac:Item>
                                    <cbc:Name>Ürün Adı</cbc:Name>
                                  </cac:Item>
                                  <cac:Price>
                                    <cbc:PriceAmount currencyID="TRY">1750</cbc:PriceAmount>
                                  </cac:Price>
                                </cac:CreditNoteLine>


e-Gider Pusulası Teknik Kılavuzu                                                      Kasım/2025
Versiyon : 1.0                                                                           20 / 21
4. e-Gider Pusulası Standardı
e-Gider Pusulası Uygulamasında kullanılan elektronik belge formatı, üzerinde mali mühür/NES
taşımaya, belge üzerinde doğrulamaya, görüntülemeye, istenen işlenebilir veri formatını
taşımaya ve kâğıt baskı almaya imkân veren genel tanınırlığa sahip bir format olmalıdır. Gider
Pusulası formatı olarak XSD de belirtilen format kullanılmalıdır. Bu veriler XADES-BES standardı
kullanılarak mali mühür/NES ile imzalanmalıdır.


5. e-Gider Pusulası Uygulamasına Dâhil Olabilecek Mükellefler

e-Gider Pusulası uygulamasına dahil olabilecek mükellefler için aşağıdaki belirlemeler
yapılmıştır. Söz konusu şartları sağlayan mükellefler e-Gider Pusulası uygulamasını
kullanabilecektir.
Perakende sektöründe hizmet veren (faaliyet kodları içerisinde 47 ile başlayan NACE
kodundan faaliyeti olup e-Fatura uygulamasına dâhil olan) mükelleflerden 2024 hesap dönemi
sonu itibarıyla satış veya gayrisafi iş hasılatının 110 milyon TL’yi, bilanço aktif toplamının 110
milyon TL’yi, bilanço öz sermaye veya öz kaynak toplamının 11 milyon TL’yi aşması
koşullarından en az ikisini sağlayan mükellefler, e-Gider Pusulası uygulamasını Başkanlığımızca
yetkilendirilen   ve   https://ebelge.gib.gov.tr/anasayfa.html     adresinde    duyurulan    özel
entegratörler aracılığıyla kullanabileceklerdir. Bu bölümde yer alan tutarlar, 1/1/2026
tarihinden başlayarak, takvim yılı başından geçerli olmak üzere her yıl bir önceki yıla ilişkin
olarak 213 sayılı Kanunun mükerrer 298 inci maddesi hükümleri uyarınca tespit ve ilan edilen
yeniden değerleme oranında artırılarak uygulanır. Bu şekilde hesaplanan tutarların %5’ini
aşmayan kesirler dikkate alınmaz.


e-Gider Pusulası Teknik Kılavuzu                                                      Kasım/2025
Versiyon : 1.0                                                                           21 / 21
