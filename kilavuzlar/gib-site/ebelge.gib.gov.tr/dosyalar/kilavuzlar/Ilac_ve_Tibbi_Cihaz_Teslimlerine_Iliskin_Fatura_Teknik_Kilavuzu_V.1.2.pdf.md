---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/Ilac_ve_Tibbi_Cihaz_Teslimlerine_Iliskin_Fatura_Teknik_Kilavuzu_V.1.2.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 9
sha256: f428b64e86ed01b4e094dcfb6bdf00110271329402cf3604e583ddfdadb02dea
boyut_bayt: 913193
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

İLAÇ VE TIBBİ CİHAZ
    TESLİMLERİNE İLİŞKİN
       FATURA TEKNİK
          KILAVUZU


                 Haziran 2025
                   ANKARA
          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
             Yayım
Versiyon                     Eklenen/Silinen/Değişen Bölüm                       Açıklama
              Tarihi
  1.0      06.01.2025                        --                   Kılavuzun ilk yayım tarihi
                            “2.Fatura Tipi” başlıklı bölüm “2.    İlgili başlık ve açıklamalarında fatura
  1.1      23.01.2025            Fatura Senaryosu” olarak         tipi ifadesi fatura senaryosu olarak
                                      değiştirilmiştir.           güncellenmiştir.
                           “2.1. Fatura Formatı” başlıklı bölüm   Fatura tipi ifadesi fatura senaryosu
  1.1      23.01.2025
                              açıklamaları güncellenmiştir.       olarak güncellenmiştir.
                            “2.1.1. İnvoiceTypeCode” başlıklı
                                                                  İlgili başlık, kullanım açıklaması ve
  1.1      23.01.2025        bölüm “2.1.1. ProfileID” olarak
                                                                  örneği güncellenmiştir.
                                      değiştirilmiştir.
                                                                  İlgili   bölüme  takip   sistemi
                                                                  kapsamında olmayan ürün ya da
                              “2. Fatura Senaryosu” başlıklı
  1.2      30.06.2025                                             hizmetlerin de aynı faturada
                              bölüme açıklama eklenmiştir.
                                                                  gösterilmesine yönelik açıklama
                                                                  eklenmiştir.
                          “2.1.2. InvoiceLine” başlıklı bölümde
                                                                  İlgili başlık, kullanım açıklaması ve
  1.2      30.06.2025      “schemeID” için “DIGER” seçeneği
                                                                  örneği güncellenmiştir.
                                       eklenmiştir


İlaç ve Tıbbi Cihaz Teslimlerine İlişkin Fatura Teknik Kılavuzu                           Haziran/2025
Versiyon : 1.2                                                                                 2/9
İçindekiler
1.Giriş ............................................................................................................................... 4
2. Fatura Senaryosu .......................................................................................................... 5
   2.1.Fatura Formatı .................................................................................................................... 5
      2.1.1 ProfileID ................................................................................................................................................. 5
      2.1.2 InvoiceLine ............................................................................................................................................. 6


İlaç ve Tıbbi Cihaz Teslimlerine İlişkin Fatura Teknik Kılavuzu                                                                                  Haziran/2025
Versiyon : 1.2                                                                                                                                        3/9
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
ebelge.gib.gov.tr     adresinde      duyurulmak       suretiyle   mükelleflerden      istenebileceği
düzenlenmiştir.


Söz konusu düzenlemeler uyarınca e-fatura uygulamasına dâhil olan ve ilaç ve tıbbi cihaz
ticareti gerçekleştiren mükellefler tarafından, Türkiye İlaç ve Tıbbi Cihaz Kurumu’na İlaç Takip
Sistemi (İTS) ve Ürün Takip Sistemi (ÜTS) üzerinden bildirimi yapılan ürünler için düzenlenecek
e-Faturalarda kullanılması gereken alanlar bu kılavuzda açıklanmıştır.
Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup Language-
Genişletilebilir İşaretleme Dili) ve adı geçen diğer kavramlar hakkında temel düzeyde bilgi
sahibi olunması gerekmektedir.
Kılavuzda verilen örnekler, şema yapısında yer alan elemanların kullanım şeklini gösterme
amacıyla hazırlanmıştır.


