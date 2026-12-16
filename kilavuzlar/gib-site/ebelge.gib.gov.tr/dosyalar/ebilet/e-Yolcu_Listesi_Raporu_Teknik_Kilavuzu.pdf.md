---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/ebilet/e-Yolcu_Listesi_Raporu_Teknik_Kilavuzu.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/ebiletmevzuat.html"
sayfa: 23
sha256: a329a781a3a20340e9929f111a327a71cd482ac3b86553a0b7ed0ec74e6c9e57
boyut_bayt: 1154806
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

ELEKTRONİK YOLCU LİSTESİ
                              RAPORU


                              30 EYLÜL 2020
                                 ANKARA

e-Yolcu Listesi Raporu   GELİR İDARESİ BAŞKANLIĞI                 Eylül 2020

Versiyon : 2.1 Uygulama ve Veri Yönetimi Daire Başkanlığı (III) Sayfa 1 / 23
Versiyon      Yayım      Eklenen/Silinen/Değişen                 Açıklama
              Tarihi             Bölüm
1.0        26.06.2012               --                Kılavuzun ilk yayım tarihi
                                                      e-Bilet paketindeki şemaya yeni
                         2 Elektronik Yolcu Listesi
2.0        29.01.2016                                 eklenen alanların açıklamaları
                           Raporu Veri Formatı
                                                      kılavuza eklenmiştir.
                                                      Yeni tebliğ sonrasında
                         3 Elektronik Yolcu Listesi   yenilenen paket yapısı ve
2.0        29.01.2016
                         Raporunun Hazırlanması       eklenen kontroller hakkında
                                                      detaylı açıklamalar eklenmiştir.
                                                      Raporlamanın süresine ilişkin
2.1        30.09.2020       5.raporlama süresi
                                                      madde eklenmiştir.


e-Yolcu Listesi Raporu                                                    Eylül 2020

Versiyon : 2.1                                                           Sayfa 2 / 23
İÇİNDEKİLER

1Giriş…………………………………………………………………………………………………………….………………………………..4

2 Elektronik Yolcu Listesi Raporu Veri Formatı..................................................................................5

2.1 XSD Gösterimi ............................................................................................................................5

2.2 Elektronik Yolcu Listesi Raporu Elemanları .................................................................................6

2.3 Elektronik Yolcu Listesi Raporu Elemanları-Detay ................................ ………………………………….7

2.3.1 gonderen            .............................................................................................................................8

2.3.2 baslangicTarihi ................................................ .........................................................................8

2.3.3 bitisTarihi ................................................................................................................................8

2.3.4 versiyon ..................................................................................................................................8

2.3.5 uuid .........................................................................................................................................8

2.3.6 Signature ...............................................................................................................................9

2.3.7 yolcuListesiNo........................................................................................................................12

2.3.8 ozetDeger ..............................................................................................................................12

2.3.9 hareketZamani ......................................................................................................................12

2.3.10 hareketNoktasi ...................................................................................................................12

2.3.11 seferNumarasi .....................................................................................................................12

2.3.12 seferTarihi............................................................................................................................12

2.3.13 aracPlakasi ..........................................................................................................................12

2.3.14 toplamHasilat.......................................................................................................................13

2.3.15 aracIsleten ...........................................................................................................................13

2.3.16 koltuk ..................................................................................................................................13

3 Elektronik Yolcu Listesi Raporunun Hazırlanması …......................................................................15

4 Elektronik Yolcu Listesi Raporu Paketinin Başkanlığa İletilmesi ….................................................19

5 Raporlama süresi …………………………………………………………………..….................................................23


e-Yolcu Listesi Raporu                                                                                                               Eylül 2020

Versiyon : 2.1                                                                                                                     Sayfa 3 / 23
   1 Giriş

Bu kılavuz, 415 Sıra No.lu Vergi Usul Kanunu Genel Tebliğinin 1 8 inci bölümünde
belirtilen elektronik bilet raporlarının, belirlenen veri formatı ve standardına uygun
olarak hazırlanması ve ilgili raporun Gelir İdaresi Başkanlığı sistemine yüklenmesi
süreçlerini açıklamak amacıyla hazırlanmıştır.
Kılavuzlarda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup
Language - Genişletilebilir İşaretleme Dili) ve ilgili diğer kavramlar hakkında temel
düzeyde bilgi sahibi olunması gerekmektedir.

