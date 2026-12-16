---
tur: "Yeni Nesil ÖKC (ynokc.gib.gov.tr)"
baslik: "Ödeme Kaydedici Cihaz Mali Rapor Bildirim Teknik Kılavuz (Sürüm 1.0)"
kaynak: "https://ynokc.gib.gov.tr/UploadedFiles/Files/YN_OKC_Mali_Rapor_Bildirim_Teknik_Kilavuz_v1_20062024.pdf"
gib_sayfa: "https://ynokc.gib.gov.tr/Home/Mevzuat"
sayfa: 42
sha256: 9cf1e917dbd3b1aa4694f0c59b43fd1f7c64244ffd0d13381cfba7a7d6ac3a98
boyut_bayt: 1575155
donusturme: "pdftotext"
alindi: 2026-12-16
---

# Ödeme Kaydedici Cihaz Mali Rapor Bildirim Teknik Kılavuz (Sürüm 1.0)

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

ÖDEME KAYDEDİCİ CİHAZ
     MALİ RAPOR BİLDİRİM TEKNİK
                                  KILAVUZU
                                        (Sürüm 1.0)


                                     20 Haziran 2024

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                       1/42
1       ESKİ NESİL ÖDEME KAYDEDİCİ CİHAZ MALİ RAPOR GÖNDERİMİ ................................................... 3
    1.1 GİRİŞ ................................................................................................................................................ 3
    1.2 EN ÖKC MALİ RAPORU (GENEL) ........................................................................................................... 3
       1.2.1    EN ÖKC Mali Raporu Veri Formatı ........................................................................................ 3
       1.2.2    XSD Gösterimi ....................................................................................................................... 4
       1.2.3    EN ÖKC Mali Raporu Elemanları (Genel) .............................................................................. 4
    1.3 EN ÖKC MALİ RAPORU (DETAY) ........................................................................................................... 6
       1.3.1    EN ÖKC Mali Raporu Elemanları (Detay) .............................................................................. 6
             1.3.1.1           baslik ......................................................................................................................................... 6
             1.3.1.2           mRapor...................................................................................................................................... 8
       1.3.2   EN ÖKC Mali Raporunun Hazırlanması ve Gönderilme Zamanı .......................................... 10
    1.4 EN ÖKC MALİ RAPOR BİLDİRİMİNDE DİKKAT EDİLECEK DİĞER HUSUSLAR .................................................... 11
       1.4.1   Bildirim Yöntemi ................................................................................................................. 11
       1.4.2   EN ÖKC Mali Raporuna İlişkin Sorumluluk .......................................................................... 11
       1.4.3   Mali Raporun Dijital Vergi Dairesi Üzerinden Erişilen İnternet Vergi Dairesinde
       Görüntülenmesi ve Güncellenmesi .................................................................................................... 11
    1.5 EN ÖKC MALİ RAPOR BİLDİRİM YÖNTEMİ TERCİHİ.................................................................................. 11
       1.5.1   Genel Hususlar .................................................................................................................... 11
       1.5.2   Bildirim Yönteminin Tercih Edilmesi.................................................................................... 12
       1.5.3   Bildirim Yöntemi Tercihinde Bulunmak Zorunda Olmayan Mükellefler .............................. 13
2       YENİ NESİL ÖDEME KAYDEDİCİ CİHAZ MALİ RAPOR GÖNDERİMİ ................................................ 14
    2.1 GİRİŞ .............................................................................................................................................. 14
    2.2 YN ÖKC MALİ RAPORU (GÜNLÜK VE AYLIK) .......................................................................................... 14
       2.2.1    YN ÖKC Mali Raporu Veri Formatı ...................................................................................... 14
       2.2.2    XSD Gösterimi ..................................................................................................................... 15
       2.2.3    YN ÖKC Mali Raporu Elemanları (Genel) ............................................................................ 15
    2.3 YN ÖKC AYLIK SATIŞ RAPORU ............................................................................................................. 17
       2.3.1    YN ÖKC Aylık Satış Raporu Elemanları (Detay) ................................................................... 17
             2.3.1.1           baslik ....................................................................................................................................... 17
             2.3.1.2           ymRapor .................................................................................................................................. 20
       2.3.2 YN ÖKC Aylık Satış Raporlarının Hazırlanması ve Gönderilme Zamanı ............................... 26
    2.4 YN ÖKC GÜNLÜK SATIŞ RAPORU ......................................................................................................... 27
       2.4.1 YN ÖKC Günlük Satış Raporu Elemanları (Detay) ................................................................ 27
             2.4.1.1           baslik ....................................................................................................................................... 27
             2.4.1.2           ymRapor .................................................................................................................................. 29
       2.4.2   YN ÖKC Günlük Satış Raporların Hazırlanması ve Gönderilme Zamanı .............................. 40
    2.5 YN ÖKC MALİ RAPOR BİLDİRİMİNDE DİKKAT EDİLECEK DİĞER HUSUSLAR .................................................... 40
       2.5.1   YN ÖKC Mali Rapor Bildirimini Farklı Yöntemle Gönderme Talebi ...................................... 40
       2.5.2   Mali Raporun Dijital Vergi Dairesi Üzerinden Erişilen İnternet Vergi Dairesinde
       Görüntülenmesi ve Güncellenmesi .................................................................................................... 41
3       DİĞER HUSUSLAR VE YÜRÜRLÜK ................................................................................................ 41


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                                                                                                    2/42
1     ESKİ NESİL ÖDEME KAYDEDİCİ CİHAZ MALİ RAPOR GÖNDERİMİ

     1.1   Giriş

   Bu bölümde, 30/9/2017 tarihli ve 30196 sayılı Resmi Gazete’de yayımlanan 483 Sıra
No.lu Vergi Usul Kanunu Genel Tebliğinin 3 üncü maddesine göre mevcut Eski Nesil
Ödeme Kaydedici Cihazlarını (EN ÖKC) mali hafızaları doluncaya kadar kullanma
imkânı getirilen mükelleflerden, aynı Tebliğin 4 üncü maddesinin birinci fıkrasının (a) ve
(b) bendinde belirtilen yöntem ile ÖKC günlük kapanış (Z) raporlarına ait mali bilgileri
elektronik ortamda Gelir İdaresi Başkanlığı Bilgi Sistemine (GİB Teknoloji) bildirmeyi
tercih edenler tarafından düzenlenecek EN ÖKC Mali Raporu’nun formatı, içeriği,
XML şema yapısı, GİB Teknolojiye bildirilme usulü ve bildirim zamanına ilişkin
hususlar açıklanmaktadır. Başkanlık, anılan fıkranın (c) bendi kapsamında Dijital Vergi
Dairesinden erişilen İnternet Vergi Dairesi üzerinden yapılacak bildirimlerin formatını,
standardını ve içeriğini ayrıca belirlemeye yetkilidir. EN ÖKC Mali Raporu kullanılan
her bir EN ÖKC için ayrı ayrı hazırlanacaktır.
     EN ÖKC Mali Raporu bu Kılavuzda belirtilen şemaya göre oluşturulmalıdır.
  Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup
Language-Genişletilebilir İşaretleme Dili) ve adı geçen diğer kavramlar hakkında temel
düzeyde bilgi sahibi olunması gerekmektedir.
   Kılavuzda verilen örnekler, şema yapısında yer alan elemanların kullanım şeklini
gösterme amacıyla hazırlanmış olup, mükelleflerin hazırlayacağı raporlarda elemanların
kullanımı bakımından bağlayıcı değildir.

     1.2   EN ÖKC Mali Raporu (Genel)

       1.2.1 EN ÖKC Mali Raporu Veri Formatı

      EN ÖKC Mali Rapor formatında bulunan elemanların kullanım şeklinin
açıklanması, XSD (XML Schema Definition - XML Şema Gösterimi) gösterimi,
elemanların tanımlanması, kardinaliteleri ve örnek kullanımlarının gösterimi bu bölümde
açıklanmıştır.
      EN ÖKC Mali Raporuna ilişkin her bir eleman açıklanırken aşağıdaki tablo yapısı
kullanılmıştır.

    [Eleman: Adı]         [Eleman: Tanımı]
    Kardinalite           Bu    bölümde       elemanın     kardinalitesi    sunulmaktadır.
                          Kardinaliteler aşağıdaki şekilde olabilir:
                          Zorunlu (1): Eleman zorunlu ve mutlaka bir tane bulunmak
                          zorundadır.
                          Zorunlu (1..n): Eleman zorunlu ve en az bir tane bulunmak
                          zorundadır. Eleman birden fazla tekrarlayabilir.
                          Seçimli (0..1): Eleman seçimlidir ve en çok bir tane bulunabilir.
                          Seçimli (0..n): Eleman seçimlidir ve birden fazla tekrarlayabilir.
    Açıklama              Elemanın ne amaçla kullanıldığı bu bölümde açıklanmaktadır.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                       3/42
 Kullanım                 Elemanın nasıl kullanılacağı, diğer elemanlar arasındaki
                          ilişkiler, elemanın veri tipi, elemandaki kısıtlar detaylı olarak bu
                          bölümde açıklanmaktadır.
 Örnek                    Eleman için bir veya daha çok XML örneği bu bölümde
                          sunulmaktadır.

      1.2.2 XSD Gösterimi

      EN ÖKC Mali Raporu belgesi oluşturulurken kullanılacak olan şema e-Arşiv
(eArsiv.xsd) şemasıdır.
     EN ÖKC Mali Raporu belgesi oluşturulurken e-Arşiv şemasındaki sadece EN ÖKC
Mali Raporuyla ilgili alanlar kullanılmalıdır. Diğer alanlar kullanılmayacaktır.
      EN ÖKC Mali Raporu belgesine ait XSD şemasının ana elemanlarının gösterimi
aşağıdaki gibidir.


      1.2.3 EN ÖKC Mali Raporu Elemanları (Genel)

      EN ÖKC Mali Raporu belgesine ait XSD şemasında yer alan ana elemanların
içeriğine ilişkin açıklamalar, aşağıdaki tabloda yer almaktadır. EN ÖKC Mali Rapor
belgesinde baslik ve mRapor alanları kullanılacaktır.
     Diğer alanlar, diğer (e-Arşiv, e-Müstahsil Makbuzu, e-Serbest Meslek Makbuzu
vb.) raporlara ait olup, EN ÖKC Mali Rapor belgesiyle herhangi bir ilgisi
bulunmamaktadır.

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                        4/42
 No           Eleman Adı                                           İçerik
 1     baslik                          Rapora ait başlık verileri.
 8     mRapor                          EN ÖKC Mali Raporundaki veriler.
 9     ymRapor                         YN ÖKC Mali Raporundaki veriler.
                                       (EN ÖKC Mali Raporunda bu alan kullanılmayacaktır)

       Tabloda yer alan “EN ÖKC Mali Rapor” belgesine ait ana elemanların
