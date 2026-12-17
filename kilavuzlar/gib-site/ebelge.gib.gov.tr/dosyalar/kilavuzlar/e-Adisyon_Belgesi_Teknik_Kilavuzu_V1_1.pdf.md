---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/e-Adisyon_Belgesi_Teknik_Kilavuzu_V1_1.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 18
sha256: b89a17776dbabdddbf366963ea394bfb0d2a3d55fbd8318829631a669b781e7b
boyut_bayt: 903017
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-ADİSYON BELGESİ
       TEKNİK KILAVUZU


                  Mayıs 2023
                   ANKARA
          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
             Yayım
Versiyon                   Eklenen/Silinen/Değişen Bölüm                         Açıklama
              Tarihi
  1.0      30.07.2021                      --                    Kılavuzun ilk yayım tarihi
                                                                 3.1.12
                        3.1.12                                   AdditionalDocumentReference
  1.1      12.05.2023   AdditionalDocumentReference              bölümüne konaklama hizmeti
                        başlıklı bölümde değişiklik yapılmıştır. alanlara düzenlenecek e-adisyon
                                                                 belgesi ile ilgili açıklama eklenmiştir.
                        4. e-Adisyon Standardı başlıklı bölüm İlgili bölümde e-Adisyon Standardı
  1.1      12.05.2023
                        eklenmiştir.                             açıklanmıştır.


e-Adisyon Belgesi Teknik Kılavuzu                                                           Mayıs/2023
Versiyon : 1.1                                                                                 2 / 18
İçindekiler
1.Giriş ............................................................................................................................... 4
2. e-Adisyon Raporu Veri Formatı ...................................................................................... 4
   2.1.XSD Gösterimi ..................................................................................................................... 5
   2.2 e-Adisyon Belgesi Elemanları-Genel ..................................................................................... 6
3. Elektronik Adisyon Belgesi ............................................................................................. 7
   3.1. Adisyon Belgesi Elemanları-Detay ....................................................................................... 7
      3.1.1 UBLExtensions....................................................................................................................................... 7
      3.1.2 UBLVersionID ........................................................................................................................................ 8
      3.1.3 CustomizationID ................................................................................................................................... 8
      3.1.4 ProfileID ................................................................................................................................................ 8
      3.1.5 ID ........................................................................................................................................................... 9
      3.1.6 CopyIndicator ........................................................................................................................................ 9
      3.1.7 UUID ...................................................................................................................................................... 9
      3.1.8 IssueDate ............................................................................................................................................ 10
      3.1.9 IssueTime ............................................................................................................................................ 10
      3.1.10 CreditNoteTypeCode ........................................................................................................................ 10
      3.1.11 Note................................................................................................................................................... 10
      3.1.12 AdditionalDocumentReference ........................................................................................................ 11
      3.1.13 Signature ........................................................................................................................................... 12
      3.1.14 AccountingSupplierParty .................................................................................................................. 13
      3.1.15 AccountingCustomerParty ............................................................................................................... 14
      3.1.16 SellerSupplierParty ........................................................................................................................... 14
      3.1.17 TaxTotal ............................................................................................................................................ 15
      3.1.18 LegalMonetaryTotal ......................................................................................................................... 16
      3.1.19 CreditNoteLine .................................................................................................................................. 17

4. e-Adisyon Standardı .................................................................................................... 18


e-Adisyon Belgesi Teknik Kılavuzu                                                                                                                     Mayıs/2023
Versiyon : 1.1                                                                                                                                           3 / 18
1.Giriş

509 Sıra Numaralı Vergi Usul Kanunu Genel Tebliği (526 Sıra Numaralı Vergi Usul Kanunu
Tebliği ile eklenen “IV.12. e-Adisyon Uygulaması” başlıklı bölüm) ile getirilen e-Adisyon
Uygulaması kapsamında adisyon belgesinin ve adisyon belgesine ait e-Arşiv Raporunun
oluşturulması, mali mühür ile zaman damgalı şekilde imzalanması ve oluşturulan raporların
Başkanlık sistemine aktarılması süreçleri bu kılavuzda açıklanmıştır.
Bu kılavuz, e-Adisyon Uygulamasına ilişkin yazılım geliştireceklerin teknik konularda ihtiyaç
duyabilecekleri bilgileri vermek amacıyla hazırlanmıştır.
Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup Language-
Genişletilebilir İşaretleme Dili) ve adı geçen diğer kavramlar hakkında temel düzeyde bilgi
sahibi olunması gerekmektedir.
Kılavuzda verilen örnekler, şema yapısında yer alan elemanların kullanım şeklini gösterme
amacıyla hazırlanmış olup, mükelleflerin hazırlayacağı raporlarda elemanların kullanımı
bakımından bağlayıcı değildir.