Kılavuzlarda verilen örnekler, şema yapısında yer alan elemanların kullanımını ifade
etmek amacıyla hazırlanmış örnek niteliğinde olup raporlamada elemanların
kullanımı bakımından bağlayıcı değildir.

Elektronik yolcu listelerine ilişkin raporların ilgili kurallara göre hazırlanıp Başkanlık
sistemine iletilmiş olması, elektronik yolcu listelerinin muhafazası ve ibrazı ödevlerini
ortadan kaldırmamaktadır.


e-Yolcu Listesi Raporu                                                         Eylül 2020

Versiyon : 2.1                                                               Sayfa 4 / 23
   2 Elektronik Yolcu Listesi Raporu Veri Formatı

Elektronik Bilet Uygulaması kapsamında üretilen elektronik yolcu listelerine ait belli
bilgilerin günlük rapor şeklinde oluşturulması, rapor formatında bulunan elemanların
kullanım şeklinin açıklanması, XSD (XML Schema Definition- XML Şema Gösterimi),
elemanlarının tanımlaması, kardinaliteleri hakkında bilgi verilmesi ve örnek kullanım
şekillerinin gösterilmesi bu bölümde açıklanmıştır.

Bu bölümde e-Bilet paketinde yer alan e-yolcu listesi raporuna ilişkin her bir eleman
açıklanırken aşağıdaki tablo yapısı kullanılmıştır.

[Eleman: Adı]                                [Eleman: Tanımı]
Diyagram              Bu satırda anlatılan elemanın diyagramı sunulmaktadır.
Kardinalite           Bu bölümde elemanın kardinalitesi sunulmaktadır.
                      Kardinaliteler aşağıdaki şekilde olabilir:
                      Zorunlu(1): Eleman zorunlu ve mutlaka bir tane bulunmak
                      zorundadır.
                      Zorunlu(1..n): Eleman zorunlu ve en az bir tane bulunmak
                      zorundadır. Eleman birden fazla tekrarlayabilir.
                      Seçimli(0..1): Eleman seçimlidir ve en çok bir tane bulunabilir.
                      Seçimli(0..n): Eleman seçimlidir ve birden fazla tekrarlayabilir.
Açıklama              Elemanın ne amaçla kullanıldığı bu bölümde açıklanmaktadır.
Kullanım              Elemanın nasıl kullanılacağı, diğer elemanlar arasındaki ilişkiler,
                      elemanın veri tipi, elemandaki kısıtlar detaylı olarak bu
                      bölümde açıklanır.
Örnek                 Eleman için bir veya daha çok XML örneği bu bölümde
                      sunulmaktadır.

                                    Şekil 1 Tablo Yapısı

2.1 XSD Gösterimi

Elektronik yolcu listesi raporunun ana elemanlarını raporun başlık bilgilerinin
gösterildiği “baslik ”elemanı ve düzenlenen yolcu listelerine ait bilgilerin gösterildiği
“yolcuListesi” elemanı oluşturmaktadır. e-Bilet paketinde yer alan e-yolcu listesi
raporuna ait XSD şemasının elemanlarının gösterimi aşağıdaki gibidir.


e-Yolcu Listesi Raporu                                                        Eylül 2020

Versiyon : 2.1                                                              Sayfa 5 / 23
                        Şekil 2 Elektronik Yolcu Bileti XML Şema Gösterimi

2.2 Elektronik Yolcu Listesi Raporu Elemanları

Belge günlük raporu belgesine ait XSD şemasında yer alan elemanların içeriğine
ilişkin açıklamalar, aşağıdaki tabloda yer almaktadır.

 No               Eleman Adı                                      İçerik
      baslik
  1   gonderen                        Raporu Gönderen Mükellef
  2   baslangicTarihi                 Raporun Başlangıç tarihi
  3   bitisTarihi                     Raporun Bitiş Tarihi
  4   version                         Raporun Versiyon Numarası
  5   uuid                            Evrensel Tekil Tanımlama Numarası (GUID Formatı)
  6   Signature                       Mali Mühür veya Güvenli Elektronik İmza
      yolcuListesi

e-Yolcu Listesi Raporu                                                             Eylül 2020

