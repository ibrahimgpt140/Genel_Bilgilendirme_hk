---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/ebilet/e-Bilet_Raporu_Teknik_Kilavuzu_(Karayolu_Denizyolu)_V.2.3.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 23
sha256: 2d7186308c598429ed939fb8168cf0f555f0fd59ed842ae0d5ae7a4d2b6a48bc
boyut_bayt: 1263196
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-BİLET RAPORU TEKNİK KILAVUZU
      (KARAYOLU VE DENİZYOLU)


                                    ŞUBAT 2023
                                       ANKARA

e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)               Şubat 2023
                           GELİR İDARESİ BAŞKANLIĞI
Versiyon : 2.3 Uygulama ve Veri Yönetimi Daire Başkanlığı (III)   Sayfa 1 / 23
Versiyon         Yayım    Eklenen/Silinen/Değişen Bölüm                         Açıklama
                 Tarihi
1.0         26.06.2012    --                                         Kılavuzun ilk yayım tarihi
                                                                     e-Bilet paketindeki şemada
                                                                     yapılan eklemelere ve
                                                                     güncellemelere karşılık olarak
                          2 Elektronik Bilet Raporu Veri
2.0         29.01.2016                                               mevcut açıklamalar ve şema
                          Formatı
                                                                     gösterimleri güncellenmiştir.
                                                                     Yeni alanların da açıklamaları
                                                                     kılavuza eklenmiştir.
                                                                     Yeni tebliğ sonrasında yenilenen
                          3 Elektronik Bilet Raporunun
                                                                     paket yapısı ve eklenen
2.0         29.01.2016    Hazırlanması
                                                                     kontroller hakkında detaylı
                                                                     açıklamalar eklenmiştir.
                                                                     Bu alana yazılabilecekler
2.1         16.02.2016    2.3.11 odemeSekli
                                                                     değerler kümesi genişletilmiştir.
                                                                     Bu alana yazılabilecekler
2.1         16.02.2016    2.3.15 hizmetinNevi
                                                                     değerler kümesi genişletilmiştir.

                                                                     Raporlamanın süresine ilişkin
2.2         30.09.2020    5.raporlama süresi
                                                                     madde eklenmiştir.


                                                                     e-Biletin görüntülenebilmesi için
                          “2.3.16 biletUrl Bilgisi” başlıklı bölüm
2.3         27.02.2023                                               URL Bilgisi eklenmiş ve zorunlu
                          eklenmiştir.
                                                                     hale getirilmiştir.


                          “6. e-Bilet Standardı” başlıklı bölüm      e-Bilet standardı hakkında
2.3         27.02.2023
                          eklenmiştir.                               açıklamalar eklenmiştir.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                                      Şubat 2023

Versiyon : 2.3                                                                           Sayfa 2 / 23
İçindekiler
1     Giriş .......................................................................................................................................... 4

2     Elektronik Bilet Raporu Veri Formatı......................................................................................... 5

    2.1       XSD Gösterimi ......................................................................................................................... 5

    2.2       Elektronik Bilet Raporu Elemanları ......................................................................................... 6

    2.3       Elektronik Bilet Raporu Elemanları-Detay ............................................................................... 7

      2.3.1             gonderen ...................................................................................................................... 7

      2.3.2             baslangicTarihi ............................................................................................................. 8

      2.3.3             bitisTarihi ..................................................................................................................... 8

      2.3.4             versiyon ........................................................................................................................ 8

      2.3.5             uuid .............................................................................................................................. 8

      2.3.6             Signature ...................................................................................................................... 9

      2.3.7             biletNo ....................................................................................................................... 10

      2.3.8             ozetDeger ................................................................................................................... 11

      2.3.9             duzenlemeTarihi ........................................................................................................ 11

      2.3.10            seferZamani ............................................................................................................... 11

      2.3.11            odemeSekli................................................................................................................. 12

      2.3.12            tutar ........................................................................................................................... 12

      2.3.13            kdv.............................................................................................................................. 12

      2.3.14            giderGosteren ............................................................................................................ 12

      2.3.15            hizmetinNevi .............................................................................................................. 13

      2.3.16            biletUrl ....................................................................................................................... 13

      2.3.17            biletIptal ..................................................................................................................... 14

