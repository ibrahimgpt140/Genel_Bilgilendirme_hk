---
tur: "e-Defter (edefter.gov.tr)"
baslik: "e-Defter Yazılım Uyumluluk Onay Kılavuzu"
kaynak: "https://www.edefter.gov.tr/dosyalar/kilavuzlar/e-DefterYazilimUyumlulukOnayKilavuz.pdf"
gib_sayfa: "https://www.edefter.gov.tr/edefteryazilimuyumlulukbasvurusu.html"
sayfa: 31
sha256: 11fa16338f81968694197752b2d3c7e0d4b6725a3641b6c58a4ab762757e72a4
boyut_bayt: 2826351
donusturme: "pdftotext"
alindi: 2026-12-16
---

# e-Defter Yazılım Uyumluluk Onay Kılavuzu

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-Defter Uygulaması
Yazılım Uyumluluk Onayı
       Versiyon 1.6


       Kasım 2016

         ANKARA
        GELİR İDARESİ BAŞKANLIĞI

Uygulama ve Veri Yönetimi Daire Başkanlığı
                   (I)
Versiyon      Yayım       Eklenen/Silinen/Değişen                   Açıklama
              Tarihi              Bölüm
1.0        24.02.2012                 --                 İlk yayım tarihi
                                                         Bölünmüş e-Defter ’in
                        3.3 e-Defter Dosyaları ve Test   testlerine ilişkin 5 ve 6
1.1        12.03.2013
                                  Adımları               numaralı senaryolar
                                                         eklenmiştir. (syf. 12, 13)
                                                         Yazılım Uyumluluk Raporunda
                                                         belirtilmesi istenen hususlar
                      2.2 Yazılım Uyumluluk Tanıtım      detaylandırılmıştır. Yeni
1.2        04.04.2014 Raporu                             hususlar eklenmiştir.
                                                         Platform bağımsız e-Defter
                                                         yazılım onayı alma imkânı
                                                         getirilmiştir. (syf. 6, 7, 8)
                                                         7 numaralı senaryo ve
                        3.3 e-Defter Dosyaları ve Test
1.2        04.04.2014                                    açıklamaları eklenmiştir. (syf.
                                  Adımları
                                                         13,14)
                      4.2 Test Planı Oluşturma           7 numaralı senaryo ile ilişkili
                      4.3 Test Adımlarının Yerine        ekran alıntıları eklenmek
1.2        04.04.2014 Getirilmesi                        suretiyle mevcut ekran alıntıları
                      4.4 Test Senaryolarının            da güncellenmiştir. (syf. 19, 21,
                      Tamamlanması                       25)
                                                         “Platform bağımsız” e-Defter
                      2.2 Yazılım Uyumluluk Tanıtım      Yazılım onayı için Yazılım
1.3        15.04.2014 Raporu                             Uyumluluk raporunda
                                                         belirtilmesi istenen hususlarda
                                                         bazı değişiklikler yapılmıştır.
                      2.2 Yazılım Uyumluluk Tanıtım      Yazılım Uyumluluk raporunda
1.4        18.04.2014 Raporu                             belirtilmesi istenen hususlarda
                                                         bazı değişiklikler yapılmıştır.

                                                         Dizin yapısında bazı ek bilgiler
                      2.2 Yazılım Uyumluluk Tanıtım      istenmiştir ve aynı aya ait
1.5        05.11.2014
                      Raporu                             dosyaların saklanma biçimi tek
                                                         bir kurala bağlanmıştır.

                        2.2 Yazılım Uyumluluk Tanıtım     Yazılım Uyumluluk raporuna
1.6        25.10.2016   Raporu                                   tasfiye dönemi
                                                            tanımlamalarına ilişkin
                                  Sayfa 29                  açıklamalar eklenmiştir.
                        2.2 Yazılım Uyumluluk Tanıtım      Dizin yapısında YIL bilgisi
1.6        25.10.2016   Raporu                            yerine hesap dönemi bilgisi
                                      Sayfa 8                     eklenmiştir.
İçindekiler
1    Genel Açıklamalar ................................................................................................. 5

2    Başvuru ................................................................................................................. 6

    2.1     Uyumluluk Başvurusunun Yapılması ............................................................. 6

    2.2     Yazılım Uyumluluk Tanıtım Raporu ............................................................... 6

    2.3     Başvurunun Kabulü ve Testlere Başlanması ................................................. 9

3    Test Süreci ............................................................................................................. 9

    3.1     Testlerin İçeriği .............................................................................................. 9

    3.2     Kaynak Uygulama Belirtim Standardı ......................................................... 10

    3.3     e-Defter Dosyaları ve Test Adımları ........................................................... 11

4    Test Aracı Kullanımı ............................................................................................. 15

    4.1     Test Aracına Giriş ........................................................................................ 15

    4.2     Test Planı Oluşturma ................................................................................... 18

    4.3     Test Adımlarının Yerine Getirilmesi ............................................................ 21

     4.3.1 Test Adımının Başarı ile Tamamlanması ................................................. 23

     4.3.2 Test Adımında Hata Oluşması ................................................................. 24

    4.4     Test Senaryolarının Tamamlanması ............................................................ 25

