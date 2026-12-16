---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/YNOKC_e-Belge_Basv_Uyg_Us_ve_Esas_Teknik_Kilavuzu_122026.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/anasayfa.html"
sayfa: 11
sha256: 063e526315678bcf5a6eccc1b37c240f23afff04ebbff9a877498b0c38ad2a6e
boyut_bayt: 656610
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

Gelir İdaresi Başkanlığı

Yeni Nesil Ödeme Kaydedici Cihazlardan

    e-Belge Düzenlenmesine İlişkin

  Başvuru, Uygulama Usul ve Esasları

           Teknik Kılavuzu


              Sürüm 1.0


             9 ARALIK 2026
            YN ÖKC e-BELGE BAŞVURU, UYGULAMA USUL VE ESASLARI TEKNİK KILAVUZU


    TARİHÇE


Version        Tarih            Hazırlayan                           Açıklama

  1.0        9.12.2026                                                İlk Sürüm


                                                                Onaylayan         Tarih


 YN ÖKC e-Belge Başvuru, Uygulama Usul ve Esasları Teknik Kılavuzu Sürüm 1.0      2
            YN ÖKC e-BELGE BAŞVURU, UYGULAMA USUL VE ESASLARI TEKNİK KILAVUZU


  İÇİNDEKİLER


         TARİHÇE ...................................................................................................................... 2

         İÇİNDEKİLER ................................................................................................................ 3

         TANIMLAR VE KISALTMALAR ...................................................................................... 4

         GİRİŞ ............................................................................................................................ 6

         4.1. Amaç .................................................................................................................... 6

         GENEL ESASLAR........................................................................................................... 6

         5.1. YN ÖKC ile e-Belge Düzenlenmesi........................................................................ 7

         YN ÖKC'LERDEN DÜZENLENEBİLECEK e-BELGE TÜRLERİ ............................................ 8

         6.1. YN ÖKC'lerden Zorunlu Olarak Düzenlenmesi Gereken e-Belge Türleri.............. 8

         6.2. YN ÖKC'lerden Düzenlenebilecek Diğer e-Belge Türleri ...................................... 9

         YN ÖKC'LERDEN e-BELGE DÜZENLEME BAŞVURUSU ................................................. 9

         7.1. Dış Hizmet Sağlayıcıdan Hizmet Alan ÖKC Üreticileri .......................................... 9

         7.2. Başvuru Dilekçesinde Bulunması Gereken Bilgiler .............................................. 9

         TEST ORTAMI VE TEST SÜRECİ .................................................................................. 10

         İZİN VE İLAN SÜRECİ.................................................................................................. 10


YN ÖKC e-Belge Başvuru, Uygulama Usul ve Esasları Teknik Kılavuzu Sürüm 1.0                                                               3
            YN ÖKC e-BELGE BAŞVURU, UYGULAMA USUL VE ESASLARI TEKNİK KILAVUZU


  TANIMLAR VE KISALTMALAR

Bu Teknik Kılavuzda geçen;

 3100 sayılı Kanun      6/12/1984 tarih ve 3100 sayılı Katma Değer Vergisi Mükelleflerinin
                        Ödeme Kaydedici Cihazları Kullanmaları Mecburiyeti Hakkında
                        Kanunu

 API                    Uygulama Programlama Arayüzünü (Application Programming
                        Interface)

 Bakanlık               Hazine ve Maliye Bakanlığını

 Başkanlık / GİB        Gelir İdaresi Başkanlığını

 Dış Hizmet Sağlayıcı   YN ÖKC Üreticisine TSM hizmetlerinin tamamını veya bir kısmını
                        sağlayan üçüncü taraf hizmet sağlayıcıyı

 e-Arşiv Portal         Başkanlık tarafından hizmete sunulan GİB e-Arşiv Portal
                        uygulamasını

 e-Belge                Şekil hükümlerinden bağımsız olarak Vergi Usul Kanununa göre
                        düzenlenmesi zorunlu olan belgelerde yer alan bilgileri içeren
                        elektronik kayıtlar bütününü

 FKM                    Felaket Kurtarma Merkezini

 GİB Teknoloji          Gelir İdaresi Başkanlığı Bilgi Sistemlerini

 GMP                    Gelir İdaresi Başkanlığı Mesajlaşma Protokol dokümanlarını

 Kanun                  4/1/1961 tarih ve 213 sayılı Vergi Usul Kanununu

 YN ÖKC TSM             YN ÖKC bilgilerinin (üretim, aktivasyon, hurdaya ayırma, devir,
 Merkezi                bakım vb. işlemlere ait) takip edilmesi, bu cihazların üreteceği fiş,
                        mali belge veya rapor bilgilerinin Başkanlıkça belirlenen teknik
                        standartlara uygun olarak gizlilik ve güvenliği sağlanarak toplanması,
                        saklanması, işlenmesi, anlık ve/veya periyodik olarak GİB'e
                        iletilmesi, mükellefler ve YN ÖKC Üreticilerine sunulması ve
                        raporlanması hizmetlerini gerçekleştirmek üzere Başkanlıkça
                        yetkilendirilecek Yeni Nesil Ödeme Kaydedici Cihazlar Güvenli
                        Servis Sağlayıcı Merkezlerini

 YN ÖKC Üreticisi       YN ÖKC'ler ile YN ÖKC TSM Merkezinden sorumlu olan, YN
                        ÖKC'lerin ithali/üretimi, satışı ve satış sonrası bakım onarım
                        hizmetlerinin yürütülmesi için Hazine ve Maliye Bakanlığından onay
                        alan firmayı


