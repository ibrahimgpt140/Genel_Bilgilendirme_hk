---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/Taksi_Mali_Cihaz_Fatura_Teknik_Kilavuzu_V.1.0.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/anasayfa.html"
sayfa: 7
sha256: 7ee237ebb0e774070ad14042772ad5832657f8a600dcfa25db4de7efce539121
boyut_bayt: 907303
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

TAKSİ MALİ CİHAZ
         FATURA TEKNİK
           KILAVUZU


                  Kasım 2026
                   ANKARA
          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
             Yayım
Versiyon                   Eklenen/Silinen/Değişen Bölüm                 Açıklama
              Tarihi
  1.0      27.11.2026                     --               Kılavuzun ilk yayım tarihi


Taksi Mali Cihaz Fatura Teknik Kılavuzu                                             Kasım/2026
Versiyon : 1.0                                                                          2/7
İçindekiler
1.Giriş ............................................................................................................................... 4
2. Fatura Elemanları ......................................................................................................... 4
      2.1 ProfileID .................................................................................................................................................... 5
      2.2 InvoiceTypeCode ...................................................................................................................................... 5
      2.3 AccountingCost ......................................................................................................................................... 5
      2.4 AdditionalDocumentReference ................................................................................................................ 5
      2.5 AccountingSupplierParty .......................................................................................................................... 6


Taksi Mali Cihaz Fatura Teknik Kılavuzu                                                                                                             Kasım/2026
Versiyon : 1.0                                                                                                                                          3/7
1.Giriş

591 Sıra No.lu Vergi Usul Kanunu Genel Tebliği ile kayıtlı ekonominin desteklenmesi, belge
düzenine olan uyum ve kartla ödeme imkânlarının artırılması amacıyla taksi ile yolcu
taşımacılığı faaliyetinde bulunan mükelleflere, kullandıkları taksimetrelerle bağlantılı olarak
çalışacak veya taksimetre özelliğine de haiz Taksi Mali Cihaz kullanma mecburiyeti getirilmiştir.


Mezkûr Genel Tebliğde, Bakanlıktan onay almış e-Belge düzenleyebilen Taksi Mali Cihazlar e-
Belge Düzenleyen Taksi Mali Cihaz olarak tanımlanmış olup, ayrıca anılan Genel Tebliğde bu
cihazlardan elektronik belge düzenlenmesi gerektiğine dair düzenlemelere yer verilmiştir.


Söz konusu Genel Tebliğ uyarınca e-Belge düzenleyen Taksi Mali Cihazlar tarafından
düzenlenecek e-Fatura ve e-Arşiv Faturalara ilişkin usul ve esaslar bu Kılavuzda açıklanmıştır.


Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup Language-
Genişletilebilir İşaretleme Dili) ve adı geçen diğer kavramlar hakkında temel düzeyde bilgi
sahibi olunması gerekmektedir.


Kılavuzda verilen örnekler, şema yapısında yer alan elemanların kullanım şeklini gösterme
amacıyla hazırlanmıştır.


2. Fatura Elemanları
e-Belge düzenleyen Taksi Mali Cihaz üzerinden e-Fatura ve e-Arşiv Fatura düzenlenebilecektir.
UBL TR 1.2 temel standardında yer alan düzenlemelere ilave olarak, e-Fatura uygulamasında
“TEMELFATURA” senaryosu altında, e-Arşiv Fatura uygulamasında ise “EARSİVFATURA”
senaryosu altında ilgili fatura tipleri kullanılacaktır. Bu kapsamda oluşturulan faturalarda yer
alacak alanların kullanım açıklamaları aşağıda belirtilmiştir.


Taksi Mali Cihaz Fatura Teknik Kılavuzu                                             Kasım/2026
Versiyon : 1.0                                                                          4/7
2.1 ProfileID
 ProfileID                  Senaryo
 Kardinalite               Zorunlu (1)
 Açıklama                  Kullanılan senaryodur.
 Kullanım                  Bu alana e-Fatura uygulamasında “TEMELFATURA”, e-Arşiv Fatura
                           uygulamasında “EARSIVFATURA” yazılacaktır.
 Örnek                     <cbc:ProfileID>TEMELFATURA</cbc: ProfileID>
                           <cbc:ProfileID>EARSIVFATURA</cbc: ProfileID>