5    Testlerin Tamamlanması ..................................................................................... 26

6    Taahhütname, Uyumluluk Onayı, Duyuru .......................................................... 27
7   Tasfiye Dönemi Firma Tanımlamaları ……………………………………………………….                                                               29
    1 Genel Açıklamalar
Bu belge, 1 Sıra No.lu Elektronik Defter Genel Tebliğinin “3.2 Yazılımların Uyumluluk
Onayı” başlıklı bölümünde öngörülen yazılımların uyumluluk onayları ile ilgili test
süreci ve test planının duyurulması amacıyla hazırlanmıştır.

İlgili Genel Tebliğ hükümlerine göre elektronik defter tutmak isteyen mükellefler
defterlerini     oluşturmada,    kaydetmede,      onaylamada    ve    muhafaza     etmede
kullanacakları yazılımların uyumluluk onayı almış bir yazılım olması gerekmektedir.

Belirtilen yazılım uyumluluk onayı, ticari amaçlı özel ya da paket program şeklinde
olan yazılımlar için olduğu gibi, ticari amaç taşımaksızın mükellefin kendi kullanımı
için geliştirdiği (inhouse) yazılımlar için de geçerlidir.

Müşterilerinin ihtiyaçları doğrultusunda özel ya da paket yazılım geliştiren yazılım
üreticileri, geliştirdikleri e-Defter yazılımları için bu kılavuzda belirtilen esaslara göre
uyumluluk onayı aldıktan sonra yazılım üreticileri ve ilgili yazılımın adı
www.edefter.gov.tr internet adresinden duyurulacaktır. Bu yazılımlar aracılığıyla e-
Defter oluşturmak isteyen mükelleflerin başvurularında ayrıca yazılım uyumluluk
testi yapmalarına gerek bulunmamaktadır.

Mükellefin kendi kullanımına özel geliştirilen yazılımlardan uyumluluk testini
geçenler ise ilgili sitede duyurulmayacaktır. Bu tür yazılım uyumluluk onayı sadece
başvuruyu yapan mükellefe özgü olduğundan aynı yazılımın başka bir mükellef
tarafından kullanılması istenmesinde dahi kullanmak isteyen her mükellef yazılım
uyumluluk onayı başvurusunda bulunmalıdır.

Yazılım uyumluluk onayı için yapılan testlerin temel amacı, başvuru ekinde
Başkanlığa bildirilen yazılım uyumluluk tanıtım raporu ve yazılımların Tebliğ ve ilgili
teknik kılavuzlarda açıklanan format ve standartlara uygun biçimde e-Defter ve e-
Defter beratlarını oluşturup oluşturamadığının tespit edilmesidir. Bu bakımdan
uyumluluk testine girecek olan yazılım ile e-Defter dosyalarının nasıl oluşturulacağı
söz konusu yazılımı tanıtıcı dokümanlarda detaylı biçimde açıklanmalıdır.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                      Kasım 2016
Versiyon : 1.6                                                                       5 / 31
    2 Başvuru
    2.1 Uyumluluk Başvurusunun Yapılması

Yazılımların uyumluluk onayı başvuruları bir dilekçe ile Gelir İdaresi Başkanlığı Yeni
Ziraat Mah. Etlik Cad. No: 16             06110 Dışkapı/ANKARA adresine yapılacaktır.
Başvuruda bulunulan yazılımın müşterilerinin ihtiyaçları doğrultusunda geliştirilen
ticari amaçlı bir yazılım veya mükellefin kendi kullanımı için geliştirilen bir yazılım
olduğu hususu dilekçede açıkça belirtilecektir.

Dilekçe ekinde;

    a) www.edefter.gov.tr internet adresinde yayımlanan e-Defter Yazılım Geliştirici
          Taahhütnamesi,

    b) Uyumluluk onayı alınacak yazılımı tanıtma amaçlı bilgilerin yer aldığı “Yazılım
          Uyumluluk Tanıtım Raporu ”

sunulmalıdır.

    2.2 Yazılım Uyumluluk Tanıtım Raporu

Uyumluluk onayı alınacak yazılımı tanıtma amaçlı bilgilerin yer aldığı Yazılım
Uyumluluk Tanıtım Raporu en az aşağıdaki bilgileri içerecek şekilde hazırlanmalıdır.

Uyumluluk onayının verilmesi durumunda Yazılım Uyumluluk Tanıtım Raporu,
yazılım     ile   ilgili   ortaya   çıkabilecek   her   türlü   inceleme,   araştırma   ve
değerlendirmede temel belge ve ispat aracı olarak kullanılacaktır.

Raporda aşağıda sayılan hususlara mutlaka yer verilecektir. Uyumluluk onayı alınacak
yazılımı tanıtma amaçlı bilgilerin yer aldığı Yazılım Uyumluluk Tanıtım Raporu en az
aşağıdaki bilgileri içerecek şekilde hazırlanmalıdır.