YN ÖKC e-Belge Başvuru, Uygulama Usul ve Esasları Teknik Kılavuzu Sürüm 1.0                4
              YN ÖKC e-BELGE BAŞVURU, UYGULAMA USUL VE ESASLARI TEKNİK KILAVUZU


 Özel Entegratör        509 Sıra No.lu Vergi Usul Kanunu Genel Tebliği kapsamında e-
                        Belgelerin oluşturulması, imzalanması, iletilmesi, muhafazası ve
                        ibrazı konularında mükelleflere hizmet vermek üzere gerekli teknik
                        yeterlilikleri sağlayan ve Başkanlık tarafından yapılan test ve
                        değerlendirmeler sonucunda izin verilen kuruluşu

 TÜBİTAK                Türkiye Bilimsel ve Teknolojik Araştırma Kurumunu

 UBL-TR                 Başkanlıkça e-Belge uygulamaları için belirlenen UBL tabanlı veri
                        formatlarını

 YN ÖKC                 GİB Teknoloji ile bağlı oldukları YN ÖKC TSM Merkezi aracılığı
                        ile sürekli çevrimiçi çalışabilen, IP tabanlı, oluşturduğu fiş ve mali
                        raporları güvenli şekilde iletebilen, 426 Sıra No.lu Vergi Usul
                        Kanunu Genel Tebliği ile bu Teknik Kılavuzda belirtilen yeni nesil
                        ödeme kaydedici cihazı

ifade eder.


YN ÖKC e-Belge Başvuru, Uygulama Usul ve Esasları Teknik Kılavuzu Sürüm 1.0                      5
             YN ÖKC e-BELGE BAŞVURU, UYGULAMA USUL VE ESASLARI TEKNİK KILAVUZU


   GİRİŞ

Yeni nesil ödeme kaydedici cihazlar, kayıt dışı ekonomiyle mücadele, vergi güvenliğinin
sağlanması, mükellef işlemlerinin elektronik ortamda izlenebilir hale getirilmesi ve elektronik
belge uygulamalarının yaygınlaştırılması amacıyla, GİB Teknoloji ile çevrimiçi çalışabilecek
şekilde tasarlanan cihazlardır.

Elektronik   belge    uygulamalarının   yaygınlaşması,   ticari   işlemlerin   dijital   ortamda
gerçekleştirilmesi, tahsilat ve belge düzenleme süreçlerinin bütünleşik hale gelmesi ve
perakende satış noktalarında belge düzenleme süreçlerinin sadeleştirilmesi ihtiyacı dikkate
alınarak, 593 Sıra No.lu Vergi Usul Kanunu Genel Tebliği ile YN ÖKC’ler üzerinden
elektronik belge düzenlenebilmesine izin verilmiştir.

4.1. Amaç

Bu Kılavuz, YN ÖKC'lerden e-Belge düzenlemek isteyen YN ÖKC Üreticilerinin Başkanlığa
yapacakları başvuruları, YN ÖKC'lerden e-Belge düzenlenmesine ilişkin usul ve esasları, test
ve ilan süreçlerini açıklamak amacıyla hazırlanmıştır.

