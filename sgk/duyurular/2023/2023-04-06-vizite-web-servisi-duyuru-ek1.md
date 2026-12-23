---
tur: Duyuru eki
baslik: "Vizite Web Servisi Duyuru.pdf"
duyuru: "Vizite Web Servisi Duyuru"
tarih: 2023-04-06
kaynak: https://www.sgk.gov.tr/Download/DownloadFile?f=e2dcf851-9220-4300-b4b6-32a844633041.pdf&d=f916f49e-ce45-41dc-873a-55d02fed978c
sha256: c7a3feb7b68f3f84e8ed57a568ee26815c757dbb00230bb76d7f2754930a84b4
yontem: pdftotext
alindi: 2026-12-22
---

# Vizite Web Servisi Duyuru.pdf

WS_VİZİTE
   (4/A ÇALIŞANLAR İÇİN ÇALIŞMADI BİLDİRİM WEB SERVİSİ)

   WEB UYGULAMASI OLMAKSIZIN BİLDİRİM YAPILMASINI SAĞLAMAK
AMACIYLA HALİ HAZIRDA KULLANILAN BİLGİ SİSTEMLERİ OTOMASYON
YAZILIMLARINA ENTEGRE OLACAK ŞEKİLDE VE AŞAĞIDAKİ METOTLAR
DAHİLİNDE HAZIRLANAN WS-VİZİTE WEB SERVİSİ GÜNCELLENMİŞTİR.
   TÜM İLGİLİLERE DUYURULUR.

URL : https://uyg.sgk.gov.tr/Ws_Vizite/services/ViziteGonder
   AÇIKLAMA:
   Rapor okuma metotları her seferinde gönderilen tarihten küçük olan 100 rapor bilgisini
dönmektedir. Tekrar sorgulama yapıldığında bu raporların sorgu dışı kalması için bilişim sistemine
kaydedildikten sonra “RaporOkunduKapat” metodu ile kapatılması gerekmektedir. Bu metot, raporu
başarılı bir şekilde okunduğunu ve bir sonraki sorguya dahil olması gerektiğini belirtmektedir. Okunan
raporların okundu olarak işaretlenmemesi diğer raporlara erişimi engelleyecektir.
   Çalışılmadığına dair bildirim işleminin yapıldığı https://uyg.sgk.gov.tr/vizite/welcome.do
uygulamasında geçerli kurallar, web servis için de geçerlidir. Aşağıda yer alan hata kodları ile
karşılaşılmaması için gerekli kontrollerin kaynak sistemde yapıldıktan sonra metotların kullanılması
sistemin sağlıklı çalışması için uygun olacaktır.

   1

   METODLAR

   Metot Adı   Görevi
1   wsLogin   Webservis metotlarını kullanabilmek için kimlik
   doğrulama yapar. Sonucunda 30 dakikalık
   usrToken üretir.
2   RaporAramaTarihile   Poliklinik tarihi, Girilen Tarihten küçük olup,
   seçilen vaka türünde olan işveren yanında
   çalışan sigortalılara ait rapor özet bilgileri
   listelenir.
3   RaporAramaKimlikNo   Kimlik No ile işveren yanında çalışan
   sigortalılara ait rapor özet bilgileri listelenir.
4   RaporOnay   1. Veya 2. Metot ile işveren tarafından
   görüntülenen raporun ID si ile bu rapora
   çalışmazlık beyanı alınır
5   PersonelimDegildir   Kendine ait olmayan sigortalıyı ait olduğu
   işyerine aktarır
6   IsverenIletisimBilgileri   İşveren İletişim Bilgileri Ekler
7   IsverenIletisimBilgileriGorontu   İşveren İletişim Bilgileri Görüntüler
8   OnaylıRaporlarTarihile   İşyerine ait girilen tarih aralığındaki Onaylı tüm
   raporları getiriliyor
9   RaporOkunduKapat   Okunan raporların kapanma işlemini yapar
10   OnaylIptal   İşyerine ait çalışan kişinin onaylanmış raporun
   onay (çalışmazlık bildirimi) iptali sağlanır.
11   ManuelCalismazlikBildirimiGiris   Manuel Çalışılmadığına dair bildirim işlemleri
   yapmasını sağlar işverenin
12   ManuelCalısmazlıkBildirimiGoruntu   Kimlik No ile işveren yanında çalışan
   sigortalılara ait manuel yapılan çalışmazlık
   bildirimleri görüntülenir
13   ManuelCalısmazlıkBildirimiSil   Kimlik No ile işveren yanında çalışan
   sigortalılara ait manuel yapılan çalışmazlık
   bildirimleri silinir.
14   HasIsKazSorguTCile   İş Kazası hastane provizyonun kimlik
   numarası ile sorgulandığı listedir.
15   HasIsKazSorguTarihle   İş Kazası hastane provizyonun iki tarih
   aralığında sorgulamasını listeler.
16   HasIsKazSorguKapat   14 ve 15 nolu metodlar ile okunan ve kendi
   sisteminize kaydedilen hastane iş kazası vaka
   türünde provizyonun kapatılmasını ve 15 nolu
   metod ile ilk 100 kayıt okunabildiğinden listeye
   tekrar girmemesi sağlanmış olur.
   Kapatılmış olması 14 nolu metod ile okunmasına
   engel değildir.
17   MahsuplastirmaOnayListesiSorguTarihle   Ödenek tutarının sigortalıya işveren
   tarafından ödendiği ve mahsuplaşmanın
   dair onay verilecek raporlar listesinin tarihe
   göre sorgulandığı listedir.
18   MahsuplastirmaOnayListesiSorguKimlikNo   Ödenek tutarının sigortalıya işveren
   tarafından ödendiği ve mahsuplaşmanın
   dair onay verilecek raporlar listesinin kimlik
   numarasına göre sorgulandığı listedir.