Uyumluluk onayının verilmesi durumunda Yazılım Uyumluluk Tanıtım Raporu, yazılım
ile ilgili ortaya çıkabilecek her türlü inceleme, araştırma ve değerlendirmede temel
belge ve ispat aracı olarak kullanılacaktır.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                     Kasım 2016
Versiyon : 1.6                                                                     6 / 31
Yazılım Uyumluluk Raporu yazılırken aşağıda belirtilen hususlara yer verilmelidir, bu
hususlara yer vermeyen raporların revize edilmesi istenir:

       e-Defter yazılımının adı, versiyonu veya sürüm numarası gibi ayırt edici
        özellikleri,

       e-Defter yazılımın geliştirildiği programlama dili,

       e-Defter yazılımın çalıştığı işletim sistemi(leri),

       e-Defter yazılımının defter dosyalarını oluştururken deftere kaynaklık edecek
        verileri XML alanlarına nasıl map ettiğinin iş akış şemaları/izahı, (Yeni
        düzenlemeyle e-Defter yazılımlarının muhasebe programları ile entegre olma,
        bir muhasebe programına bağlı olarak çalışma zorunluluğu kaldırılmıştır.
        “Platform Bağımsız” olarak da e-Defter yazılımlarına onay verilebilecektir.
        Platform bağımsız yapıda muhasebe programından fiş girişlerinin nasıl

        yapıldığının, muhasebe programındaki kontrollerin ve de muhasebe
        programının tablo yapılarının anlatılmasına gerek yoktur. Muhasebe
        programlarından e-Defter yazılımına kaynaklık edecek veriler csv, xml vb.
        formatlarında gelebilir; muhasebe programının veritabanı tablolarından
        çekilebilir; ya da e-Defter yazılımının veritabanı tablosu da olabilir, bu
        tablolara önce veriler yazılıp sonra defter oluşturulabilir. Buradaki aktarım
        yönteminde/yöntemlerinde herhangi bir kısıtlama bulunmamaktadır. Burada
        dikkat edilmesi gereken husus şema ve şematron kurallarına uygun olarak

        XML alanlarını dolduracak verilerin alınmış olmasıdır. Örneğin, doküman tipi
        fatura seçilmişse doküman tarihi ve doküman numarası girilmiş olmalıdır. Bu
        tip örnekler çoğaltılabilir. e-Defter paketinde sch klasöründe bu kurallar ve
        hata uyarı mesajları bulunmaktadır. e-Defter yazılımı defterleri oluşturduktan
        sonra şema ve şematrondan geçireceğinden hatalar yakalanacaktır fakat ilk
        baştan kurallara uygun veriler getirilmesi bu ihtimali baştan elimine eder,
        hata alınmaz. Bu kısımla ilgili olarak raporda anlatılması istenen deftere
        kaynaklık edecek verilerin XML alanlarına map edilmesi işleminin nasıl
        yapıldığıdır. Platform bağımsız yapı için uyumluluk raporunun bu kısmının
        belirtilen formatta yazılması ön koşuldur lakin bir kereye mahsus

e-Defter Uygulaması Yazılım Uyumluluk Onayı                                 Kasım 2016
Versiyon : 1.6                                                                   7 / 31
        olarak Gelir İdaresi başkanlığına yapılacak olan demoda herhangi bir
        muhasebe programından örnek kasa/fiş/çek/teminat mektubu vb. girişlerin
        yapılması istenecektir. Demoda gerçek zamanlı defter oluşturulacağı için
        böyle bir gereksinim doğmaktadır.)

       Defter beratlarının imzalanmalarının (mali mühür sertifikası / e-imza ile) iş
        akış şemaları ve ekran alıntıları,

       Oluşturulan defter dosyalarının/beratlarının şema ve şematron kontrolünden
        geçirilmelerine ait iş akış şemaları ve ekran alıntıları, (Burada beklenen
        yazılımın oluşan XML dosyalarını şema ve şematrondan geçirdiğinden emin
        olunmasıdır, bir şekilde yanlış XML oluştuğunda e-Defter yazılımı şema ve
        şematron kontrolü safhasında bir uyarı mesajı vermeli ve hatanın
        düzeltilmesi için bir yönlendirmede bulunmalıdır. Bu kontrollerin yapılması
        Gelir İdaresi Başkanlığı’na gönderilecek beratın doğru ve tam olmasını garanti
        edecektir, böylelikle e-Defter yazılımı mükellef defterini yüklerken alabileceği
        olası bir şema/şematron hatası ihtimalini baştan elimine edecektir. Bu
        sürecin izahı ve uyarı mesajlarının ekran alıntıları yeterli olacaktır.)

       Parçalı defter oluştururken kullanılan bölme mantığının (200 MB kısıtına göre
        otomatik bölmenin ve manuel tarih seçerek isteğe bağlı defter bölmenin) iş
        akış şemaları ve ekran alıntıları,

       Yevmiye/kebir dosyalarının, yevmiye/kebir beratlarının ve GİB onaylı
        yevmiye/kebir beratlarının içinde tutulduğu dizin yapısının ekran alıntıları
        (Dizin yapısı standart ağaç yapısında olmalı ve ilgili ayın paketleri bir klasörde,
        tüm ayların toplamı hesap dönemi klasöründe ve hesap dönemlerinin
        tamamı da aynı klasörde olacak şekilde bilgisayarın yerel depolamasında
        saklanmalıdır. XML dosyalarını mükellefin/denetim elemanının düzgün
        görüntüleyebilmesi için XSLT dosyaları da ilgili dizinlere konulmalıdır. Dizin
        yapısı …./VKN/ HESAP DÖNEMİ /AY/ altında Y-K dosyaları *defterler+, YB-KB
        dosyaları *defter beratları+, GIB-YB ile GIB-KB dosyaları *GIB onaylı defter
        beratları+ şeklinde olmalıdır ),