Bu kapsamda Kılavuz ile;

      YN ÖKC'lerden e-Belge düzenlemek isteyen YN ÖKC Üreticilerinin başvuru
       şartlarının,
      Başvuru dilekçesinde bulunması gereken bilgi ve belgelerin,
      YN ÖKC'lerden e-Belge düzenlenmesine ilişkin usul ve esasların,
      YN ÖKC'lerden düzenlenebilecek e-Belge türlerinin,
      GİB Teknoloji tarafından sağlanacak test ortamının kullanımına ilişkin esasların,
      e-Belge düzenleme izni ile cihaz marka/modeli ve e-Belge türlerinin ilanına ilişkin
       esasların,
      YN ÖKC Üreticilerinin bu Kılavuz kapsamındaki sorumluluklarının

belirlenmesi amaçlanmaktadır.


   GENEL ESASLAR

593 Sıra No.lu Vergi Usul Kanunu Genel Tebliği uyarınca, 509 Sıra No.lu Vergi Usul Kanunu
Genel Tebliği kapsamında düzenlenebilen e-Belgeler YN ÖKC'lerden düzenlenebilecektir.


YN ÖKC e-Belge Başvuru, Uygulama Usul ve Esasları Teknik Kılavuzu Sürüm 1.0                   6
             YN ÖKC e-BELGE BAŞVURU, UYGULAMA USUL VE ESASLARI TEKNİK KILAVUZU


YN ÖKC'ler üzerinden e-Belge düzenlenebilmesi için, söz konusu cihazların ihtiyaç duyulan
teknik gereklilikleri sağlaması, YN ÖKC Üreticisinin marka/model belirterek Başkanlığa
başvuruda bulunması, başvurunun Başkanlıkça uygun görülmesi, TÜBİTAK tarafından teknik
inceleme ve test süreçlerinin olumlu sonuçlanarak buna ilişkin raporun Başkanlığa
gönderilmesi gerekmektedir.

e-Belge düzenleyebilen YN ÖKC marka/modeli ve e-Belge türleri ynokc.gib.gov.tr ve
ebelge.gib.gov.tr adreslerinde ilan edilir. Başkanlıkça izin verilmeyen YN ÖKC marka/modeli
ve e-Belge türü bakımından YN ÖKC'lerden e-Belge düzenlenemez.

YN ÖKC'lerden e-Belge düzenlenebilmesi, mükelleflerin 509 Sıra No.lu Vergi Usul Kanunu
Genel Tebliği kapsamında belirtilen e-Belge düzenleme yöntemleri ile ilgili hakkını ortadan
kaldırmaz.

5.1. YN ÖKC ile e-Belge Düzenlenmesi

YN ÖKC tarafından oluşturulan ve YN ÖKC mali sertifikası ile imzalanan e-Belgeler, ilgili e-
Belge uygulamasına ilişkin mevzuat ve teknik kılavuzlarda belirlenen diğer şartları da
taşımaları kaydıyla, elektronik belge olarak kabul edilir. YN ÖKC mali sertifikası ile imzalanan
e-Belgenin hukuki geçerliliği bakımından;

 a) e-Belgenin YN ÖKC tarafından, ilgili e-Belge türüne ilişkin yayımlanmış kılavuzlara
     uygun şekilde oluşturulmuş olması,

 b) e-Belgenin YN ÖKC'ye ait mali sertifika ile imzalanmış olması,

 c) e-Belgenin/raporun alıcısına veya Başkanlığa iletilmesi,

gerekmektedir.

Bu kapsamda e-Belgeye ilişkin dört temel işlem aşağıdaki şekilde yürütülür:

                    İşlem                                       Sorumlu Unsur

e-Belgenin oluşturulması                        YN ÖKC

e-Belgenin imzalanması                          YN ÖKC

e-Belgenin/raporun iletilmesi                   YN ÖKC TSM Merkezi

e-Belgenin saklanması                           YN ÖKC TSM Merkezi


YN ÖKC e-Belge Başvuru, Uygulama Usul ve Esasları Teknik Kılavuzu Sürüm 1.0                   7
            YN ÖKC e-BELGE BAŞVURU, UYGULAMA USUL VE ESASLARI TEKNİK KILAVUZU


YN ÖKC'lerden düzenlenecek e-Belgeler, YN ÖKC tarafından oluşturulur ve YN ÖKC mali
sertifikası ile imzalanır. YN ÖKC’lerden düzenlenen e-Belgelerin YN ÖKC mali sertifikaları
ile elektronik olarak imzalanması iş sahibinin veya namına imzaya mezun olanların imzası
yerine geçer.

