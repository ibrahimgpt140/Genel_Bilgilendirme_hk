---
tur: "GİB belgesi"
baslik: "Yeni Nesil ÖKC uygulamasına ilişkin “Gelir İdaresi Başkanlığı YN ÖKC - Harici Donanım ve Yazılım Haberleşme Protokolü GMP-3” dokümanının güncellenmiş sürümüne ilişkin TASLAK dokümanı yayınlanmıştır. Taslağın geliştirilmesine ilişkin görüş ve önerilerinizi 8.12.2017 tarihi 17:30’a kadar okc_teknik_ekip@gelirler.gov.tr mail adresine bildirebilirsiniz. Taslağa ulaşmak için tıklayınız."
kaynak: "https://ynokc.gib.gov.tr/UploadedFiles/Files/GMP3_v4.0_taslak.pdf"
gib_sayfa: "https://ynokc.gib.gov.tr/Home/DuyuruDetay/8026"
sha256: 7f7216269c1d537fa5f8ce8490ae6dfc77e8a739be5b8bd0def85558699c1414
boyut_bayt: 4433472
donusturme: "pdftotext"
alindi: 2026-12-30
---

Gelir Ġdaresi BaĢkanlığı
YN ÖKC - Harici Donanım ve Yazılım
   HaberleĢme Protokolü
   GMP-3

   Sürüm 4.0

   .. ……. 2017

   GMP-3 SPESİFİKASYONLARI

   TARĠHÇE

   Version   Tarih   Hazırlayan   Açıklama
1.0   20.01.2015   Ġlk Sürüm
2.0   20.03.2015   ÖKC TSM Merkezi Kılavuzuna göre revize
   edilmiĢ sürüm.
3.0   12.04.2016   Güncelleme
4.0   .... …..2017    483 Sıra No.lu VUK Genel Tebliğinde
   belirtilen açıklamalara göre güncelleme,
    Mesaj baĢlığı kullanımına iliĢkin güncelleme,
    Elektronik para ile ödeme kuruluĢlarının,
   ödeme hizmetlerine aracılık, iĢyerinde sanal
   POS kullanımı, belediye ulaĢım kartları ve
   yardım kartları ile ödemelere iliĢkin ilke ve
   akıĢlara iliĢkin güncelleme,
    Harici donanım (PC dahil) ve yazılımların YN
   ÖKC ile bağlantı esaslarına iliĢkin güncelleme,
    Lokanta ve restoranlarda kullanılan sipariĢ
   sistemlerinin YN ÖKC ile birlikte çalıĢma
   esaslarına iliĢkin güncelleme,
    Ġfadelerin daha açık ve net anlaĢılmasına
   iliĢkin güncelleme,
   içeren sürüm.

   YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
   2

   GMP-3 SPESİFİKASYONLARI

   Onaylayan   Tarih

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
3

   GMP-3 SPESİFİKASYONLARI

ĠÇĠNDEKĠLER
I-   BĠRĠNCĠ BÖLÜM: KISALTMALAR ............................................................................ 9

1.   KISALTMALAR ................................................................................................................ 9

II- ĠKĠNCĠ BÖLÜM: GENEL BĠLGĠLER ........................................................................ 11

2.   GENEL ............................................................................................................................. 11

   2.1.   Doküman Ġçeriği ........................................................................................................ 11

   2.2.   Amaç .......................................................................................................................... 11

   2.3.   Kapsam ...................................................................................................................... 12

   2.4.   Grupları İtibariyle Harici Bağlantılar .......................................................................... 16

   2.5.   Uyumluluk ................................................................................................................. 20

   2.6.   Fiziksel ĠletiĢim Katmanı........................................................................................... 20

   2.7.   MesajlaĢma Alt Yapısı............................................................................................... 21

   2.8.   TLV (Tag - Length - Value) ...................................................................................... 22

   2.9.   Padding ĠĢlemleri ....................................................................................................... 22

   2.10.   Mesaj Açıklamaları ................................................................................................ 23

   2.11.   Mesaj Alanları ........................................................................................................ 23

   2.11.1.   ĠĢlem Grubu .................................................................................................... 23

   2.11.2.   EĢleĢme Veri Grubu........................................................................................ 24

   2.11.3.   GĠB Harici Veri Grubu ................................................................................... 25

   2.11.4.   Bankacılık Veri Grubu .................................................................................... 26

   2.11.5.   Özel Veri Grubu ............................................................................................. 31

III- ÜÇÜNCÜ BÖLÜM: YN ÖKC HARĠCĠ CĠHAZ EġLEġMESĠ VE GÜVENLĠ
ANAHTAR PAYLAġIMI ESASLARI: ............................................................................... 32

3.   YN ÖKC HARĠCĠ CĠHAZ EġLEġMESĠ VE GÜVENLĠ ANAHTAR PAYLAġIMI ..... 32

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
4

   GMP-3 SPESİFİKASYONLARI

   3.1.   Genel .......................................................................................................................... 32

   3.2.   Harici Cihaz (PC Hariç) EĢleĢtirmesi ve Güvenlik Gereksinimleri .......................... 32

   3.2.1.   Algoritma Parametreleri ..................................................................................... 39

   3.2.2.   Algoritma Referansları ....................................................................................... 39

   3.2.3.   PÖKC Sertifikasının Doğrulanması ...................................................................... 40

   3.2.4.   EĢleĢme ve Güvenli Anahtar PaylaĢma Periyodu .............................................. 41

   3.2.5.   Harici Cihaz YN ÖKC iletiĢiminde ĠĢlem Sıra Numarası Kullanımı ................ 41

   3.3.   PC EĢleĢmesi ve Güvenlik Gereksinimleri ................................................................ 43

   3.3.1.   Algoritma Parametreleri ..................................................................................... 44

   3.3.2.   PÖKC Sertifikasının doğrulanması .................................................................... 45

   3.3.3.   EĢleĢme ve Güvenli Anahtar PaylaĢım Periyodu ............................................... 45

   3.3.4.   PC – YN ÖKC ĠletiĢiminde ĠĢlem Sıra Numarası Kullanımı ............................. 46

   3.4.   Mesaj Tipleri.............................................................................................................. 47

   3.4.1.   INIT Mesajı ........................................................................................................ 49

   3.4.2.   KEYREQ Mesajı ................................................................................................ 50

   3.4.3.   CLOSE Mesajı ................................................................................................... 51

   3.4.4.   Echo Mesajı ........................................................................................................ 53

IV- DÖRDÜNCÜ BÖLÜM: YN ÖKC – HARĠCĠ EFT- POS ENTEGRASYONU ........ 54

4.   YN ÖKC – HARĠCĠ EFT-POS ENTEGRASYONU ....................................................... 54

   4.1.   Genel .......................................................................................................................... 54

   4.2.   Mesaj Tipleri.............................................................................................................. 54

   4.3.   Mesaj Açıklamaları.................................................................................................... 58

   4.3.1.   Ödeme Uygulaması (Banka) Seçimi .................................................................. 58

   4.3.2.   Ödeme Alma Mesajı........................................................................................... 59

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
5

   GMP-3 SPESİFİKASYONLARI

   4.3.3.   Yazıcı Satır Yazdır MesajlaĢmaları.................................................................... 61

   4.3.4.   Ek Nüsha Al ....................................................................................................... 63

   4.3.5.   Günsonu BaĢlatma Mesajı .................................................................................. 63

   4.3.6.   Bakım BaĢlat Mesajı .......................................................................................... 65

   4.3.7.   Bilgi Sorgu Mesajı ............................................................................................. 66

   4.3.8.   Bilgilendirme Mesajı .......................................................................................... 68

   4.3.9.   Kaydet Mesajı .................................................................................................... 68

   4.3.10.   FiĢ Yazdır Mesajı............................................................................................ 70

   4.3.11.   Ġptal Mesajı ..................................................................................................... 71

   4.3.12.   FiĢ BaĢlığı Yazdırıldı ...................................................................................... 72

   4.3.13.   Banka Listesi Ġsteği ........................................................................................ 73

   4.3.14.   Ġade Mesajı ..................................................................................................... 74

   4.3.15.   ĠletiĢim Paketi Yönlendir Mesajı .................................................................... 76

   4.4.   EFT-POS ĠĢlemlerinin ÖKC TSM Merkezi Üzerinden Yönlendirilmesi ................. 77

   4.4.1.   Mesaj Yapısı ....................................................................................................... 78

   4.4.2.   ÖKC TSM Merkezinde Yapılacak Kontroller ................................................... 79

V- BEġĠNCĠ BÖLÜM: HARĠCĠ CĠHAZ EġLEġTĠRME- TANIMLANDIRMA
SÜRECĠ: ................................................................................................................................. 83

5.   HARĠCĠ CĠHAZ EġLEġTĠRME – tanımlandırma PRENSĠPLERĠ ................................ 83

   5.1.   Tübitak Onayına Tabi EĢleĢtirmeler .......................................................................... 83

   5.2. Tübitak Onayı Zorunlu Olmayan EĢleĢtirme ve Tanımlandırmalar ..................... 83

   5.3. Harici Cihazlar ÇalıĢma Prensipleri .......................................................................... 84

   5.3.1.Tutar ve KDV Üzerinde Etkisi Olan Harici Sistemler............................................. 85

   5.3.2. Ödeme Ara Yüzleri Ġle Yapılacak Olan Bağlantılar ............................................... 89

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
6

   GMP-3 SPESİFİKASYONLARI

   5.3.3. ĠĢlem Tutarı Üzerinde Etkisi Olmayan Harici Cihazlar .......................................... 93

   5.4.   Harici Donanım ve Yazılımların Sürüm/Revizyon Yönetimi ................................... 93

   5.4.1.   Tutar Ve KDV Üzerinde Etkisi Olan Harici Sistemler ...................................... 93

   5.4.2.   Ödeme Ara Yüzleri Bağlantısı ........................................................................... 93

   5.4.3. Hassas Verilerin Korunması ................................................................................ 94

   5.5.   Harici Sistem Fonksiyonel ve Güvenlik Kriterleri .................................................... 94

VI- ALTINCI BÖLÜM: LOKANTA VE RESTORANLARDA KULLANILAN HARĠCĠ
SĠSTEMLERĠN YN ÖKC ĠLE   EġLEġTĠRĠLMESĠ   VE   HARĠCĠ   SĠSTEM
UNSURLARININ ÇALIġMA ESASLARI:........................................................................ 97

6.   SELF SERVĠS, MASADA YEMEK HĠZMETĠ VEREN VEYA KAPIYA TESLĠM
YAPAN LOKANTA, RESTORAN VB. ĠġYERLERĠNDE KULLANILAN YN ÖKC‟LER
ĠLE HARĠCĠ SĠSTEMLERĠN ENTEGRE ÇALIġMASINA AĠT ANA ĠLKELER: .............. 97

   6.1. YN ÖKC - Harici Sistem Entegrasyonu Ana Ġlkeleri: ............................................. 97

   6.2. Özel Kartlar veya Yemek Çekleri Kullanılmak Suretiyle Self Servis, Masada
   Yemek Hizmeti Veren veya Kapıya Teslim Yapan Lokanta, Restoran vb. ĠĢyerlerinde
   Verilen Hizmetlere ĠliĢkin AkıĢlar ve Belge Düzeni ...................................................... 100

VII-   ÜYE ĠġYERĠ ANLAġMASI YAPAN KURULUġ NĠTELĠĞĠNDEKĠ KURUM
VE KURULUġLARIN GIB BS’YE TANIMLANMASI .................................................. 103

VIII-   6493   SAYILI   KANUN   KAPSAMINDA   ÖDEMEYE   ARACILIK
HĠZMETLERĠ VE ELEKTRONĠK PARA ĠLE YAPILAN ÖDEMELER ĠÇĠN YENĠ
NESĠL ÖDEME KAYDEDĠCĠ CĠHAZLAR ĠLE ENTEGRASYON SÜRECĠ ......... 105

   8.1.   YN ÖKC Kullanan ĠĢletmelerde Elektronik Para KuruluĢları Aracılığı ile ve
   Elektronik Para ile Yapılan Ödemeler Ġzlenecek Olan AkıĢ .............................................. 106

   8.2.   YN ÖKC Kullanan ĠĢletmelerde Elektronik Para KuruluĢları ve Ödeme KuruluĢları
   Aracılığı ile Yapılan Ödemeye Aracılık Hizmetlerinde Ġzlenecek Olan AkıĢ ................... 109

IX- YN ÖKC KULLANAN ĠġLETMELERDE BELEDĠYE ULAġIM VE YARDIM
KARTLARI ARACILIĞI ĠLE YAPILAN ÖDEMELERDE ENTEGRASYON .......... 112

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
7

   GMP-3 SPESİFİKASYONLARI

X- ÖDEMENĠN ĠġYERĠNDE “SANAL POS” KULLANILMAK SURETĠYLE
ALINMASI HALĠNDE “SANAL POS” ĠLE YENĠ NESĠL ÖDEME KAYDEDĠCĠ
CĠHAZLARIN ENTEGRASYONU ................................................................................... 115

EK – 1 : SELF SERVĠS, MASADA YEMEK HĠZMETĠ VEREN VEYA KAPIYA TESLĠM
YAPAN LOKANTA, RESTORAN VB. ĠġYERLERĠNDE KULLANILAN YN ÖKC‟LER
ĠLE HARĠCĠ SĠSTEMLERĠN ENTEGRE ÇALIġMASINA AĠT UYGULANABĠLECEK
METODLAR .......................................................................................................................... 121

   MODEL 1 - SĠPARĠġ GĠRĠġĠ VE ÖDEMENĠN KASĠYERĠN ÖNÜNDE YAPILDIĞI
   DURUM ............................................................................................................................. 123

   MODEL 3-A - SĠPARĠġĠN EL TERMĠNALĠNDEN ALINDIĞI VE ÖDEMENĠN
   MASTER ÖKC ĠLE AYNI ÖKC TSM MERKEZĠ ÜZERĠNDE ÇALIġAN, FARKLI YN
   ÖKC‟DEN YAPILDIĞI DURUM ..................................................................................... 125

   MODEL 3-B - SĠPARĠġĠN EL TERMĠNALĠNDEN ALINDIĞI VE ÖDEMENĠN
   MASTER ÖKC‟DEN FARKLI ÖKC TSM MERKEZĠ ÜZERĠNDE ÇALIġAN, FARKLI
   YN ÖKC‟DEN YAPILDIĞI DURUM .............................................................................. 127

   MODEL 4-A - SĠPARĠġĠN EFT-POS ÖZELLĠKLĠ YN ÖKC‟DEN ALINDIĞI VE
   ÖDEMENĠN DE AYNI YN ÖKC‟DEN YAPILDIĞI DURUM ....................................... 129

   MODEL 4-B - SĠPARĠġĠN EFT-POS ÖZELLĠKLĠ YN ÖKC‟DEN ALINDIĞI,
   ÖDEMENĠN AYNI ÖKC TSM MERKEZĠ ÜZERĠNDE ÇALIġAN, FARKLI YN
   ÖKC‟DEN YAPILDIĞI DURUM ..................................................................................... 130

   MODEL 4-C - SĠPARĠġĠN EFT-POS ÖZELLĠKLĠ YN ÖKC‟DEN ALINDIĞI,
   ÖDEMENĠN FARKLI ÖKC TSM MERKEZĠ ÜZERĠNDE ÇALIġAN, FARKLI YN
   ÖKC‟DEN YAPILDIĞI DURUM ..................................................................................... 132

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
8

   GMP-3 SPESİFİKASYONLARI

I- BĠRĠNCĠ BÖLÜM: KISALTMALAR

1. KISALTMALAR
Bu Teknik Kılavuzda yer verilen kısaltmalar ve anlamları aĢağıdaki tabloda belirtilmiĢtir.
Kısaltma   KarĢılığı
AES   Advanced Encryption Standard
ACK   Acknowledgement
ASCII   American Standard Code for Information Interchange (Bilgi DeğiĢimi Ġçin Amerikan
   Standart Kodlama Sistemi)
BCD   Binary Coded Decimal

BIN   Bank Identification Number

DH   Diffie-Hellmann

LRC   Longitundinal Redundancy Check

EFT   Elektronik Fon Transferi

ESHYS / ESHS   Elektronik Sertifika Hizmet Sağlayıcısı

ETX   End Of Text

GMP   Gelir Ġdaresi BaĢkanlığı MesajlaĢma Protokolü (GMP TK-1, GMP-TK-2)

NAK/NACK   Negative Acknowledge Character

YN ÖKC   Yeni Nesil Ödeme Kaydedici Cihaz

POS   Point Of Sale (SatıĢ Noktası)

RSA   Rivest Shamir Adleman (Sayısal imza algoritması)

RSÜ   Rassal Sayı Üreteci

SĠL   Sertifika Ġptal Listesi

STX   Start Of Text Character

TLV   Tag Length Value

TSM   Trusted Service Manager-YN ÖKC TSM Merkezi

Katma değerli   Faaliyetlerinde Yenil Nesil ÖKC kullanan mükellefler (üye iĢyeri) adına ve bir
hizmet sistemleri   sözleĢmeye bağlı olmak koĢulu ile ÖKC TSM Merkezi ve ÖKC üreticisi firma üye
   iĢyerine yönelik katma değerli özel uygulamalar içeren sistemlerdir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
9

   GMP-3 SPESİFİKASYONLARI

Üye iĢyeri anlaĢması   5464 Sayılı Banka ve Kredi Kartları Kanunu ile 6493 Sayılı Ödeme ve Menkul Kıymet
yapan kuruluĢ   Mutabakat Sistemleri, Ödeme Hizmetleri ve Elektronik Para KuruluĢları Hakkındaki
   Kanundan yetki almıĢ kuruluĢları ve 382 Sıra No‟lu Vergi Usul Kanunu Genel
   Tebliği‟nde belirtilen kurallara göre faaliyet gösteren Özel Kart ve Yemek Çeki
   KuruluĢlarıdır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
10

   GMP-3 SPESİFİKASYONLARI

II- ĠKĠNCĠ BÖLÜM: GENEL BĠLGĠLER

2. GENEL
Bu doküman, teknik kılavuzlara uygun olarak geliĢtirilmiĢ YN ÖKC‟ler ile harici cihaz ve
yazılımlar arasındaki haberleĢme protokolünü tanımlar. Harici cihaz ve yazılımlar ile
yapılacak güvenli haberleĢmeyi tanımlayan bu protokole GMP-3 protokolü (YN ÖKC-Harici
Donanım ve Yazılım HaberleĢme Protokolü-GMP-3) adı verilmiĢtir.

2.1. Doküman Ġçeriği
Bu doküman temel olarak aĢağıdaki bölümlerden ve eklerden oluĢmaktadır. Bu bölümler:
      YN ÖKC - Harici Cihaz EĢleĢtirmesi,
      YN ÖKC - Harici EFT-POS Entegrasyonu,
      YN ÖKC - Harici Cihaz EĢleĢme Onayı Prensipleri,
      Self Servis, Masada Yemek Hizmeti Veren, Kapıya Teslim Yapan Restoran vb
   ĠĢyerlerinde ĠĢlem Adımları ile Özel Kartlar ve Yemek Çekleri ile Yapılan Ödemelerin
   ĠĢlem Adımları.
      Elektronik Para, Ödemeye Aracılık Hizmetleri, Belediye UlaĢım / Yardım Kartları ve
   ĠĢyerinde Sanal Pos Kullanılan Diğer Durumlara Ait ĠĢlem Adımları
Ģeklinde tanımlanmıĢtır.

Protokolde mesajların özelleĢtirilmesi ve geniĢletilebilmesi amacı ile TLV alt yapısı
kullanılmıĢtır. Her bölüm içinde uyulması gereken mesaj yapıları, tipleri ve kullanılacak
mesaj alanları tanımlanmıĢtır. Mesaj protokolünün özelleĢtirilebilmesi ve geniĢletilebilmesi
için protokol esnek bırakılmıĢ olup uyulması gereken kurallar ilgili bölümlerde ayrıca
anlatılmıĢtır.

2.2. Amaç
Bu doküman, YN ÖKC‟ye harici olarak bağlanacak cihazlar ile YN ÖKC arasındaki
iletiĢimde cihazların üzerinde koĢan uygulamaların sınırlarını, haberleĢme kurallarını ve
iletiĢim protokolünü (GMP-3) belirlemek amacıyla hazırlanmıĢtır. GMP-3 protokolü
hazırlanırken harici cihazda üretilen verinin doğru olduğu varsayılmıĢtır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
11

   GMP-3 SPESİFİKASYONLARI

GMP-3 protokolü, temel kural olarak YN ÖKC‟ler ile iletiĢim kurmak isteyen harici
cihazların gerçek bir mali bileĢen olduğunun doğrulanmasını ortaya koymaktadır.
Donanımların eĢleĢtirme iĢlemlerini yönetebilecek yetenekte olması gerekmektedir.

GMP-3 aynı zamanda, YN ÖKC ile doğrulanmıĢ harici bileĢen arasındaki iletiĢimin güvenli
(üçüncü taraflarca dinlenemez ve değiĢtirilemez) bir veri iletiĢimi olmasını sağlayacak
kuralları ve sınırları belirlemektedir.

Kablosuz ağlardan gelebilecek güvenlik açıklıkları nedeniyle, YN ÖKC ile harici cihazlar
arasında sadece kablolu iletiĢim yöntemlerinin kullanılması esası belirlenmiĢtir. Bu çerçevede
YN ÖKC‟ler ile harici cihazların wi-fi, bluetooth, RF vb. kablosuz iletiĢim yöntemleri ile
iletiĢimde bulunmaması gerekmektedir. Bir yeni nesil ÖKC aracılığı ile oluĢturulan satıĢ,
sipariĢ veya iĢlem bilgilerinin, ödeme iĢleminin baĢka bir yeni nesil ÖKC‟den sonlandırılması
ihtiyacı bulunduğunda, iĢlemi baĢlatan ve iĢlemi sonlandıran ÖKC‟ler arasındaki iletiĢim
bağlı bulundukları ÖKC TSM Merkezi aracılığı ile kablosuz olarak gerçekleĢtirilmesi
mümkün bulunduğu gibi, ÖKC‟lerin farklı ÖKC TSM merkezlerince yönetildiği durumda ise;
ÖKC ye GMP-3‟e göre kablo ile bağlı haici sistem ile diğer ÖKC TSM Merkezinin iletiĢim
kurarak, iĢlemi sonlandıracak ÖKC‟ye satıĢ, sipariĢ veya iĢlem bilgilerin kablosuz iletiĢim
yoluyla ait olduğu TSM Merkezi tarafından iletilmesi de mümkün bulunmaktadır.

Self servis, masada yemek hizmeti veren veya kapıya teslim yapan lokanta, restoran vb.
yemek hizmeti sunulan iĢyerlerinde kullanılan satıĢ otomasyon sistemlerinin YN ÖKC ile
olan bağlantı ve entegrasyon ve TSM Merkezleri ile olan iletiĢim esasları bu protokolün 6 ncı
bölümü altında özel olarak belirtilmiĢ olup, bu iĢyerlerinde ilgili bölüm ve Ek-1 de belirtilen
esaslar çerçevesinde, harici sistemlerin YN ÖKC ile TSM Merkezleri aracılığı ile de iletiĢim
gerçekleĢtirilmesi mümkün bulunmaktadır.

2.3. Kapsam
YN ÖKC‟ler ile ilgili mevzuat ve teknik düzenlemeler uyarınca, ödeme kaydedici cihaz
kullanımını gerektiren tüm mali iĢlemler YN ÖKC tarafından kayıt altına alınacak ve bu
iĢlemler YN ÖKC'de baĢlayıp YN ÖKC'de sonlanacaktır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
12

   GMP-3 SPESİFİKASYONLARI

Bu çerçevede perakende mal ve hizmet satıĢlarında aĢağıda bölümler halinde örnekleri de
belirtilen; tutar ve KDV üzerinde etkisi olan harici sistemler (satış işlemlerinin
gerçekleştirildiği harici donanım ve yazılımlar) ile yapılacak olan bağlantılar, ödeme ara
yüzleri (EFT-POS cihazları, akıllı pinpad cihazı, yemek kartı POS cihazları, fiziki varlığı
bulunmamakla birlikte satış uygulamaları üzerinden sanal pos yoluyla sağlanan ödeme
arayüzleri vb.) ile yapılacak olan bağlantıların bu protokolde belirtilen eĢleĢtirme, iĢlem
tutarı üzerinde etkisi olmayan harici cihazlar (akıllı olmayan; PinPad, terazi, barkod veya
karekod okuyucular, biyometrik cihazlar, raporlama amaçlı yazıcılar, fatura yazıcıları vb.
diğer çevre birimleri) ile yapılacak olan bağlantıların ise bu protokolde belirtilen
tanımlandırma kurallarına göre YN ÖKC‟ler ile entegre edilerek birlikte çalıĢtırılması
zorunludur.

Gerek ticari hayatın devamlılığı ve iĢlemlerin aksatılmadan yürütülmesinin sağlanması
gerekse yukarıda belirtilen entegrasyon zorunluluğunun yerine getirilmesi amacıyla; söz
konusu harici donanım, yazılım sistemleri ile ödeme arayüzlerini kullanacak mükellefler
tarafından entegrasyon talebinin ilgili YN ÖKC üreticisine veya yetkili servisine yazılı olarak
bildirilmesi gerekmektedir. Bu yazılı talebi alan YN ÖKC üreticisi; ilgili üye iĢyeri anlaĢması
yapan kuruluĢlardan ve harici donanım veya yazılım sistemlerinin bu protokolde belirtilen
kurallara göre eĢleĢtirme veya tanımlandırmasını gerçekleĢtirecek ilgili firmalardan;
uygulamalarının (yazılım ve donanım dahil) Teknik Kılavuz ve GMP dokümanlarında
belirtilen Ģekilde ÖKC ile uyumlu çalıĢabilir hale getirilmesini yazılı olarak talep eder. Bu
talep üzerine ilgili üye iĢ yeri anlaĢması yapan kuruluĢlar ve harici donanım veya yazılım
sistemlerinin bu protokolde belirtilen kurallara göre eĢleĢtirme veya tanımlandırmasını
gerçekleĢtirecek ilgili firmalar, uygulamalarını ÖKC ile uyumlu Ģekilde çalıĢabilir hale
getirmek zorundadır.

YN ÖKC‟lerin belirtilen harici sistemler (donanım veya yazılımlar) ile entegrasyonlarında,
ÖKC sahibi mükellef tarafından talep gelmesi halinde mükellefin çalıĢacağı üye iĢ yeri
anlaĢması yapan kuruluĢ veya katma değerli hizmet sağlayıcısı ile gerekli entegrasyona iliĢkin
teknik detayları sağlamak zorundadır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
13

   GMP-3 SPESİFİKASYONLARI

EFT-POS özelliği olan YN ÖKC‟lere ayrıca EFT-POS cihazları bağlanamayacaktır.

EFT-POS özelliği olmayan, Basit/bilgisayar bağlantılı YN ÖKC‟lere ise harici EFT-POS
cihazları (Akıllı Pindap dahil, banka, yemek kartı, ödeme kuruluşu, elektronik para kuruluşu,
belediye yardım kartı vb. kurumlara ait EFT-POS cihazları) bu doküman ve 483 sıra No.lu
VUK Genel Tebliğinin 8 inci maddesinde belirtilen kurrallar çerçevesinde bağlanabilecektir.

Bu Ģekilde bağlantısı yapılan EFT-POS veya Akıllı PinPad cihazları üzerinde, banka, yemek
kartı, ödeme kuruluĢu, elektronik para kuruluĢu, belediye yardım kartı vb. kurumlara ait
uygulama yazılımların birlikte (ortak bir donanım yapısı altında) çalıĢtırılması da mümkün
olup, bu durumda bağlantısı yapılacak EFT-POS cihazlarının söz konusu kurum veya
kuruluĢların uygulamalarını birlikte çalıĢtırabilecek nitelik ve kapasiteye haiz bulunması
zorunludur. Bu Ģekilde bağlantısı yapılan EFT-POS cihazları üzerinde birden çok kuruluĢa ait
uygulamanın birlikte çalıĢabilir olması için GMP-3 çerçevesinde ÖKC ile iletiĢimi yöneten ve
ilgili kuruluĢa ait uygulamayı tetikleyen bir “Uygulama Yöneticisi” uygulaması olmalıdır.
Böylece GMP-3 çerçevesinde yapılan iletiĢim, cihaz üzerine eklenecek diğer uygulamalar
nedeni ile etkilenmeyecek ve iletiĢimin sağlıklı yürümesi sağlanabilecektir.   Basit /
Bilgisayar bağlantılı YN ÖKC‟lere bağlanacak EFT-POS cihazlarının üye iĢ yeri anlaĢması
yapılan kurum veya kuruluĢlardan üye iĢyeri anlaĢması çerçevesinde, mülkiyeti üye iĢyeri
anlaĢması yapan kuruluĢa ait olacak Ģekilde, temin edilmesi mümkün bulunduğu gibi söz
konusu cihazın mükellef tarafından mülkiyeti kendi adına olacak Ģekilde ÖKC firmasından
ve/veya herhangi bir EFT-POS cihazı üreticisinden temin edilmesi   de mümkün
bulunmaktadır.

EFT-POS özelliği olmayan Basit / Bilgisayar Bağlantılı YN ÖKC‟ler ile harici EFT-POS,
Akıllı PinPad ve diğer POS cihazları arasındaki eĢleĢtirme iĢlemleri, ÖKC üreticilerinin
yetki ve sorumluluğunda bu protokolde belirlenen ilke ve esaslara göre yerine getirilmesi
mümkün bulunmaktadır. Tübitak tarafından ilk onay testleri sürecinde; Basit/ Bilgisayar
Bağlantılı YN ÖKC‟ler ile bir adet harici EFT-POS cihazının teste tabi tutularak, Basit
Billgisar bağlantılı YN ÖKC‟nin; eĢleĢtirme iĢlemlerini yapma kabiliyetinin bulunup
bulunmadığının   test edilmesi yeterli olup, bu testler sonrasında kabiliyeti bulunduğu

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
14

   GMP-3 SPESİFİKASYONLARI

değerlendirilen Basit Bilgisayar Bağlantılı YN ÖKC‟ye diğer harici EFT-POS cihazlarının
ÖKC üreticilerinin yetki ve sorumluluğunda (Tübitak testlerine tekrar tabi tutulma
zorunluluğu olmaksızın) eĢleĢtirilerek kulanılmasının sağlanması yeterlidir.

EFT-POS özellikli YN ÖKC‟ler ve   EFT-POS / Akıllı PinPad ile eĢleĢtirilerek çalıĢan
Basit/Bilgisayar Bağlantılı YN ÖKC‟lerde, Perakende SatıĢ FiĢi ile MüĢteri banka slibi
mükerrer sahaları kaldırılmıĢ olup, MF logosu sonda ve bütünleĢik olacak Ģekilde   YN
ÖKC‟den birleĢtirilmiĢ belge olarak basılacaktır.

Tüm YN ÖKC‟lerden, satıĢ bilgilerine iliĢkin GĠB tarafından belirlenen fiĢ veya mali rapor
bilgileri ÖKC TSM Merkezi üzerinden GMP kurallarına göre GĠB BS‟ye aktarılacaktır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
15

   GMP-3 SPESİFİKASYONLARI

YN ÖKC‟lerin harici sistemler (donanım, yazılım veya ödeme vb. arayüzler) ile ilgili genel
topolojisi ġekil -1‟de gösterildiği gibi olacaktır.

Şekil 1 YN ÖKC – Harici Sistem Genel Topolojisi

2.4. Grupları İtibariyle Harici Bağlantılar

YN ÖKC'lere yapılacak harici bağlantılar amaçlarına göre 3 gruba ayrılmaktadır:

1. Tutar ve KDV üzerinde etkisi olan harici sistemler ile yapılacak olan bağlantılar: Bu
   tip bağlantılarda, harici sistemden gelen veriler, YN ÖKC‟de oluĢturulacak iĢlem tutarı ve
   KDV hesabını doğrudan belirleyen ve etkileyen veriler olduğu için, YN ÖKC‟ye iletilen

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
16

   GMP-3 SPESİFİKASYONLARI

   tutarın ve KDV bilgisinin değiĢtirilememesi ve kaynağının doğru bir Ģekilde tespit
   edilebilir olması gerekmektedir.

   Bu çerçevede; bu tutar ve KDV üzerinde etkisi olan harici sistemlerin GMP-3 protokolüne
   göre YN ÖKC ile eĢleĢme ve haberleĢme zorunluluğu bulunmaktadır. Bu bağlantı türüne
   örnek olarak marketlerde, lokanta ve restoranlarda, vb. iĢyerlerinde kullanılan satıĢ
   otomasyon sistemlerine ait donanım ve yazılımlar (satıĢ uygulama yazılımları)
   gösterilebilir.

   Self servis, masada yemek hizmeti veren veya kapıya teslim yapan lokanta, restoran vb.
   yemek hizmeti sunulan iĢyerlerinde kullanılan satıĢ otomasyon sistemlerinin YN ÖKC ile
   olan bağlantı ve entegrasyon esasları bu protokolün 6 ncı bölümü altında özel olarak
   ayrıca belirtilmiĢ olup, bu iĢyerlerinde, ilgili bölümde belirtilen esaslar çerçevesinde
   bağlantı ve entegrasyonların YN ÖKC ile yapılması gerekmektedir.

2. Ödeme ara yüzleri ile yapılacak olan bağlantılar: Bu bağlantılarda tutar bilgisi YN
   ÖKC‟den ödeme alan cihaza (Örneğin Harici EFT-POS veya Akıllı PinPad veya Yemek
   Kartı POS Cihazına) gönderilecek ve bu cihazlardan YN ÖKC‟ye gönderilen iĢlem tutarı
   bilgisi doğrulanacak ve yapılan doğrulamaya göre YN ÖKC‟den mali değeri olan YN
   ÖKC fiĢi üretilecektir. YN ÖKC‟den gerçekleĢtirilen fakat bilgi fiĢi düzenlenmesi gereken
   hallerde ise teknik kılavuzlara uygun bilgi fiĢi üretilecektir. Bundan dolayı YN ÖKC‟ye
   bu arayüzlerden iletilen tutarın ve KDV bilgisinin değiĢtirilememesi ve kaynağının doğru
   bir Ģekilde tespit edilebilir olması gerekmektedir.

   Bu çerçevede; bu ödeme arayüzlerinin GMP-3 protokolüne göre YN ÖKC ile eĢleĢme ve
   haberleĢme zorunluluğu bulunmaktadır. Bu ödeme arayüzlerine örnek olarak; Harici EFT-
   POS cihazları,   Akıllı PinPad cihazları ile Yemek Kartı Cihazlarına yapılacak olan
   bağlantılar gösterilebilir. Harici EFT-POS veya Akıllı PinPad cihazlarına yapılacak olan
   bağlantılar ile ilgili temel kurallar Teknik Kılavuzların “Harici EFT-POS/PinPad Uyumu”
   baĢlıklı 16 ncı maddesinde belirtilmiĢtir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