2. e-Adisyon Raporu Veri Formatı
Bu kılavuz, adisyon belgesinde geçen elemanlara ait XSD, tanımlama, kullanım şekilleri,
kardinaliteler hakkında bilgi vermek ve örnek kullanım şekillerini göstermek amacı ile
hazırlanmıştır.
Kılavuz içerisinde adisyon belgesine ilişkin her bir eleman açıklanırken aşağıdaki tablo yapısı
kullanılmıştır.


      [Eleman: UBL adı]                               [Eleman: Türkçe karşılığı]
      Diyagram               Bu satırda anlatılan elemanın diyagramı sunulmaktadır.
      Kardinalite            Bu bölümde elemanın kardinalitesi sunulmaktadır.
                             Kardinaliteler aşağıdaki şekilde olabilir:
                             Zorunlu(1): Eleman zorunlu ve mutlaka bir tane bulunmak
                             zorundadır.
                             Zorunlu(1..n): Eleman zorunlu ve en az bir tane bulunmak zorundadır.
                             Eleman birden fazla tekrarlayabilir.
                             Seçimli(0..1): Eleman seçimlidir ve en çok bir tane bulunabilir.
                             Seçimli(0..n): Eleman seçimlidir ve birden fazla tekrarlayabilir.
                             Bağımlı(1): Eleman seçimlidir ve mutlaka 1 tane bulunabilir.
                             Bağımlı(0..1): Eleman bağımlıdır ve en çok bir tane bulunabilir.
                             Bağımlı(0..n):Eleman bağımlıdır ve birden fazla tekrarlayabilir.


e-Adisyon Belgesi Teknik Kılavuzu                                                    Mayıs/2023
Versiyon : 1.1                                                                          4 / 18
      Açıklama               Elemanın ne amaçla kullanıldığı bu bölümde açıklanmaktadır.
      Kullanım               Elemanın nasıl kullanılacağı, diğer elemanlar arasındaki ilişkiler,
                             elemanın veri tipi, elemandaki kısıtlar detaylı olarak bu bölümde
                             açıklanır. Karmaşık elemanların gösterdiği ortak
                             sınıflar ayrıca “Bknz.” ile referans verilmektedir.
      Örnek                  Eleman için bir veya daha çok XML örneği bu bölümde
                             sunulmaktadır.


2.1.XSD Gösterimi

Adisyon belgesinin BAŞKANLIK’a raporlanması konusu e-Arşiv teknik kılavuzunda ayrıca
açıklanacaktır.
Adisyon belgesine ait XSD şemasının ana elemanlarının gösterimi aşağıdaki gibidir.


e-Adisyon Belgesi Teknik Kılavuzu                                                    Mayıs/2023
Versiyon : 1.1                                                                          5 / 18
2.2 e-Adisyon Belgesi Elemanları-Genel