e-Defter Uygulaması Yazılım Uyumluluk Onayı                                         Kasım 2016
Versiyon : 1.6                                                                         8 / 31
       GİB’den inen ve başında GİB ön eki olan beratların (Örneğin, GİB-
        1234567890-201101-YB-0000.xml) içeriğinin dolu ya da boş olup olmadığının
        kontrol edilmesi, XML içeriğinin şema ve şematrondan geçirilmesi, imza
        değerinin kontrol edilmesi ve aynı klasör ağaç yapısında ilgili dizine konması
        işlemlerinin akış şemaları ve ekran alıntıları,

       Son olarak ihtiyaç duyulan diğer açıklamalar.

Başkanlık gerek görmesi halinde onaylanması istenen yazılımın kuruluma hazır bir
örneğini ve/veya yazılım ve uygulamasını tanıtabilecek teknik personel de
isteyebilecektir.


    2.3 Başvurunun Kabulü ve Testlere Başlanması

Dokümanlar üzerinden yapılacak değerlendirme sonucunda uygun bulunan başvuru
sahiplerine testlere başlayabilecekleri yazılı olarak bildirilecek ve e-Defter Test
aracına giriş yetkisi tanınacaktır. Giriş yetkisinin tanınması ile birlikte test süreci
başlamış olacaktır.

e-Defter Test Aracına giriş, gerçek kişiler için mali mühür ya da nitelikli elektronik
imza, tüzel kişiler için mali mühür sertifikası ile yapılacağından, başvuruda bulunan
yazılım geliştiricileri 5070 sayılı Elektronik İmza Kanunu hükümleri çerçevesinde
üretilen nitelikli elektronik sertifikasını veya 397 Sıra No.lu Vergi Usul Kanunu
Genel Tebliği kapsamında Mali Mühür Sertifikasını edinmiş olmalıdırlar.

Yazılım uyumluluk onayı için başvuranlar, uyumluluk testlerini www.edefter.gov.tr
internet adresinde yer alan e-Defter test aracını kullanarak gerçekleştirecektir.
Yazılımın sürümü değiştiğinde uyumluluk onayı için tekrar başvuruda bulunulması
gerekmektedir.


    3 Test Süreci
    3.1 Testlerin İçeriği

Test aracı, uyumluluk başvurusu yapılan yazılım ile oluşturulan e-Defter ve berat
dosyalarının şema, şematron, mühürleme ve/veya imzalama kurallarına uygun
e-Defter Uygulaması Yazılım Uyumluluk Onayı                                 Kasım 2016
Versiyon : 1.6                                                                  9 / 31
olarak hazırlanıp hazırlanmadığını değerlendiren ve sonuçları otomatik olarak
gösteren bir uygulamadır.

Testler, uyumluluğu sınanan yazılım tarafından üretilen yevmiye defteri, büyük
defter ve bunlara ilişkin berat dosyalarının test sistemine yüklenmesi ve sonuçların
test aracı tarafından otomatik değerlendirilmesi suretiyle yapılacaktır.

Test aracı ile test edilecek yevmiye defteri, büyük defter ve beratlar,
www.edefter.gov.tr internet adresindeki içeriklerde belirtilen standartlara göre
hazırlanacaktır. Hazırlanan defter ve berat örnekleri kendilerine ait mali mühür
sertifikası veya elektronik imza sertifikası ile imzalanacaktır. Örnek XML dosyalarında
kendi vergi kimlik numaraları veya TC kimlik numaraları yer almalıdır.

Yazılım ile ilgili diğer değerlendirmeler yazılıma ilişkin Başkanlığa sunulan rapor
üzerinden yapılacaktır. Başkanlık rapor üzerinden inceleme yaparken yazılımın
kuruluma hazır örneğini isteyebileceği gibi yerinde ya da uzaktan bağlantı suretiyle
incelemelerde de bulunabilir. Ayrıca yazılım ve uygulamasını tanıtabilecek teknik
personel isteyebilir.

Başkanlık, yazılım uyumluluk onayı süreci ve sonrasında gerekli gördüğü hususlarda
ek bilgi ve belgeler isteyebilecektir.

    3.2 Kaynak Uygulama Belirtim Standardı

Uyumluluk testine girecek her uygulama hazırlayacağı XBRL belgelerinde kaynak
uygulama adı/bilgisini (gl-bus:sourceApplication) belirtmek zorundadır. Program adı,
versiyonu ve diğer bilgileri aşağıdaki standartta olmalıdır.

PROGRAM_ÜRETİCİ_VERGINO##PROGRAM_ÜRETİCİ_ÜNVAN##PROGRAM_ADI##VERSİYON

Örnek: “1234567890##AAA Yazılım LTD. ŞTİ.##BBB Programı##1.0”

