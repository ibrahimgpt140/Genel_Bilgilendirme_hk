---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/Elektrik_Sarj_Hizmetlerine_Iliskin_Fatura_Teknik_Kilavuzu_V.1.0.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 13
sha256: 6aad8a1f4dd4b10ecdd60fb3d0b8193dfe2ca090fb4442528c700a7eb2860157
boyut_bayt: 671168
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

ELEKTRİK ŞARJ
    HİZMETLERİNE İLİŞKİN
       FATURA TEKNİK
          KILAVUZU


                  Aralık 2023
                   ANKARA
          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
             Yayım
Versiyon                    Eklenen/Silinen/Değişen Bölüm                 Açıklama
              Tarihi
  1.0      28.12.2023                       --              Kılavuzun ilk yayım tarihi


Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                            Aralık/2023
Versiyon : 1.0                                                                          2 / 13
İçindekiler
1.Giriş ............................................................................................................................... 4
2. Fatura Senaryosu ve Fatura Tipleri ................................................................................ 4
   2.1. Şarj Fatura Formatı............................................................................................................. 6
      2.1.1 ProfileID ................................................................................................................................................. 6
      2.1.2 InvoiceTypeCode ................................................................................................................................... 6
      2.1.3 InvoicePeriod ......................................................................................................................................... 6
      2.1.4 AdditionalDocumentReference ............................................................................................................. 7
      2.1.5 AccountingCustomerParty .................................................................................................................... 7
      2.1.6 InvoiceLine ............................................................................................................................................. 9
   2.2. ŞarjAnlık Fatura Formatı ................................................................................................... 10
      2.2.1 ProfileID ............................................................................................................................................... 10
      2.2.2 InvoiceTypeCode ................................................................................................................................. 10
      2.2.3 InvoicePeriod ....................................................................................................................................... 10
      2.2.4 AccountingCustomerParty .................................................................................................................. 11
      2.2.5 InvoiceLine ........................................................................................................................................... 12


Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                                                                                           Aralık/2023
Versiyon : 1.0                                                                                                                                         3 / 13
1.Giriş

Vergi Usul Kanunu Genel Tebliği (Sıra No:509)’nde Değişiklik Yapılmasına Dair 550 Sıra No.lu
Tebliğ ile 2/4/2022 tarihli ve 31797 sayılı Resmî Gazete’de yayımlanan Şarj Hizmeti Yönetmeliği
kapsamında Enerji Piyasası Düzenleme Kurumundan şarj ağı işletmeci lisansı alan mükellefler
ile bu mükellefler tarafından sertifika verilen şarj istasyonu işletmecilerine e-fatura
uygulamasına geçme zorunluluğu getirilmiştir.


551 Sıra No.lu Vergi Usul Kanunu Genel Tebliğinde, vergiye uyum düzeyi ile vergi güvenliğinin
artırılması amacıyla elektrikli araçlara kablolu veya kablosuz elektrik enerjisi aktarımı yapmak
üzere lisans alan şarj ağı işletmecisi tarafından uygulanan şarj hizmetine ilişkin bilgiler ile bu
hizmet karşılığında düzenlenen faturada yer alan bilgilerin elektronik ortamda alınmasına ve
fatura düzenleme süresine ilişkin usul ve esaslar düzenlenmektedir.


Söz konusu düzenlemeler uyarınca şarj ağı işletmecileri tarafından düzenlenecek e-fatura ve
e-arşiv faturalara ilişkin usul ve esaslar bu kılavuzda açıklanmıştır.


Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup Language-
Genişletilebilir İşaretleme Dili) ve adı geçen diğer kavramlar hakkında temel düzeyde bilgi
sahibi olunması gerekmektedir.


Kılavuzda verilen örnekler, şema yapısında yer alan elemanların kullanım şeklini gösterme
amacıyla hazırlanmıştır.


2. Fatura Senaryosu ve Fatura Tipleri
551 Sıra No.lu Vergi Usul Kanunu Genel Tebliğinin “Fatura düzenleme süresi” başlıklı 4.
Maddesinde;