e-Adisyon Belgesine ait XSD şemasında yer alan ana elemanların Türkçe karşılıkları ve içeriğine
ilişkin açıklamalar, aşağıdaki tabloda yer almaktadır.


  No           Eleman Adı             Türkçe Karşılığı                        İçerik
   1   UBLExtensions                UBL Genişletme       UBL Genişletme Alanı – Bu alanda XAdES
                                    Alanı                formatında Elektronik İmza bilgileri
                                                         bulunmaktadır.
   2   UBLVersionID                 UBL Versiyon         UBL Versiyon Numarası
                                    Numarası
   3   CustomizationID              Özelleştirme         UBL Özelleştirme Numarası
                                    Numarası
   4   ProfileID                    Senaryo              Kullanılan Senaryo
   5   ID                           Adisyon Numarası     Adisyon Belgesine Ait Numara
   6   CopyIndicator                Asıl / Suret         Adisyon Belgesinin Asıl veya Suret Bilgisi
   7   UUID                         Evrensel Tekil       Adisyon Belgesinin Evrensel Tekliğini Sağlayan
                                    Tanımlama            Numara
                                    Numarası (ETTN)
   8   IssueDate                    Düzenleme Tarihi     Adisyon Belgesinin Düzenleme Tarihi
   9   IssueTime                    Düzenleme            Adisyon Belgesinin Düzenleme Zamanı
                                    Zamanı
  10   CreditNoteTypeCode           Tip Kodu          Adisyon Belgesinin Tip Kodu
  11   Note                         Not               Adisyon Belgesi ile İlgili Genel Açıklamalar
  12   AdditionalDocumentRefer      İlave             Adisyon Belgesine Eklenmek İstenen Diğer
       ence                         Doküman/Bilgiler  Belge veya Bilgileri
  13   Signature                    Mali Mühür/       Mali Mühür ve/veya Elektronik İmza ile Bunlara
                                    Elektronik İmza   Ait Sertifika Bilgileri
  14   AccountingSupplierParty      Adisyon Belgesi   Adisyon Belgesindeki Mal veya Hizmeti
                                    Düzenleyen taraf  Sağlayan Taraf Bilgileri
  15   AccountingCustomerParty      Alıcı             Adisyon Belgesindeki Mal veya Hizmeti
                                                      Alan Taraf Bilgileri
  16   SellerSupplierParty          Hizmeti Sağlayan Adisyon Belgesindeki Mal veya Hizmeti
                                    (Satan) Taraf     Gerçekleştiren Taraf Bilgileri
  17   TaxTotal                     Toplam Vergi      Vergi Bilgileri ve Toplamlar
  18   LegalMonetaryTotal           Parasal Toplamlar Tutarların Toplamları
  19   CreditNoteLine               Adisyon Belgesi   Adisyon Belgesindeki kalemlerin bilgileri
                                    kalemleri


e-Adisyon Belgesi Teknik Kılavuzu                                                       Mayıs/2023
Versiyon : 1.1                                                                             6 / 18
3. Elektronik Adisyon Belgesi

3.1. Adisyon Belgesi Elemanları-Detay

       3.1.1 UBLExtensions

        UBLExtensions                                 UBL Genişletme Alanı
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
                              Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-
                              signature"/>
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


e-Adisyon Belgesi Teknik Kılavuzu                                              Mayıs/2023
Versiyon : 1.1                                                                    7 / 18
                              <ds:X509Certificate>UjBsR09EbGhjZ0dTQUxNQUFBUUNBRU1tQ1p0dU1
                              GUXhEUzhi</ds:X509Certificate>
                              </ds:X509Data>
                              <ds:KeyValue>
                              <ds:RSAKeyValue>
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

        UBLVersionID                                      UBL Versiyon Numarası
        Diyagram

        Kardinalite                 Zorunlu (1)
        Açıklama                    XSD dokümanının UBL sürümü yazılacaktır.
        Kullanım                    Bu değer için “2.1” kullanılacaktır.
        Örnek                       <cbc:UBLVersionID>2.1</cbc:UBLVersionID>


       3.1.3 CustomizationID

        CustomizationID                                   Özelleştirme Numarası
        Diyagram

        Kardinalite                 Zorunlu (1)
        Açıklama                    UBL’ in özelleştirme numarasıdır.
        Kullanım                    Bu değer için “TR1.2.1” kullanılacaktır.
        Örnek                       <cbc:CustomizationID>TR1.2.1</cbc:CustomizationID>


       3.1.4 ProfileID

        ProfileID                                         Senaryo
        Diyagram

        Kardinalite                 Zorunlu (1)
        Açıklama                    Kullanılan senaryodur.
        Kullanım                    EARSIVBELGE girilecektir.
        Örnek                       <cbc:ProfileID>EARSIVBELGE</cbc: ProfileID>