Uyumluluk testinden geçen           uygulama bilgileri    gerçek ortamda     (e-Defter
Uygulamasında) kontrol edilecek, uyumlu program listesinde bulunmayan kaynak
uygulamaya sahip defter paketleri kabul edilmeyecektir. Bu nedenle kaynak
uygulama bilgilerinin test ederken doğru yazılması önemlidir. e-Defter Yazılım


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                  Kasım 2016
Versiyon : 1.6                                                                   10 / 31
Geliştirici Taahhütnamesi’nde yazılmış olan unvan ile bu XML alanına yazılan unvan
harfiyen aynı olmalıdır.

e-Defter yazılımlarının her yeni versiyonu yeniden test sürecinden geçmeli ve onay
almalıdır.

    3.3 e-Defter Dosyaları ve Test Adımları

Uyumluluk testleri aşağıda sayılan 7 test senaryosu ve her senaryo için 4 test
adımından oluşmaktadır.

    Adım 1        Yevmiye defteri yüklenmesi

    Adım 2        Yevmiye defteri beratının yüklenmesi

    Adım 3        Büyük defterin yüklenmesi

    Adım 4        Büyük defter beratının yüklenmesi

Test sürecinin başarılı olarak tamamlanması için her test senaryosunda test
adımlarının ayrı ayrı ve sırası ile gerçekleştirilmesi gerekmektedir.


    Senaryo 1

             İ.   Gönderilecek defterler ve beratlar 2011 yılının herhangi bir ayına ait
                  olmalıdır.

           II. Defterin ziplenmiş hali en fazla 1 MB olacaktır.

          III. En az 10 en çok 30 maddelik, bazı maddeleri 4 den fazla ana hesap içeren
                  yevmiye defteri yüklenmelidir.

          IV.     Yüklenen defterin içinde en az 10 çeşit ana hesap türü alt hesapları ile
                  birlikte bulunmalıdır.

          V.      Defterler için tanımlanmış XBRL dosyasının bütün elemanları
                  kullanılmalıdır.

          VI.     Yüklenen yevmiye defteri bilgilerinin esas alınacağı büyük defter ve
                  defterlere ait berat dosyaları da yüklenmelidir.

e-Defter Uygulaması Yazılım Uyumluluk Onayı                                     Kasım 2016
Versiyon : 1.6                                                                      11 / 31
    Senaryo 2

             İ.      En az 100, en çok 1000 madde bulunan kapanış işlemlerini içeren
                     2010 Aralık ayına ait yevmiye defteri yüklenmelidir.

            II. Defterin ziplenmiş hali en fazla 2 MB olacaktır.

            III. Yüklenen defterin içinde en az 15 çeşit ana hesap türü alt hesapları ile
                     birlikte bulunmalıdır.

            IV.      Yüklenen yevmiye defterlerinin bilgilerinin esas alınacağı büyük defter
                     ve defterlere ait berat dosyaları da yüklenmelidir.

    Senaryo 3

             İ.      En az 100, en çok 1000 madde bulunan açılış işlemlerini içeren 2011
                     Ocak ayına ait yevmiye defteri yüklenmelidir.

            II. Defterin ziplenmiş hali en fazla 2 MB olacaktır.

            III. Yüklenen defterin içinde en az 15 çeşit ana hesap türü alt hesapları ile
                     birlikte bulunmalıdır.

            IV.      Yüklenen yevmiye defterlerinin bilgilerinin esas alınacağı büyük defter
                     ve defterlere ait berat dosyaları da yüklenmelidir.

    Senaryo 4

       İ.         Gönderilecek defterler ve beratlar 2011 yılının herhangi bir ayına ait
                  olmalıdır.

      II. Defterin ziplenmiş hali en fazla 10 MB olacaktır.

     III. En az 5000, en çok 10000 maddelik yevmiye defteri yüklenmelidir.

     IV.      Yüklenen defterin içinde en az 20 çeşit ana hesap türü alt hesapları ile
                  birlikte bulunmalıdır.

      V.          Yüklenen yevmiye defteri bilgilerinin esas alınacağı büyük defter ve
                  defterlere ait berat dosyaları da yüklenmelidir.

Oluşturulacak defterin (kebir veya yevmiye XML dosyasının) boyutunun 200 MB’i
geçmesi halinde bölünmesi gerekmektedir. Senaryo                     5 ve Senaryo 6 bölünmüş
e-Defter Uygulaması Yazılım Uyumluluk Onayı                                        Kasım 2016
Versiyon : 1.6                                                                        12 / 31
defterin parçaları arasındaki uyumu test etmeyi amaçlamaktadır. Bu amaçla Senaryo
5 ile bölünecek defterin ilk parçası Senaryo 6 ile de bölünecek edefterin ikinci ve son
parçası test edilecektir.

e-Defter Uyumluluk Test Aracı ile iki parçaya bölünmüş defterin testi yapılmaktadır.
Parçalar arasındaki uyum ikiden fazla parçaya bölünmüş defterler için de geçerli
olmalıdır.

