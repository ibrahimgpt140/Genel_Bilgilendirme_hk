---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/ebilet/e-Bilet_Raporu_Teknik_Kilavuzu_(Etkinlik)_V.1.3.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 28
sha256: 8b40aed68ee03f16d7f9f8d8e11cad7930cc6f41470f64d918324d0f32ea0967
boyut_bayt: 1371639
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-BİLET RAPORU TEKNİK KILAVUZU
                                  (ETKİNLİK)


                                      ŞUBAT 2023
                                            ANKARA


                             GELİR İDARESİ BAŞKANLIĞI
e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                         Şubat 2023
Versiyon : 1.3
               Uygulama ve Veri Yönetimi Daire Başkanlığı (III)   Sayfa 1 / 28
 Versiyon        Yayım      Eklenen/Silinen/Değişen Bölüm                    Açıklama
                 Tarihi
 1.0         21.07.2017                       -                    Kılavuzun ilk yayım tarihi.
                                                                   Diğer vergiler ile ilgili
 1.1         08.08.2017                       -
                                                                   açıklamalar düzeltilmiştir.
                                                                   Raporlamanın süresine ilişkin
                           5. Raporlama Süresi
                                                                   madde eklenmiştir. Sinema e-
             30.09.2020    6. Sinema e-Bilet Uygulaması Yeni
 1.2                                                               Bilet Uygulaması Yeni Nesil ÖKC
                           Nesil ÖKC Entegrasyonu ve Eğlence
                                                                   Entegrasyonu ve Eğlence
                           Vergisi
                                                                   Vergisi maddesi eklenmiştir.
                                                                   e-Biletin görüntülenebilmesi
             27.02.2023    “2.3.18 biletUrl Bilgisi” başlıklı
 1.3                                                               için URL Bilgisi eklenmiş ve
                           bölüm eklenmiştir.
                                                                   zorunlu hale getirilmiştir.
             27.02.2023    “7. e-Bilet Standardı” başlıklı bölüm   e-Bilet standardı hakkında
 1.3
                           eklenmiştir.                            açıklamalar eklenmiştir.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                              Şubat 2023
Versiyon : 1.3                                                                        Sayfa 2 / 28
İÇİNDEKİLER

1      Giriş .......................................................................................................................................... 5

2      Elektronik Bilet Raporu Veri Formatı......................................................................................... 6

    2.1 XSD Gösterimi ...................................................................................................... 6

    2.2 Elektronik Bilet Raporu Elemanları ...................................................................... 8

    2.3 Elektronik Bilet Raporu Elemanları-Detay ........................................................... 9

       2.3.1 gonderen.................................................................................................................. 9

       2.3.2 baslangicTarihi ......................................................................................................... 9

       2.3.3 bitisTarihi ................................................................................................................. 9

       2.3.4 versiyon.................................................................................................................. 10

       2.3.5 uuid …………………………………………………………………………………………………………………..10

       2.3.6 Signature ................................................................................................................ 10

       2.3.7 biletNo ................................................................................................................... 13

       2.3.8 ozetDeger............................................................................................................... 14

       2.3.9 duzenlemeTarihi .................................................................................................... 14

       2.3.10 etkinlik zamanı ..................................................................................................... 15

       2.3.11 odemeSekli .......................................................................................................... 15

       2.3.12 tutar ..................................................................................................................... 15

       2.3.13 digerVergiler ........................................................................................................ 16

       2.3.14 kdv …………………………………………………………………………………………………………………..16

       2.3.15 giderGosteren ...................................................................................................... 16

       2.3.16 Yer …………………………………………………………………………………………………………………..17

       2.3.17 organizator........................................................................................................... 17

       2.3.18 biletUrl ................................................................................................................. 18

       2.3.19 biletIptal ............................................................................................................... 18


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                                                                            Şubat 2023
Versiyon : 1.3                                                                                                                       Sayfa 3 / 28
3    Elektronik Bilet Raporunun Hazırlanması ................................................................................ 18

4    Elektronik Bilet Raporu Paketinin Başkanlığa Yüklenmesi ....................................................... 22

5    Raporlama Süresi .................................................................................................................... 26

6    Sinema e-Bilet Uygulaması Yeni Nesil ÖKC Entegrasyonu ve Eğlence Vergisi .......................... 27

7    e-Bilet Standardı ..................................................................................................................... 28


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                                                                   Şubat 2023
Versiyon : 1.3                                                                                                              Sayfa 4 / 28
    1 Giriş


Bu kılavuz, 509 Sıra No.lu Vergi Usul Kanunu Genel Tebliğinin “IV.7. e-Bilet
Uygulaması” başlıklı bölümünde belirtilen elektronik bilet raporlarının, belirlenen veri
formatı ve standardına uygun olarak hazırlanması ve ilgili raporun Gelir İdaresi
Başkanlığı sistemine yüklenmesi süreçlerini açıklamak amacıyla hazırlanmıştır.


Kılavuzlarda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup
Language - Genişletilebilir İşaretleme Dili) ve ilgili diğer kavramlar hakkında temel
düzeyde bilgi sahibi olunması gerekmektedir.


Kılavuzlarda verilen örnekler, şema yapısında yer alan elemanların kullanımını ifade
etmek amacıyla hazırlanmış örnek niteliğinde olup raporlamada elemanların kullanımı
bakımından bağlayıcı değildir.


Elektronik biletlere ilişkin raporların ilgili kurallara göre hazırlanıp Başkanlık sistemine
iletilmiş olması, elektronik biletlerin muhafazası ve ibrazı ödevlerini ortadan
kaldırmamaktadır.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                       Şubat 2023
Versiyon : 1.3                                                                  Sayfa 5 / 28
    2 Elektronik Bilet Raporu Veri Formatı


Elektronik Bilet Uygulaması kapsamında üretilen elektronik biletlere ait belli bilgilerin
günlük rapor şeklinde oluşturulması, rapor formatında bulunan elemanların kullanım
şeklinin açıklanması, XSD (XML Schema Definition- XML Şema Gösterimi),
elemanlarının tanımlaması, kardinaliteleri hakkında bilgi verilmesi ve örnek kullanım
şekillerinin gösterilmesi bu bölümde açıklanmıştır.