19   MahsuplastirmaOnay   17 veya 18 numaralı metotların id si ile çalışır.

20   MahsuplastirmaOnaylananOdemeListesiSorguTarihle   Mahsuplaşma onay işlemi yapılmış kayıtların
   tarihe göre sorgulandığı listedir.
21   MahsuplastirmaOnaylananOdemeListesiSorguKimlikNo   Mahsuplaşma onay işlemi yapılmış kayıtların
   kimlik numarasına göre sorgulandığı
   listedir.

   2

22   IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguTarihle   Kurum tarafından işveren borcuna mahsup
   işlemi gerçekleştirilen kayıtların tarihe göre
   sorgulandığı listedir.
23   IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguKimlikNo   Kurum tarafından işveren borcuna mahsup
   işlemi gerçekleştirilen kayıtların kimlik
   numarasına göre sorgulandığı listedir.

   METOT 1: wsLogin

   Aldığı parametreler   Veri Tipi (insert)   Açıklama
   KullaniciAdi   CHAR(11)   Vizite uygulamasındaki Kullanıcı Kodu
   İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
   Ws Şifre   CHAR(36)   Vizite uygulamasındaki Şifre

   METOT 2: RaporAramaTarihile

   Aldığı parametreler   Veri Tipi (insert)   Açıklama
   KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
   İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
   WsToken   CHAR(36)   wsLogin metodundan alınan cevap
   Tarih   Tarih(dd.mm.yyyy)   Gönderilen tarihten küçük poliklinik tarihine sahip olan ilk 100 açık
   rapor dönecektir.

   METOT 3: RaporAramaKimlikNo

   Aldığı parametreler   Veri Tipi (insert)   Açıklama
   KullaniciAdi,   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
   İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
   WsToken,   CHAR(36)   WsLogin cevabı dönen
   TCKimlikNo   DECIMAL(11)   İşyerinde çalışan sigortalı TC Kimlik No

   METOT 4: RaporOnay

   Aldığı parametreler   Veri Tipi (insert)   Açıklama
   KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
   İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
   WsToken   CHAR(36)   WsLogin cevabı dönen
   TCKimlikNo   DECIMAL(11)   İşyerinde çalışan sigortalı TC Kimlik No
   Vaka   DECIMAL(1)   Vaka(İş Kazası(1), Meslek Hastalığı (2), Hastalık(3), Analık(4))
   MedulaRaporId   DECIMAL(18)   Rapor Id
   Tarih   Tarih(dd.mm.yyyy)   Sorgulanacak Tarih
   NitelikDurumu   CHAR(1)   (Çalışmamıştır (0),Çalışmıştır(1))

   METOT 5: PersonelimDegildir

   Aldığı parametreler   Veri Tipi (insert)   Açıklama
   KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
   İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
   WsToken   CHAR(36)   WsLogin cevabı dönen
   TCKimlikNo   DECIMAL(11)   İşyerinde çalışan sigortalı TC Kimlik NO
   Vaka   DECIMAL(1)   Vaka (İş Kazası(1), Hastalık(3), Analık(4))
   MedulaRaporId   DECIMAL(18)   Rapor Id

   3

METOT 6: IsverenIletisimBilgileri

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 E-Posta   CHAR(50)   İşyerine ait e-posta
 Cep Telefonu   CHAR(11)   İşyerine ait telefon

METOT 7: IsverenIletisimBilgileriGorontu

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen

METOT 8: OnaylıRaporlarTarihile

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 Tarih1   Tarih(dd.mm.yyyy)   Sorgulanacak tarih (başlama)
 Tarih2   Tarih(dd.mm.yyyy)   Sorgulanacak tarih (Bitiş)

METOT 9: RaporOkunduKapat

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 MedulaRaporId   DECIMAL(18)   Rapor Id

METOT 10: OnaylIptal

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 MedulaRaporId   DECIMAL(18)   Rapor Id

METOT 11: ManuelCalismazlikBildirimiGiris

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 TCKimlikNo   DECIMAL(11)   İşyerinde çalışan sigortalı TC Kimlik NO
 RaporBaslangıc Tarihi   Tarih(dd.mm.yyyy)   Rapor Başlangıç tarihi
 İşe Başlama Tarihi   Tarih(dd.mm.yyyy)   İşe Başlama tarihi
 Nitelik Durumu   CHAR(1)   İstirahat Döneminde çalıştı mı ? Evet(E)-Hayır(H)

METOT 12: ManuelCalısmazlıkBildirimiGoruntu

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 TCKimlikNo   DECIMAL(11)   İşyerinde çalışan sigortalı TC Kimlik NO

   4

METOT 13: ManuelCalısmazlıkBildirimiSil

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 İd   DECIMAL(18)   Silinecek olan İd
 TCKimlikNo   DECIMAL(11)   İşyerinde çalışan sigortalı TC Kimlik NO

METOT 14: HastaneBildirimiIsKazasiKimlikNoProvizyonSorgulama

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 TCKimlikNo   DECIMAL(11)   İşyerinde çalışan iş kazası sorgulanacak sigortalı TC Kimlik NO

METOT 15: HastaneBildirimiIsKazasiTarihileProvizyonSorgulama

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 Tarih1   Tarih(dd.mm.yyyy)   Sorgulanacak tarih (başlama)
 Tarih2   Tarih(dd.mm.yyyy)   Sorgulanacak tarih (Bitiş)

METOT 16: HastaneBildirimiIsKazasiProvizyonOkunduKapat

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 BildirimId   DECIMAL(18)   BildirimId