Senaryo 5 ve Senaryo 6 ile yüklenecek defterin boyutunun 200 MB olması gibi bir
zorunluluk yoktur. Defter daha küçük parçalara bölünerek test edilebilir. 200 MB üst
değerdir.

    Senaryo 5

       İ.    Gönderilecek defterler ve beratlar 2011 yılının herhangi bir ayına ait
             olmalıdır.

      II. Defterin ziplenmiş hali en fazla 10 MB olmalıdır

     III. Defter ve beratların paket adı parça numarası ‘0001’ değerine sahip
             olmalıdır.

     IV.     En az 10, en çok 10000 maddelik yevmiye defteri yüklenmelidir.

      V.     Yüklenen defterin içinde en az 10 çeşit ana hesap türü alt hesapları ile
             birlikte bulunmalıdır.

     VI.     Yüklenen yevmiye defteri bilgilerinin esas alınacağı büyük defter ve
             defterlere ait berat dosyaları da yüklenmelidir.

    Senaryo 6

       İ.    Gönderilecek defterler ve beratlar Senaryo 5 ile gönderilen döneme ait
             olmalıdır.

      II. Defterin ziplenmiş hali en fazla 10 MB olmalıdır

     III. Defter ve beratların paket adı parça numarası ‘0002’ değerine sahip
             olmalıdır.

     IV.     En az 10, en çok 10000 maddelik yevmiye defteri yüklenmelidir.

e-Defter Uygulaması Yazılım Uyumluluk Onayı                                   Kasım 2016
Versiyon : 1.6                                                                      13 / 31
      V.     Yüklenen defterin içinde en az 10 çeşit ana hesap türü alt hesapları ile
             birlikte bulunmalıdır.

     VI.     Yüklenen yevmiye defteri bilgilerinin esas alınacağı büyük defter ve
             defterlere ait berat dosyaları da yüklenmelidir.


    Senaryo 7

       İ.    Bu senaryo temelde Senaryo 1’in çok benzeridir. Bu senaryoda ek olarak
             şube bilgisi istenmektedir ve sınanmaktadır.

      İİ.    Gönderilecek defterler ve beratlar 2011 yılının herhangi bir ayına ait
             olmalıdır.

     İİİ.    Defterin ziplenmiş hali en fazla 1 MB olacaktır.

     IV.     En az 10 en çok 30 maddelik, bazı maddeleri 4 den fazla ana hesap içeren
             yevmiye defteri yüklenmelidir.

      V.     Yüklenen defterin içinde en az 10 çeşit ana hesap türü alt hesapları ile
             birlikte bulunmalıdır.

     VI.     Defterler    için    tanımlanmış   XBRL   dosyasının   bütün    elemanları
             kullanılmalıdır. Yüklenen yevmiye defteri bilgilerinin esas alınacağı bağlı
             ve uyumlu kebir (büyük defter) ve defterlere ait berat dosyaları da
             yüklenmelidir. Şube bilgisi 4 hane olarak girilecektir. Örneğin, ‘0001’
             şeklinde. Bu senaryo için her adımda şube bilgisi aynı olmalıdır. Şube
             bilgisi oluşturulurken dikkat edilmesi gereken hususlar teknik kılavuzda
             detaylı anlatılmıştır. Dosya adındaki ve dosya içeriğindeki şube bilgisi
             tutarlı olmalıdır.

Hazırlanan örnek defter dosyaları ise aşağıda sayılan adımlar takip edilerek testten
geçirilecektir. Her bir test adımı için test aracı içerisinde bir test planı
oluşturulmalıdır.

Test adımları sırasında uyulacak kurallar aşağıda sıralanmıştır;

e-Defter Uygulaması Yazılım Uyumluluk Onayı                                   Kasım 2016
Versiyon : 1.6                                                                      14 / 31
    a) Uyumluluk testi yapılan yazılımda şema/şematron kurallarına uygun biçimde
         oluşturulan yevmiye defteri ve yevmiye defteri bilgilerinin esas alınacağı
         büyük defter ve defterlere ait berat dosyaları hazırlanır.

    b) Hazırlanan her bir defter için test aracında tüm test senaryolarının yapılacağı
         test planı oluşturulur.

    c) Bir test planı 7 senaryo ve her bir senaryo için 4 test adımından oluşmaktadır.

    d) Oluşturulan test planında otomatik yönergeler takip edilerek önce yevmiye
         defteri daha sonra yüklenen yevmiye defterine ilişkin berat dosyası, daha
         sonra bir önceki adımda yüklenen yevmiye defterine ait büyük defter ve buna
         ilişkin berat dosyası yüklenecektir.

    e) Test planlarının başarılı biçimde tamamlanmasının ardından başarılı plan,
         Yazılım Test Aracı üzerinden değerlendirme yapılmak üzere başkanlığa
         bildirilecektir

    f) Başkanlığa bildirilen test planındaki beratlar zaman damgalı olacaktır.

    g) Her defter örneği bir aylık dönem için hazırlanacaktır.

    Test yapanlar istedikleri kadar plan oluşturabilir. Yazılım uyumluluk onayı için
    başarılı olunan test planı Başkanlıkça değerlendirmeye alınacaktır. Test aracının
    kullanımı ile ilgili detaylara bu belgenin 4 üncü bölümünde yer verilmiştir.


    4 Test Aracı Kullanımı
    4.1 Test Aracına Giriş