3     Elektronik Bilet Raporunun Hazırlanması ................................................................................ 14

4     Elektronik Bilet Raporu Paketinin Başkanlığa Yüklenmesi ....................................................... 18

5     Raporlama Süresi .................................................................................................................... 22

6     e-Bilet Standardı ..................................................................................................................... 23


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                                                                                      Şubat 2023

Versiyon : 2.3                                                                                                                          Sayfa 3 / 23
    1 Giriş


Bu kılavuz, 509 Sıra No.lu Vergi Usul Kanunu Genel Tebliğinin “IV.7. e-Bilet
Uygulaması” başlıklı bölümünde belirtilen elektronik bilet raporlarının, belirlenen
veri formatı ve standardına uygun olarak hazırlanması ve ilgili raporun Gelir İdaresi
Başkanlığı sistemine yüklenmesi süreçlerini açıklamak amacıyla hazırlanmıştır.


Kılavuzlarda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup
Language - Genişletilebilir İşaretleme Dili) ve ilgili diğer kavramlar hakkında temel
düzeyde bilgi sahibi olunması gerekmektedir.


Kılavuzlarda verilen örnekler, şema yapısında yer alan elemanların kullanımını ifade
etmek amacıyla hazırlanmış örnek niteliğinde olup raporlamada elemanların
kullanımı bakımından bağlayıcı değildir.


Elektronik biletlere ilişkin raporların ilgili kurallara göre hazırlanıp Başkanlık sistemine
iletilmiş olması, elektronik biletlerin muhafazası ve ibrazı ödevlerini ortadan
kaldırmamaktadır.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                             Şubat 2023

Versiyon : 2.3                                                                  Sayfa 4 / 23
    2 Elektronik Bilet Raporu Veri Formatı


Elektronik Bilet Uygulaması kapsamında üretilen elektronik biletlere ait belli bilgilerin
günlük rapor şeklinde oluşturulması, rapor formatında bulunan elemanların kullanım
şeklinin açıklanması, XSD (XML Schema Definition- XML Şema Gösterimi),
elemanlarının tanımlaması, kardinaliteleri hakkında bilgi verilmesi ve örnek kullanım
şekillerinin gösterilmesi bu bölümde açıklanmıştır.


Bu bölümde e-Bilet paketinde yer alan e-bilet raporuna ilişkin her bir eleman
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

Elektronik bilet raporunun ana elemanlarını raporun başlık bilgilerinin gösterildiği
“baslik” elemanı, düzenlenen biletlere ait bilgilerin gösterildiği “bilet” elemanı ve
düzenlendikten sonra iptal edilen biletlere ait bilgilerin gösterildiği “biletIptal”


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                           Şubat 2023

Versiyon : 2.3                                                               Sayfa 5 / 23
elemanı oluşturmaktadır. e-Bilet paketinde yer alan e-bilet raporuna ait XSD
şemasının elemanlarının gösterimi aşağıdaki gibidir.


Şekil 2 Elektronik Bilet Raporu XML Şema Gösterimi


    2.2 Elektronik Bilet Raporu Elemanları

Elektronik bilet raporuna ait XSD şemasında yer alan elemanların içeriğine ilişkin
açıklamalar, aşağıdaki tabloda yer almaktadır.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                    Şubat 2023