Versiyon : 2.1                                                                    Sayfa 6 / 23
 No             Eleman Adı                                         İçerik
  7   yolcuListesiNo                Yolcu Listesi Numarası
  8   ozetDeger                     Yolcu Listesinin Hash Değeri
  9   hareketZamani                 Aracın Hareket Zamanı
 10   hareketNoktası                Aracın Hareket Yeri
 11   seferNumarası                 Aracın Sefer Numarası
 12   seferTarihi                   Aracın Sefer Tarihi
 13   aracPlakası                   Aracın Plakası
 14   toplamHasılat                 Toplam Hasılat
      aracIsleten
 15   tckn/vkn                      Araç İşletene Ait tckn/vkn
 16   komisyonTutar                 Araç İşletenin Komisyonu
 17   komisyonKDV                   Komisyon KDV’si
      koltukListesi
 18   Koltuk                        Koltuk Bilgileri


Tabloda yer alan ana elemanların her birine ait açıklamalar izleyen bölümde
yapılacaktır. Açıklama yöntemi olarak öncelikle elemanın adı, açıklaması, kullanım
şekli ve örneklere yer verilecektir.

2.3 Elektronik Yolcu Listesi Raporu Elemanları-Detay

2.3.1 gonderen

gonderen                               Raporu Gönderen Mükellef

Diyagram

Kardinalite      Zorunlu(1)
                 Raporu gönderen mükellefe ait vergi kimlik numarası(vkn) veya T.C.
Açıklama
                 kimlik numarası(tckn) bu elemana ait alt elemanlara yazılacaktır.
Kullanım         vkn: vergi kimlik numarası
                 tckn: Türkiye Cumhuriyeti kimlik numarası
Örnek            <ebilet:vkn>1234567890</ebilet:vkn>
                 <ebilet:tckn>12345678901</ebilet:tckn>


e-Yolcu Listesi Raporu                                                       Eylül 2020

Versiyon : 2.1                                                              Sayfa 7 / 23
2.3.2 baslangicTarihi

baslangicTarihi                            Raporun Başlangıç Tarihi
Diyagram
Kardinalite         Zorunlu (1)
Açıklama            Bu elemana raporlama döneminin başlangıç tarihi yazılacaktır.
Kullanım            Yıl-Ay-Gün (YYYY-AA-GG)
Örnek               <ebilet:baslangicTarihi>2012-06-12</ebilet:baslangicTarihi>


2.3.3 bitisTarihi

bitisTarihi                                         Raporun Bitiş Tarihi
Diyagram
Kardinalite               Zorunlu (1)
Açıklama                  Bu elemana raporlama döneminin bitiş tarihi yazılacaktır.
Kullanım                  Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                     <ebilet:bitisTarihi>2012-06-12</ebilet:bitisTarihi>


2.3.4 versiyon

versiyon                                            Versiyon Numarası
Diyagram
Kardinalite               Zorunlu (1)
                          Rapor belgesinin versiyon numarası yazılacaktır. Bu değer
Açıklama
                          “1.0” dır.
Kullanım                  1.0
Örnek                     <ebilet:versiyon>1.0</ebilet:versiyon>


2.3.5 uuid

UUID                                                Evrensel Tekil Tanımlama Numarası
Diyagram
Kardinalite               Zorunlu (1)
                          Evrensel Tekil Tanımlama Numarası (ETTN), düzenlenen raporun evrensel
Açıklama                  eşsizliğini sağlayan numaradır. Bu numara rapor düzenleyen tarafından
                          standartlara uygun olarak üretilip kullanılacaktır.
Kullanım                  GUID formatı
Örnek                     <ebilet:uuid>1264BFCC-4CB4-435F-B6B4-03E49EDDE26E</ebilet:uuid>


e-Yolcu Listesi Raporu                                                               Eylül 2020

Versiyon : 2.1                                                                      Sayfa 8 / 23
2.3.6 Signature

Imza                                      Mali Mühür / e-İmza


Diyagram