YN ÖKC tarafından oluşturulan ve imzalanan e-Belgenin iletilmesi ve saklanması, YN ÖKC
Üreticisinin kendisine ait YN ÖKC TSM Merkezi tarafından yerine getirilir.


   YN ÖKC'LERDEN DÜZENLENEBİLECEK e-BELGE TÜRLERİ

509 Sıra No.lu Vergi Usul Kanunu Genel Tebliği kapsamında düzenlenebilen e-Belgeler, bu
Kılavuzda belirtilen usul ve esaslara uygun olmak kaydıyla YN ÖKC'ler üzerinden
düzenlenebilecektir.

YN ÖKC'lerden düzenlenecek e-Belgeler, YN ÖKC tarafından oluşturulacak ve mali sertifika
ile imzalanarak düzenlenecektir. Ancak YN ÖKC'lerden düzenlenecek her e-Belge için, ilgili
e-Belge türüne ilişkin yayımlanmış kılavuzlarda yer alan format, standart ve iletim kurallarına
uyulması zorunludur.

6.1. YN ÖKC'lerden Zorunlu Olarak Düzenlenmesi Gereken e-Belge Türleri

e-Belge düzenlenmesine izin verilmesi istenen YN ÖKC'lerin asgari olarak aşağıda belirtilen
e-Belge türlerini desteklemesi zorunludur:

 a) e-Fatura,

 b) e-Arşiv Fatura,

 c) e-İrsaliye,

 ç) e-Gider Pusulası,

 d) e-Adisyon.

Bu kapsamda YN ÖKC Üreticileri, yukarıda sayılan e-Belge türlerinin YN ÖKC tarafından
oluşturulması ve YN ÖKC mali sertifikası ile imzalanması için teknik gereklilikleri sağlamakla
yükümlüdür.


YN ÖKC e-Belge Başvuru, Uygulama Usul ve Esasları Teknik Kılavuzu Sürüm 1.0                  8
            YN ÖKC e-BELGE BAŞVURU, UYGULAMA USUL VE ESASLARI TEKNİK KILAVUZU


6.2. YN ÖKC'lerden Düzenlenebilecek Diğer e-Belge Türleri

YN ÖKC'lerden zorunlu olarak düzenlenmesi gereken e-Belge türlerine ilave olarak, 509 Sıra
No.lu Vergi Usul Kanunu Genel Tebliği kapsamında düzenlenebilen diğer e-Belge türlerinin
düzenlenmesinin talep edilmesi durumunda, söz konusu e-Belge türü için Başkanlığa
başvurulması, gerekli teknik gerekliliklerin sağlanması ve ilgili e-Belge türü için TÜBİTAK
test ve değerlendirme süreçlerinin tamamlanması gerekir.


  YN ÖKC'LERDEN e-BELGE DÜZENLEME BAŞVURUSU

YN ÖKC'lerden e-Belge düzenlemek isteyen YN ÖKC Üreticilerinin, Başkanlığa yazılı
başvuruda bulunmaları gerekmektedir.

Başvurunun Başkanlıkça değerlendirmeye alınabilmesi için, başvuru sahibi YN ÖKC
Üreticisinin kendisine ait YN ÖKC TSM Merkezinin bulunması ve başvuru kapsamındaki
cihaz, sistem, yazılım ve süreçlerin bu Kılavuzda ve YN ÖKC’lere Ait ÖKC TSM Merkezleri
Teknik Kılavuzu, YN ÖKC’lere Ait ÖKC TSM Merkezlerinin Başvuru, Test, Denetim ve Onay
Teknik Kılavuzu ve YN ÖKC’lere Ait ÖKC TSM Merkezlerinin Bilgi Sistemleri Denetimi
Adımları Teknik Kılavuzunda belirtilen gereklilikleri karşılayacak şekilde hazırlanmış olması
gerekmektedir.

7.1. Dış Hizmet Sağlayıcıdan Hizmet Alan ÖKC Üreticileri

YN ÖKC TSM hizmetlerini dış hizmet sağlayıcı aracılığıyla alan YN ÖKC Üreticileri, bu
Kılavuz kapsamında YN ÖKC'lerden e-Belge düzenleme izni için başvuruda bulunamazlar.

7.2. Başvuru Dilekçesinde Bulunması Gereken Bilgiler