Versiyon : 2.3                                                         Sayfa 6 / 23
 No               Eleman Adı                                            İçerik
        baslik
  1     gonderen                        Raporu Gönderen Mükellef
  2     baslangicTarihi                 Raporun Başlangıç Tarihi
  3     bitisTarihi                     Raporun Bitiş Tarihi
  4     version                         Raporun Versiyon Numarası
  5     uuid                            Evrensel Tekil Tanımlama Numarası (GUID Formatı)
  6     Signature                       Mali Mühür veya Güvenli Elektronik İmza
        bilet
 7      biletNo                         Bilet Numarası
 8      ozetDeger                       Biletin Hash Değeri
 9      duzenlemeTarihi                 Raporun Düzenlenme Tarihi
 10     seferZamani                     Sefer Zamanı
 11     odemeSekli                      Biletin Ödeme Şekli
 12     tutar                           Bilet Tutarı
 13     kdv                             Katma Değer Vergisi
 14     giderGosteren                   Bilet Tutarını Gider/İndirim Gösterecek Mükellef
 15     hizmetinNevi                    Yapılan işin konusunu oluşturan hizmet.
 16     biletUrl                        e-Biletin .pdf dosyasına ulaşılabilecek URL bilgisidir.
        biletIptal
 17     biletNo                         İptal Edilen Biletin Numarası
 18     iptalZamani                     İptal Zamanı
 19     tutar                           İptal Edilen Bilet Tutarı
 20     Kdv                             İptal Edilen Biletin KDV’si


Tabloda yer alan ana elemanların her birine ait açıklamalar izleyen bölümde
yapılacaktır. Açıklama yöntemi olarak öncelikle elemanın adı, açıklaması, kullanım
şekli ve örneklere yer verilmiştir.


      2.3 Elektronik Bilet Raporu Elemanları-Detay

2.3.1 gonderen

gonderen                                   Raporu Gönderen Mükellef

Diyagram

Kardinalite          Zorunlu(1)
                     Raporu gönderen mükellefe ait vergi kimlik numarası(vkn) veya T.C.
Açıklama
                     kimlik numarası(tckn) bu elemana ait alt elemanlara yazılacaktır.
Kullanım             vkn: Vergi kimlik numarası
                     tckn: Türkiye Cumhuriyeti kimlik numarası
Örnek                <ebilet:vkn>1234567890</ebilet:vkn>

e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                                         Şubat 2023

Versiyon : 2.3                                                                              Sayfa 7 / 23
2.3.2 baslangicTarihi

baslangicTarihi                          Raporun Başlangıç Tarihi
Diyagram
Kardinalite       Zorunlu(1)
Açıklama          Bu elemana raporlama döneminin başlangıç tarihi yazılacaktır.
Kullanım          Yıl-Ay-Gün (YYYY-AA-GG)
Örnek             <ebilet:baslangicTarihi>2012-06-12</ebilet:baslangicTarihi>


2.3.3 bitisTarihi

bitisTarihi                                       Raporun Bitiş Tarihi
Diyagram
Kardinalite             Zorunlu (1)
Açıklama                Bu elemana raporlama döneminin bitiş tarihi yazılacaktır.
Kullanım                Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                   <ebilet:bitisTarihi>2012-06-12</ebilet:bitisTarihi>


2.3.4 versiyon

versiyon                                          Versiyon Numarası
Diyagram
Kardinalite             Zorunlu(1)
Açıklama                Rapor belgesinin versiyon numarası yazılacaktır.Bu değer “1.0” dır.
Kullanım                1.0
Örnek                   <ebilet:versiyon>1.0</ebilet:versiyon>


2.3.5 uuid

UUID                                              Evrensel Tekil Tanımlama Numarası
Diyagram
Kardinalite             Zorunlu (1)
                        Evrensel Tekil Tanımlama Numarası (ETTN), düzenlenen
                        raporun evrensel eşsizliğini sağlayan numaradır. Bu numara
Açıklama
                        rapor düzenleyen tarafından standartlara uygun olarak
                        üretilip kullanılacaktır.
Kullanım                GUID formatı
Örnek                   <ebilet:uuid>8FB13EBF-C958-4C8E-8E0F-317332AD7610</ebilet:uuid>


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                               Şubat 2023