METOT 17: MahsuplastirmaOnayListesiSorguTarihle

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 Tarih1   Tarih(dd.mm.yyyy)   Sorgulanacak tarih (başlama)
 Tarih2   Tarih(dd.mm.yyyy)   Sorgulanacak tarih (Bitiş)

METOT 18: MahsuplastirmaOnayListesiSorguKimlikNo

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi,   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken,   CHAR(36)   WsLogin cevabı dönen
 TCKimlikNo   DECIMAL(11)   İşyerinde çalışan sigortalı TC Kimlik No

METOT 19: MahsuplastirmaOnay

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 TCKimlikNo   DECIMAL(11)   İşyerinde çalışan sigortalı TC Kimlik No
 VakaAdi   CHAR(36)   Vaka(İş Kazası, Meslek Hastalığı, Hastalık, Analık)
 Id   DECIMAL(18)   Id (Mahsuplastirma Id )
 OdemeBasTar   Tarih(dd.mm.yyyy)   Sorgulanacak Tarih 1

   5

 OdemeBitTar   Tarih(dd.mm.yyyy)   Sorgulanacak Tarih 2
 OdenenTutar   CHAR(36)   0.00 para birimi yazılacak ***

METOT 20: MahsuplastirmaOnaylananOdemeListesiSorguTarihle

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 Tarih1   Tarih(dd.mm.yyyy)   Sorgulanacak tarih (başlama)
 Tarih2   Tarih(dd.mm.yyyy)   Sorgulanacak tarih (Bitiş)

METOT 21: MahsuplastirmaOnayListesiSorguKimlikNo

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi,   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken,   CHAR(36)   WsLogin cevabı dönen
 TCKimlikNo   DECIMAL(11)   İşyerinde çalışan sigortalı TC Kimlik No

METOT 22: IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguTarihle

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken   CHAR(36)   WsLogin cevabı dönen
 Tarih1   Tarih(dd.mm.yyyy)   Sorgulanacak tarih (başlama)
 Tarih2   Tarih(dd.mm.yyyy)   Sorgulanacak tarih (Bitiş)

METOT 23: IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguKimlikNo

 Aldığı parametreler   Veri Tipi (insert)   Açıklama
 KullaniciAdi,   DECIMAL(11)   Vizite uygulamasındaki Kullanıcı Kodu
 İşyeriKodu   DECIMAL(4)   Vizite uygulamasındaki İşyeri Kodu
 WsToken,   CHAR(36)   WsLogin cevabı dönen
 TCKimlikNo   DECIMAL(11)   İşyerinde çalışan sigortalı TC Kimlik No

   6

   Webservis Cevapları ve Açıklamaları

METOT 1: wsLogin metodu

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması
wsToken   işlem doğru ise 36 karakter token üretir

METOT 2: RaporAramaTarihile

Döndüğü parametreler   Açıklama
MEDULARAPORID   Sigortalı Raporu id
RAPORTAKIPNO   Sigortalı Raporu takip numarası
RAPORSIRANO   Sigortalı Raporu sıra numarası
TCKIMLIKNO   Sigortalı Tc kimlik numarası
SIGORTALIADSOYAD   Sigortalı Adı Soyadı
ABASTAR   Ayakta başlama tarihi
ABITTAR   Ayakta bitiş tarihi
YATRAPBASTAR   Yatarak rapor başlama tarihi
ISBASKONTTAR   İş bası kontrol tarihi
VAKA   Vaka kodu
VAKAADI   Vaka Adı
POLIKLINIKTAR   Poliklinik tarihi
RAPORDURUMU   Rapor durumu
YATRAPBITTAR   Yatarak rapor bitiş tarihi

METOT 3: RaporAramaKimlikNo

Döndüğü parametreler   Açıklama
TCKIMLIKNO   Sigortalı Tc kimlik numarası
AD   Sigortalı Adı
SOYAD   Sigortalı Soyadı
MEDULARAPORID   Sigortalı Raporu id
RAPORTAKIPNO   Sigortalı Raporu takip numarası
RAPORSIRANO   Sigortalı Raporu sıra numarası
POLIKLINIKTAR   Sigortalının poliklinik gidiği tarih
YATRAPBASTAR   Yatarak rapor başlangıç tarihi
ABASTAR   Ayakta başlama tarihi
ABITTAR   Ayakta bitiş tarihi
ISBASKONTTAR   İş bası kontrol tarihi
RAPORBITTAR   Rapor bitiş tarihi
ISVERENEBILDIRILDIGITARIH   İşverene Bildirildiği tarih
RAPORDURUMU   Rapor durumu
BASHEKIMONAYTARIHI   Başhekim onay tarihi
VAKA   Vaka kodu
VAKAADI   Vaka adı
TESISKODU   Tesis kodu
TESISADI   Tesis adı
CEZA   Ceza durumu

   7

METOT 4: RaporOnay

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması ( medulaRaporId , bildirimId )

METOT 5: PersonelimDegildir

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması

METOT 6: IsverenIletisimBilgileri

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması

METOT 7: IsverenIletisimBilgileriGoruntu

Döndüğü parametreler   Açıklama
Eposta   İşverene ait Eposta
Tel   İşverene ait Tel

METOT 8: OnaylıRaporlarTarihile

Döndüğü parametreler   Açıklama
TCKIMLIKNO   Sigortalı Tc kimlik numarası
AD   Sigortalı Adı
SOYAD   Sigortalı Soyadı
MEDULARAPORID   Sigortalı Raporu id
RAPORTAKIPNO   Sigortalı Raporu takip numarası
RAPORSIRANO   Sigortalı Raporu sıra numarası
POLIKLINIKTAR   Sigortalının poliklinik gidiği tarih
ISBASKONTTAR   İş bası kontrol tarihi
ISKAZASITARI   İş kazası tarihi
ISKAZASITARIHI   İş kazası tarihi
VAKA   Vaka kodu
VAKAADI   Vaka adı

