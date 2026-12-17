---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/Imzalama_Araci_Kullanim_Kilavuzu-v1.2.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/anasayfa.html"
sayfa: 21
sha256: de01c8dc33a631b6ecad8e846f2da9c2b274e7c32fb9f3bcb23eaa1b6d0aed04
boyut_bayt: 1720321
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

İMZALAMA ARACI
                          Kullanım Kılavuzu


                                   Kasım 2019
                                    ANKARA


İmzalama Aracı Kullanım Kılavuzu                Kasım 2019
Versiyon : 1.2                                       1/21
                                   GELİR İDARESİ BAŞKANLIĞI
                        Denetim ve Uyum Yönetimi Daire Başkanlığı (I)


İmzalama Aracı Kullanım Kılavuzu                                        Kasım 2019
Versiyon : 1.2                                                               2/21
İÇİNDEKİLER
1     Giriş ........................................................................................................................... 5

2     İmzalama Aracı Hakkında ............................................................................................. 5

    2.1     Genel .................................................................................................................. 5

    2.2     Gerekli Programlar ve Ayarlar............................................................................ 5

3     İmzalama Aracı Kullanımı ......................................................................................... 7

    3.1     İmzalama Aracının Çalıştırılması ........................................................................ 7

    3.2     İnternet Tarayıcı Ayarları ................................................................................... 8

    3.3     Internet Exlporer ................................................................................................ 8

    3.4     Google Chrome ................................................................................................ 11

    3.5     Mozilla Firefox.................................................................................................. 13

    3.6     İmzalama Aracının Kapatılması ........................................................................ 15

4     Efatura Portal'e İmzalama Aracı ile Giriş Yapma .................................................... 16

    4.1     İmzalama Arac ile Bir Faturayı Onaylamak ...................................................... 20


İmzalama Aracı Kullanım Kılavuzu                                                                                      Kasım 2019
Versiyon : 1.2                                                                                                                 3/21
   Versiyon       YayımTarihi        Eklenen/Silinen/Değişen                    Açıklama
                                             Bölüm

      1.0         27.04.2016                      --               Kılavuzun ilk yayım tarihi
                                   Efatura Portal İmzalama Aracı
      1.1         03.08.2016              ile Giriş Yapma
                                         Fatura onaylama
      1.2         22.11.2019                       -                  Bağlantı adresleri güncellendi.


İmzalama Aracı Kullanım Kılavuzu                                                      Kasım 2019
Versiyon : 1.2                                                                                  4/21
1. Giriş
        Bu kılavuz Gelir İdaresi Başkanlığınca yürütülen e-Fatura, e-Defter, e-Arşiv ve e-
Bilet projelerinde, sisteme giriş, başvuru ve fatura onaylama aşamalarında kullanılacak
olan imzalama aracı yazılımının kullanımı ile ilgili hususlarda kullanıcıların ihtiyaç
duyacağı temel bilgileri vermek amacıyla hazırlanmıştır.


2. İmzalama Aracı Hakkında

    2.1.         Genel

                 İmzalama aracı, internet tarayıcılarının Java desteğini çekmesinden ve
         çekecek olmasından dolayı geliştirilmiştir. Bu yüzden ileriki dönemlerde
         imzalama aracı kullanılmadan fatura imzalamak, e-Fatura portaline giriş
         yapmak, başvuru yapmak ve Başkanlığın geliştirdiği mali mühür gerektiren
         diğer işlemleri yapmak mümkün olmayabilir.

    2.2.         Gerekli Programlar ve Ayarlar

                 İmzalama aracının çalışması için bilgisayarınızda Java'nın (JRE) en az 1.7
        32 Bit versiyonunun kurulu olması gerekmektedir.

        Kullanıcıların aşağıdaki ayarları yapması gerekebilir.

    1. Bilgisayarınızın Başlat menüsü altında yer alan Denetim Masası (Control Panel)

        (                  ) dizinine ulaşılır.


    2. Denetim Masası içerisinde yer alan Java ikonuna (            ) çift tıklanarak Java
        Kontrol Paneli açılır.

    3. Java kontrol paneli üzerinde Java Sekmesi seçilir ve View butonuna tıklanır.


İmzalama Aracı Kullanım Kılavuzu                                               Kasım 2019
Versiyon : 1.2                                                                      5/21
4. Açılan pencerede yer alan Runtime Parameters alanına


-Djava.security.debug=sunpkcs11 değeri yazılarak OK butonuna tıklanır. Böylelikle
Parametre ayarı tamamlanmış olur.