“(1) 213 sayılı Kanunun 231 inci ve mükerrer 257 nci maddelerinin verdiği yetkiye dayanılarak,
elektrikli araçlara sunulan şarj hizmetine ilişkin faturanın teslim anında düzenlenmesi uygun
bulunmuştur.


Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                             Aralık/2023
Versiyon : 1.0                                                                           4 / 13
(2) Bununla birlikte, şarj hizmeti verilecek kişilerle asgari altı aylık sözleşme düzenlenmesi,
verilen her bir şarj hizmetine ilişkin bilgileri içerecek şekilde bir icmal hazırlanması ve bu
icmallerin düzenlenecek faturaya eklenmesi ile bu kapsamda verilen şarj hizmetine ilişkin
bilgilerin anlık olarak Başkanlık ile paylaşılması şartlarının sağlanmasına bağlı olarak, bu
kapsamda verilen şarj hizmetlerine ilişkin olarak yedi günde bir fatura (katma değer vergisi
açısından vergilendirme dönemi aşılmamak şartıyla) düzenlenebilecektir.”
açıklamaları yapılmıştır.


Bu kapsamda;
Elektrikli araçlara sunulan şarj hizmetine ilişkin faturanın teslim anında düzenlenmesi
durumunda;
     e-Fatura uygulamasında Kılavuzun “2.2. ŞarjAnlık Fatura Formatı” başlıklı bölümünde
        kullanım açıklamalarına yer verilen alanlar seçilerek oluşturulacak e-faturanın anlık
        olarak düzenlenmesi gerekmektedir.
     e-Arşiv Fatura uygulamasında Kılavuzun “2.2. ŞarjAnlık Fatura Formatı” başlıklı
        bölümünde kullanım açıklamalarına yer verilen alanlar seçilerek oluşturulacak e-arşiv
        faturanın anlık olarak düzenlenmesi ve e-Arşiv Teknik Kılavuzunda yer alan açıklamalar
        uyarınca anlık olarak Başkanlık sistemlerine e-arşiv raporu olarak raporlanması
        gerekmektedir.
     “SARJANLIK” fatura tipinde plaka bazında fatura düzenlenmesi gerekmektedir.
Elektrikli araçlara sunulan şarj hizmetine ilişkin faturanın yedi günde bir düzenlenmesi
durumunda;
     e-Fatura uygulamasında Kılavuzun “2.1. Şarj Fatura Formatı” başlıklı bölümünde
        kullanım açıklamalarına yer verilen alanlar seçilerek oluşturulacak e-faturanın
        düzenlenmesi gerekmektedir. Bu kapsamda düzenlenecek faturada, Elektrik Şarj
        Hizmetlerine İlişkin Bildirim Teknik Kılavuzunda detaylarına yer verilen bilgilerin GİB
        Teknolojiye anlık olarak bildirilmesinde oluşturulacak “ESURaporID” alanın bulunması
        icmal yerine geçer.
     e-Arşiv Fatura uygulamasında Kılavuzun “2.1. Şarj Fatura Formatı” başlıklı bölümünde
        kullanım açıklamalarına yer verilen alanlar seçilerek oluşturulacak e-arşiv faturanın
        düzenlenmesi ve e-Arşiv Teknik Kılavuzunda yer alan açıklamalar uyarınca Başkanlık
        sistemlerine e-arşiv raporu olarak raporlanması gerekmektedir. Bu kapsamda

Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                          Aralık/2023
Versiyon : 1.0                                                                        5 / 13
         düzenlenecek faturada Elektrik Şarj Hizmetlerine İlişkin Bildirim Teknik Kılavuzunda
         detaylarına yer verilen bilgilerin GİB Teknolojiye anlık olarak bildirilmesinde
         oluşturulacak “ESURaporID” alanının bulunması icmal yerine geçer.
     “SARJ” fatura tipinde plaka bazında fatura düzenlenmesi gerekmektedir.


2.1. Şarj Fatura Formatı

UBL TR 1.2 temel standardında yer alan düzenlemelere ilave olarak, e-Fatura uygulamasında
“ENERJI” senaryosu altında, e-Arşiv Fatura uygulamasında “EARSİVFATURA” senaryosu altında
“SARJ” fatura tipinde yer alacak alanların kullanım açıklamaları aşağıda belirtilmiştir.


