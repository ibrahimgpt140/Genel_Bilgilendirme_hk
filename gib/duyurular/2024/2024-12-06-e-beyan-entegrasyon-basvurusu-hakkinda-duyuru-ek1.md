---
tur: Duyuru eki
baslik: "e-Beyan Entegrasyon Kılavuzu.pdf.pdf"
duyuru: "E-BEYAN ENTEGRASYON BAŞVURUSU HAKKINDA DUYURU"
tarih: 2024-12-06
kaynak: https://dijital.gib.gov.tr/apigateway/notice/duyuru/export?key=Dijital%20Vergi%20Dairesi/e-Beyan%20Entegrasyon%20K%C4%B1lavuzu.pdf.pdf
sha256: cf4bc3901ead7a864483cb960531c50fa7c5daf860a865187bb0a1f3dce94236
yontem: pdftotext
alindi: 2026-12-22
---

# e-Beyan Entegrasyon Kılavuzu.pdf.pdf

E-BEYAN ENTEGRASYON

Uygulama ve Veri Yönetimi Daire Başkanlığı (I)
 Elektronik Beyan ve Bildirim Müdürlüğü (100)

   2025

İÇİNDEKİLER

GİRİŞ.................................................................................................................................................................................. 2
1.   E-BEYAN ENTEGRASYON BAŞVURUSU .................................................................................................................... 2
   1.1.   Başvuru Oluşturma ........................................................................................................................................... 2
   1.2.   Başvuru İşlemleri (Detay Görüntüleme, Durum Görüntüleme, Başvuru Güncelleme ve İptal Etme) .............. 4
2.   E-BEYAN ENTEGRASYON İŞLEMLERİ ........................................................................................................................ 5
   2.1.   Erişim URL Bilgisi, API Bağlantısının Kurulması ve Header Kullanımı ................................................................ 5
   2.2.   Beyannamelerin Rest API Geliştirici Kılavuzları................................................................................................. 7
3.   ENTEGRASYON YÖNETİMİ ........................................................................................................................................ 7
   3.1.   API KEY (Token) Oluşturma ............................................................................................................................... 7
4.   ENTEGRASYON VE BEYANNAME TESTLERİNE İLİŞKİN HUSUSLARIN İLETİLMESİ .................................................... 8

   Sayfa 1 / 8

GİRİŞ

Başkanlığımız tarafından mükelleflerimize beyanname alınması işlemlerinde daha kaliteli hizmet sunulabilmesi,
günümüz teknolojisine uyum sağlanabilmesi, kolay, hızlı, kesintisiz ve güvenli bir şekilde beyannamelerin verilebilmesi
amacıyla beyannamelere özgü veri alanlarının ihtiyaca göre yeniden tasarlanması ve beyanname düzenleme
otomasyonunun modernizasyonu kapsamında 2023 yılında yeni e-Beyan sisteminin hayata geçirilmesine ilişkin
çalışmalara başlanılmıştır.

Yeni e-Beyan sistemi ile mükelleflerin vergilendirmeye ilişkin ödevlerini yerine getirirken hizmet alma süreçlerinde
günümüz bilişim teknolojilerinin getirdiği imkânlardan daha fazla yararlanması amaçlanmaktadır. Bu kapsamda,
mükelleflerin beyannamelerini göndermelerine aracılık yapan meslek mensuplarının kullandığı uygulamalar aracılığıyla
ve beyanname gönderme yetkisine sahip tüzel kişiliği bulunan mükelleflerin kendi sistemlerinden hızlı ve güvenilir bir
şekilde beyanname gönderebilmesi için web servis yoluyla beyanname kabulü yapılacaktır.

e-Beyan entegrasyon başvurusu onaylanan mükellefler test ve/veya gerçek ortama erişim sağlayabilirler.

1. E-BEYAN ENTEGRASYON BAŞVURUSU
1.1.   Başvuru Oluşturma

“e-Beyan Entegrasyon Başvurusu” hizmeti için Dijital Vergi Dairesi https://dijital.gib.gov.tr internet adresine T.C. Kimlik
No/Vergi Kimlik No/Kullanıcı Kodu ile uygulamaya giriş yapılmalıdır. Uygulamanın “Başvuru Formlarım” menüsü başlığı
altında bulunan “e-Beyan Entegrasyon Başvurusu” başlığına tıklanır. Başvuruda bulunacak olan mükellefin e-
beyanname gönderme yetkisinin bulunması gerekmektedir.