İmzalama Aracı Kullanım Kılavuzu                                      Kasım 2019
Versiyon : 1.2                                                             6/21
3. İmzalama Aracı Kullanımı

    3.1.         İmzalama Aracının Çalıştırılması

                 Bir önceki bölümde anlatılan ayarlar tamamlandıktan sonra imzalama
    aracını                    çalıştırmak                için                  öncelikle
    https://ebelge.gib.gov.tr/EFaturaWebSocket/EFaturaWebSocket.jnlp      bağlantısından
    EFaturaWebSocket.jnlp dosyası indirilmelidir. İndirilen dosyaya çift tıklanıp
    çalıştırılmalıdır. Eğer herhangi bir onay ekranı gelirse gerekli izinler ve yetkiler
    “Run(Çalıştır)” diyerek verilmelidir.


    Gerekli yetki ve izinler verildikten sonra İmzalama aracı aşağıdaki gibi çalışmaya
    başlayacaktır. Uygulama imza yapılabilmesi için kapatılmamalıdır.


İmzalama Aracı Kullanım Kılavuzu                                             Kasım 2019
Versiyon : 1.2                                                                     7/21
   Bu aşamadan sonra, son adım olarak kullanılan İnternet tarayıcısında gerekli ayarlar
   yapılmalıdır. Bu ayarlar bir sonraki bölümde anlatılmıştır.

    3.2.         İnternet Tarayıcı Ayarları

        e-İmza kullanılması gereken ekranlarda kullanılan tarayıcı "İmza socket
    sunucusuna erişilemedi. Lütfen imza socket yazılımını çalıştırıp sayfayı yenileyiniz."
    şeklinde hata verebilir. Bunun iki sebebi olabilir. Birincisi, 3.1 bölümünde tarif
    edildiği şekilde imzalama aracı yazılımı çalıştırılmamış olabilir, ikincisi ise
    kullandığınız tarayıcı (Chrome,Firefox..vs), imzalama aracı yazılımına erişemiyor
    olabilir. Tarayıcıların imzalama aracına erişebilmesi için bazı ayarların yapılması
    gerekmektedir.

        İmzalama aracı https://localhost:8543 adresi üzerinden mali mühür kullanılan
    ekranlarla iletişimini sağladığı için bu adresin tarayıcıya güvenli bir site olarak
    tanıtılması gerekir. Popüler kullanılan tarayıcılarda bu işlemin nasıl yapılacağı bir
    sonraki bölümde anlatılmıştır.

    Gerekli ayarlar yapıldıktan sonra mali mühür kullanılan ekranlar yeniden açılmalı
    veya sayfa yenilenmeli yukarda belirtilen hatanın alınmadığndan emin olunmalıdır.

    3.3.         Internet Explorer

İmzalama aracını Internet Explorer aracılığıyla kullanabilmek için , Internet Explorer
sürümü 10 ve üzeri olmalıdır.

    1. İnternet Explorer'ın ayarlar bölümü açılır. Security(Güvenlik) sekmesine gelinir.
        Local Intranet(Yerel Intranet) seçilip Sites(Siteler)'e tıklanır. Gelen menüdeki
        varsa      seçili    tüm      seçimler      kaldırılıp    OK'e      basılıp       ayarlar


İmzalama Aracı Kullanım Kılavuzu                                                      Kasım 2019
Versiyon : 1.2                                                                             8/21
        kaydedilir.


    2. Internet Explorer'ın ayarlar bölümü açılır. Content(İçerik) sekmesine gelinir.
        Certificates(Sertifikalar) tıklanır. Gelen menüden Trusted Root Certification
        Authorities(Güvenilen Kök Sertifika Yetkilileri) bölümüne gelinir. Ardınan
        İmport (Al) tıklanır.


    3. Çıkan       ekranda         Next(İleri)   tıklanır.   Tekrar   Next(İleri)      tıklanır.
        https://ebelge.gib.gov.tr/EFaturaWebSocket/certs/localhost.cer              adresinden
        indirilen localhost.cer dosyası Browse(Gözat) butonu ile seçilip Next(İleri)


İmzalama Aracı Kullanım Kılavuzu                                                Kasım 2019
Versiyon : 1.2                                                                          9/21
        tıklanır. Son olarak çıkan uyarı mesajı Yes(Evet) denilerek kabul edilir ve işlem
        bitirilir.


    4. Bu işlemlerin ardından. Tarayıcının adres satırına https://localhost:8543 yazılır ve
        bu adrese gidilir. Çıkan uyarı mesajında ikinci seçenek olan “Continue to this
        website(not recommended) (Bu web sitesine devam et (önerilmez))”. seçilip
        işlem tamamlanır.