METOT 9: RaporOkunduKapat

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması

METOT 10: OnaylIptal

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması

   8

METOT 11: ManuelCalismazlikBildirimiGiris

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması

METOT 12: ManuelCalısmazlıkBildirimiGoruntu

Döndüğü parametreler   Açıklama
 Mesaj   Mesaj (Açıklama)
 SgksicilNo   Sigortalı sicil no
 TcKimlikNo   Sigortalı Tc kimlik numarası
 IstenAyrTarih   İşten Ayrılış tarihi
 IseDonusTarih   İşe dönüş tarihi
 IslemTar   İşlem tarihi
 Adi   Adı
 Soyadi   Soyadı
 NitelikDurumu   Nitelik Durumu
 NitelikBitisTarihi   Nitelik Bitiş tarihi
 ID   İd

METOT 13: ManuelCalısmazlıkBildirimiSil

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması

METOT 14: HasIsKazSorguTCile

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması
BILDIRIMID   Bildirim Id
TCKIMLIKNO   Sigortalı Tc kimlik numarası
CINSIYET   Cinsiyeti
PROVIZYONTARIHI   Provizyon Tarihi
TESISADI   İş kazısı provizyonu alan sağlık tesisi adı
UNVANI   İş kazısı provizyonu alan sağlık tesisi Ünvan
ISLEMTUR   İşlem Türü
GIBSUBENO   Şube numarası
ISKAZASITARIHI   İş kazası tarihi

   9

METOT 15: HasIsKazSorguTarihle

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması
BILDIRIMID   Bildirim Id
TCKIMLIKNO   Sigortalı Tc kimlik numarası
CINSIYET   Cinsiyeti
PROVIZYONTARIHI   Provizyon Tarihi
TESISADI   Tesis Adı
UNVANI   Ünvan
ISLEMTUR   İşlem Türü
GIBSUBENO   Şube numarası
ISKAZASITARIHI   İş kazası tarihi

METOT 16: HasIsKazSorguKapat

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması

METOT 17: MahsuplastirmaOnayListesiSorguTarihle

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması
adiSoyad   Sigortalı Adı soyadı
tcKimlikNo   Sigortalı Tc kimlik numarası
   VakaAdi(İş Kazası, Meslek Hastalığı, Hastalık, Analık)
vakaAdi
odemeBasTar   Ödeme Başlangıç Tarihi
odemeBitTar   Ödeme Bitiş Tarihi
odenenTutar   Ödenen Tutar

METOT 18: MahsuplastirmaOnayListesiSorguKimlikNo

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması
adiSoyad   Sigortalı Adı soyadı
tcKimlikNo   Sigortalı Tc kimlik numarası
   VakaAdi(İş Kazası, Meslek Hastalığı, Hastalık, Analık)
vakaAdi
odemeBasTar   Ödeme Başlangıç Tarihi
odemeBitTar   Ödeme Bitiş Tarihi
odenenTutar   Ödenen Tutar

   10

METOT 19: MahsuplastirmaOnay

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması

METOT 20: MahsuplastirmaOnaylananOdemeListesiSorguTarihle

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması
adiSoyad   Sigortalı Adı soyadı
tcKimlikNo   Sigortalı Tc kimlik numarası
   VakaAdi(İş Kazası, Meslek Hastalığı, Hastalık, Analık)
vakaAdi
odemeBasTar   Ödeme Başlangıç Tarihi
odemeBitTar   Ödeme Bitiş Tarihi
odenenTutar   Ödenen Tutar
mahsuplasmaTar   İşveren mansuplaştırma onay tarihi
durumStr   Makbuz durumu

METOT 21: MahsuplastirmaOnayListesiSorguKimlikNo

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması
adiSoyad   Sigortalı Adı soyadı
tcKimlikNo   Sigortalı Tc kimlik numarası
   VakaAdi(İş Kazası, Meslek Hastalığı, Hastalık, Analık)
vakaAdi
odemeBasTar   Ödeme Başlangıç Tarihi
odemeBitTar   Ödeme Bitiş Tarihi
odenenTutar   Ödenen Tutar
mahsuplasmaTar   İşveren mansuplaştırma onay tarihi
durumStr   Makbuz durumu

METOT 22: IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguTarihle

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması
adiSoyad   Sigortalı Adı soyadı
tcKimlikNo   Sigortalı Tc kimlik numarası
   VakaAdi(İş Kazası, Meslek Hastalığı, Hastalık, Analık)
vakaAdi
odemeBasTar   Ödeme Başlangıç Tarihi
odemeBitTar   Ödeme Bitiş Tarihi
odenenTutar   Ödenen Tutar

   11

mahsuplasmaTar   İşveren mansuplaştırma onay tarihi
tahsilat_tutar   Tahsilat Tutar
primTahsilatDonem   Mansup Edilen Dönem

METOT 23: IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguKimlikNo

Döndüğü parametreler   Açıklama
sonucKod   işlem sonucu
sonucAciklama   işlem açıklaması
adiSoyad   Sigortalı Adı soyadı
tcKimlikNo   Sigortalı Tc kimlik numarası
   VakaAdi(İş Kazası, Meslek Hastalığı, Hastalık, Analık)
vakaAdi
odemeBasTar   Ödeme Başlangıç Tarihi
odemeBitTar   Ödeme Bitiş Tarihi
odenenTutar   Ödenen Tutar
mahsuplasmaTar   İşveren mansuplaştırma onay tarihi
tahsilat_tutar   Tahsilat Tutar
primTahsilatDonem   Mansup Edilen Dönem