Bu bölümde e-Bilet paketinde yer alan e-bilet raporuna ilişkin her bir eleman
açıklanırken aşağıdaki tablo yapısı kullanılmıştır.


 [Eleman: Adı]                                [Eleman: Tanımı]
 Diyagram               Bu satırda anlatılan elemanın diyagramı sunulmaktadır.
 Kardinalite            Bu bölümde elemanın kardinalitesi sunulmaktadır.
                        Kardinaliteler aşağıdaki şekilde olabilir:
                         Zorunlu(1): Eleman zorunlu ve mutlaka bir tane bulunmak
                         zorundadır.
                         Zorunlu(1..n): Eleman zorunlu ve en az bir tane bulunmak
                         zorundadır. Eleman birden fazla tekrarlayabilir.
                         Seçimli(0..1): Eleman seçimlidir ve en çok bir tane
                         bulunabilir.
                         Seçimli(0..n): Eleman seçimlidir ve birden fazla
                         tekrarlayabilir.
 Açıklama               Elemanın ne amaçla kullanıldığı bu bölümde açıklanmaktadır.
 Kullanım               Elemanın nasıl kullanılacağı, diğer elemanlar arasındaki
                        ilişkiler, elemanın veri tipi, elemandaki kısıtlar detaylı olarak
                        bu bölümde açıklanır.
 Örnek                  Eleman için bir veya daha çok XML örneği bu bölümde
                        sunulmaktadır.
                                    Şekil 1 Tablo Yapısı

    2.1 XSD Gösterimi

Elektronik bilet raporunun ana elemanlarını raporun başlık bilgilerinin gösterildiği
“baslik” elemanı, düzenlenen biletlere ait bilgilerin gösterildiği “bilet” elemanı ve
düzenlendikten sonra iptal edilen biletlere ait bilgilerin gösterildiği “biletIptal”


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                      Şubat 2023
Versiyon : 1.3                                                                Sayfa 6 / 28
elemanı oluşturmaktadır. e-Bilet paketinde yer alan e-bilet raporuna ait XSD şemasının
elemanlarının gösterimi aşağıdaki gibidir.


                      Şekil 2 Elektronik Bilet Raporu XML Şema Gösterimi


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                  Şubat 2023
Versiyon : 1.3                                                             Sayfa 7 / 28
    2.2 Elektronik Bilet Raporu Elemanları

Elektronik bilet raporuna ait XSD şemasında yer alan elemanların içeriğine ilişkin
açıklamalar, aşağıdaki tabloda yer almaktadır.

  No             Eleman Adı                                           İçerik
       baslik
   1   gonderen                       Raporu Gönderen Mükellef
   2   baslangicTarihi                Raporun Başlangıç Tarihi
   3   bitisTarihi                    Raporun Bitiş Tarihi
   4   version                        Raporun Versiyon Numarası
   5   uuid                           Evrensel Tekil Tanımlama Numarası (GUID Formatı)
   6   Signature                      Mali Mühür veya Güvenli Elektronik İmza
       bilet
   7   biletNo                        Bilet Numarası
   8   ozetDeger                      Biletin Hash Değeri
   9   duzenlemeTarihi                Raporun Düzenlenme Tarihi
  10   odemeSekli                     Biletin Ödeme Şekli
  11   tutar                          Bilet Tutarı
  12   kdv                            Katma Değer Vergisi
  13   giderGosteren                  Bilet Tutarını Gider/İndirim Gösterecek Mükellef
  14   hizmetinNevi                   Yapılan işin konusunu oluşturan hizmet.
  15   etkinlik zamanı                Ekinliğin yapılacağı tarih ve saat bilgisi
  16   yer                            Etkinliğin yapılacağı yer bilgisi
  17   organizatör                    Etkinliği düzenleyen bilgisi yazılır
  18   digerVergiler                  Kdv dışındaki diğer vergi detayları yazılır.
  19   biletUrl                       e-Biletin .pdf dosyasına ulaşılabilecek URL bilgisidir.
       biletIptal
  20   biletNo                        İptal Edilen Biletin Numarası
  21   iptalZamani                    İptal Zamanı
  22   tutar                          İptal Edilen Bilet Tutarı
  23   Kdv                            İptal Edilen Biletin KDV’si


Tabloda yer alan ana elemanların her birine ait açıklamalar izleyen bölümde
yapılacaktır. Açıklama yöntemi olarak öncelikle elemanın adı, açıklaması, kullanım şekli
ve örneklere yer verilmiştir.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                                Şubat 2023
Versiyon : 1.3                                                                          Sayfa 8 / 28
          2.3 Elektronik Bilet Raporu Elemanları-Detay

2.3.1 gonderen

 gonderen                                 Raporu Gönderen Mükellef

 Diyagram

 Kardinalite       Zorunlu(1)
                   Raporu gönderen mükellefe ait vergi kimlik numarası(vkn) veya
                   T.C.
 Açıklama
                   kimlik numarası(tckn) bu elemana ait alt elemanlara yazılacaktır.

 Kullanım          vkn: Vergi kimlik numarası
                   tckn: Türkiye Cumhuriyeti kimlik numarası
 Örnek             <ebilet:vkn>1234567890</ebilet:vkn>


2.3.2 baslangicTarihi

 baslangicTarihi                          Raporun Başlangıç Tarihi
 Diyagram
 Kardinalite       Zorunlu(1)
 Açıklama          Bu elemana raporlama döneminin başlangıç tarihi yazılacaktır.
 Kullanım          Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek             <ebilet:baslangicTarihi>2016-12-12</ebilet:baslangicTarihi>


2.3.3 bitisTarihi

 bitisTarihi                                      Raporun Bitiş Tarihi
 Diyagram
 Kardinalite             Zorunlu (1)
 Açıklama                Bu elemana raporlama döneminin bitiş tarihi yazılacaktır.
 Kullanım                Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                   <ebilet:bitisTarihi>2016-12-12</ebilet:bitisTarihi>


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                        Şubat 2023
Versiyon : 1.3                                                                   Sayfa 9 / 28
2.3.4 versiyon

 versiyon                                                              Versiyon Numarası
 Diyagram
 Kardinalite                    Zorunlu(1)
 Açıklama                       Rapor belgesinin versiyon numarası yazılacaktır.Bu değer “1.0” dır.
 Kullanım                       1.0
 Örnek                          <ebilet:versiyon>1.0</ebilet:versiyon>


2.3.5 uuid

 UUID                                                                  Evrensel Tekil Tanımlama Numarası
 Diyagram
 Kardinalite                    Zorunlu (1)
                                Evrensel Tekil Tanımlama Numarası (ETTN), düzenlenen
                                raporun evrensel eşsizliğini sağlayan numaradır. Bu numara
 Açıklama
                                rapor düzenleyen tarafından standartlara uygun olarak
                                üretilip kullanılacaktır.
 Kullanım                       GUID formatı
 Örnek                          <ebilet:uuid>8FB13EBF-C958-4C8E-8E0F-317332AD7610</ebilet:uuid>