2.1.1 ProfileID

 ProfileID                   Senaryo
 Kardinalite                 Zorunlu (1)
 Açıklama                    Kullanılan senaryodur.
 Kullanım                    Bu alana e-Fatura uygulamasında “ENERJI”,                e-Arşiv    Fatura
                             uygulamasında “EARSIVFATURA” yazılacaktır.
 Örnek                       <cbc:ProfileID> ENERJI </cbc: ProfileID>
                             <cbc:ProfileID> EARSIVFATURA </cbc: ProfileID>


2.1.2 InvoiceTypeCode

 InvoiceTypeCode             Fatura Tipi
 Kardinalite                 Zorunlu (1)
 Açıklama                    Kullanılan fatura tipidir.
 Kullanım                    Bu alana “SARJ” girilecektir.
 Örnek                       <cbc:ProfileID> SARJ </cbc: ProfileID>


2.1.3 InvoicePeriod

 InvoicePeriod               Şarj İşleminin Başlama/Bitiş Tarih/Saati
 Kardinalite                 Zorunlu (1)
 Açıklama                    Şarj işleminin başlama / bitiş tarih ve saati yazılır.
 Kullanım                         StartDate: Dönemin başladığı tarih
                                  StartTime: Dönemin başladığı zaman
                                  EndDate: Dönemin bittiği tarih
                                  EndTime: Dönemin bittiği zaman


Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                                       Aralık/2023
Versiyon : 1.0                                                                                     6 / 13
 Örnek                       <cac:InvoicePeriod>
                                       <cbc:StartDate>2023-11-21</cbc:StartDate>
                                       <cbc:StartTime>00:00:00</cbc:StartTime>
                                       <cbc:EndDate>2023-11-27</cbc:EndDate>
                                       <cbc:EndTime>23:59:59</cbc:EndTime>
                             </cac:InvoicePeriod>


2.1.4 AdditionalDocumentReference

AdditionalDocumentReference İlave Doküman
 Kardinalite          Seçimli (0…n)
 Açıklama             Referans verilen ya da eklenen belgelere ilişkin bilgiler girilecektir.
 Kullanım             551 Sıra No.lu Tebliğ düzenlemesi uyarınca yedi günde bir fatura
                            düzenlenen durumlarda her bir şarj hizmetine ilişkin “Elektrik Şarj
                            Hizmetlerine İlişkin Bildirim Teknik Kılavuzunda” detaylarına yer
                            verilen bilgilerin GİB Teknolojiye anlık olarak bildirilmesinde
                            oluşturulacak “ESURaporID” bu alana yazılacaktır.
                            “ESURaporID” nin oluşturulduğu tarih “IssueDate” alanına yazılacaktır.
 Örnek                      <cac:AdditionalDocumentReference>
                                    <cbc:ID schemeID="ESURaporID">B0E502A8-122C-4061-
                            BE02-8133A5788177</cbc:ID>
                                            <cbc:IssueDate>2023-11-21</cbc:IssueDate>
                            </cac:AdditionalDocumentReference>


2.1.5 AccountingCustomerParty