İlaç ve Tıbbi Cihaz Teslimlerine İlişkin Fatura Teknik Kılavuzu                        Haziran/2025
Versiyon : 1.2                                                                              4/9
2. Fatura Senaryosu
e-Fatura uygulamasına dahil olan ve ilaç ve tıbbi cihaz ticareti gerçekleştiren mükellefler bu
kapsamda          düzenleyecekleri    e-Faturalarda    “ILAC_TIBBICIHAZ”     fatura     senaryosunu
kullanacaktır.
e-Fatura uygulamasında “ILAC_TIBBICIHAZ” fatura senaryosu altında “SATIS”, “ISTISNA”
“TEVKIFAT”, “TEVKIFATIADE”, “IADE” ve “IHRACKAYITLI” fatura tiplerinden biri seçilerek
elektronik fatura düzenlenebilecektir.
Söz konusu mükelleflerin;
      Sosyal          Güvenlik      Kurumu’na        düzenleyecekleri      faturalar      açısından
         https://ebelge.gib.gov.tr/anasayfa.html sitesinde yayınlanan “SGK e-Fatura Teknik
         Doküman”ında belirtilen açıklamaları,
      İhracat           işlemleri      için       düzenleyecekleri        faturalar       açısından
         https://ebelge.gib.gov.tr/anasayfa.html sitesinde yayınlanan “e-Fatura Uygulaması
         Gümrük İşlemleri Kılavuzu”nda belirtilen açıklamaları
dikkate alması gerekmektedir.


Mükellefler, İlaç Takip Sistemi (İTS) ve Ürün Takip Sistemi (ÜTS) üzerinden bildirimi yapılan
ürünler dışında ürün ya da hizmetleri de aynı faturada gösterbileceklerdir.


2.1.Fatura Formatı

UBL TR 1.2 temel standardında yer alan düzenlemelere ilave olarak, e-Fatura uygulamasında
“ILAC_TIBBICIHAZ” fatura senaryosunda yer alacak alanların kullanım açıklamaları aşağıda
belirtilmiştir.

2.1.1 ProfileID
 ProfileID                        Fatura Senaryosu
 Kardinalite                   Zorunlu (1)
 Açıklama                      Kullanılan fatura senaryosudur.
 Kullanım                      Bu alana “ILAC_TIBBICIHAZ” girilecektir.
 Örnek                         <cbc:ProfileID>ILAC_TIBBICIHAZ</cbc:ProfileID>


İlaç ve Tıbbi Cihaz Teslimlerine İlişkin Fatura Teknik Kılavuzu                         Haziran/2025
Versiyon : 1.2                                                                               5/9
2.1.2 InvoiceLine