2.3.6 Signature

 Imza                                                         Mali Mühür / e-İmza


 Diyagram


 Kardinalite     Zorunlu (1)
 Açıklama        Bu elemanda Mali Mühür veya e-İmza bilgileri bulunacaktır.
 Kullanım        XAdES-A yöntemi “enveloped” tekniği XML imza kullanılacaktır.
                 <ds:Signature xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> Id="Signature-Id-2690ed74-ff9e-
 Örnek           4193-a022-ed169b133533">
                 <ds:SignedInfo xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> > <ds:CanonicalizationMethod
                 Algorithm="http://www.w3.org/TR/2001/REC-xml-c14n-20010315"                <http://www.w3.org/TR/2001/REC-xml-c14n-20010315>
                 xmlns:ds="http://www.w3.org/2000/09/xmldsig#"      <http://www.w3.org/2000/09/xmldsig#>       />            <ds:SignatureMethod
                 Algorithm="http://www.w3.org/2001/04/xmldsig-more#rsa-sha256"            <http://www.w3.org/2001/04/xmldsig-more#rsa-sha256>
                 xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> />            <ds:Reference Id="Reference-Id-
                 1f28827b-f0db-4894-9257-2713293ca168"


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                                                                      Şubat 2023
Versiyon : 1.3                                                                                                               Sayfa 10 / 28
                        Type="http://uri.etsi.org/01903#SignedProperties" <http://uri.etsi.org/01903#SignedProperties>          URI="#Signed-Properties-Id-
                 c1ad17e9-dbe7-4e0d-8c54-aa03802d8948" xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> >
                 <ds:DigestMethod Algorithm="http://www.w3.org/2001/04/xmlenc#sha256" <http://www.w3.org/2001/04/xmlenc#sha256>
                     xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> />
                        <ds:DigestValue xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                          >lkC+dyl8arHX98EsRs5Df1UFDmxV3ZJkpt7GYuxKy9M=</ds:DigestValue>
                     </ds:Reference>
                     <ds:Reference Id="Reference-Id-ca9d42d2-bd7e-4065-a32d-a35e7f741ccf" URI=""
                        xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> >
                        <ds:Transforms xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> >
                          <ds:Transform                                              Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-signature"
                 <http://www.w3.org/2000/09/xmldsig#enveloped-signature>
                            xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> />
                        </ds:Transforms>
                        <ds:DigestMethod Algorithm="http://www.w3.org/2001/04/xmlenc#sha256" <http://www.w3.org/2001/04/xmlenc#sha256>
                          xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> />
                        <ds:DigestValue xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                          >giz5sZcKBoM+L63n2DkirTioBgnt52ap7Y1T92ZnpyE=</ds:DigestValue>
                     </ds:Reference>
                   </ds:SignedInfo>
                   <ds:SignatureValue Id="Signature-Value-Id-986af844-c7ac-496b-949e-23adc1c46306"
                     xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> >WyO..==</ds:SignatureValue>
                   <ds:KeyInfo xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> >
                     <ds:X509Data xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> >
                        <ds:X509Certificate xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                          >MII..=</ds:X509Certificate>
                     </ds:X509Data>
                     <ds:KeyValue xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> >
                        <ds:RSAKeyValue xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> >
                          <ds:Modulus>AIu..</ds:Modulus>
                          <ds:Exponent>AQAB</ds:Exponent>
                        </ds:RSAKeyValue>
                     </ds:KeyValue>
                   </ds:KeyInfo>
                   <ds:Object Id="Object-Id-6ef4abdf-71b3-4c42-847b-dcb236ec17f3"
                     xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> >
                     <xades:QualifyingProperties xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                        Target="#Signature-Id-2690ed74-ff9e-4193-a022-ed169b133533">
                        <xades:SignedProperties Id="Signed-Properties-Id-c1ad17e9-dbe7-4e0d-8c54-aa03802d8948"
                          xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                          <xades:SignedSignatureProperties xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                            <xades:SigningTime xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                              >2016-12-12T13:39:09.910+03:00</xades:SigningTime>
                            <xades:SigningCertificate xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                              <xades:Cert xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                 <xades:CertDigest xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                   <ds:DigestMethod                                               Algorithm="http://www.w3.org/2001/04/xmlenc#sha256"
                 <http://www.w3.org/2001/04/xmlenc#sha256>
                                     xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> />
                                   <ds:DigestValue xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                                     >LzZQlXX51g0CNrTsMOqDGwuQk5f/Z1GKW36+ub9dUL4=</ds:DigestValue>
                                 </xades:CertDigest>
                                 <xades:IssuerSerial xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                   <ds:X509IssuerName xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                                     >CN=Mali Mühür Elektronik Sertifika Hizmet Sağlayıcısı - Sürüm
                                     1,C=TR</ds:X509IssuerName>
                                   <ds:X509SerialNumber xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                                     >53147860337847028</ds:X509SerialNumber>
                                 </xades:IssuerSerial>
                              </xades:Cert>
                            </xades:SigningCertificate>
                            <xades:SignerRole xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                              <xades:ClaimedRoles xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                 <xades:ClaimedRole xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                   >Supplier</xades:ClaimedRole>
                              </xades:ClaimedRoles>
                            </xades:SignerRole>
                          </xades:SignedSignatureProperties>
                          <xades:SignedDataObjectProperties xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                            <xades:DataObjectFormat
                              ObjectReference="#Reference-Id-ca9d42d2-bd7e-4065-a32d-a35e7f741ccf"
                              xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                              <xades:MimeType xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                 >text/xml</xades:MimeType>
                            </xades:DataObjectFormat>
                          </xades:SignedDataObjectProperties>
                        </xades:SignedProperties>
                        <xades:UnsignedProperties xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                          <xades:UnsignedSignatureProperties xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                            <xades:SignatureTimeStamp
                              Id="SignatureTimeStamp-Id-7b695c33-aaf4-4f19-b308-8cec90af0192"
                              xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                              <xades:EncapsulatedTimeStamp xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                 >MIIK...</xades:EncapsulatedTimeStamp>
                            </xades:SignatureTimeStamp>
                            <xades141:TimeStampValidationData
                              xmlns:xades141="http://uri.etsi.org/01903/v1.4.1#" <http://uri.etsi.org/01903/v1.4.1#>
                              URI="#SignatureTimeStamp-Id-7b695c33-aaf4-4f19-b308-8cec90af0192">
                              <xades:CertificateValues xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                 <xades:EncapsulatedX509Certificate
                                   Encoding="http://uri.etsi.org/01903/v1.2.2#DER" <http://uri.etsi.org/01903/v1.2.2#DER>
                                   xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                                                                               Şubat 2023
