---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/IDIS_Kapsaminda_Yapilan_Teslimlere_Iliskin_Fatura_ve_Irsaliye_Teknik_Kilavuzu_V.1.0.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 10
sha256: b6b871caf9f6d6afde2e354e6426306e3407d52ff209b4f103b010f1a995e061
boyut_bayt: 937240
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

İDİS KAPSAMINDA
     YAPILAN TESLİMLERE
      İLİŞKİN FATURA VE
        İRSALİYE TEKNİK
           KILAVUZU


                  Aralık 2025
                   ANKARA
          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
             Yayım
Versiyon                    Eklenen/Silinen/Değişen Bölüm                       Açıklama
              Tarihi
  1.0      02.12.2025                      --                    Kılavuzun ilk yayım tarihi


İDİS Kapsamında Yapılan Teslimlere İlişkin Fatura ve İrsaliye Teknik Kılavuzu              Aralık/2025
Versiyon : 1.0                                                                                 2 / 10
İçindekiler
1.Giriş ............................................................................................................................... 4
2. Fatura Senaryosu .......................................................................................................... 5
   2.1.Fatura Formatı .................................................................................................................... 5
      2.1.1 ProfileID ................................................................................................................................................. 5
      2.1.2 AccountingSupplierParty ....................................................................................................................... 5
      2.1.3 InvoiceLine ............................................................................................................................................. 7

3. İrsaliye Senaryosu ......................................................................................................... 8
   3.1.İrsaliye Formatı ................................................................................................................... 8
      3.1.1 ProfileID ................................................................................................................................................. 8
      3.1.2 DespatchSupplierParty .......................................................................................................................... 8
      3.1.3 DespatchLine ....................................................................................................................................... 10


İDİS Kapsamında Yapılan Teslimlere İlişkin Fatura ve İrsaliye Teknik Kılavuzu                                                                       Aralık/2025
Versiyon : 1.0                                                                                                                                          3 / 10
1.Giriş
213 sayılı Vergi Usul Kanununun mükerrer 242 nci maddesinin ikinci fıkrasında, Hazine ve
Maliye Bakanlığının, elektronik defter, belge ve kayıtların oluşturulması, kaydedilmesi,
iletilmesi, muhafazası ve ibrazı ile defter ve belgelerin elektronik ortamda tutulması,
düzenlenmesi ve ibraz edilmesi uygulamasına ilişkin usul ve esasları belirlemeye yetkili olduğu;
bu Kanun ve diğer vergi kanunlarında defter, kayıt ve belgelere ilişkin olarak yer alan
hükümlerin elektronik defter, kayıt ve belgeler için de geçerli olduğu; Hazine ve Maliye
Bakanlığının, elektronik defter, belge ve kayıtlar için diğer defter, belge ve kayıtlara ilişkin usul
ve esaslardan farklı usul ve esaslar belirlemeye yetkili olduğu, hüküm altına alınmıştır.


Anılan Kanunun mükerrer 257 nci maddesinin birinci fıkrasının (3) numaralı bendinde Hazine
ve Maliye Bakanlığının, tutulması ve düzenlenmesi zorunlu defter, kayıt ve belgelerin mikro
film, mikro fiş veya elektronik bilgi ve kayıt araçlarıyla yapılması, bu kayıt ortamlarında
saklanması veya ibraz edilmesi hususunda izin vermeye veya zorunluluk getirmeye yetkili
olduğu hükme bağlanmıştır.


Söz konusu yetkilere dayanılarak hazırlanan ve elektronik belge (e-Belge) uygulamalarına
ilişkin düzenlemeleri ihtiva eden 509 Sıra No.lu Vergi Usul Kanunu Genel Tebliğinin ilgili
bölümlerinde, düzenlenecek e-Belgede yer alması gereken asgari bilgiler belirtilmiş ve Gelir
İdaresi Başkanlığı tarafından, e-Belgelerde bulunmasına ihtiyaç duyulan ilave bilgilerin
ebelge.gib.gov.tr    adresinde      duyurulmak      suretiyle    mükelleflerden       istenebileceği
düzenlenmiştir.


Söz konusu düzenlemeler uyarınca e-Fatura ve e-İrsaliye uygulamalarına dâhil olan mükellefler
tarafından, Darphane ve Damga Matbaası Genel Müdürlüğü’ne İnşaat Demiri İzleme Sistemi
(IDIS) üzerinden bildirimi yapılan ürünler için düzenlenecek e-Fatura ve e-İrsaliyelerde
kullanılması gereken alanlar bu kılavuzda açıklanmıştır.


Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup Language-
Genişletilebilir İşaretleme Dili) ve adı geçen diğer kavramlar hakkında temel düzeyde bilgi
sahibi olunması gerekmektedir. Kılavuzda verilen örnekler, şema yapısında yer alan
elemanların kullanım şeklini gösterme amacıyla hazırlanmıştır.