Kardinalite      Zorunlu (1)
Açıklama         Bu elemanda Mali Mühür veya e-İmza bilgileri bulunacaktır.
Kullanım         XAdES-BES yöntemi “enveloped” tekniği XML imza kullanılacaktır.
Örnek            <ds:Signature Id="Signature_1">
                 <ds:SignedInfo Id="SignedInfo_1">
                 <ds:CanonicalizationMethod Algorithm="http://www.w3.org/TR/2001/RECxml-
                 c14n-20010315#WithComments"/>
                 <ds:SignatureMethod
                 Algorithm="http://www.w3.org/2000/09/xmldsig#rsasha1"/>
                 <ds:Reference URI="">
                 <ds:Transforms>
                 <ds:Transform
                 Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-signature"/>
                 </ds:Transforms>
                 <ds:DigestMethod
                 Algorithm="http://www.w3.org/2001/04/xmlenc#sha256"/>
                 <ds:DigestValue>D5spG4+BfC7kEsONq5pPuD5110x4OzevGhU4z7oElQQ=</ds
                 :DigestValue>
                 </ds:Reference>
                 <ds:Reference Id="SignedProperties-Reference_1"
                 Type="http://uri.etsi.org/01903/v1.3.2#SignedProperties"
                 URI="#SignedProperties_1">
                 <ds:DigestMethod
                 Algorithm="http://www.w3.org/2001/04/xmlenc#sha256"/>
                 <ds:DigestValue>C5kubmJpzWO2zhzYrll0iLiHWGvN1RjHqSSvoI7zpMg=</ds:D
                 igestValue>
                 </ds:Reference>
                 </ds:SignedInfo>
                 <ds:SignatureValue
                 Id="id1">RJvN70rJowW57STCMzLrfcN2xR34sQy8LiqXfy3xFZ/c4Msm0+IcjDJA
                 P1AQFisxNSbwyzC6Lwi6mqgBhWFYAYcOd+BxKDELgV8YulGDLUQlVb1R0g==<
                 /ds:SignatureValue>
                 <ds:KeyInfo>
                 <ds:KeyValue>

e-Yolcu Listesi Raporu                                                         Eylül 2020

Versiyon : 2.1                                                                Sayfa 9 / 23
                 <ds:RSAKeyValue>
                 <ds:Modulus>
                 34ixWfBQd6zGplCi9vlmMFokZ7BYdWVWk82NxtejMv/2zeFbLUs6eNI3gMvv7
                 vj9JClNW9nD8VFMlh04chaNXRtqgdvY2JQ8Bzhu86F8cfcy6RFWuQ==</ds:Mo
                 dulus>
                 <ds:Exponent>AQAB</ds:Exponent>
                 </ds:RSAKeyValue>
                 </ds:KeyValue>
                 <ds:X509Data>
                 <ds:X509SubjectName>CN=Gelir İdaresi
                 Başkanlığı,2.5.4.5=#130a33393030333833363639</ds:X509SubjectName>
                 <ds:X509Certificate>MIIFlDCCBHygAwIBAgIGAIiEmAELMA0GCSqGSIb3DQEBC
                 wUAMFwxCzAJBgNVBAYTAlRSMU0wSwYDtJzYs4ixTX5lEqKlwWh/Gw3R2UnB
                 wa+RY3WKwLRk8s+hr97mv7GOpOBR9B5Xy4sDrj6Ki8yy9tWN56UhqdNe+A==
                 </ds:X509Certificate>
                 </ds:X509Data>
                 </ds:KeyInfo>
                 <ds:Object><xades:QualifyingProperties Target="Signature_1">
                 <xades:SignedProperties Id="SignedProperties_1">
                 <xades:SignedSignatureProperties>
                 <xades:SigningTime>2012-06-12T12:15:30+03:00</xades:SigningTime>
                 <xades:SigningCertificate>
                 <xades:Cert>
                 <xades:CertDigest>
                 <ds:DigestMethod
                 Algorithm="http://www.w3.org/2001/04/xmlenc#sha256"/>
                 <ds:DigestValue>+VSgWjpP9XlNGk6EM7WYWzHXQ2xrzUZLas1QR+IS7Rc=</d
                 s:DigestValue>
                 </xades:CertDigest>
                 <xades:IssuerSerial>
                 <ds:X509IssuerName>CN=Mali Mühür Elektronik Sertifika Hizmet Sağlayıcısı -
                 Sürüm 1, C=TR</ds:X509IssuerName>
                 <ds:X509SerialNumber>586340106507</ds:X509SerialNumber>
                 </xades:IssuerSerial>
                 </xades:Cert>
                 </xades:SigningCertificate>
                 <xades:SignerRole>
                 <xades:ClaimedRoles>
                 <xades:ClaimedRole>Tedarikci</xades:ClaimedRole>
                 </xades:ClaimedRoles>
                 </xades:SignerRole>
                 </xades:SignedSignatureProperties>
                 </xades:SignedProperties>
                 </xades:QualifyingProperties></ds:Object>
                 </ds:Signature>