Versiyon : 1.3                                                                                                                       Sayfa 11 / 28
                           >MIIEUD</xades:EncapsulatedX509Certificate>
                       </xades:CertificateValues>
                       <xades:RevocationValues xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                         <xades:CRLValues xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                           <xades:EncapsulatedCRLValue
                             Encoding="http://uri.etsi.org/01903/v1.2.2#DER" <http://uri.etsi.org/01903/v1.2.2#DER>
                             xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >MIsd..
                           </xades:EncapsulatedCRLValue>
                         </xades:CRLValues>
                       </xades:RevocationValues>
                     </xades141:TimeStampValidationData>
                     <xades:CompleteCertificateRefs xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                       <xades:CertRefs xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                         <xades:Cert xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                           <xades:CertDigest xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                             <ds:DigestMethod
                               Algorithm="http://www.w3.org/2001/04/xmlenc#sha256" <http://www.w3.org/2001/04/xmlenc#sha256>
                               xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> />
                             <ds:DigestValue xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                               >HahC7FsPprk32Ev3+paNoWbNphxz07vXFiYpf67mv+c=</ds:DigestValue>
                           </xades:CertDigest>
                           <xades:IssuerSerial xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                             <ds:X509IssuerName xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                               >CN=KamuSM Kurumsal Kök Sertifika Hizmet Sağlayıcısı - Sürüm
                               1,OU=Kamu Sertifikasyon Merkezi,OU=Ulusal Elektronik ve
                               Kriptoloji Araştırma Enstitüsü - UEKAE,O=Türkiye Bilimsel ve
                               Teknolojik Araştırma Kurumu - TÜBİTAK,L=Gebze -
                               Kocaeli,C=TR</ds:X509IssuerName>
                             <ds:X509SerialNumber
                               xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                               >785462861353</ds:X509SerialNumber>
                           </xades:IssuerSerial>
                         </xades:Cert>
                         <xades:Cert xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                           <xades:CertDigest xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                             <ds:DigestMethod
                               Algorithm="http://www.w3.org/2001/04/xmlenc#sha256" <http://www.w3.org/2001/04/xmlenc#sha256>
                               xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> />
                             <ds:DigestValue xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                               >3Cx5fq0nGgYRePv1VPVqU72/jVRyfXw6iF4gmnPVKqg=</ds:DigestValue>
                           </xades:CertDigest>
                           <xades:IssuerSerial xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                             <ds:X509IssuerName xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                               >CN=KamuSM Kurumsal Kök Sertifika Hizmet Sağlayıcısı - Sürüm
                               1,OU=Kamu Sertifikasyon Merkezi,OU=Ulusal Elektronik ve
                               Kriptoloji Araştırma Enstitüsü - UEKAE,O=Türkiye Bilimsel ve
                               Teknolojik Araştırma Kurumu - TÜBİTAK,L=Gebze -
                               Kocaeli,C=TR</ds:X509IssuerName>
                             <ds:X509SerialNumber
                               xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                               >2</ds:X509SerialNumber>
                           </xades:IssuerSerial>
                         </xades:Cert>
                         <xades:Cert xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                           <xades:CertDigest xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                             <ds:DigestMethod
                               Algorithm="http://www.w3.org/2001/04/xmlenc#sha256" <http://www.w3.org/2001/04/xmlenc#sha256>
                               xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> />
                             <ds:DigestValue xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                               >O/5o6mSQ+0zxTWhKuEyaUITqboyKERzDo/NimMYuRq8=</ds:DigestValue>
                           </xades:CertDigest>
                           <xades:IssuerSerial xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                             <ds:X509IssuerName xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                               >CN=Mali Mühür Elektronik Sertifika Hizmet Sağlayıcısı -
                               Sürüm 1,C=TR</ds:X509IssuerName>
                             <ds:X509SerialNumber
                               xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                               >53917633115909048</ds:X509SerialNumber>
                           </xades:IssuerSerial>
                         </xades:Cert>
                       </xades:CertRefs>
                     </xades:CompleteCertificateRefs>
                     <xades:CompleteRevocationRefs xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                       <xades:CRLRefs xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                         <xades:CRLRef xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                           <xades:DigestAlgAndValue
                             xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                             <ds:DigestMethod
                               Algorithm="http://www.w3.org/2001/04/xmlenc#sha256" <http://www.w3.org/2001/04/xmlenc#sha256>
                               xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> />
                             <ds:DigestValue xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                               >qt3ot3ihExPA1EkcATvnJKzXDwPvXMYI6n6x6IZKybQ=</ds:DigestValue>
                           </xades:DigestAlgAndValue>
                           <xades:CRLIdentifier xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                             <xades:Issuer xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                               >CN=KamuSM Kurumsal Kök Sertifika Hizmet Sağlayıcısı - Sürüm
                               1,OU=Kamu Sertifikasyon Merkezi,OU=Ulusal Elektronik ve
                               Kriptoloji Araştırma Enstitüsü - UEKAE,O=Türkiye Bilimsel ve
                               Teknolojik Araştırma Kurumu - TÜBİTAK,L=Gebze -
                               Kocaeli,C=TR</xades:Issuer>
                             <xades:IssueTime xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                               >2016-06-10T12:40:44.000+03:00</xades:IssueTime>


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                                                                   Şubat 2023
Versiyon : 1.3                                                                                                           Sayfa 12 / 28
                                     <xades:Number xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                       >56</xades:Number>
                                  </xades:CRLIdentifier>
                                </xades:CRLRef>
                              </xades:CRLRefs>
                              <xades:OCSPRefs xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                <xades:OCSPRef xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                  <xades:OCSPIdentifier
                                     xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                     <xades:ResponderID
                                       xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                       <xades:ByKey xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                         >DniRGxHaX0wlW6gev5vYmHEnXmU=</xades:ByKey>
                                     </xades:ResponderID>
                                     <xades:ProducedAt
                                       xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                       >2016-12-12T13:39:23.000+03:00</xades:ProducedAt>
                                  </xades:OCSPIdentifier>
                                  <xades:DigestAlgAndValue
                                     xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                     <ds:DigestMethod
                                       Algorithm="http://www.w3.org/2001/04/xmlenc#sha256" <http://www.w3.org/2001/04/xmlenc#sha256>
                                       xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#> />
                                     <ds:DigestValue xmlns:ds="http://www.w3.org/2000/09/xmldsig#" <http://www.w3.org/2000/09/xmldsig#>
                                       >M7ZsssMs0iCxKiWLd7cKvqwIrqIQmFnrTo2x/g8Etzg=</ds:DigestValue>
                                  </xades:DigestAlgAndValue>
                                </xades:OCSPRef>
                              </xades:OCSPRefs>
                            </xades:CompleteRevocationRefs>
                            <xades:SigAndRefsTimeStamp
                              Id="SigAndRefsTimeStamp-Id-2ccebd42-9895-4b96-b27f-51bc396b6c05"
                              xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                              <xades:EncapsulatedTimeStamp xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                >sd ==</xades:EncapsulatedTimeStamp>
                            </xades:SigAndRefsTimeStamp>
                            <xades:CertificateValues xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                              <xades:EncapsulatedX509Certificate
                                Encoding="http://uri.etsi.org/01903/v1.2.2#DER" <http://uri.etsi.org/01903/v1.2.2#DER>
                                xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                >MII..=</xades:EncapsulatedX509Certificate>
                              <xades:EncapsulatedX509Certificate
                                Encoding="http://uri.etsi.org/01903/v1.2.2#DER" <http://uri.etsi.org/01903/v1.2.2#DER>
                                xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                >MII..=</xades:EncapsulatedX509Certificate>
                            </xades:CertificateValues>
                            <xades:RevocationValues xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                              <xades:CRLValues xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                <xades:EncapsulatedCRLValue
                                  Encoding="http://uri.etsi.org/01903/v1.2.2#DER" <http://uri.etsi.org/01903/v1.2.2#DER>
                                  xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                  >MII..</xades:EncapsulatedCRLValue>
                              </xades:CRLValues>
                              <xades:OCSPValues xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#> >
                                <xades:EncapsulatedOCSPValue
                                  Encoding="http://uri.etsi.org/01903/v1.2.2#DER" <http://uri.etsi.org/01903/v1.2.2#DER>
                                  xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                  >MIII..==</xades:EncapsulatedOCSPValue>
                              </xades:OCSPValues>
                            </xades:RevocationValues>
                            <xades141:ArchiveTimeStamp xmlns:xades141="http://uri.etsi.org/01903/v1.4.1#" <http://uri.etsi.org/01903/v1.4.1#>
                              Id="ArchiveTimeStamp-Id-3946e06c-4821-4f34-98de-fda96c5e08aa">
                              <xades:EncapsulatedTimeStamp xmlns:xades="http://uri.etsi.org/01903/v1.3.2#" <http://uri.etsi.org/01903/v1.3.2#>
                                >MII..==</xades:EncapsulatedTimeStamp>
                            </xades141:ArchiveTimeStamp>
                          </xades:UnsignedSignatureProperties>
                        </xades:UnsignedProperties>
                     </xades:QualifyingProperties>
                   </ds:Object>
                 </ds:Signature>