e-Adisyon Belgesi Teknik Kılavuzu                                                  Mayıs/2023
Versiyon : 1.1                                                                        8 / 18
       3.1.5 ID

        ID                                                 Adisyon Belgesi Numarası
         Diyagram

        Kardinalite                 Zorunlu (1)
        Açıklama                    Üç haneli alfa numerik birim kod ile 13 haneli müteselsil numaranın
                                    birleşiminden meydana gelen Adisyon Belgesi Numarası bu elemana
                                    yazılacaktır. Müteselsil numaranın ilk dört hanesi adisyonun
                                    düzenlendiği yılı kalan dokuz hane ise müteselsil numarayı ifade
                                    etmektedir. Adisyon Belgesi düzenleyen bünyesinde aynı Adisyon
                                    Belgesi numarası birden fazla kullanılamaz.
        Kullanım                    AlphaNumeric
        Örnek                       <cbc:ID>GIB2021000000001</cbc:ID>


       3.1.6 CopyIndicator

        CopyIndicator                                      Asıl/Suret
        Diyagram

        Kardinalite                 Zorunlu (1)
        Açıklama                    Bu elemanda düzenlenen Adisyon Belgesinin asıl veya suret olduğu
                                    gösterilecektir.
        Kullanım                    Asıl ise “false”, suret ise “true”
        Örnek                       <cbc:CopyIndicator>false</cbc:CopyIndicator>


       3.1.7 UUID

        UUID                                               Evrensel Tekil Tanımlama Numarası
        Diyagram

        Kardinalite                 Zorunlu (1)
        Açıklama                    Evrensel Tekil Tanımlama Numarası (ETTN), düzenlenen adisyonun
                                    evrensel eşsizliğini sağlayan numaradır. Bu numara adisyon belgesi
                                    düzenleyen tarafından standartlara uygun olarak üretilecektir.
        Kullanım                    GUID formatı
        Örnek                       <cbc:UUID>e093a490-dd99-11dd-ad8b-0800200c9a66</cbc:UUID>


e-Adisyon Belgesi Teknik Kılavuzu                                                     Mayıs/2023
Versiyon : 1.1                                                                           9 / 18
       3.1.8 IssueDate

        IssueDate                                           Düzenlenme Tarihi
         Diyagram

        Kardinalite                 Zorunlu (1)
        Açıklama                    Bu elemana adisyon belgesinin düzenleme tarihi yazılacaktır.
        Kullanım                    Yıl-Ay-Gün (YYYY-AA-GG)
        Örnek                       <cbc:IssueDate>2021-04-27</cbc:IssueDate>


       3.1.9 IssueTime

        IssueTime                                           Düzenlenme Zamanı
        Diyagram

        Kardinalite                 Zorunlu (1)
        Açıklama                    Bu elemana adisyon belgesinin düzenleme saati yazılacaktır.
        Kullanım                    Saat:Dakika:Saniye
        Örnek                       <cbc:IssueTime>14:50:00</cbc:IssueTime>


       3.1.10 CreditNoteTypeCode

        CreditNoteTypeCode                                  CreditNote Tipi Kodu
        Diyagram

        Kardinalite                 Zorunlu (1)
        Açıklama                    Bu elemana belgenin adisyon belgesi olduğunu belirtir ADISYON
                                    yazılacaktır.
        Kullanım                    ADISYON
        Örnek                       <cbc:CreditNoteTypeCode>ADISYON</cbc:CreditNoteTypeCode>


       3.1.11 Note

        Note                                                Açıklama
        Diyagram


        Kardinalite                 Seçimli (0…n)
        Açıklama                    Yer verilmek istenen genel açıklamalar için bu eleman kullanılacaktır.
                                    Birden fazla açıklama yapılmak istenmesi halinde elemanın tekrar
                                    kullanımı mümkündür.
        Kullanım                    Serbest Metin
        Örnek                       <cbc:Note>….</cbc:Note>