Parametrik Alan Açıklamaları :

   Vaka
   Vaka Adı
   Kodu
   1   İş Kazası
   2   Meslek Hastalığı
   3   Hastalık
   4   Analık

Rapor durumu
   1   Çalışır
   2   Kontrol
   3   Devamı Verildi
   4   Sevkli
   5   Hastane Kapattı
   6   Çalışır Olup Çakışma Var
   7   Kontrol olup çakışma var
   8   Maluliyet Azaltılabilir çalışır
   9   Maluliyet Sevk Çalışır
   10   Analık Doğum Öncesi Çalışır
   11   Analık Doğum Öncesi Çalışamaz
   12   Analık Doğum Sonrası
   13   Maluliyet Azaltılır Kontrol
   14   Maluliyet Sevk Kontrol
   15   Maluliyet Azaltılır Kontrol Devam Verildi
   16   Maluliyet Sevk Kontrol Devam Verildi

   12

Sonuç Kodu ve Sonuç Mesajları

   Sonuç
   METOD   Mesaj
   Kodu
   İşveren iletişim bilgileri başarıyla
IsverenIletisimBilgileri   0   kaydedilmiştir.
IsverenIletisimBilgileri   101   Kullanıcı Adı Boş Olamaz
IsverenIletisimBilgileri   102   Kullanıcı Kodu Boş Olamaz
IsverenIletisimBilgileri   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
IsverenIletisimBilgileri   106   Token süresi dolmuştur. Tekrar token alınız.
IsverenIletisimBilgileri   201   Cep Telefonu Boş Olamaz
IsverenIletisimBilgileri   202   Eposta Boş Olamaz
IsverenIletisimBilgileri   210   TC Kimlik Numarası Boş Olamaz
IsverenIletisimBilgileriGoruntu   0   Başarılı
IsverenIletisimBilgileriGoruntu   101   Kullanıcı Adı Boş Olamaz
IsverenIletisimBilgileriGoruntu   102   Kullanıcı Kodu Boş Olamaz
IsverenIletisimBilgileriGoruntu   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
IsverenIletisimBilgileriGoruntu   106   Token süresi dolmuştur. Tekrar token alınız.
IsverenIletisimBilgileriGoruntu   501   Kayıt Bulunamadı.
ManuelCalısmazlıkBildirimiGoruntu   0   Başarılı
ManuelCalısmazlıkBildirimiGoruntu   101   Kullanıcı Adı Boş Olamaz
ManuelCalısmazlıkBildirimiGoruntu   102   Kullanıcı Kodu Boş Olamaz
ManuelCalısmazlıkBildirimiGoruntu   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
ManuelCalısmazlıkBildirimiGoruntu   106   Token süresi dolmuştur. Tekrar token alınız.
ManuelCalısmazlıkBildirimiGoruntu   210   TC Kimlik Numarası Boş Olamaz
ManuelCalısmazlıkBildirimiGoruntu   501   Kayıt Bulunamadı.
   Girilen sigortalı bilgisi ilgili işyerinde çalışır
ManuelCalısmazlıkBildirimiGoruntu   901   görünmüyor.
ManuelCalısmazlıkBildirimiSil   0   Başarıyla Silinmiştir.
ManuelCalısmazlıkBildirimiSil   101   Kullanıcı Adı Boş Olamaz
ManuelCalısmazlıkBildirimiSil   102   Kullanıcı Kodu Boş Olamaz
ManuelCalısmazlıkBildirimiSil   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
ManuelCalısmazlıkBildirimiSil   106   Token süresi dolmuştur. Tekrar token alınız.
ManuelCalısmazlıkBildirimiSil   203   ID Boş Olamaz
   Girilen sigortali bilgisi ilgili işyerinde çalışır
ManuelCalısmazlıkBildirimiSil   901   görünmüyor.
ManuelCalısmazlıkBildirimiSil   909   Silinememiştir.
ManuelCalismazlikBildirimiGiris   0   Başarılı
ManuelCalismazlikBildirimiGiris   101   Kullanıcı Adı Boş Olamaz
ManuelCalismazlikBildirimiGiris   102   Kullanıcı Kodu Boş Olamaz
ManuelCalismazlikBildirimiGiris   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
ManuelCalismazlikBildirimiGiris   106   Token süresi dolmuştur. Tekrar token alınız.
ManuelCalismazlikBildirimiGiris   204   İseBaslamaTarihi Boş Olamaz
ManuelCalismazlikBildirimiGiris   206   NitelikDurumu Boş Olamaz
ManuelCalismazlikBildirimiGiris   207   RaporBaşlangıcTarihi Boş Olamaz
ManuelCalismazlikBildirimiGiris   210   TC Kimlik Numarası Boş Olamaz
   İseBaslamaTarihi formatınız doğru değil.
ManuelCalismazlikBildirimiGiris   301   Format (dd.mm.yyyy) olmalı
   RaporBaşlangıcTarihi formatınız doğru değil.
ManuelCalismazlikBildirimiGiris   302   Format (dd.mm.yyyy) olmalı
   Girilen sigortali bilgisi ilgili işyerinde çalışır
ManuelCalismazlikBildirimiGiris   901   görünmüyor.
   Sigortalıya ait girilen tarih aralığında bildirim
ManuelCalismazlikBildirimiGiris   906   bulunmaktadır.
ManuelCalismazlikBildirimiGiris   907   Başarız
OnayIptal   0   Rapor Onayı İptal Edildi.
OnayIptal   101   Kullanıcı Adı Boş Olamaz
OnayIptal   102   Kullanıcı Kodu Boş Olamaz
   13