17

   GMP-3 SPESİFİKASYONLARI

   Ödeme arayüzleri (EFT POS cihazları dahil), mal ve hizmet satıĢı gerçekleĢtiren
   mükelleflerce tahsilat yapılmak amacıyla kullanılan bir tahsilat aracıdır. Söz
   konusu tahsilat aracının her bir vergi mükellefi için ayrı ayrı ve kendi adlarına tahsis
   edilmiĢ olması “ satış ile tahsilatın uyumluluğu ilkesi” bakımından zorunludur. Bir baĢka
   ifade ile her bir vergi mükellefi için tahsis edilen tahsilat arayüzleri, mükelleflerin kendi
   adlarına tahsis edilmiĢ olmalı ve bu tahsilat arayüzlerine ait cihazlar (EFT-POS cihazları)
   üzerlerinde çalıĢan banka vb. POS yazılımlarının da mükelleflerin kendi adlarına bir
   banka, ödeme kuruluĢu veya elektronik para kuruluĢu ile yapılan üye iĢ yeri anlaĢmaları
   çerçevesinde temin edilen banka vb. POS yazılımları olması gerekmektedir.

   Örneğin (X) mükellefine (A) bankası tarafından verilen EFT-POS cihazının ve bu cihaz
   üzerinde bulunan banka (vb.) POS yazılımlarının yine (X) mükellefine tahsis edilmiĢ
   cihaz ve POS yazılımı olması zorunlu olup, söz konusu EFT-POS cihazının ve/veya bu
   cihaz üzerindeki banka vb. POS yazılımlarının baĢka bir mükellefiyete haiz gerçek veya
   tüzel kiĢi (Y)‟ye ait olması mümkün bulunmamaktadır.

   Bu çerçevede (X) gerçek veya tüzel kiĢi mükellefi tarafından gerçekleĢtirilen satıĢ
   bedelinin tahsilinde kullanılan ve YN ÖKC ile bu protokolde belirtilen esaslara göre
   eĢleĢtirme iĢlemi yapılması gereken EFT-POS cihazlarına ait SLĠP bilgisinin; YN
   ÖKC‟den (X) mükellefine ait SLĠP bilgisi olarak oluĢması gerekmektedir. Aksi takdirde;
   (X) tarafından yapılan bir satıĢa ait   bedelin (Y)‟ye ait bir Banka SLĠBĠ ile
   belgelendirilmesine yol açacaktır ki, bu durum yukarıda da ifade edildiği üzere “ satış ile
   tahsilatın uyumluluğu ilkesi ” ne aykırı bir durum oluĢturmakta olup, gerçekte (X)
   tarafından yapılan bir mal ve hizmet satışına ait bedel, mal veya hizmetin (Y) tarafından
   satışın gerçekleştirilmemiş olmakla birlikte (Y) tarafından satış yapılmış gibi (Y)’nin
   hesabına tahsilat yapılmasına yol açmaktadır.

   Ticari iliĢkiler ve cari hesap iliĢkileri gereğince (X) tarafından gerçekleĢtirilen mal ve
   hizmet satıĢlarına ait bedelin (X) mükellefine ait hesaptan (Y) mükellefine ait
   hesaba aktarılması talebinin bulunması halinde; söz konusu hesaplar arası transfer iĢlemi,
   üye iĢ yeri anlaĢması yapılan banka vb kuruluĢlara (X) mükellefinin vereceği temlik

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
18

   GMP-3 SPESİFİKASYONLARI

   talimatları   (otomatik   temlik   talimatı   verilmesi   de   söz   konusu
   olabilir) ile gerçekleĢtirilmesi mümkün bulunmakla birlikte; (X) mükellefine ait banka
   pos yazılımının EFT-POS cihazı üzerine kurulması sürecinde ilgili   (X ve Y)
   mükelleflerinin mutabakatı, onayı ile üye iĢ yeri anlaĢması yaptıkları banka vb.
   kuruluĢların yapacakları talepleri çerçevesinde (Y) mükellefine ait banka hesabının da (X)
   mükellefine ait birincil hesaba ilave olarak “ikincil bir hesap olarak” tanımlatılmasının
   mümkün bulunmaktadır. Bu çerçvede; GĠB, sektör, iĢ kolu, faaliyet alanı, sektörün genel
   tahsilat yöntemi vb. diğer özellikleri göz önünde bulundurmak suretiyle, bayilik Ģeklinde
   faaliyette bulunan mükelleflere ait EFT-POS özellikli YN ÖKC‟lere ve/veya
   Basit/Bilgisayar Bağlantılı YN ÖKC‟lere haricen bağlanacak harici EFT-POS cihazları
   üzerine, bayisi olunan ana firmanın banka hesabının da tanımlanabilmesine ve bu
   suretle yapılan tahsilat tutarlarının bayi hesabı yerine bayisi olunan ana firmanın
   banka hesabına doğrudan aktarılabilmesine iliĢkin izin verebilir.

3. ĠĢlem tutarı üzerinde etkisi olmayan harici cihazlar ile yapılacak olan bağlantılar:
   Bu bağlantılarda kullanılan harici cihazların (Örneğin akıllı olmayan; harici ÖKC
   yazıcıları, PinPad, terazi, barkod veya karekod okuyucular, biyometrik cihazlar, raporlama
   amaçlı yazıcılar, fatura yazıcıları, vb. diğer çevre birimleri), YN ÖKC‟de oluĢan mali veri
   üzerinde etkisi bulunmamaktadır.

   Bu tip bağlantılar güvenlik gerektirmediği için, bu protokole göre eĢleĢtirme ve
   haberleĢme zorunluluğu bulunmamaktadır. Ancak bu tür cihazların ÖKC üreticisi
   firmalar tarafından YN ÖKC ile Bölüm 5.2. de belirtilen “Tablo 3: Örnek Harici Cihaz
   Tanımlama Tablosu” esaslarına göre tanımlanması gerekmektedir.

   YN ÖKC Teknik Kılavuzlarının “27.ÖKC Yazıcısı” baĢlıklı maddesinde   belirtilen
   HARĠCĠ YAZICI‟ya gerçekleĢtirilecek bağlantılar, münhasıran YN ÖKC üzerinden ve
   kablolu olarak gerçekleĢtirilmesi gerekmektedir. Söz konusu harici ÖKC yazıcılarına,
   ÖKC üzerinden gerçekleĢtirilmeyen diğer bağlantılara izin verilmemektedir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
19

   GMP-3 SPESİFİKASYONLARI

2.5.   Uyumluluk
Yeni nesil ödeme kaydedici cihaz kullanacak mükelleflerin, SATIġ ve TAHSĠLAT iĢlemleri
sırasında kullanmakta oldukları satıĢ uygulama yazılımı sistemlerini (örneğin: market,
restoran, lokanta, giyim mağazası, eczane, hastane vb. hizmetlerde kullanılan mal ve hizmet
satışı için kullanılan yazılım programlarına ait sistemler) ve tahsilat ara yüzlerine iliĢkin
donanım veya yazılımlarını (banka, ödeme kuruluşu, elektronik para kuruluşu, yemek kartı
kuruluşları vb. kuruluşlara ait EFT POS cihazları, işyerinde kullanılan sanal POS
yazılımlarını) 483 Sıra No.lu Vergi Usul Kanunu Genel Tebliğ açıklamalarını da dikkate
alarak bu dokümana uyumlu hale getirmek ve bu dokümana göre YN ÖKC ile bağlantılı
olarak kullanmak mecburiyetleri bulunmaktadır.

2.6. Fiziksel ĠletiĢim Katmanı
Sistemler arası haberleĢme ara yüzü olarak Ethernet, RS232 veya USB kullanılacaktır. USB
iletiĢimi için USB-RS232 bağlantısı kullanılacaktır. USB cihazlar seri port üzerinden iletiĢim
kuracaktır.
Datanın RS232 ve USB fiziksel katmanlarından iletilebilmesi için fiziksel iletiĢim protokolü
ile desteklenmesi gereklidir. Bu fiziksel iletiĢim protokolü, tanımlanmıĢ GMP-3 paket yapısı
hiç bozulmadan, GMP-3 paketinin önüne paket baĢlangıcını ifade eden 1(bir) byte‟lık STX,
sonuna ise paket bitiĢini ifade eden 1(bir) byte‟lık ETX konulmasıyla tatbik edilecektir. Paket,
alıcı tarafından kontrol edildikten sonra göndericiye geri besleme yapılması zorunludur. Paket
tam ve doğru olarak alınırsa Onay Mesajı ACK, bir hata tespit edilir ise Red Mesajı NAK ile
cevap verilir.

Fiziksel ĠletiĢim Ġstek Bloğu   Alan Adı
02   STX (Binary)
   GMP-3 Data Blok   Data
03   ETX (Binary)

Fiziksel ĠletiĢim Cevap (ONAY)   Alan Adı
06   ACK (Binary)

Fiziksel ĠletiĢim Cevap (RED)   Alan Adı
15   NAK (Binary)

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
20

   GMP-3 SPESİFİKASYONLARI

Ġstek bloğu gönderildikten sonra aĢağıdaki değerlere göre cevap blokları beklenir.
Bekleme Zaman AĢımı: 3000 ms
Deneme Sayısı: 3

2.7. MesajlaĢma Alt Yapısı
USB ve R232 iletiĢimi için;
      Her paket STX kontrol belirteci ile baĢlayacaktır.
      Her paket ETX kontrol belirteci ile sonlanacaktır.

Ethernet iletiĢimi için;
      GMP-3 verisini iletmek için USB ve RS232 katmanında kullanılan STX, ETX
   bilgisi kullanılmayacaktır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
21

   GMP-3 SPESİFİKASYONLARI

2.8. TLV (Tag - Length - Value)
      Tüm iĢlemler, TLV protokolü baz alınarak oluĢturulmuĢ özel bir yapı kullanılarak
   yapılmaktadır. Temel kural olarak her alanın baĢında içeriğin ne olduğuna iliĢkin bir
   tanımlama alanı (etiket/Tag), arkasından bir uzunluk bilgisi (length) ve son olarak
   verinin kendisi (value) yazılarak oluĢturulmuĢtur.
      GMP-3 protokolünde tüm mesaj tipleri 3 byte'lık, tüm alan grupları 2 byte'lık ve tüm
   alanlar 3 byte'lık etiket ile ifade edilmiĢtir.
      Uzunluk bilgisi kendisinden sonra gelen verinin uzunluğu olarak verilecektir.
      Uzunluk bilgisinin kodlanmasında TLV formatındaki kurallar geçerli olacaktır.
Uzunluk bilgisi Ģu Ģekilde tanımlanacaktır.

   Uzunluk   Örnek
   0..127   00.7F
   128..255   81   80..FF
   256..65535   82   01..FF   00..FF

2.9. Padding ĠĢlemleri
Protokol içerisinde padding iĢlemleri PKCS#7 formatında yapılmalıdır. Padding iĢlemi
verinin soluna (padding || mesaj) yapılacaktır.
Veri 32 byte‟ın katı olsun ya da olmasın her iki durumda da padleme iĢlemi yapılmaktadır.
   Veri padlaması yapılırken veri 32 byte‟ın katı değilse padleme ve Ģifre çözme esnasında
   pad‟in kaldırılması aĢağıdaki gibi yapılmaktadır.

Verinin 25 byte olduğunu varsayalım. Bu durumda verinin soluna 7 adet 07 değeri eklenir.
ġifre çözülürken verinin ilk byte‟ı alınır. Buradaki sayı değeri kadar byte mesajdan silinir.
Veri: 0515 XXXX XXXX XXXX XXXX XXXX XXXX XXXX XXXX XXXX XXXX
0A3C 1B
Padlenecek Byte Miktarı: 32-25=7
Padleme Byte Değeri: 07 (Padlenecek Byte uzunluğudur)
PadlenmiĢ Veri: 0707 0707 0707 0705 15XX XXXX XXXX XXXX XXXX XXXX XXXX
XXXX XXXX XXXX XX0A 3C1B

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
22

   GMP-3 SPESİFİKASYONLARI

Padding silinirken, okunan ilk byte değeri 07 olacağından bu mesajdan ilk 7 byte silinir ve
ham veri elde edilir.

   Veri padlaması yapılırken veri 32 byte‟ın katı ise padleme ve Ģifre çözme esnasında pad‟in
   kaldırılması aĢağıdaki gibi yapılmaktadır.
   Verinin solunda 32 adet 20 değeri yazılır. 20 değeri 32‟nin hex karĢılığıdır. Mesaj
   açılırken yukarıda olduğu gibi verinin ilk byte‟ı okunur. Bu değer 32 olacağından
   verinin ilk 32 byte‟lık kısmı yani pad‟i silinerek ham veri elde edilir.

2.10. Mesaj Açıklamaları
Her mesaj tipi için aĢağıda örnek paketler oluĢturulmuĢtur. Bu paketlerde
XX   16 lık düzende (Hex) sayı ifade etmektedir.
$   Alfanumerik karakterleri ifade etmektedir.
##   BCD sayısal değerleri ifade etmektedir.

2.11.   Mesaj Alanları
Bu protokolde mesaj alanları, önceden tanımlanmıĢ alanlar ve eklenebilir alanlar olarak ikiye
ayrılmıĢ durumdadır. Farklı donanımsal ve yazılımsal ihtiyaçlar için farklı alan gereksinimleri
oluĢabileceği için protokol geniĢletilebilir bir yapıda oluĢturulmuĢtur. Güvenlik alt yapısı ve
protokolün temelleri değiĢtirilmediği sürece protokole yeni mesaj tipleri ve yeni mesaj
alanları eklenebilir.

Metin alanlarında Türkçe harf bulunması durumunda ISO8859-9 formatı kullanılacaktır.
Protokolde mesajlar içinde gönderilecek olan alanlar içeriklerine göre gruplandırılmıĢtır.

Veri grupları YN ÖKC-harici cihaz bağlantısında tanım olarak gönderilmemektedir. Ancak
kolay anlaĢılmanın ve GMP dokümanlarına uyumun sağlanması için tanımlanmaktadır.

2.11.1. ĠĢlem Grubu
   ĠĢlem grubu, mesajın tekilliğini sağlayan ve tüm mesajlarda ortak kullanılan bilgilerin
   tutulduğu alanları içerir.
   ĠĢlem grubu için kullanılan Tag "DF02" dir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
23

   GMP-3 SPESİFİKASYONLARI

 Alan Adı   Tag   Tip   Uzunluk   Açıklama
   (Byte)
 Terminal Seri No   DF8204   ASCII   12   Fiscal No.
   Terminal seri numarası maksimum 12
   karakter uzunluğunda olacaktır.
 ĠĢlem Sıra Numarası   DF8208   BCD   3   000001 den baĢlamak üzere, her mesaj için 1
   arttırmak sureti ile tekilliği sağlanan iĢlem
   sıra numarasıdır. 999999 değerinden sonra
   tekrar 000001 değerine dönülecektir.
   ĠĢlem sıra numarası Harici Cihaz/PC ve YN
   ÖKC tarafından aynı Ģekilde tutulacaktır. YN
   ÖKC‟ler birden fazla cihaz için ayrı ayrı kayıt
   tutacak ve sadece finansal mesajlar için
   kullanılacaktır. Finansal olmayan mesajlar
   için ayrı bir sıra numarası kullanılmalıdır.
   EĢleĢen cihazlarda kayıtlı iĢlem sıra
   numarasından küçük değerlere sahip paketler
   kabul edilmeyecektir.
 ĠĢlem Tarihi   DF8209   BCD   3   YYAAGG Ģeklinde girilecektir.
 ĠĢlem Saati   DF820A   BCD   3   SSDDss Ģeklinde girilecektir.

2.11.2. EĢleĢme Veri Grubu
      EĢleĢme veri grubu, harici donanım ve yazılımlar ile haberleĢmede eĢleĢtirme amacı
   ile kullanılabilecek alanları içerir.
   EĢleĢme veri grubu için kullanılan Tag "DF6F" dır.
Alan Adı   Tag   Tipi   Uzunluğu   Açıklama
   (Byte)
YN ÖKC sertifikası   DFEF01   Binary   XX   YN ÖKC sertifikası (PÖKC)
Anahtar Ġptal Sayacı   DFEF02   BCD   2   Anahtar yenilemenin yapılacağı zamanı
   ölçen sayaç değeridir. YN ÖKC tarafından
   belirlenecektir. Gün cinsinden verilecektir
   ve maksimum 700 olacaktır. Sayaç
   sıfırlandığında anahtar değiĢimi iĢlemi YN
   ÖKC tarafından tetiklenecektir.
Cryptogram A   DFEF03   Binary   256   Modüler aritmetik iĢlem sonucu, A=
   gamod(p)
Cryptogram B   DFEF03   Binary   256   Modüler aritmetik iĢlem sonucu,
   B=gbmod(p)
STATUS   DFEF04   Binary   1   Harici Cihaz/PC/YN ÖKC Durum Bilgisi
   BĠT0: EġLEġME TAMAMLANMIġ
   BĠT1: EġLEġME ZAMAN AġIMINA
   UĞRAMIġ (Daha önce eĢleĢme yapılmıĢ
   fakat Ģu anda kullanımına izin verilmiyor)
   BĠT2: MALĠLEġMĠġ CĠHAZ
   BĠT3: MALĠ MOD ve KULLANICI

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
24

   GMP-3 SPESİFİKASYONLARI

   MODU(1) / SERVĠS MODU(0)
   BĠT4: CĠHAZ PARAMETRESĠ YÜKLÜ
   -   -
Hata Cevap Kodu   DFEF06   ASCII   2   Hata Cevap Kodu
   00 : ĠĢlem baĢarılı
   10 : Mesaj bütünlüğü doğrulama hatası
   11 : Geçersiz mesaj
   12 : Mesaj uzunluğu doğrulama hatası
   13 : LRC doğrulama hatası
   20 : Bilinmeyen Terminal Seri
   Numarası
   30 : Bilinmeyen Tag
   31 : Tag uzunluğu hatası
   32 : Tag verisi okuma hatası
   90 : Geçersiz iĢlem

Üretici Özel Alan   DFEF07   BCD   XX   Harici Cihaz Üreticisi için ayrılmıĢ özel
   alan
Harici Cihaz Index   DFEF09   BCD   1   YN ÖKC‟ye bağlanmıĢ harici cihaz.
YN ÖKC imza verisi   DFEF0A   Binary   256   A değerinin SÖKC gizli anahtarı kullanılarak
(SÖKC[A])   oluĢturulmuĢ imzası

Sürücü Versiyon Bilgisi   DFEF0B   ASCII   XX   Ġlgili sürücünün versiyon bilgisini gösterir -
   Compile tarihi
DH Prime (p)   DFEF0C   Binary   256   Açık anahtar
DH Generator (g)   DFEF0D   Binary   1   A ve B hesabında kullanılır.
Anahtar kontrol verisi   DFEF0E   Binary   32   Key check value
   AES (KENC, FF..FF)
   ġifreleme verisi olarak 32 adet FF değeri
   kullanılmalıdır.

HMAC Doğrulama Verisi   DFEF0F   Binary   32   HMAC_SHA256(Khmac, DF6E)
   HMAC değeri bankacılık grubunun
   verisinden hesaplanacaktır. Bankacılık
   grubunun tag ve uzunluk (DF6EXX) değeri
   eklenmeyecektir.
   Bankacılık grubu içermeyen mesajlarda
   HMAC doğrulama verisi olmayacaktır.

2.11.3. GĠB Harici Veri Grubu
      GĠB harici veri grubu, harici donanım ve yazılımlar ile haberleĢmede kullanılabilecek
   alanları içerir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
25

   GMP-3 SPESİFİKASYONLARI

      GĠB harici veri grubu için kullanılan Tag "DF41" dır. Mesaj tipine göre kapsadığı alt
   alanlar farklılıklar içerebilir.
   Uzunluk
   Alan Adı   Tag   Tip   Açıklama
   (Byte)
   Vendor Name   DFC107   ASCII   20   Harici donanım üretici adı
 External
 Device

   Model   DFC108   ASCII   20   Harici donanım üretici modeli
   Serial Number   DFC109   ASCII   16   Harici donanım seri numarası
   Vendor Name   DFC10A   ASCII   20   ÖKC üreticisi firma adı
   ECR

   Model   DFC10B   ASCII   20   YN ÖKC modeli
   Serial Number   DFC10C   ASCII   16   YN ÖKC seri numarası
 Ġstek Mesajı Harici   DFC10D   HEX   16   128 bitlik Rassal Sayı Üretici çıktısı
 Cihaz Rastsal Sayısı
 Cevap Mesajı YN ÖKC   DFC10E   HEX   16   128 bitlik Rassal Sayı Üretici çıktısı
 Rastsal Sayısı

2.11.4. Bankacılık Veri Grubu
      Bankacılık veri grubu, fianansal mesajlar için kullanılabilecek alanları içerir.
   Bankacılık veri grubu için kullanılan Tag "DF6E" dır.
   Uzunluk
   Alan Adı   Tag   Tip   Açıklama
   (Byte)
 Kasiyer Adı   DFEE01   ASCII   20
 ĠĢlem Tipi   DFEE02   1   0x01: SatıĢ
   0x02: Taksitli SatıĢ
   0xA1: Uzaktan yükleme baĢlat
   0xA2: Parametre yükle
   0xA3: Ġlk kurulum parametrelerini al
   0xA4: Ġlk kurulum bilgilerini yükle
   0xA5: Hafıza sil
   0xA6: Batch sil
   0xA7: Uygulama Durumunun sorgulanması

 ĠĢlem Alt Tipi   DFEE03   1   RFU
 Uygulama Listesi   DFEE04   Byte   7   Max 16 uygulama bilgisi TLV formatında ve veri
   bölümü tekrarlanarak gönderilir.
 (Maksimum 16   Bkm ID: 2
 Uygulama)   Priority: 1
   App status: 4

   Bkm Id: 2 byte bcd

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
26

   GMP-3 SPESİFİKASYONLARI

   Priority:0-255 aralığında bir değer alabilir. ÖKC
   cihaz priority değerine göre EFT-POS üzerindeki
   uygulamaları seçer. Priority değeri yüksek olanın
   yüksek önceliği vardır. 0,255 değerleri EFT-POS da
   varsayılan önceliğe göre iĢlem yaptırmak için
   atanır.
   App status: EFT-POS uygulama durumunu veya
   EFT-POS‟ta oluĢan bir hatayı tanımlamak için
   kullanılan 4 byte lık bayrakların oluĢturduğu
   veridir.
 Seçilen Uygulama Adı   DFEE05   ASCII   20   ASCII
 Acquirer ID   DFEE06   BCD   2   BKM ID – EFT KODU
 Issuer ID   DFEE07   BCD   2
 Merchant ID   DFEE08   BCD   15
 Terminal ID   DFEE09   BCD   8
 Batch No   DFEE0A   BCD   3
 Stan   DFEE0B   BCD   3
 Kur Kodu   DFEE0C   BCD   2
 Kur Kodu Ondalık Yeri   DFEE0D   BCD   1
 Toplam Tutar   DFEE0E   BCD   6
 Kart Tipi   DFEE0F   BYTE   1
 Kart No   DFEE10   ASCII   19
 ĠĢlem Tarihi   DFEE11   BCD   3
 ĠĢlem Saati   DFEE12   BCD   3
 Taksit Sayısı   DFEE13   BYTE   1
 Kullanılabilir Puan   DFEE14   BCD   6
 Kazanılan Puan   DFEE15   BCD   6
 Harcanan Puan   DFEE16   BCD   6
 Puan Mesaji   DFEE17   ASCII   15
 Kullanılan indirim tutarı   DFEE18   BCD   6
 Ġndirim Mesajı   DFEE19   ASCII   15
 Otorizasyon Kodu   DFEE1D   ASCII   6
 Slip Tipi   DFEE1E   Byte   1   0x01 Kart sahibi nüshası
   0x02 ĠĢyeri nüshası
   0x03 Günsonu raporu
   0x04 Günsonu ayrıntı raporu
   0x20 - 0xFF Banka özel raporları
 Son Slip Bloğu   DFEE1F   Byte   1   'Y' or 'N'
 Slip Blok No   DFEE20   Byte   1
 Slip Bloğu   DFEE21   512   Slip blokları aĢağıdaki formata göre yapılır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
27

   GMP-3 SPESİFİKASYONLARI

   Her satır 0x36 Tag‟i ile belirlenir.
   Tag || Format || Uzunluk || data
   Ör: 0x36 || 0x0000 || 24   || .....
   Byte   MEDIUM: 0x0000
   LARGE: 0x0001
   SMALL: 0x0002
   BOLD : 0x0008
   CENTER: 0x0010
   RIGHT: 0x0020
   INVERTED:0x0040
   GRAPHIC: 0x0080
   BARCODE: 0x0200

   Slip veri uzunluğu 0-255 (HEX)

   Basılacak slip verisi.
   NOT: Format GRAPHIC olarak verilmiĢse Slip
   verisi içinde aĢağıdaki yapı kullanılır;
   ilk 2 byte BKM id
   sonraki 1 byte Banka logo id
   Temassız logoso için 0x000001 kullanılır.
 ECR Options   DFEE22   BYTE   8   64-Bit Bit Anlamlı Seçenek Bayrakları
   0x0000000000000001: Slipler kasada basılacak
   0x0000000000000002: POS Hashed PAN
   göndersin.
   0x0000000000000004: Puan bilgileri YN ÖKC den
   alınacak.
   0x0000000000000008: Kart çıkartıldı mesajı
   gönderilsin.
   0x0000000000000010: Uygulama akıĢ bilgileri
   gönderilsin.
   0x0000000000000020: Ġlk kopya slip baslığı
   yazdırılmasın
   0xFFFFFFFF00000000: Yüksek anlamlı 32 bit
   tedarikçi firmaya özeldir.
 Günsonu Timeout Süresi   DFEE23   BCD   2   Günsonu Timeout Süresi [Saniye]
 ĠĢlem Sonuç Bayrakları   DFEE24   BYTE   2   0x0001: Tutar ECR‟dan geldi
   0x0008: Ġmzalı ĠĢlem
   0x0010: PIN‟li ĠĢlem
   0x0020: ĠĢlem Ġptal EdilmiĢ
   0x0040: ĠĢlem Onaylandı
   0x0080: ĠĢlem Offline Tamamlandı
   0x0400: ĠĢlem Fallback (MSD) yapıldı
   0x2000: Kart hala çip okuyucuda

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
28

   GMP-3 SPESİFİKASYONLARI

   0x4000: Uluslararası (Yabancı) Kart
   0x8000: Debit Kart
 Uygulama Durum Bilgisi   DFEE25   BYTE   4   0x0001: Kurulum Gerekli
   0x0002: Parametre yükleme gerekli
   0x0004: Günsonu gerekli
   0x0008: Terminal KapatılmıĢ
   0x0020: Günsonu tamamlanmamıĢ
   0x0040: Anahtar DeğiĢimi Gerekli
   0x1000: ĠĢlem için yeterli yer yok
   0x2000: ĠĢlem Maks. Sayıya ulaĢıldı
   0x8000: OS Konfigürasyonu hatalı
 Sunucu Cevap Kodu   DFEE26   BCD   0-4
 EMV Cevap Kodu   DFEE27   BCD   2
 ĠĢlem Sonuç Mesajı   DFEE28   ASCII   40
 Dahili Hata Kodu   DFEE29   BCD   2
 Dahili Hata Tanımı   DFEE2A   ASCII   1 - 60
 ĠĢlem EĢsiz Numara   DFEE2B   ASCII[1]   1: „V‟ (iptal) veya „S‟ (satis)
 Listesi   BCD[2]   2: BKMID (bcd)
   ASCII[8]   8:TERMID (ascii)
   BCD[3]
   3:BATCH (bcd)
   BCD[3]
   3:STAN (bcd)

   n adet (Max 24)gönderilebilir
 Ġlk Kurulum Parametre   DFEE2C
 Bloğu
 Referans Numarası   DFEE30   ASCII   12
 (RRN)
 Orijinal ĠĢlem Tarih ve   DFEE31   BCD   6
 Saati
 Orijinal ĠĢlem Tipi   DFEE32   BYTE   1
 ĠĢlem Referans Numarası   DFEE33   ASCII   10 - 16   Sadece Akbank Uygulaması içindir.
 HaberleĢme Komut Tipi   DFEE34   BYTE   1   0x01: Bağlan
   0x02: Bağlantıyı kes
   0x03: Veri Gönder
   0x04: Veri Al
   0x05: Bağlantı Durumu Sorgula
 HaberleĢme Durum   DFEE35   BYTE   2   0x0000: BaĢarılı
 Kodu   0x0001: Network bulunamadı
   0x0002: Zaman aĢımı
   0x0003: Aktif bağlantı yok
   0x0004: Zaten bağlı

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
29

   GMP-3 SPESİFİKASYONLARI

 Gönderilen Banka Verisi   DFEE36   BYTE   1-512
 Alınan Banka Verisi   DFEE37   BYTE   1-512
 HaberleĢme Tipi   DFEE38   BYTE   1   0x01: Ethernet
   0x02: GPRS
   0x03: DialUp
   0x04: GSM
 HaberleĢme Len Format   DFEE39   BYTE   1   0x01: NONE
   0x02: HEX HILO
   0x03: HEX LOHI
   0x04: BCD
 HaberleĢme IP   DFEE3A   BYTE   4
 HaberleĢme Port   DFEE3B   BYTE   2
 HaberleĢme Tel. No   DFEE3C   ASCII   15   Örn: 00902125550000
 ECR Uygulama   DFEE40   ASCII   1 - 20   ECR Uygulama Versiyonu
 Versiyonu
 ECR Font tipleri   DFEE41   BCD   3   [LARGE-MEDIUM-SMALL] Ģeklinde YN
   ÖKC‟nin desteklediği font büyüklükleri yazılır.
   Ör:[... DFEE4103122448.....]
   12, 24, 48 değerleri bir satırdaki karakter sayısıdır.
 Ödeme Uygulaması   DFEE42   BYTE   1   0-255 aralığında bir değer alabilir. YN ÖKC
 Priority   priority değerine göre EFT-POS üzerindeki
   uygulamaları seçer. Priority değeri yüksek olanın
   yüksek önceliği vardır.
   0,255 değerleri EFT-POS da varsayılan önceliğe
   göre iĢlem yaptırmak için atanır.
 ECR‟daki son satıĢ   DFEE43   BCD   Son satıĢ bilgisini sorgulama için kullanılır.
 bilgisi   Bu Tag ile birlikte gönderilen Z No F No bilgisi ile
   ECR‟daki son satıĢ sorgulanır.
 Uygulama AkıĢ Bilgisi   DFEE44   BYTE   2   0x0001: Kart çıkartıldı.
   0x0002: Temassız kart okutuldu.
   0x0003: Manyetik Kart okutuldu.
   0x0004: Manuel Kart girildi.
   0x0005: Smart kart okutuldu.
   0x0006: Çip okunamadı kartı çıkartınız.
   0x0007: Kart çıkartılmalı.
   0x0008: Temassız kart okuma hatası.
   0x0009: Kartı çıkartınız iĢlem manyetikten
   yapılacak.
   0x0010: PIN giriniz.
   0x0011: Hatalı PIN.
   0x0012: PIN girilmedi.
   0x0013: PIN baĢarılı.
   0x0014: PIN blok.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
30

   GMP-3 SPESİFİKASYONLARI

   0x0015: PIN‟I tekrar giriniz.
   0x0016: PIN giriĢi son hakkınız.
   0x0017: PIN giriĢi sonlandı.
   0x0012: ĠĢlem online devam ediyor.
 Seri haberleĢme veri   DFEE45   BCD   2   BCD
 boyutu   Byte türünden Maksimum haberleĢme veri
   uzunluğu
 Harici EFT-POS Ġstek   DFEE46   Binary   1536
 Mesajı
 Harici EFT-POS Cevap   DFEE47   Binary   1536
 Mesajı
 Puan Bilgi Blogu   DFEE48   BYTE
 Ġndirim Bilgi Blogu   DFEE49   BYTE
 Z No   DFEE5A   BCD   2   FiĢin kaydedileceği Z Raporu Numarası
 FiĢ No   DFEE5B   BCD   3   FiĢ sıra numarası sola 0 eklenerek yazılacaktır
 Ekü No   DFEE5C   BCD   2   FiĢin kaydedileceği elektronik kayıt ünitesi
   numarası
 Hashed Kart No   DFEE5D   Binary   32   Kart Numarasının SHA256 özeti
 Ġlk FiĢ No   DFEE5F   BCD   3   Ġlk Gönderilen FiĢ No

2.11.5. Özel Veri Grubu
      Özel veri grubu, fianansal mesajlar için kullanılabilecek ve özel kullanım için ayrılmıĢ
   alanları içerir.
      Özel veri grubu için kullanılan Tag "DF30" dır.

 Alan Adı   Tag   Tip   Uzunluk   Açıklama
   (Byte)
 Özel kullanım ASCII   DFB001   ASCII   XX   Özel kullanım için ayrılmıĢ ASCII veriler için
   kullanılır
 Özel kullanım BCD   DFB002   BCD   XX   Özel kullanım için ayrılmıĢ BCD veriler için
   kullanılır

 Özel kullanım Binary   DFB003   Binary   XX   Özel kullanım için ayrılmıĢ Binary veriler için
   kullanılır

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
31

   GMP-3 SPESİFİKASYONLARI

III- ÜÇÜNCÜ BÖLÜM: YN ÖKC HARĠCĠ
  CĠHAZ EġLEġMESĠ VE GÜVENLĠ ANAHTAR
  PAYLAġIMI ESASLARI:

3. YN ÖKC HARĠCĠ CĠHAZ EġLEġMESĠ VE GÜVENLĠ ANAHTAR
   PAYLAġIMI

3.1. Genel
EĢleĢme ve Güvenli Anahtar PaylaĢma iĢlemine baĢlamak için öncelikle YN ÖKC ve harici
cihaz fiziksel kurulumlarının ayrı ayrı yapılmıĢ olması gerekmektedir. ĠĢlem öncesinde;
      Her iki cihazın açık olması,
      ĠletiĢim ayarlarının yapılmıĢ olması,
      YN ÖKC‟nin malileĢmiĢ olması (Kullanıcı modunda olmasına gerek yoktur. Fakat
   cihazın MalileĢmiĢ olması gereklidir.),
      Harici cihaz üzerinde diğer tüm ayarların tamamlanmıĢ olması, (EFT-POS için
   banka uygulamaları ve cihazın kendi ile ilgili ayarlar)
      Ġki cihazın fiziksel olarak kablo ile bağlanmıĢ olması,
   gerekmektedir.
Harici cihaz YN ÖKC ile yapılan eĢleĢtirme iĢlemini offline ve YN ÖKC ye fiziksel olarak
bağlı kablo üzerinden yapmalıdır. EĢleĢtirme yapılan YN ÖKC ile kurulan fiziksel ve kablolu
iletiĢimde, sadece COM, USB ve IP tabanlı ethernet protokolleri kullanılmalıdır. YN ÖKC
eĢleĢtirme anında malileĢtirilmiĢ olmalı ve eĢleĢtirmeye ait tüm parametreler YN ÖKC‟de
ayarlanmıĢ olmalıdır. EĢleĢtirme mesajları, herhangi bir ara sunucu üzerinden veya TSM
üzerinden online bağlantı kurularak iletilmemelidir.

3.2. Harici Cihaz (PC Hariç) EĢleĢtirmesi ve Güvenlik Gereksinimleri
Donanımların eĢleĢmeleri için kendilerini birbirlerine tanıtmaları ve güvenli haberleĢme için
gerekli olan anahtarları Tablo 1‟de anlatıldığı gibi paylaĢmaları gerekecektir.

Harici cihazın PC olduğu durumda “3.3 PC EĢleĢtirmesi ve Güvenlik Gereksinimleri”
baĢlığına uygun eĢleĢtirme yönetimi izlenmelidir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
32

   GMP-3 SPESİFİKASYONLARI

Harici cihaz, EĢleĢme ve Güvenli Anahtar PaylaĢma iĢlemleri yapılmadan GMP mesajlarına
cevap vermeyecektir. Donanımların eĢleĢtirme iĢlemlerini yönetecek yetkili kiĢi, Maliye
Bakanlığı tarafından yetkilendirilmiĢ ÖKC üreticisi firmaya bağlı yetkili servis personeli
olmalıdır. Ancak ÖKC üreticileri, ilgili ÖKC‟lere yazılımsal yöntemlerle, kullanıcı düzeyinde
(mükellefin kendisi tarafından) ve yetkili servis elemanına ihtiyaç göstermeden de eĢleĢtirme
iĢlemlerini yürütebileceği geliĢtirmeleri yapmaları ve mükelleflerin kullanımına sunması
mümkündür.

EĢleĢtirmeme iĢlemleri Ģu adımlardan oluĢur:

Tablo 1: YN ÖKC-Harici Cihaz EĢleĢtirme Adımları
Sıra   YN ÖKC   Harici Cihaz
No
1.   Yetkili kiĢi tarafından, Ģifre ile eriĢilebilen Yetkili kiĢi tarafından, Ģifre ile
   eĢleĢtirme menüsüne girilir.   eriĢilebilen eĢleĢtirme menüsüne girilir.

2.   EĢleĢtirme menüsünde, yapılacak bağlantı   EĢleĢtirme   menüsünde,   yapılacak
   türü her iki tarafta da aynı olacak Ģekilde   bağlantı türü her iki tarafta da aynı olacak
   belirlenir. Bağlantı türleri Ģunlar olabilir.   Ģekilde belirlenir. Bağlantı türleri Ģunlar
    Ethernet   olabilir.
    RS232    Ethernet
    USB    RS232
    USB

3.   Eğer bağlantı tipi olarak Ethernet   Eğer bağlantı tipi olarak Ethernet
   seçildiyse, YN ÖKC Sunucu olarak   seçildiyse, harici cihaz Ġstemci olarak
   seçilecektir. RS232 ve USB seçimlerinde   seçilecektir. RS232 ve USB seçimlerinde
   de YN ÖKC ilk mesajı alan taraf olarak   de Harici cihaz ilk mesajı gönderen taraf
   dinlemede bekleyecektir.   olacaktır.