InvoiceLine                  Mal/Hizmet Kalemleri
 Kardinalite                 Zorunlu (1)
 Açıklama                    Belgede geçen mal/hizmete ilişkin bilgilerin girildiği elemandır.
 Kullanım                    İlaç ve tıbbi cihaz satışında “InvoiceLine” alanı altında “Item/
                             AdditionalItemIdentification alanına aşağıda yer alan bilgiler yazılmalıdır.
                             İlaç satışında;
                             İlaçlarda bulunan GTIN (Küresel Ticari Ürün Numarası), Parti Numarası –
                             (Batch Number), Sıra Numarası – SN (Serial Number), Son Kullanma Tarihi
                             – (Expiration Date) bilgileri yazılmalıdır.

                             AdditionalItemIdentification/ID altındaki schemeID alanına “ILAC”
                             yazılmalıdır.
                             Tıbbi cihaz satışında;
                             Tıbbi cihazlarda bulunan UNO (Ürün Numarası), LNO (Lot/Batch
                             Numarası), SNO (Seri/Sıra Numarası), URT (Üretim Tarihi) bilgileri
                             yazılmalıdır. Sadece parti bilgisi bulunan tıbbi cihazlar için ise SNO bilgisi
                             girilmeyecektir.

                             AdditionalItemIdentification/ID altındaki schemeID alanına “TIBBICIHAZ”
                             yazılmalıdır.

                             İlaç Takip Sistemi (İTS) ve Ürün Takip Sistemi (ÜTS) üzerinden bildirimi
                             yapılan ürünler dışında ürün ya da hizmelerin aynı faturaya eklenmesi
                             durumunda;

                             AdditionalItemIdentification/ID altındaki “schemeID” alanına “DIGER”
                             yazılarak “ID” alanına 1111111111 yazılması gerekmektedir.


 Örnek                       İLAÇ SATIŞI İÇİN ÖRNEK:

                             <cac:InvoiceLine>
                                 <cbc:ID>1</cbc:ID>
                                 <cbc:InvoicedQuantity unitCode="C62">2</cbc:InvoicedQuantity>
                                 <cbc:LineExtensionAmount
                             currencyID="TRY">19.20</cbc:LineExtensionAmount>
                                 <cac:TaxTotal>
                                    <cbc:TaxAmount currencyID="TRY">1.92</cbc:TaxAmount>
                                    <cac:TaxSubtotal>
                                      <cbc:TaxableAmount
                             currencyID="TRY">19.20</cbc:TaxableAmount>
                                      <cbc:TaxAmount currencyID="TRY">1.92</cbc:TaxAmount>
                                      <cbc:Percent>10.00</cbc:Percent>
                                      <cac:TaxCategory>
                                        <cac:TaxScheme>
                                          <cbc:Name>GERÇEK USULDE KATMA DEĞER
                             VERGİSİ</cbc:Name>
                                          <cbc:TaxTypeCode>0015</cbc:TaxTypeCode>
                                        </cac:TaxScheme>


İlaç ve Tıbbi Cihaz Teslimlerine İlişkin Fatura Teknik Kılavuzu                             Haziran/2025
Versiyon : 1.2                                                                                   6/9
                                      </cac:TaxCategory>
                                   </cac:TaxSubtotal>
                                 </cac:TaxTotal>
                                 <cac:Item>
                                   <cbc:Name>LAFLEKS IZOTONIK SODYUM KLORUR SOLUSYONU 100
                             ML (SETLI)</cbc:Name>
                                   <cac:AdditionalItemIdentification>
                                      <cbc:ID
                             schemeID="ILAC">(GTIN)8680222690047(BN)0714450(SN)9546433(XD)21
                             0909</cbc:ID>
                                   </cac:AdditionalItemIdentification>
                                   <cac:AdditionalItemIdentification>
                                      <cbc:ID
                             schemeID="ILAC">(GTIN)8680222690047(BN)1663475(SN)2567355(XD)21
                             1112</cbc:ID>
                                   </cac:AdditionalItemIdentification>
                                 </cac:Item>
                                 <cac:Price>
                                   <cbc:PriceAmount currencyID="TRY">9.60</cbc:PriceAmount>
                                 </cac:Price>
                               </cac:InvoiceLine>

                             TIBBİ CİHAZ SATIŞI İÇİN ÖRNEK:

                             <cac:InvoiceLine>
                                 <cbc:ID>1</cbc:ID>
                                 <cbc:InvoicedQuantity unitCode="C62">2</cbc:InvoicedQuantity>
                                 <cbc:LineExtensionAmount
                             currencyID="TRY">190.000</cbc:LineExtensionAmount>
                                 <cac:TaxTotal>
                                    <cbc:TaxAmount currencyID="TRY">19.000</cbc:TaxAmount>
                                    <cac:TaxSubtotal>
                                      <cbc:TaxableAmount
                             currencyID="TRY">190.000</cbc:TaxableAmount>
                                      <cbc:TaxAmount currencyID="TRY">19.000</cbc:TaxAmount>
                                      <cbc:Percent>10.00</cbc:Percent>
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
                                    <cbc:Name>MR CİHAZI</cbc:Name>
                                    <cac:AdditionalItemIdentification>
                                      <cbc:ID
                             schemeID="TIBBICIHAZ">(UNO)86930123456789(LNO)X9812354(SNO)883
                             4347323(URT)180225</cbc:ID>
                                    </cac:AdditionalItemIdentification>
                                    <cac:AdditionalItemIdentification>
                                      <cbc:ID