e-Defter Uyumluluk Test Aracına giriş https://uygtest.edefter.gov.tr/edefter/
internet adresinden başvurusu kabul edilen mükellefler tarafından Mali Mühür veya
Elektronik İmza kullanılarak yapılacaktır. Mali Mühür veya Elektronik İmza için
kullanılan donanım seçilip, şifre girilerek Tamam düğmesine tıklanır ve uygulama
çalıştırılır.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                   Kasım 2016
Versiyon : 1.6                                                                     15 / 31
İmza için kullanılacak sertifika seçilir ve Tamam düğmesine basılır.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                            Kasım 2016
Versiyon : 1.6                                                            16 / 31
İmzala düğmesi ile giriş metni mali mühürle elektronik olarak imzalanmış olur ve
e-Defter Uyumluluk Test Aracına giriş yapılır.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                Kasım 2016
Versiyon : 1.6                                                                17 / 31
    4.2 Test Planı Oluşturma

e-Defter Uyumluluk Test Aracına giriş yapıldığında e-Defter Test ana sayfası görülür.


Menüden Test Aracı’na tıklanarak kayıtlı test planları listelenir. Yeni Test Planı
Oluştur düğmesine basılarak yeni bir test planı oluşturulur.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                   Kasım 2016
Versiyon : 1.6                                                                       18 / 31
Plan oluşturulduğunda ekranda bir bilgi mesajı görülür.


Oluşturulan test planının durumu “Test Planı Başlamadı” şeklindedir. Test planını
başlatmak için Planı Aç düğmesine basılır.


Oluşturulan her yeni test planı için 7 adet senaryo geliştirilmiştir. Test adımlarını
gerçekleştirebilmek için Senaryoyu Aç düğmesine basılır.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                     Kasım 2016
Versiyon : 1.6                                                                     19 / 31
Senaryolar ile ilgili kısa bilgi için Senaryoyu Aç bağlantısının yanındaki soru işareti (?)
simgesine tıklanabilir. Açılan bilgi mesajında seçilen senaryo ile ilgili açıklamalar
verilmektedir.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                      Kasım 2016
Versiyon : 1.6                                                                       20 / 31
    4.3 Test Adımlarının Yerine Getirilmesi

Her bir senaryo 4 adımdan oluşmaktadır. Bir adım bitmeden diğer adıma
geçilememektedir. İlk adım olarak yevmiye defteri yüklenmelidir. Yüklemeye
başlamak için Başla düğmesine basılır.


Yevmiye defteri paketini test aracına yüklemek için Paketi Seç düğmesine basılır.


Paketi Seç düğmesine basıldığında zip formatındaki yevmiye defteri paketi seçilir.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                 Kasım 2016
Versiyon : 1.6                                                                 21 / 31
Yevmiye Defteri paketini araca yüklemek için Paketi Yükle düğmesine basılır.


Paket test aracına yüklendikten sonra kontrol işlemlerinden geçecektir. Bu kontroller
test aracı tarafından otomatik olarak yapılmaktadır.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                Kasım 2016
Versiyon : 1.6                                                                 22 / 31
      4.3.1 Test Adımının Başarı ile Tamamlanması

Kontrollerin tamamı başarılı bir şekilde gerçekleştiğinde test adımının başarılı
olduğunu bildiren bilgi mesajı görüntülenir.


Yevmiye Defteri paketinin yükleme işlemi test uygulamasında başarı ile
tamamlanmıştır. Yevmiye Defteri başarı ile yüklendikten sonra Yevmiye Defteri
Beratının yüklenmesi adımına geçilir. Sırası ile diğer adımlardaki paket yükleme
işlemleri tamamlanmalıdır.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                            Kasım 2016
Versiyon : 1.6                                                            23 / 31
      4.3.2 Test Adımında Hata Oluşması

Eğer gönderilen pakette bir hata varsa paket yapılan kontrollerde başarısız olacaktır.


Hatalı paket düzeltilip tekrar yüklendiğinde kontrolleri başarı ile geçebilir.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                      Kasım 2016
Versiyon : 1.6                                                                      24 / 31
Test planımızın durumu Test Aracı sayfasında “Test Planı Devam Ediyor” şeklindedir.


    4.4 Test Senaryolarının Tamamlanması

Test adımları başarı ile tamamlanan senaryo, “Test Senaryosu Başarı ile
Tamamlandı” durumunu alır.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                               Kasım 2016
Versiyon : 1.6                                                               25 / 31
    5 Testlerin Tamamlanması
Bütün senaryolar tamamlandığında test planının durumu “Test Planı Başarı ile
Tamamlandı” olur. Test planını Başkanlığın incelemesine sunmak için Başkanlığa ilet
düğmesine basılır.


Bitirilen test planı incelenmek üzere Gelir İdaresi Başkanlığı’na gönderilir.
e-Defter Uygulaması Yazılım Uyumluluk Onayı                                     Kasım 2016
Versiyon : 1.6                                                                     26 / 31
Test sonuçları incelenmek üzere Başkanlığa iletildiğinde test planı “Test Sonuçları
İnceleme Yapılmak Üzere Başkanlığa İletildi” durumunu alır.


    6 Taahhütname, Uyumluluk Onayı, Duyuru