Versiyon : 2.3                                                                   Sayfa 8 / 23
2.3.6 Signature

Imza                                        Mali Mühür / e-İmza


Diyagram


Kardinalite      Zorunlu (1)
Açıklama         Bu elemanda Mali Mühür veya e-İmza bilgileri bulunacaktır.
Kullanım         XAdES-BES yöntemi “enveloped” tekniği XML imza kullanılacaktır.
Örnek            <ds:Signature Id="Signature_1">
                 <ds:SignedInfo Id="SignedInfo_1">
                 <ds:CanonicalizationMethod Algorithm="http://www.w3.org/TR/2001/RECxml-
                 c14n-20010315#WithComments"/>
                 <ds:SignatureMethod Algorithm="http://www.w3.org/2000/09/xmldsig#rsasha1"/>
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
                 <ds:RSAKeyValue>
                 <ds:Modulus>
                 34ixWfBQd6zGplCi9vlmMFokZ7BYdWVWk82NxtejMv/2zeFbLUs6eNI3gMvv7
                 vj9JClNW9nD8VFMlh04chaNXRtqgdvY2JQ8Bzhu86F8cfcy6RFWuQ==</ds:Mo


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                               Şubat 2023

Versiyon : 2.3                                                                    Sayfa 9 / 23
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

2.3.7 biletNo

biletNo                                            Bilet Numarası
Diyagram
Kardinalite               Zorunlu(1)
                          Kara ve deniz yolu ile şehirlerarası veya uluslararası yolcu
Açıklama                  taşımacılığı işi ile iştigal eden mükellefler; elektronik ortamda
                          düzenleyecekleri bilet ve yolcu listelerinde, seri ve sıra
                          numarası yerine 3 haneli birim kod ve 13 haneli sıra

e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                                    Şubat 2023

Versiyon : 2.3                                                                       Sayfa 10 / 23
                        numarasından oluşan belge numarasını kullanacaklardır. Hava
                        yolu ile yurt içi veya yurt dışı yolcu taşımacılığı işi ile iştigal
                        eden mükellefler ise elektronik ortamda düzenleyecekleri
                        biletlerde, seri-sıra numarası yerine üç haneli birim kod ve on
                        haneli sıra numarası olmak üzere toplam on üç haneden
                        oluşan belge numarasını kullanacaklardır. Birim kodu, belgeyi
                        düzenleyecek birim için belirlenecek alfa nümerik bir koddur.
Kullanım                Alfanumerik
Örnek                   <ebilet:biletNo>AO12012000000001</ebilet:biletNo>


2.3.8 ozetDeger

ozetDeger                                Biletin Özet Değeri
Diyagram
Kardinalite      Zorunlu (1)
                 Düzenlenen mali mühür veya elektronik imza ile imzalanmış e-biletin
Açıklama         özet değeri (hash değeri) bu elemana yazılacaktır. Özet değer SHA256
                 algoritmasına göre oluşturulmalıdır.
Kullanım         Base64
Örnek            <ebilet:ozetDeger>22b995cb7c58a3c4d0629c185efb7bb2f37b074a66cd21c66fac74
                 999740b1de</ebilet:ozetDeger>

2.3.9 duzenlemeTarihi

duzenlemeTarihi                                 Biletin Düzenleme Tarihi
Diyagram
Kardinalite             Zorunlu (1)
Açıklama                Bu elemana elektronik biletin düzenleme tarihi yazılacaktır.
Kullanım                Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                   <ebilet:duzenlenmeTarihi>2012-06-12</ebilet:duzenlenmeTarihi>


2.3.10 seferZamani

seferZamani                             Sefer Zamanı

Diyagram

Kardinalite             Zorunlu (1)
                        Bu elemana biletin sefer zamanı tarih, saat, dakika ve saniye