AccountingCustomerParty Alıcı Taraf
 Kardinalite          Zorunlu (1)
 Açıklama             Alıcı tarafın bilgilerini tutan elemandır.
 Kullanım             Düzenlenecek faturalarda Plaka bilgisinin yazılması zorunludur.
                            “PartyIdentification” alanında schemeID “PLAKA” yazılarak plaka bilgisi
                            yazılmalıdır.
                            Düzenlenecek faturalarda Araç Kimlik Numarası bilgisi yazılması
                            durumunda           schemeID         “ARACKIMLIKNO”          yazılarak
                            “PartyIdentification” alanı kullanılmalıdır.
 Örnek                      <cac:AccountingCustomerParty>
                                            <cac:Party>
                                                     <cbc:WebsiteURI/>
                                                     <cac:PartyIdentification>
                                                             <cbc:ID
                            schemeID="VKN">3333333888</cbc:ID>
                                                     </cac:PartyIdentification>
                                                     <cac:PartyIdentification>
                                                             <cbc:ID
                            schemeID="PLAKA">06GIB06</cbc:ID>
                                            </cac:PartyIdentification>
                                                     <cac:PartyIdentification>

Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                                 Aralık/2023
Versiyon : 1.0                                                                               7 / 13
                                                        <cbc:ID
                            schemeID="ARACKIMLIKNO">452325</cbc:ID>
                                                 </cac:PartyIdentification>
                                                 <cac:PartyName>
                                                        <cbc:Name>AAA Anonim
                            A.Ş.</cbc:Name>
                                                 </cac:PartyName>
                                                 <cac:PostalAddress>
                                                        <cbc:Room>12</cbc:Room>
                                                        <cbc:StreetName>Etlik
                            Caddesi</cbc:StreetName>

                                    <cbc:BuildingNumber>12</cbc:BuildingNumber>

                                    <cbc:CitySubdivisionName>Altındağ</cbc:CitySubdivisionNa
                            me>

                                    <cbc:CityName>Ankara</cbc:CityName>

                                    <cbc:PostalZone>06110</cbc:PostalZone>
                                                         <cbc:Region>asa</cbc:Region>
                                                         <cac:Country>

                                    <cbc:Name>Türkiye</cbc:Name>
                                                        </cac:Country>
                                                 </cac:PostalAddress>
                                                 <cac:PartyTaxScheme>
                                                        <cac:TaxScheme>

                                    <cbc:Name>Altındağ</cbc:Name>
                                                         </cac:TaxScheme>
                                                  </cac:PartyTaxScheme>
                                                  <cac:Contact>
                                                         <cbc:Telephone/>
                                                         <cbc:Telefax/>
                                                         <cbc:ElectronicMail/>
                                                  </cac:Contact>
                                           </cac:Party>
                                    </cac:AccountingCustomerParty>


Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                           Aralık/2023
Versiyon : 1.0                                                                         8 / 13
2.1.6 InvoiceLine

InvoiceLine                  Mal/Hizmet Kalemleri
 Kardinalite                 Zorunlu (1)
 Açıklama                    Belgede geçen mal/hizmete ilişkin bilgilerin girildiği elemandır.
 Kullanım                    Şarj işlemlerinde hizmetin “KWH” cinsinden birim miktarı/fiyatı
                             yazılmalıdır.
 Örnek                       <cac:InvoiceLine>
                                              <cbc:ID>1</cbc:ID>
                                              <cbc:InvoicedQuantity
                             unitCode="KWH">150</cbc:InvoicedQuantity>
                                              <cbc:LineExtensionAmount
                             currencyID="TRY">1500</cbc:LineExtensionAmount>
                                              <cac:AllowanceCharge>

                                       <cbc:ChargeIndicator>false</cbc:ChargeIndicator>
                                                       <cbc:AllowanceChargeReason/>

                                     <cbc:MultiplierFactorNumeric>0</cbc:MultiplierFactorNumeric>
                                                      <cbc:Amount
                             currencyID="TRY">0</cbc:Amount>
                                                      <cbc:BaseAmount
                             currencyID="TRY">1500</cbc:BaseAmount>
                                            </cac:AllowanceCharge>
                                            <cac:TaxTotal>
                                                      <cbc:TaxAmount
                             currencyID="TRY">300.00</cbc:TaxAmount>
                                                      <cac:TaxSubtotal>
                                                              <cbc:TaxableAmount
                             currencyID="TRY">1500.00</cbc:TaxableAmount>
                                                              <cbc:TaxAmount
                             currencyID="TRY">300</cbc:TaxAmount>

                                       <cbc:CalculationSequenceNumeric>1</cbc:CalculationSequenceN
                             umeric>
                                                               <cbc:Percent>20</cbc:Percent>
                                                               <cac:TaxCategory>
                                                                       <cac:TaxScheme>

                                       <cbc:Name>KDV</cbc:Name>

                                     <cbc:TaxTypeCode>0015</cbc:TaxTypeCode>
                                                                        </cac:TaxScheme>
                                                                </cac:TaxCategory>
                                                       </cac:TaxSubtotal>
                                              </cac:TaxTotal>
                                              <cac:Item>
                                                       <cbc:Name>AC</cbc:Name>
                                              </cac:Item>
                                              <cac:Price>
                                                       <cbc:PriceAmount
                             currencyID="TRY">10</cbc:PriceAmount>
                                              </cac:Price>
                             </cac:InvoiceLine>


Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                                  Aralık/2023
Versiyon : 1.0                                                                                9 / 13
2.2. ŞarjAnlık Fatura Formatı