e-Adisyon Belgesi Teknik Kılavuzu                                                       Mayıs/2023
Versiyon : 1.1                                                                             10 / 18
       3.1.12 AdditionalDocumentReference

        AdditionalDocumentReference                        İlave Doküman/Bilgiler
        Diyagram


        Kardinalite           Zorunlu (1…n)
        Açıklama              Adisyon belgesine eklenmek istenen diğer bilgiler için bu eleman
                              kullanılabilecektir. Bu alan aşağıdaki kullanımlar için çoklanacaktır.
                                       1- e-Adisyon belgesinin açılma tarih ve zamanı ile kapanma tarih ve
                                           zamanı
                                       2- Hizmetin tamamlanması ile birlikte düzenlenecek e-Fatura veya
                                           e-Arşiv Fatura’nın evrensel tekil tanımlama numarası (ETTN)
                                           veya perakende satış fişinin düzenlendiği ÖKC’nin cihaz sicil
                                           numarası. ID alanındaki schemaID ETTN ya da OKC_SERI_NO
                                           yazılmalıdır.    DocumentDescription         alanına     EFATURA,
                                           EARSIV_FATURA, SATIS_FISI yazılmalıdır.
                              Konaklama hizmeti veren işletmelerde, hizmeti alan kişiye konaklama
                              süresinin sonunda düzenlenecek belgenin e-fatura ya da e-arşiv fatura olması
                              durumunda;
                              e-fatura ya da e-arşiv fatura için oluşturalacak ETTN bilgisinin konaklama
                              süresi boyunca düzenlenecek e-adisyon belgesinin bu alanına yazılması
                              gerekmektedir. Konaklama süresi sonunda düzenlenecek e-fatura veya e-
                              arşiv faturanın daha önce oluşturulan ETTN bilgisi ile düzenlenmesi
                              zorunludur.
        Kullanım              Bknz. Ortak Sınıflar: DocumentReference
        Örnek
                              1.MADDE İÇİN ÖRNEK;

                                  <cac:AdditionalDocumentReference>
                                    <cbc:ID schemeID="ADISYON_SESSION"> e093a490-dd99-11dd-
                              ad8b-0800200c9a99</cbc:ID>
                                    <cbc:IssueDate>2021-07-30</cbc:IssueDate>
                                    <cbc:DocumentDescription>ADISYON</cbc:DocumentDescription>
                                    <cac:ValidityPeriod>
                                      <cbc:StartDate>2021-07-30</cbc:StartDate>

e-Adisyon Belgesi Teknik Kılavuzu                                                       Mayıs/2023
Versiyon : 1.1                                                                             11 / 18
                                        <cbc:StartTime>23:30:00.000</cbc:StartTime>
                                        <cbc:EndDate>2021-07-31</cbc:EndDate>
                                        <cbc:EndTime>00:30:00.000</cbc:EndTime>
                                      </cac:ValidityPeriod>
                                    </cac:AdditionalDocumentReference>


                              2.MADDE İÇIN ÖRNEK;

                              <cac:AdditionalDocumentReference>
                                    <cbc:ID schemeID="ETTN"> e093a490-dd99-11dd-ad8b-
                              0800200c9a99</cbc:ID>
                                    <cbc:IssueDate>2021-07-30</cbc:IssueDate>
                                    <cbc:DocumentDescription>EFATURA</cbc:DocumentDescription>
                              </cac:AdditionalDocumentReference>


       3.1.13 Signature

        Signature                                         Mali Mühür/İmza
        Diyagram


        Kardinalite                 Zorunlu (1…n)
        Açıklama                    Bu elemanda kullanılan mali mühür ve/veya elektronik imza ile
                                    sertifikalara ilişkin bilgilere yer verilecektir.
        Kullanım                    Bknz. Ortak Sınıflar: Signature
        Örnek                       <cac:Signature>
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


e-Adisyon Belgesi Teknik Kılavuzu                                                     Mayıs/2023
Versiyon : 1.1                                                                           12 / 18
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


       3.1.14 AccountingSupplierParty

        AccountingSupplierParty                             Düzenleyen Taraf
        Diyagram


        Kardinalite                 Zorunlu (1)
        Açıklama                    Adisyon Belgesini düzenleyen taraf için bu eleman kullanılacaktır.
        Kullanım                    Bknz. Ortak Sınıflar: SupplierParty
        Örnek                       <cac:AccountingSupplierParty>
                                     <cac:Party>
                                     <cac:PartyIdentification>
                                     <cbc:ID
                                    schemeID="TCKN">1234567890</cbc:ID>
                                     </cac:PartyIdentification>
                                     <cac:PartyName>
                                     <cbc:Name>Firma ismi A.Ş.</cbc:Name>
                                     </cac:PartyName>
                                     <cac:PostalAddress>
                                     <cbc:StreetName>Şenlikköy Mh. Florya Cd.
                                    No:7</cbc:StreetName>
                                    <cbc:CitySubdivisionName>Bakırköy</cbc:CitySubdivisionNa
                                    me>
                                     <cbc:CityName>İstanbul</cbc:CityName>
                                     <cbc:Region>Bakırköy</cbc:Region>
                                     <cac:Country>
                                     <cbc:Name>Türkiye</cbc:Name>
                                     </cac:Country>
                                     </cac:PostalAddress>
                                     <cac:PartyTaxScheme>
                                     <cac:TaxScheme>
                                     <cbc:Name>Küçükçekmece</cbc:Name>
                                     </cac:TaxScheme>
                                     </cac:PartyTaxScheme>
                                     </cac:Party>
                                     </cac:AccountingSupplierParty>


