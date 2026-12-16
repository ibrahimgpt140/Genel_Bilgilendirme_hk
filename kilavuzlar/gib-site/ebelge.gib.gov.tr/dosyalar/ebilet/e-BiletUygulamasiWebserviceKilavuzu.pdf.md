---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/ebilet/e-BiletUygulamasiWebserviceKilavuzu.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/ebiletmevzuat.html"
sayfa: 12
sha256: d45d3cc4b88d430c0cf6e002819e5c973b2efb25472968884c2c2d9427107ef9
boyut_bayt: 400542
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-Bilet Uygulaması
                      Webservis Kılavuzu
                         Versiyon 2.1


                                   Haziran 2016
e-Bilet Uygulaması Webservis Kılavuzu   ANKARA    Haziran 2016
Versiyon : 2.1                                           1/12
                                 GELİR İDARESİ BAŞKANLIĞI
                         Denetim ve Uyum Yönetimi Daire Başkanlığı


e-Bilet Uygulaması Webservis Kılavuzu                                Haziran 2016
Versiyon : 2.1                                                              2/12
Versiyon     Yayım Tarihi   Eklenen/Silinen/Değişen Bölüm               Açıklama


1.0          22.07.2014                   --                    Kılavuzun ilk yayım tarihi.

                                2 e-Bilet Paketlerinin           Paketlerin aylık olarak
2.0          07.01.2016            Başkanlık Sistemine           yüklenebileceği hususu
                                   Aktarımı                           eklenmiştir.


                                2 e-Bilet Paketlerinin
                                   Başkanlık Sistemine           Webservis testleri için
2.0          07.01.2016            Aktarımı                    kullanılabilecek wsdl adresi
                                                                       eklenmiştir.


                                2 e-Bilet Paketlerinin         Webservis metotları ile ilgili
2.0          07.01.2016            Başkanlık Sistemine         açıklamalar genişletilmiştir.
                                   Aktarımı
                                                             Yeni hata kodları eklenmiştir ve
2.0          07.01.2016         3 Hata Kodları              mevcut hata kodu açıklamalarında
                                                               güncellemeler yapılmıştır.
                                                              Webservis entegrasyonunda
2.1          06.06.2016        4 SOAP Mesajı Örneği           hazırlanması beklenen SOAP
                                                             mesajının bir örneği eklenmiştir.


e-Bilet Uygulaması Webservis Kılavuzu                                             Haziran 2016
Versiyon : 2.1                                                                                3/12
İÇİNDEKİLER
1    Giriş ................................................................................................................................................. 5
2    e-Bilet Paketlerinin Başkanlık Sistemine Aktarımı .......................................................................... 6
3    Hata Kodları .................................................................................................................................... 8
4    SOAP Mesajı Örneği ...................................................................................................................... 10


e-Bilet Uygulaması Webservis Kılavuzu                                                                                                   Haziran 2016
Versiyon : 2.1                                                                                                                                        4/12
1 Giriş
415 Sıra No.lu Vergi Usul Kanunu Genel Tebliği’nin 26.06.2012 tarih ve 28335 sayılı
Resmi Gazetede yayımlanması ile getirilen Elektronik Bilet Uygulaması kapsamında
elektronik bilet ve yolcu listesi raporlarının web servis aracılığıyla başkanlık sistemine
aktarılması ve de yollanan bilet ve yolcu listesi paketlerinin durumunun sorgulanması
süreçleri bu kılavuzda açıklanmıştır.

Bu kılavuzda sadece webservis hizmeti ile ilgili hususlara yer verilmiştir. Elektronik
bilet ve yolcu listesi XML dosyalarının oluşturulması ve mali mühürle ya da nitelikli
elektronik sertifika ile imzalanması, bilet ve yolcu dosyalarının hazırlanması ve e-Bilet
Uygulaması aracılığı ile Gelir İdaresi Başkanlığından alınması ile ilgili işlemler ve
teknik kurallar diğer teknik kılavuzlarda anlatılmaktadır.


e-Bilet Uygulaması Webservis Kılavuzu                                         Haziran 2016
Versiyon : 2.1                                                                       5/12
2 e-Bilet Paketlerinin Başkanlık Sistemine Aktarımı
Mevcut yapıda e-Bilet izni alan mükellefler ve e-Bilet hizmeti verme konusunda
Başkanlıktan izin alan özel entegratörler "e-Bilet Raporunu” ve “e-Bilet Yolcu Listesi
Raporunu” http://www.efatura.gov.tr/ebiletmevzuat.html adresinde yayımlanan
kılavuzlarda öngörülen veri formatı ve standardına uygun olarak oluşturup, ait
olduğu ayı takip eden ayın 15’inci günü saat 24:00'a kadar mali mühür veya nitelikli
elektronik       sertifika    ile       zaman   damgalı    olarak    imzalamak       ve
https://portal.efatura.gov.tr/ebilet/ adresi üzerinden GIB sistemine yüklemek
zorundadırlar.