2.3.7 biletNo

 biletNo                                                                 Bilet Numarası
 Diyagram


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                                                                           Şubat 2023
Versiyon : 1.3                                                                                                                   Sayfa 13 / 28
 Kardinalite            Zorunlu(1)
                        Sinema, tiyatro, konser, spor müsabakası ve benzeri
                        etkinlikler için bilet düzenleyen mükelleflere e-Bilet izni
                        kapsamında düzenlenen belgelerde, seri-sıra numarası
                        yerine 3 haneli birim kodu ve 13 haneli sıra numarasından
                        oluşan belge numarası kullanılır. Birim kodu serbestçe
                        belirlenebilir. Başkanlık bazı birim kodlarının kullanımını
                        yasaklayabileceği gibi bazı işlemler için belirlediği birim
                        kodlarının kullanılmasını zorunlu kılabilir. Belge numarası
                        içerisinde yer alan sıra numarası, 4 karakter yıl ve 9 karakter
 Açıklama               müteselsil numaradan oluşmaktadır. Her bir birim koduna ait
                        sıra numarası kendi içinde oluşturulur ve takip edilir. Sıra
                        numarası içerisinde yer alan 9 karakterlik müteselsil numara,
                        her yılın ilk günü itibariyle "1" rakamından başlatılarak
                        kullanılır. Mükellef bünyesinde aynı belge numarası birden
                        fazla kullanılamaz. Birim kodu, belgeyi düzenleyecek birim
                        için belirlenecek alfa nümerik bir koddur. Mükellefler BİS
                        raporunda yer vermek şartıyla, organizasyon yapıları
                        içerisinde ihtiyaçlarına göre birim kodlarını serbestçe
                        belirleyebileceklerdir
 Kullanım               Alfanumerik
 Örnek                  <ebilet:biletNo>AO12017000000001</ebilet:biletNo>


2.3.8 ozetDeger

 ozetDeger                                  Biletin Özet Değeri
 Diyagram
 Kardinalite     Zorunlu (1)
                 Düzenlenen mali mühür veya elektronik imza ile imzalanmış e-biletin
                 özet değeri (hash değeri) bu elemana yazılacaktır. Özet değer
 Açıklama
                 SHA256
                 algoritmasına göre oluşturulmalıdır.
 Kullanım        Base64
 Örnek           <ebilet:ozetDeger>22b995cb7c58a3c4d0629c185efb7bb2f37b074a66cd21c66fac
                 74999740b1de</ebilet:ozetDeger>

2.3.9 duzenlemeTarihi

 duzenlemeTarihi                                  Biletin Düzenleme Tarihi
 Diyagram


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                     Şubat 2023
Versiyon : 1.3                                                               Sayfa 14 / 28
 Kardinalite            Zorunlu (1)
 Açıklama               Bu elemana elektronik biletin düzenleme tarihi yazılacaktır.
 Kullanım               Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                  <ebilet:duzenlenmeTarihi>2017-07-01</ebilet:duzenlenmeTarihi>