e-Yolcu Listesi Raporu                                                              Eylül 2020

Versiyon : 2.1                                                                    Sayfa 10 / 23
2.3.7 yolcuListesiNo

yolcuListesiNo                         Yolcu Listesi Numarası

Diyagram

Kardinalite            Zorunlu(1)
                       Yolcu listesi numarası, 3 hane birim kodu(merkez, şube,
                       acente, çağrı merkezi vb. için atanan kod) ve 13 haneli
                       müteselsil sıra numarasından meydana gelen numara
                       kullanılacaktır. Müteselsil numaranın ilk dört hanesi raporun
Açıklama
                       düzenlendiği yılı kalan dokuz hane ise müteselsil numarayı
                       ifade etmektedir. Yolcu listesi düzenleyen bünyesinde aynı
                       yolcu listesi numarası birden fazla kullanılamaz.
                       Numara her yılbaşı itibariyle 1’den başlayacaktır.
Kullanım               Alfanumerik
Örnek                  <ebilet:yolcuListesiNo>BO12012000000001</ebilet:yolcuListesiNo>


2.3.8 ozetDeger

ozetDeger                                 Biletin Özet Değeri

Diyagram

Kardinalite       Zorunlu (1)
                  Düzenlenen mali mühür veya elektronik imza ile imzalanmış yolcu
Açıklama          listesinin özet değeri (hash değeri) bu elemana yazılacaktır. Özet
                  değer SHA256 algoritmasına göre oluşturulmalıdır.
Kullanım          Base64
Örnek             <ebilet:ozetDeger>22b995cb7c58a3c4d0629c185efb7bb2f37b074a66cd21c66
                  fac74999740b1de /ebilet:ozetDeger>

2.3.9 hareketZamani
hareketZamani                             Sefer Zamanı

Diyagram

Kardinalite       Zorunlu (1)
                  Bu elemana aracın hareket zamanı, tarih, saat, dakika ve saniye
Açıklama
                  olarak yazılacaktır.
Kullanım          YYY-MM-DDTHH:MM:SS
Örnek             <ebilet:haraketZamani>2012-06-12T09:30:00</ebilet:haraketZamani>


e-Yolcu Listesi Raporu                                                           Eylül 2020

Versiyon : 2.1                                                                Sayfa 11 / 23
2.3.10 hareketNoktasi

hareketNoktasi                         Hareket Yeri

Diyagram

Kardinalite          Zorunlu (1)
Açıklama             Bu elemana aracın hareket yeri yazılacaktır.
Kullanım             Serbest metin
Örnek                <ebilet:hareketNoktasi>Ankara</ebilet:hareketNoktasi>


2.3.11 seferNumarasi

seferNumarasi                          Sefer Numarası

Diyagram

Kardinalite          Zorunlu (1)
Açıklama             Bu elemana aracın sefer numarası yazılacaktır.
Kullanım             Alfanumerik
Örnek                <ebilet:seferNumarasi>TK2042</ebilet:seferNumarasi>


2.3.12 seferTarihi

aracPlakasi                           Aracın Sefer Tarihi
Diyagram
Kardinalite          Zorunlu (1)
Açıklama             Bu elemana aracın sefer tarihi yazılacaktır.
Kullanım             Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                <ebilet:seferTarihi>2012-06-12</ ebilet:seferTarihi >


2.3.13 aracPlakasi

aracPlakasi                           Aracın Plakası

Diyagram

Kardinalite          Zorunlu (1)
Açıklama             Bu elemana aracın plakası yazılacaktır.
Kullanım             Serbest metin
Örnek                <ebilet:aracPlakasi>06AB1234</ebilet:aracPlakasi>


e-Yolcu Listesi Raporu                                                         Eylül 2020

Versiyon : 2.1                                                               Sayfa 12 / 23
2.3.14 toplamHasilat

toplamHasilat                        Toplam Hasılat
Diyagram
Kardinalite          Zorunlu (1)
                     Bu elemana yolcu listesinin toplam hasılatı Katma Değer
Açıklama
                     Vergisi dahil olarak yazılacaktır.
Kullanım             Numerik
Örnek                <ebilet:toplamHasilat>105</ebilet:toplamHasilat>


2.3.15 aracIsleten
aracIsleten                              Aracı İşleten Mükellef