YN ÖKC'lerden e-Belge düzenleme izni almak isteyen YN ÖKC Üreticilerinin Başkanlığa
yapacakları başvuru dilekçesi aşağıdaki unsurları kapsamalıdır:

 a) Başvuru sahibi YN ÖKC Üreticisinin unvanı, vergi kimlik numarası, adresi, iletişim
     bilgileri ve yetkili kişi bilgileri,

 b) Başvuru kapsamındaki YN ÖKC marka ve modellerine ilişkin bilgiler,

 c) Başvuru kapsamında YN ÖKC'lerden düzenlenmesi talep edilen e-Belge türleri,

 ç) YN ÖKC TSM Merkezi test sunucuları IP ve web servis uç nokta bilgilerini içeren "Test
     Tanım Formu",


YN ÖKC e-Belge Başvuru, Uygulama Usul ve Esasları Teknik Kılavuzu Sürüm 1.0                9
            YN ÖKC e-BELGE BAŞVURU, UYGULAMA USUL VE ESASLARI TEKNİK KILAVUZU


 d) YN ÖKC TSM Merkezi üretim sunucuları IP ve web servis uç nokta bilgilerini içeren
      "Canlı Tanım Formu",

 e) YN ÖKC TSM Merkezi FKM sunucuları IP ve web servis uç nokta bilgilerini içeren "FKM
      Tanım Formu",

 f) Başkanlıkça gerekli görülmesi halinde talep edilecek diğer bilgi ve belgeler.


   TEST ORTAMI VE TEST SÜRECİ

YN ÖKC'lerden e-Belge düzenleme izni başvurusu Başkanlıkça uygun görülen YN ÖKC
Üreticilerine, başvuru kapsamındaki e-Belge türleri bakımından test ortamı sağlanır.

Test ortamı; TÜBİTAK testleri öncesinde YN ÖKC'nin e-Belge oluşturma ve YN ÖKC mali
sertifikası ile imzalanan e-Belgelerin/raporların YN ÖKC TSM Merkezi tarafından alıcısına ve
Başkanlık sistemlerine iletme yeterliliklerinin test edilmesi amacıyla kullanılır.

YN ÖKC Üreticileri, test ortamında yalnızca izin verilen kapsamda işlem yapabilir. Test
ortamında, mükelleflere ait gerçek veriler ile gerçek satış işlemleri yapılamaz ve test ortamı
amacı dışında kullanılamaz.

Başvuru dosyasının uygun görülmesi ve üreticinin test sürecine alınması, YN ÖKC'lerden e-
Belge düzenleme izni verildiği anlamına gelmez. YN ÖKC'lerden e-Belge düzenleme izni
verilebilmesi için, TÜBİTAK tarafından yürütülecek test ve teknik inceleme süreçlerinin
başarıyla tamamlanması ve Başkanlık tarafından ilan edilmesi gerekmektedir.

Bu kapsamda, başvuru yapan YN ÖKC Üreticisine, Başkanlık tarafından test ortamı erişim
bilgileri iletilir. e-Belge hizmeti sunmak isteyen YN ÖKC Üreticileri; Başkanlıkça yayımlanan
"e-Fatura Uygulaması Test Planı" ve "Elektronik Arşiv Başvuru Kılavuzu"nda belirtilen ve
başvuru yaptığı belge türleri ile uyumlu test adımlarını başarıyla tamamlamak, gerekli kanıtları
oluşturmak ve test ve teknik inceleme süreçlerinden önce TÜBİTAK'a iletmekle yükümlüdür.


   İZİN VE İLAN SÜRECİ

TÜBİTAK tarafından teknik inceleme ve test süreçlerinin olumlu sonuçlanarak buna ilişkin
raporun Başkanlığa gönderilmesi sonrasında ilgili YN ÖKC'lere dair olumlu rapor
kapsamındaki e-Belge türleri için düzenleme izni verilir.


YN ÖKC e-Belge Başvuru, Uygulama Usul ve Esasları Teknik Kılavuzu Sürüm 1.0                  10
            YN ÖKC e-BELGE BAŞVURU, UYGULAMA USUL VE ESASLARI TEKNİK KILAVUZU


YN ÖKC'lerden e-Belge düzenleme izni; üretici, YN ÖKC marka ve modeline bağlı olarak e-
Belge türü bazında verilir.

YN ÖKC'lerden e-Belge düzenlenmesine izin verilen YN ÖKC Üreticileri, YN ÖKC marka ve
modelleri ile bu cihazlar üzerinden düzenlenebilecek e-Belge türleri Başkanlık tarafından
ynokc.gib.gov.tr ve ebelge.gib.gov.tr adreslerinde ilan edilir.


YN ÖKC e-Belge Başvuru, Uygulama Usul ve Esasları Teknik Kılavuzu Sürüm 1.0           11