OnayIptal   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
OnayIptal   106   Token süresi dolmuştur. Tekrar token alınız.
OnayIptal   205   MedulaRaporId Boş Olamaz
OnayIptal   502   Rapor bulunamadı
OnayIptal   904   Rapor zaten onaylı değil
   Raporun Ödemesi Yapılmış, Onay Iptal
OnayIptal   905   Edilemez.
OnayIptal   908   İşlem Tamamlanamadı
OnaylıRaporlarTarihile   0   Başarılı
OnaylıRaporlarTarihile   101   Kullanıcı Adı Boş Olamaz
OnaylıRaporlarTarihile   102   Kullanıcı Kodu Boş Olamaz
OnaylıRaporlarTarihile   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
OnaylıRaporlarTarihile   106   Token süresi dolmuştur. Tekrar token alınız.
OnaylıRaporlarTarihile   208   Tarih Boş Olamaz
OnaylıRaporlarTarihile   209   Tarih2 Boş Olamaz
   Tarih formatınız doğru değil. Format
OnaylıRaporlarTarihile   303   (dd.mm.yyyy) olmalı
   Tarih2 formatınız doğru değil. Format
OnaylıRaporlarTarihile   304   (dd.mm.yyyy) olmalı
   Sorguladığınız Tarih Aralığında Kayıt
OnaylıRaporlarTarihile   503   Bulunamadı.
PersonelimDegildir   0   Başarılı
PersonelimDegildir   101   Kullanıcı Adı Boş Olamaz
PersonelimDegildir   102   Kullanıcı Kodu Boş Olamaz
PersonelimDegildir   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
PersonelimDegildir   106   Token süresi dolmuştur. Tekrar token alınız.
PersonelimDegildir   205   MedulaRaporId Boş Olamaz
PersonelimDegildir   210   TC Kimlik Numarası Boş Olamaz
PersonelimDegildir   211   Vaka Boş Olamaz
PersonelimDegildir   402   TC Kimlik Numarası Uzunluk Hatası.
PersonelimDegildir   403   Vaka türü 1,2,3,4 olabilir
PersonelimDegildir   502   Rapor bulunamadı
PersonelimDegildir   600   Başarılı ile Aktarılmıştır
   Rapor Başlangıç tarihinde sigortalınız
PersonelimDegildir   602   oldugundan dolayı aktarım yapılmamıştır.
RaporAramaKimlikNo   0   Başarılı
RaporAramaKimlikNo   101   Kullanıcı Adı Boş Olamaz
RaporAramaKimlikNo   102   Kullanıcı Kodu Boş Olamaz
RaporAramaKimlikNo   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu veya Şifre hatalı.
RaporAramaKimlikNo   105   Tekrar deneyin
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
RaporAramaKimlikNo   106   Token süresi dolmuştur. Tekrar token alınız.
RaporAramaKimlikNo   210   TC Kimlik Numarası Boş Olamaz
   Sorguladığınız TC Kimlik No için Kayıt
RaporAramaKimlikNo   505   Bulunamadı.
   TC Kimlik Numaralı sigortalı bu işyerinde
RaporAramaKimlikNo   910   çalışmıyor
RaporAramaTarihile   0   Başarılı
RaporAramaTarihile   101   Kullanıcı Adı Boş Olamaz
RaporAramaTarihile   102   Kullanıcı Kodu Boş Olamaz
RaporAramaTarihile   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
RaporAramaTarihile   106   Token süresi dolmuştur. Tekrar token alınız.
RaporAramaTarihile   208   Tarih Boş Olamaz
   Tarih formatınız doğru değil. Format
RaporAramaTarihile   303   (dd.mm.yyyy) olmalı
   Sorguladığınız Tarih Aralığında Kayıt
RaporAramaTarihile   503   Bulunamadı.
RaporOkunduKapat   0   Rapor Başarıyla Kapatılmıştır.

   14

RaporOkunduKapat   101   Kullanıcı Adı Boş Olamaz
RaporOkunduKapat   102   Kullanıcı Kodu Boş Olamaz
RaporOkunduKapat   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
RaporOkunduKapat   106   Token süresi dolmuştur. Tekrar token alınız.
RaporOkunduKapat   205   MedulaRaporId Boş Olamaz
RaporOkunduKapat   902   Rapor işyerine ait gözükmüyor.
RaporOkunduKapat   911   Rapor Kapatılamamıştır.
RaporOnay   0   Başarılı
RaporOnay   101   Kullanıcı Adı Boş Olamaz
RaporOnay   102   Kullanıcı Kodu Boş Olamaz
RaporOnay   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
RaporOnay   106   Token süresi dolmuştur. Tekrar token alınız.
RaporOnay   205   MedulaRaporId Boş Olamaz
RaporOnay   206   NitelikDurumu Boş Olamaz
RaporOnay   208   Tarih Boş Olamaz
RaporOnay   210   TC Kimlik Numarası Boş Olamaz
RaporOnay   211   Vaka Boş Olamaz
   Tarih formatınız doğru değil. Format
RaporOnay   303   (dd.mm.yyyy) olmalı
RaporOnay   401   NitelikDurumu 0 veya 1 olmalıdır
RaporOnay   403   Vaka türü 1,2,3,4 olabilir
RaporOnay   502   Rapor bulunamadı
   Girilen TC Kimlik Numarası Raporla
RaporOnay   601   Uyuşmuyor.
   Girdiğiniz Tarih Günün Tarihinden Büyük
RaporOnay   801   Olamaz.
   Girdiğiniz Tarih, Rapor Bitiş Tarihinden Büyük
RaporOnay   802   Olamaz.
   Girdiğiniz Tarih, Poliklinik Tarihinden Küçük
RaporOnay   803   olamaz.
   10 gün ve daha kısa süreli raporları tek seferde