açıklamaları izleyen bölümde yapılacaktır.
       Açıklama yöntemi olarak öncelikle elemanın adı, açıklaması, kullanım şekli ve
örneklere yer verilecektir.
      EN ÖKC’lerden her takvim ayı için oluşturulan “EN ÖKC Mali Raporu”nun GİB
Teknolojiye gönderilmesi gerekmektedir.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                       5/42
   1.3    EN ÖKC Mali Raporu (Detay)

      1.3.1 EN ÖKC Mali Raporu Elemanları (Detay)

             1.3.1.1 baslik

 baslik              Başlık
 Diyagram


 Kardinalite         Zorunlu (1)
 Açıklama            Bu eleman, başlık bilgilerinin taşındığı gruptur.

             1.3.1.1.1 Version

 Version           Versiyon Numarası
 Kardinalite       Zorunlu (1)
 Açıklama          Rapor belgesinin versiyon numarası yazılacaktır. Bu değer “1.0” dır.
 Kullanım          1.0
 Örnek             <versiyon>1.0</versiyon>

             1.3.1.1.2 Mukellef

 Mukellef          Mükellef
 Kardinalite       Zorunlu (1)
                   Raporun sahibi mükellefin VKN ya da T.C. kimlik numarasının
 Açıklama
                   yazılacağı alandır. Gerçek/tüzel kişilik durumuna göre seçilmelidir.
 Kullanım          Numerik
 Örnek             <vkn>9999999999</vkn> ya da
                   <tckn>99999999999</tckn>


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                   6/42
             1.3.1.1.3 hazirlayan

 hazirlayan        Hazırlayan
 Kardinalite       Zorunlu (1)
                   Raporu hazırlayan mükellefin kendisi ise kendi VKN ya da T.C.
                   kimlik numarasının, özel entegratör/ÖKC TSM Merkezi ise özel
 Açıklama
                   entegratörün/TSM’nin VKN’sinin yazılacağı alandır. Gerçek veya
                   tüzel kişilik durumuna göre seçilmelidir.
 Kullanım          Numerik
 Örnek             <vkn>9999999999</vkn> ya da
                   <tckn>99999999999</tckn>

             1.3.1.1.4 raporNo

 raporNo           Rapor Numarası
 Kardinalite       Zorunlu (1)
                   Rapor numarası yazılacaktır.
 Açıklama          Rapor numarası tekil olan UUID formatında olmalıdır.
                   Büyük-küçük harf duyarlılığı bulunmaktadır.
 Kullanım          Alfa numerik
 Örnek             <raporNo>229ABF7D-16EF-498A-8FCE-
                   0CAC221459CC</raporNo>

             1.3.1.1.5 donemBaslangicTarihi

 donemBaslangicTarihi           Dönem Başlangıç Tarihi
 Kardinalite                    Zorunlu (1)
                                ÖKC ile gerçekleştirilen satışlara ait mali bilginin (Aylık
                                Toplam Satış Tutarı ve Aylık Toplam KDV Tutarı)
 Açıklama
                                dönemi aylık dönemler olacağından, ilgili ayın başlangıç
                                tarihi yazılmalıdır.
 Kullanım                       Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                          <donemBaslangicTarihi>
                                2024-08-01</donemBaslangicTarihi>

             1.3.1.1.6 donemBitisTarihi

 donemBitisTarihi         Dönem Bitiş Tarihi
 Kardinalite              Zorunlu (1)
                          ÖKC ile gerçekleştirilen satışlara ait mali bilginin (Aylık
 Açıklama                 Toplam Satış Tutarı ve Aylık Toplam KDV Tutarı) dönemi aylık
                          dönemler olacağından, ilgili ayın bitiş tarihi yazılmalıdır.
 Kullanım                 Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                    <donemBitisTarihi>
                          2024-08-31</donemBitisTarihi>

             1.3.1.1.7 bolumBaslangicTarihi

 bolumBaslangicTarihi          Bölüm Başlangıç Tarihi

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                      7/42
 Kardinalite                   Zorunlu (1)
                               Bu elemana mali raporun birden çok bölüme, parçaya
                               ayrılması halinde ilgili bölümün, parçanın başlangıç tarihi
 Açıklama
                               yazılacaktır.
                               Tek bölüm ise dönem başlangıç tarihi ile aynı olacaktır.
 Kullanım                      Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                         <bolumBaslangicTarihi>
                               2024-08-01</bolumBaslangicTarihi>

             1.3.1.1.8 bolumBitisTarihi

 bolumBitisTarihi         Bölüm Bitiş Tarihi
 Kardinalite              Zorunlu (1)
                          Bu elemana mali raporun birden çok bölüme, parçaya ayrılması
 Açıklama                 halinde ilgili bölümün, parçanın bitiş tarihi yazılacaktır.
                          Tek bölüm ise dönem bitiş tarihi ile aynı olacaktır.
 Kullanım                 Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                    <bolumBitisTarihi>
                          2024-08-01</bolumBitisTarihi>

             1.3.1.1.9 bolumNo

 bolumNo                  Bölüm Numarası
 Kardinalite              Zorunlu (1)
                          Bu elemana mali raporun birden çok bölüme, parçaya ayrılması
 Açıklama                 halinde ilgili bölümün, parçanın numarası yazılacaktır.
                          Tek bölüm/parça ise 1 yazılacaktır.
 Kullanım                 Numerik
 Örnek                    <bolumNo>1</bolumNo>

             1.3.1.1.10 signature

 signature                İmza Bilgisi
 Kardinalite              Zorunlu (1)
 Açıklama                 Bu elemanda XAdES-A imza bilgisi yer alacaktır.

             1.3.1.2 mRapor

 Satir                    EN ÖKC Mali Raporundaki Veri Satırları


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                     8/42
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Bu eleman ÖKC’den düzenlenen mali raporun bilgilerinin
 Açıklama                 taşındığı elemandır. Rapora konu olan mükellefin ÖKC
                          bilgilerini ve yapılan satış işlemlerine ait mali verileri tutar.

             1.3.1.2.1 mRaporNo

 mRaporNo          Mali Rapor Numarası
 Kardinalite       Zorunlu (1)
                   EN ÖKC Mali Rapor numarası yazılacaktır.
 Açıklama          EN ÖKC Mali Rapor numarası tekil olan UUID formatında olmalıdır.
                   Büyük-küçük harf duyarlılığı bulunmaktadır.
 Kullanım          Alfa numerik
 Örnek             <raporNo>229ABF7D-3306-498A-8FCE-
                   0CAC221459CC</raporNo>

             1.3.1.2.2 OkcSicilNo

 OkcSicilNo        OKC Sicil Numarası
 Kardinalite       Zorunlu (1)
 Açıklama          ÖKC Firma Kodu ile birlikte Cihaz Sicil No’su yazılacaktır.
 Kullanım          Alfa numerik
 Örnek             <okcSicilNo>###############</okcSicilNo>

             1.3.1.2.3 satisTutar

 satisTutar        OKC Satış Tutarı
 Kardinalite       Zorunlu (1)
 Açıklama          ÖKC’den gerçekleştirilen satışların toplam tutarı yazılacaktır.
 Kullanım          Numerik
 Örnek             <satisTutar>1000</satisTutar >

             1.3.1.2.4 vergi

 vergi                    Vergi


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                      9/42
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Yapılan satışlardan elde edilen vergilerin, vergi tiplerine göre
 Açıklama
                          tutarlarının yazılacağı alandır.
                          <vergi>
                            <vergiAdi>KDV</vergiAdi>
                            <vergiTutar>180</ vergiTutar >
                          </vergi>
 Örnek
                          <vergi>
                             < vergiAdi >OTV</vergiAdi>
                             < vergiTutar >200</ vergiTutar >
                          </vergi>

      1.3.2 EN ÖKC Mali Raporunun Hazırlanması ve Gönderilme Zamanı

      EN ÖKC Mali Raporunun dönemi takvim yılının aylık dönemleridir. Söz konusu
raporlar aylık dönemler itibarıyla bu Kılavuzun 1.3.1 maddesindeki bilgilere ve bu
Kılavuzda belirtilen standartlara göre hazırlanmalı ve XAdES-A standardı kullanılarak
mali mühür ile imzalanmalıdır.
      EN ÖKC Mali Raporlarında, rapor döneminin başlangıç ve bitiş tarihi ilgili ayın ilk
günü ile son günü olarak bildirilmelidir. Örneğin, Eylül 2024 ayına ilişkin ÖKC’lerden
gerçekleştirilen perakende mal ve hizmet satışlarına ilişkin bilgilerin (Aylık olarak cihaz
bazında toplam satış hasılatı ve toplam KDV tutarının) bildirileceği, EN ÖKC Mali
Raporunda, raporun başlangıç tarihi 1/9/2024 ile bitiş tarihi 30/9/2024 olarak
yazılmalıdır.
       Bu şekilde aylık hazırlanan EN ÖKC Mali Raporları, 483 Sıra No.lu Vergi Usul
Kanunu Genel Tebliğinin 4 üncü maddesinin birinci fıkrasının (a) ve (b) bendinde
belirtilen yöntem ile bildirmeyi tercih eden mükellefler tarafından ilgili olduğu ayı takip
eden ayın 15 inci günü sonuna kadar, GİB Teknolojiye elektronik ortamda
gönderilmelidir.
      483 Sıra No.lu Vergi Usul Kanunu Genel Tebliğinin 4 üncü maddesinin birinci
fıkrasının (c) bendinde belirtilen yöntem ile bildirmeyi tercih eden mükellefler ise EN
ÖKC Mali Raporlarını KDV beyannamesinin verilme süresi içinde Dijital Vergi Dairesi
üzerinden erişilen İnternet Vergi Dairesinden göndermelidir.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                    10/42
   1.4    EN ÖKC Mali Rapor Bildiriminde Dikkat Edilecek Diğer Hususlar

      1.4.1 Bildirim Yöntemi

      EN ÖKC kullanan mükellefler EN ÖKC Mali Raporları göndermek için 483 Sıra