Diyagram


Kardinalite      Seçimlik (0...1)
Açıklama         Bu elemanda araç işleten bir mükellef varsa, bilgileri yazılacaktır.
Kullanım         vkn: Araç işleten vergi kimlik numarası
                 tckn: Araç işleten Türkiye Cumhuriyeti kimlik numarası
                 komisyonTutar: Araç işletenin komisyon tutarı
                 komisyonKDV: Katma Değer Vergisi Tutarı
Örnek            <ebilet:aracIsleten>
                       <ebilet:vkn>1234567890</ebilet:vkn>
                       <ebilet:komisyonTutar>100</ebilet:komisyonTutar>
                       <ebilet:komisyonKDV>18</ebilet:komisyonKDV>
                 </ebilet:aracIsleten>

2.3.16 koltuk
koltuk                                   Koltuk Bilgileri


Diyagram


Kardinalite      Zorunlu (1..n)

e-Yolcu Listesi Raporu                                                       Eylül 2020

Versiyon : 2.1                                                            Sayfa 13 / 23
                 Bu elemanda yolcu listesine dahil oturma yerlerine, bilete ve
Açıklama
                 yolcuya ilişkin bilgilere yer verilecektir.
Kullanım         koltukNo: Koltuk numarası
                 biletNo: İptal edilen biletin numarası
                 tutar: Bilet tutarı (KDV dahil)
                 adSoyad: Yolcu adı soyadı
                 tckn/Ykn: Yolcunun T.C. kimlik numarası. Yolcu yabancı
                 uyruklu ise yetkili merciden alınmış yabancı kimlik numarası
                 pasaportNo: Pasaport numarası
Örnek            <ebilet:koltuk>
                         <ebilet:koltukNo>1</ebilet:koltukNo>
                         <ebilet:biletNo>AO12012000000001</ebilet:biletNo>
                         <ebilet:tutar>25</ebilet:tutar>
                         <ebilet:adSoyad>Ahmet Mehmet</ebilet:adSoyad>
                         <ebilet:tcknYkn>12345678901</ebilet:tcknYkn>
                 </ebilet:koltuk>


e-Yolcu Listesi Raporu                                                         Eylül 2020

Versiyon : 2.1                                                               Sayfa 14 / 23
   3 Elektronik Yolcu Listesi Raporunun Hazırlanması

      Elektronik Yolcu Listesi Raporu XML dosyası, Elektronik Yolcu Listesi Raporu
       Veri Formatı bölümünde anlatılan kurallara uygun olarak oluşturulmalıdır.
      Elektronik Yolcu Listesi Raporu XML dosyası, UTF-8 dil kodlaması ile
       oluşturulmalıdır. XML dosyası <?xml version="1.0" encoding="UTF-8"?> ile
       başlamalıdır.
      Elektronik Yolcu Listesi Raporu XML dosyasının “ebilet:baslik” elemanı
       içerisindeki “ds:Signature” elemanı Elektronik Yolcu Listesi Raporu XML
       dosyasının imza veya mali mühür bilgilerini içermelidir.


e-Yolcu Listesi Raporu                                                   Eylül 2020

Versiyon : 2.1                                                         Sayfa 15 / 23
      Mühürleme veya imzalama işleminde asgari olarak XAdES-BES yöntemi
       kullanılmalıdır. İstenilmesi durumunda XAdES-T, XAdES-A gibi daha çok bilgi
       içeren yöntemler kullanabilirler. XAdES imzalama “enveloped” yöntemi ile
       olmalıdır. İmzalama işlemi zaman damgalı olarak yapılmalıdır.


      Elektronik Bilet Uygulaması kapsamında Başkanlığa gönderilecek dosyalara
       Paket denilmektedir. Elektronik Yolcu Listesi Raporu XML dosyasının ZIP
       formatı ile sıkıştırılması sonucunda Paket elde edilecektir. ZIP dosyası içinde
       aynı isimde XML formatında elektronik yolcu listesi raporu bulunmalıdır.
       ZIPlenmiş dosyanın boyutu en fazla 5 MB olmalıdır.


      Paketlerin isimlendirilmesinde Gelir İdaresi Başkanlığının ön gördüğü
       standart kullanılmalıdır. Bu standart VKN/TCKN-YYYYAA-YL-000000.zip
       şeklindedir. VKN vergi kimlik numarasını, TCKN Türkiye Cumhuriyeti Kimlik
       Numarasını, YYYY yıl bilgisini, AA ay bilgisini, YL yolcu listesi kısaltmasını temsil
       etmektedir. Dosya isimlendirmede kullanılan VKN/TCKN yolcu listesini
       kanunen düzenlemekte olan kuruma ait olmalıdır. Bu isimlendirme
       standartlarına uygun olarak oluşturulmamış yolcu listesi paketleri kabul
       edilmeyecektir. Şekil 3’te öngörülen standarda uygun olarak oluşturulmuş bir
       paket örneği verilmiştir:


                                     Şekil 3 Paket Adlandırması