Web sayfasından e-Bilet paketlerinin GIB sistemine yüklenmesine ek olarak
paketlerin gönderimi webservis üzerinden de sağlanabilmektedir. Başkanlığın
belirlediği webservis tanımları doğrultusunda e-Bilet izni alan mükellefler veya e-Bilet
hizmeti veren özel entegratörler, verileri göndermek için e-Bilet webservis istemcisi
hazırlayabileceklerdir. Gerçek ortam için webservis tanımı aşağıdaki linkteki wsdl’de
mevcuttur:

        https://portal.efatura.gov.tr/ebilet/services/EBiletWSPort?wsdl

Buna ek olarak başkanlık webservis testlerinin yapılabilmesi için bir test wsdl adresi
de sunmaktadır:

        https://test.efatura.gov.tr/ebilet/services/EBiletWSPort?wsdl

Gönderim servisinde “sendDocumentFile” ve “getBatchStatus” olmak üzere iki metot
bulunmaktadır.

“sendDocumentFile” metodu ile “Attachment” formatında gönderilmek istenen
paket GIB sistemine yollanır. Gönderilmek istenen paket ziplenmiş olmalıdır. Zip
dosyası içinde aynı isimde XML formatında e-Bilet dosyası bulunmalıdır. Zipli
dosyanın boyutu en fazla 5 MB olmalıdır.

Bu boyutu geçen zip dosyalarına hata mesajı dönülecektir. Paket bütün kontrolleri
başarıyla geçtiğinde “sendDocumentFile” metodu [paketNumarası(paketId)] paketi
işleme alındı mesajını döner.


e-Bilet Uygulaması Webservis Kılavuzu                                       Haziran 2016
Versiyon : 2.1                                                                     6/12
“getBatchStatus” metodu da girdi parametresi olarak paket numarasını (paketId)
almaktadır. “getBatchStatus” metodu verilen paket numarasına sahip en güncel olan
paketin durumunu döndürmektedir.

Webservis güvenliği, WSS kullanılarak SOAP mesajındaki “Timestamp” ve “Body”
blokları mali mühür ya da nitelikli elektronik sertifika ile imzalanarak sağlanmalıdır.
“Header”daki imza alanının signature key identifier'ı DirectReference olmalıdır.
İmzanın “CanonicalizationMethod” algoritmasının:

         http://www.ws.org/2001/10/xml-exc-c14n#

olması tavsiye edilir; “SignatureMethod” algoritması ise:

         http://www.w3.org/2001/04/xmldsig-more#rsa-sha256

olmalıdır. Daha detaylı yönlendirmelere ileriki bölümlerdeki SOAP mesajı örneğinden
ulaşılabilir.


e-Bilet Uygulaması Webservis Kılavuzu                                      Haziran 2016
Versiyon : 2.1                                                                    7/12
3 Hata Kodları
KOD          AÇIKLAMA

             sendDocumentFile

401          Erişim yetkilendirme sistemi hatası.

402          Paketin adındaki kurum kayıtlı bir e-Bilet kullanıcısı değil.

403          Attachment null.

404          Paket adı boş.

405          Paket içeriği boş.

406          Paket maksimum boyutu geçmiş.

407          Datahandler hatası.

408          Paket adı geçerli değil.

409          SOAP mesajındaki imza sahibinin paketi yollama yetkisi yok.

410          Veritabanı hatası.

411          Paket sisteme daha önce yüklenmiş.

412          Disk hatası.

413          İşlem kuyruğu hatası.

             getBatchStatus

503          Veritabanı hatası.

504          Paket adı geçerli değil.

505          Paket bulundu fakat paketin durumunu sorgulamak isteyen SOAP


e-Bilet Uygulaması Webservis Kılavuzu                                        Haziran 2016
Versiyon : 2.1                                                                      8/12
             mesajındaki imza sahibinin paketinin durumunu sorgulama yetkisi
             yoktur.

506          Paket bulunamadı.


e-Bilet Uygulaması Webservis Kılavuzu                              Haziran 2016
Versiyon : 2.1                                                            9/12
4 SOAP Mesajı Örneği
<soap:Envelope xmlns:soap="http://www.w3.org/2003/05/soap-envelope"
xmlns:web="http://webservice.ebilet.gib.gov.tr/">

 <soap:Header><wsse:Security xmlns:wsse="http://docs.oasis-open.org/wss/2004/01/oasis-