e-Adisyon Belgesi Teknik Kılavuzu                                                        Mayıs/2023
Versiyon : 1.1                                                                              13 / 18
       3.1.15 AccountingCustomerParty

        AccountingCustomerParty                             Alıcı Taraf
        Diyagram


        Kardinalite                 Zorunlu (1)
        Açıklama                    Adisyon Belgesinin düzenlendiği taraf için bu eleman kullanılacaktır.
        Kullanım                    Bknz. Ortak Sınıflar: CustomerParty
        Örnek                       <cac:AccountingCustomerParty>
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


       3.1.16 SellerSupplierParty

        SellerSupplierParty                                  Hizmeti Sağlayan Taraf
        Diyagram


        Kardinalite                 Seçimli (1)
        Açıklama                    Adisyon Belgesinde yer alan hizmetleri sağlayan taraf için bu eleman
                                    kullanılacaktır.


e-Adisyon Belgesi Teknik Kılavuzu                                                        Mayıs/2023
Versiyon : 1.1                                                                              14 / 18
        Kullanım                     Bknz. Ortak Sınıflar: SupplierParty
        Örnek                        <cac: SellerSupplierParty >
                                     <cac:Party>
                                     <cbc:WebsiteURI/>
                                     <cac:PartyIdentification>
                                     <cbc:ID schemeID="MASA_NO">B11</cbc:ID>
                                     </cac:PartyIdentification>
                                     <cac:PartyIdentification>
                                     <cbc:ID schemeID="KULLANICI">Admin1</cbc:ID>
                                     </cac:PartyIdentification>
                                     <cac:PostalAddress>
                                     <cbc:StreetName> </cbc:StreetName>
                                     <cbc:CitySubdivisionName>Merkez</cbc:CitySubdivisionName>
                                     <cbc:CityName>Niğde</cbc:CityName>
                                     <cbc:Region> </cbc:Region>
                                     <cac:Country>
                                     <cbc:Name>Türkiye</cbc:Name>
                                     </cac:Country>
                                     </cac:PostalAddress>
                                     <cac:Person>
                                     <cbc:FirstName></cbc:FirstName>
                                     <cbc:FamilyName></cbc:FamilyName>
                                     </cac:Person>
                                     </cac:Party>
                                     </cac:AccountingCustomerParty>


       3.1.17 TaxTotal

       TaxTotal                                           Toplam Vergi
        Diyagram


        Kardinalite                 Zorunlu (1…n)
        Açıklama                    Bu elemana vergi ve diğer yasal yükümlülükler ile ilgili bilgiler
                                    yazılacaktır.
        Kullanım                    Bknz. Ortak Sınıflar: TaxTotal
        Örnek                       <cac:TaxTotal>
                                     <cbc:TaxAmount currencyID="TRY">140</cbc:TaxAmount>
                                     <cac:TaxSubtotal>
                                     <cbc:TaxableAmount
                                    currencyID="TRY">1750</cbc:TaxableAmount>
                                     <cbc:TaxAmount currencyID="TRY">140</cbc:TaxAmount>
                                    <cbc:CalculationSequenceNumeric>1</cbc:CalculationSequenceNu
                                    meric>
                                     <cbc:Percent>8</cbc:Percent>