e-Yolcu Listesi Raporu                                                          Eylül 2020

Versiyon : 2.1                                                               Sayfa 16 / 23
      Elektronik yolcu listesi raporu Gelir İdaresi Başkanlığının ön gördüğü hususlar
       dikkate alınarak bölünebilmekte, parçalı yüklenebilmektedir. Parçalı yükleme
       tercih edilmeyecekse dosya ismi VKN/TCKN-YYYYAA-YL-000000.zip şeklinde
       olmalıdır. Parçalı yükleme tercih edilecekse dosya isimlendirmeleri aşağıdaki
       şekilde olmalıdır.

                 VKN/TCKN-YYYYAA-YL-000001.zip

                 VKN/TCKN-YYYYAA-YL-000002. zip

                 .

                 .

                 .

                 .

       Örneğin: 1234567890-201512-YL-000001. zip

                     1234567890-201512-YL-000002. Zip

       Bu isimlendirme standartlarının dışındaki yolcu listesi raporu paketleri kabul
       edilmeyecektir. Aynı ayda hem 000000 ile biten paket hem de 000001 ile
       biten paket gönderilmesine izin verilmez. Parçalı yüklemelerde bir önceki
       parça gönderilmeden bir sonraki parçanın gönderilmesine izin verilmez.
       Örneğin: 1234567890-201512-YL-000001.zip dosyası GIB’e gönderilmeden
       1234567890-201512-YL-000002.zip dosyasının gönderilmesine izin verilmez.
       Yeni tebliğe göre yolcu listesi paketleri aylık yüklenmektedir. Yüklenen
       paketler isteğe göre parçalara bölünüp zorunlu yükleme tarihinden önce
       yüklenebilir. Örneğin yolcu listeleri gün bazında yüklenmek istenirse aylık
       yolcu listesi verileri 30 pakete bölünebilir. Ayın 1’ine ait yolcu listesi verileri
       sonraki gün paketlenip gönderilebilir. Diğer ayın 15 ine kadar gönderilmesi
       gereken paketler aynı yöntemle yüklenebilir. Yeni sistem günlük yükleme
       noktasında herhangi bir kısıt getirmemektedir. Sisteme yüklenmiş (başarı ile
       işlenmiş veya işlenmekte olan veya kuyrukta bekleyen) bir paket ile aynı

e-Yolcu Listesi Raporu                                                        Eylül 2020

Versiyon : 2.1                                                              Sayfa 17 / 23
       paket numarasına sahip başka bir paket sisteme yüklenemez. Bu
       isimlendirme standardı ile başarı ile yüklenen bir paketin bir daha
       yüklenmesine izin verilmez.

      Paket adındaki VKN/TCKN özel entegratör yöntemi kullanmayanlar için SOAP
       mesajını imzalayan VKN/TCKN ile aynı olmalıdır. Özel entegratör aracılığıyla
       uygulamadan faydalananlar için SOAP mesajını imzalayan VKN/TCKN özel
       entegratörün olabilir.

      Sonraki döneme (YYYYAA) ait bir paket önceki dönem yüklenmeden
       gönderilemez.

      Paketin adında geçen belge türü ile XML içindeki başlığın uyumlu olması
       gerekir. Başlıkta YOLCULISTESI türü varsa paket adında YL olmalıdır.

      Mevcut parçanın dönem bitiş tarihi dönem başlangıç tarihinden küçük
       olmamalıdır.

      Mevcut parçanın dönem başlangıç tarihi bugünden ileri bir tarih olamaz.

      Mevcut parçanın dönem bitiş tarihi bugünden ileri bir tarih olamaz.

      Mevcut parçanın parça numarası 000000 ise veya 000001 ise bu parçanın
       başlangıç tarihi paket adında geçen dönemin ilk günü olmalıdır.

      Mevcut parçanın parça numarası 000000 ise bu parçanın bitiş tarihi paket
       üzerinde geçen dönemin son günü olmalıdır.

      Belge adında geçen dönem bilgisi ile parçanın başlangıç ve bitiş tarihleri
       uyumlu olmalıdır bu iki tarih de paket adında geçen döneme ait olmalıdır.

      XML içindeki başlığın içinde bulunan VKN/TCKN ile paket adındaki VKN/TCKN
       aynı olmalıdır.

      Paketi hangi VKN/TCKN göndermişse; XML içindeki imzanın da sahibi o
       VKN/TCKN olmalıdır.


