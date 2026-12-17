---
tur: "e-Defter (edefter.gov.tr)"
baslik: "e-DEFTER UYGULAMASI"
kaynak: "https://www.edefter.gov.tr/dosyalar/kilavuzlar/e-Defter_Uygulamasi_Web_Servis_Kilavuzu_V.1.7.pdf"
gib_sayfa: "https://www.edefter.gov.tr/duyurular.html"
sayfa: 11
sha256: 7001a4a6b5454e7dda55b3d76305c050825934f963f54f6290d4a43209e05aad
boyut_bayt: 533728
donusturme: "pdftotext"
alindi: 2026-12-16
---

# e-DEFTER UYGULAMASI

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-DEFTER UYGULAMASI
  WEB SERVİS KILAVUZU


                  Mayıs 2024
                   ANKARA
          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
  Versiyon      Yayım          Eklenen/Silinen/Değişen                        Açıklama
                Tarihi                  Bölüm
  1.1         11.06.2014          3 Web Servis Testleri            Test wsdl tanımı eklenmiştir.

                               2 e-Defter Beratlarının             Web servis metotları ile ilgili
  1.2         04.07.2014    Başkanlık Sistemine Aktarımı         belirsizlik yaratmış olan hususlar
                                                                           netleştirilmiştir.

                               2 e-Defter Beratlarının             Yollanacak beratın ait olması
  1.3         26.08.2014    Başkanlık Sistemine Aktarımı           gereken ay bilgisi eklenmiştir.

                                                                      SOAP mesajı örneği
  1.3         26.08.2014          5 SOAP Mesajı Örneği                   eklenmiştir.
                                                                    Web servis metotlarındaki
  1.4         23.01.2015       2 e-Defter Beratlarının               kontroller ve çalışma
                            Başkanlık Sistemine Aktarımı                 mekanizmaları
                                                                      detaylandırılmıştır.

                                                                      Test ortamında testleri
                                                                 kolaylaştırmak amacıyla atlanılan
  1.4         23.01.2015          3 Web servis Testleri            fakat gerçek ortamda yapılan
                                                                            kontrollere
                                                                     dair açıklamalar eklendi.

                                                                      Web servisin çalışma
  1.4         23.01.2015          4 Hata Kodları ve                 mekanizmasının yeniden
                                     Açıklamaları                  yapılandırılması sonucu bazı
                                                                    hata kodları güncellendi.

                                                                   sendDocumentFile metotu ile
  1.5         30.01.2015       2 e-Defter Beratlarının              ilgili yanlış anlaşılan hususlar
                            Başkanlık Sistemine Aktarımı                    ile ilgili açıklama
                                                                               eklenmiştir.

                                                                 Paket adlandırmaları yeni sisteme
                                                                  göre düzenlenmiştir. 0000 olan
  1.6         10.04.2015       2 e-Defter Beratlarının            parça numaraları 000000 olarak
                            Başkanlık Sistemine Aktarımı                 güncellenmiştir.
                                                                 Paket adlandırmaları yeni sisteme
                                                                  göre düzenlenmiştir. 0000 olan
  1.6         10.04.2015          5 SOAP Mesajı Örneği            parça numaraları 000000 olarak
                                                                         güncellenmiştir.
                                          1 Giriş,                  Elektronik defter ve berat
                             2 e-Defter Beratlarının Başkanlık        dosyalarının Başkanlık
  1.7          22.05.2024          Sistemine Aktarım,               sistemlerine eşanlı olarak
                                  3 Webservis Testleri,          yüklenebilmesi amacıyla yapılan
                              4 Hata Kodları ve Açıklamaları       geliştirmeler için ilgili alanlar
                                                                          güncellenmiştir.


e-Defter Uygulaması Web Servis Kılavuzu                                              Mayıs/2024
Versiyon : 1.7                                                                         2 / 11
İçindekiler
1.     Giriş ....................................................................................................................... 4
2.     e-Defter ve Berat Dosyalarının Başkanlık Sistemine Yüklenmesi ............................. 4
     2.1.    sendDocumentFile Metodu ....................................................................................... 5
     2.2.    ReceiveDocumentFile Metodu ................................................................................... 6
     2.3.    getBatchStatus Metodu ............................................................................................. 6