2.3.10 etkinlik zamanı

 etkinlikZamani                          Etkinlik Zamanı

 Diyagram

 Kardinalite            Zorunlu (1)
                        Bu elemana biletin etkinlik zamanı tarih, saat, dakika ve
 Açıklama               saniye olarak yazılacaktır. Açık bilet düzenlenmesi
                        durumunda bu elemana “1111-11-11T11:11:11”
 Kullanım               YYY-MM-DDTHH:MM:SS
 Örnek                  <ebilet:etkinlik zamanı>2017-08-12:30:00</ebilet:etkinlik zamanı >


2.3.11 odemeSekli

 odemeSekli                                 Ödeme Şekli

 Diyagram

 Kardinalite        Zorunlu (1)
                    Bu elemana biletin ödeme türüne uygun değer yazılacaktır.
                    Bu değerler “banka kartı, bedelsiz, kredi kartı, puan, mahsup,
                    mahsup puan, nakit, pass, promosyon, ulaşım kartı ,çoklu ve
 Açıklama
                    diğer”dir. Birden fazla ödeme şekli olduğu durumda “COKLU”,
                    Biletin ödeme öncesi düzenlenmesi yada ödeme yönteminin
                    bilinmemesi durumunda “DIGER” değeri girilmelidir.
 Kullanım           "BANKAKARTI","BEDELSIZ","KREDIKARTI","PUAN", "MAHSUP",
                    "MAHSUPPUAN",”NAKIT","PASS","PROMOSYON","ULASIMKART
                    I”, ”COKLU”,"DIGER"
 Örnek              <ebilet:odemeSekli>NAKIT</ebilet:odemeSekli>


2.3.12 tutar
 Tutar                                      Bilet Tutarı

 Diyagram

 Kardinalite        Zorunlu (1)
 Açıklama           Bu elemana KDV hariç bilet bedeli yazılacaktır.
 Kullanım           Numerik


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                           Şubat 2023
Versiyon : 1.3                                                                    Sayfa 15 / 28
 Örnek              <ebilet:tutar>30</ebilet:tutar>


2.3.13 digerVergiler
 digerVergiler                              Diğer Vergiler


 Diyagram


 Kardinalite        Seçimlik (0..1)
 Açıklama            Bu elemana kdv dışındaki diğer vergi detayları yazılır.
 Kullanım           vergiKodu: Belediyelerce tahsil edilen eğlence vergisi, %75 lik
                    kültür bakanlığı payı varsa 9142 yazılmalıdır.
                    vergiAdi: “Eğlence Vergisi” yazılacaktır. Seçimlidir.
                    yüzde: verginin yüzdesi yazılacaktır. Seçimlidir.
                    tutar: verginin tutarı yazılacaktır.
 Örnek              <digerVergiler>
                        <vergi>
                            <vergiKodu>9142</vergiKodu>
                            <vergiAdi>Eğlence vergisi</vergiAdi>
                            <tutar>500</tutar>
                        </vergi>
                    </digerVergiler>

2.3.14 kdv

 Kdv                                     Katma Değer Vergisi

 Diyagram

 Kardinalite            Zorunlu (1)
 Açıklama               Bu elemana Katma Değer Vergisi tutarı yazılacaktır.
 Kullanım               Numerik
 Örnek                  <ebilet:kdv>5.40</ebilet:kdv>


2.3.15 giderGosteren

 giderGosteren                           Gider/İndirim Gösterecek Mükellef

 Diyagram

 Kardinalite            Seçimlik (0..1)
                        Bu elemanda bilet bedelini gider gösterecek veya indirime
 Açıklama
                        konu edecek mükellefe ait vkn, tckn bilgileri yazılacaktır.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                     Şubat 2023
Versiyon : 1.3                                                               Sayfa 16 / 28
 Kullanım               vkn: vergi kimlik numarası
                        tckn: Türkiye Cumhuriyeti kimlik numarası
 Örnek                  <ebilet:giderGosteren>
                                <ebilet:vkn>1234567890</ebilet:vkn>
                        </ebilet:giderGosteren>


2.3.16 Yer

 yer                                        yer


 Diyagram


 Kardinalite        Seçimlik ()
 Açıklama           Bu elemana etkinlik yeri bilgisinin detaylarını yazılacaktır.
 Kullanım           İlkod: İllerin plaka kodları yazılacaktır
                    Belediye: Belediyenin ismi yazılacaktır.
                    Aciklama: Varsa açıklama yazılır.
 Örnek              <yer>
                             <ilkod>34</ilkod>
                             <belediye>Beyoğlu</belediye>
                             <aciklama>Beyoğlu belediyesi gösteri alanı</aciklama>
                    </yer>

2.3.17 organizator

 Organizatör                                organizator

 Diyagram

 Kardinalite        Seçimlik ()
                    Bu elemana etkinliği düzenleyenin vergi kimlik numarası(vkn)
 Açıklama
                    veya T.C. kimlik numarası(tckn) yazılacaktır.
 Kullanım           vkn: Vergi kimlik numarası
                    tckn: Türkiye Cumhuriyeti kimlik numarası
 Örnek              <ebilet:organizator> 1234567890 </ebilet:organizator>


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                             Şubat 2023
Versiyon : 1.3                                                                       Sayfa 17 / 28
2.3.18 biletUrl

 biletUrl                                       Bilet URL
 Kardinalite             Zorunlu (1)
                         Rapor içerisinde yer alan her bir e-Biletin .pdf dosyasına
 Açıklama
                         ulaşılabilecek URL bilgisidir.
 Kullanım                Alfa nümerik (en fazla 255 karakter)
 Örnek                   <biletUrl>…</biletUrl>


2.3.19 biletIptal

 biletIptal                            İptal Bilet Bilgileri


 Diyagram


 Kardinalite            Seçimlik (0..n)
                        Bu elemanda düzenlendikten sonra çeşitli nedenlerle iptal
 Açıklama
                        edilen biletlere ilişkin bilgilere yer verilecektir.
 Kullanım               biletNo: İptal edilen biletin numarası
                        iptalZamani: bilet iptalinin yapıldığı tarih, saat ve dakika
                        bilgisi tutar: İptal edilen bilet tutarı (KDV hariç)
                        kdv: Katma Değer Vergisi Tutarı.

 Örnek                  <ebilet:biletIptal>
                                 <ebilet:biletNo> AO12012000000001</ebilet:biletNo>
                                 <ebilet:iptalZamani>2012-06-
                        12T09:30:00</ebilet:iptalZamani>
                                 <ebilet:tutar>100</ebilet:tutar>
                                 <ebilet:kdv>18</ebilet:kdv>
                        </ebilet:biletIptal>


    3 Elektronik Bilet Raporunun Hazırlanması

       Elektronik Bilet Raporu XML dosyası, Elektronik Bilet Raporu Veri Formatı
        bölümünde anlatılan kurallara uygun olarak oluşturulmalıdır.

       Elektronik Bilet Raporu XML dosyası, UTF-8 dil kodlaması ile oluşturulmalıdır.
        XML dosyası <?xml version="1.0" encoding="UTF-8"?> ile başlamalıdır.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                        Şubat 2023