— e-Beyan sistemine entegrasyon yöntemiyle beyanname gönderilmesine aracılık etmek isteyen tüzel kişiliği
  bulunan mükellefseniz
— e-Beyan sistemine beyannamelerini kendi yazılım programı ile entegre olarak göndermek isteyen beyanname
  gönderme yetkisine sahip tüzel kişiliği bulunan mükellefseniz

   e-Beyan entegrasyon başvurusu talebinde bulunabilirsiniz.

Not-: Beyanname gönderilmesine aracılık etmek isteyen tüzel kişiliği bulunan mükelleflerden e-beyanname gönderme
yetkisine sahip olmayanların başvuru yapabilmeleri için öncelikle entegrasyon yöntemiyle ile beyanname
gönderebilecek bir altyapısının bulunması ve Başkanlığımızca başvurunun uygun görülmesi gerekmektedir.
(İletişim e-posta: ebeyanentegrasyon@gelirler.gov.tr)

   Sayfa 2 / 8

“e-Beyan Entegrasyon Başvurusu” sayfasındaki “Başvuru Oluştur” butonuna tıklanır ve “Mükellef Bilgileri” ile
“İletişim Kurulacak Kişi/Kişilere İlişkin Bilgiler” tabloları doldurulur.

— “Mükellef Bilgileri” tablosundaki “Ortam” (Test Ortam/Gerçek Ortam/Test ve Gerçek Ortam) seçeneklerinin “IP
  Adresi (Asıl), IP Adresi (Yedek) ve IP Adresi (Test)” alanlarına girilen ip adreslerinin aynı olmaması ve Başkanlığımızın
  başka uygulamalarında kullanılmayan bir Real IP olması beklenmektedir.
— “İletişim Kurulacak Kişi/Kişilere İlişkin Bilgiler” tablosuna eklenecek olan “Yetkili Kişi” ve “Teknik Sorumlu”
  görevlilerine ilişkin girilecek olan “Ad, Soyad, Cep Telefonu ve e-Posta Adresi” bilgilerinden özellikle “Cep Telefonu”
  bilgisinin aynı olmaması beklenmektedir.
— Entegrasyon başvurusu onaylanması durumunda başvuruda seçilen ortam bilgisine göre e-Beyan uygulamasının
  Pre-Prod (Test), Pilot (Gerçek) ve Prod (Gerçek) ortamlara erişim sağlanabilmektedir.
— Başkanlığımız kayıtlarında entegrasyon başvurusu geçerli olacak şekilde “Gerçek/Test ve Gerçek Ortam”
  seçeneklerinden bir tane, “Test Ortamı” seçeneğinden ise en fazla 2 tane onaylanmış kaydın beyannamelere ilişkin
  işlemlerini web servis yöntemiyle gerçekleştirmesine izin verilmektedir. Buna göre;
    Başvurusu onaylı olan mükellefler “Gerçek/Test ve Gerçek Ortam/Test Ortam” seçeneklerinde belirtmiş
   olduğu “IP Adresi (Asıl)/IP Adresi (Yedek)/IP Adresi (Test)” alanlarındaki ip adreslerini
   güncellemek/değiştirmek istemeleri halinde mevcut onaylı başvurunun Başkanlığımızca iptali
   gerçekleştirildikten sonra yeni bir entegrasyon başvurusu talebinde bulunabilirler. Söz konusu onaylı
   başvurunun iptale ilişkin talepler mail aracılığıyla ebeyanentegrasyon@gelirler.gov.tr adresine
   iletilebilmektedir.
    Başvurusu onaylı olan mükellefler ayrı bir tane daha test ip adresi kullanmak istemeleri halinde “Test
   Ortamı” seçeneği ile “IP Adresi (Test)” alanını doldurarak yeni bir entegrasyon başvurusu talebinde
   bulunabilirler.

“Mükellef Bilgileri” ile “İletişim Kurulacak Kişi/Kişilere İlişkin Bilgiler” tabloları doldurulduktan sonra “İleri” butonuna
tıklanır, “Gönder” butonu ile talep iletilir. “Onay Kodu İste” butonuyla sisteme kayıtlı cep telefonundan onay kodu
talep edilir ve cep telefonuna gelen sms kodu girilerek “Onayla” butonuna tıklandığında e-Beyan entegrasyon
başvurusu talebi işleme alınır.
   Sayfa 3 / 8

1.2.   Başvuru İşlemleri (Detay Görüntüleme, Durum Görüntüleme, Başvuru Güncelleme ve İptal Etme)