200401-wss-wssecurity-secext-1.0.xsd" xmlns:wsu="http://docs.oasis-
open.org/wss/2004/01/oasis-200401-wss-wssecurity-utility-
1.0.xsd"><wsse:BinarySecurityToken EncodingType="http://docs.oasis-
open.org/wss/2004/01/oasis-200401-wss-soap-message-security-1.0#Base64Binary"
ValueType="http://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-x509-token-profile-
1.0#X509PKIPathv1" wsu:Id="X509-
C865FDF28ABA036F4C146478252832543">MIIFizCCBYcwggRvoAMCAQICBwCixO81J0owDQ
YJKoZIhvcNAQELBQAwXDELMAkGA1UEBhMCVFIxTTBLBgNVBAMMRE1hbGkgTcO8aMO8ciBF
bGVrdHJvbmlrIFNlcnRpZmlrYSBIaXptZXQgU2HEn2xhecSxY8Sxc8SxIC0gU8O8csO8bSAxMB4X
DTEzMDYxMDA2NTQxN1oXDTE2MDYwOTA2NTQxN1owLzETMBEGA1UEBRMKMTIzNDU2Nz
gwODEYMBYGA1UEAwwPVGVzdCBLdXJ1bSAtIDA4MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8A
MIIBCgKCAQEAku+0fkaMadHe1n9EI1+fNa1hXv3k8TPxa6U7YE+MyQlgV10FOXaT5Txhv4DXZq
pv4bT4tdD8iWQNRJ/h7jQZnDyyzbDhJQ9W4fyk+Qa5oTDL8auMbHLfJQi1Y/6D9nsEHJ5H5K5g
dDxI7eOV8SdtbFoZMvvgQtFlY99BaZnZqZFp8FJJb3BFn/7xGeS5ydnlG/MnEYrQgONuSJ/u7OoQ
JXBnlEGUrIkoSnlY4pagFZfjbvOMDcULfsl40k76G14ttvOj+AWzGxkryRIhaOrg37J7Aq7eYkdERag
4XQOdW8ObFOZd6QhjeajJ95JoDIUgOW8h2MBReEtmV3ZuN6FamQIDAQABo4ICeTCCAnUwH
wYDVR0jBBgwFoAURiCpUxsoDByu8ihRg7MevvJTFHwwHQYDVR0OBBYEFPg1aDZ6kY7aFSUq
kvi1XVlt3M/TMA4GA1UdDwEB/wQEAwIHgDCCATMGA1UdIASCASowggEmMIIBIgYLYIYYAQI
BAQUHBAEwggERMCoGCCsGAQUFBwIBFh5odHRwOi8vZGVwby5rYW11c20uZ292LnRyL2lsa2
UwgeIGCCsGAQUFBwICMIHVHoHSAEIAdQAgAHMAZQByAHQAaQBmAGkAawBhACAAaQBsA
GUAIABpAGwAZwBpAGwAaQAgAHMAZQByAHQAaQBmAGkAawBhACAAdQB5AGcAdQBsAG
EAbQBhACAAZQBzAGEAcwBsAGEAcgExAG4BMQAgAG8AawB1AG0AYQBrACAAaQDnAGkAbg
AgAGIAZQBsAGkAcgB0AGkAbABlAG4AIAB3AGUAYgAgAHMAaQB0AGUAcwBpAG4AaQAgAH
oAaQB5AGEAcgBlAHQAIABlAGQAaQBuAGkAegAuMAwGA1UdEwEB/wQCMAAwFgYDVR0lBA
8wDQYLYIYYAQIBAQUHMgEwQQYDVR0fBDowODA2oDSgMoYwaHR0cDovL2RlcG8ua2FtdXN
tLmdvdi50ci9rdXJ1bXNhbC9tbWVzaHMtczEuY3JsMIGCBggrBgEFBQcBAQR2MHQwPAYIKwYB
BQUHMAKGMGh0dHA6Ly9kZXBvLmthbXVzbS5nb3YudHIva3VydW1zYWwvbW1lc2hzLXMxL
mNydDA0BggrBgEFBQcwAYYoaHR0cDovL2Npc2R1cG1tczEua3VydW1zYWwua2FtdXNtLmdv
di50cjANBgkqhkiG9w0BAQsFAAOCAQEACQJR2U+tC9rzCknLDGXZI2PQ+JYvJBSd5SRcIj+MfdB/
0NV97BoPA5mwkJ7ZTY899YmsPYc/LTiN9cxwIvMRuce1s0MOBrV+AL8aem9pnl7eXFcS16FNK
e-Bilet Uygulaması Webservis Kılavuzu                                      Haziran 2016
Versiyon : 2.1                                                                   10/12
bx9Uc2ekkBoKCxOq33o2ejHBZ98FtG4AFB4lPe+3ktI61ujQEPuV4+D0PRxsh0nVodnktdIGwSoc
38IxP+/4iLMXLCCDhjyoLA2pWgQb5RV0Z39orn2fjBqUwmmLpDmrGyQ3uFxC9Z9P+iOvQ+bFb
+RND6JIwv+UbZHjkYBA3abOxdmtJoCp0Q+w/lknIl7sKOusuYj/BNxvlrKZ4mZt3Ni+QmwtEnY1w
==</wsse:BinarySecurityToken><ds:Signature Id="SIG-33"
xmlns:ds="http://www.w3.org/2000/09/xmldsig#"><ds:SignedInfo><ds:CanonicalizationMet
hod Algorithm="http://www.w3.org/2001/10/xml-exc-c14n#"><ec:InclusiveNamespaces
PrefixList="soap web" xmlns:ec="http://www.w3.org/2001/10/xml-exc-
c14n#"/></ds:CanonicalizationMethod><ds:SignatureMethod
Algorithm="http://www.w3.org/2001/04/xmldsig-more#rsa-sha256"/><ds:Reference
URI="#id-14"><ds:Transforms><ds:Transform Algorithm="http://www.w3.org/2001/10/xml-
exc-c14n#"><ec:InclusiveNamespaces PrefixList="web"
xmlns:ec="http://www.w3.org/2001/10/xml-exc-
c14n#"/></ds:Transform></ds:Transforms><ds:DigestMethod
Algorithm="http://www.w3.org/2000/09/xmldsig#sha1"/><ds:DigestValue>DypLNtoVMckg
ommFc5qWMhy4J58=</ds:DigestValue></ds:Reference><ds:Reference URI="#TS-
32"><ds:Transforms><ds:Transform Algorithm="http://www.w3.org/2001/10/xml-exc-
c14n#"><ec:InclusiveNamespaces PrefixList="wsse soap web"
xmlns:ec="http://www.w3.org/2001/10/xml-exc-
c14n#"/></ds:Transform></ds:Transforms><ds:DigestMethod
Algorithm="http://www.w3.org/2000/09/xmldsig#sha1"/><ds:DigestValue>ZdaUJLLad2tRA
CCFX2nE+nk2tmA=</ds:DigestValue></ds:Reference></ds:SignedInfo><ds:SignatureValue>U
TZrHCqIuqN53x8mNDBJzuiZ8e0gDB+1j5tBM4Ztxbo6Nr7v3WqIcqtSsju5skPqYkMAOXPfD4/q