4.   Eğer Ethernet bağlantı tipi seçildiyse Eğer Ethernet bağlantı tipi seçildiyse
   dinlenilecek   port numarası yetkili bağlanılacak port numarası yetkili
   tarafından girilir.   tarafından girilir.

5.   EĢleĢtirme Ġstek Mesajını (INIT) bekler.   EĢleĢtirme Ġstek Mesajını (INIT) YN
   ÖKC‟ye gönderir. Bu mesaj içerisine 16
   byte‟lık bir “Ġstek Mesajı Harici Cihaz
   Rastsal Sayısı” ekler.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
33

   GMP-3 SPESİFİKASYONLARI

6.   EĢleĢtirme Ġstek Mesajını (INIT) alır.   Gelen PÖKC sertifikasını doğrular (Bknz.
   EĢleĢtirme Cevap Mesajını harici cihaza   Bölüm 3.2.3). Doğrulama baĢarısız ise
   gönderir. Bu mesaj içerisinde 16 byte‟lık   olumsuz cevap döner.
   bir “Cevap Mesajı YN ÖKC Rastsal   Doğrulama baĢarılı ise B= (gbmod(p))
   Numarası” ekler.   değerini üretir ve ġifreleme Anahtarı
   Cevap mesajı içerinde PÖKC, DH asal (p)   OluĢturma Ġstek Mesajı (KEYREQ)
   ve DH üreteci (g) yer alır.   içerisinde YN ÖKC‟ye gönderir.
   P ve g değerleri için RFC 3526 id 14 te
   (2048-bit MODP Group) verilen değerler
   kullanılacaktır.

7.   YN   ÖKC,   ġifreleme   Anahtarı   ġifreleme Anahtarı OluĢturma Cevap
   OluĢturma Ġstek Mesajını (KEYREQ)   Mesajını alır PÖKC ile imzayı doğrular.
   alır.   Doğrulama baĢarılı ise A verisini
   A =(gamod(p)) değerini üretir ve SÖKC ile   kullanarak Pre-Master Key (PRM)
   imzalar.   verisini elde eder.
   Hem A değerini hem de A‟nın SÖKC ile   PRM değerinden KHMAC   ve KENC
   imzalanmıĢ halini ġifreleme Anahtarı   anahtarlarını ve IV rastsal sayısını üretir.
   OluĢturma Cevap Mesajı ile harici   KENC anahtarı ile
   donanıma iletir.   0XFFFFFFFF..FF(32 Byte) sabit değerini
   AES-CBC kipinde Ģifreleyerek anahtar
   doğrulama   verisi   oluĢturulur.
   Sonlandırma Ġstek Mesajı (CLOSE) ile
   oluĢan verileri YN ÖKC‟ye gönderir.

8.   Sonlandırma Ġstek Mesajını(CLOSE)   YN ÖKC‟den olumlu cevap gelmesi
   alan YN ÖKC, B verisini kullanarak   durumunda, daha sonra bu YN ÖKC ile
   Pre-Master Key (PRM) değerini elde eder.   yapılacak olan haberleĢmelerde verinin
   PRF fonksiyonuyla; PRM değerini   gizliliği ve bütünlüğü bu KENC, KHMAC
   kullanarak Master Secret, Master Secret   anahtarları ile sağlanacaktır.
   değerini kullanarak KHMAC,
   KHMAC değerini kullanarak IV ve IV
   değerini kullanarak KENC anahtarlarını
   üretir.
   32 baytlık 0XFFFFFFFF..FFdeğerini KEnc
   anahtarını kullanarak AES-CBC kipinde
   Ģifreler, Sonlandırma Ġstek Mesajı ile
   gelen anahtar doğrulama verisi ile aynı
   olduğunu kontrol eder. Doğrulama
   sonucunu Sonlandırma Cevap Mesajı ile
   harici cihaza gönderir.

9.   Opsiyonel: KEnc (0xFFFF..FF) değerinin   KENC (0xFFFF..FF) değerinin ilk 16
   ilk 16 byte‟ı YN ÖKC ekranına hex.   byte‟ı varsa harici cihaz ekranına hex.
   olarak okunacak Ģekilde gönderilir.   olarak okunacak Ģekilde gönderilir.
   EĢleĢme yapan YN ÖKC üreticisi Yetkili   EĢleĢme yapan YN ÖKC üreticisi Yetkili
   Servis Personeli ekrandaki veriyi kontrol   Servis Personeli ekrandaki veriyi kontrol

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
34

   GMP-3 SPESİFİKASYONLARI

   eder.   eder.
   Eğer ekranda kontrol edilen veri yanlıĢ ise, Eğer ekranda kontrol edilen veri yanlıĢ
   istek tekrar baĢlatılır.   ise, istek tekrar baĢlatılır.

NOT: Opsiyonel olarak tanımlanan ekranlardan karakter kontrolünün birkaç iĢlevi vardır:
   1) Aradaki adam saldırısını oldukça güçleĢtirmektedir.
   2) Kurulum yapan yetkili servis personelinin görsel olarak eĢleĢme yapıldığına emin
   olması gerekir.
   3) YN ÖKC ile harici cihaz arasındaki mesafenin uzun olduğu durumlarda (örneğin
   benzin istasyonlarında, dıĢarıda bulunan pompa YN ÖKC ve genellikle markette
   bulunan otomasyonun bağlı olduğu bilgisayar ya da EFT-POS) eĢleĢme yapıldığının
   gözlemlenebilmesi gerekir.
   4) EĢleĢmenin yapılamadığı durumlarda, anahtarların doğru oluĢturulduğu fakat farklı bir
   problem nedeniyle mesajlaĢma yapılamadığının anlaĢılması gerekir.
   5) Ġleride kablosuz bağlantılara ait güvenlik problemleri çözülür ya da kabul edilirse,
   kablosuz bağlantıların daha kolay sağlanması gerekir.
TLSv1.2‟de master secret oluĢturmak için kullanılan Prf(secret, label, seed) fonksiyonuna
secret olarak PRM değeri, label olarak “GMP-3 istek”, seed olarak “Ġstek Mesajı Harici
Donanım Rastsal Numarası” || “Cevap Mesajı YN ÖKC Rastsal Numarası” kullanılacaktır.
Master secret değerinin boyu 32-byte olacaktır.
Master Secret = PRF(PRM, label, seed)
Daha sonra sırasıyla ortak KHMAC, Ģifrelemede kulanılacak IV değeri ve KENC anahtarları
oluĢturulacaktır. Label olarak “GMP-3 anahtarlar” ve seed olarak “Ġstek Mesajı Harici
Donanım Rastsal Numarası” || “Cevap Mesajı YN ÖKC Rastsal Numarası” kullanılarak
oluĢturulacaktır.
   KHMAC = PRF(master secret, label, seed)
   IV = PRF(KHMAC, label, seed)
   KENC = PRF(IV, label, seed)

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
35

   GMP-3 SPESİFİKASYONLARI

ÖKC–Harici Cihaz eĢleĢtirme adımlarına yönelik akıĢ diyagramı aĢağıda ayrıca gösterilmiĢtir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
36

   GMP-3 SPESİFİKASYONLARI

EĢleĢme ve güvenli veri alıĢveriĢi aĢamasında YN ÖKC ile akıllı harici donanım tarafından
kullanılacak anahtarlar ve veriler Tablo 2 de verilmiĢtir.
Tablo 2 Güvenli bağlantı için gerekli bileĢenler

   Üreten Kaynak

   Üretim Tekniği

   Saklama Yeri
   Anahtar Adı

   Boyut (bits)
   Kullanım
   Amacı
   Cihazların
   eĢleĢtirilmesi anında
   YN ÖKC tarafından
   harici cihaza
   YN ÖKC Sertifikası   gönderilir.   Yetkilendir   YN ÖKC‟nin
   YetkilendirilmiĢ
   2048   ilmiĢ   Güvenli
   (PÖKC)   Harici cihaz, YN   ESHS
   ESHS   Alanında
   ÖKC‟den gelen
   imzalı verinin
   doğrulanmasında
   kullanır.

   Harici donanıma
   gönderilecek
   Yetkilendir   YN ÖKC‟nin
   YN ÖKC Özel Anahtarı   A=(gamod(p))   YetkilendirilmiĢ
   2048   ilmiĢ   Güvenli
   SÖKC   değerinin   ESHS
   ESHS   Alanında
   imzalanması için
   kullanılır

   YN ÖKC ve Harici
   YN ÖKC ve
   PRM= A mod(p) b   Cihaz tarafından   YN ÖKC
   Harici Cihazın
   KENC ve KHMAC   256   ve Harici   DHE
   PRM= Bamod(p)   Güvenli
   anahtarlarını üretmek   Cihaz
   Alanında
   için kullanılır

   PRM‟den
   YN ÖKC ile harici   TLSv1.2 PRF   YN ÖKC ve
   YN ÖKC
 Veri ġifreleme Anahtarı   cihaz arasındaki veri   tekniği ile üretilir.   Harici Cihazın
   256   ve Harici
   KENC   iletiĢimini   Güvenli
   Cihaz   (RFC 5246)
   Ģifrelemede kullanılır   Alanında

   YN ÖKC ile harici   PRM‟den
   cihaz arasındaki   TLSv1.2 PRF
   giden bankacılık   YN ÖKC ve
   Bankacılık Verisi   YN ÖKC   tekniği ile üretilir   Harici Cihazın
   Doğrulama Anahtarı   verisinin   256   ve Harici
   doğrulanmasında
   (RFC 5246)   Güvenli
   KHMAC   Donanım
   kullanılır   Alanında

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
37

   GMP-3 SPESİFİKASYONLARI

   PRM anahtarını   Güvenli iĢlemcide
   YN ÖKC
   oluĢturmak için YN   Rassal Sayı
   DHÖKC (a)   2048   YN ÖKC   Güvenli
   ÖKC tarafından   Üreticisi
   Alanında
   üretilir ve kullanılır   tarafından
   PRM anahtarını
   ĠĢlemcide Rassal   Harici Cihazın
   oluĢturmak için harici   Harici
   DHEXT (b)   2048   Sayı Üreticisi   Güvenli
   cihaz tarafından   Cihaz
   tarafından   Alanında
   kullanılır
   A ve B değerlerini
   oluĢturmak için id 14   RFC 3526   YN ÖKC ve
   de tanımlı olan “p”   Harici Cihazın
   DH Prime (p)   2048   RFC3526   id 14
   değeri YN ÖKC   Güvenli
   tarafından harici   Alanında
   cihaza gönderilir
   A ve B değerlerini
   oluĢturmak için id 14   RFC 3526   YN ÖKC ve
   de tanımlı olan “g”   RFC3526   Harici Cihazın
   DH generator (g)   2   id 14
   değeri YN ÖKC   Güvenli
   tarafından harici   Alanında
   cihaza gönderilir
   PRM anahtarını   YN ÖKC ve
   b   oluĢturmak için harici   Harici   Harici Cihazın
   B=g mod(p)   2048   DHE
   cihaz tarafından YN   Cihaz   Güvenli
   ÖKC‟ye gönderilir.   Alanında
   PRM anahtarını   YN ÖKC ve
   a   oluĢturmak için YN   Harici Cihazın
   A=(g mod(p))   2048   YN ÖKC   DHE
   ÖKC‟den harici   Güvenli
   cihaza gönderilir.   Alanında
   Master secret değeri
   ĠĢlemcide Rassal
 Ġstek Mesajı Harici Cihaz   oluĢturmak amacıyla   Harici
   128   Sayı Üreticisi   Anlık saklanır
   Rastsal Numarası   harici cihazdan YN   Cihaz
   tarafından
   ÖKC‟ye gönderilir.
   Master secret değeri
   ĠĢlemcide Rassal
   Cevap Mesajı YN ÖKC   oluĢturmak amacıyla
   128   YN ÖKC   Sayı Üreticisi   Anlık saklanır
   Rastsal Numarası   YN ÖKC‟den harici
   tarafından
   cihaza gönderilir.
   PRM‟den
   TLSv1.2 PRF   YN ÖKC ve
   CBC Ģifrelemede   YN ÖKC
   tekniği ile üretilir   Harici Cihazın
   IV   baĢlangıç değeri   128   ve Harici
   Güvenli
   olarak kullanılır.   Cihaz   (RFC 5246)
   Alanında

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
38

   GMP-3 SPESİFİKASYONLARI

3.2.1. Algoritma Parametreleri
   ALGORĠTMA   STANDARTLAR   ANAHTAR/PARAMETRE/FONKSĠYON
   DHE   RFC 5246   Diffie Hellman Grup Adı   RFC 3526'da verilen "2048-
   RFC 2785   bit MODP Group"
   RFC 3526   Geçici Özel Anahtarların   256 bit(RSÜ çıktısı)
   NIST SP 800-56A   Değer Aralığı
   Geçici Açık Anahtarların   [2, p-2]
   Değer Aralığı
   RSA imzalama   RFC 3447   Modülüs (n) boyu   2048
   Algoritması   (Ġmzalama ġeması:   Özet fonksiyonu Adı   SHA-256
   RSASSA-PKCS1-v1_5)
   Açık anahtar (e)   Sertifika içerisinde

   Özel anahtar (d)   YetkilendirilmiĢ ESHS
   belirliyor.

   AES-CBC   NIST SP 800-38A   Anahtar Boyu   256
   HMAC   FIPS 198-1   Özet fonksiyonu Adı   SHA-256
   Anahtar Boyu   256
   TLS-PRF   RFC 5246   Özet fonksiyonu Adı   SHA-256

   SHA-256   NIST FIPS PUB 180-2   Çıktı boyu   256

YN ÖKC ile akıllı harici cihazlar arasında yapılacak Ģifreli iletiĢimde kullanılacak olan
anahtarların değiĢiminde, YN ÖKC‟nin dâhili güvenli alanında tutulan PÖKC imza doğrulama
iĢlemi amacıyla harici donanıma gönderilir.

Harici donanım ve yazılımlar ile YN ÖKC arasında yapılacak güvenli veri iletiminde
kullanılacak olan AES-256 algoritmasının çalıĢma modu NIST SP800-38A CBC.AES256‟dir.
CBC modunda kullanılacak baĢlangıç değerleri (IV) tahmin edilemez olacak Ģekilde
üretilecektir. Padding iĢlemleri için TLS v1.2 de tanımlı olan padding yöntemi
uygulanacaktır. Mesajların bütünlük kontrolü için LRC kontrolü kullanılacaktır.

3.2.2. Algoritma Referansları
   [AES] National Institute of Standards and Technology,"Specification for the Advanced
   Encryption Standard (AES)" FIPS 197. November 26, 2001.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
39

   GMP-3 SPESİFİKASYONLARI

   [AES-CBC] NIST SP 800-38A Recommendation for Block Cipher Modes of
   Operation,2001
   [HMAC] FIPS 198-1 The Keyed-Hash Message Authentication Code (HMAC), 2008
   [RSA] Jonsson, J. and B. Kaliski, "Public-Key Cryptography Standards (PKCS) #1: RSA
   Cryptography Specifications Version 2.1", RFC 3447, February 2003.
   [Sertifika ve Sil profili] Housley, R., Polk, W., Ford, W., and D. Solo, "Internet X.509
   Public Key Infrastructure Certificate and Certificate Revocation List (CRL) Profile", RFC
   3280, April 2002.
   [SHA] NIST FIPS PUB 180-2, "Secure Hash Standard", National Institute of Standards
   and Technology, U.S. Department of Commerce, August 2002.
   [DHE] NIST Special Publication 800-56A Recommendation for Pair-Wise Key
   Establishment Schemes Using Discrete Logarithm Cryptography (revised), March, 2007
   [DHE-group] RFC3526 “MODP Diffie-Hellman groups for IKE”, May 2003
   [DHE –attack] RFC 2785 “Methods for Avoiding the "Small-Subgroup" Attacks on the
   Diffie-Hellman Key Agreement Method for S/MIME”
   [TLS-PRF] RFC 5246 “The Transport Layer Security (TLS) Protocol Version 1.2”,
   August 2008

3.2.3. PÖKC Sertifikasının Doğrulanması
YN ÖKC tarafından harici cihaza gönderilen PÖKC sertifikasının kullanılmadan önce harici
cihaz tarafından doğrulama iĢleminden geçirilmesi gerekmektedir.
Doğrulama iĢlemi esnasında aĢağıdaki maddeler kontrol edilmelidir.
1. Sertifikanın formatı kontrol edilir. Sorunlu ise hata mesajı gönderilir.
2. Sertifika tipi kontrol edilir. Desteklenmeyen bir tip ise hata mesajı gönderilir.
3. Sertifikanın yayıncısı kontrol edilir. Eğer bilinmeyen bir sertifika yayıncısı ise hata
   mesajı gönderilir.
4. Sertifikanın Key Usage alanından açık anahtarın amacına uygun kullanılıp kullanılmadığı
   kontrol edilir.
5. Sertifikanın geçerlilik süresi kontrol edilir. Geçerlilik süresi dolmuĢsa hata mesajı
   gönderilir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
40

   GMP-3 SPESİFİKASYONLARI

6. Sertifika üzerindeki imza, sertifika yayıncısının açık anahtarı kullanılarak doğrulanır.
   Eğer imza doğrulanamazsa hata mesajı gönderilir.
7. Sertifika kontrolleri için yapılan bu adımlar Kök sertifikadan YN ÖKC sertifikasına kadar
   tüm sertifika zinciri için gerçekleĢtirilir.
8. Sertifikanın “subject” alanında bulunan YN ÖKC “Terminal seri numarası” kontrol
   edilir. Kontrol baĢarısız olursa hata mesajı gönderilir.

3.2.4. EĢleĢme ve Güvenli Anahtar PaylaĢma Periyodu
AĢağıdaki durumlarda mutlaka Harici Cihaz ile YN ÖKC arasında EĢleĢme ve Güvenli
Anahtar PaylaĢmanın yapılması (tekrar edilmesi) gerekmektedir.
      Harici cihaz ve/veya YN ÖKC„nin ilk defa kurulumunun yapıldığı durumlarda,
      EĢleĢme ve Güvenli Anahtar PaylaĢımı yapılan harici cihaz ve YN ÖKC„den herhangi
   bir tanesinin herhangi bir sebeple değiĢmesi durumunda,
      Harici cihazın her hangi bir sebeple (Onarım, Saldırı algılama, vb.) güvenli alanında
   bulunan anahtarlarının silinmesi durumunda.
      YN ÖKC‟nin herhangi bir sebeple Doğrulama ve EĢleĢme anahtarlarını kaybetmesi
   durumunda.
AĢağıdaki durumlarda ise Harici Cihaz ile YN ÖKC arasında EĢleĢme ve Güvenli Anahtar
PaylaĢma iĢlemlerinin tekrar yapılmasına gerek bulunmamaktadır.
      Harici cihazın ve YN ÖKC‟yi birbirine bağlayan fiziksel kablonun kesintiye uğraması
   veya çıkarılması,
      Harici cihazın ve YN ÖKC‟den herhangi birinin veya her ikisinin birden elektriksel
   olarak kapatılması veya tekrar baĢlatılması,
      Güvenli alanlarda değiĢiklik olmaması kaydı ile harici cihazın yazılım güncellemeleri.

3.2.5. Harici Cihaz YN ÖKC iletiĢiminde ĠĢlem Sıra Numarası Kullanımı
      YNÖKC, kendisi ile eĢleĢmiĢ her harici cihaz için bir sayaç tutacaktır. (S)
      Harici cihaz, eĢleĢtiği her YN ÖKC için bir sayaç tutacaktır. (T)
      Harici cihaz ve YNÖKC her eĢleĢmede sayaçlarını sıfırlayacaklardır. (S = 0, T = 0)
      harici cihaz ve YNÖKC, oluĢturdukları istek mesajlarında kullandıkları iĢlem sıra
   numarasını kendilerine ait olan sayacı 1 arttırarak oluĢturacaktır. (S = S +1, T = T+1)

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
41

   GMP-3 SPESİFİKASYONLARI

      YNÖKC ile Harici cihaz arasındaki gönderilen her türlü istek mesajı, aynı iĢlem sıra
   numaralı cevap mesajı ile cevaplanacaktır.
      YNÖKC, Harici Cihazdan gelen son istek mesajının sıra numarasını saklayacaktır.
      Harici cihaz, YNÖKC‟den gelen son istek mesajının sıra numarasını saklayacaktır.
      Harici cihaz, YN ÖKC‟den gelen istek mesajlarında, iĢlem sıra numarasının 1
   artmasını değil, bir önceki istek mesajında kullanılan iĢlem sıra numarası değerinden
   büyük bir değer olmasını kontrol edecektir.
      YNÖKC, Harici cihazdan gelen istek mesajlarında, iĢlem sıra numarasının 1 artmasını
   değil, bir önceki istek mesajında kullanılan iĢlem sıra numarası değerinden büyük bir
   değer olmasını kontrol edecektir.

   ġekil 2 – Harici cihaz eĢleĢtirmesi iĢlem sıra numarası akıĢ özeti

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
42

   GMP-3 SPESİFİKASYONLARI

   3.3.   PC EĢleĢmesi ve Güvenlik Gereksinimleri

   Bu bölüm baĢlığı altında “PC” olarak belirtilen harici cihazlar, satıĢ uygulama
yazılımlarının (market, restoran, eczane vb. perakende mal ve hizmet satıĢında kullanılan
yazılımlar) üzerinde kurulan veya üzerinde kurulu olmamakla birlikte satıĢ uygulama
yazılımının üzerinde çalıĢtırıldığı sunuculara eriĢim imkanı veren bilgisayar sistemine ait
donanımları ifade eder.

   YN ÖKC ve PC‟nin eĢleĢmeleri için kendilerini birbirlerine tanıtmaları ve güvenli
haberleĢme için gerekli olan anahtarları Tablo 1‟de anlatıldığı gibi paylaĢmaları gerekecektir.

   YN ÖKC, EĢleĢme ve Güvenli Anahtar PaylaĢma iĢlemleri yapılmadan GMP
mesajlarına cevap vermeyecektir. YN ÖKC ve PC‟de kullanılan yazılımların eĢleĢtirme
iĢlemlerini yönetecek yetkili kiĢi, Maliye Bakanlığı tarafından yetkilendirilmiĢ ÖKC üreticisi
firmaya bağlı yetkili servis personeli olmalıdır.

   YN ÖKC‟nin eĢleĢtiği ve PC üzerinden koĢan yazılım,YN ÖKC üreticisinin temin
ettiği derlenmiĢ (kodları paylaĢılmadan) bir GMP-3 iletiĢim kütüphanesi kullanılarak
geliĢtirilmiĢ olmalıdır.

   EĢleĢme için PC de koĢan yazılım PC‟ye kuruluyor ise, YN ÖKC firmasının temin
ettiği derlenmiĢ GMP-3 iletiĢim kütüphanesini direk olarak kullanmalıdır. PC‟de eĢleĢen
standalone yazılım YN ÖKC firması tarafından temin edilen iletiĢim kütüphanesi kullanmak
dıĢında, hiçbir Ģekilde YNÖKC ile eĢleĢme yapamamalıdır.

   EĢleĢme için PC de koĢan yazılım uzak sunucuda bulunuyor ve browser benzeri bir
arayüz ile eriĢiliyor ise, eĢleĢmek için PC‟de ayrı bir ara yazılım bulunmalıdır ve eĢleĢme bu
yazılım üzerinden yapılmalıdır. Bu ara yazılım browserdan eriĢilen uygulamanın ihtiyacı olan
servis hizmetini gerçekleĢtirecektir. EĢleĢme için YN ÖKC firması tarafından temin edilen
GMP-3 iletiĢim kütüphanesini, bu ara yazılım direk olarak kullanmalıdır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
43

   GMP-3 SPESİFİKASYONLARI

   GMP-3 iletiĢim kütüphanesi güncellemelerinde ve PC‟de koĢan uygulamanın
güncellemelerinde yapılması gereken kontroller ve testler GMP-3 iletiĢim kütüphanesini
temin eden YN ÖKC firmasının sorumluluğundadır. YN ÖKC firmasının, test etmediği veya
temin edeceği GMP-3 kütüphanesi kullanmayan hiçbir PC yazılımı YN ÖKC ile GMP-3
iletiĢimi kurmamalıdır. PC üzerinde koĢan yazılım ile yapılacak eĢleĢtirmelerde, eĢleĢtirmenin
yeniden yapılmasını gerektiren her durumda, süreç YN ÖKC firmasının kontrolünde
yapılmalıdır.

3.3.1. Algoritma Parametreleri

   ALGORĠTMA   STANDARTLAR   ANAHTAR/PARAMETRE/FONKSĠYON
   DHE   RFC 5246   Diffie Hellman Grup Adı   RFC 3526'da verilen "2048-
   RFC 2785   bit MODP Group"
   RFC 3526   Geçici Özel Anahtarların   256 bit(RSÜ çıktısı)
   NIST SP 800-56A   Değer Aralığı
   Geçici Açık Anahtarların   [2, p-2]
   Değer Aralığı
   RSA imzalama   RFC 3447   Modülüs (n) boyu   2048
   Algoritması   (Ġmzalama ġeması:   Özet fonksiyonu Adı   SHA-256
   RSASSA-PKCS1-v1_5)
   Açık anahtar (e)   Sertifika içerisinde

   Özel anahtar (d)   ESHS belirliyor.

   AES-CBC   NIST SP 800-38A   Anahtar Boyu   256
   HMAC   FIPS 198-1   Özet fonksiyonu Adı   SHA-256
   Anahtar Boyu   256
   TLS-PRF   RFC 5246   Özet fonksiyonu Adı   SHA-256

   SHA-256   NIST FIPS PUB 180-2   Çıktı boyu   256

   YN ÖKC ile PC arasında yapılacak Ģifreli iletiĢimde kullanılacak olan anahtarların
değiĢiminde, YN ÖKC‟nin dâhili güvenli alanında tutulan PÖKC imza doğrulama iĢlemi
amacıyla PC‟ye gönderilir.

   PC ile YN ÖKC arasında yapılacak güvenli veri iletiminde kullanılacak olan AES-256
algoritmasının çalıĢma modu NIST SP800-38A CBC.AES256‟dir. CBC modunda

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
44

   GMP-3 SPESİFİKASYONLARI

kullanılacak baĢlangıç değerleri (IV) tahmin edilemez olacak Ģekilde üretilecektir. Padding
iĢlemleri için TLS v1.2 de tanımlı olan padding yöntemi uygulanacaktır. Mesajların bütünlük
kontrolü için LRC kontrolü kullanılacaktır.

3.3.2. PÖKC Sertifikasının doğrulanması
YN ÖKC tarafından PC‟ye gönderilen PÖKC sertifikasının kullanılmadan önce PC tarafından
doğrulama iĢleminden geçirilmesi gerekmektedir.
Doğrulama iĢlemi esnasında aĢağıdaki maddeler kontrol edilmelidir.
1. Sertifikanın formatı kontrol edilir. Sorunlu ise hata mesajı gönderilir.
2. Sertifika tipi kontrol edilir. Desteklenmeyen bir tip ise hata mesajı gönderilir.
3. Sertifikanın yayıncısı kontrol edilir. Eğer bilinmeyen bir sertifika yayıncısı ise hata
   mesajı gönderilir.
4. Sertifikanın Key Usage alanından açık anahtarın amacına uygun kullanılıp kullanılmadığı
   kontrol edilir.
5. Sertifikanın geçerlilik süresi kontrol edilir. Geçerlilik süresi dolmuĢsa hata mesajı
   gönderilir.
6. Sertifika üzerindeki imza, sertifika yayıncısının açık anahtarı kullanılarak doğrulanır.
   Eğer imza doğrulanamazsa hata mesajı gönderilir.
7. Sertifika kontrolleri için yapılan bu adımlar Kök sertifikadan YN ÖKC sertifikasına kadar
   tüm sertifika zinciri için gerçekleĢtirilir.
8. Sertifikanın “subject” alanında bulunan YN ÖKC “Terminal seri numarası” kontrol
   edilir. Kontrol baĢarısız olursa hata mesajı gönderilir

3.3.3. EĢleĢme ve Güvenli Anahtar PaylaĢım Periyodu
AĢağıdaki durumlarda mutlaka PC ile YN ÖKC arasında EĢleĢme ve Güvenli Anahtar
PaylaĢmanın yapılması (tekrar edilmesi) gerekmektedir.
      PC ve/veya YN ÖKC„nin ilk defa kurulumunun yapıldığı durumlarda,
      EĢleĢme ve Güvenli Anahtar PaylaĢımı yapılan PC ve YN ÖKC„den herhangi bir
   tanesinin herhangi bir sebeple değiĢmesi durumunda,
      PC de her hangi bir sebeple (Onarım, Saldırı algılama, vb.) güvenli olarak saklanan
   anahtarlarının silinmesi durumunda.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
45

   GMP-3 SPESİFİKASYONLARI

      YN ÖKC‟nin herhangi bir sebeple Doğrulama ve EĢleĢme anahtarlarını kaybetmesi
   durumunda.
      PC ve YN ÖKC eĢleĢmesinde kullanılan ve YN ÖKC firması tarafından temin edilen
   kod kütüphanesinin güncellenmesi durumunda, PC‟de çalıĢan uygulamanada
   yapılması gereken güncellemeler YN ÖKC firmasının kontrolünde olmalıdır.

AĢağıdaki durumlarda PC ile YN ÖKC arasında EĢleĢme ve Güvenli Anahtar PaylaĢma
iĢlemlerinin tekrar yapılmasına gerek bulunmamaktadır.
      PC ve YN ÖKC‟yi birbirine bağlayan fiziksel kablonun kesintiye uğraması veya
   çıkarılması,
      PC ve YN ÖKC‟den herhangi birinin veya her ikisinin birden elektriksel olarak
   kapatılması veya tekrar baĢlatılması,
      PC‟de güvenli anahtarları korumak Ģartı ile yapılan donanım güncellemelerinde
      PC ve YN ÖKC eĢleĢmesinde kullanılan ve YN ÖKC firması tarafından temin edilen
   kod kütüphanesinin güncellenmesini gerektirmeye PC uygulaması güncellemelerinde

3.3.4. PC – YN ÖKC ĠletiĢiminde ĠĢlem Sıra Numarası Kullanımı
YN ÖKC ve PC arasında yapılan eĢleĢmelerde, PC de çalıĢan uygulama aĢağıdaki harici cihaz
akıĢına uygun Ģekilde iĢlem sıra numarası ve sayaç tutmalıdır.

      YN ÖKC, kendisi ile eĢleĢmiĢ her PC için bir sayaç tutacaktır. (S)
      PC, eĢleĢtiği her YN ÖKC için bir sayaç tutacaktır. (T)
      PC ve YN ÖKC her eĢleĢmede sayaçlarını sıfırlayacaklardır. (S = 0, T = 0)
      PC ve YN ÖKC, oluĢturdukları istek mesajlarında kullandıkları iĢlem sıra numarasını
   kendilerine ait olan sayacı 1 arttırarak oluĢturacaktır. (S = S +1, T = T+1)
      YN ÖKC ile PC arasındaki gönderilen her türlü istek mesajı, aynı iĢlem sıra numaralı
   cevap mesajı ile cevaplanacaktır.
      YN ÖKC, PC‟den gelen son istek mesajının sıra numarasını saklayacaktır.
      PC, YN ÖKC‟den gelen son istek mesajının sıra numarasını saklayacaktır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
46

   GMP-3 SPESİFİKASYONLARI

      PC, YN ÖKC‟den gelen istek mesajlarında, iĢlem sıra numarasının 1 artmasını değil,
   bir önceki istek mesajında kullanılan iĢlem sıra numarası değerinden büyük bir değer
   olmasını kontrol edecektir.
      YN ÖKC, PC‟den gelen istek mesajlarında, iĢlem sıra numarasının 1 artmasını değil,
   bir önceki istek mesajında kullanılan iĢlem sıra numarası değerinden büyük bir değer
   olmasını kontrol edecektir.

   ġekil 3 – PC eĢleĢtirmesi iĢlem sıra numarası akıĢ özeti

   3.4.   Mesaj Tipleri
GMP protokolünde harici birimlerle haberleĢmede kullanılacak temel mesaj tipleri:

Mesaj Açıklaması   Ġstek Mesaj Tipi   Cevap Mesaj Tipi
INIT mesajı   FF8A60   FF8E60
KEYREQ mesajı   FF8A62   FF8E62
CLOSE mesajı   FF8A63   FF8E63
ECHO mesajı   FF8A64   FF8E64

Bu mesaj tipleri donanımların birbirleri ile entegrasyonu amacı ile oluĢturulan güvenlik
mesajlarıdır. ġifresiz olarak gönderilir ve cevaplanır.
Bu diyagrama göre:

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
47

   GMP-3 SPESİFİKASYONLARI

   1. INIT Ġstek Mesajı harici cihazdan YN ÖKC‟ye gönderilir. INIT Ġstek Mesajı’nda
   harici cihaz kendi seri numarasını ve IV oluĢturmak için 32 byte‟lık rastsal sayıyı
   gönderir.
   2. YN ÖKC tarafından INIT Cevap Mesajı cevap olarak gönderilir. Cevap mesajı
   içerinde PÖKC, DH asal (p) ve DH üreteci (g) yer alır.
   3. INIT Cevap Mesajı‟nı alan harici cihaz, kendi tarafında doğrulama iĢlemlerini online
   veya offline olarak yapar.
   4. Doğrulama iĢleminden sonra harici cihaz, KEYREQ Ġstek Mesajı ile hesaplamıĢ
   olduğu B değerini YN ÖKC‟ye gönderir.
   5. KEYREQ Ġstek Mesajını alan YN ÖKC “A” değerini üretir, “A” değerini ve SÖKC ile
   imzalamıĢ halini (SÖKC(A)) Harici Cihaz‟a KEYREQ Cevap Mesajı ile gönderir.
   6. Her iki tarafta da anahtar üretiminde kullanılacak PRM (Pre Master Key) hesaplanır.
   7. Her iki tarafta da PRF yöntemi ile KENC ve KHMAC anahtarları üretilir.
   CLOSE Ġstek Mesajı ile harici cihaz eĢleĢmesi tamamlanır. Mesaj içinde iĢlem
   sonucunu doğrulamak için 32 byte FF‟lerden oluĢan veri KENC anahtarı ile Ģifrelenerek
   doğrulama verisi oluĢturulur. YN ÖKC tarafında doğrulama verisi doğrulanır ve iĢlem
   sonucu CLOSE Cevap Mesajı ile harici cihaza gönderilir.
   8. Opsiyonel olarak, YN ÖKC tarafından baĢarısız olarak değerlendirilen harici cihaz
   istek mesajları için sadece hata kodunu içeren cevap mesajı gönderilebilir.

 Paket Örneği   Alan Adı

 XX   XX   Uzunluk

   $   $   $   $   $   $   $   $   $   $   $   $   YN ÖKC Terminal Seri No

 FF   XX   XX   1E   Mesaj Tipi

   DF   02   15

   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası

   DF   82   09   03   ##   ##   ##   ĠĢlem Tarihi

   DF   82   0A   03   ##   ##   ##   ĠĢlem Saati

   DF   6F   06

   DF   EF   06   02   A   A   Hata Cevap Kodu

 XX   LRC

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
48

   GMP-3 SPESİFİKASYONLARI

  3.4.1. INIT Mesajı

3.4.1.1.   İstek Mesajı (Harici Cihaz YN ÖKC)
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   YN ÖKC Terminal Seri No
   FF   8A   60   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   ĠĢlem Tarihi
   DF   82   0A   03   ##   ##   ##   ĠĢlem Saati
   DF   41   58
   Harici Cihaz : Cihaz Üretici
   DF   C1   07   14   Markası
   PC : Yazılımı Üreten Firma
   Harici Cihaz : Cihaz Üretici Modeli
   DF   C1   08   14
   PC : Yazılımın Adı
   Harici Cihaz : Cihaz Seri Numarası
   DF   C1   09   10
   PC : Yazılımın Versiyon Bilgisi
   Ġstek Mesajı Harici Cihaz Rastsal
   DF   C1   0D   10
   Sayısı
   DF   6F   XX
   Harici Cihaz : Sürücü Versiyon
   Bilgisi
   DF   EF   0B   XX
   PC : Yazılımın kullandığı GMP-3
   kütüphanesi versiyon bilgisi
  XX   LRC