“e-Beyan Entegrasyon Talebi Başvuruları” tablosunda oluşturulan başvuru “Durumu” “İnceleme Bekleniyor” olarak
görüntülenir. Söz konusu başvuruda yer alan bilgiler Başkanlığımız tarafından değerlendirilir. Tablodaki “Durumu”
sütunundan taleplere ait işlem süreçleri (İnceleme Bekliyor/İptal Edildi/İnceleniyor/Reddedildi/Onaylandı) takip
edilebilir ve “İşlem Yap” butonu ile başvuruya dair aşağıda belirtilen işlemler gerçekleştirilebilir.

— Başvurunun “Durumu” “İnceleme Bekleniyor” ise “İşlem Yap” alanındaki “Detay Görüntüle” ile, başvuruda
  oluşturulan “Mükellef Bilgileri” ile “İletişim Kurulacak Kişi/Kişilere İlişkin Bilgiler” tabloları görüntülenir.
— Başvurunun “Durumu” “İnceleme Bekleniyor” ise “İşlem Yap” alanındaki “Başvuru Güncelle” ile, başvuruda
  oluşturulan “İletişim Kurulacak Kişi/Kişilere İlişkin Bilgiler” tablosu görüntülenir ve “Düzenle, Sil” butonları
  kullanılarak gerekli işlemler yapılır.
— Başvurunun “Durumu” “İnceleme Bekleniyor” ise “İşlem Yap” alanındaki “İptal Et” ile, açıklama girilerek
  başvurunun iptali sağlanır. Başvurunun “Durumu” otomatik olarak “İptal Edildi” konumuna getirilir.

   Sayfa 4 / 8

— Başvurunun “Durumu” “İptal Edildi” ise “İşlem Yap” alanındaki “Detay Görüntüle” ile başvuruda oluşturulan
  “Mükellef Bilgileri” ile “İletişim Kurulacak Kişi/Kişilere İlişkin Bilgiler” tablolarıyla birlikte talep sahibinin açıklaması
  “İptal Edilme Açıklaması” alanında görüntülenir. Talep sahibi tekrardan entegrasyon başvurusu talebinde
  bulunulabilir.
— Başvurunun “Durumu” “İptal Edildi” ise “İşlem Yap” alanındaki “Durum Görüntüle” ile talep sahibinin açıklaması
  “İptal Açıklaması” alanında görüntülenir.
— Başvurunun “Durumu” “İnceleniyor” ise “İşlem Yap” alanından “İptal Et” işlemi yapılamaz.
— Başvurunun “Durumu” “Reddedildi” ise “İşlem Yap” alanındaki “Detay Görüntüle” ile, Başkanlığımızın açıklaması
  “Reddedilme Açıklaması” alanında görüntülenir. Açıklamaya göre talep sahibi tekrardan entegrasyon başvurusu
  başvuru talebinde bulunulabilir.
— Başvurunun “Durumu” “Onaylandı” ise “İşlem Yap” alanındaki “Detay Görüntüle” ile başvuruda oluşturulan
  “Mükellef Bilgileri” ile “İletişim Kurulacak Kişi/Kişilere İlişkin Bilgiler” tablolarıyla birlikte Başkanlığımızın açıklaması
  “Onaylama Açıklaması” alanında görüntülenir.

2. E-BEYAN ENTEGRASYON İŞLEMLERİ
2.1.   Erişim URL Bilgisi, API Bağlantısının Kurulması ve Header Kullanımı

Dijital Vergi Dairesi https://dijital.gib.gov.tr internet adresine T.C. Kimlik No/Vergi Kimlik No/Kullanıcı Kodu ile
uygulamaya giriş yapıldıktan sonra “Geçiş Yapılabilecek Uygulamalar” “e-Beyan (Test)” uygulamasına tıklanır. e-Beyan
uygulamasının “Profil İkonu” altında bulunan “Entegratör” başlığına tıklanarak “Entegratör Portalı” sayfasına geçiş
yapılır ve “Hemen Başla” butonuna tıklanır.

“e-Beyan (Test)” ve “e-Beyan” uygulamalarına e-beyanname gönderme yetkisi bulunan mükellefler tarafından giriş
yapabilmektedir.

   Sayfa 5 / 8

“Entegratör Portalı” sayfasında “Erişim URL Bilgileri”, “API Bağlantısının Kurulması (Authorization) ve Header
Kullanımı” hakkında bilgilendirmelerle birlikte dikkat edilmesi gereken hususlar yer almaktadır.