No.lu Vergi Usul Kanunu Genel Tebliğinde belirtilen (ÖKC TSM Merkezleri, Özel
Entegratörler, İnternet Vergi Dairesi portalı) yöntemlerden birini tercih etmelidirler.
Tercihte bulunmayan mükelleflerin Dijital Vergi Dairesinden üzerinden erişilen İnternet
Vergi Dairesi üzerinden bildirimde bulunacağı kabul edilecektir.
    Söz konusu EN ÖKC Mali Raporu, tercih edilen yönteme göre bu Kılavuzun 1.3.2
maddesinde belirtilen sürelerde elektronik ortamda GİB Teknolojiye iletilmelidir.

      1.4.2 EN ÖKC Mali Raporuna İlişkin Sorumluluk

       483 Sıra No.lu Vergi Usul Kanunu Genel Tebliğinin “Sorumluluk ve cezai
müeyyide” başlıklı 13 üncü maddesinin birinci fıkrasında belirtildiği üzere perakende mal
satışları ve hizmet ifalarına ilişkin olarak ÖKC’lerden düzenlenen ÖKC günlük kapanış
(Z) raporlarına ait bilgileri elektronik ortamda hazırlayıp belirtilen yöntemlerden biri ile
GİB Teknolojiye iletilme zorunluluğu getirilen mükellefler, mali raporlarının içeriğinde
yer verdikleri mali bilgilerin doğruluğundan sorumludurlar.

      1.4.3 Mali Raporun Dijital Vergi Dairesi Üzerinden Erişilen İnternet Vergi
             Dairesinde Görüntülenmesi ve Güncellenmesi

      Başkanlığımıza iletilen EN ÖKC Mali Raporları Dijital Vergi Dairesinde yer alan
ÖKC İşlemleri bölümündeki Eski Nesil ÖKC Mali Rapor Bildirimleri alanından kontrol
edilebilecektir. Hatalı bildirimler ise tercih edilen yöntem ile tüm bilgileri kapsayan yeni
bir rapor gönderilerek düzeltilebilecektir.

      EN ÖKC Mali Raporlarında yer alan bilgilerin hatalı olduğunun anlaşılması
durumunda 213 sayılı Vergi Usul Kanununun cezai hükümleri saklı kalmak kaydıyla
(Bildirim süresinden sonra düzeltme yapılması durumunda cezai sorumluluk söz konusu
olabilecek olup, bildirim süresi içinde yapılan düzeltmelerle ilgili herhangi bir cezai
sorumluluk söz konusu olmayacaktır.) gerekli düzeltme işlemleri yapılabilecektir.

   1.5    EN ÖKC Mali Rapor Bildirim Yöntemi Tercihi

      1.5.1 Genel Hususlar

      EN ÖKC kullanmakta olan mükelleflerin 1/1/2019 tarihinden itibaren ÖKC’lerden
gerçekleştirilen işlemlere ilişkin mali raporlarını 483 Sıra No.lu Vergi Usul Kanunu
Genel Tebliğinin 4 üncü maddesinin birinci fıkrasında belirtilen yöntemlerden birini
seçerek GİB Teknolojiye elektronik ortamda bildirmeleri gerekmektedir.
      Ancak mükellefler tercih ettikleri yöntemi değiştirebilirler. Tercih bildirim
ekranına https://portal.efatura.gov.tr/OkcBasvuru/ internet adresinden erişilebilecek
olup uygulamaya Dijital Vergi Dairesi kullanıcı kodu ve şifresi ile giriş sağlanabilecektir.

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                    11/42
       Hali hazırda Dijital Vergi Dairesi kullanıcı kodu ve şifresine sahip olanlar ile
elektronik ortamda beyanname gönderme amacıyla Dijital Vergi Dairesi kullanıcı kodu
ve şifresine sahip olanlar bu şifreleri ile Tercih Ekranı uygulamasına girebileceklerdir.
      Kullanıcı kodu ve şifresi bulunmayan mükellefler, bağlı oldukları vergi dairesine
başvurarak kullanıcı kodu ve şifresi temin edebileceği gibi, https://dijital.gib.gov.tr/
adresinde yer alan “Kayıt Ol” butonuna tıklayıp, gerekli bilgileri doldurmak suretiyle de
kullanıcı kodu ve şifresi oluşturabilirler.
      ÖKC TSM Merkezi veya e-Arşiv özel entegratörü üzerinden EN ÖKC Mali
Raporlarını göndermeyi tercih eden mükelleflerin, ilgili ÖKC TSM Merkezi veya e-Arşiv
özel entegratörü ile gerekli hizmet anlaşmalarını, EN ÖKC Mali Rapor bildirimlerini
gerçekleştirmeden önce, yapmaları gerekmektedir.

       Ayrıca söz konusu tercih ekranının alt bölümünde mükellefin adına GİB
Teknolojide kayıtlı bulunan EN ve YN ÖKC’lerin listesine yer verilmiştir. Tercih
yapılmadan önce bu cihaz bilgilerinin kontrol edilmesi gerekmektedir. Listede yer alan
bilgilerde hata veya eksiklik olması durumunda EN ÖKC’ler için bağlı bulunan vergi
dairesine; YN ÖKC’ler için yetkili ÖKC firmasına başvuruda bulunulması
gerekmektedir.
     Ödeme kaydedici cihaz listesine Dijital Vergi Dairesi üzerinden erişilen İnteraktif
Vergi Dairesi uygulamasında Bilgilerim sekmesinin altında yer verilen Ödeme Kaydedici
Cihazlarım bölümünden de erişilmesi mümkün bulunmaktadır.
      EN ÖKC’lerden gerçekleştirilen işlemlere ait mali raporun GİB Teknolojiye
elektronik ortamda hangi yöntem ile gönderilmek istendiği, ilgili alanda yer alan
seçeneklerden bir tanesi seçildikten sonra “Bildirimi Kaydet” butonuna tıklanarak GİB
Teknolojiye iletilecektir.
      Tercih edilen yöntemin değiştirilmesi gerektiğinde, anılan ekrana giriş yapıldıktan
sonra, bildirim yöntemi yeni talebe göre seçilip tercih yöntemi değiştirilebilir.

      1.5.2 Bildirim Yönteminin Tercih Edilmesi

     EN ÖKC Mali Raporlarını “ÖKC TSM Merkezi Üzerinden” göndermeyi tercih
eden mükellefler, hizmetinden yararlanacağı ÖKC TSM Merkezini listeden
seçeceklerdir. GİB Teknolojiye EN ÖKC Mali Raporları sadece seçilen ÖKC TSM
Merkezi gönderebilecektir.
      EN ÖKC Mali Raporlarını “e-Arşiv Özel Entegratörü Üzerinden” göndermeyi
tercih eden mükellefler, mali raporlarda yer alan bilgileri e-Arşiv özel entegratör
kuruluşuna iletecek ve söz konusu bilgiler e-Arşiv özel entegratörü tarafından GİB
Teknolojiye elektronik ortamda gönderilecektir.
      e-Arşiv uygulamasından kendi bilgi işlem sistemlerinin entegrasyonu (doğrudan
entegrasyon) yöntemi ile yararlanan mükellefler, EN ÖKC Mali Raporlarını kendileri bu
Kılavuzda yer alan esaslara göre GİB Teknolojiye göndereceklerdir.
     EN ÖKC Mali Raporlarını “İnternet Vergi Dairesi Üzerinden” göndermeyi tercih
eden mükellefler, Dijital Vergi Dairesi üzerinden erişilen İnternet Vergi Dairesinde yer

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                 12/42
alan işlem adımlarını takip ederek mali raporlarına ilişkin bilgileri GİB Teknolojiye
göndereceklerdir.


      1.5.3 Bildirim Yöntemi Tercihinde Bulunmak Zorunda Olmayan Mükellefler

      Muhasebe ve defter kayıtlarını 486 Sıra No.lu Vergi Usul Kanunu Genel Tebliği
uyarınca “Defter Beyan Sistemi” üzerinde oluşturması gereken mükellefler, (Z)
Raporlarına ilişkin kayıtlarını da anılan sisteme girmek zorunda olduklarından bu
mükelleflerin EN ÖKC Mali Raporunu GİB Teknolojiye gönderme zorunluluğu
bulunmamaktadır.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                              13/42
2     YENİ NESİL ÖDEME KAYDEDİCİ CİHAZ MALİ RAPOR GÖNDERİMİ

     2.1    Giriş

  Bu bölümde, ÖKC TSM Merkezlerinin Yeni Nesil Ödeme Kaydedici Cihazlara (YN
ÖKC) ait mali bilgileri elektronik ortamda GİB Teknolojiye bildirilmesi için
düzenlenecek YN ÖKC Mali Raporu’nun formatı, içeriği, standardı, XML şema yapısı,
GİB Teknolojiye bildirilme usulü ve bildirim zamanına ilişkin hususlar açıklanmaktadır.
YN ÖKC Mali Raporları kullanılan her bir YN ÖKC için ayrı ayrı hazırlanacaktır.
     YN ÖKC Mali Raporu bu bölümde belirtilen şemaya göre oluşturulmalıdır.
  Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup
Language-Genişletilebilir İşaretleme Dili) ve adı geçen diğer kavramlar hakkında temel
düzeyde bilgi sahibi olunması gerekmektedir.
   Kılavuzda verilen örnekler, şema yapısında yer alan elemanların kullanımının şeklini
gösterme amacıyla hazırlanmış olup, mükelleflerin hazırlayacağı raporlarda elemanların
kullanımı bakımından bağlayıcı değildir.

     2.2    YN ÖKC Mali Raporu (Günlük ve Aylık)

       2.2.1 YN ÖKC Mali Raporu Veri Formatı

      YN ÖKC Mali Rapor formatında bulunan elemanların kullanım şeklinin
açıklanması, XSD (XML Schema Definition - XML Şema Gösterimi) gösterimi,
elemanların tanımlanması, kardinaliteleri ve örnek kullanımlarının gösterimi bu bölümde
açıklanmıştır.
      YN ÖKC Mali Raporuna ilişkin her bir eleman açıklanırken aşağıdaki tablo yapısı