Açıklama                olarak yazılacaktır. Açık bilet düzenlenmesi durumunda bu
                        elemana “1111-11-11T11:11:11”
Kullanım                YYY-MM-DDTHH:MM:SS
Örnek                   <ebilet:seferZamani>2012-06-17T09:30:00</ebilet:seferZamani>

e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                               Şubat 2023

Versiyon : 2.3                                                                  Sayfa 11 / 23
2.3.11 odemeSekli

odemeSekli                                 Ödeme Şekli

Diyagram

Kardinalite       Zorunlu (1)
                  Bu elemana biletin ödeme türüne uygun değer yazılacaktır.
Açıklama          Bu değerler banka kartı, bedelsiz, kredi kartı, puan, mahsup,
                  mahsup puan, nakit, pass, promosyon, ulaşım kartı ve diğerdir.
Kullanım          "BANKAKARTI","BEDELSIZ","KREDIKARTI","PUAN", "MAHSUP",
                  "MAHSUPPUAN",”NAKIT","PASS","PROMOSYON","ULASIMKARTI”
                  ,"DIGER"
Örnek             <ebilet:odemeSekli>NAKIT</ebilet:odemeSekli>


2.3.12 tutar

Tutar                                      Bilet Tutarı

Diyagram

Kardinalite       Zorunlu (1)
Açıklama          Bu elemana KDV hariç bilet bedeli yazılacaktır.
Kullanım          Numerik
Örnek             <ebilet:tutar>30</ebilet:tutar>


2.3.13 kdv

Kdv                                     Katma Değer Vergisi

Diyagram

Kardinalite           Zorunlu (1)
Açıklama              Bu elemana Katma Değer Vergisi tutarı yazılacaktır.
Kullanım              Numerik
Örnek                 <ebilet:kdv>5.40</ebilet:kdv>


2.3.14 giderGosteren

giderGosteren                           Gider/İndirim Gösterecek Mükellef

Diyagram

Kardinalite           Seçimlik (0..1)

e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                          Şubat 2023

Versiyon : 2.3                                                              Sayfa 12 / 23
                         Bu elemanda bilet bedelini gider gösterecek veya indirime
Açıklama
                         konu edecek mükellefe ait vkn, tckn bilgileri yazılacaktır.
Kullanım                 vkn: vergi kimlik numarası
                         tckn: Türkiye Cumhuriyeti kimlik numarası
Örnek                    <ebilet:giderGosteren>
                                 <ebilet:vkn>1234567890</ebilet:vkn>
                         </ebilet:giderGosteren>

2.3.15 hizmetinNevi

hizmetinNevi                               Yapılan işin konusunu oluşturan hizmet.


Diyagram


Kardinalite      Seçimlik (0..1)
                 Bu alana yapılan işin konusunu oluşturan hizmetin türü ve açıklaması
Açıklama
                 yazılacaktır.
Kullanım         tur: hizmetin türüne uygun olan değerlerden biri (SEYAHAT, BAGAJ,
                 CEZA, IPTALDEGISIKLIKTAZMINATI, CEZA, YEMEK, KOLTUKSECIMI,
                 DIGER)
                 aciklama: hizmetin açıklaması
                 Tür olarak DIGER alanı yazılmışsa açıklama alanı boş olamaz.
Örnek            <ebilet:hizmetinNevi>
                         <ebilet:tur>SEYAHAT</ebilet:tur>
                         <ebilet:aciklama>Seyahat hizmeti alınmıştır</ebilet:aciklama>
                 </ebilet:hizmetinNevi >

2.3.16 biletUrl

biletUrl                                          Bilet URL
Kardinalite              Zorunlu (1)
                         Rapor içerisinde yer alan her bir e-Biletin .pdf dosyasına
Açıklama
                         ulaşılabilecek URL bilgisidir.
Kullanım                 Alfa nümerik (en fazla 255 karakter)
Örnek                    <biletUrl>…</biletUrl>


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                                      Şubat 2023