Testler, yazılım test sonuçları inceleme yapılmak üzere Başkanlığa iletildiğinde
değerlendirilmeye alınacaktır.

Değerlendirmeler;

       Yazılım test aracından gelen test sonuçları,

       Yazılım uyumluluk tanıtım raporu,

       Yazılımın, Tebliğ ve ilgili teknik kılavuzlarda açıklanan format ve standartlara
        uygun biçimde e-Defter ve e-Defter beratlarını oluşturup oluşturamadığının
        tespiti,

e-Defter Uygulaması Yazılım Uyumluluk Onayı                                   Kasım 2016
Versiyon : 1.6                                                                     27 / 31
         Yazılım uyumluluk tanıtım raporu ile defter ve berat örneklerinin birbirine
          uygunluğu,

         Başkanlıkça istenmesi halinde diğer bilgi ve belgeler,

üzerinden yapılacaktır.

Başkanlık tarafından yapılan incelemeler sonucunda, yazılımları uyumlu olarak
değerlendirilen başvuru sahiplerine yazı ile Yazılım Uyumluluk Onayı verilecektir.
Geliştirilen yazılımlardan uyumluluk onayı verilmesi uygun görülmeyen başvuru
sahiplerine tespit edilen eksikliklerle birlikte yazılımlarının e-Defter oluşturmaya
uygun bulunmadığı bir yazı ile bildirilerek tamamlanması için süre verilir. Eksikliklerin
verilen     sürede      tamamlanması     zorunludur.    Bu    sürede   de   eksikliklerini
tamamlayamayanların yazılım uyumluluk onayı almak istemeleri halinde yeniden
başvuru yapmaları gerekmektedir.

Yazılım Uyumluluk Onayı alan ticari nitelikteki özel ya da paket yazılım geliştiren
yazılım üreticileri ve ilgili yazılımın adı ve versiyonu www.edefter.gov.tr internet
adresinden duyurulacaktır. Mükellefin kendi kullanımı için geliştirilen yazılımlardan
uyumluluk testini geçenler ise ilgili sitede duyurulmayacaktır.

Başkanlık tarafından verilen yazılım uyumluluk onayı, sadece yazılım testinden geçen
versiyon için verilmiş olup yazılımın her yeni versiyonunun yeniden test sürecinden
geçmesi ve onay alması gerekmektedir.


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                    Kasım 2016
Versiyon : 1.6                                                                     28 / 31
    7      Tasfiye Dönemi Firma Tanımlamaları
       Her ne sebeple olursa olsun, tasfiye haline giren kurumların
vergilendirilmesinde hesap dönemi yerine tasfiye dönemi geçerli olacaktır.

        Tasfiye, kurumun tasfiyeye girmesine ilişkin genel kurul kararının tescil
edildiği tarihte başlar ve tasfiye kararının tescil edildiği tarihte sona erer.

     Başlangıç tarihinden aynı hesap dönemi sonuna kadar olan dönem ile bu
dönemden sonraki her hesap dönemi ve tasfiyenin sona erdiği dönem için ilgili hesap
dönemi başından tasfiyenin bitiş tarihine kadar olan dönem bağımsız bir tasfiye
dönemi sayılır.

      Tasfiyenin aynı hesap dönemi içinde sona ermesi halinde tasfiye dönemi,
kurumun tasfiye haline girdiği tarihte başlayacak ve tasfiyenin bittiği tarihe kadar
devam edecektir.

        Tasfiye Durumunun Örnek ile Anlatımı:

   Mali Yıl Başlangıç Tarihi 01/01/2016 ve Bitiş Tarihi 31/12/2016 olan Bir Firmanın
21/05/2016 Tarihinde Tasfiyeye Girmesi Halinde Yapacağı İşlemler;


    1. Mali Yıl ve Dönem Başlangıç-Bitiş tarihleri:


e-Defter Uygulaması Yazılım Uyumluluk Onayı                               Kasım 2016
Versiyon : 1.6                                                               29 / 31
2. Yevmiye Numarası ve Yevmiye Madde Numarası;


     3. Kontrol Numarası(uniqueID);


4.   Defter Bölme Numarası;


e-Defter Uygulaması Yazılım Uyumluluk Onayı      Kasım 2016
Versiyon : 1.6                                      30 / 31
ÖNEMLİ NOT: Örnekler normal hesap dönemine tabi firmalar için verilmiştir. Özel
hesap dönemine tabi firmaların mali yıl başlangıç ve bitiş tarihleri farklı
olabilmektedir.

TASFİYE HALİNDE DİZİN YAPISINDA YAPILMASI GEREKENLER

Örneğin 15 Mayıs 2016 tarihinde tasfiyeye girmiş firmanın klasör yapısı aşağıda
ekranda gösterildiği üzere olmalıdır.


                           Şekil 1. Tasfiye hali için GİB standardında yayımlanan dizin yapısı (ağaçlı yapı)


                           Şekil 2. Tasfiye hali için GİB standardında yayımlanan dizin yapısı (ağaçlı yapı)


e-Defter Uygulaması Yazılım Uyumluluk Onayı                                                             Kasım 2016
Versiyon : 1.6                                                                                                 31 / 31