Versiyon : 1.3                                                                  Sayfa 18 / 28
       Elektronik Bilet Raporu XML dosyasının “ebilet:baslik” elamanı içerisindeki
        “ds:Signature” elemanı Elektronik Bilet Raporu XML dosyasının imza veya mali
        mühür bilgilerini içermelidir.


        Mühürleme veya imzalama işleminde;
       XAdES-A gibi daha çok bilgi içeren yöntemler kullanılmalıdır. XAdES imzalama
        “enveloped” yöntemi ile olmalıdır. İmzalama işlemi zaman damgalı olarak
        yapılmalıdır.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                Şubat 2023
Versiyon : 1.3                                                          Sayfa 19 / 28
       Elektronik Bilet Uygulaması kapsamında Başkanlığa gönderilecek dosyalara
        Paket denilmektedir. Elektronik Bilet Raporu XML dosyasının ZIP formatı ile
        sıkıştırılması sonucunda Paket elde edilecektir. ZIP dosyası içinde aynı isimde
        XML formatında elektronik bilet raporu bulunmalıdır. ZIPlenmiş dosyanın
        boyutu en fazla 5 MB olmalıdır.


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
        edilmeyecekse        dosya   ismi   VKN/TCKN-YYYYAA-EB-000000.zip        şekilde
        olmalıdır. Parçalı yükleme tercih edilecekse dosya isimlendirmeleri aşağıdaki
        şekilde olmalıdır.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                    Şubat 2023
Versiyon : 1.3                                                             Sayfa 20 / 28
                 VKN/TCKN-YYYYAA-EB-000001.zip

                 VKN/TCKN-YYYYAA-EB-000002. zip

                 .

                 .

                 .

                 .

        Örneğin: 1234567890-201512-EB-000001. zip

                     1234567890-201512-EB-000002. Zip

        Bu isimlendirme standartlarının dışındaki elektronik bilet raporu paketleri
        kabul edilmeyecektir. Aynı ayda hem 000000 ile biten paket hem de 000001 ile
        biten paket gönderilmesine izin verilmez. Parçalı yüklemelerde bir önceki parça
        gönderilmeden bir sonraki parçanın gönderilmesine izin verilmez. Örneğin:
        1234567890-201512-EB-000001.zip            dosyası      GIB’e      gönderilmeden
        1234567890-201512-EB-000002.zip dosyasının gönderilmesine izin verilmez.
        Yeni tebliğe göre elektronik bilet paketleri aylık yüklenmektedir. Yüklenen
        paketler isteğe göre parçalara bölünüp zorunlu yükleme tarihinden önce
        yüklenebilir. Örneğin bilet paketleri gün bazında yüklenmek istenirse aylık bilet
        verileri 30 pakete bölünebilir. Ayın 1’ine ait bilet verileri sonraki gün paketlenip
        gönderilebilir. Diğer ayın 15 ine kadar gönderilmesi gereken paketler aynı
        yöntemle yüklenebilir. Yeni sistem günlük yükleme noktasında herhangi bir
        kısıt getirmemektedir. Sisteme yüklenmiş (başarı ile işlenmiş veya işlenmekte
        olan veya kuyrukta bekleyen) bir paket ile aynı paket numarasına sahip başka
        bir paket sisteme yüklenemez. Bu isimlendirme standardı ile başarı ile
        yüklenen bir paketin bir daha yüklenmesine izin verilmez.

       Paket adındaki VKN/TCKN özel entegratör yöntemi kullanmayanlar için SOAP
        mesajını imzalayan VKN/TCKN ile aynı olmalıdır. Özel entegratör aracılığıyla
        uygulamadan faydalananlar için SOAP mesajını imzalayan VKN/TCKN özel
        entegratörün olabilir.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                       Şubat 2023
Versiyon : 1.3                                                                Sayfa 21 / 28
       Sonraki döneme (YYYYAA) ait bir paket önceki dönem yüklenmeden
        gönderilemez.

       Paketin adında geçen belge türü ile XML içindeki başlığın uyumlu olması
        gerekir. Başlıkta BILET türü varsa paket adında EB olmalıdır.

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

       Paketi hangi VKN/TCKN göndermişse içindeki XML içindeki imzanın da sahibi o
        VKN/TCKN olmalıdır.


        4 Elektronik              Bilet     Raporu      Paketinin         Başkanlığa
        Yüklenmesi

https://portal.ebelge.gov.tr/ebilet/ adresinden Elektronik Bilet Uygulaması giriş
sayfasına gidilir.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                     Şubat 2023
Versiyon : 1.3                                                             Sayfa 22 / 28
        Şekil 4 Elektronik Bilet Uygulaması Giriş Sayfası

”Başla” düğmesine basılarak oturum kodu alma işlemi gerçekleşir. Akıllı kartın türü ve
akıllı kart şifresi girilerek ”Tamam” düğmesine basılır.


                          Şekil 5 Akıllı Kart Türünün Seçilmesi ve Şifrenin Girilmesi

Kullanılacak sertifika seçilir ve “Tamam” düğmesine basılır.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                                Şubat 2023
Versiyon : 1.3                                                                          Sayfa 23 / 28
                                 Şekil 6 Sertifika Seçim İşlemi

Sisteme giriş için “İmzala” düğmesine basılır.


                               Şekil 7 Sisteme Giriş İçin İmzalama İşlemi

Giriş yaptıktan sonra Elektronik Bilet Uygulaması Ana Sayfası ekrana gelecektir.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                    Şubat 2023
Versiyon : 1.3                                                              Sayfa 24 / 28
                         Şekil 8 Elektronik Bilet Uygulaması Ana Sayfası

Elektronik Bilet Uygulaması ana sayfasından “Paket Yükle” menüsü seçilerek
hazırlanan Elektronik Bilet Raporu Paketi yükleme işlemi gerçekleştirilir.


                      Şekil 9 Elektronik Bilet Raporu Paketi Yükleme İşlemi


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                      Şubat 2023
Versiyon : 1.3                                                                Sayfa 25 / 28
Paket yükleme işleminin başarılı bir biçimde gerçekleşmesi halinde sistem tarafından
bir işlem numarası verilir.


                        Şekil 10 Paket Yükleme İşleminin Başarılı Olması