3.4.1.2.   Cevap Mesajı (YN ÖKC  Harici Cihaz)
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   YN ÖKC Terminal Seri No
   FF   8E   60   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   ĠĢlem Tarihi
   DF   82   0A   03   ##   ##   ##   ĠĢlem Saati

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  49

   GMP-3 SPESİFİKASYONLARI

   DF   41   58
   DF   C1   0A   14   YN ÖKC Üretici Markası
   DF   C1   0B   14   YN ÖKC Üretici Modeli
   YN ÖKC Seri Numarası
   DF   C1   0C   10

   Cevap Mesajı Harici Cihaz
   DF   C1   0E   10
   Rastsal Sayısı
   DF   6F   XX
   YN ÖKC Sürücü Versiyon
   DF   EF   0B   XX
   Bilgisi
   DF   EF   01   XX   YN ÖKC sertifikası
   DF   EF   0C   82   01   00   DH Prime (p)
   DF   EF   0D   01   DH Generator (g)
   DF   EF   06   02   A   A   Hata Cevap Kodu
   DF   EF   09   01   ##   Harici Cihaz Index
  XX   LRC

  3.4.2. KEYREQ Mesajı

3.4.2.1.   İstek Mesajı (Harici Cihaz, PC  YN ÖKC)
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   YN ÖKC Terminal Seri
   $   $   $   $   $   $   $   $   $   $   $   $
   No
   FF   8A   62   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   ĠĢlem Tarihi
   DF   82   0A   03   ##   ##   ##   ĠĢlem Saati
   DF   41   81   88
   Harici Cihaz : Cihaz
   Üretici Markası
   DF   C1   07   14
   PC : Yazılımı Üreten
   Firma
   Harici Cihaz : Cihaz
   DF   C1   08   14   Üretici Modeli
   PC :Yazılımın Adı
   DF   C1   09   10   Harici Cihaz : Cihaz Seri

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  50

   GMP-3 SPESİFİKASYONLARI

   Numarası
   PC : Yazılımın Versiyon
   Bilgisi
   DF   C1   0A   14   YN ÖKC Üretici Markası
   DF   C1   0B   14   YN ÖKC Üretici Modeli
   DF   C1   0C   10   YN ÖKC Seri Numarası
   DF   6F   82   01   0B
   DF   EF   03   82   01   00   Cryptogram B
   DF   EF   09   01   ##   Harici Cihaz Index
  XX   LRC

3.4.2.2.   Cevap Mesajı ( YN ÖKC  Harici Cihaz, PC)
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   YN ÖKC Terminal Seri No
   FF   8E   62   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   ĠĢlem Tarihi
   DF   82   0A   03   ##   ##   ##   ĠĢlem Saati
   DF   6F   82   02   17
   DF   EF   03   82   01   00   256 Byte   Cryptogram A
   DF   EF   06   02   A   A   Hata Cevap Kodu
   DF   EF   09   01   ##   Harici Cihaz Index
   DF   EF   0A   82   01   00   SÖKC[A]   YN ÖKC imza verisi
  XX   LRC

  3.4.3. CLOSE Mesajı

3.4.3.1.   İstek Mesajı (Harici Cihaz, PC  YN ÖKC)
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   YN ÖKC Terminal Seri No
   FF   8A   63   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  51

   GMP-3 SPESİFİKASYONLARI

   DF   82   09   03   ##   ##   ##   ĠĢlem Tarihi
   DF   82   0A   03   ##   ##   ##   ĠĢlem Saati
   DF   41   81   88
   Harici Cihaz : Cihaz Üretici
   DF   C1   07   14   Markası
   PC : Yazılımı Üreten Firma
   Harici Cihaz : Cihaz Üretici
   DF   C1   08   14   Modeli
   PC : Yazılımın Adı
   Harici Cihaz : Cihaz Seri
   DF   C1   09   10   Numarası
   PC : Yazılımın versiyon bilgisi
   DF   C1   0A   14   YN ÖKC Üretici Markası
   DF   C1   0B   14   YN ÖKC Üretici Modeli
   DF   C1   0C   10   YN ÖKC Seri Numarası
   DF   6F   29
   Anahtar Kontrol Verisi
   DF   EF   0E   20
   AES (KENC, FF..FF)
   DF   EF   09   01   ##   Harici Cihaz Index
  XX   LRC

3.4.3.2.   Cevap Mesajı (YN ÖKC  Harici Cihaz, PC)
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   YN ÖKC Terminal Seri No
   FF   8E   63   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   ĠĢlem Tarihi
   DF   82   0A   03   ##   ##   ##   ĠĢlem Saati
   DF   6F   11
   DF   EF   06   02   A   A   Hata Cevap Kodu
   DF   EF   02   02   ##   Anahtar Ġptal Sayacı
   DF   EF   09   01   ##   Harici Cihaz Index
  XX   LRC

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  52

   GMP-3 SPESİFİKASYONLARI

  3.4.4. Echo Mesajı
      Echo mesajı karĢıdaki donanımın veya yazılımın halen çalıĢır durumda olup
   olmadığını anlamak için kullanılır. Hem YN ÖKC‟den harici yazılıma, hem harici
   yazılımdan YN ÖKC‟ye gönderilebilir.

3.4.4.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   YN ÖKC Terminal Seri No
   FF   8A   64   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   ĠĢlem Tarihi
   DF   82   0A   03   ##   ##   ##   ĠĢlem Saati
   DF   6F   XX
   DF   EF   0B   XX   Sürücü Versiyon Bilgisi
   DF   EF   0E   20   Anahtar Kontrol Verisi
   DF   EF   04   XX   Cihaz Durum Bilgisi
  XX   LRC

3.4.4.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   YN ÖKC Terminal Seri No
   FF   8E   64   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   ĠĢlem Tarihi
   DF   82   0A   03   ##   ##   ##   ĠĢlem Saati
   DF   6F   XX
   DF   EF   06   02   ##   ##   Hata Cevap Kodu
   DF   EF   0B   XX   Sürücü Versiyon Bilgisi
   DF   EF   0E   20   Anahtar Kontrol Verisi
   DF   EF   04   XX   Cihaz Durum Bilgisi
  XX   LRC

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  53

   GMP-3 SPESİFİKASYONLARI

IV- DÖRDÜNCÜ BÖLÜM: YN ÖKC – HARĠCĠ
EFT- POS ENTEGRASYONU

4. YN ÖKC – HARĠCĠ EFT-POS ENTEGRASYONU

4.1. Genel
Bu bölümde harici EFT-POS cihazı ile YN ÖKC arasında uygulanabilecek haberleĢme
protokolü anlatılmıĢtır. Güvenlik ve haberleĢme yapısı bozulmadığı sürece protokole istenilen
alanlar eklenebilir veya çıkartılabilir. Ancak üçüncü bölümde anlatılan eĢleĢtirme ve güvenlik
yapısının değiĢtirilmemesi esastır.

Üye iĢyeri anlaĢması yapan kuruluĢ uygulamasında birimler arasında ödeme bilgisi iletimi
olduğuna göre mesajın Ģifreli olacağı açıktır. Önemli olan ödeme bilgilerinin YN ÖKC ile dıĢ
birimler arasında değiĢtirilmeden iletilmesidir.

EFT-POS terminallerinden EFT-POS sunucusuna gönderilecek tüm mesajlar (banka vb
kuruluşlara ilişkin ödeme onayı provizyon işlemlerine ilişkin mesajlarda; mükellefin söz
konusu mesajları ÖKC TSM Merkezi üzerinden olmaksızın, doğrudan banka vb. kuruluşlara
ait bilgi sistemleri ile iletişim sağlanarak gerçekleştirilmesine ilişkin yazılı talebinin
bulunmadığı durumlarda) ilgili sunucuya ÖKC TSM Merkezi üzerinden gönderilecek olup
EFT-POS Sunucusundan gelen cevap mesajları da ÖKC TSM Merkezi üzerinden EFT-POS
terminallerine iletilecektir.

4.2. Mesaj Tipleri
Mesaj Açıklaması   Ġstek Mesaj Tipi   Cevap Mesaj Tipi
Ödeme Uygulaması (Banka) Seçimi   FF8A71   FF8E71
Ödeme Alma Mesajı   FF8A72   FF8E72
Yazıcı Satır Yazdır   FF8A73   ---
Ek Nüsha Al   FF8A74   FF8E74
Otomatik Gün Sonu BaĢlatma Mesajı   FF8A75   FF8E75
Bakım BaĢlat (Uzaktan Yükleme vb.)   FF8A76   FF8E76
Ġptal   FF8A77   FF8E77

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
54

   GMP-3 SPESİFİKASYONLARI

Ġade   FF8A78   FF8E78
Bilgi Sorgu (Uygulama Bilgi, LTC, Puan, Kampanya,…)   FF8A79   FF8E79
ĠletiĢim Paket Yönlendir   FF8A7A   FF8E7A
Kaydet   FF8A7B   FF8E7B
FiĢ baĢlığı yazdırıldı   FF8A7C   FF8E7C
Banka listesi isteği   FF8A7D   FF8E7D
FiĢ Yazdır   FF8A7E   FF8E7E
Bilgilendirme mesajı   FF8A7F   ---
EFT-POS Mesajı Yönlendirme Mesajı   FF8A70   FF8E70

Yukarıda tanımlı mesajlar çift yönlü olarak tasarlanmıĢtır. ġöyle ki;

Ġstek mesajını gönderen taraf (örneğin YN ÖKC) sadece cevap mesajı gelmesini
beklememeli, o sırada cevap vermesi beklenen (örneğin EFT-POS) cihazdan gelebilecek Bilgi
Sorma mesaj isteklerine de cevap verebilmelidir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
55

   GMP-3 SPESİFİKASYONLARI

Örnek bir akıĢ;

   ÖKC   EFT-POS / HARİCİ
   Ödeme Alma Mesajı
   AKILLI CİHAZ
   Bilgi Sorma
   Bilgi Sorma
   Mesajı
   Bilgi sorma bloğu birden fazla tekrar
   edebilir
   Ödeme Alma

   Bu aşamada istenildiği kadar parçalı
   ödeme ve iptal işlemi yukarıdaki akışın
   tekrarı olarak gerçekleştirilebilir.

   Kaydet
   Kaydet Cevabı
   Fiş Yazdır İsteği

   Yazıcı Satır Yazdır
   (n tane)

   Fiş Yazdır Cevabı

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
56

   GMP-3 SPESİFİKASYONLARI

Notlar:
   1) Bilgi mesajları Ģunlar olabilir:
   a. Banka seçimi
   b. Her Puan tipi için ayrı ayrı sorgu
   c. Kampanya / Ġndirim soruları
   2) Ödeme alma cevabı ile YN ÖKC iĢlemin EFT-POS tarafında onaylandığını
   anlamalıdır. Fakat EFT-POS tarafında iĢlem henüz kesinleĢmemiĢtir. EFT-POS
   tarafında EFT-POS resetlense bile bu bilgi kaybolmaz.
   3) YN ÖKC kendi tarafında fiĢ kesinleĢtikten sonra Kaydet mesajını gönderir. YN ÖKC
   bu mesajın içerisinde, kendi tarafında onaylı olan iĢlemlerin hepsinin listesini
   gönderir. Örneğin tek bir fiĢ için birden fazla banka ödemesi alınması durumunda
   (parçalı ödeme), bütün banka ödeme bilgileri bu mesajda gönderilir. EFT-POS bu
   listedeki tüm iĢlemleri onaylayıp kaydeder. YN ÖKC, EFT-POS tarafından bu iĢlemin
   yanıtını alana kadar bekler.
   4) Kaydet iĢlem akıĢı tamamlandıktan sonra, YN ÖKC FiĢ Yazdır mesajlarını gönderir.
   Bu mesajın içerisinde sadece bir tane banka FiĢi verisi bulunur. Bu tamamlandıktan
   sonra diğerleri gönderilir. EFT-POS bu mesajdaki yazdırma iĢlemlerini tamamlar.
   (Yazıcı Satır Yazdır mesajları ile ).
   5) YN ÖKC FiĢ Yazdır cevabını almadığı sürece FiĢ Yazdır iĢlemlerini tekrarlamalıdır.
   YN ÖKC iĢlem baĢında sliplerin YN ÖKC tarafında basılacağını ECR Options‟da
   belirtirse, EFT-POS Slip Yazdırma istek mesajlarını gönderir ve sliplerin YN ÖKC‟de
   basılmasını sağlar. YN ÖKC slipleri eksik alır ise, ek nüsha özelliği ile tekrar slipleri
   alabilir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
57

   GMP-3 SPESİFİKASYONLARI

  4.3.   Mesaj Açıklamaları
      Finansal mesajlar, mesaj tipini belirten tag den itibaren LRC değerine kadar olan veri
   Kenc ile Ģifreli olacak Ģekilde üretilmelidir.
      Mesajlarda bankacılık verisi bulunmuyor ise KHMAC doğrulama değeri üretilmesine
   ve mesaja veri doğrulama grubu (DF6F) eklenmesine gerek yoktur.
      Mesajlar bankacılık verisi( içermiyor ise bankacılık grubunun mesajlara eklenmesine
   gerek yoktur.
      Mesajların maksimum paket boyutu 8192 byte olmalıdır.
      YN ÖKC ile EFT-POS arasında kullanılan finansal mesajlarda, tutar bilgisi veya kritik
   öneme sahip her türlü veri bankacılık grubu altında olmalıdır.

  4.3.1. Ödeme Uygulaması (Banka) Seçimi
  Ödeme terminalinden gelen banka seçim listesinden bir bankanın, iĢyeri tarafından YN ÖKC
  üzerinden seçilmesine olanak sağlamak amacı ile kullanılan iĢlem tipidir.
  Mesaj içindeki tekrarlı blokların adedi, ilgili blok Tag‟inin uzunluğundan tespit edilebilir.
  Yukarıda kullanılan alanlar listesinde Tag‟leri ile birlikte yer alan bu alanların Tag bilgileri
  mesaj içinde yer almaz. Ancak alanların eĢleĢtirilebilmesi açısında açıklama alanına bu
  Tag‟ler yazılmıĢtır.

4.3.1.1.   İstek Mesajı
  Paket Örneği   Alan Adı
   XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   71   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   XX
   DF   EE   04   XX   Uygulama Listesi
   DF   EE   25   XX   Uygulama durumu
  Max
  16   DF   EE   42   XX   Uygulama priority
  kez
   DF   EE   06   XX   Uygulama Bkm Id
   DF   6F   24

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  58

   GMP-3 SPESİFİKASYONLARI

   HMAC Dogrulama
   DF   EF   0F   20
   Verisi
   XX   LRC

4.3.1.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8E   71   XX   Mesaj Tipi
   DF   02   0D
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   0D   02   A   A   ĠĢlem Cevap Kodu
   DF   6E   0B
   DF   EE   06   02   ##   ##   Seçilen Uygulama BKM ID
   DF   EE   42   01   ##   Seçilen Uygulama Priority
   DF   6F   24
   DF   EF   0F   20   HMAC Dogrulama Verisi
  XX   LRC

4.3.2. Ödeme Alma Mesajı
  Ödeme iĢleminin YN ÖKC tarafından bir ödeme aracına aktarılması ve ödeme iĢleminin
  tamamlanması amacı ile kullanılır.
  Mesaj içindeki tekrarlı blokların adedi, ilgili blok Tag‟inin uzunluğundan tespit edilebilir.
  Yukarıda kullanılan alanlar listesinde Tagleri ile birlikte yer alan bu alanların Tag bilgileri
  mesaj içinde yer almaz. Ancak alanların eĢleĢtirilebilmesi açısında açıklama alanına bu
  Tag‟ler yazılmıĢtır.

4.3.2.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   72   30   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  59

   GMP-3 SPESİFİKASYONLARI

   DF   6E   XX
   DF   EE   06   02   ##   ##   Acquirer ID
   DF   EE   08   15   Merchant ID (Opsiyonel)
   DF   EE   09   08   Terminal ID (Opsiyonel)
   DF   EE   02   01   ##   ĠĢlem Tipi
   DF   EE   03   01   ##   ĠĢlem Alt Tipi
   DF   EE   13   01   ##   Taksit Sayısı
   DF   EE   5A   02   Z No
   DF   EE   5B   03   FiĢ No
   DF   EE   5C   02   Ekü No
   DF   EE   22   08   ECR Options
   DF   EE   40   XX   ECR Uygulama Versiyonu
   DF   EE   0C   02   ##   ##   Kur Kodu
   Ondalık hanesi yeri
   DF   EE   0D   01   ##
   (TL için 02)
   DF   EE   0E   06   ##   ##   ##   ##   ##   ##   Toplam Tutar
   DF   6F   24
   DF   EF   0F   20   HMAC Dogrulama Verisi
  XX   LRC

4.3.2.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8E   72   82   XX   XX   Mesaj Tipi
   DF   02   07
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   6E   XX
   DF   EE   26   04   XX   XX   XX   XX   Sunucu Cevap Kodu
   DF   EE   27   02   A   A   EMV Cevap Kodu
   DF   EE   24   02   XX   XX   ĠĢlem Sonuç Bayrakları
   DF   EE   25   02   XX   XX   Uygulama Durum Bilgisi
   DF   EE   28   02   XX   XX   ĠĢlem Sonuç Mesajı
   DF   EE   29   02   XX   XX   Dahili Hata Kodu
   DF   EE   2A   XX   Dahili Hata Tanımı
   DF   EE   06   02   ##   ##   Acquirer ID

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  60

   GMP-3 SPESİFİKASYONLARI

   DF   EE   07   02   ##   ##   Issuer ID
   DF   EE   08   0F   Merchant ID
   DF   EE   09   08   Terminal ID
   DF   EE   0A   03   ##   ##   ##   Batch No
   DF   EE   0B   03   ##   ##   ##   STAN
   DF   EE   0C   02   ##   ##   Kur Kodu
   DF   EE   0D   01   ##   Ondalık Hanesi Yeri
   DF   EE   0E   06   ##   ##   ##   ##   ##   ##   Toplam Tutar
   DF   EE   0F   01   ##   Kart Tipi
   DF   EE   10   19   Kart No
   DF   EE   5D   20   Hash‟lenmiĢ Kart No
   DF   EE   11   03   ##   ##   ##   ĠĢlem Tarihi
   DF   EE   12   03   ##   ##   ##   ĠĢlem Saati
   DF   EE   13   01   ##   Taksit Sayısı
   DF   EE   48   XX   Puan Bilgileri
   ##   ##   ##   ##   ##   ##   Kazanılan Puan
   Max   ##   ##   ##   ##   ##   ##   Harcanan Puan
   6
   kez   ##   ##   ##   ##   ##   ##   Kullanılabilir Puan
   XX   Puan tanımı
   DF   EE   49   XX   Kullanılan indirim bilgileri
   Max   ##   ##   ##   ##   ##   ##   Kullanılan indirim tutarı
   6
   kez   XX   Kullanılan indirim tanımı
   DF   EE   1D   06   $   $   $   $   $   $   Otorizasyon Kodu
   DF   EE   30   12   A   Referans Numarası (RRN)
   DF   EE   33   XX   A   ĠĢlem Referans Numarası
   DF   6F   24
   DF   EF   0F   20   HMAC Dogrulama Verisi
  XX   LRC

  4.3.3. Yazıcı Satır Yazdır MesajlaĢmaları

4.3.3.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   73   XX   Mesaj Tipi

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  61

   GMP-3 SPESİFİKASYONLARI

   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   XX
   DF   EE   1E   01   #   Slip Tipi
   DF   EE   1F   01   $   Son Slip Blok
   DF   EE   20   01   ##   Slip Blok Numarası
   DF   EE   21   82   XX   XX   Slip Bloğu
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
XX   LRC

Slip mesajı YN ÖKC printer‟ının EFT-POS tarafından kullanılmasını sağlar. EFT-POS‟tan
gönderilen printer verisi aynı zamanda format verisi beraber gönderilmelidir. Bu veri YN
ÖKC tarafından iĢlenerek istenilen biçimde çıktı alınmasına imkân tanır. Printer‟dan çıktısı
alınacak her bir satır ilgili format byte‟lar satır verisinin önünde olacak Ģekilde YN ÖKC‟ye
gönderilir. Format verisi 16 bit uzunlukludur.
// Printer option definition
MEDIUM: 0x0000
LARGE: 0x0001
SMALL: 0x0002
BOLD : 0x0008
CENTER: 0x0010
RIGHT: 0x0020
INVERTED:0x0040
GRAPHIC: 0x0080
BARCODE: 0x0200

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
62

   GMP-3 SPESİFİKASYONLARI

  4.3.4. Ek Nüsha Al
  Son yapılan iĢleme ait sliplerin tekrar basılması için kullanılır.

4.3.4.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   74   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   XX
   DF   EE   5A   02   ##   ##   Z No
   DF   EE   5B   03   ##   ##   ##   F No
   DF   EE   5C   02   ##   ##   Ekü No
   DF   EE   2B   XX   ĠĢlem EĢsiz Numara Listesi
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

4.3.4.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8E   F4   82   XX   XX   Mesaj Tipi
   DF   02   0D
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   0D   02   A   A   ĠĢlem Cevap Kodu
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

  4.3.5. Günsonu BaĢlatma Mesajı
  Bu mesajın arkasından günsonu slipleri için slip mesajlaĢmaları gelir.
  Tüm uygulamalarda günsonu tamamlanmıĢsa onay cevap kodu dönülür.

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  63

   GMP-3 SPESİFİKASYONLARI

  BaĢarısız günsonlarına iliĢkin cevap kodu red olarak dönülür.
  Tüm günsonları onaylanmamıĢsa da günsonu slip mesajlaĢmalarına geçilebilir.

4.3.5.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   75   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   XX
   DF   EE   06   02   ##   ##   Acquirer ID
   DF   EE   22   08   ECR Options
   DF   EE   23   02   ##   ##   Günsonu Timeout Süresi
   Max iletiĢim buffer
   DF   EE   45   02   ##   ##
   uzunlugu
   DF   EE   40   XX   ECR Uygulama Versiyonu
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

4.3.5.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
   XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8E   75   XX   Mesaj Tipi
   DF   02   07
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   6E   XX
   DF   EE   24   02   XX   XX   ĠĢlem Sonuç Bayrakları
   DF   EE   25   02   XX   XX   Uygulama Durum Bilgisi
   DF   EE   26   04   XX   XX   XX   XX   Sunucu Cevap Kodu
   DF   EE   28   02   XX   XX   ĠĢlem Sonuç Mesajı
   DF   EE   29   02   XX   XX   Dahili Hata Kodu
   DF   EE   2A   XX   Dahili Hata Tanımı

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  64

   GMP-3 SPESİFİKASYONLARI

   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
   XX   LRC

  4.3.6. Bakım BaĢlat Mesajı
  Bu mesaj ile birlikte ilgili terminal üzerindeki banka uygulamasının çeĢitli görevleri yerine
  getirmesi sağlanmaktadır. Ġlgili komutlar alt mesaj tipi ile aktarılmaktadır.
      Uzaktan yükleme
      Parametre yükleme
  Bu mesaj ile birlikte ilgili banka uygulaması parametre yüklemeye çıkacaktır. Parametresine
  bağlı olarak tek bir banka ya da terminal üzerinde yüklü olan bütün bankalar parametre
  yüklemeye çıkabilir. DönüĢ değerinde ise terminal bankaların parametre yükleme iĢlemlerini
  baĢarılı ya da baĢarısız olduğunu liste Ģeklinde paylaĢır.
      Ġlk kurulum parametrelerinin alınması
      Ġlk kurulum bilgilerinin set edilmesi
      HerĢeyi sil – (Hafıza sil)
      Batch Sil

4.3.6.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   76   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   XX
   DF   EE   06   02   ##   ##   Acquirer ID
   DF   EE   02   01   ##   ĠĢlem Tipi
   DF   EE   08   15   Merchant ID (Opsiyonel)
   DF   EE   09   08   Terminal ID (Opsiyonel)
   DF   EE   02   01   ##   ĠĢlem Tipi (Opsiyonel)
   Ġlk Kurulum Parametre Bloğu
   DF   EE   2C   XX   ##
   (Opsiyonel)

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  65

   GMP-3 SPESİFİKASYONLARI

   DF   EE   40   XX   ECR Uygulama Versiyonu
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

4.3.6.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
   XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8E   76   82   XX   XX   Mesaj Tipi
   DF   02   0D
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   0D   02   A   A   ĠĢlem Cevap Kodu
   DF   6E   XX
   DF   EE   24   02   XX   XX   ĠĢlem Sonuç Bayrakları
   DF   EE   25   02   XX   XX   Uygulama Durum Bilgisi
   DF   EE   26   04   XX   XX   XX   XX   Sunucu Cevap Kodu
   DF   EE   28   02   XX   XX   ĠĢlem Sonuç Mesajı
   DF   EE   29   02   XX   XX   Dahili Hata Kodu
   DF   EE   2A   XX   Dahili Hata Tanımı
   DF   EE   06   02   ##   ##   Acquirer ID
   Ġlk Kurulum Parametre
   DF   EE   2C   XX   ##
   Bloğu (Opsiyonel)
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
   XX   LRC

  4.3.7. Bilgi Sorgu Mesajı
  Bu mesaj ile birlikte ilgili hem terminal hem de YN ÖKC üzerindeki bazı bilgileri
  sorgulanması sağlanmaktadır. Ġlgili komutlar alt mesaj tipi ile aktarılmaktadır.
  Alt mesajlar:
      Uygulama anlık durumlarının sorgulanması (Parametre Var / Yok vb.)
      Terminal üzerinde yapılan son kayıtlı iĢlemin sorgulanması (YN ÖKC tarafına
   ulaĢmamıĢ bir iĢlem sonucunun daha sonra tekrar sorgulanması)
      SatıĢ iĢlemi sırasında çeĢitli loyalty puan tiplerinin sorgulanması
      Karta özel indirim ya da kampanyaların anlık sorgulanması

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  66

   GMP-3 SPESİFİKASYONLARI

4.3.7.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   79   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   05
   Sorgu tipine göre geri dönüĢ
   DF   EE   02   01   ##
   verileri alınır.
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

4.3.7.2.   Cevap Mesajı
 Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
  FF   8E   79   XX   Mesaj Tipi
   DF   02   0D
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   0D   02   A   A   ĠĢlem Cevap Kodu
   DF   6E   XX
   Uygulama Durum Bilgisi
   DF   EE   25   02   XX   XX
   (Opsiyonel)
   DF   EE   48   XX   Puan Bilgileri (Opsiyonel)
   DF   EE   15   06   ##   ##   ##   Kazanılan Puan (DFEE15)
   Max
   DF   EE   16   06   ##   ##   ##   Harcanan Puan (DFEE16)
   6
   DF   EE   14   06   ##   ##   ##   Kullanılabilir Puan (DFEE14)
   kez
   DF   EE   17   15   Puan tanimi (DFEE17)
   Kullanilan indirim bilgileri
   DF   EE   49   XX
   (Opsiyonel)
   Kullanilan indirim tutari
   Max   DF   EE   18   06   ##   ##   ##   ##   ##   ##
   (DFEE18)

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  67

   GMP-3 SPESİFİKASYONLARI

   6   Kullanılan indirim tanimi
   DF   EE   19   15
   kez   (DFEE19)
   ECR‟daki son iĢlem bilgisi
   DF   EE   43   XX
   (Opsiyonel)
   DF   EE   5A   02   Z No
   DF   EE   5B   03   FiĢ No
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

  4.3.8. Bilgilendirme Mesajı
  Bu mesaj ile birlikte ödeme uygulaması üzerindeki akıĢların YN ÖKC‟ye bildirilmesi
  sağlanmaktadır. Böylelikle YN ÖKC ekranında da ödeme uygulamasının hangi aĢamada
  olduğu izlenebilir.

4.3.8.1.   İstek Mesajı
  Paket Örneği   Alan Adı
   XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   7F   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   06
   DF   EE   44   02   ##   ##   Ödeme uygulaması adım bilgileri
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
   XX   LRC

  4.3.9. Kaydet Mesajı
  Bu mesaj ile YN ÖKC kendi tarafında onaylı olan tüm iĢlemlerin listesini gönderir.

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  68

   GMP-3 SPESİFİKASYONLARI

4.3.9.1.   İstek Mesajı
  ĠĢlem eĢsiz numara listesi alanı uzunluğu 17‟nin katları olacak Ģekilde belirlenmiĢtir.
  Maksimum 24 adede kadar veri alanı tekrarlanmak sureti ile gönderilebilir. Mesaj içinde
  sadece veri alanı tekrarlanacaktır.

  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   7B   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   XX
   DF   EE   5A   02   Z No
   Ġlk FiĢ No
   YN ÖKC, reset alıp yeni fiĢ
   DF   EE   5F   03   baĢlatmıĢ ise ilk fiĢ numarası da
   gönderilir. Ġlk fiĢ no ve FiĢ no aynı
   değer de olabilir
   DF   EE   5B   03   FiĢ No
   DF   EE   5C   02   Ekü No
   DF   EE   22   08   ECR Options
   ĠĢlem EĢsiz Numara Listesi
   Bu iĢlemde yapılan tüm parçalı
   Maksimum   ödeme ve iptallerin hepsi için
   24 adede   gelmelidir.
   kadar   DF   EE   2B   82   XX   XX   {[„V‟ veya „S‟ satis veya
   tekrarlanan   iptal][BKMID- 2bcd][TERMID-
   veri alanı   8ascii][BATCH-3bcd][STAN-
   3bcd]……} n adet (Max
   24)gonderilebilir
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

4.3.9.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  69

   GMP-3 SPESİFİKASYONLARI

   FF   8E   7B   XX   Mesaj Tipi
   DF   02   06
   DF   82   0D   02   A   A   ĠĢlem Cevap Kodu
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

  4.3.10. FiĢ Yazdır Mesajı
  Bu mesaj ile YN ÖKC, kendi tarafında onaylı olan tüm iĢlemlerin banka POS sliplerinin
  yazdırılmasını sağlar.

4.3.10.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   7E   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   XX
   DF   EE   5A   02   Z No
   DF   EE   5B   03   FiĢ No
   DF   EE   5C   02   Ekü No
   Max iletiĢim buffer
   DF   EE   45   02   ##   ##
   uzunluğu
   DF   EE   22   08   ECR Options
   ECR Font Tipleri
   DF   EE   41   08   ##   ##   ##
   Or: [DFEE4103122448]
   ĠĢlem eĢsiz numarası
   [„V‟ veya „S‟ satıĢ veya
   DF   EE   2B   XX   iptal] [BKMID-
   2bcd][TERMID-
   8ascii][BATCH-
   3bcd][STAN-3bcd]
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  70

   GMP-3 SPESİFİKASYONLARI

4.3.10.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8E   7E   XX   Mesaj Tipi
   DF   02   06
   DF   82   0D   02   A   A   ĠĢlem Cevap Kodu
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

  4.3.11. Ġptal Mesajı
  Bu mesaj ile banka uygulamalarında önceden yapılmıĢ bir satıĢın iptali gerçekleĢtirilir.

4.3.11.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   77   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   XX
   DF   EE   06   02   ##   ##   Acquirer ID
   DF   EE   22   08   ECR Options
   DF   EE   08   15   Merchant ID (Opsiyonel)
   DF   EE   09   08   Terminal ID (Opsiyonel)
   DF   EE   0A   03   ##   ##   ##   Batch No
   DF   EE   0B   03   ##   ##   ##   STAN
   DF   EE   5A   02   Z No
   DF   EE   5B   03   FiĢ No
   DF   EE   5C   02   Ekü No
   DF   EE   40   XX   ECR Uygulama Versiyonu
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  71

   GMP-3 SPESİFİKASYONLARI

  XX   LRC

4.3.11.2.   Cevap Mesajı
  Paket Örneği   Alan Adı

  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
  FF   8E   77   XX   Mesaj Tipi
   DF   02   07
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   6E   XX
   DF   EE   24   02   XX   XX   ĠĢlem Sonuç Bayrakları
   DF   EE   25   02   XX   XX   Uygulama Durum Bilgisi
   DF   EE   26   04   XX   XX   XX   XX   Sunucu Cevap Kodu
   DF   EE   28   02   XX   XX   ĠĢlem Sonuç Mesajı
   DF   EE   29   02   XX   XX   Dahili Hata Kodu
   DF   EE   2A   XX   Dahili Hata Tanımı
   DF   EE   0A   03   ##   ##   ##   Batch No
   DF   EE   0B   03   ##   ##   ##   STAN
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

  4.3.12. FiĢ BaĢlığı Yazdırıldı
  YN ÖKC FiĢ baĢlığında, fiĢ numarası yazdırıldığında bankacılık uygulamalarına mali fiĢin
  baĢladığını bildirmek için kullanılır.

4.3.12.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
  FF   8A   7C   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  72

   GMP-3 SPESİFİKASYONLARI

   DF   6E   1A
   DF   EE   5B   03   FiĢ No
   DF   EE   5C   02   Ekü No
   DF   EE   5A   02   Z No
   Desteklenen Font tipleri
   [Small -Medium -Large]
   [1bcd - 1 bcd - 1 bcd]
   DF   EE   41   03   ##   ##   ##
   Ör: 48-24-12 gibi
   Bu değerler 1 satırda çıkacak
   karakter sayısıdır.
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

4.3.12.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
  FF   8E   FB   XX   Mesaj Tipi
   DF   02   06
   DF   82   0D   02   A   A   ĠĢlem Cevap Kodu
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

  4.3.13. Banka Listesi Ġsteği
  YN ÖKC istediği zaman EFT-POS üzerindeki banka listesini alır.

4.3.13.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
  FF   8A   7D   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6F   24

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  73

   GMP-3 SPESİFİKASYONLARI

   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

4.3.13.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8E   7D   XX   Mesaj Tipi
   DF   02   06
   DF   82   0D   02   A   A   ĠĢlem Cevap Kodu
   DF   6E   XX
   DF   EE   04   XX   Uygulama Listesi
   Max   DF   EE   25   XX   Uygulama durumu (DFEE25)
   16
   Kez   DF   EE   06   XX   Uygulama Bkm Id (DFEE06)
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

  4.3.14. Ġade Mesajı
  Bu mesaj ile banka uygulamalarında önceden yapılmıĢ bir satıĢın iadesi gerçekleĢtirilir.

4.3.14.1.   İstek Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
  FF   8A   78   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   XX
   DF   EE   06   02   ##   ##   Acquirer ID
   DF   EE   22   08   ECR Options
   DF   EE   02   01   ##   ĠĢlem Tipi
   DF   EE   08   15   Merchant ID (Opsiyonel)

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  74

   GMP-3 SPESİFİKASYONLARI

   DF   EE   09   08   Terminal ID (Opsiyonel)
   DF   EE   03   01   ##   ĠĢlem Alt Tipi (Opsiyonel)
   DF   EE   0E   06   ##   ##   ##   ##   ##   ##   Toplam Tutar
   DF   EE   13   01   ##   Taksit Sayısı
   DF   EE   1D   06   $   $   $   $   $   $   Otorizasyon Kodu
   DF   EE   30   12   A   Referans Numarası (RRN)
   Orjinal ĠĢlem Tarih ve
   DF   EE   31   12   A
   Saati
   DF   EE   32   01   ##   Orjinal ĠĢlem Tipi
   DF   EE   33   XX   A   ĠĢlem Referans Numarası
   DF   EE   48   XX   Puan Bilgileri
   DF   EE   15   06   ##   ##   Kazanılan Puan (DFEE15)
   Max   DF   EE   16   06   ##   ##   Harcanan Puan (DFEE16)
   6   Kullanılabilir Puan
   kez   DF   EE   14   06   ##   ##
   (DFEE14)
   DF   EE   17   15   Puan tanımı (DFEE17)
   DF   EE   0C   02   ##   ##   Kur Kodu
   DF   EE   0D   01   ##   Ondalık Hanesi Yeri
   DF   EE   5A   02   Z No
   DF   EE   5B   03   FiĢ No
   DF   EE   5C   02   Ekü No
   DF   EE   40   XX   ECR Uygulama Versiyonu
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

4.3.14.2.   Cevap Mesajı
  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8E   78   XX   Mesaj Tipi
   DF   02   07
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   6E   XX
   DF   EE   24   02   XX   XX   ĠĢlem Sonuç Bayrakları
   DF   EE   25   02   XX   XX   Uygulama Durum Bilgisi

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  75

   GMP-3 SPESİFİKASYONLARI

   DF   EE   26   04   XX   XX   XX   XX   Sunucu Cevap Kodu
   DF   EE   28   02   XX   XX   ĠĢlem Sonuç Mesajı
   DF   EE   29   02   XX   XX   Dahili Hata Kodu
   DF   EE   2A   XX   Dahili Hata Tanımı
   DF   EE   0A   03   ##   ##   ##   Batch No
   DF   EE   0B   03   ##   ##   ##   STAN
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

  4.3.15. ĠletiĢim Paketi Yönlendir Mesajı
      Bu mesajı ile EFT- POS‟un banka ile iletiĢimi yazarkasa üzerinden gerçekleĢtirilir.
      Bu mesaj YN ÖKC‟ye, sadece kablolu bağlantı üzerinden ve YN ÖKC ile eĢleĢmiĢ bir
   EFT-POS cihazı tarafından gönderilir.
      Ġlgili banka verisi mesaj ile birlikte YN ÖKC‟nin kayıtlı olduğu TSM üzerinden
   bankaya iletilir.
      Banka‟dan dönen cevap mesajı ise aynı Ģekilde TSM üzerinden YN ÖKC‟ye ve
   buradanda EFT-POS cihazına iletir.
      ĠletiĢim Paketi yönlendirme mesajı ile bankaya iletilecek her türlü mesaj TSM
   üzerinden bankaya iletilmelidir.

4.3.15.1.   İstek Mesaj Alanları

  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8A   7A   XX   Mesaj Tipi
   DF   02   15
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   82   09   03   ##   ##   ##   Lokal Tarih
   DF   82   0A   03   ##   ##   ##   Lokal Saat
   DF   6E   XX
   DF   EE   39   01   ##   HaberleĢme Len Formatı
   DF   EE   36   XX   Gönderilen Banka Verisi
   DF   6F   24

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  76

   GMP-3 SPESİFİKASYONLARI

   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

4.3.15.2.   Cevap Mesaj Alanları

  Paket Örneği   Alan Adı
  XX   XX   Uzunluk
   $   $   $   $   $   $   $   $   $   $   $   $   Terminal Seri No
   FF   8E   7E   XX   Mesaj Tipi
   DF   02   07
   DF   82   08   03   ##   ##   ##   ĠĢlem Sıra Numarası
   DF   6E   XX
   DF   EE   37   XX   Alınan Banka Verisi
   DF   EE   35   02   ##   ##   HaberleĢme Durum Kodu
   DF   6F   24
   DF   EF   0F   20   HMAC Doğrulama Verisi
  XX   LRC

  4.4.   EFT-POS ĠĢlemlerinin ÖKC TSM Merkezi Üzerinden Yönlendirilmesi
  Bu bir mesaj tipi olmayıp EFT POS özellikli YN ÖKC‟ler veya harici EFT-POS cihazları
  üzerinden gelen mesajların (banka vb kuruluşlara ilişkin ödeme onayı provizyon işlemlerine
  ilişkin mesajların, mükellefin söz konusu mesajları ÖKC TSM Merkezi üzerinden olmaksızın,
  doğrudan   banka   vb.   kuruluşlara   ait   bilgi   sistemleri   ile   iletişim   sağlanarak
  gerçekleştirilmesine ilişkin yazılı talebinin bulunmadığı durumlarda: ödeme onayı provizyon
  mesajları hariç), ilgili üye iĢyeri anlaĢması yapan kuruluĢlara ve katma değerli hizmet
  sistemlerine iletilmesinde ÖKC TSM Merkezi sorumluluğunda olan minimum kontrollerin ve
  yönlendirmenin yapılabilmesi için gerekli alanların bir baĢlık (header) Ģeklinde mesaj baĢına
  eklenebilmesinden ibarettir. Söz konusu baĢlık (header) alanlarının mesaj baĢlığına eklenmesi
  zorunlu olmayıp, ÖKC TSM Merkezlerinden beklenen temel fonksiyonların yerine getirilmesi
  Ģartıyla ilgili ÖKC firmasının isteğine bağlı bulunmaktadır.

  Mesaj baĢına header(baĢlık) eklenmesinin tercih edilmesi halinde; EFT-POS özellikli YN
  ÖKC veya EFT-POS cihazı, üye iĢyeri anlaĢması yapan kuruluĢlara ve katma değerli hizmet

  YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
  77

   GMP-3 SPESİFİKASYONLARI

sistemlerine gönderilecek mesajın baĢına aĢağıda anlatılan baĢlık (header) bölümünü eklenir.
Banka vb. üye iĢyeri anlaĢması yapan kuruluĢlardan ÖKC TSM Merkezine gönderilen cevap
mesajlarına header eklenmesine gerek yoktur.

Üye iĢyeri anlaĢması yapan kuruluĢlara ve katma değerli hizmet sistemlerinden gelen mesaj
(banka vb kuruluşlara ilişkin ödeme onayı provizyon işlemlerine ilişkin mesajların, mükellefin
söz konusu mesajları ÖKC TSM Merkezi üzerinden olmaksızın, doğrudan banka vb.
kuruluşlara ait bilgi sistemleri ile iletişim sağlanarak gerçekleştirilmesine ilişkin yazılı
talebinin bulunmadığı durumlarda, ödeme onayı provizyon mesajları hariç) ÖKC TSM
Merkezi tarafından alınır, mesaj üzerinde gerekli kontroller yapıldıktan sonra EFT POS
özellikli YN ÖKC‟ye veya EFT-POS‟a gönderilir.

Bu iĢlemin amacı, tüm haberleĢme iĢlemlerinde ÖKC TSM Merkezinin kontrolünün
yapılmasını ve ÖKC üreticisi firmadan bağımsız bir uygulama ve parametre yükleme iĢlemini
engellemektir. Bu mesajlarda uygulama yükleme mesajı gören ÖKC üreticisi firma, ancak YN
ÖKC‟ler ile uyumlu olan uygulamaların yüklenmesine izin vermelidir.

4.4.1. Mesaj Yapısı
Alan Adı   Veri Tipi   Sabit Uzunluk   Açıklama
Hex Uzunluk   Binary   2
Header Versiyon   ASCII   4   V001,V003,V004 gibi...
TPDU   Binary   5
ÖKC Seri Numarası   ASCII   12
EFT-POS Seri Numarası   ASCII   15
EFT-POS Yazılım   ASCII   8
Sürüm No
Lisans No   ASCII   20
ĠĢlem Tipi   Binary   1
   Ġlk 4 bit Finansal, Finansal iptal, Uygulama
   yükleme, Parametre yükleme iĢlemini
   belirtecek.
   Son 4 bit ise Kredi Kartı ve Banka Kartı
   iĢlemini belirtecek.
   0001 0001 : Finansal | Banka Kartı

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
78

   GMP-3 SPESİFİKASYONLARI

   0010 0010 : Finansal iptal | Kredi Kartı

   0001   Finansal   0001   Banka Kartı
   0010   Finansal Ġptal   0010   Kredi Kartı
   Uygulama
   0100   0100
   yükleme
   Parametre
   1000   1000
   yükleme

ĠĢlem Tarihi   BCD   3   YYAAGG
ĠĢlem Saati   BCD   3   HHMMSS
Ekü No   BCD   2
Z Sayaç No   BCD   2
FiĢ Sıra Numarası   BCD   3
Mesaj   Binary   ..   Ödeme kuruluĢuna gönderilecek olan mesaj

4.4.2. ÖKC TSM Merkezinde Yapılacak Kontroller
Harici EFT-POS (Akıllı Pinpad dahil) cihazlarının (veya EFT-POS özellikli YN ÖKC‟lerin)
banka sunucuları ile haberleĢmesi esnasında harici EFT-POS cihazı (veya EFT POS özellikli
YN ÖKC) tarafından bankacılık kural ve protokollerine göre hazırlanan banka verileri ÖKC
TSM Merkezi üzerinden gönderimi esnasında (banka vb kuruluşlara ilişkin ödeme onayı
provizyon işlemlerine ilişkin mesajların, mükellefin söz konusu mesajları ÖKC TSM Merkezi
üzerinden olmaksızın, doğrudan banka vb. kuruluşlara ait bilgi sistemleri ile iletişim
sağlanarak gerçekleştirilmesine ilişkin yazılı talebinin bulunmadığı durumlarda, ödeme onayı
provizyon mesajları hariç) Teknik Kılavuzlar ve TSM Kılavuzunun aĢağıda belirtilen
maddeleri gereği harici EFT-POS cihazının veya EFT-POS özellikli YN ÖKC‟nin ÖKC TSM
Merkezi üzerinde bir iz bırakması gerekmektedir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
79

   GMP-3 SPESİFİKASYONLARI

Harici EFT-POS cihazı veya EFT-POS özellikli YN ÖKC tarafından oluĢturulan hassas
bankacılık verilerine ÖKC TSM Merkezi tarafından herhangi bir eriĢim ve müdahale söz
konusu olmayacaktır.

Teknik kılavuzların 12 nolu EriĢim Kontrolü Maddesinin;

   1) B bendinde:
“ YN ÖKC GMP Mesajı Ağ (network) İletim Seviyesi, ÖKC TSM Merkezinde sonlandırılacak
olup, GMP Mesajı üzerinde gerekli kontroller yapıldıktan sonra GİB Bilgi Sistemine GMP
Mesaj formatında iletilecektir.”
   2) C bendinde:
“ YN ÖKC’lere parametre, yazılım yükleme ve ihtiyaç duyulan diğer işlemler, GMP
dokümanlarında tanımlanan algoritma ve protokollerle güvenli kanallar üzerinden
yüklenecektir.”
   3) Ç bendinde:
“Üye İşyeri Anlaşması Yapan Kuruluşlar da dahil olmak üzere YN ÖKC'ler üzerinde çalışan
tüm uygulamalar ÖKC TSM Merkezi üzerinden YN ÖKC'lere bağlanacaktır. Üye İşyeri
Anlaşması Yapan Kuruluşun yetkilendireceği kişi veya kurumlar EFT-POS özelliği olan YN
ÖKC’lere, bankacılık uygulamaları ve bunlara ilişkin parametre, anahtar yazılım yükleme ve
ihtiyaç duyulan diğer işlemleri yerine getirmek için taleplerini ÖKC TSM Merkezlerine
bildireceklerdir. Bu işlemler ÖKC TSM Merkezleri aracılığıyla gerçekleştirilecektir.   YN
ÖKC’lerde oluşabilecek sorunlardan (sahada yaşanacak cihaz ya da tüm uygulamalardaki
manipülasyonlar, alınan ödeme ile kesilen mali fiş mutabakatsızlıkları, fonksiyonel arızalar,
usulsüz banka/sadakat uygulama anahtar yüklemeleri, saha operasyonel sıkıntılar vb.) ÖKC
üreticileri sorumludur.”
   4) D bendinde:
“ YN ÖKC'lerin yaşam döngüsünün (Terminal ve Mesaj Yönetim Sistemi) ve ÖKC TSM
Merkezi donanım ve yazılımlarının yönetimi, yetki ve sorumluluğu ÖKC üreticilerindedir.”

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
80

   GMP-3 SPESİFİKASYONLARI

Ayrıca TSM Kılavuzu‟nun 13 nolu “Denetim Ġzlerinin OluĢturulması” Maddesinin
1. Fıkrasında:
“ÖKC TSM Merkezleri, GİB   ÖKC Mesajlarının yönetildiği sistemlere ve yazılımlara
gerçekleştirilen mantıksal veya fiziksel erişimlere, işlem altyapısını kullanan yetkisiz erişim
teşebbüslerine ilişkin etkin bir denetim izi mekanizması tesis eder.”
denilmektedir.
Bu maddeler gereği ÖKC TSM Merkezi kendisine bağlanan tüm YN ÖKC‟lerden gelen
iĢlemlerde kendisine bağlanan cihazın denetimini yapmak, yapılan iĢlemin tekilliğini
sağlamak, yapılabilecek türlü atakları engellemek, YN ÖKC‟lerin üzerindeki yazılımın TSM
Merkezi kontrolü dıĢında değiĢtirilemez ve manipüle edilemez olmasını sağlamak
durumundadır. Bu sebeple kendisine bağlanan harici EFT-POS cihazlarının veya EFT-POS
özellikli YN ÖKC‟lerin üzerinden gelen mesajların (banka vb kuruluĢlara iliĢkin ödeme onayı
provizyon iĢlemlerine iliĢkin mesajların, mükellefin söz konusu mesajları ÖKC TSM Merkezi
üzerinden olmaksızın, doğrudan banka vb. kuruluĢlara ait bilgi sistemleri ile iletiĢim
sağlanarak gerçekleĢtirilmesine iliĢkin yazılı talebinin bulunmadığı durumlarda: ödeme onayı
provizyon mesajları hariç) denetimlerini yapmak ve bu denetimlere iliĢkin kayıt tutmak da
ÖKC TSM Merkezinin sorumlulukları arasına girmektedir.

ÖKC TSM Merkezinin, harici EFT-POS cihazlarının veya EFT-POS özellikli YN ÖKC‟lerin
göndermiĢ olduğu ve üye iĢyeri anlaĢması yapan kuruluĢlar ile katma değerli hizmet
sistemlerine yönlendirileceği iĢlemler üzerinde kontrollerini gerçekleĢtirebilmesi amacı ile
bölüm 4.4.1‟de verilen baĢlık yapısı harici EFT-POS cihazlarından veya EFT-POS özellikli
YN ÖKC‟lerden gönderilen mesajın baĢlık alanna eklenerek gönderilebilir. Bu baĢlık alanı
hem EFT-POS cihazının veya EFT-POS özellikli YN ÖKC‟lerin bilgilerini içerdiği gibi, bağlı
bulunduğu YN ÖKC‟ye ait mali sicil numarası ve iĢlemi tekilleĢtirmek ve mali kayıt ile
iliĢkilendirmek amacı ile kullanılabilecek olan alanları da içermektedir.
Bu noktada ÖKC TSM Merkezi tarafından yapılması gereken kontroller Ģu Ģekildedir:
   1. EFT-POS mesajı görüntüsü ile üye iĢyeri anlaĢması yapan kuruluĢlara ve katma
   değerli hizmet sistemlerine yapılabilecek ve mesaj yapısı uygun olmayan paket
   gönderimi ile yapılan ataklar engellenmelidir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
81

   GMP-3 SPESİFİKASYONLARI

   2. BaĢlık alanının harici EFT-POS cihazından veya EFT-POS özellikli YN ÖKC‟den
   değiĢtirilmeden ve sağlıklı bir Ģekilde ÖKC TSM Merkezine iletilmesinden ve ÖKC
   TSM Merkezinde kontrol edilmesinden ÖKC TSM Merkezleri sorumludur.
   Dolayısıyla bu baĢlık alanının ne Ģekilde bir değiĢmezlik kontrolü ile gönderileceği
   konusu EFT-POS üreticisi veya EFT-POS özellikli ÖKC üreticisi firma ile ÖKC TSM
   Merkezi arasındaki anlaĢmaya bırakılmıĢtır.
   3. Harici EFT-POS cihazının veya EFT-POS özellikli YN ÖKC‟nin kendi üzerinden
   geçmesine izin verilen cihazlardan biri olup olmadığını denetlemelidir.
   4. Harici EFT-POS cihazının eĢleĢtirilmiĢ olduğu YN ÖKC ile bağlı bulunduğu ve bu
   cihaz üzerinde iĢlemin gerçekleĢtirildiği kontrol edilmelidir.
   5. ÖKC‟ye uygulama yükleme ve parametre yükleme iĢlemleri sadece ÖKC TSM
   Merkezi önceden bilgilendirildiği durumda izin verilmesi gereken iĢlemlerdendir. Bu
   iĢlemler ile yapılabilecek bir değiĢiklikten doğan eksik bildirim durumlarından ÖKC
   üreticisi firma sorumlu olacağına göre, ÖKC TSM Merkezinin bu eĢleĢtirme iĢlemleri
   üzerinde kontrollerini yapması gereklidir.
   6. YN ÖKC üzerinden geçen iĢlemler ile harici EFT-POS cihazı üzerinden geçen
   iĢlemlerin eĢleĢtirilebilmesi amacı ile baĢlık alanında yer alan tarih ve zaman bilgileri
   ile EKÜ kaydına iliĢkin bilgiler ÖKC TSM Merkezi tarafından saklanabilir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
82

   GMP-3 SPESİFİKASYONLARI

V- BEġĠNCĠ  BÖLÜM:   HARĠCĠ   CĠHAZ
  EġLEġTĠRME- TANIMLANDIRMA SÜRECĠ:

5. HARĠCĠ   CĠHAZ   EġLEġTĠRME   –   TANIMLANDIRMA
   PRENSĠPLERĠ

5.1. Tübitak Onayına Tabi EĢleĢtirmeler

GMP-3 protokolüne göre YN ÖKC‟ler ile eĢleĢtirilmesi gereken banka vb. kuruluĢlara ait
EFT-POS cihazlarının (Akıllı Pinpad cihazları dahil) YN ÖKC ile eĢleĢtirilebilmesi, YN
ÖKC‟nin bir EFT-POS cihazı ile eĢleĢtirme kabiliyetine haiz olduğunun Tübitak testlerinden
geçmesi Ģartıyla, mümkündür.

EĢleĢtirme adımları bu protokolde belirtilen kurallara ( Bölüm 3.2. / Tablo:1 YN ÖKC-
Harici Cihaz EĢleĢtirme Adımları) göre ÖKC üreticisi firmalar tarafından veya cihaz
üzerinde gerekli yazılımsal geliĢtirmeler yapılması Ģartıyla kullanıcı(mükellef) düzeyinde
gerçekleĢtirilmesi zorunludur.

5.2. Tübitak Onayı Zorunlu Olmayan EĢleĢtirme ve Tanımlandırmalar
Bu protokolün 5.1. bölümünde belirtilen cihazlar dıĢında kalan;   cihazların veya harici
sistemlere ait donanım ve yazılımların, TÜBĠTAK testlerine tabi tutulma zorunluluğu
olmadan ÖKC üreticisi firmaların sorumluluğu altında bu protokolde belirtilen eĢleĢtirme
adımları (Bölüm 3.2, 3.3, Tablo:1 YN ÖKC-Harici Cihaz EĢleĢtirme Adımları)
çerçevesinde eĢleĢtirilmesi, akıllı olmayan donanımların ise aĢağıdaki Tablo 3‟te belirtilen
tanımlandırma tablosuna göre, YN ÖKC üreticisinin Yetkili personeli tarafından YN ÖKC‟ye
tanımlandırılması gerekmektedir. YN ÖKC„ ye, YN ÖKC üreticisinin yetkilendirmediği hiç
bir harici cihaz bağlanmamalıdır.

Tablo 3: Örnek Harici Cihaz Tanımlama Tablosu
*Harici Cihaz Seri Numarası   ASCII(16)   HARICICIHAZ_1
Harici Cihaz Markası   ASCII(20)   URETICI_A

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
83

   GMP-3 SPESİFİKASYONLARI

Harici Cihaz Modeli   ASCII(20)   XXX
Donanım Sürümü   ASCII(50)   V1.2 opsiyon 2SAM opsiyon PSTN opsiyon NFC
Yazılım Sürümü   ASCII(50)   OS:1.2.3 Bootloader: 1.4.2 Kernel: 2.6.32 Application 2.0.2
*Harici Cihaz Seri Numarası olmayan cihazlar için, bu alan 16 adet 1 değeri ile doldurulabilir.

5.3. Harici Cihazlar ÇalıĢma Prensipleri
Kablosuz ağlardan gelebilecek güvenlik açıklıkları nedeniyle, YN ÖKC ile harici cihazlar
arasında sadece kablolu iletiĢim yöntemlerinin kullanılması esası belirlenmiĢtir. Bu çerçevede
YN ÖKC‟ler ile harici cihazların wi-fi, bluetooth, RF vb. kablosuz iletiĢim yöntemleri ile
iletiĢimde bulunmaması gerekmektedir. Bir yeni nesil ÖKC aracılığı ile oluĢturulan satıĢ,
sipariĢ veya iĢlem bilgilerinin, ödeme iĢleminin baĢka bir yeni nesil ÖKC‟den sonlandırılması
ihtiyacı bulunduğunda, iĢlemi baĢlatan ve iĢlemi sonlandıran ÖKC‟ler arasındaki iletiĢim
bağlı bulundukları ÖKC TSM Merkezi aracılığı ile kablosuz olarak gerçekleĢtirilmesi
mümkün bulunduğu gibi, ÖKC‟lerin farklı ÖKC TSM merkezlerince yönetildiği durumda ise;
ÖKC ye GMP-3‟e göre kablo ile bağlı haici sistem ile diğer ÖKC TSM Merkezinin iletiĢim
kurarak, iĢlemi sonlandıracak ÖKC‟ye satıĢ, sipariĢ veya iĢlem bilgilerin kablosuz iletiĢim
yoluyla ait olduğu TSM Merkezi tarafından iletilmesi de mümkün bulunmaktadır.

Self servis, masada yemek hizmeti veren veya kapıya teslim yapan lokanta, restoran vb.
yemek hizmeti sunulan iĢyerlerinde kullanılan satıĢ otomasyon sistemlerinin YN ÖKC ile
olan bağlantı ve entegrasyon ve TSM Merkezleri ile olan iletiĢim esasları bu protokolün 6 ncı
bölümü altında özel olarak belirtilmiĢ olup, bu iĢyerlerinde ilgili bölüm ve Ek-1 de belirtilen
esaslar çerçevesinde, harici sistemlerin YN ÖKC ile TSM Merkezleri aracılığı ile de iletiĢim
gerçekleĢtirilmesi mümkün bulunmaktadır.

YN ÖKC‟den baĢlayıp YN ÖKC‟de tamamlanan tüm mali iĢlemler için sorumluluk ÖKC
üreticisi firmalarda olacaktır. Bu nedenle, YN ÖKC ile entegre edilmiĢ olan cihazın markası,
modeli, donanım sürümü ve tüm yazılım bileĢenlerinin sürümleri test/sertifikasyon veya
eĢleĢtirme esnasında kayıt altına alınacak ve ÖKC TSM Merkezlerinde güncel bilgileri ile
kayıt altında tutulacaktır..

Sorumluluğun ÖKC üreticisi firmalarda olması nedeniyle harici cihazlarda yapılacak yazılım
ve donanım değiĢikliklerinde harici cihazları, yazılımları üreten firmaların bölüm 5.6‟da

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
84

   GMP-3 SPESİFİKASYONLARI

bahsedilen taahhütnameye uygun hareket etmeleri Ģarttır. Harici cihaz veya yazılım üreticisi
firmaların taahhütnameye uygun hareket edilmemesi nedeniyle harici cihaz veya yazılımda
gerçekleĢen iĢlemlerin mali iĢleme dönüĢtürülmemesinden dolayı doğabilecek vergisel
kayıplardan harici cihaz /yazılım üreticileri ile birlikte ÖKC üreticisi firmalar müĢterek ve
müteselsilen sorumludurlar.

Harici EFT-POS üreticileri, cihazlarında yapacakları yazılımlarda finansal iĢlemler için kernel
güvenlik seviyesinde EMV L2 (Temaslı/Temassız) standartlarına uygun yazılımlar
geliĢtirmelidir. Finansal iĢlemlerde EMV L2 standartları dıĢında veya EMV standartlarından
esinlenerek geliĢtirilmiĢ yurt içi veya yurt dıĢı baĢka bir altyapı yeniliği veya kart teknolojisi
getiren standartlar için yeni altyapının detaylı teknik tarifnamesi GĠB‟e iletilmelidir. Gerekli
analizlerden sonra izin verildiği sürece onay süreçlerine baĢlayabilirler.

ÖKC üreticisi firmanın sorumluluğu altında bir taahhütname ile bu protokolde belirtilen
kurallara uygun hale getirilmemiĢ harici donanım veya yazılımlar, Yetkili Servis Personeli
tarafından olsa dahi YN ÖKC ile eĢleĢtirme iĢlemine tabi tutulamaz.

GMP-3 protokolü ile yapılmıĢ her eĢleĢtirme YN ÖKC üzerinde GĠB BS'ye gönderilmek
üzere bir olay kaydı oluĢturacaktır. Ayrıca gerçekleĢtirilen her eĢleĢtirme veya
tanımlandırmaya ait harici donanım veya yazılımların bilgileri, hem GĠB BS‟ye hem de ÖKC
TSM Merkezine güvenli bir Ģekilde iletilir.

Bu suretle GĠB BS veya ÖKC TSM Merkezleri üzerinde kayıtlı olan, her bir YN ÖKC ile
eĢleĢtirilmiĢ veya tanımlandırılmıĢ harici donanım veya yazılıma ait bilgilerin, YN ÖKC
üzerinden bir RAPOR olarak çıktı üretilmesine olanak sağlanacaktır.

5.3.1.Tutar ve KDV Üzerinde Etkisi Olan Harici Sistemler
YN ÖKC ile tutar üzerinde etkisi olan harici sistemler (donanım veya yazılımlar) arasındaki
iletiĢim esasları bu baĢlık altında toplanmıĢtır.

Bu tip bağlantıların güvenli olması gerektiğinden, bu protokole göre ÖKC üreticisi firmaların
sorumluluğu altında YN ÖKC ile eĢleĢtirilme zorunluluğu bulunmaktadır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
85

   GMP-3 SPESİFİKASYONLARI

Tutar ve KDV üzerinde etkisi olan harici sistemler (örneğin: satıĢ uygulama yazılımları) bu
protokolde   belirtilen   kurallar   çerçevesinde   YN   ÖKC‟ler   ile   eĢleĢtirilmeden
kullanılmayacaktır. YN ÖKC fiĢlerinde (bilgi fiĢleri dahil) yer alacak KDV hesaplaması dâhil
tüm mali hassas veri yönetimini YN ÖKC yapacaktır.

YN ÖKC ile bu protokol çerçevesinde eĢleĢtirilen harici sistemler kullanılarak yapılacak satıĢ
iĢlemlerinde, satıĢ iĢleminin YN ÖKC‟den baĢlatılmasının sağlanması esastır.

Harici sistem kullanılarak gerçekleĢtirilen satıĢlara ait tüm iĢlemler aĢağıda belirtilen (a ve
b bendi) esaslar çerçevesinde YN ÖKC’de kayıt altına alınacaktır.

a) YN ÖKC‟de satıĢ iĢlemlerinin baĢlatılmasını müteakip, harici sistemden seçilerek
gerçekleĢtirilen her bir satıĢ iĢlemine ait bilgilerin aynı anda fiĢ üzerine yazdırılmaması
durumunda; satıĢ iĢlemlerine ait bilgilerin ( fişe dönüşen kısım iptale konu işlemler düşülmüş
olarak basılsa dahi, güvenli hafıza alanında sorgulanıp görüntülenebilecek şekilde tüm satış
işlemlerinin-iptaller dahil-) ÖKC‟nin güvenli hafıza alanında bütünlüğü ve değiĢmezliği
korunacak Ģekilde kayıt altında tutulması Ģartıyla; satıĢ iĢleminin harici sistemden
sonlandırılmasını müteakip   YN ÖKC‟den ÖKC fiĢi çıktısına dönüĢtürülmesi mümkün
bulunmaktadır.
b) YN ÖKC‟de satıĢ iĢlemlerinin baĢlatılmasını müteakip, harici sistemden seçilerek
gerçekleĢtirilen her bir satıĢ iĢlemine ait bilgilerin (iptal ve düzeltmeler dahil) aynı anda fiĢ
çıktısına dönüĢtürülmesi, fiĢ üzerine yazılması halinde ise; satıĢ iĢlemlerine ait bilgilerin
fiĢten ayrı olarak YN ÖKC‟nin güvenli hafıza alanında ayrıca kayıt altında tutulması
zorunluluğu bulunmaktadır.

Ödemenin gerçekleĢmemesi, elektrik kesintisi vb. sebeplerle sonlandırılamamıĢ satıĢ
iĢlemlerine ait bilgiler de bütünlüğü ve değiĢmezliği korunacak Ģekilde YN ÖKC‟nin
elektronik mührünün altındaki güvenli bir hafıza alanında “SonlandırılamamıĢ ĠĢlemler”
baĢlığı altında kayıt altına alınacaktır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
86

   GMP-3 SPESİFİKASYONLARI

Harici sistemlerin bu protokolde belirtilen kurallar çerçevesinde YN ÖKC ile güvenli olarak
eĢleĢtirilmesi ÖKC üreticisi firmaların   sorumluluğundadır.YN ÖKC‟nin üzerinde
çalıĢtırılacak sektörel ek uygulama yazılımlarının kurulumuna iliĢkin yetki ve sorumluluk
Teknik Kılavuzların “Yazılım Güvenliği” isimli 14. maddesinin “h” bendinde belirtildiği
üzere ÖKC üreticisi firmaya aittir. Bu yazılım ve uygulamalar kullanılmaya baĢlanmadan
önce ÖKC üreticisi firmaların GĠB‟e yazılı olarak bilgi vermeleri zorunludur. GĠB, uygun
gördüğü takdirde bu yazılım ve uygulamaları teknik yönden değerlendirmeye tâbi tutabilir
veya tutturabilir.

YN ÖKC‟ye bağlanacak harici sisteme ait donanım veya yazılımlar, ÖKC üretici firmaları
tarafından YN ÖKC‟nin ayrılmaz bir parçası ve mali bir bileĢen unsuru olarak
değerlendirilmesi halinde, bu harici sistemlerin donanım veya yazılımları YN ÖKC ile birlikte
bir bütün (bütüncül) olarak Tübitak onayına tabi olacaktır.

Harici sistemi oluĢturan donanım ve yazılımlar YN ÖKC‟nin ayrılmaz bir parçası olarak
değerlendirilmemesi halinde ise; harici sistemi oluĢturan donanım veya yazılımların YN ÖKC
ile birlikte bütüncül bir onaya tabi tutulmadan, ÖKC üreticisi firmaların sorumluluğu altında
bu protokolde belirtilen kurallar çerçevesinde eĢleĢtirilmesi gerekmektedir.

Bütüncül onaya tabi harici sistemler için ÖKC üreticisi firmaları tarafından GĠB‟e yazılı
baĢvuru yapılması gerekmektedir. GĠB, yaptığı değerlendirme sonrasında uygun gördüğü
baĢvuruları teknik inceleme ve onaya tabi tutulmak üzere TÜBĠTAK‟a iletir. TÜBĠTAK‟tan
onay alan sistemlerin kullanım izni GĠB tarafından ÖKC üreticisi firmaya yazı ile bildirilir.
GĠB‟in izin yazısında belirtilen tarih itibariyle ilgili harici sistem YN ÖKC ile birlikte
kullanılmaya baĢlanabilir.

Self servis, masada yemek hizmeti veren veya kapıya teslim yapan lokanta, restoran vb.
yemek hizmeti sunulan iĢyerlerinde kullanılan satıĢ otomasyon sistemlerinin YN ÖKC ile
olan bağlantı ve entegrasyon esasları bu protokolün 6 ncı bölümü altında özel olarak
belirtilmiĢ olup, bu iĢyerlerinde, ilglii bölümde belirtilen esaslar çerçevesinde bağlantı ve
entegrasyonların YN ÖKC ile yapılması gerekmektedir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
87

   GMP-3 SPESİFİKASYONLARI

Şekil 2: Harici Sistem (Donanım ve Yazılım) Mali Sistemin Ayrılmaz Bir Parçası ve Mali Bir
Bileşen Unsuru Olarak Değerlendirilmesi Halinde:

Şekil 3: Harici Sistem (Donanım ve Yazılım) Mali Sistemin Ayrılmaz Bir Parçası ve Mali Bir
Bileşen Unsuru Olarak Değerlendirilmemesi Halinde:

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
88

   GMP-3 SPESİFİKASYONLARI

5.3.2. Ödeme Ara Yüzleri Ġle Yapılacak Olan Bağlantılar
Bu tip bağlantılar güvenlik gerektirdiği için, GMP-3 protokolüne göre eĢleĢme zorunluluğu
vardır. Bu ödeme arayüzlerine örnek olarak YN ÖKC‟ye haricen bağlanan banka EFT-POS
cihazları (akıllı Pinpad dahil) ile diğer POS cihazları (satıĢ uygulamaları üzerinden sunulan
sanal pos arayüzleri dahil) gösterilebilir. Bu ödeme arayüzleri kullanılarak yapılacak olan her
türlü ödeme, artırım, indirim iĢlemleri YN ÖKC tarafından düzenlenecek fiĢler üzerinde
gösterilecektir.

Harici EFT-POS cihazlarının (Akıllı Pinpad ve diğer POS cihazları dahil) YN ÖKC ile
haberleĢmesine yönelik temel kurallar Teknik Kılavuzların “Harici EFT-POS/PinPad Uyumu”
baĢlıklı 16. Maddesinde ve TSM Kılavuzunun “EFT-POS Özellikli YN ÖKC‟ler/PinPad ile
ÇalıĢan YN ÖKC‟ler ile Ġlgili Üye ĠĢyeri AnlaĢması Yapan KuruluĢlara ĠliĢkin Esaslar”
baĢlıklı 16. maddesinde belirtilmiĢ olup, bu haberleĢmeden harici EFT-POS‟un sahibi ile
ÖKC üreticisi firma sorumludur. Harici EFT-POS cihazlarının mevzuatta belirtilen tarihler
itibariyle Teknik Kılavuzlar ve bu protokole uygun olarak YN ÖKC ile birlikte çalıĢacak
Ģekilde eĢleĢtirilmiĢ olması zorunludur.

Ġki parçalı olarak tasarlanmıĢ EFT-POS modülüne sahip EFT-POS özellikli YN ÖKC‟ler
bütünleĢik cihaz olarak kabul edilmeyecektir. Bu cihazlar, EFT-POS özellikli YN ÖKC test
ve gereksinimlerine tabi tutulmakla beraber YN ÖKC modülü ile EFT-POS modülü
arasındaki bağlantının GMP-3 protokolüne göre eĢleĢme ve onay alma zorunluluğu bulunup,
cihazın bu kapsamda test edilerek onay alması gerekmektedir. Bu tip tasarlanmıĢ cihazların;
EFT-POS modülü ile YN ÖKC modülü birbirinden ayrılmayacak Ģekilde fiziki mühür ve
teknik kılavuzlarda belirtilen diğer güvenlik kontrol araçları (elektronik mühür, güçlü
tırnaklar ) ile sabitlenmiĢ olmalıdır. Bu tür cihazlarda EFT-POS modülü ile YN ÖKC modülü
arasındaki haberleĢmeden ÖKC üreticisi firma sorumlu olup bu iki modül birbirinden
bağımsız çalıĢmayacaktır. Bu kapsamda onaya gelecek olan YN ÖKC‟ler için sunulacak olan
PCI PTS belgesinin onay alınacak olan FĠRMA ADI, CĠHAZIN MARKASI, CĠHAZIN
MODELĠ adına alınmıĢ olması gerekmektedir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
89

   GMP-3 SPESİFİKASYONLARI

Basit/Bilgisayar Bağlantılı YN ÖKC ve Harici EFT-POS cihazlarının ya da modeme sahip
Akıllı PinPad cihazlarının haberleĢme topolojisi aĢağıdaki Ģekilde verilmiĢtir:

   GİB Bilgi Sistemleri   Banka Sunucuları

   Mali Veriler
   Bankacılık Verileri

   ÖKC Tsm Merkezi
   Bankacılık Verileri

   Basit/Bilgisayar
   Bağlantılı ÖKC

   Mali Veriler   Harici EFT POS
   ya da
   Modeme Sahip
   Akıllı Pinpad

   Eşleştirme ve Provizyon İşlemleri

Şekil 4 Basit/Bilgisayar Bağlantılı YN ÖKC ile Harici EFT-POS ya da modeme sahip
Akıllı Pinpad Haberleşme Topolojisi

NOT: Banka vb. kuruluĢlara iliĢkin ödeme onayı provizyon iĢlemlerine iliĢkin mesajların,
mükellefin söz konusu mesajları ÖKC TSM Merkezi üzerinden olmaksızın, doğrudan banka

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
90

   GMP-3 SPESİFİKASYONLARI

vb. kuruluĢlara ait bilgi sistemleri ile iletiĢim sağlanarak gerçekleĢtirilmesine iliĢkin yazılı
talebinin bulunduğu durumlarda, ödeme onayı provizyon mesajları ÖKC TSM Merkezi
üzerinden olmaksızın, doğrudan banka vb. kuruluĢ bilgi sistemleriyle haberleĢerek
gerçekleĢtirilecektir.

Ancak harici banka EFT-POS ya da modeme sahip Akıllı Pinpad (diğer POS cihazları dahil)
cihazları, gerekli güvenlik önlemleri sağlanmak ve teknik altyapısı bulunmak Ģartıyla YN
ÖKC modemi kullanılarak da ÖKC TSM Merkezleri üzerinden bankalar ve ilgili bilgi
sistemleri ile iletiĢim kurabilirler.

Basit/Bilgisayar Bağlantılı YN ÖKC ve modemsiz Akıllı PinPad cihazlarının haberleĢme
topolojisi aĢağıdaki Ģekilde verilmiĢtir:

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
91

   GMP-3 SPESİFİKASYONLARI

  GİB Bilgi Sistemleri   Banka Sunucuları

   Mali Veriler
   Banka Verileri

   ÖKC Tsm Merkezi

   Basit/Bilgisayar
   Bağlantılı ÖKC
   Mali Veriler   Modemsiz Akıllı PinPad
   Ve Banka Verileri
   Eşleştirme ve
   Provizyon İşlemleri