kullanılmıştır.

    [Eleman: Adı]         [Eleman: Tanımı]
    Kardinalite           Bu      bölümde      elemanın      kardinalitesi    sunulmaktadır.
                          Kardinaliteler aşağıdaki şekilde olabilir:
                           Zorunlu (1): Eleman zorunlu ve mutlaka bir tane bulunmak
                           zorundadır.
                           Zorunlu (1..n): Eleman zorunlu ve en az bir tane bulunmak
                           zorundadır. Eleman birden fazla tekrarlayabilir.
                           Seçimli (0..1): Eleman seçimlidir ve en çok bir tane bulunabilir.
                           Seçimli (0..n): Eleman seçimlidir ve birden fazla tekrarlayabilir.
    Açıklama              Elemanın ne amaçla kullanıldığı bu bölümde açıklanmaktadır.
    Kullanım              Elemanın nasıl kullanılacağı, diğer elemanlar arasındaki
                          ilişkiler, elemanın veri tipi, elemandaki kısıtlar detaylı olarak bu
                          bölümde açıklanmaktadır.
    Örnek                 Eleman için bir veya daha çok XML örneği bu bölümde
                          sunulmaktadır.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                       14/42
      2.2.2 XSD Gösterimi

      YN ÖKC Mali Raporu belgesi oluşturulurken kullanılacak olan şema e-Arşiv
(eArsiv.xsd) şemasıdır.
     YN ÖKC Mali Raporu belgesi oluştururken e-Arşiv şemasındaki sadece YN ÖKC
Mali Raporuyla ilgili alanlar kullanılmalıdır. Diğer alanlar kullanılmayacaktır.
      YN ÖKC Mali Raporu belgesine ait XSD şemasının ana elemanlarının gösterimi
aşağıdaki gibidir.


      2.2.3 YN ÖKC Mali Raporu Elemanları (Genel)

      YN ÖKC Mali Raporu belgesine ait XSD şemasında yer alan ana elemanların
içeriğine ilişkin açıklamalar, aşağıdaki tabloda yer almaktadır. YN ÖKC Mali Rapor
belgesinde baslik ve ymRapor alanları kullanılacaktır.
     Diğer alanlar, diğer (e-Arşiv, e-Müstahsil Makbuzu, e-Serbest Meslek Makbuzu
vb.) raporlara ait olup, YN ÖKC Mali Rapor belgesiyle herhangi bir ilgisi
bulunmamaktadır.
 No             Eleman Adı                                         İçerik
 1     baslik                          Rapora ait başlık verileri.
 8     mRapor                          EN ÖKC Mali Raporundaki veriler.
                                       (YN ÖKC Mali Raporunda bu alan kullanılmayacaktır.)
  9    ymRapor                         YN ÖKC Mali Raporundaki veriler.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                      15/42
      Tabloda yer alan “YN ÖKC Mali Rapor” belgesine ait ana elemanların açıklamaları
izleyen bölümde yapılacaktır. Açıklama yöntemi olarak öncelikle elemanın adı,
açıklaması, kullanım şekli ve örneklere yer verilmiştir.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                              16/42
   2.3    YN ÖKC Aylık Satış Raporu

      2.3.1 YN ÖKC Aylık Satış Raporu Elemanları (Detay)

             2.3.1.1 baslik

 baslik              Başlık
 Diyagram


 Kardinalite         Zorunlu (1)
 Açıklama            Bu eleman, başlık bilgilerinin taşındığı gruptur.

             2.3.1.1.1 Version

 Version           Versiyon Numarası
 Kardinalite       Zorunlu (1)
 Açıklama          Rapor belgesinin versiyon numarası yazılacaktır. Bu değer “1.0” dır.
 Kullanım          1.0
 Örnek             <versiyon>1.0</versiyon>

             2.3.1.1.2 Mukellef

 Mukellef          Mükellef
 Kardinalite       Zorunlu (1)
                   Raporu hazırlayan özel entegratör/ÖKC TSM Merkezi ise özel
                   entegratörün/TSM’nin VKN’sinin ya da T.C. kimlik numarasının
 Açıklama
                   yazılacağı alandır. Gerçek veya tüzel kişilik durumuna göre
                   seçilmelidir.
 Kullanım          Numerik
YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                  17/42
 Örnek             <vkn>9999999999</vkn> ya da
                   <tckn>99999999999</tckn>

             2.3.1.1.3 hazirlayan

 hazirlayan        Hazırlayan
 Kardinalite       Zorunlu (1)
                   Raporu hazırlayan özel entegratör/ÖKC TSM Merkezi ise özel
                   entegratörün/TSM’nin VKN’sinin ya da T.C. kimlik numarasının
 Açıklama
                   yazılacağı alandır. Gerçek veya tüzel kişilik durumuna göre
                   seçilmelidir.
 Kullanım          Numerik
 Örnek             <vkn>9999999999</vkn> ya da
                   <tckn>99999999999</tckn>

             2.3.1.1.4 raporNo

 raporNo           Rapor Numarası
 Kardinalite       Zorunlu (1)
                   Rapor numarası yazılacaktır.
 Açıklama          Rapor numarası tekil olan UUID formatında olmalıdır.
                   Büyük-küçük harf duyarlılığı bulunmaktadır.
 Kullanım          Alfa numerik
 Örnek             <raporNo>229ABF7D-16EF-498A-8FCE-
                   0CAC221459CC</raporNo>

             2.3.1.1.5 donemBaslangicTarihi

 donemBaslangicTarihi             Dönem Başlangıç Tarihi

 Kardinalite                      Zorunlu (1)
                                  YN ÖKC ile gerçekleştirilen satışlara ait mali bilgilerin
 Açıklama                         dönemi aylık dönemler olacağından, ilgili ayın başlangıç
                                  tarihi yazılmalıdır.
 Kullanım                         Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                            <donemBaslangicTarihi>2024-08-
                                  01</donemBaslangicTarihi>

             2.3.1.1.6 donemBitisTarihi

 donemBitisTarihi         Dönem Bitiş Tarihi
 Kardinalite              Zorunlu (1)
                          YN ÖKC ile gerçekleştirilen satışlara ait mali bilgilerin dönemi
 Açıklama
                          aylık dönemler olacağından, ilgili ayın bitiş tarihi yazılmalıdır.
 Kullanım                 Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                    <donemBitisTarihi>2024-08-31</donemBitisTarihi>

             2.3.1.1.7 bolumBaslangicTarihi


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                     18/42
 bolumBaslangicTarihi           Bölüm Başlangıç Tarihi
 Kardinalite                    Zorunlu (1)
                                Bu elemana YN ÖKC Mali Raporun birden çok bölüme,
                                parçaya ayrılması halinde ilgili bölümün, parçanın
 Açıklama
                                başlangıç tarihi yazılacaktır.
                                Tek bölüm ise dönem başlangıç tarihi ile aynı olacaktır.
 Kullanım                       Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                          <bolumBaslangicTarihi>2024-08-
                                01</bolumBaslangicTarihi>

             2.3.1.1.8 bolumBitisTarihi

 bolumBitisTarihi         Bölüm Bitiş Tarihi
 Kardinalite              Zorunlu (1)
                          Bu elemana YN ÖKC Mali Raporun birden çok bölüme, parçaya
                          ayrılması halinde ilgili bölümün, parçanın bitiş tarihi
 Açıklama
                          yazılacaktır.
                          Tek bölüm ise dönem bitiş tarihi ile aynı olacaktır.
 Kullanım                 Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                    <bolumBitisTarihi>2024-08-01</bolumBitisTarihi>

             2.3.1.1.9 bolumNo

 bolumNo                  Bölüm Numarası
 Kardinalite              Zorunlu (1)
                          Bu elemana YN ÖKC Mali Raporun birden çok bölüme, parçaya
                          ayrılması halinde ilgili bölümün, parçanın numarası
 Açıklama
                          yazılacaktır.
                          Tek bölüm/parça ise 1 yazılacaktır.
 Kullanım                 Numerik
 Örnek                    <bolumNo>1</bolumNo>

             2.3.1.1.10 signature

 signature                İmza Bilgisi
 Kardinalite              Zorunlu (1)
 Açıklama                 Bu elemanda XAdES-A imza bilgisi yer alacaktır.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                  19/42
             2.3.1.2 ymRapor

 Satir                    YN ÖKC Mali Raporundaki Veri Satırları
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Bu eleman YN ÖKC’den düzenlenen Mali Raporun bilgilerinin
 Açıklama                 taşındığı elemandır. Rapora konu olan mükellefin, YN ÖKC
                          bilgilerini ve yapılan satış işlemlerine ait mali verileri tutar.

             2.3.1.2.1 ymRaporNo

 ymRaporNo         YN ÖKC Mali Rapor Numarası
 Kardinalite       Zorunlu (1)
                   YN ÖKC Mali Rapor numarası yazılacaktır.
 Açıklama          YN ÖKC Mali Rapor numarası tekil olan UUID formatında olmalıdır.
                   Büyük-küçük harf duyarlılığı bulunmaktadır.
 Kullanım          Alfa numerik
 Örnek             <raporNo>229ABF7D-3306-498A-8FCE-
                   0CAC221459CC</raporNo>

             2.3.1.2.2 mukellef

 mukellef                 Mükellef Bilgileri
 Diyagram


 Kardinalite              Zorunlu (1..1)

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                     20/42
                          Mükellef bilgilerinin yazılacağı alandır. Gerçek veya tüzel
                          kişilik durumuna göre mükellefin vergi kimlik numarası veya
                          T.C. kimlik numarası vknTckn alanına yazılacaktır. Mükellef
 Açıklama
                          gerçek kişi ise unvan alanına mükellefin ad ve soyad bilgisi
                          yazılmalı, mükellef tüzel kişi ise unvan alanına mükellefin
                          unvanı yazılmalıdır.
                          Örnek-1
                          <mukellef>
                            <vknTckn>1234567890</vknTckn >
                            <unvan>Deneme AŞ.</ unvan >
                          </mukellef >
 Örnek
                          Örnek-2
                          < mukellef >
                             < vknTckn>12345678901</vknTckn >
                             <unvan>DENEME AD SOYAD</ unvan >
                          </ mukellef >

             2.3.1.2.3 okc

 okc                      okc
 Diyagram


 Kardinalite              Zorunlu (1..1)
                          YN ÖKC Mali Raporunun oluşturulduğu YN ÖKC’nin marka,
 Açıklama
                          model ve sicil numarası bilgilerinin yazılacağı alandır.
                          <okc>
                            <marka>A markası</marka>
 Örnek                      <model>B modeli</model>
                             <sicilNo>ABC100001</sicilNo>
                          </okc>

             2.3.1.2.4 okcAylikSatisRaporNo

 okcAylikSatisRaporNo           ÖKC Aylık Satış Rapor No’su
 Kardinalite                    Zorunlu (1)
 Açıklama                       ÖKC’den alınan aylık satış rapor numarası yazılacaktır.
 Kullanım                       Alfa numerik
 Örnek                          <okcAylikSatisRaporNo>ABC0001</okcAylikSatisRaporNo>


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                   21/42
             2.3.1.2.5 Satis

 Satis                    Satış ve Vergi
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Belirtilen YN ÖKC’den belirli vergi tipindeki (KDV veya ÖTV)
                          fiş, fatura, smm, bilet vb. mali hafızaya yazılan belgelerin tümü
                          dikkate alınarak yapılan satışların toplam tutarının, alınan vergi
                          oranlarına göre ayrıştırılıp yazılacağı alandır. Her bir vergi
                          türünden yapılan satışlar rapora yazılacaksa bu alan
                          çoklanmalıdır.
                          - vergiAdi alanına OTV veya KDV yazılacaktır.
 Açıklama
                          - vergiTutar alanına yapılan satışlardan alınan toplam vergi tutarı
                          yazılacaktır.
                          - vergiDetay alanına vergi oranlarına göre yapılan satış tutarları
                          yazılacaktır. KDV vergi tipi için vergi yüzdesi 0, 1, 10 ve 20 olan
                          vergiDetay alanlarının satış elemanı içine eklenmesi zorunludur.
                          Bir vergi oranında satış yapılmamış ise, o vergi oranı için
                          satisTutar alanına 0 yazılacaktır.
                          <satis>
                                <vergiAdi>KDV</vergiAdi>
                                <vergiTutar>22</vergiTutar>
                                <vergiDetay>
                                    <vergiYuzde>0</vergiYuzde>
                                    <satisTutar>10</satisTutar>
                                </vergiDetay>
                                <vergiDetay>
                                     <vergiYuzde>1</vergiYuzde>
                                     <satisTutar>0</satisTutar>
 Örnek
                                 </vergiDetay>
                                 <vergiDetay>
                                     <vergiYuzde>10</vergiYuzde>
                                     <satisTutar>50</satisTutar>
                                  </vergiDetay>
                                  <vergiDetay>
                                      <vergiYuzde>20</vergiYuzde>
                                      <satisTutar>100</satisTutar>
                                  </vergiDetay>
                           </satis>


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                      22/42
             2.3.1.2.6 belgeTutar

 belgeTutar               Belge Tutarları
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Belirtilen YN ÖKC’den düzenlenen belgelerin toplam tutarları
                          yazılacaktır. Her bir belge türü için bu alan çoklanacaktır ve
                          hangi tür belgenin tutarı olduğu tip alanında belirtilecektir. Tip
                          alanına yazılacak kodlar ve anlamları eArsiv.xsd şeması içinde
                          belgeTutarTipEnum içinde belirtilmiştir.
                              - ÖKC fişlerinin toplam tutarı (kdv dahil) için tip alanına
                                  OKCFISTUTAR,
                              - Faturaların toplam tutarı (kdv dahil) için tip alanına
                                  FATURATUTAR,
 Açıklama
                              - Serbest meslek makbuzu toplam tutarı (kdv dahil) için tip
                                  alanına SMMTUTAR,
                              - Müstahsil makbuzu toplam tutarı için tip alanına
                                  MUHTASILTUTAR,
                              - Giriş-yolcu bileti toplam tutarı için tip alanına
                                  GYBILETTUTAR,
                              - Gider pusulası toplam tutarı için tip alanına
                                  GPUSULATUTAR
                              yazılacaktır.
                          <belgeTutar>
                                     <tutar>100</tutar>
                                     <tip>OKCFISTUTAR</tip>
                           </belgeTutar>
                           <belgeTutar>
                                     <tutar>100</tutar>
                                     <tip>FATURATUTAR</tip>
                           </belgeTutar>
                          <belgeTutar>
                                     <tutar>100</tutar>
 Örnek                               <tip>SMMTUTAR</tip>
                           </belgeTutar>
                           <belgeTutar>
                                     <tutar>100</tutar>
                                     <tip>MUHTASILTUTAR</tip>
                           </belgeTutar>
                          <belgeTutar>
                                     <tutar>100</tutar>
                                     <tip>GYBILETTUTAR</tip>
                           </belgeTutar>
                          <belgeTutar>
YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                     23/42
                                  <tutar>100</tutar>
                                  <tip>GPUSULATUTAR</tip>
                          </belgeTutar>

             2.3.1.2.7 odemeTuruTutar

 odemeTuruTutar           Ödeme türlerine göre satış tutarları
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Belirtilen YN ÖKC’den yapılan ödemelerin türlerine göre satış
                          tutarları yazılacaktır. Her bir ödeme türü için bu alan
                          çoklanacaktır ve hangi tür ödeme satış tutarı olduğu tip alanında
                          belirtilecektir. Tip alanına yazılacak kodlar ve anlamları
                          eArsiv.xsd şeması içinde odemeTuruTipEnum içinde
                          belirtilmiştir.
                              - Nakit yapılan satış tutarı toplamı için tip alanına
 Açıklama                          NAKITODEME,
                              - Banka / kredi kartı ile yapılan satış tutarı toplamı için tip
                                   alanına BKKARTODEME,
                              - Yemek kartı / çeki ile yapılan satışlar toplamı için tip
                                   alanına YEMEKKCODEME,
                              - Diğer ödeme türleri ile yapılan satış tutarı toplamı için tip
                                   alanına DIGERODEME,
                          yazılacaktır.
                          <odemeTuruTutar>
                                      <tutar>0</tutar>
                                      <tip>NAKITODEME</tip>
                          </odemeTuruTutar>
                          <odemeTuruTutar>
                                      <tutar>0</tutar>
                                      <tip>BKKARTODEME</tip>
                          </odemeTuruTutar>
 Örnek
                          <odemeTuruTutar>
                                      <tutar>0</tutar>
                                      <tip>YEMEKKCODEME</tip>
                          </odemeTuruTutar>
                          <odemeTuruTutar>
                                      <tutar>0</tutar>
                                      <tip>DIGERODEME</tip>
                           </odemeTuruTutar>


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                      24/42
             2.3.1.2.8 bilgiFis

 bilgiFis                 okc
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Düzenlenen bilgi fişlerinin adet ve tutar olarak dağılımı bu alana
                          yazılacaktır. Her bir bilgi fişi türü için bu alan çoklanacak ve
                          hangi tür bilgi fişi olduğu tip alanında belirtilecektir. Tip alanına
                          yazılacak kodlar ve anlamları eArsiv.xsd şeması içinde
                          bilgiFisTipEnum içinde belirtilmiştir.
                              - Düzenlenen Fatura Bilgi Fişleri için tip alanına
                                  FATURABFIS,
                              - Düzenlenen Yemek Kartı/Çeki Bilgi Fişleri için tip
                                  alanına YEMEKKCBFIS,
                              - Düzenlenen Avans Bilgi Fişleri için tip alanına
                                  AVANSBFIS,
 Açıklama
                              - Düzenlenen Fatura Tahsilatı Bilgi Fişleri için tip alanına
                                  FATURATAHSILATBFIS,
                              - Düzenlenen Otopark Giriş Bilgi Fişleri için tip alanına
                                  OTOPARKBFIS,
                              - Düzenlenen Cari Hesap Tahsilatı Bilgi Fişleri için tip
                                  alanına CARIHESAPBFIS,
                              - Düzenlenen Diğer Bilgi Fişleri için tip alanına
                                  DIGERBFIS
                          yazılacaktır.
                          Otopark Giriş Bilgi Fişleri bilgilerini içeren bilgiFis alanı
                          içindeki adet alanı doldurulmalı, tutar alanına ise 0 yazılmalıdır.
                          <bilgiFis>
                               <tutar>150</tutar>
                               <adet>25</adet>
                               <tip>FATURABFIS</tip>
                          </bilgiFis>
                          <bilgiFis>
                               <tutar>100</tutar>
 Örnek
                               <adet>10</adet>
                               <tip>YEMEKKCBFIS</tip>
                           </bilgiFis>
                          <bilgiFis>
                               <tutar>400</tutar>
                               <adet>20</adet>
                               <tip>AVANSBFIS</tip>

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                        25/42
                          </bilgiFis>
                          <bilgiFis>
                              <tutar>50</tutar>
                              <adet>2</adet>
                               <tip>FATURATAHSILATBFIS</tip>
                          </bilgiFis>
                          <bilgiFis>
                              <tutar>0</tutar>
                              <adet>125</adet>
                               <tip>OTOPARKBFIS</tip>
                          </bilgiFis>
                          <bilgiFis>
                              <tutar>250</tutar>
                              <adet>5</adet>
                               <tip>CARIHESAPBFIS</tip>
                          </bilgiFis>
                          <bilgiFis>
                              <tutar>0</tutar>
                              <adet>0</adet>
                               <tip>DIGERBFIS</tip>
                          </bilgiFis>

      2.3.2 YN ÖKC Aylık Satış Raporlarının Hazırlanması ve Gönderilme Zamanı

      YN ÖKC Aylık Satış Raporlarının dönemi takvim yılının aylık dönemleridir. Söz
konusu raporlar aylık dönemler itibarıyla bu Kılavuzun 2.3.1 maddesindeki bilgilere ve
bu Kılavuzda belirtilen standartlara göre hazırlanmalı ve XAdES-A standardı kullanılarak
mali mühür ile imzalanmalıdır.
       Aylık olarak düzenlenen YN ÖKC Aylık Satış Raporlarında, rapor döneminin
başlangıç ve bitiş tarihi ilgili ayın ilk günü ile son günü olarak bildirilmelidir. Örneğin,
Eylül 2024 ayına ait YN ÖKC’lerden gerçekleştirilen perakende mal ve hizmet satışlarına
ilişkin bilgilerin bildirileceği, YN ÖKC Mali Raporunda, raporun başlangıç tarihi
1/9/2024; bitiş tarihi ise 30/9/2024 olarak yazılmalıdır.
      YN ÖKC Aylık Satış Raporları, 483 Sıra No.lu Vergi Usul Kanunu Genel