3.     Webservis Testleri .................................................................................................. 6
4.     Hata Kodları ve Açıklamaları .................................................................................. 8
5.     SOAP MESAJI ÖRNEĞİ .......................................................................................... 10


e-Defter Uygulaması Web Servis Kılavuzu                                                                        Mayıs/2024
Versiyon : 1.7                                                                                                   3 / 11
   1. Giriş
  1 Sıra Numaralı Elektronik Defter Genel Tebliği ile getirilen Elektronik Defter
  Uygulaması kapsamında elektronik defter ve berat dosyalarının webservis aracılığıyla
  Başkanlık sistemine yüklenmesi, Başkanlık onaylı berat dosyalarının indirilmesi ve
  yüklenen defter paketlerinin durumunun sorgulanması süreçleri bu kılavuzda
  açıklanmıştır.

  Bu kılavuzda sadece webservis hizmeti ile ilgili hususlara yer verilmiştir. Elektronik
  defter ve berat dosyalarının oluşturulması ve mali mühürle ya da nitelikli elektronik
  sertifika ile imzalanması, e- Defter Uygulaması aracılığı ile Başkanlık sistemine
  yüklenmesi ve Başkanlık onaylı berat dosyalarının indirilmesi ile ilgili işlemler ve teknik
  kurallar e-Defter Paketi içerisinde yer alan kılavuzlarda anlatılmaktadır.


   2. e-Defter ve Berat Dosyalarının Başkanlık Sistemine
      Yüklenmesi
  e-Defter uygulamasına dahil olan mükellefler; kılavuzlarda belirtilen hususlara ve e-
  Defter paketinde yayımlanan şema ve şematron kurallarına uygun olarak uyumlu
  yazılım     firmalarının      oluşturdukları     defter      ve      berat       dosyalarını
  https://edefter.gib.gov.tr/       adresi       üzerinden          Başkanlık       sistemine
  yükleyebilmektedirler. Mükelleflerin elektronik defter ve berat dosyalarını, 1 Sıra
  No.lu Elektronik Defter Genel Tebliğinde belirtilen sürelerde oluşturup, nitelikli
  elektronik sertifika veya mali mühür ile imzalayarak Başkanlık sistemine yüklemesi
  gerekmektedir.

  Elektronik Defter ve berat dosyaları Başkanlık sistemine e-Defter uygulaması
  üzerinden veya webservis aracılığıyla yüklenebilmektedir. Başkanlığın belirlediği
  webservis        tanımları      doğrultusunda         Başkanlıktan        onay        almış
  (https://www.edefter.gov.tr/edefteruyumluyazilimlar.html          adresinde   yayımlanan)
  uyumlu yazılım firmaları, dosyaları göndermek için e-Defter webservis istemcisi
  hazırlayabileceklerdir.

  Web servis tanımı aşağıdaki linklerde mevcuttur:

e-Defter Uygulaması Web Servis Kılavuzu                                         Mayıs/2024
Versiyon : 1.7                                                                    4 / 11
  Webservice wsdl adresi:

  https://edefter.gib.gov.tr/edefter/services/EDefterWsPort/edefter.wsdl
  Webservice adresi:

  https://edefter.gib.gov.tr/edefter/services/EDefterWsPort

  Webservis tanımında sendDocumentFile, receiveDocumentFile ve getBatchStatus
  olmak üzere üç metot bulunmaktadır.


   2.1.    sendDocumentFile Metodu

  sendDocumentFile metodu ile Attachment formatında gönderilmek istenen paket
  Başkanlık sistemine yüklenir. Yüklenecek paketin formatı [VKN/TCKN]-[YILAY]-
  [YB/KB]-[Parça Numarası].zip şeklinde olmalıdır.
  Örneğin: 9999999999-202402-YB-000000.zip, 9999999999-202402-KB-000000.zip.
  Yüklenecek paket zip formatı ile sıkıştırılmış olmalıdır. Pakette aynı parçaya ait olmak
  üzere defter xml ve berat xml dosyaları yer almalıdır. Her bir metot çağrımında bir zip
  paketi yüklenebilir. Yukarıda belirtilen kontroller başarıyla tamamlandığında
  sendDocumentFile metodu “[paketAdı] paketi işleme alındı” mesajını döner. Web
  servis ile paket gönderimi iki gönderici tipi tarafından yapılabilmektedir. SOAP
  mesajındaki imza sahibi ile defterin sahibi aynı olabilir ya da SOAP mesajındaki imza
  sahibi Başkanlıktan onay almış uyumlu yazılım firmalarından biri olabilir. Örneğin:
  9999999999-202402-YB-000000 paketini yollamak amacıyla hazırlanan SOAP mesajı
  mükellefe ya da uyumlu yazılım firmasına ait olan mali mühür veya nitelikli elektronik
  sertifika ile imzalanabilir. Ancak her gönderim şeklinde paketin içindeki xml
  dosyalarına     (9999999999-202402-Y-000000.xml             ve   9999999999-202402-YB-
  000000.xml) ait imza kesinlikle elektronik defter kullanıcısı olan mükellefe ya da
  mükellef tarafından muvafakatname verilen uyumlu yazılım firmasına veya meslek
  mensubuna (yukarıdaki örnek için 9999999999) ait olmalıdır.


e-Defter Uygulaması Web Servis Kılavuzu                                      Mayıs/2024
Versiyon : 1.7                                                                 5 / 11
   2.2.    ReceiveDocumentFile Metodu

  receiveDocumentFile metodu input parametresi olarak paket ID yazılmalıdır. Örneğin:
  9999999999-202402-YB-000000. İnput parametresi olarak yazılan paket ID’sine sahip
  Başkanlık onaylı berat dosyaları servis sonucu olarak dönülür. Başkanlık onaylı berat
  dosyasını web servis ile indirebilmek için SOAP mesajındaki imza sahibi ya mükellefin
  kendisi olmalıdır ya da paketi göndermiş olan uyumlu yazılım firması olmalıdır.
  Mükellef her durumda Başkanlık onaylı berat dosyasını indirebilir, uyumlu yazılım
  firmaları ise kendi gönderdiği dosyalardan Başkanlık onaylı berat dosyasını indirme
  yetkisine sahiptir.

   2.3.    getBatchStatus Metodu

  getBatchStatus metodu input parametresi olarak paket ID yazılmalıdır. Örneğin:
  9999999999-202402-Y-000000 ya da 9999999999-202402-YB-000000. Aynı paket
  ID’sine ait birden fazla paket olabilir (bu paketlerden en fazla bir tanesi başarılıdır).
  getBatchStatus metodu ile sorgulanan paket ID’ye ait en güncel paketin durum bilgisi
  dönülür. SOAP mesajındaki imza ile paketin sahibi karşılaştırılır. Durum bilgisi SOAP
  mesajındaki imzanın sahibine (İmza sahibi mükellef ya da uyumlu yazılım firması
  olabilir) dönülür.

  Webservis güvenliği, WSS kullanılarak SOAP mesajındaki TimeStamp ve Body blokları
  mali mühür ya da nitelikli elektronik sertifika ile imzalanarak sağlanmalıdır. Headerdaki
  imza alanının signature key identifier'ı DirectReference olmalıdır. İmzanın
  Canonicalization Metod algoritmasının "http://www.ws.org/2001/10/xml-exc-c14n#"
  olması       tavsiye      edilir.       Signature     Metod         algoritması       ise
  "http://www.w3.org/2001/04/xmldsig-more#rsa- sha256" olmalıdır.


   3. Webservis Testleri
  Uyumlu Yazılımlar listesinde yayınlanmak üzere Gelir İdaresi Başkanlığına başvurmuş
  olan yazılım firmalarının test senaryolarını tamamlamaları için kendilerine e-Defter
  Uygulamasında test hesabı açılarak testmatik yetkisi tanımlanır. Web servis testlerini
  yapabilmeleri için test hesaplarının açılmış olması yeterli olup ayrıca bir başvuruda

e-Defter Uygulaması Web Servis Kılavuzu                                      Mayıs/2024
Versiyon : 1.7                                                                 6 / 11
  bulunmalarına gerek yoktur. Test hesabı açılan yazılım firmaları web servis
  uygulaması ile entegrasyonlarını aşağıdaki wsdl tanımını kullanarak test edebilirler:
       https://edeftertest.gib.gov.tr/edefter/services/EDefterWsPort/edefter.wsdl

  Test hesabı olan yazılım firmaları webservis entegrasyonu için çalışmalarına hemen
  başlayabilir.


  Test ortamında bazı yetki kontrolleri atlanmıştır. Gerçek ortamda web servis ile
  defter ve berat dosyaları yüklenirken bu kontrollere dikkat edilmelidir.

      1- Test     ortamında    yüklenen     defter   ve      berat   dosyalarının   içindeki
          sourceApplication alanına sadece format olarak bakılmakta, bu alanda yazılan
          uyumlu yazılım firması bilgileri kontrol edilmemektedir. Gerçek ortamda
          yüklenen    defter   ve   berat     dosyalarının     sourceApplication    alanına
          Başkanlığımızdan onay almış uyumlu yazılım programlarından birinin yazılması
          gerekmektedir.

      2- Test ortamında paket yüklemek için testmatik yetkisi yeterlidir. Test ortamında
          paket yükleyenin (SOAP mesajındaki imza sahibi) uyumlu yazılım firması olup
          olmadığının kontrolü yapılmamaktadır. Yazılımların, gerçek ortamda web
          servis ile paket yükleyebilmesi için test aşamalarını başarılı geçerek
          Başkanlıktan onay almış olması gerekmektedir.

      3- Test ortamında yüklenen paketin sahibinin (paketin üstündeki VKN/TCKN)
          defter kullanıcısı olup olmadığına bakılmamaktadır. Elektronik defter mükellefi
          olmayan birine ait test paketleri test sisteminde yüklenebilir, ancak gerçek
          ortamda defter ve berat dosyalarında yer alan VKN veya TCKN sahibinin
          elektronik defter uygulamasında kayıtlı olması gerekmektedir.


e-Defter Uygulaması Web Servis Kılavuzu                                       Mayıs/2024
Versiyon : 1.7                                                                  7 / 11
   4. Hata Kodları ve Açıklamaları
     KOD                                     AÇIKLAMA

             sendDocumentFile

  101        Kullanıcının erişim yetkilendirme sistemindeki kullanıcı kodu bulunamadı.

  102        Kullanıcının ilgili rolü yok. (Test ortamında SOAP mesajındaki imza sahibin
             EDefter.Testmatik rolü olmadığında, gerçek ortamda ise paketin isminde
             geçen VKN veya TCKN 'nin EDefter.Uygulama rolü olmadığında bu hata
             alınır.)

  103        Attachment null.

  104        Paket adı boş.

  105        Paket içeriği boş.

  106         Paket maksimum boyutu geçmiş.

  107         Datahandler hatası.

  108        Paket adı geçerli değil.

  109        SOAP mesajındaki imza sahibinin paketi yollama yetkisi yok.

  110        Veritabanı hatası.

  111         Paket sisteme daha önce yüklenmiş.

  112         Disk hatası.

  113        İşlem kuyruğu hatası.

  114        Bu mükellef şu anda paket yükleyemez.


e-Defter Uygulaması Web Servis Kılavuzu                                    Mayıs/2024
Versiyon : 1.7                                                               8 / 11
             receiveDocumentFile

  203        Veritabanı hatası.

  204        Başarı ile işlenmiş bir paket bulunamadı.

  205        GIB Onaylı berat paketi bulunmuştur fakat SOAP mesajındaki imza
              sahibinin indirmeye yetkisi yoktur.

  206        Disk hatası.

             getBatchStatus

  303        Veritabanı hatası.

  304        Paket bulunamamıştır.

  305        Paket bulunmuştur fakat SOAP mesajındaki imza sahibinin paketin
              durumunu sorgulamaya yetkisi yoktur.


e-Defter Uygulaması Web Servis Kılavuzu                               Mayıs/2024
Versiyon : 1.7                                                          9 / 11
   5. SOAP MESAJI ÖRNEĞİ
  <soap:Envelope xmlns:soap="http://www.w3.org/2003/05/soap-envelope"
  xmlns:web="http://webservice.edefter.gib.gov.tr/">
    <soap:Header>
     <wsse:Security xmlns:wsse="http://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-
  wssecurity-secext-1.0.xsd" xmlns:wsu="http://docs.oasis-open.org/wss/2004/01/oasis-
  200401-wss-wssecurity-utility-1.0.xsd">
       <wsse:BinarySecurityToken EncodingType="http://docs.oasis-
  open.org/wss/2004/01/oasis-200401-wss-soap-message-security-1.0#Base64Binary"
  ValueType="http://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-x509-token-profile-
  1.0#X509PKIPathv1" wsu:Id="X509-
  92EB8E5C86227B3244140429163031146">hdjkghjhjkhdjkhjkghsdjkghjkghjghjkdghsdjgshjsg
  dk</wsse:BinarySecurityToken>
       <ds:Signature Id="SIG-33" xmlns:ds="http://www.w3.org/2000/09/xmldsig#">
        <ds:SignedInfo>
            <ds:CanonicalizationMethod Algorithm="http://www.w3.org/2001/10/xml-exc-
  c14n#">
           <ec:InclusiveNamespaces PrefixList="soap web"
  xmlns:ec="http://www.w3.org/2001/10/xml-exc-c14n#"/>
            </ds:CanonicalizationMethod>
         <ds:SignatureMethod Algorithm="http://www.w3.org/2001/04/xmldsig-more#rsa-
  sha256"/>
            <ds:Reference URI="#id-28">
             <ds:Transforms>
               <ds:Transform Algorithm="http://www.w3.org/2001/10/xml-exc-c14n#">
              <ec:InclusiveNamespaces PrefixList="web"
  xmlns:ec="http://www.w3.org/2001/10/xml-exc-c14n#"/>
               </ds:Transform>
             </ds:Transforms>
             <ds:DigestMethod Algorithm="http://www.w3.org/2000/09/xmldsig#sha1"/>
             <ds:DigestValue>9PLZ+5XkhGt9CmUHjYbkG2oxDOs=</ds:DigestValue>
            </ds:Reference>
            <ds:Reference URI="#TS-32">
             <ds:Transforms>
               <ds:Transform Algorithm="http://www.w3.org/2001/10/xml-exc-c14n#">
              <ec:InclusiveNamespaces PrefixList="wsse soap
  web" xmlns:ec="http://www.w3.org/2001/10/xml-exc-c14n#"/>
               </ds:Transform>
             </ds:Transforms>

e-Defter Uygulaması Web Servis Kılavuzu                                    Mayıs/2024
Versiyon : 1.7                                                               10 / 11
            <ds:DigestMethod Algorithm="http://www.w3.org/2000/09/xmldsig#sha1"/>
            <ds:DigestValue>ckh1l2s6r4z2xZLwqbgV8PhzmPA=</ds:DigestValue>
             </ds:Reference>
           </ds:SignedInfo>
        <ds:SignatureValue>sdhgjkhjkdhsgjkhklhfklsdhkljhjkshjkld</ds:SignatureValue>
        <ds:KeyInfo Id="KI-9fhdklkshlkhsdklhdklhklhklhjkhjklhfjklhsjklf">
          <wsse:SecurityTokenReference wsse11:TokenType="http://docs.oasis-
  open.org/wss/2004/01/oasis-200401-wss-x509-token-profile-1.0#X509PKIPathv1"
  wsu:Id="STR-92EB8E5C86227B3244140429163031148" xmlns:wsse11="http://docs.oasis-
  open.org/wss/oasis-wss-wssecurity-secext-1.1.xsd">        <wsse:Reference URI="#X509-
  92EB8E5C86227B3244140429163031146" ValueType="http://docs.oasis-
  open.org/wss/2004/01/oasis-200401-wss-x509-token-profile-1.0#X509PKIPathv1"/>
          </wsse:SecurityTokenReference>
           </ds:KeyInfo>
          </ds:Signature>
       <wsu:Timestamp wsu:Id="TS-32">
        <wsu:Created>2014-07-02T09:00:30.307Z</wsu:Created>
        <wsu:Expires>2014-07-02T09:01:20.307Z</wsu:Expires>
       </wsu:Timestamp>
     </wsse:Security>
    </soap:Header>
   <soap:Body wsu:Id="id-28" xmlns:wsu="http://docs.oasis-open.org/wss/2004/01/oasis-
  200401-wss-wssecurity-utility-1.0.xsd">
     <web:getBatchStatus>
          <paketID>1234567890-201407-YB-000000</paketID>
     </web:getBatchStatus>
     </soap:Body>
    </soap:Envelope>


e-Defter Web Servis Kılavuzu                                                           Mayıs/2024
Versiyon : 1.7                                                                           11 / 11