İDİS Kapsamında Yapılan Teslimlere İlişkin Fatura ve İrsaliye Teknik Kılavuzu           Aralık/2025
Versiyon : 1.0                                                                              4 / 10
2. Fatura Senaryosu
e-Fatura uygulamasına dahil olan mükellefler tarafından İnşaat Demiri İzleme Sistemi
kapsamında yapılan teslimler için düzenlenecek e-Faturalarda “IDIS” fatura senaryosunu
kullanılacaktır.
e-Fatura uygulamasında “IDIS” fatura senaryosu altında “SATIS”, “ISTISNA” “TEVKIFAT”,
“TEVKIFATIADE”, “IADE” ve “IHRACKAYITLI” fatura tiplerinden biri seçilerek elektronik fatura
düzenlenebilecektir.
Söz konusu mükelleflerin;
     İhracat          işlemleri       için      düzenleyecekleri         faturalar       açısından
        https://ebelge.gib.gov.tr/anasayfa.html sitesinde yayınlanan “e-Fatura Uygulaması
        Gümrük İşlemleri Kılavuzu”nda belirtilen açıklamaları
dikkate alması gerekmektedir.


2.1.Fatura Formatı

UBL TR 1.2 temel standardında yer alan düzenlemelere ilave olarak, e-Fatura uygulamasında
“IDIS” fatura senaryosunda yer alacak alanların kullanım açıklamaları aşağıda belirtilmiştir.

2.1.1 ProfileID
 ProfileID                    Senaryo
 Kardinalite                  Zorunlu (1)
 Açıklama                     Kullanılan fatura senaryosudur.
 Kullanım                     Bu alana “IDIS” girilecektir.
 Örnek                        <cbc:ProfileID>IDIS</cbc:ProfileID>


2.1.2 AccountingSupplierParty
 AccountingSupplierParty Satıcı
 Kardinalite             Zorunlu (1)
 Açıklama                Bu elemanda faturayı düzenleyen tarafın bilgileri yer alacaktır.

                              Düzenlenecek faturalarda İnşaat Demiri İzleme Sistemi’ne (IDIS) yapılan
                              bildirim sonucunda üretilen Sevkiyat Numarasının yazılması zorunludur.

                              “PartyIdentification” alanında schemeID “SEVKIYATNO” yazılarak
                              sevkiyat numarası yazılmalıdır.

                              İnşaat Demiri İzleme Sistemi’ne (IDIS) yapılan bildirim sonucunda
                              üretilen Sevkiyat Numarası; ilk 2 karakter “SE”, sonra “-“ sonraki 7
                              karakter rakam olmak üzere toplam 10 karakter alfanumerik olmak
                              üzere üretilmektedir.


İDİS Kapsamında Yapılan Teslimlere İlişkin Fatura ve İrsaliye Teknik Kılavuzu           Aralık/2025
Versiyon : 1.0                                                                              5 / 10
 Kullanım                     Bknz. Ortak Sınıflar: SupplierParty
 Örnek                        <cac:AccountingSupplierParty>
                              <cac:Party>
                              <cbc:WebsiteURI>http://www.bbb.com.tr/</cbc:WebsiteURI>
                              <cac:PartyIdentification>
                              <cbc:ID
                              schemeID="VKN">9205121120</cbc:ID>
                              </cac:PartyIdentification>
                              <cac:PartyIdentification>
                              <cbc:ID schemeID="SEVKIYATNO">SE-1345840</cbc:ID>
                              </cac:PartyIdentification>
                              <cac:PartyName>
                              <cbc:Name>BBB Limited
                              Şirketi</cbc:Name>
                              </cac:PartyName>
                              <cac:PostalAddress>
                              <cbc:ID>1234567890</cbc:ID>
                              <cbc:StreetName>Ihlamur Mahallesi
                              Selvi Caddesi Sedir Sokak</cbc:StreetName>
                              <cbc:BuildingNumber>75/A</cbc:BuildingNumber>
                              <cbc:CitySubdivisionName>Kızılay</cbc:CitySubdivisionName>
                              <cbc:CityName>Ankara</cbc:CityName>
                              <cbc:PostalZone>06100</cbc:PostalZone>
                              <cac:Country>
                              <cbc:Name>Türkiye</cbc:Name>
                              </cac:Country>
                              </cac:PostalAddress>
                              <cac:PartyTaxScheme>
                              <cac:TaxScheme>
                              <cbc:Name>Çankaya</cbc:Name>
                              </cac:TaxScheme>
                              </cac:PartyTaxScheme>
                              <cac:Contact>
                              <cbc:Telephone>(312) 621
                              1111</cbc:Telephone>
                              <cbc:Telefax>(312) 621
                              1010</cbc:Telefax>
                              <cbc:ElectronicMail>bb@bbb.com.tr</cbc:ElectronicMail>
                              </cac:Contact>
                              </cac:Party>
                              </cac:AccountingSupplierParty>