RaporOnay   804   onaylanabilir.
RaporOnay   805   Tarih Araligi En az 10 Gün Olmalıdır.
RaporOnay   806   Raporun Kalan Suresi En Az 10 Gün Olmalıdır.
   Doğum sonrası rapor kaydedilmeden, doğum
   öncesi rapor için çalışmazlık bildirimi
RaporOnay   808   yapılamaz!
RaporOnay   809   Rapor bitiş tarihi boş olamaz!
RaporOnay   810   Bildirim yapılacak gün bulunmamaktadır.
   Aktarma süresinde doğum gerçekleştiğinden
   doğum öncesinde istirahat
RaporOnay   825   bulunmamaktadır.Rapor Arşive kaldırılmıştır!
wsLogin   0   Login başarılı. 30 dakikalık token oluşturuldu.
wsLogin   101   Kullanıcı Adı Boş Olamaz
wsLogin   102   Kullanıcı Kodu Boş Olamaz
wsLogin   103   Şifre Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu veya Şifre hatalı.
wsLogin   105   Tekrar deneyin

HasIsKazSorguTCile   101   Kullanıcı Adı Boş Olamaz
HasIsKazSorguTCile   102   Kullanıcı Kodu Boş Olamaz
HasIsKazSorguTCile   103   Şifre Boş Olamaz
HasIsKazSorguTCile   201   TC Kimlik Numarası Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
HasIsKazSorguTCile   106   Token süresi dolmuştur. Tekrar token alınız.
   Kullanıcı Adı , Kullanıcı Kodu veya Şifre hatalı.
HasIsKazSorguTCile   105   Tekrar deneyin
   TC Kimlik Numaralı sigortalı bu işyerinde
HasIsKazSorguTCile   910   çalışmıyor
HasIsKazSorguTarihle   101   Kullanıcı Adı Boş Olamaz
HasIsKazSorguTarihle   102   Kullanıcı Kodu Boş Olamaz

   15

HasIsKazSorguTarihle   103   Şifre Boş Olamaz
HasIsKazSorguTarihle   208   Tarih Boş Olamaz
HasIsKazSorguTarihle   104   Token Boş Olamaz
   Tarih formatınız doğru değil. Format
HasIsKazSorguTarihle   303   (dd.mm.yyyy) olmalı
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
HasIsKazSorguTarihle   106   Token süresi dolmuştur. Tekrar token alınız.
HasIsKazSorguKapat   101   Kullanıcı Adı Boş Olamaz
HasIsKazSorguKapat   102   Kullanıcı Kodu Boş Olamaz
HasIsKazSorguKapat   104   Token Boş Olamaz
HasIsKazSorguKapat   212   BildirimId Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
HasIsKazSorguKapat   106   Token süresi dolmuştur. Tekrar token alınız.
HasIsKazSorguKapat   921   İş Kazasi Hastane Provizyonu Kapatılamamıştır.
   İş Kazasi Hastane Provizyonu İşyerine Ait
HasIsKazSorguKapat   922   Gözükmüyor.

MahsuplastirmaOnayListesiSorguTarihle   101   Kullanıcı Adı Boş Olamaz
MahsuplastirmaOnayListesiSorguTarihle   102   Kullanıcı Kodu Boş Olamaz
MahsuplastirmaOnayListesiSorguTarihle   103   Şifre Boş Olamaz
MahsuplastirmaOnayListesiSorguTarihle   208   Tarih Boş Olamaz
MahsuplastirmaOnayListesiSorguTarihle   104   Token Boş Olamaz
   Tarih formatınız doğru değil. Format
MahsuplastirmaOnayListesiSorguTarihle   303   (dd.mm.yyyy) olmalı
MahsuplastirmaOnayListesiSorguTarihle   305   Gün Farkı 1 aydan büyük olamaz!
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
MahsuplastirmaOnayListesiSorguTarihle   106   Token süresi dolmuştur. Tekrar token alınız.
   SGK İLE MANSUPLAŞMA ANLAŞMANIZ
   BULUNMAMAKTADIR.ANLAŞMA YAPILDIĞI
MahsuplastirmaOnayListesiSorguTarihle   1000   TAKDİRDE BU METODLARI KULLANABİLİRSİNİZ!
   Sorguladığınız Tarih Aralığında Kayıt
MahsuplastirmaOnayListesiSorguTarihle   503   Bulunamadı.
MahsuplastirmaOnayListesiSorguKimlikNo   101   Kullanıcı Adı Boş Olamaz
MahsuplastirmaOnayListesiSorguKimlikNo   102   Kullanıcı Kodu Boş Olamaz
MahsuplastirmaOnayListesiSorguKimlikNo   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu veya Şifre hatalı.
MahsuplastirmaOnayListesiSorguKimlikNo   105   Tekrar deneyin
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
MahsuplastirmaOnayListesiSorguKimlikNo   106   Token süresi dolmuştur. Tekrar token alınız.
MahsuplastirmaOnayListesiSorguKimlikNo   210   TC Kimlik Numarası Boş Olamaz
   Sorguladığınız TC Kimlik No için Kayıt
MahsuplastirmaOnayListesiSorguKimlikNo   505   Bulunamadı.
   SGK İLE MANSUPLAŞMA ANLAŞMANIZ
   BULUNMAMAKTADIR.ANLAŞMA YAPILDIĞI
MahsuplastirmaOnayListesiSorguKimlikNo   1000   TAKDİRDE BU METODLARI KULLANABİLİRSİNİZ!
MahsuplastirmaOnay   101   Kullanıcı Adı Boş Olamaz
MahsuplastirmaOnay   102   Kullanıcı Kodu Boş Olamaz
MahsuplastirmaOnay   208   Tarih Boş Olamaz
MahsuplastirmaOnay   104   Token Boş Olamaz
MahsuplastirmaOnay   210   TC Kimlik Numarası Boş Olamaz
MahsuplastirmaOnay   211   Vaka Boş Olamaz
MahsuplastirmaOnay   213   id Boş Olamaz
   odemeBasTar Tarih formatınız doğru değil.