2.2 InvoiceTypeCode
 InvoiceTypeCode            Fatura Tipi
 Kardinalite               Zorunlu (1)
 Açıklama                  Kullanılan fatura tipidir.
 Kullanım                  Bu alana e-Fatura ve e-Arşiv Fatura uygulamasında verilen hizmetin
                           durumuna uygun fatura tipi yazılacaktır.
 Örnek                     <cbc: InvoiceTypeCode>SATIS</cbc: InvoiceTypeCode>
                           <cbc: InvoiceTypeCode>ISTISNA</cbc: InvoiceTypeCode>


2.3 AccountingCost
AccountingCost              Hesap Kodu
 Kardinalite               Seçimli (0..1)
 Açıklama                  Bakanlık tarafından onaylanan Taksi Mali Cihazlar üzerinden
                           düzenlenecek faturalarda bu elemana “TMC” yazılacaktır.
 Kullanım                  “TMC” yazılacaktır.
 Örnek                     <cbc:AccountingCost>TMC</cbc:AccountingCost>


2.4 AdditionalDocumentReference
AdditionalDocumentReference İlave Doküman
 Kardinalite                      Seçimli (0…n)
 Açıklama                         Referans verilen ya da eklenen belgelere/bilgilere ilişkin
                                  bilgiler girilecektir.
 Kullanım                         TMC üzerinden düzenlenen faturalarda bu elemana yolculuk
                                  süresi ve yolculuk mesafesi yazılacaktır. Bu alan aşağıdaki
                                  kullanımlar için çoklanacaktır.
                                        Yolculuk mesafesi bilgisinin yazılması için schemaID
                                            “YOLCULUKMESAFESI” yazılarak “km” olarak yolculuk
                                            mesafesi yazılmalıdır.
                                        Yolculuk süresi bilgisinin yazılması için schemaID
                                            “YOLCULUKSURESI” yazılarak “saat:dakika:saniye”
                                            olarak yolculuk süresi yazılmalıdır.
                                  “IssueDate” alanlarına hizmetin tamamlandığı tarih yazılacaktır.


Taksi Mali Cihaz Fatura Teknik Kılavuzu                                                 Kasım/2026
Versiyon : 1.0                                                                              5/7
 Örnek                            <cac:AdditionalDocumentReference>
                                         <cbc:ID
                                  schemeID="YOLCULUKMESAFESI">35,4</cbc:ID>
                                                 <cbc:IssueDate>2027-01-05</cbc:IssueDate>
                                  </cac:AdditionalDocumentReference>

                                  <cac:AdditionalDocumentReference>
                                         <cbc:ID
                                  schemeID="YOLCULUKSURESI">00:25:35</cbc:ID>
                                                 <cbc:IssueDate>2027-01-05</cbc:IssueDate>
                                  </cac:AdditionalDocumentReference>


2.5 AccountingSupplierParty
AccountingSupplierParty        Satıcı Taraf
Kardinalite                    Zorunlu (1)
Açıklama                       Satıcı tarafın bilgilerini tutan elemandır.
Kullanım                       Düzenlenecek faturalarda bu elemana;
                                    Plaka bilgisinin ve Taksi Mali Cihaz seri numarasının
                                        yazılması zorunludur.
                                    “PartyIdentification” alanında schemeID “PLAKA” yazılarak
                                        plaka bilgisi yazılmalıdır.
                                    “PartyIdentification” alanında schemeID “TMCSERINO”
                                        yazılarak taksi mali cihazın seri numarası yazılmalıdır.

 Örnek                         <cac:AccountingSupplierParty>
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
                               schemeID="TMCSERINO">T1A 987654321</cbc:ID>
                                                     </cac:PartyIdentification>
                                                     <cac:PartyName>
                                                            <cbc:Name>AAA Anonim
                               A.Ş.</cbc:Name>
                                                     </cac:PartyName>
                                                     <cac:PostalAddress>
                                                            <cbc:Room>12</cbc:Room>
                                                            <cbc:StreetName>Etlik
                               Caddesi</cbc:StreetName>


Taksi Mali Cihaz Fatura Teknik Kılavuzu                                               Kasım/2026
Versiyon : 1.0                                                                            6/7
                                       <cbc:BuildingNumber>12</cbc:BuildingNumber>

                                       <cbc:CitySubdivisionName>Altındağ</cbc:CitySubdivision
                               Name>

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
                                       </cac:AccountingSupplierParty>


Taksi Mali Cihaz Fatura Teknik Kılavuzu                                              Kasım/2026
Versiyon : 1.0                                                                           7/7