Paketin durumu “Paket Listesi” menüsünden de takip edilebilir.


                                Şekil 11 Paket Listeleme Ekranı


Elektronik bilet raporları web servis yöntemi ile de Gelir İdaresi Başkanlığı’na
yüklenebilmektedir. Web servis yöntemi ile yükleme işleminin teknik detayları
http://www.ebelge.gov.tr/dosyalar/ebilet/e-BiletWebserviceKilavuzu.pdf
kılavuzunda yer almaktadır.


    5 Raporlama Süresi


e-Bilet izni alan mükellefler ve e-Bilet hizmeti verme konusunda Başkanlıktan izin alan
özel entegratörler; elektronik ortamda oluşturdukları biletlere ilişkin olarak, bu
kılavuzda açıklanan veri formatı ve standardına uygun olarak en çok aylık dönemler
itibariyle hazırlayacakları “e-Bilet Raporlarını", ait olduğu ayı takip eden ayın 15 inci


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                    Şubat 2023
Versiyon : 1.3                                                              Sayfa 26 / 28
günü saat 24:00’e kadar elektronik sertifika ile zaman damgalı olarak imzalamak ve
Başkanlık sistemine yüklemek zorundadırlar.


    6 Sinema e-Bilet Uygulaması Yeni Nesil ÖKC Entegrasyonu
      ve Eğlence Vergisi

509 Sıra Nolu Vergi Usul Kanunu Genel Tebliği kapsamında yapılan düzenleme ile
sinema işletmelerince düzenlenecek e-Biletler için Yeni Nesil ÖKC'lerden bilgi fişi
düzenlemek ve hesaplanan Eğlence Vergisini "Ödeme Kaydedici Cihazları
Kullanmaları Mecburiyeti Hakkında Kanunla İlgili Genel Tebliğ (Seri No:63)" inde
açıklandığı şekilde ve usulde izleyen ayın 20 nci günü akşamına kadar mahallin
malmüdürlüğü      veya    muhasebe      müdürlüğüne     ödenmesi   imkanı/zorunluluğu
getirilmiştir.


Uygulama kapsamında "Yeni Nesil Ödeme Kaydedici Cihazlardan Bilgi Fişleri
Düzenlemesine Dair Usul ve Esaslara İlişkin Teknik Kılavuz"un "9.7. Sinema
İşletmelerinde Düzenlenecek e-Bilet Bilgi Fişleri ve Aylık Satış Raporu" bölümünde
özetle; düzenlenen her e-Bİlet için YNÖKC'lerden bilgi fişi düzenlenmesi gerektiği, bu
işlemin bilet bazlı olmasının esas olmasıyla birlikte gerekli otomasyon çalışmaları
tamamlanan kadar, aylık vergilendirme dönemleri aşılmamak kaydıyla toplu olarak da
yapılabileceği hususları düzenlenmiştir.


Bu kapsamda, gerek e-Bilet uygulaması ya da otomasyon yazılımları ile Yeni Nesil
ÖKC'ler arasında kurulması gereken entegrasyonun belli bir zamana ihtiyacı olması,
gerek sinema işletmelerince kullanılmakta olan YNÖKC'lerin bir kısmının e-Bilet Bilgi
Fişi düzenleme niteliğine henüz haiz olmadığı hususları birlikte değerlendirildiğinde,
sinema işletmelerince düzenelenen e-Biletler için;


       e-Bilet Bilgi Fişi üretme niteliğine haiz ÖKC kullananlardan gerekli
        entegrasyonu sağlayanlar tekil e-Bilet Bilgi Fişi,


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                  Şubat 2023
Versiyon : 1.3                                                           Sayfa 27 / 28
       e-Bilet Bilgi Fişi üretme niteliğine haiz ÖKC kullanan ancak gerekli entegrasyonu
        henüz sağlamayanlar Toplu e-Bilet Bilgi Fişi,


       Yukarıda sayılanlar dışında kalanlar ise Fatura Bilgi Fişi (Toplu e-Bilet Fişi
        uygulamasında olduğu gibi aylık vergilendirme dönemini aşmamak kaydıyla),


düzenlemek ve bu kapsamda hesaplanan eğlence vergisini, e-Bilet uygulaması
kapsamında üreteceği e-Bilet Rapor Özeti ile YNÖKC'den alacağı e-Bilet Bilgi Fişleri
Aylık Satış Raporu (e-Bilet bilgi girişlerinin Fatura Bilgi Fişi düzenlenmesi suretiyle YN
ÖKC ye girilmesi durumunda ise YN ÖKC Aylık Satış Raporu) ile yukarıda da açıklandığı
şekilde Ödeme Kaydedici Cihazları Kullanmaları Mecburiyeti Hakkında Kanunla İlgili
Genel Tebliğ (Seri No:63) eki Eğlence Vergisi Bilgi Formu ile birlikte izleyen ayın 20 nci
günü akşamına kadar mahallin malmüdürlüğü veya muhasebe müdürlüğüne
ödenmesi gerekmektedir.


    7 e-Bilet Standardı


e-Bilet uygulamasında kullanılan elektronik belge formatı, üzerinde NES / Mali Mühür
taşımaya, belge üzerinde doğrulamaya, görüntülemeye, istenen işlenebilir veri
formatını taşımaya ve kâğıt baskı almaya imkân veren genel tanınırlığa sahip bir format
olmalıdır. Format olarak PDF kullanılıyorsa PADES standardı kullanılarak mali mühür/
NES ile imzalanmalıdır.

e-Biletin alıcıya elektronik ortamda iletilmesi durumunda ileti mesajında elektronik
belgenin görüntülenmesinin, imza/mühür doğrulamasının ve gerektiğinde kağıt çıktı
alınmasının nasıl yapılacağına dair bilgi verilmelidir.

e-Biletin alıcıya kağıt ortamda iletilmesi durumunda, alıcıya verilen kağıt çıktı üzerinde
okunacak format ve standartta, söz konusu biletin elektronik ortamda da hangi
platformdan indirilebileceği hakkında bilgiye de yer verilmelidir.


e-Bilet Raporu Teknik Kılavuzu (Etkinlik)                                     Şubat 2023
Versiyon : 1.3                                                               Sayfa 28 / 28