İmzalama Aracı Kullanım Kılavuzu                                              Kasım 2019
Versiyon : 1.2                                                                     10/21
    5. Son olarak aşağıdaki ekran gelmelidir. Bu ekran imzalama aracının Internet
        Explorer ile başarılı şekilde iletişim kurduğunu gösterir.


    3.4.         Google Chrome

        İmzalama aracını Google Chrome aracılığyla kullanabilmek için , Google Chrome
sürümü 47 ve üzeri olmalıdır.

    1. Tarayıcının adres satırına https://localhost:8543 yazılır ve bu adrese gidilir.

    2. Tarayıcı aşağıdaki uyarıyı verirse. Gelişmiş bilgileri göster seçilip localhost
        sitesine ilerle (güvenli değil) seçeneği seçilir.


İmzalama Aracı Kullanım Kılavuzu                                                 Kasım 2019
Versiyon : 1.2                                                                           11/21
    3. Son olarak aşağıdaki ekran gelmelidir. Bu ekran imzalama aracının Google
        Chrome ile başarılı şekilde iletişim kurduğunu gösterir.


    3.5.         Mozilla Firefox

İmzalama aracını Mozilla Firefox aracılığıyla kullanabilmek için , Mozilla Firefox sürümü
44 ve üzeri olmalıdır.


İmzalama Aracı Kullanım Kılavuzu                                             Kasım 2019
Versiyon : 1.2                                                                   12/21
    1. Tarayıcının adres satırına https://localhost:8543 yazılır ve bu adrese gidilir.

    2. Tarayıcı aşağıdaki uyarıyı verirse. Tehlikenin farkındayım seçeneği seçilip.
        Ayrıcalık tanı… butonuna tıklanır.


    3. Açılan ekrandan Güvenlik ayrıcalığını doğrula seçilir.


İmzalama Aracı Kullanım Kılavuzu                                                 Kasım 2019
Versiyon : 1.2                                                                           13/21
    4. Son olarak aşağıdaki ekran gelmelidir. Bu ekran imzalama aracının Mozilla
        Firefox ile ile başarılı şekilde iletişim kurduğunu gösterir.


İmzalama Aracı Kullanım Kılavuzu                                        Kasım 2019
Versiyon : 1.2                                                              14/21
    3.6.         İmzalama Aracının Kapatılması

        İmzalama aracı yazılımı istenildiği takdirde pencere kapatma tuşundan veya

Menü->Kapat kullanılarak kapatılabilir.


        Mevcut çalışan bir imzalama aracı varsa ikinci bir program tekrar çalıştırılamaz.


        Açık olan imzalama aracı kapatılıp; yeni bir tanesi açılabilir.


İmzalama Aracı Kullanım Kılavuzu                                              Kasım 2019
Versiyon : 1.2                                                                     15/21
4. Efatura Portal'e İmzalama Aracı ile Giriş Yapma
        e-Fatura Portalına giriş yapmak için öncelikle yukarıda ki adımlar uygulanıp
    imzalama aracı açıldıktan sonra tarayıcıya https://portal.efatura.gov.tr/efatura/
    internet adresi yazılır. Açılan ekranda imzalama aracı desteğiyle giriş yapmak için
    tıklayın kısmı seçilir.


İmzalama Aracı Kullanım Kılavuzu                                           Kasım 2019
Versiyon : 1.2                                                                  16/21
    Ekranda çıkan Önemli Uyarıyı resimde görüldüğü yerden kapatıyoruz.


    Ekrana gelen kısımdan başla’ya basılır.


İmzalama Aracı Kullanım Kılavuzu                                         Kasım 2019
Versiyon : 1.2                                                               17/21
    Çıkan ekranda Akıllı kartınızın işlemcisi seçilip akıllı kart şifreniz girildikten sonra
    Tamam tıklanır.


    Ekrana gelen Sertifika Bilgilerinden sonra Tamam seçilir.


İmzalama Aracı Kullanım Kılavuzu                                               Kasım 2019
Versiyon : 1.2                                                                      18/21
    Daha sonra Sisteme giriş yapabilmeniz için imzalamanız gereken metin altında ki
    İmzala’ya basıldıktan sonra sisteme giriş yapılır.


İmzalama Aracı Kullanım Kılavuzu                                       Kasım 2019
Versiyon : 1.2                                                              19/21
4.1 İmzalama aracı ile bir faturayı onaylamak
    Taslaklarda bulunan faturamızı seçip Onay(imza Aracıyla) ’ya basıp faturamızı
    onaylıyoruz.


İmzalama Aracı Kullanım Kılavuzu                                      Kasım 2019
Versiyon : 1.2                                                            20/21
    İmzalama aracı ile fatura onaylama işlemi gerçekleşmiştir.


İmzalama Aracı Kullanım Kılavuzu                                 Kasım 2019
Versiyon : 1.2                                                       21/21