— “Erişim URL Bilgileri” çalışma ortamına bağlı olarak kullanılmalıdır.
— Entegrasyon başvurusunda belirtilen ve Başkanlığımızca onaylanarak tanımlaması yapılan “IP Adresleri” ile çalışma
  ortamlarına erişim sağlanmalıdır.
— Entegrasyon servislerine istekler Bearer authentication yöntemiyle authorization yapılarak atılmalıdır.
— API bilgileri (token) üzerinden tüm entegrasyon işlemleri yapılabileceği için API Key bilgilerinizin dışarıya açık
  herhangi bir platformda paylaşılmamalıdır. Bearer Authentication için kullanılan API KEY bilgileri ana sayfada yer
  alan “Profil İkonu” altındaki “Entegrasyon Yönetimi” sayfasından alınabilmektedir.

  Çalışma Ortamı   Erişim URL Bilgileri   Açıklama (*)
   Arayüz   :   https://ebeyanpreprod.gib.gov.tr   Test amaçlı oluşturulmuştur.
 Pre-Prod Ortam
   Entegrasyon   :   https://ebeyanpreprodapi.gib.gov.tr    Beyanname/Entegrasyon/Yük Testi
   Arayüz   :   https://ebeyanpilot.gib.gov.tr   Gerçek ortam için oluşturulmuştur.
 Pilot Ortam
   Entegrasyon   :   https://ebeyanpilotapi.gib.gov.tr    Kullanıma açılan belirli beyannameler
   Arayüz   :   https://ebeyan.gib.gov.tr   Gerçek ortam için oluşturulmuştur.
 Prod Ortam
   Entegrasyon   :   https://ebeyanapi.gib.gov.tr    Kullanıma açılan beyannameler
(*) Başkanlığımızın Dijital Vergi Dairesi internet adresinden (https://dijital.gib.gov.tr/duyurular) çalışma ortamlarına ilişkin kullanıma açılan
beyannameler duyurulmaktadır.

   Sayfa 6 / 8

2.2.   Beyannamelerin Rest API Geliştirici Kılavuzları

“Entegratör Portalı” sayfasında bulunan beyannamelerin sayfa başlıkları ve içeriğine ilişkin ayrıntılı olarak hazırlanan
“API Geliştirici Kılavuzları”na erişim sağlanır.

3. ENTEGRASYON YÖNETİMİ
3.1.   API KEY (Token) Oluşturma

Dijital Vergi Dairesi https://dijital.gib.gov.tr internet adresine T.C. Kimlik No/Vergi Kimlik No/Kullanıcı Kodu ile
uygulamaya giriş yapıldıktan sonra “Geçiş Yapılabilecek Uygulamalar” “e-Beyan (Test)” uygulamasına tıklanır. e-Beyan
uygulamasının “Profil İkonu” altında bulunan “Entegrasyon Yönetimi” başlığına tıklandıktan sonra “Oluştur”
butonuna basılır ve token oluşturulur. Ancak, ana kullanıcı tarafından yetkilendirilen alt kullanıcı ile token oluşturma
işlemi yapılamamaktadır.

— Token bilgileri kopyala seçeneği ile bilgisayara kopyalanabilmektedir.
— Oluşturulan token bilgisine sadece bu pencereden erişilebilmektedir.
— Pencerenin kapatılması halinde tokene tekrar erişilemez. Token bilginize erişememeniz halinde mevcut tokeni “Sil”
  butonu ile silinerek yeni bir token oluşturulması gerekmektedir.
— Token bilgilerinin muhafaza yükümlülüğü ve bu bilgilerin kullanımından doğan tüm hukuki sorumluluk tarafınıza
  aittir.
— Token bilgileri çalışma ortamlarına (Pre-Prod Ortam/ Pilot Ortam/Prod Ortam) bağlı olarak kullanılmalıdır. Bu
  nedenle her ortam için ayrı token oluşturulması gerekmektedir.
   Sayfa 7 / 8

4. ENTEGRASYON VE BEYANNAME TESTLERİNE İLİŞKİN HUSUSLARIN İLETİLMESİ
“e-Beyan Entegrasyon Başvurusu, Entegrasyon İşlemleri ve Entegrasyon Yönetimi” başlıklarındaki işlemlere ve
uygulamada yer alan beyannamelere ilişkin soru, sorun, görüş ve önerilerinizi aşağıdaki mail adreslerine
bildirebilirsiniz.

 Entegrasyon İşlemleri   :   ebeyanentegrasyon@gelirler.gov.tr
 Beyanname İşlemleri   :   ebeyantest@gelirler.gov.tr

   Sayfa 8 / 8