İDİS Kapsamında Yapılan Teslimlere İlişkin Fatura ve İrsaliye Teknik Kılavuzu      Aralık/2025
Versiyon : 1.0                                                                         6 / 10
2.1.3 InvoiceLine
InvoiceLine                  Mal/Hizmet Kalemleri
 Kardinalite                Zorunlu (1…n)
 Açıklama                   Belgede geçen mal/hizmete ilişkin bilgilerin girildiği elemandır.
 Kullanım                   Düzenlenecek faturalarda İnşaat Demiri İzleme Sistemi (IDIS) kapsamında
                            üretilen Etiket Numarasının yazılması zorunludur.

                            “InvoiceLine” alanı altında “Item/ AdditionalItemIdentification/ID
                            alanındaki schemeID alanına “ETIKETNO” yazılmalıdır.

                            İnşaat Demiri İzleme Sistemi (IDIS) kapsamında üretilen Etiket Numarası;
                            İlk 2 harf, sonraki 7 karakter rakam olmak üzere toplam 9 karakter
                            alfanumerik olmak üzere üretilmektedir.
 Örnek                      <cac:InvoiceLine>
                                 <cbc:ID>1</cbc:ID>
                                 <cbc:InvoicedQuantity unitCode="C62">1</cbc:InvoicedQuantity>
                                 <cbc:LineExtensionAmount
                            currencyID="TRY">27000</cbc:LineExtensionAmount>
                                 <cac:TaxTotal>
                                   <cbc:TaxAmount currencyID="TRY">5400</cbc:TaxAmount>
                                   <cac:TaxSubtotal>
                                      <cbc:TaxableAmount
                            currencyID="TRY">27000</cbc:TaxableAmount>
                                      <cbc:TaxAmount currencyID="TRY">5400</cbc:TaxAmount>
                                      <cbc:Percent>20.00</cbc:Percent>
                                      <cac:TaxCategory>
                                        <cac:TaxScheme>
                                          <cbc:Name>GERÇEK USULDE KATMA DEĞER
                            VERGİSİ</cbc:Name>
                                          <cbc:TaxTypeCode>0015</cbc:TaxTypeCode>
                                        </cac:TaxScheme>
                                      </cac:TaxCategory>
                                   </cac:TaxSubtotal>
                                 </cac:TaxTotal>
                                 <cac:Item>
                                   <cbc:Name>10 mm İnşaat Demiri</cbc:Name>
                                   <cac:AdditionalItemIdentification>
                                      <cbc:ID schemeID="ETIKETNO">CV0152457</cbc:ID>
                                   </cac:AdditionalItemIdentification>
                                 </cac:Item>
                                 <cac:Price>
                                   <cbc:PriceAmount currencyID="TRY">27000</cbc:PriceAmount>
                                 </cac:Price>
                               </cac:InvoiceLine>


İDİS Kapsamında Yapılan Teslimlere İlişkin Fatura ve İrsaliye Teknik Kılavuzu          Aralık/2025
Versiyon : 1.0                                                                             7 / 10
3. İrsaliye Senaryosu
e-İrsaliye uygulamasına dahil olan mükellefler tarafından inşaat demiri izleme sistemi
kapsamında yapılan teslimler için düzenlenecek e-İrsaliyelerde “IDISIRSALIYE” senaryosunu
kullanılacaktır.


3.1.İrsaliye Formatı

UBL TR 1.2 temel standardında yer alan düzenlemelere ilave olarak, e-İrsaliye uygulamasında
“IDISIRSALIYE” senaryosunda yer alacak alanların kullanım açıklamaları aşağıda belirtilmiştir.


3.1.1 ProfileID
 ProfileID                    Senaryo
 Kardinalite                  Zorunlu (1)
 Açıklama                     Kullanılan irsaliye senaryosudur.
 Kullanım                     Bu alana “IDISIRSALIYE” girilecektir.
 Örnek                        <cbc:ProfileID>IDISIRSALIYE</cbc:ProfileID>