e-Yolcu Listesi Raporu                                                       Eylül 2020

Versiyon : 2.1                                                           Sayfa 18 / 23
4 Elektronik Yolcu Listesi Raporu Paketinin Başkanlığa
İletilmesi
https://portal.ebelge.gov.tr/ebilet/ adresinden Elektronik Bilet Uygulaması giriş
sayfasına gidilir.


                             Şekil 4 Elektronik Bilet Uygulaması Giriş Sayfası
”Başla” düğmesine basılarak oturum kodu alma işlemi gerçekleşir. Akıllı kartın türü ve akıllı
kart şifresi girilerek ”Tamam” düğmesine basılır.


                        Şekil 5 Akıllı Kart Türünün Seçilmesi ve Şifrenin Girilmesi

Kullanılacak sertifika seçilir ve “Tamam” düğmesine basılır.

e-Yolcu Listesi Raporu                                                                  Eylül 2020

Versiyon : 2.1                                                                        Sayfa 19 / 23
                               Şekil 6 Sertifika Seçim İşlemi

Sisteme giriş için gerekli olan metni imzalamak için “İmzala” düğmesine basılır.


                             Şekil 7 Sisteme Giriş İçin İmzalama İşlemi


e-Yolcu Listesi Raporu                                                      Eylül 2020

Versiyon : 2.1                                                            Sayfa 20 / 23
Giriş yaptıktan sonra Elektronik Bilet Uygulaması Ana Sayfası ekrana gelecektir.


                         Şekil 8 Elektronik Bilet Uygulaması Ana Sayfası

Elektronik Bilet Uygulaması ana sayfasından “Paket Yükle” menüsü seçilerek
hazırlanan Elektronik Yolcu Listesi Raporu Paketi yükleme işlemi gerçekleştirilir.


e-Yolcu Listesi Raporu                                                       Eylül 2020

Versiyon : 2.1                                                             Sayfa 21 / 23
                 Şekil 9 Elektronik Yolcu Listesi Raporu Paketi Yükleme İşlemi


Paket yükleme işleminin başarılı bir biçimde gerçekleşmesi halinde sistem tarafından
bir işlem numarası verilir.


                       Şekil 10 Paket Yükleme İşleminin Başarılı Olması


e-Yolcu Listesi Raporu                                                             Eylül 2020

Versiyon : 2.1                                                                   Sayfa 22 / 23
Paketin durumu “Paket Listesi” menüsünden de takip edilebilir.


                              Şekil 11 Paket Listeleme Ekranı

Elektronik yolcu listesi raporları webservis yöntemi ile de Gelir İdaresi Başkanlığı’na
yüklenebilmektedir. Webservis yöntemi ile yükleme işleminin teknik detayları
http://www.ebelge.gov.tr/dosyalar/ebilet/e-BiletWebserviceKilavuzu.pdf
kılavuzunda yer almaktadır.


   5 Raporlama Süresi

e-Bilet izni alan mükellefler ve e-Bilet hizmeti verme konusunda Başkanlıktan izin
alan özel entegratörler; elektronik ortamda oluşturdukları biletlere ilişkin olarak, bu
kılavuzda açıklanan veri formatı ve standardına uygun olarak en çok aylık dönemler
itibariyle hazırlayacakları “e-Yolcu Listesi Raporlarını", ait olduğu ayı takip eden ayın
15 inci günü saat 24:00’e kadar elektronik sertifika ile zaman damgalı olarak
imzalamak ve Başkanlık sistemine yüklemek zorundadırlar.


e-Yolcu Listesi Raporu                                                        Eylül 2020

Versiyon : 2.1                                                             Sayfa 23 / 23