UBL TR 1.2 temel standardında yer alan düzenlemelere ilave olarak, e-Fatura uygulamasında
“ENERJI” senaryosu altında, e-Arşiv Fatura uygulamasında “EARSİVFATURA” senaryosu altında
“SARJANLIK” fatura tipinde yer alacak alanların kullanım açıklamaları aşağıda belirtilmiştir.


2.2.1 ProfileID

 ProfileID                   Senaryo
 Kardinalite                 Zorunlu (1)
 Açıklama                    Kullanılan senaryodur.
 Kullanım                    Bu alana e-Fatura uygulamasında “ENERJI”, e-Arşiv         Fatura
                             uygulamasında “EARSIVFATURA” girilecektir.
 Örnek                       <cbc:ProfileID> ENERJI </cbc: ProfileID>
                             <cbc:ProfileID> EARSIVFATURA </cbc: ProfileID>


2.2.2 InvoiceTypeCode

 InvoiceTypeCode             Fatura Tipi
 Kardinalite                 Zorunlu (1)
 Açıklama                    Kullanılan fatura tipidir.
 Kullanım                    Bu alana “SARJANLIK” girilecektir.
 Örnek                       <cbc:ProfileID>SARJANLIK</cbc: ProfileID>


2.2.3 InvoicePeriod

 InvoicePeriod               Şarj İşleminin Başlama/Bitiş Tarih/Saati
 Kardinalite                 Zorunlu (1)
 Açıklama                    Şarj işleminin başlama / bitiş tarih ve saati yazılır.
 Kullanım                    •        StartDate: Dönemin başladığı tarih
                             •        StartTime: Dönemin başladığı zaman
                             •        EndDate: Dönemin bittiği tarih
                             •        EndTime: Dönemin bittiği zaman
 Örnek                       <cac:InvoicePeriod>
                                        <cbc:StartDate>2023-11-21</cbc:StartDate>
                                        <cbc:StartTime>00:00:00</cbc:StartTime>
                                        <cbc:EndDate>2023-11-21</cbc:EndDate>
                                        <cbc:EndTime>00:08:59</cbc:EndTime>
                             </cac:InvoicePeriod>


Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                             Aralık/2023
Versiyon : 1.0                                                                           10 / 13
2.2.4 AccountingCustomerParty

AccountingCustomerParty Alıcı Taraf
 Kardinalite          Zorunlu (1)
 Açıklama             Alıcı tarafın bilgilerini tutan elemandır.
 Kullanım             Düzenlenecek faturalarda Plaka bilgisinin yazılması zorunludur.
                            “PartyIdentification” alanında schemeID “PLAKA” yazılarak plaka bilgisi
                            yazılmalıdır.
                            Düzenlenecek faturalarda Araç Kimlik Numarası bilgisi yazılması
                            durumunda           schemeID         “ARACKIMLIKNO”          yazılarak
                            “PartyIdentification” alanı kullanılmalıdır.
 Örnek                      <cac:AccountingCustomerParty>
                                            <cac:Party>
                                                     <cbc:WebsiteURI/>
                                                     <cac:PartyIdentification>
                                                             <cbc:ID
                            schemeID="VKN">3333333888</cbc:ID>
                                                     </cac:PartyIdentification>
                                                     <cac:PartyIdentification>
                                                             <cbc:ID
                            schemeID="PLAKA">06GIB06</cbc:ID>
                                            </cac:PartyIdentification>
                                                     <cac:PartyIdentification>
                                                             <cbc:ID
                            schemeID="ARACKIMLIKNO">452325</cbc:ID>
                                                     </cac:PartyIdentification>
                                                     <cac:PartyName>
                                                             <cbc:Name>AAA Anonim
                            A.Ş.</cbc:Name>
                                                     </cac:PartyName>
                                                     <cac:PostalAddress>
                                                             <cbc:Room>12</cbc:Room>
                                                             <cbc:StreetName>Etlik
                            Caddesi</cbc:StreetName>

                                    <cbc:BuildingNumber>12</cbc:BuildingNumber>

                                    <cbc:CitySubdivisionName>Altındağ</cbc:CitySubdivisionNa
                            me>

                                    <cbc:CityName>Ankara</cbc:CityName>

                                    <cbc:PostalZone>06110</cbc:PostalZone>
                                                         <cbc:Region>asa</cbc:Region>
                                                         <cac:Country>

                                    <cbc:Name>Türkiye</cbc:Name>
                                                        </cac:Country>
                                                 </cac:PostalAddress>
                                                 <cac:PartyTaxScheme>


Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                                 Aralık/2023
Versiyon : 1.0                                                                               11 / 13
                                                            <cac:TaxScheme>

                                     <cbc:Name>Altındağ</cbc:Name>
                                                          </cac:TaxScheme>
                                                   </cac:PartyTaxScheme>
                                                   <cac:Contact>
                                                          <cbc:Telephone/>
                                                          <cbc:Telefax/>
                                                          <cbc:ElectronicMail/>
                                                   </cac:Contact>
                                            </cac:Party>
                                     </cac:AccountingCustomerParty>