Şekil 5 Basit/Bilgisayar Bağlantılı YN ÖKC ve modemsiz Akıllı PinPad Haberleşme
Topolojisi

NOT: Banka vb. kuruluĢlara iliĢkin ödeme onayı provizyon iĢlemlerine iliĢkin mesajların,
mükellefin söz konusu mesajları ÖKC TSM Merkezi üzerinden olmaksızın, doğrudan banka
vb. kuruluĢlara ait bilgi sistemleri ile iletiĢim sağlanarak gerçekleĢtirilmesine iliĢkin yazılı
talebinin bulunduğu durumlarda, ödeme onayı provizyon mesajları ÖKC TSM Merkezi
üzerinden olmaksızın, doğrudan banka vb. kuruluĢ bilgi sistemleriyle haberleĢerek
gerçekleĢtirilecektir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
92

   GMP-3 SPESİFİKASYONLARI

5.3.3. ĠĢlem Tutarı Üzerinde Etkisi Olmayan Harici Cihazlar
Bu bağlantılarda kullanılan harici cihazların (Örneğin akıllı olmayan; PinPad, terazi, barkod
cihazları,karekod okuyucular, biyometrik cihazlar, harici yazıcılar vb. diğer çevre birimleri),
YN ÖKC‟de oluĢan mali veri üzerinde etkisi bulunmamaktadır.

Bu tip bağlantılar güvenlik gerektirmediği için, bu protokole göre eĢleĢtirme zorunluluğu
yoktur. Ancak bu tür cihazların ÖKC üreticileri tarafından YN ÖKC ile tanımlandırılması
gerekmektedir. Yapılacak olan tanımlandırma kapsamında cihaza ait marka, model, donanım
ve tüm yazılım bileĢenlerinin sürüm bilgileri (Bölüm: 5.2. / Tablo 3: Örnek Harici Cihaz
Tanımlama Tablosu‟nda belirtilmiĢtir), gerektiğinde GĠB BS‟ye iletilmek üzere, ÖKC TSM
Merkezlerinde kayıt altına alınacaktır.

YN ÖKC Teknik Kılavuzlarının “27.ÖKC Yazıcısı” baĢlıklı maddesinde belirtilen HARĠCĠ
YAZICI‟ya gerçekleĢtirilecek bağlantılar, münhasıran YN ÖKC üzerinden ve kablolu olarak
gerçekleĢtirilmesi gerekmektedir. Söz konusu harici ÖKC yazıcılarına,   ÖKC üzerinden
gerçekleĢtirilmeyen diğer bağlantılara izin verilmemektedir.

5.4.   Harici Donanım ve Yazılımların Sürüm/Revizyon Yönetimi

5.4.1. Tutar Ve KDV Üzerinde Etkisi Olan Harici Sistemler
YN ÖKC‟ye bağlanan bu tip sistemlerin bağlantısı tamamen ÖKC üreticisi firmanın
sorumluluğundadır.
ÖKC Üreticisi firma, harici sistem üzerinde yapılmıĢ değiĢiklikleri 5.5. bölümünde belirtilen
açıklamaları da dikkate alarak bu protokole uygun eĢleĢtirme süreçlerini yürütecektir.

5.4.2. Ödeme Ara Yüzleri Bağlantısı
Bu tip bağlantılar sonucu cihaza bağlanan EFT-POS cihazları (Akıllı Pinpad ve diğer POS
cihazları dahil) ile fiziki varlığı bulunmamakla birlikte satıĢ uygulamaları üzerinden sunulan
Sanal POS ödeme arayüzleri üzerinde yapılan değiĢiklikler finansal veya mali bir risk
barındırma ihtimali taĢıdığından cihazın sahibi tarafından ÖKC üreticisine bildirilmeli ve
ÖKC üreticisi firmanın sorumluluğunda bu protokole uygun eĢleĢtirme süreçlerini takip
edilmelidir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
93

   GMP-3 SPESİFİKASYONLARI

5.4.3. Hassas Verilerin Korunması
Harici cihazlarla iletiĢim noktasında, tüm dıĢ mesajlaĢmalarda sadece fiĢ bilgileri paylaĢılacak
olup ödeme sistemine ait bazı hassas verilerin korunması ve cihaz dıĢına çıkmaması
gerekmektedir. Bu noktada uygulamaların hassas verileri sızdırmadığının kontrol edilmesi
gerekmektedir.
Korunması gereken hassas veriler aĢağıda listelenmiĢtir:
      Kart numarası,
      Kart vade tarihi,
      Track2 verisinin tamamı ya da bir kısmı (Track2 içerisinde: Kart no, vade, cvv, cvv2,
   servis kodu gibi güvenlik bilgilerini barındırır),
      ĠĢyeri tam adı ve ülke kodu,
      Track1 verisi,
      Elle giriĢ (manual entry) iĢlemleri,
      Posta sipariĢi (mail order) ya da e-ticaret iĢlemlerinde cvv2, cvv ve cavv gibi değerleri,
      Pin verisi,
      Pin değiĢiminde kullanılan yeni pin değeri (pin change/set iĢleminde gelir, her
   durumda gizlidir),
      Chip data (emv ve script verileri bulunur),

Bu hassas verilerin yanı sıra bankaların kendi iç sistemlerinde kullanmak üzere farklı veriler
ve alanlar tutabilmektedirler.

YN ÖKC‟lerin bu verilerden hangilerini paylaĢabileceğini taksit, puan, slip bilgisi, hesap
özeti bilgisi gibi müĢteriye özel verilerin de uygulama bazında bankaların da onayı alınarak
aktarılmasında sakınca bulunmamaktadır.   Hassas verilerin baĢka bir veri içerisinde
gönderilmesi durumunda bilgilendirme yapılmalıdır.

5.5. Harici Sistem Fonksiyonel ve Güvenlik Kriterleri

YN ÖKC ile bu protokol çerçevesinde eĢleĢtirilecek harici sistemlere iliĢkin olarak; Harici
sistem üreticisi pozisyonundaki firmalar ile ÖKC üreticisi firmalar arasında bir güvenlik

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
94

   GMP-3 SPESİFİKASYONLARI

anlaĢması imzalanmalıdır. Güvenlik Taahhütnamesi olarak adlandırılan bu anlaĢma ile,
güvenlik kriterlerinde ihlale neden olabilecek ve ÖKC üreticilerine bilgi verilmeyen harici
donanım ya da programlarda yapılacak yazılım/donanım değiĢikliklerinde sorumluluğun ÖKC
üreticilerinin de müĢterek sorumluluğu devam etmek Ģartıyla harici sistem firmasına
yüklenmesi sağlanmıĢtır.

Bu anlaĢmada harici sistem üreticileri; yazılımlarının veya donanımlarının mali ya da finansal
bir riske yol açmayacağını, uygulamalarını güncellediklerinde ÖKC üreticilerine bilgi
vereceklerini ve her türlü yazılım/donanım değiĢikliği durumunda yapılan değiĢiklikleri tarif
eden bir dokümantasyon sağlayacağını taahhüt edecektir. Taahhütname ile güvence altına
alınmayan harici donanım veya yazılımların ÖKC üreticilerince YN ÖKC ile eĢleĢtirilme
iĢlemi yapılmayacaktır.

Güvenlik Taahhütnamesi‟nde bulunması gereken asgari maddeler:
      YN ÖKC ile entegre edilecek olan harici donanım ve yazılım üreticileri, sahada
   kullandıkları program ya da donanımlarının markası, modeli, donanım sürümü ve tüm
   yazılım bileĢenlerin sürümlerinin testlerde kayıt altına alınan bilgiler ile uyumlu
   olacağını taahhüt eder.
      Harici EFT-POS üreticileri, cihazlarında yapacakları yazılım değiĢikliklerinde EMV
   standartlarına uygun yazılımlar geliĢtirecektir. EMV haricinde bir altyapı yeniliği ya
   da uygulama değiĢikliği getiren durumlarda yeni durumun detaylı bir teknik
   tarifnamesini ÖKC üreticisi firmaya iletecektir.
      Harici program ya da donanımlar baĢka ikincil harici donanım ya da programlarla
   bağlantı kurarsa sorumluluk YN ÖKC ile onay almıĢ olan harici üreticilerde olacağını
   kabul eder.
      Harici EFT-POS üreticileri ya da diğer ödeme sistemi program ya da donanımı
   üreticileri ürünlerinde bulunan güvenlik anahtarı yükleme/yenileme süreçleri Payment
   Card Industry (PCI) kuralları çerçevesinde Visa, Mastercard ya da AMEX kurallarını
   ihlal etmeyeceğini taahhüt eder.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
95

   GMP-3 SPESİFİKASYONLARI

      Tüm harici program ya da cihaz üreticileri, dokümanın 5.3 numaralı “Hassas Verilerin
   Korunması” baĢlığındaki kurallara riayet etmemeleri durumunda sorumluluk
   kendilerine aittir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
96

   GMP-3 SPESİFİKASYONLARI

VI- ALTINCI  BÖLÜM:   LOKANTA   VE
  RESTORANLARDA KULLANILAN HARĠCĠ
  SĠSTEMLERĠN   YN   ÖKC   ĠLE
  EġLEġTĠRĠLMESĠ VE HARĠCĠ SĠSTEM
  UNSURLARININ ÇALIġMA ESASLARI:

6. SELF SERVĠS, MASADA YEMEK HĠZMETĠ VEREN VEYA KAPIYA
   TESLĠM YAPAN LOKANTA, RESTORAN VB. ĠġYERLERĠNDE
   KULLANILAN YN ÖKC’LER ĠLE HARĠCĠ SĠSTEMLERĠN
   ENTEGRE ÇALIġMASINA AĠT ANA ĠLKELER:

6.1. YN ÖKC - Harici Sistem Entegrasyonu Ana Ġlkeleri:

Self servis, masada yemek hizmeti veren veya kapıya teslim yapan Lokanta, Restoran vb.
iĢyerlerinde kullanılan YN ÖKC‟ler ile harici sisteme ait donanım veya yazılımların aĢağıda
belirtilen ana ilkeler çerçevesinde bu protokolde belirtilen eĢleĢtirme esasları da dikkate
alınarak entegre yapıda kullanılması zorunludur.

1- SipariĢ, adisyon veya satıĢ iĢlemlerini gerçekleĢtirmek amacıyla kullanılan harici donanım
veya yazılımların YN ÖKC ile bu protokol çerçevesinde ÖKC üreticilerinin yetki ve
sorumluluğunda eĢleĢtirilmesi mecburiyeti bulunmaktadır. Sağlanan uygulamada ödeme,
hizmet alımından sonra gerçekleĢiyor ve   satıĢ iĢlemleri, sipariĢ veya adisyona dayalı
iĢlemlerden sonra YN ÖKC‟de fiĢe dönüĢüyorsa bu durumda EK-1 de yer alan akıĢ ve
kurallar kullanılmalıdır.

2- Ġlgili iĢyerlerinde sipariĢ, adisyon veya satıĢ   iĢlemlerinin harici sistem aracılığı ile YN
ÖKC‟de baĢlatılması aĢamasında; harici sistem bu protokolde belirtilen kurallara göre
eĢleĢtirilmiĢ olan YN ÖKC‟ye, öncelikle iĢleme baĢlama talebini iletmeli ve YN ÖKC
tarafından da her bir yeni satıĢ iĢlemini baĢlatmak için mali uygulama yazılımı aracılığı ile
oluĢturulup YN ÖKC EKÜ‟sünde kayıt altına alınan benzersiz (unique) numarayı,   izi
tutulmak üzere harici sisteme iletilmesi gerekmektedir. Harici sistem bu unique numarayı

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
97

   GMP-3 SPESİFİKASYONLARI

aldıktan sonra satıĢ iĢlemine geçebilecek ve o satıĢa iliĢkin tüm iĢlemleri bu uniqe numara
altında kayıt altına alacaktır. SatıĢ iĢlem bilgileri fiĢe dönüĢtürülmeden önce sipariĢ, adisyon
vb. adlar altında harici sistemde takip ediliyorsa; bunlara iliĢkin satıĢ bilgileri YN ÖKC‟nin
güvenli hafıza alanında ayrıca kayıt altında tutulacaktır.

3- SatıĢa baĢlama talebi, harici sistem üzerinden kablolu olarak YN ÖKC‟ye gönderilecektir.
SatıĢa baĢlama talepleri, network ağında bağlı bulunan mobil sipariĢ alma cihazları ile
kablosuz olarak da harici sisteme gönderilebilecektir. Harici sistem de aldığı satıĢa baĢlama
talebini kablolu ve bu protokole uygun olarak YN ÖKC‟ye iletmelidir. SatıĢa baĢlama talebini
alan YN ÖKC, satıĢ iĢlemini baĢlatmak üzere mali uygulama yazılımı aracılığı ile oluĢturulup
EKÜ‟sünde kayıt altına aldığı unique numarayı, izi tutulmak üzere harici sisteme
gönderecektir.

4- Yukarıda belirtilen kurallar çerçevesinde YN ÖKC‟den baĢlatılıp harici sistem aracılığı ile
yürütülen sipariĢ/adisyonun baĢlangıcından tamamlanıncaya kadarki süreçte gerçekleĢtirilen
tüm iĢlemler (iptal iĢlemleri dahil olmak üzere) eĢ zamanlı veya sipariĢ/adisyonun, iĢletme
servis hazırlama birimine iletilmesi   aĢamasında (sipariĢ/adisyonun kapanmasını
beklemeksizin) YN ÖKC‟nin güvenli alanında kayıt altında tutulmalıdır.

5- Harici sistem aracılığı ile satıĢ iĢleminin tamamlanıp sonlandırılması ile birlikte YN
ÖKC‟nin güvenli bir alanında tutulan satıĢ iĢlemine ait mali veriler eksiksiz olarak YN
ÖKC‟de benzersiz (unique) numara altında fiĢe (veya ödeme veya belgelendirme yöntemine
göre “Bilgi FiĢi”ne) dönüĢtürülecektir.

SatıĢ iĢleminin sonunda YN ÖKC‟den üretilen fiĢler üzerinde, mali uygulama yazılımı
aracılığı ile üretilen ve EKÜ‟de kayıt altına alınan benzersiz unique numaraya ilave olarak
harici sistem tarafından her bir satıĢ (sipariĢ veya adisyon vb.) için üretilen numayara da yer
verilmesi mümkün bulunmaktadır.

6- Ödemenin gerçekleĢmemesi, elektrik kesintisi, müĢterinin iĢlemden vazgeçmesi vb.
sebeplerle sonlandırılamamıĢ satıĢ iĢlemlerine ait bilgiler de bütünlüğü ve değiĢmezliği

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
98

   GMP-3 SPESİFİKASYONLARI

korunacak Ģekilde YN ÖKC‟nin güvenli bir alanında“SonlandırılamamıĢ ĠĢlemler” baĢlığı
altında kayıt altına alınacaktır.

7- Harici satıĢ kanalları ( örneğin: internet vb.) üzerinden bu tip iĢletmelere gelen sipariĢ /
adisyon / satıĢ bilgilerinin, YN ÖKC ile bu protokol çerçevesinde eĢleĢtirilme iĢlemi yapılmıĢ
harici donanım veya yazılımlar aracılığı ile yukarıda belirtilen iĢlem akıĢ kurallarına uygun
olarak YN ÖKC‟ye iletilmesi ve YN ÖKC‟den de belirtilen bu kurallara uygun olarak YN
ÖKC   fiĢine   (veya   ödeme   veya   belgelendirme   yöntemine   göre   “Bilgi   FiĢi”ne)
dönüĢtürülmesinin sağlanması zorunludur.

8- Kredi kartı veya banka kartı ile yapılan ödemeler de   YN ÖKC‟den banka slibi ile
bütünleĢik olarak YN ÖKC fiĢi / Bilgi fiĢinin verilmesi gerekmektedir.

9- MüĢterinin fatura istemesi, perakende fiĢi üst limitinin aĢılması veya ödemenin yemek kartı
veya çeki kullanılarak yapılmıĢ olması durumunda teknik kılavuzların ve/veya mevzuatın
ilgili maddelerine göre YN ÖKC‟den bilgi fiĢi tanzim edilmesi gerekmektedir.

10- Bu tür iĢletmelerde, ödemenin müĢterinin masasında ya da kapıda teslim yöntemleri ile
alınacak olması halinde; ödemenin; EFT-POS özellikli YN ÖKC kullanılarak sonlandırılması
gerekmektedir.

11- Bu tür iĢletmelerde sipariĢ/ adisyon / satıĢ iĢlemini gerçekleĢtirmek amacıyla kullanılan
sektörel uygulama yazılımlarının ya YN ÖKC üzerinde bulunması ya da bu protokole göre
eĢleĢtirilmesi yapılmıĢ harici donanım üzerinde bulunması ya da burda iĢleme tabi tutulması
zorunludur.

12- Bu tür iĢletmelerde sipariĢ/adisyon/satıĢ için kullanılan harici sistemlerin (donanım veya
yazılımların) ya bu protokol çerçevesinde YN ÖKC ile eĢleĢtirilmiĢ olması ya da
TÜBĠTAK‟tan bütüncül onaya tabi tutularak onaylanmıĢ olması gerekmektedir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
99

   GMP-3 SPESİFİKASYONLARI

13- Bu tür iĢletmelerde kullanılan sipariĢ almaya mahsus takip cihazlarının (el terminallerinin)
doğrudan YN ÖKC ile kablosuz (wifi, bluetooth, RF vb.) iletiĢim metodlarıyla haberleĢmesi
mümkün bulunmamaktadır.   Ancak; söz konusu takip cihazlarının harici sisteme bağlı
network ağı üzerinden öncelikle harici sistemle haberleĢmesi ve harici sistemin de bu
protokolde belirtilen kurallar çerçevesinde YN ÖKC ile kablolu olarak haberleĢmesi
gerekmektedir.

14- Bu tür iĢletmelerde kullanılan mutfak yazıcıları veya mutfak bilgi ekranlarının sadece YN
ÖKC ile veya bu protokol çerçevesinde YN ÖKC ile eĢleĢtirilmiĢ harici sistem ile iletiĢimde
bulunması gerekmektedir.

15- Bu tür iĢletmelerde kullanılan harici sistemlerin bir parçasını oluĢturan mutfak yazıcısı
mahiyetindeki yazıcılardan üretilen belgelerin (mali değeri bulunan YN ÖKC fiĢi ile benzerlik
göstermemesi bakımından) üzerinde, tutar bilgisinin bulunmaması ve dikkat çekici Ģekilde
“MALĠ DEĞERĠ YOKTUR- FĠġ YERĠNE GEÇMEZ” ibaresine yer verilmesi zorunludur.

16- Harici sistemde gerçekleĢtirilen satıĢ iĢleminde; ödeme hizmet alımından önce
gerçekleĢiyor, sipariĢ veya adisyon vb. sıralı uygulamalar ile iĢlemlerin ÖKC fiĢine
dönüĢmesi bekletilmiyorsa unique ID üretilmesine ve satıĢ bilgilerinin ÖKC‟nin güvenli
hafıza alanında ayrıca kaydedilmesi zorunluluğu bulunmayıp, satıĢ bilgileri fiĢ ile birlikte
EKÜ‟de kayıt altında olmalıdır.

6.2. Özel Kartlar veya Yemek Çekleri Kullanılmak Suretiyle Self Servis, Masada Yemek
Hizmeti Veren veya Kapıya Teslim Yapan Lokanta, Restoran vb. ĠĢyerlerinde Verilen
Hizmetlere ĠliĢkin AkıĢlar ve Belge Düzeni

Özel kartların, anlaĢmalı hizmet iĢletmelerinde verilen yemek hizmetine iliĢkin bedellerin
ödenmesinde aĢağıda yer alan açıklamalar çerçevesinde iĢlem yapılması ve belgelendirilmesi
gerekmektedir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
100

   GMP-3 SPESİFİKASYONLARI

   1- Söz konusu kartlar, personeline yemek hizmeti temin etmek isteyen iĢletmeler
   tarafından bu kartları satıĢa sunan firmalardan satın alınarak personele verilecektir.

   2- Kartlar, bunları satıĢa sunan firmalarca anlaĢmalı hizmet iĢletmelerinde bulunan YN
   ÖKC‟lerden veya YN ÖKC‟ler ile bu protokole göre eĢleĢtirilmiĢ olan harici Banka
   EFT-POS cihazı veya Yemek Kartı POS cihazlarından geçirilmek suretiyle, hizmet
   bedelinin ödenmesinde kullanılacaktır.

   3- SipariĢ, adisyon veya satıĢ iĢlemlerinin YN ÖKC‟den baĢlayıp YN ÖKC‟den bitmesi
   esas olup bu nedenle Yemek Kartı POS cihazlarına tahsil edilecek tutar bilgisi YN
   ÖKC‟den   bu   protokolde   belirtilen   kurallara   göre   iletilecek,   ödemenin
   gerçekleĢtirilmesi sonucunda YN ÖKC‟den Bilgi FiĢlerine iliĢkin teknik kılavuzda
   belirtilen bilgi fiĢi ( Yemek FiĢi / Yemek Kartı Bilgi FiĢi) üretilip müĢteriye
   verilecektir.

   4- YN ÖKC‟den verilecek bilgi fiĢi‟nin format, Ģekil ve içeriği GĠB resmi internet
   sitesinde yayınlanan “Yeni Nesil Ödeme Kaydedici Cihazlardan “Bilgi FiĢleri”
   Düzenlenmesine Dair Usul ve Esaslara ĠliĢkin Teknik Kılavuz” dokümanında
   belirtilen Ģekilde olacaktır.

   5- Bahse konu Yemek Kartı POS cihazlarının YN ÖKC‟lerle eĢleĢtirilme (bağlantı)
   iĢlemi, YN ÖKC firmalarının yetkili servislerince yapılacaktır.

   6- Yemek Kartı/Çeki firmalarının uygulama yazılımlarının EFT-POS özellikli YN ÖKC /
   harici banka EFT-POS cihazı üzerinde yüklenmesi esas olmakla birlikte, Yemek Kartı
   /Çeki firmalarının uygulamaya özel geliĢtirdikleri harici POS cihazlarını, bu
   protokolde ve 483 Sıra No.lu VUK Genel Tebliğinin 8 inci maddesinde belirtilen esas
   ve usuller çerçevesinde Basit/Bilgisayar bağlantılı YN ÖKC‟ler ile ÖKC üreticilerinin
   yetki ve sorumluluğunda eĢleĢtirerek kullanmaları da mümkün bulunmaktadır.

   7- YN ÖKC üreticileri, ÖKC sahibi mükellef tarafından talep gelmesi halinde,
   mükellefin çalıĢacağı, Yemek Kartı /Çeki firması ile entegrasyona iliĢkin teknik
   detayları sağlamak durumundadır. Bu zorunluluğun yerine getirilmesi amacıyla ÖKC
   üreticisi, üye iĢ yeri anlaĢması yapan Yemek Kartı /Çeki firmasından, uygulamalarının
   (yazılım ve donanım dahil), 483 Sıra No.lu VUK Genel Tebliği, Teknik Kılavuz ve
   GMP dokümanlarında belirtilen Ģekilde ÖKC ile uyumlu çalıĢabilir hale getirilmesini

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
101

   GMP-3 SPESİFİKASYONLARI

   yazılı olarak talep eder. Bu talep üzerine ilgili Yemek Kartı /Çeki firması da söz
   konusu uygulamalarını ÖKC ile uyumlu Ģekilde çalıĢabilir hale getirmek zorundadır..

   8- Yemek kartı firmalarına ait harici EFT-POS cihazlarını kullanan mükellefler, söz
   konusu POS cihazları ile gerçekleĢtirdikleri tahsilat iĢlemleri için 382 Sıra No.lu
   Vergi Usul Kanunu Genel Tebliğinde belirtilen esaslar çerçevesinde, yemek kartı
   firmasına fatura düzenlemek suretiyle belgelendirmesi ve kendisinde kalan yemek
   kartı tahsilatı bilgi fiĢi nüshasını (yemek kartı POS cihazından 2 nüsha olarak
   düzenlenen slip belgesinin mükellefte kalan nüshasını) düzenlenen faturaları ile
   birlikte muhafaza etmesi gerekmektedir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
102

   GMP-3 SPESİFİKASYONLARI

VII- ÜYE ĠġYERĠ ANLAġMASI YAPAN
KURULUġ NĠTELĠĞĠNDEKĠ KURUM VE
KURULUġLARIN GĠB BS’YE TANIMLANMASI

Ödeme kaydedici cihaz kullanmak mecburiyetinde olan Vergi Usul Kanununa göre birinci ve
ikinci sınıf tacir kapsamına giren, Perakende olarak mal satıĢı veya hizmet ifasında bulunan,
Vergi Usul Kanununa göre fatura düzenleme zorunluluğu olmayan satıĢları bulunan, diğer bir
ifade ile perakende satıĢ fiĢleri ile belgelendirilebilecek nitelikte satıĢları olan mükellefler
(Bakanlıkça muaf tutulanlar ile 483 Sıra No.lu VUK Genel Tebliğinin 6 ncı maddesinde
belirtilen muafiyet koşullarını sağlayan mükellefler hariç), yeni nesil ödeme kaydedici
cihazları kullanma mecburiyeti kapsamına girmektedirler.

YN ÖKC kullanılmak suretiyle gerçekleĢtirilen mal ve hizmet satıĢlarında; gerçekleĢtirilen
iĢlemlerin YN ÖKC‟lerden satıĢ fiĢi veya hususi durumlarda bilgi fiĢi düzenlenerek
belgelendirilmesi zorunludur. Bilgi fiĢi düzenlenmesi gereken hususi iĢlemler, Gelir Ġdaresi
BaĢkanlığı tarafından yayınlanan “YN ÖKC Bilgi FiĢleri Teknik Kılavuzu”nda açıklanmıĢtır.

6493 sayılı kanun kapsamında BDDK tarafından lisans verilerek yetkilendirilmiĢ ve ödemeye
aracılık edecek kurumlar ve 382 Sıra No‟lu Vergi Usul Kanunu Genel Tebliği‟nde belirtilen
kurallara göre faaliyet gösteren Özel Kart ve Yemek Çeki KuruluĢları ile perakende mal ve
hizmet satıĢları sırasında gerçekleĢtirilecek ödemelere iliĢkin harici donanım ve yazılımların
bu protokol ve 483 Sıra No.lu VUK Genel Tebliği hükümleri çerçevesinde YN ÖKC‟lerle
bağlantılı ve entegre yapıda çalıĢması gereği bulunmaktadır.

Bu yetkiye sahip olan kurumlar GĠB BS sisteminde “GĠB BS Üye ĠĢyeri AnlaĢması Yapan
KuruluĢ” olarak kayıt altına alınmalı ve bu kurumlara GĠB BS Üye ĠĢyeri AnlaĢması Yapan
KuruluĢ Kayıt No‟su (GIB BS Kayıt No) tahsis edilmelidir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
103

   GMP-3 SPESİFİKASYONLARI

Üye iĢyeri anlaĢması yapan kuruluĢ niteliğinde olmayan ancak Yardım Kartı veya Belediye
UlaĢım kartı ihraç eden Belediyelerin ilgili hizmet için yetkilendirdiği kurumlara da GĠB BS
Üye ĠĢyeri AnlaĢması Yapan KuruluĢ Kayıt No‟su (GIB BS Kayıt No) tahsis edilmelidir.

Bu kapsamda olan bütün kurum ve kuruluĢların, YN ÖKC üzerinden sunacağı metotlar ile
gerçekleĢtirilecek ödeme iĢlemlerine ait ödeme slip bilgisinin GIB BS Kayıt No ile üretilmesi
beklenmektedir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
104

   GMP-3 SPESİFİKASYONLARI

VIII- 6493 SAYILI KANUN KAPSAMINDA
ÖDEMEYE ARACILIK HĠZMETLERĠ VE
ELEKTRONĠK   PARA   ĠLE   YAPILAN
ÖDEMELER ĠÇĠN YENĠ NESĠL ÖDEME
KAYDEDĠCĠ CĠHAZLAR ĠLE ENTEGRASYON
SÜRECĠ

20.6.2013 tarihli ve 6493 sayılı Ödeme ve Menkul Kıymet Mutabakat Sistemleri, Ödeme
Hizmetleri ve Elektronik Para KuruluĢları Hakkında Kanun kapsamındaki kurum ve
kuruluĢlar, BDDK‟dan almıĢ oldukları lisans (faaliyet izni) tipine göre Elektronik Para
KuruluĢları ve Ödeme KuruluĢları Ģeklinde 2 farklı yapıda yer almaktadır.