3.1.2 DespatchSupplierParty
 DespatchSupplierParty         Sevk İrsaliyesindeki Malların Sevkiyatını Sağlayan Taraf
 Kardinalite                  Zorunlu (1)
 Açıklama                     Bu elemanda irsaliyeyi düzenleyen tarafın bilgileri yer alacaktır.

                              Düzenlenecek faturalarda İnşaat Demiri İzleme Sistemi’ne (IDIS) yapılan
                              bildirim sonucunda üretilen Sevkiyat Numarasının yazılması zorunludur.

                              “PartyIdentification” alanında schemeID “SEVKIYATNO” yazılarak
                              sevkiyat numarası yazılmalıdır.

                              İnşaat Demiri İzleme Sistemi’ne (IDIS) yapılan bildirim sonucunda
                              üretilen Sevkiyat Numarası; ilk 2 karakter “SE”, sonra “-“ sonraki 7
                              karakter rakam olmak üzere toplam 10 karakter alfanumerik olmak
                              üzere üretilmektedir.
 Kullanım                      Bknz. Ortak Sınıflar: SupplierParty
 Örnek                         <cac:DespatchSupplierParty>
                                              <cac:Party>
                                                       <cbc:WebsiteURI/>
                                                       <cac:PartyIdentification>
                                                               <cbc:ID
                               schemeID="VKN">3333333888</cbc:ID>
                                                       </cac:PartyIdentification>
                                                       <cac:PartyIdentification>
                                                               <cbc:ID schemeID="SEVKIYATNO">SE-
                               1345840</cbc:ID>


İDİS Kapsamında Yapılan Teslimlere İlişkin Fatura ve İrsaliye Teknik Kılavuzu              Aralık/2025
Versiyon : 1.0                                                                                 8 / 10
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
                                      </cac:DespatchSupplierParty>


İDİS Kapsamında Yapılan Teslimlere İlişkin Fatura ve İrsaliye Teknik Kılavuzu       Aralık/2025
Versiyon : 1.0                                                                          9 / 10
3.1.3 DespatchLine
DespatchLine                 Mal/Hizmet Kalemleri
 Kardinalite                Zorunlu (1…n)
 Açıklama                   Belgede geçen mal/hizmete ilişkin bilgilerin girildiği elemandır.
 Kullanım                   Düzenlenecek irsaliyelerde İnşaat Demiri İzleme Sistemi (IDIS)
                            kapsamında üretilen Etiket Numarasının yazılması zorunludur.

                            “DespatchLine” alanı altında “Item/ AdditionalItemIdentification/ID
                            alanındaki schemeID alanına “ETIKETNO” yazılmalıdır.

                            İnşaat Demiri İzleme Sistemi (IDIS) kapsamında üretilen Etiket Numarası;
                            İlk 2 harf, sonraki 7 karakter rakam olmak üzere toplam 9 karakter
                            alfanumerik olmak üzere üretilmektedir.
 Örnek                      <cac:DespatchLine>
                                 <cbc:ID>1</cbc:ID>
                                 <cbc:InvoicedQuantity unitCode="C62">1</cbc:InvoicedQuantity>
                                 <cbc:LineExtensionAmount
                            currencyID="TRY">27000</cbc:LineExtensionAmount>
                                 <cac:TaxTotal>
                                   <cbc:TaxAmount currencyID="TRY">5400</cbc:TaxAmount>
                                   <cac:TaxSubtotal>
                                     <cbc:TaxableAmount
                            currencyID="TRY">27000</cbc:TaxableAmount>
                                     <cbc:TaxAmount currencyID="TRY">5400</cbc:TaxAmount>
                                     <cbc:Percent>20.00</cbc:Percent>
                                     <cac:TaxCategory>
                                        <cac:TaxScheme>
                                          <cbc:Name>GERÇEK USULDE KATMA DEĞER
                            VERGİSİ</cbc:Name>
                                          <cbc:TaxTypeCode>0015</cbc:TaxTypeCode>
                                        </cac:TaxScheme>
                                     </cac:TaxCategory>
                                   </cac:TaxSubtotal>
                                 </cac:TaxTotal>
                                 <cac:Item>
                                   <cbc:Name>10 mm İnşaat Demiri</cbc:Name>
                                   <cac:AdditionalItemIdentification>
                                     <cbc:ID schemeID="ETIKETNO">CV0152457</cbc:ID>
                                   </cac:AdditionalItemIdentification>
                                 </cac:Item>
                                 <cac:Price>
                                   <cbc:PriceAmount currencyID="TRY">27000</cbc:PriceAmount>
                                 </cac:Price>
                               </cac:DespatchLine>


İDİS Kapsamında Yapılan Teslimlere İlişkin Fatura ve İrsaliye Teknik Kılavuzu          Aralık/2025
Versiyon : 1.0                                                                             10 / 10