Versiyon : 2.3                                                                       Sayfa 13 / 23
2.3.17 biletIptal

biletIptal                            İptal Bilet Bilgileri


Diyagram


Kardinalite           Seçimlik (0..n)
                      Bu elemanda düzenlendikten sonra çeşitli nedenlerle iptal
Açıklama
                      edilen biletlere ilişkin bilgilere yer verilecektir.
Kullanım              biletNo: İptal edilen biletin numarası
                      iptalZamani: bilet iptalinin yapıldığı tarih, saat ve dakika bilgisi
                      tutar: İptal edilen bilet tutarı (KDV hariç)
                      kdv: Katma Değer Vergisi Tutarı.

Örnek                 <ebilet:biletIptal>
                               <ebilet:biletNo> AO12012000000001</ebilet:biletNo>
                               <ebilet:iptalZamani>2012-06-12T09:30:00</ebilet:iptalZamani>
                               <ebilet:tutar>100</ebilet:tutar>
                               <ebilet:kdv>18</ebilet:kdv>
                      </ebilet:biletIptal>


    3 Elektronik Bilet Raporunun Hazırlanması

       Elektronik Bilet Raporu XML dosyası, Elektronik Bilet Raporu Veri Formatı
        bölümünde anlatılan kurallara uygun olarak oluşturulmalıdır.

       Elektronik Bilet Raporu XML dosyası, UTF-8 dil kodlaması ile oluşturulmalıdır.
        XML dosyası <?xml version="1.0" encoding="UTF-8"?> ile başlamalıdır.

       Elektronik Bilet Raporu XML dosyasının “ebilet:baslik” elamanı içerisindeki
        “ds:Signature” elemanı Elektronik Bilet Raporu XML dosyasının imza veya
        mali mühür bilgilerini içermelidir.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                              Şubat 2023

Versiyon : 2.3                                                                  Sayfa 14 / 23
       Mühürleme veya imzalama işleminde asgari olarak XAdES-BES yöntemi
        kullanılmalıdır. İstenilmesi durumunda XAdES-T, XAdES-A gibi daha çok bilgi
        içeren yöntemler kullanabilirler. XAdES imzalama “enveloped” yöntemi ile
        olmalıdır. İmzalama işlemi zaman damgalı olarak yapılmalıdır.


       Elektronik Bilet Uygulaması kapsamında Başkanlığa gönderilecek dosyalara
        Paket denilmektedir. Elektronik Bilet Raporu XML dosyasının ZIP formatı ile
        sıkıştırılması sonucunda Paket elde edilecektir. ZIP dosyası içinde aynı isimde
        XML formatında elektronik bilet raporu bulunmalıdır. ZIPlenmiş dosyanın
        boyutu en fazla 5 MB olmalıdır.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                         Şubat 2023

Versiyon : 2.3                                                            Sayfa 15 / 23
       Paketlerin isimlendirilmesinde Gelir İdaresi Başkanlığının ön gördüğü standart
        kullanılmalıdır. Bu standart VKN/TCKN-YYYYAA-EB-000000.zip şeklindedir.
        VKN vergi kimlik numarasını, TCKN Türkiye Cumhuriyeti Kimlik Numarasını,
        YYYY yıl bilgisini, AA ay bilgisini, EB elektronik bilet kısaltmasını temsil
        etmektedir. Dosya isimlendirmede kullanılan VKN/TCKN elektronik bileti
        kanunen düzenlemekte olan kuruma ait olmalıdır. Bu isimlendirme
        standartlarına uygun olarak oluşturulmamış elektronik bilet paketleri kabul
        edilmeyecektir. Şekil 3’te öngörülen standarda uygun olarak oluşturulmuş bir
        paket örneği verilmiştir:


                                      Şekil 3 Paket Adlandırması


       Elektronik bilet raporu Gelir İdaresi Başkanlığının ön gördüğü hususlar dikkate
        alınarak bölünebilmekte, parçalı yüklenebilmektedir. Parçalı yükleme tercih
        edilmeyecekse        dosya   ismi   VKN/TCKN-YYYYAA-EB-000000.zip       şekilde
        olmalıdır. Parçalı yükleme tercih edilecekse dosya isimlendirmeleri aşağıdaki
        şekilde olmalıdır.

                 VKN/TCKN-YYYYAA-EB-000001.zip

                 VKN/TCKN-YYYYAA-EB-000002. zip

                 .

                 .

                 .