İlaç ve Tıbbi Cihaz Teslimlerine İlişkin Fatura Teknik Kılavuzu                   Haziran/2025
Versiyon : 1.2                                                                         7/9
                             schemeID="TIBBICIHAZ">(UNO)86930123456789(LNO)X9812354(URT)180
                             225</cbc:ID>
                                   </cac:AdditionalItemIdentification>
                                 </cac:Item>
                                 <cac:Price>
                                   <cbc:PriceAmount currencyID="TRY">95.000</cbc:PriceAmount>
                                 </cac:Price>
                               </cac:InvoiceLine>

                             İLAÇ VEYA TIBBİ CİHAZ SATIŞININ YANINDA DİĞER MAL VE HİZMET
                             SATIŞI OLMASI DURUMUNDA ÖRNEK:

                             <cac:InvoiceLine>
                                 <cbc:ID>1</cbc:ID>
                                 <cbc:InvoicedQuantity unitCode="C62">2</cbc:InvoicedQuantity>
                                 <cbc:LineExtensionAmount
                             currencyID="TRY">19.20</cbc:LineExtensionAmount>
                                 <cac:TaxTotal>
                                    <cbc:TaxAmount currencyID="TRY">1.92</cbc:TaxAmount>
                                    <cac:TaxSubtotal>
                                      <cbc:TaxableAmount
                             currencyID="TRY">19.20</cbc:TaxableAmount>
                                      <cbc:TaxAmount currencyID="TRY">1.92</cbc:TaxAmount>
                                      <cbc:Percent>10.00</cbc:Percent>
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
                                    <cbc:Name>LAFLEKS IZOTONIK SODYUM KLORUR SOLUSYONU 100
                             ML (SETLI)</cbc:Name>
                                    <cac:AdditionalItemIdentification>
                                      <cbc:ID
                             schemeID="ILAC">(GTIN)8680222690047(BN)0714450(SN)9546433(XD)21
                             0909</cbc:ID>
                                    </cac:AdditionalItemIdentification>
                                    <cac:AdditionalItemIdentification>
                                      <cbc:ID
                             schemeID="ILAC">(GTIN)8680222690047(BN)1663475(SN)2567355(XD)21
                             1112</cbc:ID>
                                    </cac:AdditionalItemIdentification>
                                 </cac:Item>
                                 <cac:Price>
                                    <cbc:PriceAmount currencyID="TRY">9.60</cbc:PriceAmount>
                                 </cac:Price>
                               </cac:InvoiceLine>
                             <cac:InvoiceLine>
                                 <cbc:ID>2</cbc:ID>


İlaç ve Tıbbi Cihaz Teslimlerine İlişkin Fatura Teknik Kılavuzu                   Haziran/2025
Versiyon : 1.2                                                                         8/9
                                 <cbc:InvoicedQuantity unitCode="C62">1</cbc:InvoicedQuantity>
                                 <cbc:LineExtensionAmount
                             currencyID="TRY">10.00</cbc:LineExtensionAmount>
                                 <cac:TaxTotal>
                                   <cbc:TaxAmount currencyID="TRY">1.00</cbc:TaxAmount>
                                   <cac:TaxSubtotal>
                                      <cbc:TaxableAmount
                             currencyID="TRY">10.00</cbc:TaxableAmount>
                                      <cbc:TaxAmount currencyID="TRY">1.00</cbc:TaxAmount>
                                      <cbc:Percent>10.00</cbc:Percent>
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
                                   <cbc:Name>KARGO BEDELİ</cbc:Name>
                                   <cac:AdditionalItemIdentification>
                                      <cbc:ID schemeID="DIGER">1111111111</cbc:ID>
                                   </cac:AdditionalItemIdentification>
                                 </cac:Item>
                                 <cac:Price>
                                   <cbc:PriceAmount currencyID="TRY">10.00</cbc:PriceAmount>
                                 </cac:Price>
                               </cac:InvoiceLine>


İlaç ve Tıbbi Cihaz Teslimlerine İlişkin Fatura Teknik Kılavuzu                     Haziran/2025
Versiyon : 1.2                                                                           9/9