2.2.5 InvoiceLine

InvoiceLine                  Mal/Hizmet Kalemleri
 Kardinalite                 Zorunlu (1)
 Açıklama                    Belgede geçen mal/hizmete ilişkin bilgilerin girildiği elemandır.
 Kullanım                    Şarj ünitesi seri numarası yazılması zorunludur. Bunun için
                             Item/ItemInstance/SerialID alanları kullanılmalıdır.
                             Şarj işleminde hizmetin “KWH” cinsinden birim miktarı/fiyatı
                             yazılmalıdır.
 Örnek                       <cac:InvoiceLine>
                                            <cbc:ID>1</cbc:ID>
                                            <cbc:InvoicedQuantity
                             unitCode="KWH">150</cbc:InvoicedQuantity>
                             <cbc:LineExtensionAmount
                             currencyID="TRY">1500</cbc:LineExtensionAmount>
                                            <cac:AllowanceCharge>

                                     <cbc:ChargeIndicator>false</cbc:ChargeIndicator>
                                                   <cbc:AllowanceChargeReason/>

                                     <cbc:MultiplierFactorNumeric>0</cbc:MultiplierFactorNum
                             eric>
                                                  <cbc:Amount
                             currencyID="TRY">0</cbc:Amount>
                                                  <cbc:BaseAmount
                             currencyID="TRY">1500</cbc:BaseAmount>
                                           </cac:AllowanceCharge>
                                           <cac:TaxTotal>
                                                  <cbc:TaxAmount
                             currencyID="TRY">300.00</cbc:TaxAmount>
                                                  <cac:TaxSubtotal>
                                                          <cbc:TaxableAmount
                             currencyID="TRY">1500.00</cbc:TaxableAmount>
                                                          <cbc:TaxAmount
                             currencyID="TRY">300</cbc:TaxAmount>


Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                               Aralık/2023
Versiyon : 1.0                                                                             12 / 13
                                   <cbc:CalculationSequenceNumeric>1</cbc:CalculationSequ
                             enceNumeric>
                                                         <cbc:Percent>20</cbc:Percent>
                                                         <cac:TaxCategory>
                                                                <cac:TaxScheme>

                                     <cbc:Name>KDV</cbc:Name>

                                    <cbc:TaxTypeCode>0015</cbc:TaxTypeCode>
                                                                   </cac:TaxScheme>
                                                            </cac:TaxCategory>
                                                    </cac:TaxSubtotal>
                                            </cac:TaxTotal>
                                            <cac:Item>
                                                    <cbc:Name>DC</cbc:Name>
                                                    <cac:ItemInstance>
                                                            <cbc:SerialID>45225</cbc:SerialID>
                                                                           </cac:ItemInstance>
                                            </cac:Item>
                                            <cac:Price>
                                                    <cbc:PriceAmount
                             currencyID="TRY">10</cbc:PriceAmount>
                                    </cac:Price>
                                    </cac:InvoiceLine>


Elektrik Şarj Hizmetlerine İlişkin Fatura Teknik Kılavuzu                             Aralık/2023
Versiyon : 1.0                                                                           13 / 13