e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                         Şubat 2023

Versiyon : 2.3                                                            Sayfa 16 / 23
                 .

        Örneğin: 1234567890-201512-EB-000001. zip

                     1234567890-201512-EB-000002. Zip

        Bu isimlendirme standartlarının dışındaki elektronik bilet raporu paketleri
        kabul edilmeyecektir. Aynı ayda hem 000000 ile biten paket hem de 000001
        ile biten paket gönderilmesine izin verilmez. Parçalı yüklemelerde bir önceki
        parça gönderilmeden bir sonraki parçanın gönderilmesine izin verilmez.
        Örneğin: 1234567890-201512-EB-000001.zip dosyası GIB’e gönderilmeden
        1234567890-201512-EB-000002.zip dosyasının gönderilmesine izin verilmez.
        Yeni tebliğe göre elektronik bilet paketleri aylık yüklenmektedir. Yüklenen
        paketler isteğe göre parçalara bölünüp zorunlu yükleme tarihinden önce
        yüklenebilir. Örneğin bilet paketleri gün bazında yüklenmek istenirse aylık
        bilet verileri 30 pakete bölünebilir. Ayın 1’ine ait bilet verileri sonraki gün
        paketlenip gönderilebilir. Diğer ayın 15 ine kadar gönderilmesi gereken
        paketler aynı yöntemle yüklenebilir. Yeni sistem günlük yükleme noktasında
        herhangi bir kısıt getirmemektedir. Sisteme yüklenmiş (başarı ile işlenmiş
        veya işlenmekte olan veya kuyrukta bekleyen) bir paket ile aynı paket
        numarasına sahip başka bir paket sisteme yüklenemez. Bu isimlendirme
        standardı ile başarı ile yüklenen bir paketin bir daha yüklenmesine izin
        verilmez.

       Paket adındaki VKN/TCKN özel entegratör yöntemi kullanmayanlar için SOAP
        mesajını imzalayan VKN/TCKN ile aynı olmalıdır. Özel entegratör aracılığıyla
        uygulamadan faydalananlar için SOAP mesajını imzalayan VKN/TCKN özel
        entegratörün olabilir.

       Sonraki döneme (YYYYAA) ait bir paket önceki dönem yüklenmeden
        gönderilemez.

       Paketin adında geçen belge türü ile XML içindeki başlığın uyumlu olması
        gerekir. Başlıkta BILET türü varsa paket adında EB olmalıdır.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                         Şubat 2023

Versiyon : 2.3                                                            Sayfa 17 / 23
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

       Başlığın içindeki VKN/TCKN ile paket adındaki VKN/TCKN aynı olmalıdır.

       Paketi hangi VKN/TCKN göndermişse içindeki XML içindeki imzanın da sahibi
        o VKN/TCKN olmalıdır.


    4 Elektronik Bilet Raporu Paketinin Başkanlığa Yüklenmesi

https://portal.ebelge.gov.tr/ebilet/ adresinden Elektronik Bilet Uygulaması giriş
sayfasına gidilir.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                           Şubat 2023

Versiyon : 2.3                                                            Sayfa 18 / 23
                           Şekil 4 Elektronik Bilet Uygulaması Giriş Sayfası

“Başla” düğmesine basılarak oturum kodu alma işlemi gerçekleşir. Akıllı kartın türü
ve akıllı kart şifresi girilerek ”Tamam” düğmesine basılır.


                       Şekil 5 Akıllı Kart Türünün Seçilmesi ve Şifrenin Girilmesi