e-Adisyon Belgesi Teknik Kılavuzu                                                    Mayıs/2023
Versiyon : 1.1                                                                          15 / 18
                                    <cac:TaxCategory>
                                    <cac:TaxScheme>
                                    <cbc:Name>Katma Değer Vergisi</cbc:Name>
                                    <cbc:TaxTypeCode>0015</cbc:TaxTypeCode>
                                    </cac:TaxScheme>
                                    </cac:TaxCategory>
                                    </cac:TaxSubtotal>
                                    </cac:TaxTotal>


       3.1.18 LegalMonetaryTotal

       LegalMonetaryTotal                                Parasal Toplamlar
        Diyagram


        Kardinalite                 Zorunlu (1)
        Açıklama                    Bu elemanda tutarların toplamları yer alacaktır.
        Kullanım                    Bknz. Ortak Sınıflar: LegalMonetaryTotal
        Örnek                       <cac:LegalMonetaryTotal>
                                    <cbc:LineExtensionAmount
                                    currencyID="TRY">90</cbc:LineExtensionAmount>
                                    <cbc:TaxExclusiveAmount
                                    currencyID="TRY">80</cbc:TaxExclusiveAmount>
                                    <cbc:TaxInclusiveAmount
                                    currencyID="TRY">94</cbc:TaxInclusiveAmount>
                                    <cbc:AllowanceTotal currencyID="TRY">10</cbc: AllowanceTotal >
                                    <cbc:PayableRoundingAmount
                                    currencyID="TRY">0.4</cbc:PayableRoundingAmount>
                                    <cbc:PayableAmount
                                    currencyID="TRY">94.4</cbc:PayableAmount>
                                    </cac:LegalMonetaryTotal>


e-Adisyon Belgesi Teknik Kılavuzu                                                  Mayıs/2023
Versiyon : 1.1                                                                        16 / 18
       3.1.19 CreditNoteLine

       CreditNoteLine                                      Kalem Bilgileri
        Diyagram


        Kardinalite          Zorunlu (1…n)
        Açıklama             Bu elemanda adisyon belgesinde yer alan kalemlere ait bilgiler yer alacaktır.
        Kullanım             Bknz. Ortak Sınıflar: CreditNoteLine
        Örnek                <cac:CreditNoteLine>
                             <cbc:ID>1</cbc:ID>
                             <cbc:CreditedQuantity unitCode="C62">5</cbc:CreditedQuantity>
                             <cbc:LineExtensionAmount
                             currencyID="TRY">1750</cbc:LineExtensionAmount>
                             <cac:TaxTotal>
                              <cbc:TaxAmount currencyID="TRY">140</cbc:TaxAmount>
                              <cac:TaxSubtotal>
                              <cbc:TaxableAmount
                             currencyID="TRY">1750</cbc:TaxableAmount>
                              <cbc:TaxAmount currencyID="TRY">140</cbc:TaxAmount>
                             <cbc:CalculationSequenceNumeric>1</cbc:CalculationSequenceNumeric>
                              <cbc:Percent>8</cbc:Percent>
                              <cac:TaxCategory>
                              <cac:TaxScheme>
                              <cbc:Name>Katma Değer Vergisi</cbc:Name>
                              <cbc:TaxTypeCode>0015</cbc:TaxTypeCode>
                              </cac:TaxScheme>
                              </cac:TaxCategory>
                              </cac:TaxSubtotal>
                             </cac:TaxTotal>
                             <cac:Item>
                              <cbc:Name>İçecek</cbc:Name>
                             </cac:Item>
                             <cac:Price>
                              <cbc:PriceAmount currencyID="TRY">350</cbc:PriceAmount>
                             </cac:Price>
                             </cac:CreditNoteLine>


e-Adisyon Belgesi Teknik Kılavuzu                                                       Mayıs/2023
Versiyon : 1.1                                                                             17 / 18
4. e-Adisyon Standardı
e-Adisyon Uygulamasında kullanılan elektronik belge formatı, üzerinde mali mühür/NES
taşımaya, belge üzerinde doğrulamaya, görüntülemeye, istenen işlenebilir veri formatını
taşımaya ve kâğıt baskı almaya imkân veren genel tanınırlığa sahip bir format olmalıdır.
Adisyon formatı olarak XSD de belirtilen format kullanılmalıdır. Bu veriler XADES-BES standardı
kullanılarak mali mühür/NES ile imzalanmalıdır.


e-Adisyon Belgesi Teknik Kılavuzu                                                  Mayıs/2023
Versiyon : 1.1                                                                        18 / 18