V4BoyjSftn2BNWqwdfbzSFNlrjJWw8055B1VIDYGSUZ0jHHfGCiQtRz+aYl9IubOAuWUqzvoe5hE

eY6eWkNQ5dIhHtilKMziC68B0WekWS6/Q9GO/zlGiNGmAMIOKnhhyiamsiuYo+xuJ46uquVUb
Qis

Oj1EZCmyVll7/5baCTGlIB1XTzZuvjwLrq62RtAD0TWpn9KOs5d+m17GIkqO8SZITTgkpK9RgcpK

3BZqqZq5Oisa/bMnz8JGG/j/x7q57sJ0QGQoxg==</ds:SignatureValue><ds:KeyInfo Id="KI-
C865FDF28ABA036F4C146478252832544"><wsse:SecurityTokenReference
wsse11:TokenType="http://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-x509-
token-profile-1.0#X509PKIPathv1" wsu:Id="STR-C865FDF28ABA036F4C146478252832545"
xmlns:wsse11="http://docs.oasis-open.org/wss/oasis-wss-wssecurity-secext-
1.1.xsd"><wsse:Reference URI="#X509-C865FDF28ABA036F4C146478252832543"
ValueType="http://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-x509-token-profile-

e-Bilet Uygulaması Webservis Kılavuzu                                       Haziran 2016
Versiyon : 2.1                                                                    11/12
1.0#X509PKIPathv1"/></wsse:SecurityTokenReference></ds:KeyInfo></ds:Signature><wsu:Ti
mestamp wsu:Id="TS-32"><wsu:Created>2016-06-
01T12:02:08.321Z</wsu:Created><wsu:Expires>2016-06-
01T12:03:08.321Z</wsu:Expires></wsu:Timestamp></wsse:Security></soap:Header>

 <soap:Body wsu:Id="id-14" xmlns:wsu="http://docs.oasis-open.org/wss/2004/01/oasis-
200401-wss-wssecurity-utility-1.0.xsd">

   <web:getBatchStatus>

        <paketAdi>1234567808-201604-EB-000001</paketAdi>

   </web:getBatchStatus>

 </soap:Body>

</soap:Envelope>


e-Bilet Uygulaması Webservis Kılavuzu                                      Haziran 2016
Versiyon : 2.1                                                                   12/12