Elektronik para kuruluĢlarının özel lisans altında, 5464 sayılı Kanun‟da belirtilen “kartlı
sistem kuruluĢları” tarafından (BIN tahsis edilerek banka/kredi kartı nitelikli kart basımı
gerçekleĢtirdiği durumlarda, ilgili kartların bankacılık sistemi içerisinde gerçekleĢtireceği
iĢlemler standart bankacılık iĢlemi olarak değerlendirilecektir. Dolayısı ile söz konusu kartlar
ile gerçekleĢtirilecek bankacılık iĢlemleri bu dokümanın 4. bölüm detayında açıklanan
bankacılık mesaj ve iĢlem akıĢlarına göre sağlanmalıdır.

Üye ĠĢyeri AnlaĢması kapsamında olan bu kurumlar, gerekli anlaĢma ve entegrasyonlarını
tamamlayarak uygulamalarını YN ÖKC‟lerde çalıĢtırabilirler. Bu çerçevede, 6493
kapsamındaki kurum ve kuruluĢlar tarafından sunulan elektronik para ile ödeme veya
ödemeye aracılık hizmetleri için aĢağıda belirtilen iĢ akıĢlarına uygun olarak YN ÖKC ile
entegrasyonların gerçekleĢtirilmesi gerekmektedir.

YN ÖKC üreticileri, ÖKC sahibi mükellef tarafından talep gelmesi halinde, mükellefin
çalıĢacağı Ödeme KuruluĢu veya Elektronik Para KuruluĢu ile entegrasyona iliĢkin teknik
detayları sağlamak durumundadır. Bu zorunluluğun yerine getirilmesi amacıyla ÖKC
üreticisi, üye iĢ yeri anlaĢması yapan Ödeme KuruluĢu veya Elektronik Para KuruluĢundan,
uygulamalarının (yazılım ve donanım dahil) Teknik Kılavuz ve GMP dokümanlarında

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
105

   GMP-3 SPESİFİKASYONLARI

belirtilen Ģekilde ÖKC ile uyumlu çalıĢabilir hale getirilmesini yazılı olarak talep eder. Bu
talep üzerine ilgili Ödeme KuruluĢu veya Elektronik Para KuruluĢları yazılı talep tarihinden
itibaren ivedilikle uygulamalarını ÖKC ile uyumlu Ģekilde çalıĢabilir hale getirmek
zorundadır.

Elektronik Para KuruluĢları ve Ödeme KuruluĢları tarafından sunulan hizmetlere ait tüm
akıĢlarda ve iĢlemlerde baĢta Hassas Ödeme Bilgisi ve KiĢisel bilgilerin korunması konusu
olmak üzere; 5464 Sayılı Kanun, 6493 Sayılı Kanun, 6698 Sayılı Kanun ve ilgili diğer
Kanunlar ve bunlara iliĢkin mevzuatta belirlenen yükümlülüklere uyulması gerekmektedir.

 8.1.   YN ÖKC Kullanan ĠĢletmelerde Elektronik Para KuruluĢları Aracılığı ile ve
   Elektronik Para ile Yapılan Ödemelerde Ġzlenecek Olan AkıĢ

   1- Elektronik Para KuruluĢu GĠB tarafından YN ÖKC entegrasyon süreçlerinde kendini
   tanımlatmak ve “GĠB BS Üye ĠĢyeri AnlaĢması Yapan KuruluĢ Kayıt Numarası”
   almak üzere GĠB‟e yazılı müracaat eder. GĠB tarafından Elektronik Para KuruluĢları
   için üretilen kayıt numaraları GĠB‟in internet sitesinde yayınlanır.

   2- Elektronik Para KuruluĢu talep ettiği ÖKC Üreticisi firma ve ÖKC TSM Merkezi ile
   gerekli iĢbirliğini gerçekleĢtirir.

   3- Elektronik   Para   KuruluĢuna   ait   uygulamaların   (öncelikle   Elektronik   Para
   KuruluĢlarınca ortak ve standart olarak geliĢtirilen uygulama bulunması halinde bu
   uygulamanın, bulunmaması halinde ise ÖKC firması ile birlikte geliĢtirilen
   uygulamanın) Üye ĠĢyeri AnlaĢması yapılan kuruluĢların YN ÖKC‟lerine ÖKC TSM
   Merkezi tarafından yüklenir.

   4- SatıĢ iĢlemi YN ÖKC‟de baĢlatılır.

   5- Ödeme tutarını YN ÖKC belirler. Elektronik Para KuruluĢunun kartı veya Akıllı
   Mobil Cihazını kullanarak YN ÖKC aracılığı ile ödeme iĢlemi baĢlatılır.

   6- YN ÖKC, ÖKC TSM Merkezine,   ÖKC TSM Merkezi ise Elektronik Para
   KuruluĢunun sistemine entegre olur.,Ödeme onayı Elektronik Para KuruluĢunun
   sistemi üzerinden alınır ve ÖKC TSM Merkezine iletir. Ancak, ödeme onayı
   provizyon iĢlemlerine iliĢkin mesajların, mükellefin söz konusu mesajları ÖKC TSM

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
106

   GMP-3 SPESİFİKASYONLARI

   Merkezi üzerinden olmaksızın, doğrudan elektronik para kuruluĢlarına ait bilgi
   sistemleri ile iletiĢim sağlanarak gerçekleĢtirilmesine iliĢkin yazılı talebinin bulunduğu
   durumlarda, ödeme onayı provizyon mesajları doğrudan elektronik para kuruluĢlarına
   ait bilgi sistemleri ile iletiĢim sağlanarak gerçekletirilecek olup, ÖKC TSM Merkezi
   üzerinden gerçekleĢtirilmeyecektir.

   7- ÖKC TSM Merkezi bu bilgiyi YN ÖKC‟ye iletir. Ġlgili mevzuata uygun olarak ödeme
   iĢlemi tamamlanır. YN ÖKC‟den ilgili belge (fiĢ veya bilgi fiĢi) basılarak müĢteriye
   verilir. Bu belge üzerinde Elektronik Para KuruluĢunun bilgileri bankalarda olduğu
   gibi yer alır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
107

   GMP-3 SPESİFİKASYONLARI

   Elektronik Para
   Kuruluşu
   1 Elektronik Para Kuruluşu
   GİB BS kayıt numarasını
   alır
   GIB BS
   Lisans süreci
   Elektronik Para
   Kuruluşu ÖKC
   2 Üreticisi firma
   ve ÖKC TSM
   Merkezi ile
   anlaşır
   3 ÖKC Üreticisi firma
   Elektronik Para
   Kuruluşuna özel YN ÖKC
   uygulaması geliştirir

   4 Elektronik Para Kuruluşunun, Üye
   İşyeri Anlaşması yaptığı kuruluşların YN
   ÖKC cihazlarına bu uygulamalar ÖKC
   TSM Merkezi tarafından yüklenir.

   5 Satış işlemi YN   Kart
   ÖKC ile başlar

   Satış
   Elektronik Para Kuruluşunun   Akıllı Telefon
   YN ÖKC uygulaması

   6 Ödeme tutarını YN
   ÖKC belirler.
   Elektronik Para
   8 ÖKC TSM Merkezi bu   Kuruluşunun kartı
   bilgiyi YN ÖKC’ye iletir.
   YN ÖKC cihazı ÖKC   veya Akıllı Mobil
   İlgili mevzuata uygun
   7 TSM Merkezine,   Cihazını kullanarak
   olarak ödeme işlemi
   ÖKC TSM Merkezi   YN ÖKC cihazı
   tamamlanır YN ÖKC’den
   ise Elektronik Para   aracılığı ile ödeme
   belge basılarak   ÖKC
   Kuruluşunun   işlemi başlatılır.
   müşteriye verilir. Bu   TSM Merkezi
   belge üzerinde   sistemine entegre
   Elektronik Para   olur. Ödeme onayı
   Kuruluşunun bilgileri   Elektronik Para
   bankalarda olduğu gibi   Kuruluşundan
   yer alır.   alınır ve ÖKC TSM
   Merkezi iletilir.

   Elektronik Para
   Kuruluşu
   Data Merkezi

Şekil 6 YN ÖKC Kullanan İşletmelerde Elektronik Para Şirketleri Aracılığı ile ve
Elektronik Para ile Yapılan Ödemeler İzlenecek Olan Akış

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
108

   GMP-3 SPESİFİKASYONLARI

 8.2.   YN ÖKC Kullanan ĠĢletmelerde Elektronik Para KuruluĢları ve Ödeme
   KuruluĢları Aracılığı ile Yapılan Ödemeye Aracılık Hizmetlerinde Ġzlenecek
   Olan AkıĢ

   1- Elektronik Para KuruluĢu / Ödeme KuruluĢu GĠB tarafından YN ÖKC entegrasyon
   süreçlerinde kendini tanımlatmak ve “GĠB BS Üye ĠĢyeri AnlaĢması Yapan KuruluĢ
   Kayıt Numarası” almak üzere GĠB‟e yazılı müracaat eder. GĠB tarafından Elektronik
   Para KuruluĢları/ Ödeme KuruluĢları için üretilen kayıt numaraları GĠB‟in internet
   sitesinde yayınlanır.

   2- Elektronik Para KuruluĢu/Ödeme KuruluĢu talep ettiği ÖKC üreticisi firma ve ÖKC
   TSM Merkezi ile gerekli iĢbirliğini gerçekleĢtirir.
   3- Elektronik Para KuruluĢuna /Ödeme KuruluĢuna ait uygulamaların (öncelikle
   Elektronik Para KuruluĢlarınca/Ödeme KuruluĢlarınca ortak ve standart olarak
   geliĢtirilen uygulama bulunması halinde bu uygulamanın, bulunmaması halinde ise
   ÖKC firması ile birlikte geliĢtirilen uygulamanın) Üye ĠĢyeri AnlaĢması yapılan
   kuruluĢların YN ÖKC‟lerine ÖKC TSM Merkezi tarafından yüklenir. .

   4- SatıĢ iĢlemi YN ÖKCde baĢlatılır.

   5- Elektronik Para ġirketinin / Ödeme KuruluĢunun Akıllı Mobil Cihazını kullanarak
   veya müĢterinin sahip olduğu banka/kredi kartları kullanılarak YN ÖKC aracılığı ile
   ödeme iĢlemi baĢlatılır.

   6- YN ÖKC, ÖKC TSM Merkezine, ÖKC TSM Merkezi ise Elektronik Para ġirketinin /
   Ödeme KuruluĢunun sistemine entegre olur. Ödeme onayını Elektronik Para ġirketi /
   Ödeme KuruluĢu anlaĢmalı olduğu ilgili Bankadan alır ve ÖKC TSM Merkezine iletir.
   Ancak, ödeme onayı provizyon iĢlemlerine iliĢkin mesajların, mükellefin söz konusu
   mesajları ÖKC TSM Merkezi üzerinden olmaksızın, doğrudan elektronik para
   kuruluĢlarına veya ödeme kuruluĢlarına ait bilgi sistemleri ile iletiĢim sağlanarak
   gerçekleĢtirilmesine iliĢkin yazılı talebinin bulunduğu durumlarda, ödeme onayı
   provizyon mesajları doğrudan elektronik para kuruluĢlarına veya ödeme kuruluĢlarına
   ait bilgi sistemleri ile iletiĢim sağlanarak gerçekletirilecek olup, ÖKC TSM Merkezi
   üzerinden gerçekleĢtirilmeyecektir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
109

   GMP-3 SPESİFİKASYONLARI

   7- ÖKC TSM Merkezi bu bilgiyi YN ÖKC‟ye iletir. Ġlgili mevzuata uygun olarak ödeme
   iĢlemi tamamlanır YN ÖKC‟den ilgili belge basılarak müĢteriye verilir. Bu belge
   üzerinde Elektronik Para ġirketinin / Ödeme KuruluĢunun ve ilgili bankanın bilgileri
   bankalarda olduğu gibi yer alır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
110

   GMP-3 SPESİFİKASYONLARI

   Elektronik Para
   Kuruluşu / Ödeme   1 Elektronik Para
   Kuruluşu   Kuruluşu / Ödeme
   Kuruluşu GİB BS kayıt
   numarasını alır
   GIB BS
   Lisans süreci
   Elektronik Para
   2 Kuruluşu / Ödeme
   Kuruluşu ÖKC
   Üreticisi Firma ve
   ÖKC TSM Merkezi ile
   işbirliği sağlar
   3 ÖKC Üreticisi firma
   Elektronik Para
   Kuruluşuna / Ödeme
   Kuruluşuna özel YN ÖKC
   uygulaması geliştirir

   4 Elektronik Para Kuruluşunun / Ödeme
   Kuruluşunun Üye İşyeri Anlaşması
   yaptığı kuruluşların YN ÖKC cihazlarına
   bu uygulamalar ÖKC TSM Merkezi
   tarafından yüklenir.

   5 Satış işlemi YN   Kart
   ÖKC ile başlar

   Satış   Akıllı Telefon
   Elektronik Para Kuruluşunun /
   Ödeme Kuruluşunun YN ÖKC
   uygulaması

   6 Ödeme tutarını YN ÖKC belirler.
   Elektronik Para Kuruluşunun /
   Ödeme Kuruluşunun Akıllı Mobil
   Cihazını kullanarak veya müşterinin
   8 ÖKC TSM Merkezi bu   sahip olduğu banka/kredi kartları
   bilgiyi YN ÖKC’ye iletir.   YN ÖKC cihazı ÖKC TSM Merkezine,   kullanılarak YN ÖKC cihazı aracılığı
   İlgili mevzuata uygun   7 ÖKC TSM Merkezi ise Elektronik
   ile ödeme işlemi başlatılır.
   olarak ödeme işlemi   ÖKC   Para Kuruluşunun / Ödeme
   tamamlanır YN ÖKC’den   TSM Merkezi   Kuruluşunun sistemine entegre
   belge basılarak   olur. Ödeme onayı Elektronik Para
   müşteriye verilir. Bu   Kuruluşundan / Ödeme
   belge üzerinde   Kuruluşundan alınır ve ÖKC TSM
   Elektronik Para   Merkezine iletilir.
   Kuruluşunun / Ödeme
   Kuruluşunun ve ilgili
   bankanın bilgileri
   bankalarda olduğu gibi
   yer alır.

   Elektronik Para / Ödeme   $
   Kuruluşu
   Data Merkezi

   Banka

Şekil 7 YN ÖKC Kullanan İşletmelerde Elektronik Para ve Ödeme Kuruluşları Aracılığı ile
Yapılan Ödemeye Aracılık Hizmetlerinde İzlenecek Olan Akış

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
111

   GMP-3 SPESİFİKASYONLARI

IX- YN ÖKC KULLANAN ĠġLETMELERDE
BELEDĠYE ULAġIM VE YARDIM KARTLARI
ARACILIĞI ĠLE YAPILAN ÖDEMELERDE
ENTEGRASYON

13 Temmuz 2005 tarihli ve 5393 sayılı Belediye Kanununa uygun olarak; Belediyeler Yardım
Kartı veya Belediye UlaĢım kartı ihraç edebilmekte ve bu kartların YN ÖKC kullanan
iĢletmelerde fiziken veya taĢınabilir cihaz marifeti ile ödeme iĢlemlerinde de kullanılabilmesi
söz konusu olabilmektedir.

YN ÖKC üreticileri, ÖKC sahibi mükellef tarafından talep gelmesi halinde, mükellefin
çalıĢacağı, Belediyenin UlaĢım veya Yardımlar konusunda yetkilendirdiği kurum ile
entegrasyona iliĢkin teknik detayları sağlamak durumundadır. Bu zorunluluğun yerine
getirilmesi amacıyla ÖKC üreticisi, üye iĢ yeri anlaĢması yapan, Belediyenin UlaĢım veya
Yardımlar konusunda yetkilendirdiği kurumdan, uygulamalarının (yazılım ve donanım dahil)
Teknik Kılavuz ve GMP dokümanlarında belirtilen Ģekilde ÖKC ile uyumlu çalıĢabilir hale
getirilmesini yazılı olarak talep eder. Bu talep üzerine ilgili Belediyenin UlaĢım veya
Yardımlar konusunda yetkilendirdiği kurum, yazılı talep tarihinden itibaren ivedilikle
uygulamalarını ÖKC ile uyumlu Ģekilde çalıĢabilir hale getirmek zorundadır.

Belediyelerin ilgili hizmet için yetkilendirdiği kurumlar adına GĠB BS Üye ĠĢyeri
AnlaĢması Yapan KuruluĢ Kayıt No‟su (GIB BS Kayıt No) tahsis edilmeli ve aĢağıdaki akıĢa
uygun entegrasyon temin edilmelidir.

   1- Belediyenin UlaĢım veya Yardımlar konusunda yetkilendirdiği kurum GĠB
   tarafından YN ÖKC entegrasyon süreçlerinde kendini tanımlatmak ve “GĠB BS Üye
   ĠĢyeri AnlaĢması Yapan KuruluĢ Kayıt Numarası” almak üzere GĠB‟e yazılı müracaat
   eder. GĠB tarafından yapılan tanımlama sonrasında “GĠB BS Üye ĠĢyeri AnlaĢması
   Yapan KuruluĢ” kayıt numarası üretilir. Üretilen kayıt numaraları GĠB tarafından
   internet sitesinde yayınlanır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
112

   GMP-3 SPESİFİKASYONLARI

   2- Belediyenin UlaĢım veya Yardım konusunda yetkilendirdiği kurum talep ettiği ÖKC
   üreticisi firma ve ÖKC TSM Merkezi ile iĢ birliği gerçekleĢtirir.

   3- ÖKC üreticisi firma tarafından Belediyenin UlaĢım veya Yardım konusunda
   yetkilendirdiği kurum ihtiyaçlarına uygun YN ÖKC uygulaması geliĢtirilir.

   4- Belediyenin UlaĢım veya Yardım konusunda yetkilendirdiği kurum Üye ĠĢyeri
   AnlaĢması yaptığı kuruluĢların YN ÖKC‟lerine bu uygulamalar ÖKC TSM Merkezi
   tarafından yüklenir.

   5- SatıĢ iĢlemi YN ÖKC‟de baĢlatılır.

   6- Ödeme tutarını YN ÖKC belirler, Belediyenin UlaĢım veya Yardım konusunda
   yetkilendirdiği kurumun kartı veya Akıllı Mobil Cihazını kullanarak YN ÖKC
   aracılığı ile ödeme iĢlemi baĢlatılır.

   7- YN ÖKC, ÖKC TSM Merkezine, ÖKC TSM Merkezi ise Belediyenin UlaĢım veya
   Yardım konusunda yetkilendirdiği kurumun sistemine entegre olur. Ödeme onayını
   Belediyenin UlaĢım veya Yardım konusunda yetkilendirdiği kurumdan alır ve ÖKC
   TSM Merkezine iletir. Ancak, ödeme onayı provizyon iĢlemlerine iliĢkin mesajların,
   mükellefin söz konusu mesajları ÖKC TSM Merkezi üzerinden olmaksızın, doğrudan
   belediyenin ulaĢım veya yardım konusunda yetkilendirdiği kuruma ait bilgi sistemleri
   ile iletiĢim sağlanarak gerçekleĢtirilmesine iliĢkin yazılı talebinin bulunduğu
   durumlarda, ödeme onayı provizyon mesajları doğrudan belediyenin ulaĢım veya
   yardım konusunda yetkilendirdiği kuruma ait bilgi sistemleri ile iletiĢim sağlanarak
   gerçekletirilecek olup, ÖKC TSM Merkezi üzerinden gerçekleĢtirilmeyecektir.

   8- ÖKC TSM Merkezi bu bilgiyi YN ÖKC‟ye iletir. Ġlgili mevzuata uygun olarak ödeme
   iĢlemi tamamlanır YN ÖKC‟den ilgili belge basılarak müĢteriye verilir. Bu belge
   üzerinde Belediyenin UlaĢım veya Yardım konusunda yetkilendirdiği kurumun ve
   kartın bilgileri bankalarda olduğu gibi yer alır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
113

   GMP-3 SPESİFİKASYONLARI

   Belediye   1 Belediye’nin Ulaşım/Yardım
   Kartı için yetkilendirdiği
   kurum GİB BS kayıt
   numarasını alır

   GIB BS

   Belediye’nin Ulaşım veya
   2 Yardım konusunda
   yetkilendirdiği kurum
   ÖKC Üreticisi firma ve
   ÖKC TSM Merkezi ile
   işbirliği sağlar
   ÖKC Üreticisi firma tarafından
   3 Belediyenin Ulaşım veya Yardım
   konusunda yetkilendirdiği kurum
   ihtiyaçlarına uygun YN ÖKC uygulaması
   geliştirilir.

   4 Belediye’nin Ulaşım veya Yardım
   konusunda yetkilendirdiği kurum Üye
   İşyeri Anlaşması yaptığı kuruluşların YN
   ÖKC cihazlarına bu uygulamalar ÖKC
   TSM Merkezi tarafından yüklenir.

   5 Satış işlemi YN   Kart
   ÖKC ile başlar

   Satış
   Belediyenin Ulaşım veya Yardım   Akıllı Telefon
   konusunda yetkilendirdiği
   kurumun YN ÖKC uygulaması
   6 Ödeme tutarını YN
   ÖKC belirler
   Belediyenin
   Ulaşım veya
 8 ÖKC TSM Merkezi bu   Yardım konusunda
   bilgiyi YN ÖKC’ye ilet ir.   yetkilendirdiği
   İlgili mevzuata uygun   kurumun kartı
   olarak ödeme işlemi   veya Akıllı Mobil
   tamamlanır YN ÖKC’den   7 YN ÖKC cihazı ÖKC TSM Merkezine,   Cihazını kullanarak
   ilgili belge basılarak   ÖKC   ÖKC TSM Merkezi ise Belediyenin   YN ÖKC cihazı
   müşteriye verilir. Bu   TSM Merkezi   Ulaşım veya Yardım konusunda   aracılığı ile ödeme
   belge üzerinde   yetkilendirdiği kurumun sistemine   işlemi başlatılır.
   Belediyenin Ulaşım veya   entegre olur. Ödeme onayını
   Yardım konusunda   Belediyenin Ulaşım veya Yardım
   yet kilendirdiği kurumun   konusunda yetkilendirdiği kurumdan
   ve kart ın bilgileri   alır ve ÖKC TSM Merkezine iletir.
   bankalarda olduğu gibi
   yer alır.

   Yetkilendirilen
   Kurum
   Data Merkezi

Şekil 8 YN ÖKC Kullanan İşletmelerde Belediye Ulaşım ve Yardım Kartları Aracılığı ile
Yapılan Ödemelerde İzlenecek Akış

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
114

   GMP-3 SPESİFİKASYONLARI

X- ÖDEMENĠN ĠġYERĠNDE “SANAL POS”
KULLANILMAK   SURETĠYLE   ALINMASI
HALĠNDE “SANAL POS” ĠLE YENĠ NESĠL
ÖDEME   KAYDEDĠCĠ   CĠHAZLARIN
ENTEGRASYONU

Mükellefler tarafından; doğrudan bankalar ile veya ödeme kuruluĢları / elektronik para
kuruluĢları ile Sanal POS Üye ĠĢyeri AnlaĢması imzalayarak, müĢterilerine WEB ve/veya
Mobil Akıllı Cihaz ara yüzüne sahip Sanal POS üzerinden banka ve kredi kartları ile ödeme
yapma imkanı verilebilmektedir.

Elektronik para kuruluĢu / Ödeme kuruluĢu ile anlaĢma sağlayan mükellefler, bu dokümanın
“6493 SAYILI KANUN KAPSAMINDA ÖDEMEYE ARACILIK HĠZMETLERĠ VE
ELEKTRONĠK PARA ĠLE YAPILAN ÖDEMELER ĠÇĠN YENĠ NESĠL ÖDEME
KAYDEDĠCĠ CĠHAZLAR ĠLE ENTEGRASYON SÜRECĠ” baĢlığı altında yer alan “YN
ÖKC Kullanan ĠĢletmelerde Elektronik Para KuruluĢları ve Ödeme KuruluĢları Aracılığı ile
Yapılan Ödemeye Aracılık Hizmetlerinde Ġzlenecek Olan AkıĢ” kapsamında gerekli
entegrasyonları sağlayabilirler.

Doğrudan bankalar ile Sanal POS Üye ĠĢyeri AnlaĢması imzalayan mükellefler; müĢterinin
fiilen iĢyerinde bulunduğu ve   perakende mal ve hizmet satıĢın iĢyerinde gerçekleĢtiği
durumlar için tahsilat iĢlemlerinde banka ile anlaĢtıkları Sanal POS‟u kullanacakları taktirde,
aĢağıda yer alan akıĢa göre gerekli YN ÖKC entegrasyonlarını sağlamalıdır.

Mükellefler bu maddede yer alan akıĢa uygun olarak geliĢtirilecek ödeme entegrasyonunu
kendi iĢyerleri dıĢındaki iĢyerlerine kullandırtamaz ve kendi vergi numaralarına kayıtlı olan
YN ÖKC‟ler dıĢındaki YN ÖKC‟lere yükleyemezler.

Tüm akıĢlarda ve iĢlemlerde baĢta Hassas Ödeme Bilgisi ve KiĢisel bilgilerin korunması
konusunda uluslararası kart kuruluĢları, yurtiçi kartlı iĢlem kuralları, 5464 Banka Kartları ve

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
115

   GMP-3 SPESİFİKASYONLARI

Kredi Kartları Kanunu ve ilgili mevzuatı, 6493 Sayılı Ödeme ve Menkul Kıymet Mutabakat
Sistemleri, Ödeme Hizmetleri ve Elektronik Para KuruluĢları Hakkında Kanun ve ilgili
mevzuatına uyumluluk zorunludur.

YN ÖKC kullanan iĢletmelerde doğrudan bir banka ile anlaĢma yaparak gerçekleĢtirilen sanal
pos ile ödemelerde aĢağıdaki akıĢa uygun entegrasyon temin edilmelidir.

   1- Mükellef ilgili Banka veya Bankalar ile Sanal POS Üye iĢyeri anlaĢmasını yapar.

   2- Mükellef, ÖKC üreticisi firma ve ÖKC TSM Merkezi ile ÖKC TSM kılavuzunun
   “Üye ĠĢyeri Adına Verilecek Olan Katma Değerli Hizmetler” baĢlığı kapsamında
   gerekli iĢ birliğini sağlar.

   3- ĠĢbirliğine uygun olarak ÖKC üreticisi, mükellefin Internet Web ve/veya Mobil
   uygulaması ile (mükellefin satıĢ uygulaması üzerinden) entegre olacak YN ÖKC
   uygulamasını geliĢtirilir. Bankaların ve BDDK‟nın belirlemiĢ olduğu kurallara göre
   ÖKC TSM Merkezi üzerinden Banka ve/veya mükellefin VPOS (Sanal POS) sistemi
   ile entegrasyon sağlanır.

   4- GeliĢtirilen uygulamaları ÖKC TSM Merkezi tarafından Mükellefin YN ÖKClerine
   yüklenir.

   5- Fiilen mağazada olan müĢteri, almak istediği ürünleri doğrudan veya müĢteri
   temsilcisi aracılığı ile gerçek veya sanal sepete ekler.

   6- Sepet tamamlandığında, ödemeyi gerçekleĢtirecek müĢteriye ait kart bilgileri
   mağazanın satıĢ uygulamasına bağlı ara yüzlerden girilir. ĠĢlemin satıĢ fiĢi ile mi yoksa
   fatura ile mi belgeleneceği de burada tercih olarak YN ÖKC‟ye iletilmelidir.

   7- Mükellefin satıĢ uygulamasının YN ÖKC uygulamasını tetiklemesi ile satıĢ iĢlemi YN
   ÖKC‟de baĢlatılır. SatıĢ uygulaması ve YN ÖKC entegrasyonu GMP-3 dokümanına
   uygun sağlanmıĢ olmalıdır.

   8- SatıĢ uygulamasından YN ÖKC‟ye iletilen kart ve ödeme (tutar) bilgileri, YN ÖKC
   tarafından ödeme kabulünü gerçekleĢtirmek üzere ÖKC TSM Merkezine iletilir.
   Ancak, ödeme onayı provizyon iĢlemlerine iliĢkin mesajların, mükellefin söz konusu

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
116

   GMP-3 SPESİFİKASYONLARI

   mesajları ÖKC TSM Merkezi üzerinden olmaksızın, doğrudan banka vb. kuruluĢlara
   ait bilgi sistemleri ile iletiĢim sağlanarak gerçekleĢtirilmesine iliĢkin yazılı talebinin
   bulunduğu durumlarda, ödeme onayı provizyon mesajları doğrudan banka vb.
   kuruluĢa ait bilgi sistemleri ile iletiĢim sağlanarak gerçekletirilecek olup, ÖKC TSM
   Merkezi üzerinden gerçekleĢtirilmeyecektir.

   9- Sanal POS ile ödeme için ÖKC TSM Merkezi sistemi üzerinden banka entegrasyonu
   sağlanabileceği gibi, mükellefin anlaĢmalı olduğu Vpos sistemi üzerinden banka
   entegrasyonu da talep edilebilir.

   a. Mükellefin bir Vpos sistemi ile anlaĢmalı olduğu yapı tercih edildiği durumda
   ÖKC TSM Merkezi mükellefin Vpos sistemine entegre olur ve ödeme onayı
   bankadan mükellefin Vpos sistemi kanalı ile alınır. (9A)

   b. ÖKC TSM Merkezinin gerekli entegrasyonu Sanal POS hizmeti veren banka
   sistemi ile direkt sağladığı durumda onay Banka sisteminden alınır. (9B)

   Ancak, ödeme onayı provizyon iĢlemlerine iliĢkin mesajların, mükellefin söz konusu
   mesajları ÖKC TSM Merkezi üzerinden olmaksızın, doğrudan banka vb. kuruluĢlara
   ait bilgi sistemleri ile iletiĢim sağlanarak gerçekleĢtirilmesine iliĢkin yazılı talebinin
   bulunduğu durumlarda, ödeme onayı provizyon mesajları doğrudan banka vb.
   kuruluĢa ait bilgi sistemleri ile iletiĢim sağlanarak gerçekletirilecek olup, ÖKC TSM
   Merkezi üzerinden gerçekleĢtirilmeyecektir.

   10- ÖKC TSM Merkezi (talep edilmediği halde; banka vb. kuruluĢa ait bilgi sistemi),
   sanal pos ödemesine iliĢkin onay veya ret bilgisini YN ÖKC‟ye iletir.

   11- Ödeme onayı alınamadığı durumda (prosedür olarak var ise tekrar ödeme
   denemelerine rağmen) iĢlem için satıĢ iptali sağlanır. ĠĢlem için satıĢ fiĢ tercih edilmiĢ
   ise açılmıĢ olan satıĢ fiĢi, fatura tercih edilmiĢ ise açılmıĢ olan bilgi fiĢi iptal edilir. YN
   ÖKC tarafından mükellefin satıĢ uygulamasına da satıĢ iĢlem iptal bilgisi iletilir.

   Ödeme onayı alındığı taktirde; iĢlem için satıĢ fiĢi ile belgelendirme tercih edilmiĢse
   mevzuata uygun satıĢ fiĢi belgelendirmesi YN ÖKC‟den sağlanır. YN ÖKC tarafından
   mükellefin satıĢ uygulamasına satıĢ iĢleminin tamamlandığı bilgisi iletilir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
117

   GMP-3 SPESİFİKASYONLARI

   ĠĢlem için fatura ile belgelendirme tercih edilmiĢ ise, YN ÖC tarafından mükellefin
   satıĢ uygulamasına satıĢ iĢleminin tamamlandığı bilgisi iletilir, satıĢ uygulamasından
   dönecek fatura bilgisine istinaden YN ÖKC‟de gerekli bilgi fiĢi mevzuata uygun
   tanzim edilir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
118

   GMP-3 SPESİFİKASYONLARI

   Mükellef
   1 Mükellef ilgili Banka veya Bankalar ile
   Sanal POSÜye işyeri anlaşmasını yapar.   $

   Mükellef, ÖKC üreticisi firma ve ÖKC TSM
   Merkezi ile ÖKC TSM kılavuzunun “Üye İşyeri
   Banka
 5 Fiilen mağazada olan müşt eri,   2   Adına Verilecek Olan Katma Değerli
   almak istediği ürünleri doğrudan   Hizmetler” başlığı kapsamında gerekli iş
   veya müşt eri temsilcisi aracılığı ile   birliğini sağlar.
   gerçek veya sanal sepete ekler

   3 İşbirliğine uygun olarak ÖKC üreticisi, mükellefin Int ernet Web ve/veya Mobil
   6 Sepet   uygulaması ile (mükellefin satış uygulaması üzerinden) entegre olacak YN ÖKC
   tamamlandığında,   uygulamasını geliştirilir. Bankaların ve BDDK’nın belirlemiş olduğu kurallara göre ÖKC
   ödemeyi   TSM Merkezi üzerinden Banka ve/veya mükellefin VPOS(Sanal POS) sist emi ile   Ödeme onayı alınamadığı durumda
   gerçekleşt irecek   entegrasyon sağlanır.   11 (prosedür olarak var ise tekrar ödeme
   müşteriye ait kart   denemelerine rağmen) işlem için satış iptali
   bilgileri mağazanın   sağlanır. İşlem için satış fiş tercih edilmiş ise
   sat ış uygulamasına   açılmış olan satış fişi, fatura tercih edilmiş
   bağlı ara yüzlerden   ise açılmış olan bilgi fişi iptal edilir. YN ÖKC
   girilir. İşlemin satış   tarafından mükellefin satış uygulamasına da
   fişi ile mi yoksa   satış işlem iptal bilgisi iletilir.
   fat ura ile mi
   belgeleneceği de
   4 Geliştirilen uygulamaları ÖKC TSM
   Merkezi t arafından Mükellefin YN   Ödeme onayı alındığı taktirde; işlem için
   burada tercih   ÖKClerine yüklenir.   satış fişi ile belgelendirme tercih edilmişse
   olarak YN ÖKC’ye   mevzuata uygun satış fişi belgelendirmesi
   ilet ilmelidir.   YN ÖKC’den sağlanır. YN ÖKC tarafından
   mükellefin satış uygulamasına satış
   işleminin tamamlandığı bilgisi iletilir.
   Satış
   Uygulaması   İşlem için fatura ile belgelendirme tercih
   edilmiş ise, YN ÖC tarafından mükellefin
   satış uygulamasına satış işleminin
   tamamlandığı bilgisi iletilir, satış
   uygulamasından dönecek fatura bilgisine
   istinaden YN ÖKC’de gerekli bilgi fişi
   7   mevzuata uygun tanzim edilir.

Mükellefin sat ış uygulamasının YN ÖKC   Satış
uygulamasını tetiklemesi ile satış işlemi   Uygulaması
YN ÖKCde başlat ılır. Sat ış uygulaması ve
YN ÖKC entegrasyonu GMP3
dokümanına uygun sağlanmış olmalıdır.
   Satış uygulamasından YN ÖKC’ye iletilen hassas
   ödeme bilgileri, YN ÖKC tarafından ödeme kabulünü
   gerçekleştirmek üzere ÖKC TSM Merkezine iletilir.
   8
   10 ÖKC TSM
   Merkezi, sanal   Sanal POS ile ödeme için ÖKC TSM Merkezi sistemi
   pos ödemesine   üzerinden banka entegrasyonu sağlanabileceği gibi,
   ilişkin onay veya   ÖKC   mükellefin anlaşmalı olduğu Vpos sistemi üzerinden
   ret bilgisini YN   TSM Merkezi   banka entegrasyonu da talep edilebilir.
   ÖKC’ye iletir.
   Mükellefin bir Vpos sistemi ile anlaşmalı olduğu yapı
   tercih edildiği halde ÖKC TSM Merkezi mükellefin
   Vpos sistemine entegre olur ve ödeme onayı
   9A   bankadan mükellefin Vpos sistemi kanalı ile alınır.
   (9A)

   9B   ÖKC TSM Merkezinin gerekli entegrasyonu Sanal POS
   hizmeti veren banka sistemi ile direkt sağladığı
   durumda onay Banka sisteminden alınır. (9B)

   $
   Mükellef
   VPOS Sistemi
   9A
   Banka

Şekil 9 YN ÖKC Kullanan İşletmelerde Doğrudan Bir Banka ile Anlaşma Yaparak
Gerçekleştirilen Sanal POS ile Ödemelerde İzlenecek Olan Akış

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
119

   GMP-3 SPESİFİKASYONLARI

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
120

   GMP-3 SPESİFİKASYONLARI

EK – 1 : SELF SERVĠS, MASADA YEMEK HĠZMETĠ VEREN VEYA
KAPIYA   TESLĠM   YAPAN   LOKANTA,  RESTORAN   VB.
ĠġYERLERĠNDE KULLANILAN YN ÖKC’LER ĠLE HARĠCĠ
SĠSTEMLERĠN ENTEGRE ÇALIġMASINA AĠT UYGULANABĠLECEK
METODLAR

SipariĢ/adisyon giriĢini gerçekleĢtirecek harici sistem ile asgari bir adet YN ÖKC, GMP-3‟e
göre kablolu olarak bağlanmalıdır. (sipariĢ ve adisyonun ökc'de gerçekleĢtirilmesi halinde
EK-1-D baĢlıklı model hariç)

ĠĢlemlerin baĢlama izni YN ÖKC‟den alınmalıdır. YN ÖKC mali uygulaması aracılığı ile
oluĢturulan unique ID, harici otomasyon sistemine iletilmelidir. Unique ID üreten YN ÖKC
ile ödeme tahsilatının yapıldığı YN ÖKC‟nin farklı olduğu iĢ modellerinde, unique ID‟nin
üretildiği YN ÖKC “master ÖKC” olarak nitelendirildir.

Harici sistem unique ID'yi aldıktan sonra sipariĢe/adisyona baĢlayabilmelidir.

Harici sistem aracılığı ile oluĢturulan ve sipariĢ/adisyonun baĢlangıcından tamamlanıncaya
kadarki süreçte gerçekleĢtirilen tüm iĢlemler (iptal iĢlemleri dahil olmak üzere) eĢ zamanlı
veya sipariĢ/adisyonun, iĢletme servis hazırlama birimine iletilmesi   aĢamasında
(sipariĢ/adisyonun kapanmasını beklemeksizin) YN ÖKC‟nin güvenli alanında kayıt altında
tutulmalıdır.

Ödeme kablolu olarak harici sisteme bağlı olan YN ÖKC'den alınması halinde,
sipariĢ/adisyon bu YN ÖKC'de fiĢe dönüĢmeli ve ökc fiĢi ile sipariĢ/adisyon YN ÖKC
ekü'sünde kayıt altına alınmalıdır.

Ödemenin, harici sisteme bağlı olmayan fakat master ökc ile aynı ÖKC TSM Merkezine bağlı
eft pos özellikli YN ÖKC ile alınacak olması halinde; sipariĢ/adisyon bilgisi ÖKC TSM
Merkezi aracılığı ile master ökc'den eft-pos özellikli YN ÖKC'ye gönderilmeli ve fiĢe
dönüĢmesi sağlanmalıdır. Master ökc'de ve harici sistemde bulunan sipariĢ/adisyon bilgisi de
eft-pos özellikli YN ÖKC‟den dönülen fiĢ bilgisine göre kapatılmalıdır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
121

   GMP-3 SPESİFİKASYONLARI

Ödemenin, harici sisteme bağlı olmayan ve master ökc ile farklı bir ÖKC TSM Merkezine
bağlı eft pos özellikli YN ÖKC ile alınacak olması halinde; sipariĢ/adisyon bilgisi harici
sistemden eft-pos özellikli YN ÖKC'ye, eft pos özellikli YN ÖKC‟nin ÖKC TSM Merkezi
aracılığı ile gönderilmeli ve iĢlemin fiĢe dönüĢmesi sağlanmalıdır. Eft-pos özellikli YN
ÖKC‟nin, oluĢturduğu fiĢe iliĢkin bilgiyi (hangi sipariĢin, hangi cihazla, hangi fiĢe dönüĢtüğü
bilgisi) kendi ÖKC TSM Merkezi aracılığı ile harici sisteme ve oradan da master ökc'ye
iletilmesi sağlanarak master ökc'de ve harici sistemde açık bulunan sipariĢ/adisyon bilgisinin
kapatılması sağlanmalıdır.

Harici sistemde oluĢan sipariĢ/adisyon bilgilerinin iĢlem anında YN ÖKC‟de fiĢe
dönüĢtürülmesi sağlanıyorsa, bir baĢka ifade ile harici sistemde girilen her bilgi fiĢ üzerine
hemen yazılıyorsa, bir adisyon ve sipariĢ sisteminden bahsedilmeyecek olup, YN ÖKC‟de
sadece ökc fiĢ bilgisi kayıt altında tutulabilecek, sipariĢ/adisyon için ayrıca güvenli hafıza
alanında ve ekü'de kayıt yapılmasına gerek kalmayacaktır.

Bu faaliyetler dahilinde ÖKC TSM Merkezleri arası iletiĢim modeli öngörülmemiĢtir.

KarĢılıklı anlaĢmalar çerçevesinde ÖKC TSM Merkezi ile harici sistemlerin iletiĢiminde
engel bulunmamaktadır. Özellikle farklı markalı YN ÖKC'lerden ödeme alınmak istenmesi
halinde, ödemeyi alacak cihazın ÖKC TSM Merkezi, sipariĢi baĢlatan YN ÖKC‟nin harici
sistemi ile irtibata geçip sipariĢ/adisyon bilgilerini talep edebilir ve oluĢan fiĢ bilgilerini
sipariĢ/adisyon bilgilerinin kapatılması için harici sisteme iletebilir olmalıdır.

Bu kurallar çerçevesinde mükellefler aĢağıdaki 4 modelden kendilerine uygun olanı tercih
edebilirler.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
122

   GMP-3 SPESİFİKASYONLARI

MODEL 1 - SĠPARĠġ GĠRĠġĠ VE ÖDEMENĠN KASĠYERĠN ÖNÜNDE YAPILDIĞI
DURUM

   Harici sistem, sipariş/adisyona
   istinaden işleme başlama   Kasada Ödeme
   talebiniYN ÖKC’ye iletir, YN ÖKC
   mali uygulamasından unique ID
   üretilmesini ister
   1

   2

   YN ÖKC mali uygulamasından
   unique ID üretilir ve Harici Sistem’e   EFT/ POS Özellikli YN ÖKC   Basit/Bilgisayar Bağlantılı YN ÖKC
   paylaşılır. Bu unique ID YN ÖKC’nin
   EKÜ’sünde de kayıt altına alınır.   Harici sistem ile kablolu   Harici sistem ve Harici EFT/POS
   GMP-3 bağlantılı Masaüstü   cihazı ile kablolu GMP-3 bağlantılı
   3   Kullanım   kullanım

   Harici sistem, YN ÖKC’den aldığı unique ID ile Sipariş/
   Adisyonu başlatır. Sipariş/adisyonun başlangıcından
   tamamlanıncaya kadarki süreçte gerçekleştirilen tüm
   işlemler (iptal işlemleri dahil olmak üzere) eş zamanlı veya
   sipariş/adisyonun, işletme servis hazırlama birimine iletilmesi
   aşamasında (sipariş/adisyonun kapanmasını beklemeksizin)
   YN ÖKC’nin güvenli alanında kayıt altında tutulmalıdır.

   Harici sistem aracılığı ile satış işleminin tamamlanıp
   4
   sonlandırılması ile birlikte YN ÖKC’nin güvenli bir
   alanında tutulan satış işlemine ait mali veriler eksiksiz
   olarak YN ÖKC’de benzersiz (unique) numara altında
   fişe (veya ödeme veya belgelendirme yöntemine göre
   “Bilgi Fişi”ne) dönüştürülecektir.

   1. Harici sistem, sipariĢ/adisyona istinaden iĢleme baĢlama talebini YN ÖKC‟ye iletir,
   YN ÖKC mali uygulamasından unique ID üretilmesini ister

   2. YN ÖKC mali uygulamasından unique ID üretilir ve Harici Sistem‟e paylaĢılır. Bu
   unique ID YN ÖKC‟nin EKÜ‟sünde de kayıt altına alınır.

   3. Harici sistem, YN ÖKC‟den aldığı unique ID ile SipariĢ/Adisyonu baĢlatır.
   SipariĢ/adisyonun baĢlangıcından tamamlanıncaya kadarki süreçte gerçekleĢtirilen tüm
   iĢlemler (iptal iĢlemleri dahil olmak üzere) eĢ zamanlı veya sipariĢ/adisyonun, iĢletme
   servis hazırlama birimine iletilmesi aĢamasında (sipariĢ/adisyonun kapanmasını
   beklemeksizin) YN ÖKC‟nin güvenli alanında kayıt altında tutulmalıdır.

   4. Harici sistem aracılığı ile satıĢ iĢleminin tamamlanıp sonlandırılması ile birlikte YN
   ÖKC‟nin güvenli bir alanında tutulan satıĢ iĢlemine ait mali veriler eksiksiz olarak
   YN ÖKC‟de benzersiz (unique) numara altında fiĢe (veya ödeme veya belgelendirme
   yöntemine göre “Bilgi FiĢi”ne) dönüĢtürülecektir.

MODEL 2 - SĠPARĠġ GĠRĠġĠNĠN EL TERMĠNALĠNDEN ALINDIĞI VE
ÖDEMENĠN KASĠYERĠN ÖNÜNDE YAPILDIĞI DURUM

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
123

   GMP-3 SPESİFİKASYONLARI

   Harici sistem, El Terminalinin
   El Terminali «Masa aç/   2   «Masa aç/spiarişe başla»   Kasada Ödeme
   1   spiarişe başla» talebini   talebine istinaden işleme
   Harici sisteme iletir.   başlama talebini YNÖKC’ye iletir
   ve YN ÖKC mali uygulamasından
   unique ID üretilmesini ister.
   El
Terminali

   4   3

   Harici sistem, YN ÖKC’den   YN ÖKC mali uygulamasından
   aldığı unique ID ile Sipariş/   unique ID üretilir ve Harici Sistem’e   EFT/ POS Özellikli YN ÖKC   Basit/Bilgisayar Bağlantılı YN ÖKC
   Adisyonu başlatır ve El   paylaşılır. Bu unique ID YN ÖKC’nin
   Terminali, Harici Sistem   EKÜ’sünde de kayıt altına alınır.   Harici sistem ile kablolu   Harici sistem ve Harici EFT/POS
   üzerinden masa açma/   GMP-3 bağlantılı Masaüstü   cihazı ile kablolu GMP-3 bağlantılı
   siparişe başlama iznini alır.   Kullanım   kullanım

   5   Sipariş/adisyonun başlangıcından tamamlanıncaya kadarki
   süreçte gerçekleştirilen tüm işlemler (iptal işlemleri dahil
   olmak üzere) eş zamanlı veya sipariş/adisyonun, işletme
   servis hazırlama birimine iletilmesi aşamasında (sipariş/
   adisyonun kapanmasını beklemeksizin) YN ÖKC’nin güvenli
   alanında kayıt altında tutulmalıdır.

   Harici sistem aracılığı ile satış işleminin tamamlanıp
   6
   sonlandırılması ile birlikte YN ÖKC’nin güvenli bir
   alanında tutulan satış işlemine ait mali veriler eksiksiz
   olarak YN ÖKC’de benzersiz (unique) numara altında
   fişe (veya ödeme veya belgelendirme yöntemine göre
   “Bilgi Fişi”ne) dönüştürülecektir.

   1. El Terminali «Masa aç/spiariĢe baĢla» talebini Harici sisteme iletir.

   2. Harici sistem, El Terminalinin «Masa aç/spiariĢe baĢla» talebine istinaden iĢleme
   baĢlama talebini YNÖKC‟ye iletir ve YN ÖKC mali uygulamasından unique ID
   üretilmesini ister.

   3. YN ÖKC mali uygulamasından unique ID üretilir ve Harici Sistem‟e paylaĢılır. Bu
   unique ID YN ÖKC‟nin EKÜ‟sünde de kayıt altına alınır.

   4. Harici sistem, YN ÖKC‟den aldığı unique ID ile SipariĢ/Adisyonu baĢlatır ve El
   Terminali, Harici Sistem üzerinden masa açma/sipariĢe baĢlama iznini alır.

   5. SipariĢ/adisyonun baĢlangıcından tamamlanıncaya kadarki süreçte gerçekleĢtirilen tüm
   iĢlemler (iptal iĢlemleri dahil olmak üzere) eĢ zamanlı veya sipariĢ/adisyonun, iĢletme
   servis hazırlama birimine iletilmesi aĢamasında (sipariĢ/adisyonun kapanmasını
   beklemeksizin) YN ÖKC‟nin güvenli alanında kayıt altında tutulmalıdır.

   6. Harici sistem aracılığı ile satıĢ iĢleminin tamamlanıp sonlandırılması ile birlikte YN
   ÖKC‟nin güvenli bir alanında tutulan satıĢ iĢlemine ait mali veriler eksiksiz olarak
   YN ÖKC‟de benzersiz (unique) numara altında fiĢe (veya ödeme veya belgelendirme
   yöntemine göre “Bilgi FiĢi”ne) dönüĢtürülecektir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
124

   GMP-3 SPESİFİKASYONLARI

MODEL 3-A - SĠPARĠġĠN EL TERMĠNALĠNDEN ALINDIĞI VE ÖDEMENĠN
MASTER ÖKC ĠLE AYNI ÖKC TSM MERKEZĠ ÜZERĠNDE ÇALIġAN, FARKLI
YN ÖKC’DEN YAPILDIĞI DURUM
   Tahsilatı gerçekleştiren EFT/POS Özellikli YN ÖKC’den
   alınan fiş bilgisi Harici sisteme iletilir, Harici sistemde   11
   oluşturulmuş olan Unique ID bu fiş bilgisi ile kapatılır.

   Harici sistem, El Terminalinin
   «Masa aç/spiarişe başla»
   El Terminali «Masa aç/   2
   talebine istinaden işleme   MASTER ÖKC
   1   spiarişe başla» talebini   başlama talebini Master ÖKC’ye
   Harici sisteme iletir.   iletir ve Master ÖKC mali
   uygulamasından unique ID
   üretilmesini ister.
   El
   Terminali

   4   3

   Harici sistem, Master   Master ÖKC mali uygulamasından
   unique ID üretilir ve Harici Sistem’e   EFT/ POS Özellikli   Basit/Bilgisayar Bağlantılı
   ÖKC’den aldığı unique ID ile   Master ÖKC   Master ÖKC
   Sipariş/Adisyonu başlatır ve   paylaşılır. Bu unique ID, Master
   El Terminali, Harici Sistem   ÖKC’nin EKÜ’sünde de kayıt altına
   alınır.   Harici sistem ile kablolu   Harici sistem ve Harici EFT/POS
   üzerinden masa açma/   GMP-3 bağlantılı Masaüstü   cihazı ile kablolu GMP-3 bağlantılı
   siparişe başlama iznini alır.   Kullanım   kullanım

   5   Sipariş/adisyonun başlangıcından tamamlanıncaya kadarki
   süreçte gerçekleştirilen tüm işlemler (iptal işlemleri dahil
   olmak üzere) eş zamanlı veya sipariş/adisyonun, işletme   6   10
   servis hazırlama birimine iletilmesi aşamasında (sipariş/
   adisyonun kapanmasını beklemeksizin) Master ÖKC’nin Harici sistem aracılığı ile satış işleminin   Tahsilatı gerçekleştiren
   güvenli alanında kayıt altında tutulmalıdır.   tamamlanıp sonlandırılması ile birlikte   EFT/POS Özellikli YN
   Master ÖKC’nin güvenli bir alanında   ÖKC’den alınan fiş bilgisi
   tutulan satış işlemine ait mali veriler,   Master ÖKC’ye iletilir.
   Master ÖKC ile aynı ÖKC TSM Merkezi
   üzerinde faaliyet gösteren EFT/POS
   özellikli YN ÖKC’ye iletilmek üzere ÖKC
   TSM Merkezine iletilir.

   ÖKC
   TSM Merkezi

   EFT/POS özellikli YN
   Tahsilatı gerçekleştirecek olan   ÖKC’nin, Master
   EFT/POS özellikli YN ÖKC, Master   ÖKC’den aldığı unique
   ÖKC’nin gönderdiği sipariş/   ID altında oluşturduğu
   7   9
   adisyon bilgilerini alır ve ilgili   fiş bilgisi Master
   Unique ID’ye karşılık tahsilatı   ÖKC’ye iletilmek üzere
   gerçekleştirir   ÖKC TSM Merkezine
   dönülür.
   Benzersiz (unique) numara altında
   EFT/POS özellikli YN ÖKC’ye iletilen
   satış işlemine ait mali veriler fişe
   8
   (veya ödeme veya belgelendirme
   yöntemine göre “Bilgi Fişi”ne)
   dönüştürülür.

   1. El Terminali «Masa aç/spiariĢe baĢla» talebini Harici sisteme iletir.

   2. Harici sistem, El Terminalinin «Masa aç/spiariĢe baĢla» talebine istinaden iĢleme
   baĢlama talebini Master ÖKC‟ye iletir ve Master ÖKC mali uygulamasından unique
   ID üretilmesini ister.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
125

   GMP-3 SPESİFİKASYONLARI

   3. Master ÖKC mali uygulamasından unique ID üretilir ve Harici Sistem‟e paylaĢılır. Bu
   unique ID, Master ÖKC‟nin EKÜ‟sünde de kayıt altına alınır.

   4. Harici sistem, Master ÖKC‟den aldığı unique ID ile SipariĢ/Adisyonu baĢlatır ve El
   Terminali, Harici Sistem üzerinden masa açma/sipariĢe baĢlama iznini alır.

   5. SipariĢ/adisyonun baĢlangıcından tamamlanıncaya kadarki süreçte gerçekleĢtirilen tüm
   iĢlemler (iptal iĢlemleri dahil olmak üzere) eĢ zamanlı veya sipariĢ/adisyonun, iĢletme
   servis hazırlama birimine iletilmesi aĢamasında (sipariĢ/adisyonun kapanmasını
   beklemeksizin) Master ÖKC‟nin güvenli alanında kayıt altında tutulmalıdır.

   6. Harici sistem aracılığı ile satıĢ iĢleminin tamamlanıp sonlandırılması ile birlikte
   Master ÖKC‟nin güvenli bir alanında tutulan satıĢ iĢlemine ait mali veriler, Master
   ÖKC ile aynı ÖKC TSM Merkezi üzerinde faaliyet gösteren EFT/POS özellikli YN
   ÖKC‟ye iletilmek üzere ÖKC TSM Merkezine iletilir.

   7. Tahsilatı gerçekleĢtirecek olan EFT/POS özellikli YN ÖKC, Master ÖKC‟nin
   gönderdiği sipariĢ/adisyon bilgilerini alır ve ilgili Unique ID‟ye karĢılık tahsilatı
   gerçekleĢtirir.

   8. Benzersiz (unique) numara altında EFT/POS özellikli YN ÖKC‟ye iletilen satıĢ
   iĢlemine ait mali veriler fiĢe (veya ödeme veya belgelendirme yöntemine göre “Bilgi
   FiĢi”ne) dönüĢtürülür.

   9. EFT/POS özellikli YN ÖKC‟nin, Master ÖKC‟den aldığı unique ID altında
   oluĢturduğu fiĢ bilgisi Master ÖKC‟ye iletilmek üzere ÖKC TSM Merkezine dönülür.

   10. Tahsilatı gerçekleĢtiren EFT/POS Özellikli YN ÖKC‟den alınan fiĢ bilgisi Master
   ÖKC‟ye iletilir.

   11. Tahsilatı gerçekleĢtiren EFT/POS Özellikli YN ÖKC‟den alınan fiĢ bilgisi Harici
   sisteme iletilir, Harici sistemde oluĢturulmuĢ olan Unique ID bu fiĢ bilgisi ile kapatılır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
126

   GMP-3 SPESİFİKASYONLARI

MODEL 3-B - SĠPARĠġĠN EL TERMĠNALĠNDEN ALINDIĞI VE ÖDEMENĠN
MASTER ÖKC’DEN FARKLI ÖKC TSM MERKEZĠ ÜZERĠNDE ÇALIġAN,
FARKLI YN ÖKC’DEN YAPILDIĞI DURUM
   Tahsilatı gerçekleştirecek olan EFT/POS özellikli YN
   ÖKC, Harici Sistemin gönderdiği sipariş/adisyon
   7   bilgilerini alır ve ilgili Unique ID’ye karşılık tahsilatı
   gerçekleştirir

   ÖKC   8
   TSM Merkezi   EFT/POS özellikli YN ÖKC’nin, Master
   9   ÖKC’den aldığı unique ID altında   Benzersiz (unique) numara altında
   oluşturduğu fiş bilgisi Master ÖKC’ye   EFT/POS özellikli YN ÖKC’ye iletilen
   iletilmek üzere ÖKC TSM Merkezine   satış işlemine ait mali veriler fişe
   dönülür.   (veya ödeme veya belgelendirme
   10
   yöntemine göre “Bilgi Fişi”ne)
   Tahsilatı gerçekleştiren EFT/   dönüştürülür.
   Harici sistem aracılığı ile satış   POS Özellikli YN ÖKC’den alınan
   işleminin tamamlanıp   fiş bilgisi Harici sisteme iletilir.
   sonlandırılması ile birlikte; satış
   işlemine ait mali veriler, Master   Tahsilatı gerçekleştiren EFT/POS Özellikli YN ÖKC’den alınan fiş bilgisi Harici
   ÖKC ile farklı ÖKC TSM Merkezi   Sistem tarafından Master ÖKC’ye iletilir, Master ÖKC’de ki Unique ID bu fiş   11
   üzerinde faaliyet gösteren EFT/   bilgisi ile kapatılır
   POS özellikli YN ÖKC’ye iletilmek
   üzere, Harici Sistem tarafından
   ÖKC TSM Merkezine iletilir.   Harici sistem, El Terminalinin «Masa
   6   aç/siparişe başla» talebine istinaden   MASTER ÖKC
   işleme başlama talebini Master
 El Terminali «Masa aç/   ÖKC’ye iletir ve Master ÖKC mali
 spiarişe başla» talebini   uygulamasından unique ID
  Harici sisteme iletir.  1   üretilmesini ister.   2

   El
Terminali

   4   3

   Harici sistem, Master   YN ÖKC mali uygulamasından
   unique ID üretilir ve Harici Sistem’e   EFT/ POS Özellikli   Basit/Bilgisayar Bağlantılı
   ÖKC’den aldığı unique ID ile   Master ÖKC   Master ÖKC
   Sipariş/Adisyonu başlatır ve   paylaşılır. Bu unique ID, Master
   El Terminali, Harici Sistem   ÖKC’nin EKÜ’sünde de kayıt altına
   alınır.   Harici sistem ile kablolu   Harici sistem ve Harici EFT/POS
   üzerinden masa açma/   GMP-3 bağlantılı Masaüstü   cihazı ile kablolu GMP-3 bağlantılı
   siparişe başlama iznini alır.   Kullanım   kullanım

   5   Sipariş/adisyonun başlangıcından tamamlanıncaya kadarki
   süreçte gerçekleştirilen tüm işlemler (iptal işlemleri dahil
   olmak üzere) eş zamanlı veya sipariş/adisyonun, işletme
   servis hazırlama birimine iletilmesi aşamasında (sipariş/
   adisyonun kapanmasını beklemeksizin) Master ÖKC’nin
   güvenli alanında kayıt altında tutulmalıdır.

   1. El Terminali «Masa aç/spiariĢe baĢla» talebini Harici sisteme iletir.

   2. Harici sistem, El Terminalinin «Masa aç/sipariĢe baĢla» talebine istinaden iĢleme
   baĢlama talebini Master ÖKC‟ye iletir ve Master ÖKC mali uygulamasından unique
   ID üretilmesini ister.

   3. YN ÖKC mali uygulamasından unique ID üretilir ve Harici Sistem‟e paylaĢılır. Bu
   unique ID, Master ÖKC‟nin EKÜ‟sünde de kayıt altına alınır.

   4. Harici sistem, Master ÖKC‟den aldığı unique ID ile SipariĢ/Adisyonu baĢlatır ve El
   Terminali, Harici Sistem üzerinden masa açma/sipariĢe baĢlama iznini alır.

   5. SipariĢ/adisyonun baĢlangıcından tamamlanıncaya kadarki süreçte gerçekleĢtirilen tüm
   iĢlemler (iptal iĢlemleri dahil olmak üzere) eĢ zamanlı veya sipariĢ/adisyonun, iĢletme

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
127

   GMP-3 SPESİFİKASYONLARI

   servis hazırlama birimine iletilmesi aĢamasında (sipariĢ/adisyonun kapanmasını
   beklemeksizin) Master ÖKC‟nin güvenli alanında kayıt altında tutulmalıdır.

   6. Harici sistem aracılığı ile satıĢ iĢleminin tamamlanıp sonlandırılması ile birlikte; satıĢ
   iĢlemine ait mali veriler, Master ÖKC ile farklı ÖKC TSM Merkezi üzerinde faaliyet
   gösteren EFT/POS özellikli YN ÖKC‟ye iletilmek üzere, Harici Sistem tarafından
   ÖKC TSM Merkezine iletilir.

   7. Tahsilatı gerçekleĢtirecek olan EFT/POS özellikli YN ÖKC, Harici Sistemin
   gönderdiği sipariĢ/adisyon bilgilerini alır ve ilgili Unique ID‟ye karĢılık tahsilatı
   gerçekleĢtirir

   8. Benzersiz (unique) numara altında EFT/POS özellikli YN ÖKC‟ye iletilen satıĢ
   iĢlemine ait mali veriler fiĢe (veya ödeme veya belgelendirme yöntemine göre “Bilgi
   FiĢi”ne) dönüĢtürülür.

   9. EFT/POS özellikli YN ÖKC‟nin, Master ÖKC‟den aldığı unique ID altında
   oluĢturduğu fiĢ bilgisi Master ÖKC‟ye iletilmek üzere ÖKC TSM Merkezine dönülür.

   10. Tahsilatı gerçekleĢtiren EFT/POS Özellikli YN ÖKC‟den alınan fiĢ bilgisi Harici
   sisteme iletilir.

   11. Tahsilatı gerçekleĢtiren EFT/POS Özellikli YN ÖKC‟den alınan fiĢ bilgisi Harici
   Sistem tarafından Master ÖKC‟ye iletilir, Master ÖKC‟de ki Unique ID bu fiĢ bilgisi
   ile kapatılır

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
128

   GMP-3 SPESİFİKASYONLARI

MODEL 4-A - SĠPARĠġĠN EFT-POS ÖZELLĠKLĠ YN ÖKC’DEN ALINDIĞI VE
ÖDEMENĠN DE AYNI YN ÖKC’DEN YAPILDIĞI DURUM

   Restoran otomasyon programı EFT/POS   YN ÖKC’nin ürettiği Unique ID ve
   özellikli YN ÖKC’ler üzerinde   1   2   sipariş/adisyon bilgileri ÖKC TSM
   ÖKC   Merkezinden Harici Sisteme iletilir.
   çalışmaktadır ve masalardan sipariş/
   TSM Merkezi
   adisyon girişleri YN ÖKC ile
   yapılmaktadır.   Sipariş/adisyonun başlangıcından
   tamamlanıncaya kadar ki süreçte
   EFT/POS özellikli YN ÖKC kullanılarak   YN ÖKC’nin ürettiği fiş   gerçekleştirilen tüm işlemler (iptal
   Fiş bilgisi Harici Sisteme de   bilgisi ÖKC TSM   işlemleri dahil olmak üzere) eş
   işleme başlanır. Unique ID, YN ÖKC mali
   4   iletilmek üzere ÖKC TSM   Merkezinden Harici   zamanlı veya sipariş/adisyonun,
   uygulaması aracılığı ile üretilir. Bu
   Merkezine gönderilir.   Sisteme iletilir.   işletme servis hazırlama birimine
   unique ID ve sipariş/adisyon bilgileri YN
   ÖKC’nin EKÜ’sünde kayıt altına   5   iletilmesi aşamasında (sipariş/
   alınırarak, Harici Sisteme de iletilmek   Harici sistemde de   adisyonun kapanmasını
   üzere ÖKC TSM Merkezine gönderilir.   sipariş / adisyon   beklemeksizin) ÖKC TSM Merkezi
   kapatılır.   üzerinden Harici Sisteme
   iletilmelidir.

   Tahsilat gerçekleştirilerek işlem ilgili
   YN ÖKC’den sonlandırılır.
   3

   Benzersiz (unique) numara altında
   EFT/POS özellikli YN ÖKC’de kayıt
   altına alınan mali veriler fişe (veya
   ödeme veya belgelendirme
   yöntemine göre “Bilgi Fişi”ne)
   dönüştürülür.

   1. Restoran otomasyon programı EFT/POS özellikli YN ÖKC‟ler üzerinde çalıĢmaktadır
   ve masalardan sipariĢ/adisyon giriĢleri YN ÖKC ile yapılmaktadır. EFT/POS özellikli
   YN ÖKC kullanılarak iĢleme baĢlanır. Unique ID, YN ÖKC mali uygulaması aracılığı
   ile üretilir. Bu unique ID ve sipariĢ/adisyon bilgileri YN ÖKC‟nin EKÜ‟sünde kayıt
   altına alınırarak, Harici Sisteme de iletilmek üzere ÖKC TSM Merkezine gönderilir.

   2. YN ÖKC‟nin ürettiği Unique ID ve sipariĢ/adisyon bilgileri ÖKC TSM Merkezinden
   Harici Sisteme iletilir. SipariĢ/adisyonun baĢlangıcından tamamlanıncaya kadar ki
   süreçte gerçekleĢtirilen tüm iĢlemler (iptal iĢlemleri dahil olmak üzere) eĢ zamanlı
   veya sipariĢ/adisyonun, iĢletme servis hazırlama birimine iletilmesi aĢamasında
   (sipariĢ/adisyonun kapanmasını beklemeksizin) ÖKC TSM Merkezi üzerinden Harici
   Sisteme iletilmelidir.

   3. Tahsilat gerçekleĢtirilerek iĢlem ilgili YN ÖKC‟den sonlandırılır. Benzersiz (unique)
   numara altında EFT/POS özellikli YN ÖKC‟de kayıt altına alınan mali veriler fiĢe
   (veya ödeme veya belgelendirme yöntemine göre “Bilgi FiĢi”ne) dönüĢtürülür.

   4. FiĢ bilgisi Harici Sisteme de iletilmek üzere ÖKC TSM Merkezine gönderilir.

   5. YN ÖKC‟nin ürettiği fiĢ bilgisi ÖKC TSM Merkezinden Harici Sisteme iletilir. Harici
   sistemde de sipariĢ / adisyon kapatılır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
129

   GMP-3 SPESİFİKASYONLARI

MODEL 4-B - SĠPARĠġĠN EFT-POS ÖZELLĠKLĠ YN ÖKC’DEN ALINDIĞI,
ÖDEMENĠN AYNI ÖKC TSM MERKEZĠ ÜZERĠNDE ÇALIġAN, FARKLI YN
ÖKC’DEN YAPILDIĞI DURUM

Restoran otomasyon programı EFT/POS   YN ÖKC’nin ürettiği Unique ID ve
   özellikli YN ÖKC’ler üzerinde   1   2   sipariş/adisyon bilgileri ÖKC TSM
   ÖKC   Merkezinden Harici Sisteme iletilir.
 çalışmaktadır ve masalardan sipariş/
   TSM Merkezi
   adisyon girişleri YN ÖKC ile
   yapılmaktadır.   Sipariş/adisyonun başlangıcından
   ÖKC TSM Merkezi   tamamlanıncaya kadar ki süreçte
   siparişi/adisyonu açan   YN ÖKC’nin ürettiği fiş   gerçekleştirilen tüm işlemler (iptal
  EFT/POS özellikli YN ÖKC kullanılarak
   YN ÖKC’ye fiş bilgisini   bilgisi ÖKC TSM   işlemleri dahil olmak üzere) eş
işleme başlanır. Unique ID, YN ÖKC mali
   döner. YN ÖKC   Merkezinden Harici   zamanlı veya sipariş/adisyonun,
   uygulaması aracılığı ile üretilir. Bu
   EKÜ’sünde kayıtlı   Sisteme iletilir.   işletme servis hazırlama birimine
unique ID ve sipariş/adisyon bilgileri YN
   Unique ID bu fiş bilgisi   7   iletilmesi aşamasında (sipariş/
   ÖKC’nin EKÜ’sünde kayıt altına
   ile kapatılır.   Harici sistemde de   adisyonun kapanmasını
  alınırarak, Harici Sisteme de iletilmek   8
  üzere ÖKC TSM Merkezine gönderilir.   sipariş / adisyon   beklemeksizin) ÖKC TSM Merkezi
   kapatılır.   üzerinden Harici Sisteme
   iletilmelidir.

   Sipariş/adisyona
   ait Unique ID ve
   3
   sipariş/adisyon
   bilgileri ÖKC
   İşlem, sipariş/adisyonu alan YN ÖKC ile aynı ÖKC
   TSM Merkezi
   TSM Merkezinde çalışan bir diğer EFT/POS özellikli
   üzerinden
   YN ÖKC’den sonlandırılmak istenirse, ilgili siparişin   4
   tahsilatı
   benzersiz (unique) numarasına ve bu Unique ID
   gerçekleştirecek
   altında kayıt altına alınan mali verilerine ÖKC TSM
   YN ÖKC’ye
   Merkezi üzerinden ulaşır.
   iletilir.
   Fiş bilgisi Harici Sisteme de
   6   iletilmek üzere ÖKC TSM
   Merkezine gönderilir.
   Tahsilat gerçekleştirilerek işlem ilgili YN
   5   ÖKC’den sonlandırılır. Benzersiz (unique)
   numara altında EFT/POS özellikli YN ÖKC’de
   kayıt altına alınan mali veriler fişe (veya
   ödeme veya belgelendirme yöntemine göre
   “Bilgi Fişi”ne) dönüştürülür.

   1. Restoran otomasyon programı EFT/POS özellikli YN ÖKC‟ler üzerinde çalıĢmaktadır
   ve masalardan sipariĢ/adisyon giriĢleri YN ÖKC ile yapılmaktadır. EFT/POS özellikli
   YN ÖKC kullanılarak iĢleme baĢlanır. Unique ID, YN ÖKC mali uygulaması aracılığı
   ile üretilir. Bu unique ID ve sipariĢ/adisyon bilgileri YN ÖKC‟nin EKÜ‟sünde kayıt
   altına alınırarak, Harici Sisteme de iletilmek üzere ÖKC TSM Merkezine gönderilir.

   2. YN ÖKC‟nin ürettiği Unique ID ve sipariĢ/adisyon bilgileri ÖKC TSM Merkezinden
   Harici Sisteme iletilir. SipariĢ/adisyonun baĢlangıcından tamamlanıncaya kadar ki
   süreçte gerçekleĢtirilen tüm iĢlemler (iptal iĢlemleri dahil olmak üzere) eĢ zamanlı
   veya sipariĢ/adisyonun, iĢletme servis hazırlama birimine iletilmesi aĢamasında
   (sipariĢ/adisyonun kapanmasını beklemeksizin) ÖKC TSM Merkezi üzerinden Harici
   Sisteme iletilmelidir.

   3. ĠĢlem, sipariĢ/adisyonu alan YN ÖKC ile aynı ÖKC TSM Merkezinde çalıĢan bir diğer
   EFT/POS özellikli YN ÖKC‟den sonlandırılmak istenirse, ilgili sipariĢin benzersiz
   (unique) numarasına ve bu Unique ID altında kayıt altına alınan mali verilerine ÖKC
   TSM Merkezi üzerinden ulaĢır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
130

   GMP-3 SPESİFİKASYONLARI

   4. SipariĢ/adisyona ait Unique ID ve sipariĢ/adisyon bilgileri ÖKC TSM Merkezi
   üzerinden tahsilatı gerçekleĢtirecek YN ÖKC‟ye iletilir.

   5. Tahsilat gerçekleĢtirilerek iĢlem ilgili YN ÖKC‟den sonlandırılır. Benzersiz (unique)
   numara altında EFT/POS özellikli YN ÖKC‟de kayıt altına alınan mali veriler fiĢe
   (veya ödeme veya belgelendirme yöntemine göre “Bilgi FiĢi”ne) dönüĢtürülür.

   6. FiĢ bilgisi Harici Sisteme de iletilmek üzere ÖKC TSM Merkezine gönderilir.

   7. YN ÖKC‟nin ürettiği fiĢ bilgisi ÖKC TSM Merkezinden Harici Sisteme iletilir.Harici
   sistemde de sipariĢ / adisyon kapatılır.

   8. ÖKC TSM Merkezi sipariĢi/adisyonu açan YN ÖKC‟ye fiĢ bilgisini döner. YN ÖKC
   EKÜ‟sünde kayıtlı Unique ID bu fiĢ bilgisi ile kapatılır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
131

   GMP-3 SPESİFİKASYONLARI

MODEL 4-C - SĠPARĠġĠN EFT-POS ÖZELLĠKLĠ YN ÖKC’DEN ALINDIĞI,
ÖDEMENĠN FARKLI ÖKC TSM MERKEZĠ ÜZERĠNDE ÇALIġAN, FARKLI YN
ÖKC’DEN YAPILDIĞI DURUM
Restoran otomasyon programı EFT/POS   YN ÖKC’nin ürettiği Unique ID ve
   özellikli YN ÖKC’ler üzerinde   1   Siparişi alan   2   sipariş/adisyon bilgileri ÖKC TSM
 çalışmaktadır ve masalardan sipariş/   YN ÖKC’nin   Merkezinden Harici Sisteme iletilir.
   ÖKC TSM
   adisyon girişleri YN ÖKC ile   Merkezi
   yapılmaktadır.   Sipariş/adisyonun başlangıcından
   ÖKC TSM Merkezi   10   tamamlanıncaya kadar ki süreçte
  EFT/POS özellikli YN ÖKC kullanılarak   siparişi/adisyonu açan   gerçekleştirilen tüm işlemler (iptal
işleme başlanır. Unique ID, YN ÖKC mali   YN ÖKC’ye fiş bilgisini   Harici Sistem, tahsilatı   işlemleri dahil olmak üzere) eş
   uygulaması aracılığı ile üretilir. Bu   döner. YN ÖKC   gerçekleştiren YN ÖKC’nin fiş   zamanlı veya sipariş/adisyonun,
unique ID ve sipariş/adisyon bilgileri YN   EKÜ’sünde kayıtlı   bilgisini, siparişi/adisyonu açan YN   işletme servis hazırlama birimine
   ÖKC’nin EKÜ’sünde kayıt altına   Unique ID bu fiş bilgisi   ÖKC’nin ÖKC TSM Merkezine iletir.   iletilmesi aşamasında (sipariş/
  alınırarak, Harici Sisteme de iletilmek   11
   ile kapatılır.   adisyonun kapanmasını
  üzere ÖKC TSM Merkezine gönderilir.   beklemeksizin) ÖKC TSM Merkezi
   üzerinden Harici Sisteme
   iletilmelidir.
   Harici sistem, ilgili sipariş/
   adisyona ait Unique ID ve mali
   4
   bilgiler tahsilatı gerçekleştirecek
   YN ÖKC’nin ÖKC TSM Merkezine   Fiş bilgisi, tahsilatı
   Tahsilatı gerçekleştirecek YN ÖKC’nin ÖKC TSM
   bildirir.   gerçekleştiren YN ÖKC’nin
   Merkezi, YN ÖKC’nin talebine istinaden ilgili   5
   9
   siparişin benzersiz (unique) numarasını ve bu   ÖKC TSM Merkezinden Harici
   Unique ID altında kayıt altına alınan mali verileri   Sisteme iletilir.
   Tahsilatı gerçekleştiren
   Harici Sistem’den sorgular.
   YN ÖKC’nin
   ÖKC TSM
   Merkezi   Fiş bilgisi Harici Sisteme
   8   iletilmek üzere ÖKC TSM
   Merkezine gönderilir.
   3
   Harici sisteden alınan ilgili
   İşlem, sipariş/adisyonu alan YN ÖKC’den farklı bir   sipariş/adisyona ait Unique ID
   ÖKC TSM Merkezinde çalışan bir diğer EFT/POS   ve mali bilgiler tahsilatı
   özellikli YN ÖKC’den sonlandırılmak istenirse, ilgili   gerçekleştirecek YN ÖKC’ye
   siparişin benzersiz (unique) numarasına ve bu   iletilir.
   6
   Unique ID altında kayıt altına alınan mali
   verilerine, kendi ÖKC TSM Merkezinden sorgular.

   Tahsilat gerçekleştirilerek, işlem ilgili YN
   7   ÖKC’den sonlandırılır. Benzersiz (unique)
   numara altında EFT/POS özellikli YN ÖKC’de
   kayıt altına alınan mali veriler fişe (veya
   ödeme veya belgelendirme yöntemine göre
   “Bilgi Fişi”ne) dönüştürülür.

   1. Restoran otomasyon programı EFT/POS özellikli YN ÖKC‟ler üzerinde çalıĢmaktadır
   ve masalardan sipariĢ/adisyon giriĢleri YN ÖKC ile yapılmaktadır. EFT/POS özellikli
   YN ÖKC kullanılarak iĢleme baĢlanır. Unique ID, YN ÖKC mali uygulaması aracılığı
   ile üretilir. Bu unique ID ve sipariĢ/adisyon bilgileri YN ÖKC‟nin EKÜ‟sünde kayıt
   altına alınırarak, Harici Sisteme de iletilmek üzere ÖKC TSM Merkezine gönderilir.

   2. YN ÖKC‟nin ürettiği Unique ID ve sipariĢ/adisyon bilgileri ÖKC TSM Merkezinden
   Harici Sisteme iletilir. SipariĢ/adisyonun baĢlangıcından tamamlanıncaya kadar ki
   süreçte gerçekleĢtirilen tüm iĢlemler (iptal iĢlemleri dahil olmak üzere) eĢ zamanlı
   veya sipariĢ/adisyonun, iĢletme servis hazırlama birimine iletilmesi aĢamasında
   (sipariĢ/adisyonun kapanmasını beklemeksizin) ÖKC TSM Merkezi üzerinden Harici
   Sisteme iletilmelidir.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
132

   GMP-3 SPESİFİKASYONLARI

   3. ĠĢlem, sipariĢ/adisyonu alan YN ÖKC‟den farklı bir ÖKC TSM Merkezinde çalıĢan
   bir diğer EFT/POS özellikli YN ÖKC‟den sonlandırılmak istenirse, ilgili sipariĢin
   benzersiz (unique) numarasına ve bu Unique ID altında kayıt altına alınan mali
   verilerine, kendi ÖKC TSM Merkezinden sorgular.

   4. Tahsilatı gerçekleĢtirecek YN ÖKC‟nin ÖKC TSM Merkezi, YN ÖKC‟nin talebine
   istinaden ilgili sipariĢin benzersiz (unique) numarasını ve bu Unique ID altında kayıt
   altına alınan mali verileri Harici Sistem‟den sorgular.

   5. Harici sistem, ilgili sipariĢ/adisyona ait Unique ID ve mali bilgiler tahsilatı
   gerçekleĢtirecek YN ÖKC‟nin ÖKC TSM Merkezine bildirir.

   6. Harici sisteden alınan ilgili sipariĢ/adisyona ait Unique ID ve mali bilgiler tahsilatı
   gerçekleĢtirecek YN ÖKC‟ye iletilir.

   7. Tahsilat gerçekleĢtirilerek, iĢlem ilgili YN ÖKC‟den sonlandırılır. Benzersiz (unique)
   numara altında EFT/POS özellikli YN ÖKC‟de kayıt altına alınan mali veriler fiĢe
   (veya ödeme veya belgelendirme yöntemine göre “Bilgi FiĢi”ne) dönüĢtürülür.

   8. FiĢ bilgisi Harici Sisteme iletilmek üzere ÖKC TSM Merkezine gönderilir.

   9. FiĢ bilgisi, tahsilatı gerçekleĢtiren YN ÖKC‟nin ÖKC TSM Merkezinden Harici
   Sisteme iletilir.

   10. Harici Sistem, tahsilatı gerçekleĢtiren YN ÖKC‟nin fiĢ bilgisini, sipariĢi/adisyonu
   açan YN ÖKC‟nin ÖKC TSM Merkezine iletir.

   11. ÖKC TSM Merkezi sipariĢi/adisyonu açan YN ÖKC‟ye fiĢ bilgisini döner. YN ÖKC
   EKÜ‟sünde kayıtlı Unique ID bu fiĢ bilgisi ile kapatılır.

YN   ÖKC   -   Harici   Donanım   ve   Yazılım   Haberleşme   Protokolü   GMP-3   Sürüm   4.0
133