Kullanılacak sertifika seçilir ve “Tamam” düğmesine basılır.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                                   Şubat 2023

Versiyon : 2.3                                                                       Sayfa 19 / 23
                               Şekil 6 Sertifika Seçim İşlemi

Sisteme giriş için “İmzala” düğmesine basılır.


                              Şekil 7 Sisteme Giriş İçin İmzalama İşlemi

Giriş yaptıktan sonra Elektronik Bilet Uygulaması Ana Sayfası ekrana gelecektir.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                         Şubat 2023

Versiyon : 2.3                                                             Sayfa 20 / 23
                        Şekil 8 Elektronik Bilet Uygulaması Ana Sayfası

Elektronik Bilet Uygulaması ana sayfasından “Paket Yükle” menüsü seçilerek
hazırlanan Elektronik Bilet Raporu Paketi yükleme işlemi gerçekleştirilir.


                     Şekil 9 Elektronik Bilet Raporu Paketi Yükleme İşlemi

Paket yükleme işleminin başarılı bir biçimde gerçekleşmesi halinde sistem tarafından
bir işlem numarası verilir.

e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                           Şubat 2023

Versiyon : 2.3                                                               Sayfa 21 / 23
                       Şekil 10 Paket Yükleme İşleminin Başarılı Olması

Paketin durumu “Paket Listesi” menüsünden de takip edilebilir.


                               Şekil 11 Paket Listeleme Ekranı


Elektronik bilet raporları web servis yöntemi ile de Gelir İdaresi Başkanlığı’na
yüklenebilmektedir. Web servis yöntemi ile yükleme işleminin teknik detayları
http://www.ebelge.gov.tr/dosyalar/ebilet/e-BiletWebserviceKilavuzu.pdf
kılavuzunda yer almaktadır.


    5    Raporlama Süresi
e-Bilet izni alan mükellefler ve e-Bilet hizmeti verme konusunda Başkanlıktan izin
alan özel entegratörler; elektronik ortamda oluşturdukları biletlere ilişkin olarak, bu
kılavuzda açıklanan veri formatı ve standardına uygun olarak en çok aylık dönemler
itibariyle hazırlayacakları “e-Bilet Raporlarını", ait olduğu ayı takip eden ayın 15 inci
günü saat 24:00’e kadar elektronik sertifika ile zaman damgalı olarak imzalamak ve
Başkanlık sistemine yüklemek zorundadırlar.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                           Şubat 2023

Versiyon : 2.3                                                              Sayfa 22 / 23
    6 e-Bilet Standardı


e-Bilet uygulamasında kullanılan elektronik belge formatı, üzerinde NES / Mali Mühür
taşımaya, belge üzerinde doğrulamaya, görüntülemeye, istenen işlenebilir veri
formatını taşımaya ve kâğıt baskı almaya imkân veren genel tanınırlığa sahip bir
format olmalıdır. Format olarak PDF kullanılıyorsa PADES standardı kullanılarak mali
mühür/ NES ile imzalanmalıdır.

e-Biletin alıcıya elektronik ortamda iletilmesi durumunda ileti mesajında elektronik
belgenin görüntülenmesinin, imza/mühür doğrulamasının ve gerektiğinde kağıt çıktı
alınmasının nasıl yapılacağına dair bilgi verilmelidir.

e-Biletin alıcıya kağıt ortamda iletilmesi durumunda, alıcıya verilen kağıt çıktı
üzerinde okunacak format ve standartta, söz konusu biletin elektronik ortamda da
hangi platformdan indirilebileceği hakkında bilgiye de yer verilmelidir.


e-Bilet Raporu Teknik Kılavuzu (Karayolu/Denizyolu)                         Şubat 2023

Versiyon : 2.3                                                             Sayfa 23 / 23