Tebliğinin 4 üncü maddesinin birinci fıkrasının (a) bendinde belirtilen yöntem ile ilgili
olduğu ayı takip eden ayın 15 inci günü sonuna kadar, GİB Teknolojiye elektronik
ortamda iletilmelidir.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                    26/42
   2.4    YN ÖKC Günlük Satış Raporu

      2.4.1 YN ÖKC Günlük Satış Raporu Elemanları (Detay)

             2.4.1.1 baslik

 baslik            Başlık
 Diyagram


 Kardinalite       Zorunlu (1)
 Açıklama          Bu eleman, başlık bilgilerinin taşındığı gruptur.

             2.4.1.1.1 Version

 Version           Versiyon Numarası
 Kardinalite       Zorunlu (1)
 Açıklama          Rapor belgesinin versiyon numarası yazılacaktır. Bu değer “1.0” dır.
 Kullanım          1.0
 Örnek             <versiyon>1.0</versiyon>

             2.4.1.1.2 Mukellef

 Mukellef          Mükellef
 Kardinalite       Zorunlu (1)
                   Raporu hazırlayan özel entegratör/ÖKC TSM Merkezi ise özel
                   entegratörün/TSM’nin VKN’sinin ya da T.C. kimlik numarasının
 Açıklama
                   yazılacağı alandır. Gerçek veya tüzel kişilik durumuna göre
                   seçilmelidir.
 Kullanım          Numerik

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                  27/42
 Örnek             <vkn>9999999999</vkn> ya da
                   <tckn>99999999999</tckn>

             2.4.1.1.3 hazirlayan

 hazirlayan        Hazırlayan
 Kardinalite       Zorunlu (1)
                   Raporu hazırlayan özel entegratör/ÖKC TSM Merkezi ise özel
                   entegratörün/TSM’nin VKN’sinin ya da T.C. kimlik numarasının
 Açıklama
                   yazılacağı alandır. Gerçek veya tüzel kişilik durumuna göre
                   seçilmelidir.
 Kullanım          Numerik
 Örnek             <vkn>9999999999</vkn> ya da
                   <tckn>99999999999</tckn>

             2.4.1.1.4 raporNo

 raporNo           Rapor Numarası
 Kardinalite       Zorunlu (1)
                   Rapor numarası yazılacaktır.
 Açıklama          Rapor numarası tekil olan UUID formatında olmalıdır.
                   Büyük-küçük harf duyarlılığı bulunmaktadır.
 Kullanım          Alfa numerik
 Örnek             <raporNo>229ABF7D-16EF-498A-8FCE-
                   0CAC221459CC</raporNo>

             2.4.1.1.5 donemBaslangicTarihi

 donemBaslangicTarihi Dönem Başlangıç Tarihi
 Kardinalite          Zorunlu (1)
                      YN ÖKC ile gerçekleştirilen satışlara ait mali bilginin
                      dönemi günlük olacağından, ilgili günün tarihi yazılmalıdır.
 Açıklama
                      Ancak süresinde gönderilemeyen raporlar için ilgili
                      raporlardaki ilk tarih başlangıç tarihi olarak yazılacaktır.
 Kullanım             Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                <donemBaslangicTarihi>2024-08-
                      01</donemBaslangicTarihi>

             2.4.1.1.6 donemBitisTarihi

 donemBitisTarihi         Dönem Bitiş Tarihi
 Kardinalite              Zorunlu (1)
                          YN ÖKC ile gerçekleştirilen satışlara ait mali bilginin dönemi
                          günlük olacağından, ilgili günün tarihi yazılmalıdır. Ancak
 Açıklama
                          süresinde gönderilemeyen raporlar için ilgili raporlardaki son
                          tarih bitiş tarihi olarak yazılacaktır.
 Kullanım                 Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                    <donemBitisTarihi>2024-08-31</donemBitisTarihi>


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                  28/42
             2.4.1.1.7 bolumBaslangicTarihi

 bolumBaslangicTarihi           Bölüm Başlangıç Tarihi
 Kardinalite                    Zorunlu (1)
                                Bu elemana YN ÖKC Mali Raporun birden çok bölüme,
                                parçaya ayrılması halinde ilgili bölümün, parçanın
 Açıklama
                                başlangıç tarihi yazılacaktır. Tek bölüm ise dönem
                                başlangıç tarihi ile aynı olacaktır.
 Kullanım                       Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                          <bolumBaslangicTarihi>2024-08-
                                01</bolumBaslangicTarihi>

             2.4.1.1.8 bolumBitisTarihi

 bolumBitisTarihi         Bölüm Bitiş Tarihi
 Kardinalite              Zorunlu (1)
                          Bu elemana YN ÖKC Mali Raporun birden çok bölüme, parçaya
                          ayrılması halinde ilgili bölümün, parçanın bitiş tarihi
 Açıklama
                          yazılacaktır.
                          Tek bölüm ise dönem bitiş tarihi ile aynı olacaktır.
 Kullanım                 Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek                    <bolumBitisTarihi>2024-08-01</bolumBitisTarihi>

             2.4.1.1.9 bolumNo

 bolumNo                  Bölüm Numarası
 Kardinalite              Zorunlu (1)
                          Bu elemana YN ÖKC Mali Raporun birden çok bölüme, parçaya
                          ayrılması halinde ilgili bölümün, parçanın numarası
 Açıklama
                          yazılacaktır.
                          Tek bölüm/parça ise 1 yazılacaktır.
 Kullanım                 Numerik
 Örnek                    <bolumNo>1</bolumNo>

             2.4.1.1.10 signature

 signature                İmza Bilgisi
 Kardinalite              Zorunlu (1)
 Açıklama                 Bu elemanda XAdES-BES imza bilgisi yer alacaktır.

             2.4.1.2 ymRapor

 Satir                    YN ÖKC Mali Raporundaki Veri Satırları


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                              29/42
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Bu eleman YN ÖKC’den düzenlenen mali raporun bilgilerinin
                          taşındığı elemandır. Rapora konu olan mükellefin, YN ÖKC
 Açıklama
                          cihaz bilgilerini, banka vb. kuruluşlara ait POS uygulama
                          bilgilerini ve yapılan satış işlemlerine ait mali verileri tutar.

             2.4.1.2.1 ymRaporNo

 ymRaporNo         YN ÖKC Mali Rapor Numarası
 Kardinalite       Zorunlu (1)
                   YN ÖKC Mali Rapor numarası yazılacaktır.
 Açıklama          YN ÖKC Mali Rapor numarası tekil olan UUID formatında olmalıdır.
                   Büyük-küçük harf duyarlılığı bulunmaktadır.
 Kullanım          Alfa numerik
 Örnek             <raporNo>229ABF7D-3306-498A-8FCE-
                   0CAC221459CC</raporNo>


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                     30/42
             2.4.1.2.2 mukellef

 mukellef                 Mükellef Bilgileri
 Diyagram


 Kardinalite              Zorunlu (1..1)
                          Mükellef bilgilerinin yazılacağı alandır. Gerçek veya tüzel
                          kişilik durumuna göre mükellefin vergi kimlik numarası veya
                          T.C. kimlik numarası vknTckn alanına yazılacaktır. Mükellef
 Açıklama
                          gerçek kişi ise unvan alanına mükellefin ad ve soyad bilgisi
                          yazılmalı, mükellef tüzel kişi ise unvan alanına mükellefin
                          unvanı yazılmalıdır.
                          Örnek-1
                          <mukellef>
                            <vknTckn>1234567890</vknTckn >
                            <unvan>Deneme AŞ.</ unvan >
                          </mukellef >
 Örnek
                          Örnek-2
                          < mukellef >
                             < vknTckn>12345678901</vknTckn >
                             <unvan>DENEME AD SOYAD</ unvan >
                          </ mukellef >

             2.4.1.2.3 okc

 okc                      okc
 Diyagram


 Kardinalite              Zorunlu (1..1)
                          YN ÖKC Mali Raporunun oluşturulduğu YN ÖKC’nin marka,
 Açıklama
                          model ve sicil numarası bilgilerinin yazılacağı alandır.
                          <okc>
 Örnek                      <marka>A markası</marka>
                            <model>B modeli</model>

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                31/42
                             <sicilNo>ABC100001</sicilNo>
                          </okc>

             2.4.1.2.4 okcGunlukSatisRaporNo

 okcGunlukSatisRaporNo              ÖKC Günlük Satış Rapor No’su
 Kardinalite                        Zorunlu (1)
                                    YN ÖKC’den alınan günlük satış rapor numarası
 Açıklama
                                    yazılacaktır.
 Kullanım                           Alfa numerik
 Örnek                              <okcGunlukSatisRaporNo>ABC0001</okcGunlukSat
                                    isRaporNo>

             2.4.1.2.5 raporTarihi

 baslangicTarihi Başlangıç Tarihi
 Kardinalite     Zorunlu (1)
                 YN ÖKC ile gerçekleştirilen satışlara ait mali bilgilerin dönemi
 Açıklama        günlük olacağından, ilgili satış işlemlerine ait günün tarihi
                 yazılmalıdır.
 Kullanım        Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek           <baslangicTarihi>2024-06-15</baslangicTarihi>


             2.4.1.2.6 Satis

 Satis                    Satış ve Vergi
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Belirtilen YN ÖKC’den belirli vergi tipindeki (KDV, ÖTV,
                          Konaklama) fiş, fatura, smm, bilet vb. mali hafızaya yazılan
                          belgelerin tümü dikkate alınarak yapılan satışların toplam
                          tutarının, alınan vergi oranlarına göre ayrıştırılıp yazılacağı
                          alandır. Her bir vergi türünden yapılan satışlar rapora
                          yazılacaksa bu alan çoklanmalıdır.
 Açıklama
                          -vergiAdi alanına OTV, KDV veya KONAKLAMA
                          yazılacaktır.
                          - vergiTutar alanına yapılan satışlardan alınan toplam vergi tutarı
                          yazılacaktır.
                          -vergiDetay alanına vergi oranlarına göre yapılan satış tutarları
                          yazılacaktır. KDV vergi tipi için vergi yüzdesi 0, 1, 10 ve 20 olan
YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                      32/42
                          vergiDetay alanları satis elemanı içine eklenmesi zorunludur. Bir
                          vergi oranında satış yapılmamış ise, o vergi oranı için satisTutar
                          alanına 0 yazılacaktır.
                          <satis>
                               <vergiAdi>KDV</vergiAdi>
                               <vergiTutar>22</vergiTutar>
                               <vergiDetay>
                                    <vergiYuzde>0</vergiYuzde>
                                    <satisTutar>10</satisTutar>
                               </vergiDetay>
                               <vergiDetay>
                                    <vergiYuzde>1</vergiYuzde>
                                    <satisTutar>0</satisTutar>
                                </vergiDetay>
                                <vergiDetay>
                                    <vergiYuzde>10</vergiYuzde>
 Örnek                              <satisTutar>50</satisTutar>
                                 </vergiDetay>
                                 <vergiDetay>
                                     <vergiYuzde>20</vergiYuzde>
                                     <satisTutar>100</satisTutar>
                                  </vergiDetay>
                           </satis>
                          <satis>
                               <vergiAdi>KONAKLAMA</vergiAdi>
                               <vergiTutar>20</vergiTutar>
                               <vergiDetay>
                                    <vergiYuzde>2</vergiYuzde>
                                    <satisTutar>1000</satisTutar>
                               </vergiDetay> </satis>

             2.4.1.2.7 belgeTutar

 belgeTutar               Belge Tutarları
 Diyagram


  “                       Zorunlu (1..n)
                          Belirtilen YN ÖKC’den düzenlenen belgelerin toplam tutarları
                          yazılacaktır. Her bir belge türü için bu alan çoklanacaktır ve
                          hangi tür belgenin tutarı olduğu tip alanında belirtilecektir. Tip
                          alanına yazılacak kodlar ve anlamları eArsiv.xsd şeması içinde
 Açıklama                 belgeTutarTipEnum içinde belirtilmiştir.
                              - ÖKC fişlerinin toplam tutarı (KDV dahil) için tip alanına
                                  OKCFISTUTAR,
                              - Faturaların toplam tutarı (KDV dahil) için tip alanına
                                  FATURATUTAR,


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                     33/42
                              -  Serbest meslek makbuzu toplam tutarı (KDV dahil) için
                                 tip alanına SMMTUTAR,
                              - Müstahsil makbuzu toplam tutarı için tip alanına
                                 MUHTASILTUTAR,
                              - Giriş-yolcu bileti toplam tutarı için tip alanına
                                 GYBILETTUTAR,
                              - Gider pusulası toplam tutarı için tip alanına
                                 GPUSULATUTAR
                          yazılacaktır.
                          <belgeTutar>
                                    <tutar>100</tutar>
                                    <tip>OKCFISTUTAR</tip>
                           </belgeTutar>
                           <belgeTutar>
                                    <tutar>100</tutar>
                                    <tip>FATURATUTAR</tip>
                           </belgeTutar>
                          <belgeTutar>
                                    <tutar>100</tutar>
                                    <tip>SMMTUTAR</tip>
                           </belgeTutar>
 Örnek                     <belgeTutar>
                                    <tutar>100</tutar>
                                    <tip>MUHTASILTUTAR</tip>
                           </belgeTutar>

                          <belgeTutar>
                                   <tutar>100</tutar>
                                   <tip>GYBILETTUTAR</tip>
                          </belgeTutar>
                          <belgeTutar>
                                   <tutar>100</tutar>
                                   <tip>GPUSULATUTAR</tip>
                          </belgeTutar>

             2.4.1.2.8 odemeTuruTutar

 odemeTuruTutar           Ödeme türlerine göre satış tutarları
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Belirtilen YN ÖKC’den yapılan ödemelerin türlerine göre satış
                          tutarları yazılacaktır. Her bir ödeme türü için bu alan
 Açıklama
                          çoklanacaktır ve hangi tür ödeme satış tutarı olduğu tip alanında
                          belirtilecektir. Tip alanına yazılacak kodlar ve anlamları

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                     34/42
                          eArsiv.xsd şeması içinde odemeTuruTipEnum içinde
                          belirtilmiştir.
                              - Nakit yapılan satış tutarı toplamı için tip alanına
                                  NAKITODEME,
                              - Banka / kredi kartı ile yapılan satış tutarı toplamı için tip
                                  alanına BKKARTODEME,
                              - Yemek kartı / çeki ile yapılan satışlar toplamı için tip
                                  alanına YEMEKKCODEME,
                              - Diğer ödeme türleri ile yapılan satış tutarı toplamı için tip
                                  alanına DIGERODEME,
                          yazılacaktır.
                          <odemeTuruTutar>
                                     <tutar>0</tutar>
                                     <tip>NAKITODEME</tip>
                          </odemeTuruTutar>
                          <odemeTuruTutar>
                                     <tutar>0</tutar>
                                     <tip>BKKARTODEME</tip>
                          </odemeTuruTutar>
 Örnek
                          <odemeTuruTutar>
                                     <tutar>0</tutar>
                                     <tip>YEMEKKCODEME</tip>
                          </odemeTuruTutar>
                          <odemeTuruTutar>
                                     <tutar>0</tutar>
                                     <tip>DIGERODEME</tip>
                           </odemeTuruTutar>

             2.4.1.2.9 toplamPOSuygulama

 toplamPOSuygulama Banka veya diğer kuruluş, ödeme hizmet sağlayıcısına ait
                   toplam pos sayi bilgileri
 Diyagram


 Kardinalite                 Zorunlu (1)
                             Belirtilen YN ÖKC’den bulunan POS uygulamalarına ait
 Açıklama
                             toplam sayı bilgileri yazılacaktır.
 Kullanım                    Numerik
 Örnek                       <toplamPOSuygulama>2</ toplamPOSuygulama >


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                      35/42
             2.4.1.2.10 posUygulama

 posUygulama              Banka veya diğer kuruluş, ödeme hizmet sağlayıcısına ait
                          bilgileri
 Diyagram


 Kardinalite              Zorunlu (0..n)
                          Belirtilen YN ÖKC’de bulunan her bir POS uygulamasına ait
                          bilgiler yazılacaktır. Her bir POS uygulaması için bu alan
 Açıklama                 çoklanacaktır. TCMB tarafından hizmet sağlayıcıya verilen
                          kuruluş kodu, yüklü uygulamanın Terminal ID ve üye iş yeri
                          numarası girilecektir.
                          <posUygulama>
                           <kurumKodu>9999</ kurumKodu >
                           <terminalID >DE123456789</ terminalID >
                           <uyeIsyerinumarasi >123456789</ uyeIsyerinumarasi >
 Örnek                      …..
                           < kurumKodu >9998</ kurumKodu >
                           <terminalID >OD1234567</ terminalID >
                           <uyeIsyerinumarasi >123456789</ uyeIsyerinumarasi >
                          </posUygulama >


             2.4.1.2.11 bilgiFis

 bilgiFis                 okc
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Düzenlenen bilgi fişlerinin adet ve tutar olarak dağılımı bu alana
 Açıklama                 yazılacaktır. Her bir bilgi fişi türü için bu alan çoklanacak ve
                          hangi tür bilgi fişi olduğu tip alanında belirtilecektir. Tip alanına


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                        36/42
                          yazılacak kodlar ve anlamları eArsiv.xsd şeması içinde
                          bilgiFisTipEnum içinde belirtilmiştir.
                              - Düzenlenen Fatura Bilgi Fişleri için tip alanına
                                  FATURABFIS,
                              - Düzenlenen Yemek Kartı/Çeki Bilgi Fişleri için tip
                                  alanına YEMEKKCBFIS,
                              - Düzenlenen Avans Bilgi Fişleri için tip alanına
                                  AVANSBFIS,
                              - Düzenlenen Fatura Tahsilatı Bilgi Fişleri için tip alanına
                                  FATURATAHSILATBFIS,
                              - Düzenlenen Otopark Giriş Bilgi Fişleri için tip alanına
                                  OTOPARKBFIS,
                              - Düzenlenen Cari Hesap Tahsilatı Bilgi Fişleri için tip
                                  alanına CARIHESAPBFIS,
                              - Düzenlenen Diğer Bilgi Fişleri için tip alanına
                                  DIGERBFIS
                          yazılacaktır.
                          Otopark Giriş Bilgi Fişleri bilgilerini içeren bilgiFis alanı
                          içindeki adet alanı doldurulmalı, tutar alanına ise 0 yazılmalıdır.
                          <bilgiFis>
                               <tutar>150</tutar>
                               <adet>25</adet>
                               <tip>FATURABFIS</tip>
                          </bilgiFis>
                          <bilgiFis>
                               <tutar>100</tutar>
                               <adet>10</adet>
                               <tip>YEMEKKCBFIS</tip>
                           </bilgiFis>
                          <bilgiFis>
                               <tutar>400</tutar>
                               <adet>20</adet>
                               <tip>AVANSBFIS</tip>
                           </bilgiFis>
 Örnek
                          <bilgiFis>
                               <tutar>50</tutar>
                               <adet>2</adet>
                               <tip>FATURATAHSILATBFIS</tip>
                           </bilgiFis>
                          <bilgiFis>
                               <tutar>0</tutar>
                               <adet>125</adet>
                               <tip>OTOPARKBFIS</tip>
                           </bilgiFis>
                          <bilgiFis>
                               <tutar>250</tutar>
                               <adet>5</adet>
                               <tip>CARIHESAPBFIS</tip>
                           </bilgiFis>

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                      37/42
                          <bilgiFis>
                              <tutar>0</tutar>
                              <adet>0</adet>
                               <tip>DIGERBFIS</tip>
                          </bilgiFis>

             2.4.1.2.12 maliBelge

 maliBelge                okc
 Diyagram


 Kardinalite              Zorunlu (1..n)
                          Düzenlenen mali belgelerin adet ve tutar olarak dağılımı bu alana
                          yazılacaktır. Her bir mali belge türü için bu alan çoklanacak ve
                          hangi tür mali belge olduğu tip alanında belirtilecektir. Tip
 Açıklama                 alanına yazılacak kodlar ve anlamları eArsiv.xsd şeması içinde
                          maliBelgeTipEnum içinde belirtilmiştir.
                          Düzenlenen mali belgeler için tip alanına SATISFIS
                          yazılacaktır.
                          <maliBelge>
                              <tutar>150</tutar>
 Örnek                        <adet>25</adet>
                               <tip>SATISFIS</tip>
                          </ maliBelge >

             2.4.1.2.13 dovizBelge

 dovizBelge               okc
 Diyagram


 Kardinalite              Zorunlu (0..n)
                          Yabancı para cinsinden yapılan satışlar için düzenlenen
 Açıklama
                          belgelerin (döviz belge) adet, tutar ve para birimi olarak dağılımı
YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                      38/42
                          bu alana yazılacaktır. Her bir döviz belgesi için bu alan
                          çoklanacak ve hangi tür döviz belge olduğu tip alanında
                          belirtilecektir. Tip alanına yazılacak kodlar ve anlamları
                          eArsiv.xsd şeması içinde dovizBelgeTipEnum içinde
                          belirtilmiştir.
                          Düzenlenen döviz belgeler için tip alanına DOVIZFIS
                          yazılacaktır.
                          <dovizBelge>
                               <tutar>150</tutar>
                               <adet>25</adet>
                               <parabirimi>USD</ parabirimi >
                                <tip>DOVIZFIS</tip>
                          </ dovizBelge >
 Örnek
                          <dovizBelge>
                               <tutar>100</tutar>
                               <adet>30</adet>
                               <parabirimi>EUR</ parabirimi >
                                <tip>DOVIZFIS</tip>
                          </ dovizBelge >

             2.4.1.2.14 olayKayitListesi

 olayKayitListesi         okc
 Diyagram


 Kardinalite              Zorunlu (0..n)
 Açıklama                 Gerçekleşen olay kayıtları bu alana yazılacaktır.
                          <olayKayitListesi>
                            <olayKayit>
                                 <tip>0010</ tip >
                                 <olusmaTarihi>2023-08-01</ olusmaTarihi >
                                 <olusmaZamani >13:30</olusmaZamani>
                            </olayKayit>
 Örnek
                            <olayKayit>
                              <tip>0015</ tip >
                              <olusmaTarihi>2023-08-01</olusmaTarihi>
                              <olusmaZamani >15:30</olusmaZamani>
                            </olayKayit>
                          </olayKayitListesi>


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                              39/42
             2.4.1.2.15 zRaporuBilgisi

 zRaporuBilgisi           okc
 Diyagram


 Kardinalite              Zorunlu (1..1)
                          YN ÖKC’de oluşturulan son Z Raporu kümülatif bilgileri bu
 Açıklama
                          alana yazılacaktır.
                          <zRaporuBilgisi>
                            <kumulatifTutar>10000</kumulatifTutar>
 Örnek
                             <kumulatifKDV>1500</kumulatifKDV>
                          </zRaporuBilgisi>

      2.4.2 YN ÖKC Günlük Satış Raporların Hazırlanması ve Gönderilme Zamanı

       YN ÖKC Günlük Satış Raporları ilgili günün başlangıcından (00:00:00) bitimine
kadar (23:59:59) olan tüm işlemleri içerecek şekilde bu Kılavuzun 2.4.1 maddesindeki
bilgilere ve bu Kılavuzda belirtilen standartlara göre hazırlanmalı ve XAdES-BES
standardı kullanılarak mali mühür ile imzalanmalıdır.
      YN ÖKC Günlük Satış Raporunda, raporun başlangıç ve bitiş tarihi ilgili gün ile
aynı olmalıdır. Örneğin, 15 Ağustos 2024 gününe ilişkin YN ÖKC’lerden gerçekleştirilen
perakende mal ve hizmet satışlarına ilişkin bilgilerin bildirileceği, YN ÖKC Günlük Satış
Raporunda, raporun başlangıç tarihi 15/08/2024; bitiş tarihi ise 15/08/2024 olarak
yazılmalıdır.
      YN ÖKC Günlük Satış Raporları, 483 Sıra No.lu Vergi Usul Kanunu Genel
Tebliğinin 4 üncü maddesinin birinci fıkrasının (a) bendinde belirtilen yöntem
kullanılarak ilgili günü takip eden günün sonuna kadar (23:59:59) GİB Teknolojiye
elektronik ortamda iletilmelidir.
      YN ÖKC Günlük Satış Raporları günlük hazırlanacak ve günlük gönderilecektir.
İki veya daha fazla günü içeren tek bir YN ÖKC Günlük Satış Raporu hazırlanmayacaktır.
     Ayrıca ilgili günlerde YN ÖKC kullanarak belge düzenlenmese bile YN ÖKC
Günlük Satış Raporu hazırlanarak [İlgili alanlar 0 (sıfır) olarak.] GİB Teknolojiye
gönderilmelidir.

   2.5    YN ÖKC Mali Rapor Bildiriminde Dikkat Edilecek Diğer Hususlar

      2.5.1 YN ÖKC Mali Rapor Bildirimini Farklı Yöntemle Gönderme Talebi

     YN ÖKC Günlük ve Aylık Satış Raporlarının hazırlanması ve GİB Teknolojiye
gönderilmesi aşamalarında gerekli olan rapor paketinin gönderilmesi ve sorgulanması,

YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                 40/42
hata kodları ve anlamları gibi diğer teknik hususlar YN ÖKC Gelir İdaresi Başkanlığı
Mesajlaşma Protokolü (GMP) dokümanında yer almaktadır.

       Bununla birlikte, işletmelerin teknik ve altyapı sorunlarının mevcudiyeti nedeniyle
Basit/Bilgisayar bağlantılı YN ÖKC’lerden gerçekleşen günlük ve aylık satışlara ait mali
raporlarını ÖKC TSM Merkezleri aracılığıyla GİB Teknolojiye iletemeyecek durumda
olan mükellefler, teknik ve altyapı sorunlarının niteliğini tevsik edici bilgi ve belgelerle
birlikte Başkanlığımıza yazılı müracaat ederek, YN ÖKC’lere ait mali bilgileri ÖKC
TSM Merkezleri dışındaki yöntemlerle GİB Teknolojiye bildirme izni alabilirler. Bu
şekilde izin alan mükellefler, Başkanlıktan izin aldıkları hususunu (ÖKC TSM Merkezi
üzerinden bilgi iletmeyecek ÖKC’lerin marka, model, sicil no’larını da belirterek), sahip
oldukları her bir ÖKC’nin üreticisine ayrı ayrı olmak üzere yazılı olarak bildirmek
zorunda olup, bu durumda söz konusu YN ÖKC’lere ilişkin mali bilgilerin elektronik
ortamda bildirilmesi yükümlülüğü mükellefe ait olacaktır.

       GİB Teknolojiye iletilen YN ÖKC Mali Raporları Dijital Vergi Dairesi üzerinden
erişilen İnternet Vergi Dairesinde yer alan ÖKC İşlemleri bölümündeki Yeni Nesil ÖKC
Günlük/Aylık Satış Rapor Bildirimleri alanından kontrol edilebilecektir.

      YN ÖKC Mali Raporlarında yer alan bilgilerin hatalı olduğunun anlaşılması
durumunda 213 sayılı Vergi Usul Kanununun cezai hükümleri saklı kalmak kaydıyla
(Bildirim süresinden sonra düzeltme yapılması durumunda cezai sorumluluk söz konusu
olabilecek olup, bildirim süresi içinde yapılan düzeltmelerle ilgili herhangi bir cezai
sorumluluk söz konusu olmayacaktır.) gerekli düzeltme işlemleri yapılabilecektir.

      2.5.2 Mali Raporun Dijital Vergi Dairesi Üzerinden Erişilen İnternet Vergi
             Dairesinde Görüntülenmesi ve Güncellenmesi

       Başkanlığımıza iletilen YN ÖKC Mali Raporları Dijital Vergi Dairesi üzerinden
erişilen İnternet Vergi Dairesinde yer alan ÖKC İşlemleri bölümündeki Yeni Nesil ÖKC
Mali Rapor Bildirimleri alanından kontrol edilebilecektir. Hatalı bildirimler ise tercih
edilen yöntem ile tüm bilgileri kapsayan yeni bir rapor gönderilerek düzeltilebilecektir.

      YN ÖKC Mali Raporlarında yer alan bilgilerin hatalı olduğunun anlaşılması
durumunda 213 sayılı Vergi Usul Kanununun cezai hükümleri saklı kalmak kaydıyla
(Bildirim süresinden sonra düzeltme yapılması durumunda cezai sorumluluk söz konusu
olabilecek olup, bildirim süresi içinde yapılan düzeltmelerle ilgili herhangi bir cezai
sorumluluk söz konusu olmayacaktır.) gerekli düzeltme işlemleri yapılabilecektir.


3   DİĞER HUSUSLAR VE YÜRÜRLÜK

   Bu Kılavuzda içeriği belirlenen EN ÖKC Aylık Satış Raporu ile YN ÖKC Aylık Satış
Raporunun Temmuz 2024 döneminden itibaren GİB Teknolojiye gönderilmesi
gerekmektedir.

    YN ÖKC Günlük Satış Raporları ise 2/8/2024 (1/8/2024 tarihinde yapılan tüm
işlemleri içerecek şekilde) tarihinden itibaren GİB Teknolojiye gönderilecektir.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                    41/42
   30/12/2023 tarihli ve 32415 sayılı (2. Mükerrer) Resmi Gazete’de yayımlanan 557 Sıra
No.lu Vergi Usul Kanunu Genel Tebliği kapsamında, kullandıkları EN ÖKC’leri,
1/7/2024 tarihine kadar YN ÖKC’ler ile değiştiren mükellefler;

   - Yukarıdaki paragraflarda belirlenen dönem veya tarihlerden önce YN ÖKC
kullanmaya başlamışlarsa belirlenen dönem veya tarih itibarıyla,

   - Yukarıdaki paragraflarda belirlenen dönem veya tarihlerden sonra YN ÖKC
kullanmaya başlamışlarsa kullanım tarihini içeren dönemler itibarıyla,

   Bu Kılavuzda belirlenen şekilde YN ÖKC Mali Raporlarını göndermeye
başlayacaklardır.

   Bu Kılavuzun yayımlandığı tarih itibarıyla Ödeme Kaydedici Cihazlardan
Gerçekleştirilen Satışlara Ait Aylık Mali Bilgilerin Bildirim Yöntemi Tercihi ve
Bildirimlere İlişkin İzlenecek Usul ve Esaslar Teknik Kılavuzu ile Perakende Mal
Satışları ile Hizmet İfalarına İlişkin Mali Rapor Bildirim Kılavuzu yürürlükten
kaldırılmıştır.

   Bu Kılavuzda içeriği belirlenen EN ÖKC Aylık Satış Raporu ile YN ÖKC Aylık Satış
Raporunun gönderilmesine başlanılan tarihe kadar yürürlükten kaldırılan Perakende Mal
Satışları ile Hizmet İfalarına İlişkin Mali Rapor Bildirim Kılavuzunda belirtilen şekilde
aylık satış raporları gönderilmeye devam edilecektir.

   Bu Kılavuz yayımı tarihinde yürürlüğe girer.


YN ÖKC Mali Rapor Bildirim Teknik Kılavuzu 1.0
                                                                                 42/42