MahsuplastirmaOnay   306   Format (dd.mm.yyyy) olmalı
   odemeBitTar Tarih formatınız doğru değil.
MahsuplastirmaOnay   307   Format (dd.mm.yyyy) olmalı
   SGK İLE MANSUPLAŞMA ANLAŞMANIZ
   BULUNMAMAKTADIR.ANLAŞMA YAPILDIĞI
MahsuplastirmaOnay   1000   TAKDİRDE BU METODLARI KULLANABİLİRSİNİZ!
MahsuplastirmaOnay   308   odenenTutarString Boş Olamaz
MahsuplastirmaOnay   1001   Girilen TC Kimlik Numarası Uyuşmuyor.
MahsuplastirmaOnay   1002   Girilen Vaka Uyuşmuyor.
MahsuplastirmaOnay   1003   Girilen tarih ile odemeBasTar Uyuşmuyor.

   16

MahsuplastirmaOnay   1004   Girilen tarih ile odemeBitTar Uyuşmuyor.
   Girilen tutar ile ödenek (odenenTutar) tutarı
MahsuplastirmaOnay   1005   Uyuşmuyor.
MahsuplastirmaOnay   1006   Böyle bir kayıt bulunamadı.
   Seçilen Rapor Bilgisi İçin MOSİP Sisteminde
   Ödeme Kaydı Bulunamadı!! Mahsuplaşma
MahsuplastirmaOnay   1007   Yapamazsız!
   İşyeri Bilgilerine Karşılık Gelen Anlaşma Mosip
MahsuplastirmaOnay   1008   Tarafında Bulunamadı!!
MahsuplastirmaOnay   0   Onay İşlemi Başarılı
MahsuplastirmaOnaylananOdemeListesiSorguTarihle   101   Kullanıcı Adı Boş Olamaz
MahsuplastirmaOnaylananOdemeListesiSorguTarihle   102   Kullanıcı Kodu Boş Olamaz
MahsuplastirmaOnaylananOdemeListesiSorguTarihle   104   Token Boş Olamaz
   Tarih formatınız doğru değil. Format
MahsuplastirmaOnaylananOdemeListesiSorguTarihle   303   (dd.mm.yyyy) olmalı
MahsuplastirmaOnaylananOdemeListesiSorguTarihle   305   Gün Farkı 1 aydan büyük olamaz!
   SGK İLE MANSUPLAŞMA ANLAŞMANIZ
   BULUNMAMAKTADIR.ANLAŞMA YAPILDIĞI
MahsuplastirmaOnaylananOdemeListesiSorguTarihle   1000   TAKDİRDE BU METODLARI KULLANABİLİRSİNİZ!
   Sorguladığınız Tarih Aralığında Kayıt
MahsuplastirmaOnaylananOdemeListesiSorguTarihle   503   Bulunamadı.
MahsuplastirmaOnaylananOdemeListesiSorguKimlikNo   101   Kullanıcı Adı Boş Olamaz
MahsuplastirmaOnaylananOdemeListesiSorguKimlikNo   102   Kullanıcı Kodu Boş Olamaz
MahsuplastirmaOnaylananOdemeListesiSorguKimlikNo   104   Token Boş Olamaz
   Kullanıcı Adı , Kullanıcı Kodu veya Şifre hatalı.
MahsuplastirmaOnaylananOdemeListesiSorguKimlikNo   105   Tekrar deneyin
   Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya
MahsuplastirmaOnaylananOdemeListesiSorguKimlikNo   106   Token süresi dolmuştur. Tekrar token alınız.
MahsuplastirmaOnaylananOdemeListesiSorguKimlikNo   210   TC Kimlik Numarası Boş Olamaz
   Sorguladığınız TC Kimlik No için Kayıt
MahsuplastirmaOnaylananOdemeListesiSorguKimlikNo   505   Bulunamadı.
   SGK İLE MANSUPLAŞMA ANLAŞMANIZ
   BULUNMAMAKTADIR.ANLAŞMA YAPILDIĞI
MahsuplastirmaOnaylananOdemeListesiSorguKimlikNo   1000   TAKDİRDE BU METODLARI KULLANABİLİRSİNİZ!
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguTarihle   101   Kullanıcı Adı Boş Olamaz
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguTarihle   102   Kullanıcı Kodu Boş Olamaz
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguTarihle   104   Token Boş Olamaz
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguTarihle   208   Tarih Boş Olamaz
   Tarih formatınız doğru değil. Format
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguTarihle   303   (dd.mm.yyyy) olmalı
   SGK İLE MANSUPLAŞMA ANLAŞMANIZ
   BULUNMAMAKTADIR.ANLAŞMA YAPILDIĞI
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguTarihle   1000   TAKDİRDE BU METODLARI KULLANABİLİRSİNİZ!
   Sorguladığınız Tarih Aralığında Kayıt
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguTarihle   503   Bulunamadı.
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguKimlikNo
   101   Kullanıcı Adı Boş Olamaz
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguKimlikNo   102   Kullanıcı Kodu Boş Olamaz
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguKimlikNo   104   Token Boş Olamaz
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguKimlikNo   210   TC Kimlik Numarası Boş Olamaz
   SGK İLE MANSUPLAŞMA ANLAŞMANIZ
   BULUNMAMAKTADIR.ANLAŞMA YAPILDIĞI
IsverenPrimBorcunaMahsupEdilenOdemeListesiSorguKimlikNo   1000   TAKDİRDE BU METODLARI KULLANABİLİRSİNİZ!

   17
