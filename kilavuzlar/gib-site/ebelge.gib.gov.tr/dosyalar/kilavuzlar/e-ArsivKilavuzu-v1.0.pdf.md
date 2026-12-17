---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "Teknik Kılavuz"
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/e-ArsivKilavuzu-v1.0.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 25
sha256: 1f22c9f7f65418f814aff1634e44bf917511cd34091c8a0fc533df30ad8237ba
boyut_bayt: 914050
donusturme: "pdftotext"
alindi: 2026-12-16
---

# Teknik Kılavuz

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

ELEKTRONİK ARŞİV KILAVUZU


                    Mart 2014
e-Arşiv Kılavuzu    ANKARA             Mart 2014
Versiyon : 1.0                             1/25
                           GELİR İDARESİ BAŞKANLIĞI
                   Denetim ve Uyum Yönetimi Daire Başkanlığı


e-Arşiv Kılavuzu                                               Mart 2014
Versiyon : 1.0                                                     2/25
Versiyon            Yayım                 Eklenen/Silinen/Değişen                                       Açıklama
                    Tarihi                        Bölüm
1.0                                                        --                          Kılavuzun ilk yayım tarihi


1     Giriş ........................................................................................................................ 6

2     e-Arşiv Raporu Veri Formatı................................................................................... 7

3     Elektronik Arşiv Raporu.......................................................................................... 8

    3.1          XSD Gösterimi ............................................................................................. 8

    3.2          Elektronik Arşiv Raporu Elemanları-Genel .................................................. 8

    3.3          Elektronik Arşiv Raporu Elemanları-Detay .................................................. 9

      3.3.1          baslik ....................................................................................................... 9

          3.3.1.1        versiyon.............................................................................................. 9

          3.3.1.2        mukellef ............................................................................................. 9

          3.3.1.3        hazirlayan ......................................................................................... 10

          3.3.1.4        raporNo............................................................................................ 10

          3.3.1.5        donemBaslangicTarihi ..................................................................... 10

          3.3.1.6        donemBitisTarihi.............................................................................. 10

          3.3.1.7        bolumBaslangicTarihi....................................................................... 10

          3.3.1.8        bolumBitisTarihi ............................................................................... 11

          3.3.1.9        bolumNo .......................................................................................... 11

          3.3.1.10            Signature ..................................................................................... 11

      3.3.2          fatura .................................................................................................... 12

          3.3.2.1        faturaNo........................................................................................... 12

          3.3.2.2        gonderimSekli .................................................................................. 12

          3.3.2.3        dosyaAdi .......................................................................................... 13

          3.3.2.4        ozetDeger......................................................................................... 13

e-Arşiv Kılavuzu                                                                                                        Mart 2014
Versiyon : 1.0                                                                                                                 3/25
        3.3.2.5          duzenlenmeTarihi ............................................................................ 13

        3.3.2.6          duzenlenmeZamani ......................................................................... 13

        3.3.2.7          toplamTutar ..................................................................................... 13

        3.3.2.8          odenecekTutar ................................................................................. 14

        3.3.2.9          paraBirimi ........................................................................................ 14

        3.3.2.10             vergiBilgisi ................................................................................... 14

                 3.3.2.10.1 vergilerToplami .............................................................................. 14

                 3.3.2.10.2 vergi ................................................................................................ 14

                 3.3.2.10.3 tevkifat ........................................................................................... 15

        3.3.2.11             aliciBilgileri .................................................................................. 15

                 3.3.2.11.1 tuzelKisi .......................................................................................... 16

                 3.3.2.11.2 gercekKisi........................................................................................ 16

                 3.3.2.11.3 tesisatNumarasi.............................................................................. 16

        3.3.2.12             internetSatisBilgi ......................................................................... 16

                 3.3.2.12.1 webAdresi....................................................................................... 17

                 3.3.2.12.2 odemeSekli ..................................................................................... 17

                 3.3.2.12.3 odemeAracisiAdi ............................................................................ 17

                 3.3.2.12.4 odemeTarihi ................................................................................... 17

                 3.3.2.12.5 gonderiBilgileri ............................................................................... 18

        3.3.2.13             ynOkcFisBilgisi ............................................................................. 18

     3.3.3           faturaIptal ............................................................................................. 19

        3.3.3.1          faturaNo........................................................................................... 19

        3.3.3.2          iptalTarihi ......................................................................................... 20

        3.3.3.3          toplamTutar ..................................................................................... 20

4    Elektronik Arşiv Raporunun Hazırlanması............................................................ 20

e-Arşiv Kılavuzu                                                                                                   Mart 2014
Versiyon : 1.0                                                                                                            4/25
5     Elektronik Arşiv Raporlarının Başkanlık Sistemine Aktarımı ................................ 20

6     e-Arşiv Fatura Standardı ...................................................................................... 22

7     e-Arşiv İzni Alan Özel Entegratörlerin Hizmet Verdiği Mükelleflerin Bildirimi .... 23

8     Sistem Bilgi/Hata Kodları ..................................................................................... 23

9     Test ve Onay......................................................................................................... 25

10 Test Erişim Adresi................................................................................................. 25


e-Arşiv Kılavuzu                                                                                                Mart 2014
Versiyon : 1.0                                                                                                          5/25
    1 Giriş
433 sıra numaralı Vergi Usul Kanunu Genel Tebliği ile getirilen Elektronik Arşiv
Uygulaması kapsamında faturaların ve e-Arşiv Raporunun oluşturulması, mali mühür
veya NES ile zaman damgalı şekilde imzalanması ve oluşturulan raporların Başkanlık
sistemine aktarılması süreçleri bu kılavuzda açıklanmıştır.

Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup
Language-Genişletilebilir İşaretleme Dili) ve adı geçen diğer kavramlar hakkında
temel düzeyde bilgi sahibi olunması gerekmektedir.

Kılavuzlarda verilen örnekler, şema yapısında yer alan elemanların kullanımın şeklini
gösterme amacıyla hazırlanmış olup, mükelleflerin hazırlayacağı raporlarda
elemanların kullanımı bakımından bağlayıcı değildir.

Uygulama kapsamında düzenlenen faturalara ilişkin raporların Başkanlık sistemine
aktarımı muhafaza ve ibraz ödevlerini ortadan kaldırmamaktadır.


e-Arşiv Kılavuzu                                                            Mart 2014
Versiyon : 1.0                                                                  6/25
    2 e-Arşiv Raporu Veri Formatı
Elektronik Arşiv Uygulaması kapsamında üretilen belgelere ilişkin belli bilgilerin aylık
rapor şeklinde oluşturulması, rapor formatında bulunan elemanların kullanım
şeklinin açıklanması, XSD ( XML Schema Definition- XML Şema Gösterimi) gösterimi,
elemanların tanımlanması, kardinaliteleri ve örnek kullanımlarının gösterimi bu
bölümde açıklanmıştır.

e-Arşiv Paketi içerisinde yer alan aylık rapora ilişkin her bir eleman açıklanırken
aşağıdaki tablo yapısı kullanılmıştır.

 [Eleman: Adı]                                 [Eleman: Tanımı]
 Kardinalite             Bu bölümde elemanın kardinalitesi sunulmaktadır.
                         Kardinaliteler aşağıdaki şekilde olabilir:
                         Zorunlu(1): Eleman zorunlu ve mutlaka bir tane bulunmak
                         zorundadır.
                         Zorunlu(1..n): Eleman zorunlu ve en az bir tane bulunmak
                         zorundadır. Eleman birden fazla tekrarlayabilir.
                         Seçimli(0..1): Eleman seçimlidir ve en çok bir tane bulunabilir.
                         Seçimli(0..n): Eleman seçimlidir ve birden fazla tekrarlayabilir.
 Açıklama                Elemanın ne amaçla kullanıldığı bu bölümde açıklanmaktadır.
 Kullanım                Elemanın nasıl kullanılacağı, diğer elemanlar arasındaki ilişkiler,
                         elemanın veri tipi, elemandaki kısıtlar detaylı olarak bu
                         bölümde açıklanır.
 Örnek                   Eleman için bir veya daha çok XML örneği bu bölümde
                         sunulmaktadır.


e-Arşiv Kılavuzu                                                                 Mart 2014
Versiyon : 1.0                                                                        7/25
    3 Elektronik Arşiv Raporu
    3.1 XSD Gösterimi

e-Arşiv paketinde yer alan rapor belgesine ait XSD şemasının ana elemanlarının
gösterimi aşağıdaki gibidir.


    3.2 Elektronik Arşiv Raporu Elemanları-Genel

eArsivRaporu belgesine ait XSD şemasında yer alan ana elemanların içeriğine ilişkin
açıklamalar, aşağıdaki tabloda yer almaktadır.

 No              Eleman Adı                                           İçerik
  1    baslik                          Rapora ait başlık verileri
  2    fatura                          Fatura verileri
  3    faturaIptal                     İptal edilmiş faturaya ait veriler

Tabloda yer alan ana elemanların her birine ait açıklamalar izleyen bölümde
yapılacaktır. Açıklama yöntemi olarak öncelikle elemanın adı, açıklaması, kullanım
şekli ve örneklere yer verilecektir.


e-Arşiv Kılavuzu                                                               Mart 2014
Versiyon : 1.0                                                                     8/25
    3.3 Elektronik Arşiv Raporu Elemanları-Detay

3.3.1 baslik

baslik                                  Başlık
Diyagram


Kardinalite             Zorunlu (1)
Açıklama                Bu eleman, başlık bilgilerinin taşındığı gruptur.

    3.3.1.1 versiyon

Version                                Versiyon Numarası
Kardinalite        Zorunlu(1)
Açıklama           Rapor belgesinin versiyon numarası yazılacaktır. Bu değer “1.0” dır.
Kullanım           1.0
Örnek              <earsiv:versiyon>1.0</earsiv:versiyon>

    3.3.1.2 mukellef

mukellef                               Mükellef
Kardinalite        Zorunlu(1)
                   Raporun sahibi mükellefin VKN ya da TCKN'sinin yazılacağı alandır.
Açıklama
                   Gerçek/Tüzel durumuna göre seçilmelidir.
Kullanım           Nümerik
e-Arşiv Kılavuzu                                                                Mart 2014
Versiyon : 1.0                                                                       9/25
Örnek              <earsiv:vkn>9999999999</earsiv:vkn> ya da
                   <earsiv:tckn>99999999999</earsiv:tckn>

    3.3.1.3 hazirlayan

hazirlayan                            Hazırlayan
Kardinalite        Zorunlu(1)
                   Raporu hazırlayan mükellefin kendisi ise kendi VKN ya da TCKN'sinin,
Açıklama           özel entegratör ise özel entegratörün VKN’sinin yazılacağı alandır.
                   Gerçek veya Tüzel kişilik durumuna göre seçilmelidir.
Kullanım           Nümerik
Örnek              <earsiv:vkn>9999999999</earsiv:vkn> ya da
                   <earsiv:tckn>99999999999</earsiv:tckn>

    3.3.1.4 raporNo

raporNo                               Rapor Numarası
Kardinalite        Zorunlu(1)
                   Rapor numarası tekil olan GUID formatında olmalıdır. Büyük-küçük
Açıklama
                   harf duyarlılığı bulunmaktadır.
Kullanım           Alfa nümerik
Örnek              <earsiv:raporNo>229ABF7D-16EF-498A-8FCE-
                   0CAC221459CC</earsiv:raporNo>

    3.3.1.5 donemBaslangicTarihi

donemBaslangicTarihi                    Dönem Başlangıç Tarihi
Kardinalite        Zorunlu (1)
Açıklama           e-Arşiv Raporunun dönem başlangıç tarihi yazılmalıdır.
Kullanım           Yıl-Ay-Gün (YYYY-AA-GG)
Örnek              <earsiv:donemBaslangicTarihi>
                   2013-08-01</earsiv:donemBaslangicTarihi>

    3.3.1.6 donemBitisTarihi

donemBitisTarihi                              Dönem Bitiş Tarihi
Kardinalite             Zorunlu (1)
Açıklama                e-Arşiv Raporunun dönem bitiş tarihi yazılmalıdır.
Kullanım                Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                   <earsiv:donemBitisTarihi>
                        2013-08-07</earsiv:donemBitisTarihi>

    3.3.1.7 bolumBaslangicTarihi

bolumBaslangicTarihi                  Bölüm Başlangıç Tarihi
Kardinalite         Zorunlu (1)
Açıklama            Bu elemana arşiv dosyasının birden çok bölüme ayrılması
e-Arşiv Kılavuzu                                                              Mart 2014
Versiyon : 1.0                                                                   10/25
                     halinde ilgili bölümün başlangıç tarihi yazılacaktır. Tek bölüm
                     ise dönem başlangıç tarih ile aynı olacaktır.
Kullanım             Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                <earsiv:bolumBaslangicTarihi>
                     2013-08-01</earsiv:bolumBaslangicTarihi>

    3.3.1.8 bolumBitisTarihi

bolumBitisTarihi                            Bölüm Bitiş Tarihi
Kardinalite          Zorunlu (1)
                     Bu elemana arşiv dosyası bölümlere ayrıldıysa ilgili bölümün
Açıklama             bitiş tarihi yazılacaktır. Tek bölüm ise dönem bitiş tarih ile aynı
                     olacaktır.
Kullanım             Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                <earsiv:bolumBitisTarihi>
                     2013-08-01</earsiv:bolumBitisTarihi>

    3.3.1.9 bolumNo

bolumNo                                     Bölüm Numarası
Kardinalite          Zorunlu (1)
                     Bu elemana arşiv dosyası bölümlere ayrıldıysa ilgili bölümün
Açıklama
                     bölüm numarası yazılacaktır. Tek bölüm ise 1 yazılacaktır.
Kullanım             Nümerik
Örnek                <earsiv:bolumNo>1</earsiv:bolumNo>

    3.3.1.10 Signature

Signature                                   İmza Bilgisi
Kardinalite          Zorunlu (1)
Açıklama             Bu elemanda XADES-A imza bilgisi yer alacaktır.


e-Arşiv Kılavuzu                                                               Mart 2014
Versiyon : 1.0                                                                     11/25
3.3.2 fatura

fatura                            Fatura
Diyagram


Kardinalite        Zorunlu (0..n)
Açıklama           Bu eleman fatura özet bilgilerinin taşındığı elemandır.

    3.3.2.1 faturaNo

faturaNo                                   Fatura Numarası
Kardinalite        Zorunlu (1)
Açıklama           Bu elemana fatura numarası yazılacaktır.
Kullanım           Alfa nümerik
Örnek              <earsiv:faturaNo>CDE2013000000001</earsiv:faturaNo>

    3.3.2.2 gonderimSekli

gonderimSekli                              Gönderim Şekli
Kardinalite        Zorunlu (1)
                   Bu elemana faturanın gönderim şekli yazılmalıdır. Aşağıdaki
                   değerleri almak zorundadır.
Açıklama
                   KAGIT
                   ELEKTRONIK
Kullanım           Sınırlandırılmış

e-Arşiv Kılavuzu                                                             Mart 2014
Versiyon : 1.0                                                                  12/25
Örnek              <earsiv:gonderimSekli>KAGIT</earsiv:gonderimSekli>

    3.3.2.3 dosyaAdi

dosyaAdi                                 Dosya Adı
Kardinalite        Zorunlu (1)
                   Bu elemana faturanın oluşturulduğu formattaki dosya adı
Açıklama
                   yazılacaktır.
Kullanım           fatura.pdf
Örnek              <earsiv:dosyaAdi>fatura.pdf</earsiv:dosyaAdi>

    3.3.2.4 ozetDeger

ozetDeger                                Özet Değer
Kardinalite        Zorunlu (1)
                   Bu elemana mali mühürle ya da nitelikli elektronik sertifika ile
Açıklama           zaman damgalı olarak imzalanmış faturanın SHA-256 hash
                   değeri yazılacaktır.
Kullanım           Hex formatında olmalıdır.
Örnek              <earsiv:ozetDeger>688787d8ff144c502c7f5cffaafe2cc588d86
                   079f9de88304c26b0cb99ce91c6</earsiv:ozetDeger>

    3.3.2.5 duzenlenmeTarihi

duzenlemeTarihi                         Düzenleme Tarihi
Kardinalite        Zorunlu (1)
Açıklama           Bu elemana faturanın düzenleme tarihi yazılacaktır.
Kullanım           Yıl-Ay-Gün (YYYY-AA-GG)
Örnek              <earsiv:duzenlenmeTarihi>2013-08-
                   01</earsiv:duzenlenmeTarihi>

    3.3.2.6 duzenlenmeZamani

duzenlemeZamani                          Düzenleme Zamanı
Kardinalite        Zorunlu (1)
Açıklama           Bu elemana faturanın düzenleme zamanı yazılacaktır.
Kullanım           Saat:Dakika:Saniye (SS-DD-SnSn)
Örnek              <earsiv:duzenlenmeZamani>14:20:00</earsiv:duzenlenmeZa
                   mani>

    3.3.2.7 toplamTutar

toplamTutar                              Fatura Toplam Tutarı
Kardinalite        Zorunlu (1)
Açıklama           Bu elemana faturanın vergi hariç toplam tutarı girilecektir.
Kullanım           Nümerik
Örnek              <earsiv:toplamTutar>1500</earsiv:toplamTutar>
e-Arşiv Kılavuzu                                                           Mart 2014
Versiyon : 1.0                                                                    13/25
    3.3.2.8 odenecekTutar

odenecekTutar                                    Fatura Ödenecek Tutarı
Kardinalite               Zorunlu (1)
Açıklama                  Bu elemana faturanın ödenecek tutarı girilecektir.
Kullanım                  Nümerik
Örnek                     <earsiv:odenecekTutar>1500</earsiv:odenecekTutar>

    3.3.2.9 paraBirimi

paraBirimi                                       Fatura Para Birimi
Kardinalite               Zorunlu (1)
                          Bu elemana faturada kullanılacak para birimi girilmelidir. ISO
Açıklama
                          4217 Standardından alınmalıdır.
Kullanım                  Alfanümerik
Örnek                     <earsiv:paraBirimi>TRY</earsiv:paraBirimi>

    3.3.2.10 vergiBilgisi

vergiBilgisi                              Vergi Bilgisi
Diyagram


Kardinalite              Zorunlu (1)
Açıklama                 Bu elemana faturanın vergi bilgileri girilecektir.

                 3.3.2.10.1       vergilerToplami

vergilerToplami                       Vergiler Toplamı
Kardinalite     Zorunlu (1)
Açıklama        Bu elemanda faturadaki vergilerin genel toplamı yazılacaktır.
Kullanım        Nümerik
Örnek           <earsiv:vergilerToplami>300</earsiv:vergilerToplami>

                 3.3.2.10.2       vergi

vergi                                        Vergi Bilgileri
Kardinalite           Zorunlu (1..n)

e-Arşiv Kılavuzu                                                                Mart 2014
Versiyon : 1.0                                                                      14/25
                      Bu elemanda vergi kodu, tutarı, oranı ve matrah bilgileri
Açıklama              bulunacaktır. Vergi kodu olarak e-Fatura Uygulaması Kod Listeleri
                      dokümanındaki kodlar kullanılmalıdır.
Kullanım              matrah, zorunlu(1) : Vergi matrahı
                      vergiKodu, zorunlu(1) : Verginin kodu
                      vergiTutari, zorunlu(1) : Vergi tutarı
                      vergiOrani, seçimli(0..1) : Vergi oranı
Örnek                 <earsiv:matrah>1000</earsiv:matrah>
                      <earsiv:vergiKodu>0015</earsiv:vergiKodu>
                      <earsiv:vergiTutari>180</earsiv:vergiTutari>
                      <earsiv:vergiOrani>18</earsiv:vergiOrani>

                 3.3.2.10.3       tevkifat

tevkifat                                     Tevkifat Bilgileri
Kardinalite           Seçimli (0..n)
                      Bu elemanda tevkifat ile ilgili tevkifat kodu, tutarı, oranı bilgileri
                      bulunacaktır.     Tevkifat kodu alanına İnternet Vergi Dairesi
Açıklama
                      Beyanname Düzenleme Programında yayınlanan kodlardan ilgili
                      olan yazılmalıdır.
Kullanım              tevkifatKodu, zorunlu(1) : Tevkifat kodu
                      tevkifatTutar, zorunlu(1) : Tevkifat tutari
                      tevkifatOrani, zorunlu(1) : Tevkifat oranı
Örnek                 <earsiv:tevkifatKodu>410</earsiv:tevkifatKodu>
                      <earsiv:tevkifatTutari>36 </earsiv:tevkifatTutari>
                      <earsiv:tevkifatOrani>20</earsiv:tevkifatOrani>


    3.3.2.11 aliciBilgileri

aliciBigileri                            Alıcı Bilgileri
Diyagram


Kardinalite              Zorunlu (1)
                         Bu elemanda faturanın alıcısına ait bilgilere yer verilecektir.
                         Alıcının tüzel kişi ya da gerçek kişi olmasına göre bilgilerin
Açıklama
                         yazımına dikkat edilmelidir.


e-Arşiv Kılavuzu                                                                   Mart 2014
Versiyon : 1.0                                                                         15/25
                 3.3.2.11.1         tuzelKisi

tuzelKisi                                   Tuzel Kişi
Kardinalite               Seçimli (0..1)
Açıklama                  Alıcı, tüzel kişi ise ilgili bilgiler yazılmalıdır.
Kullanım                  vkn: Vergi kimlik numarası
                          unvan: Tüzel kişi unvanı

                 3.3.2.11.2         gercekKisi

gercekKisi                                      Gerçek Kişi
Kardinalite           Seçimli (0..1)
Açıklama              Alıcı, gerçek kişi ise ilgili bilgiler yazılmalıdır.
Kullanım              tckn: Vatandaşlık numarası
                      adiSoyadi: Adı soyadı yazılacaktır.


                 3.3.2.11.3         tesisatNumarasi

tesisatNumarasi                        tesisatNumarasi
Kardinalite     Seçimli (0..1)
                Telefon, gsm, elektrik, su, gaz, internet, televizyon aboneliği gibi
                abonelik esasına göre fatura düzenleyen mükelleflerin müşterileri
                adına tahsis ettikleri tesisat, hizmet veya hat numaralarını bu
Açıklama        alana yazmaları zorunludur.
                Önemli Not: Bu eleman şema kuralları gereği seçimlik olarak
                kullanılmaktadır. Abone faturası düzenleyenler bu alana doğru
                bilgileri yazmakla yükümlüdür.
Kullanım

    3.3.2.12 internetSatisBilgi

internetSatisBilgi                          İnternet Satış Bilgileri
Diyagram


Kardinalite               Seçimli (0..1)
                          İnternet üzerinden gerçekleştirilen satışlara ait faturalarda bu
Açıklama
                          gruba ait elemanlara gerekli bilgilerin yazılması zorunludur.

e-Arşiv Kılavuzu                                                                  Mart 2014
Versiyon : 1.0                                                                        16/25
                         Önemli Not: Bu eleman şema kuralları gereği seçimlik olarak
                         kullanılmaktadır. 433 no.lu Vergi Usul Kanunu Genel Tebliği
                         uyarınca; İnternet üzerinden satış yapanlar, bu alana doğru
                         bilgileri yazmakla yükümlüdür.

                 3.3.2.12.1        webAdresi

webAdresi                                           Web Adresi
Kardinalite               Zorunlu (1)
Açıklama                  Bu elemana alış veriş yapılan web sitesinin adresi yazılacaktır.
Kullanım                  Alfa nümerik
Örnek                     <earsiv:webAdresi>http://www.abcdefg.com.tr</earsiv:webA
                          dresi>


                 3.3.2.12.2        odemeSekli

odemeSekli                                          Ödeme Şekli
Kardinalite               Zorunlu (1)
                          Bu elemana ödeme şekli yazılmalıdır. Değer olarak
                          KREDIKARTI/BANKAKARTI,
                          EFT/HAVALE
                          KAPIDAODEME
Açıklama                  ODEMEARACISI
                          DIGER - "Bu alana açıklama girilmelidir"
                          değerlerini alabilir.
                          DIGER seçildiğinde yapılan ödeme şekli mutlaka yazılmalıdır.
Kullanım                  Sınırlandırılmış
Örnek                     <earsiv:odemeSekli>KREDIKARTI/BANKAKARTI</earsiv:odeme
                          Sekli>
                          <earsiv:odemeSekli>DIGER     –    ödeme     yönteminin
                          adı</earsiv:odemeSekli>

                 3.3.2.12.3        odemeAracisiAdi

odemeAracisiAdi                                     Ödeme Aracısı Adı
Kardinalite               Seçimli (0..1)
                          Ürün bedeli bir ödeme platformu ya da ödeme aracısı
Açıklama                  üzerinden tahsil ediliyorsa bu platformun ya da aracının adı
                          veya unvanı yazılacaktır.
Kullanım                  Serbest metin
Örnek                     <earsiv:odemeAracısıAdı>XYXödeme
                          platformu</earsiv:odemeAracısıAdı>

                 3.3.2.12.4        odemeTarihi


e-Arşiv Kılavuzu                                                                     Mart 2014
Versiyon : 1.0                                                                           17/25
odemeTarihi                                       Ödeme Tarihi
Kardinalite               Zorunlu (1)
Açıklama                  Bu elemana ödemenin yapıldığı tarih yazılmalıdır
Kullanım                  Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                     <earsiv:odemeTarihi>2013-08-01</earsiv:odemeTarihi>

                 3.3.2.12.5       gonderiBilgileri

gonderiBilgileri                          Gönderi Bilgileri
Diyagram


Kardinalite              Seçimli (0..1)
                         gonderimTarihi, zorunlu(1) : Bu elemana gönderinin yapıldığı
                         veya satışa konu hizmetin ifa edildiği tarih Yıl-Ay-Gün (YYYY-
Kullanım                 AA-GG) formatında yazılmalıdır.
                         gonderiTasiyan, zorunlu(1) : Gönderi taşıyana ait bilgiler
                         yazılacaktır.
                         Bu elemana ürünün alıcıya gönderildiği tarih ve taşıyıcı bilgileri
                         yazılmalıdır. Ürün mükellefin kendisi tarafından alıcıya teslim
Açıklama                 ediliyorsa kendisine ait bilgiler yazılacaktır. Kargo veya Lojistik
                         kurumu ile taşıma yaptırılıyorsa bu kurumun bilgileri
                         yazılacaktır.
                         <earsiv:gonderiBilgileri>
                            <earsiv:gonderimTarihi>2013-08-05</earsiv:gonderimTarihi>
                           <earsiv:gonderiTasiyan>
                             <earsiv:tuzelKisi>
Örnek                         <earsiv:vkn>9999999999</earsiv:vkn>
                              <earsiv:unvan>XYZ             Kargo            A.Ş.</earsiv:unvan>
                             </earsiv:tuzelKisi>
                           </earsiv:gonderiTasiyan>
                         </earsiv:gonderiBilgileri>


    3.3.2.13 ynOkcFisBilgisi


ynOkcFisBilgisi                              Yeni Nesil Ödeme Kaydedici Cihaz Fiş Bilgisi
Diyagram


e-Arşiv Kılavuzu                                                                       Mart 2014
Versiyon : 1.0                                                                             18/25
Kardinalite        Seçimli (0..1)
                   3100 sayılı Kanun ve 426 sıra numaralı Vergi Usul Kanunu Genel
                   Tebliği kapsamında yapılan düzenlemelere uygun olarak ödeme
                   kaydedici cihazlardan (yeni nesil dâhil) bilgi fişi düzenlenmesi
                   halinde; (satışın yazarkasadan yapılması ve elektronik ortamda
                   iletilen e-arşiv faturası ile belgelendirme durumu)
Açıklama
                          Fatura düzenleme sürecinin bir parçası olan bilgi fişinde
                           yer alan yukarıdaki bilgilerin bu elemanda gösterilmesi
                           zorunludur.
                        Bilgi fişinde yer alan ve bu elemanda gösterilen okcSeriNo,
                           zNo, fisNo ve fisTarih bilgileri ait olduğu fatura üzerinde de
                           mutlaka gösterilmelidir.
Kullanım           okcSeriNo, zorunlu(1) : 12 haneli Cihaz Seri No
                   zNo, zorunlu(1) : Z Numarası
                   fisNo, zorunlu(1) : Bilgi Fişi Numarası
                   fisTarih, zorunlu(1) : Bilgi Fişinin Tarihi
Örnek              <earsiv:ynOkcFisBilgisi>
                          <earsiv:okcSeriNo>AS0000031178</earsiv:okcSeriNo>
                          <earsiv:zNo>34</earsiv:zNo>
                          <earsiv:fisNo>2</earsiv:fisNo>
                          <earsiv:fisTarih>2014-01-26</earsiv:fisTarih>
                   </earsiv:ynOkcFisBilgisi>


3.3.3 faturaIptal

faturaIptal                            Fatura İptal
Diyagram


Kardinalite            Seçimli (0..n)
                       Bu elemana düzenlendikten sonra çeşitli nedenlerle iptal
Açıklama
                       edilen faturalara ait bilgiler yazılacaktır.

    3.3.3.1 faturaNo

faturaNo                                       Fatura No
Kardinalite            Zorunlu (1)
Açıklama               Bu elemana iptal edilen faturanın numarası yazılacaktır.
Kullanım               Alfa nümerik

e-Arşiv Kılavuzu                                                                Mart 2014
Versiyon : 1.0                                                                      19/25
Örnek                <earsiv:faturaNo>FGH2013000000001</earsiv:faturaNo>

    3.3.3.2 iptalTarihi

iptalTarihi                                 İptal Tarihi
Kardinalite          Zorunlu (1)
Açıklama             Bu elemana iptal edilen faturanın tarihi yazılacaktır.
Kullanım             Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                <earsiv:iptalTarihi>2013-09-02</earsiv:iptalTarihi>

    3.3.3.3 toplamTutar

toplamTutar                              Fatura Toplam Tutarı
Kardinalite          Zorunlu (1)
                     Bu elemana iptal edilen faturanın vergi hariç toplam tutarı
Açıklama
                     girilecektir.
Kullanım             Nümerik
Örnek                <earsiv:toplamTutar>2000</earsiv:toplamTutar>


    4 Elektronik Arşiv Raporunun Hazırlanması
Elektronik Arşiv raporu aylık/haftalık olarak bu kılavuzun 3.3 maddesindeki bilgilere
ve kılavuz ekindeki şemada belirtilen standartlara göre hazırlanmalı ve XADES-A
standardı kullanılarak mali mühür ile imzalanmalıdır.


    5 Elektronik Arşiv Raporlarının Başkanlık Sistemine
      Aktarımı
e-Arşiv izni alan mükellefler ve e-arşiv hizmeti verme konusunda Başkanlıktan izin
alan özel entegratörler, elektronik ortamda oluşturdukları belgelere ilişkin olarak,
Başkanlığın www.efatura.gov.tr internet adresinde yayımlanan veri formatı ve
standardına uygun e-Arşiv Raporunu aylık olarak oluşturup takip eden ayın 15 nci
günü saat 24:00’a kadar bu kılavuzda belirlenen yöntemle Başkanlık sistemine
aktaracaklardır. Raporlar, aktarım süresi içerisinde mali mühür ya da NES ile zaman
damgalı olarak onaylanmak zorundadır.

Gönderim web servis üzerinden sağlanacaktır. Başkanlığın belirlediği web servis
tanımları doğrultusunda e-arşiv izni alan mükellef veya e-arşiv hizmeti veren izin
almış özel entegratör, verileri göndermek için e-arşiv rapor web servis istemcisi

e-Arşiv Kılavuzu                                                              Mart 2014
Versiyon : 1.0                                                                   20/25
hazırlayacaktır. Web servis tanımı e-arşiv paketinde belirtilen wsdl tanımında
mevcuttur. e-Arşiv izni alanlar gönderim IP'sini Başkanlığa bildireceklerdir.

Başkanlıktan e-arşiv hizmeti verme için izin alan özel entegratörler e-fatura
platformu HR-XML bildirimi ile hizmet verdikleri mükellefleri Başkanlık sistemine
bildireceklerdir.

Gönderim servisinde sendDocumentFile ve getBatchStatus olmak üzere iki metot
bulunmaktadır. sendDocumentFile metodu, UUID formatında olması gereken dosya
ismini ve gönderilmesi gereken dosyanın DataHandler'ını alır. Gönderilmesi gereken
dosya ziplenmiş olmalıdır. Zip dosyası içinde aynı isimde XML dosyası bulunmalıdır.
Zipli dosyanın açık boyutu en fazla 100Mb olmalıdır. Eğer bu boyutu geçiyorsa rapor
bölünmelidir. Bu XML http://www.efatura.gov.tr adresinde yayınlanan eArsiv
paketindeki eArsiv.xsd şemasına göre hazırlanmalıdır. getBatchStatus metodu, input
parametresi        olarak    paket   ID   almaktadır.   Paketin   durumunu    sorgularken
kullanılmalıdır.

Webservis güvenliği, WSS kullanılarak SOAP mesajındaki TimeStamp ve Body blokları
mali mühür ya da NES ile imzalanarak sağlanmalıdır. Headerdaki imza alanının
signature key identifier'ı DirectReference olmalıdır. İmzanın canonicalization metod
algoritması "http://www.ws.org/2001/10/xml-exc-c14n#" olması tavisye edilir.
Signature        metod      algoritması   "http://www.w3.org/2001/04/xmldsig-more#rsa-
sha256" olmalıdır.

Özel entegratörlerden e-arşiv hizmeti alan mükellefler, istemeleri halinde izin almış
başka özel entegratöre geçiş yapabilirler. Bu geçiş ay sonu itibariyle yapılabilir.

Eğer böyle bir geçiş planlanıyorsa, mükellefin o ayın paketlerini bölmeden bulunduğu
özel entegratörle tamamını gönderip, yeni ayda yeni özel entegratörle paketlerini
göndermeye devam etmesi gerekmektedir.


e-Arşiv Kılavuzu                                                                 Mart 2014
Versiyon : 1.0                                                                        21/25
    6 e-Arşiv Fatura Standardı
Kullanılan elektronik belge formatı, üzerinde mali mühür/NES taşımaya, belge
üzerinde doğrulamaya, görüntülemeye, istenen işlenebilir veri formatını taşımaya ve
kâğıt baskı almaya imkân veren genel tanınırlığa sahip bir format olmalıdır.

İzin alan mükellefler ve özel entegratörler internet üzerinden yapılan satışlar için
sadece bu satışlara özgü, diğer satışlardan ayrı birim kod veya kodları belirleyerek
fatura numarası yapısında kullanmalıdır.

e-Arşiv kapsamında elektronik olarak gönderilecek fatura işlenebilir veri olarak XML
veri taşımalıdır. XML verinin içinde en az aşağıdaki alanlar bulunmalıdır.

       Fatura No

       Düzenleme Tarihi

       Düzenleyen VKN/TCKN

       Alıcı VKN/TCKN

       Ödenecek Tutar

       Varsa faturanın son ödeme tarihi


e-Arşiv Kılavuzu                                                               Mart 2014
Versiyon : 1.0                                                                    22/25
XML verinin şema detayı (faturaOzet.xsd) e-arşiv paketide mevcuttur.

Fatura formatı olarak UBL-TR fatura formatı kullanılıyorsa, ek XML veri taşınmasına
gerek yoktur. Faturanın alıcıya elektronik ortamda iletilmesi durumunda ileti
mesajında UBL-TR formatının görüntülenmesinin, imza/mühür doğrulamasının ve
gerektiğinde kağıt çıktı alınmasının(internet üzerinden yapılan satışta mal iadesi
durumu       gibi)   nasıl   yapılacağına   dair    bilgi   verilmeli,   alıcı   Başkanlığın
www.efatura.gov.tr adresinden sunduğu e-fatura görüntüleme aracı hakkında
bilgilendirilmelidir.

Bu veriler XADES-A standardı kullanılarak mali mühür/ NES ile imzalanmalıdır.


     7 e-Arşiv İzni Alan Özel Entegratörlerin Hizmet
       Verdiği Mükelleflerin Bildirimi
e-Arşiv hizmeti vermek için izin alan özel entegratörler, e-arşiv hizmeti verdikleri
mükellefleri hizmet vermeye başlamadan önce Başkanlığa bildirmek zorundadırlar.

Bildirim, e-Fatura Uygulaması Özel Entegrasyon Kılavuzunun 5. maddesinde geçen
“Özel Entegratör Tarafından Mükellef Bilgisi Aktarımı” kurallarına uygun şekilde
yapılacaktır. e-Arşiv bildirimi için zarf içindeki Identifier alanına earchive yazılmalıdır.

e-Arşiv hizmeti vermek için izin alacak özel entegratörle kullanıcı bildirime ve silme
testlerinden geçmelidirler.


     8 Sistem Bilgi/Hata Kodları
KOD          AÇIKLAMA

             getBatchStatus

30           Paket başarıyla işlendi


e-Arşiv Kılavuzu                                                                   Mart 2014
Versiyon : 1.0                                                                         23/25
15           Paket işlenmeye başlandı

150          Aynı Paket ID

151          Dosya okunamadı

152          Zip dosyası açılamadı

153          Pakette birden fazla dosya var

154          İmza doğrulanamadı

155          Başlık XML validasyon hatası açıklaması

156          Uyumsuz doküman versiyon tipi

157          XML validasyon hatası açıklaması

158          Başlık paket ID ile paket adlandırılması uyumsuz

159          İmza bulunamadı

160          XML veritabanı yazım hatası

161          Okuma hatası

162          Veritabanı hatası

163          Sistem hatası

164          Pakette dosya yok

165          Max dosya boyutu hatası

166          İstek imzası ve paket imzası uyuşmuyor

167          İmza sahibi ile hazırlayan VKN/TCKN uyuşmuyor

             sendDocument

e-Arşiv Kılavuzu                                                Mart 2014
Versiyon : 1.0                                                     24/25
000          Dosya Kaydedildi

001          Gönderici imza yetkisi yok

002          Attachment null olamaz

003          Paket ID boş olamaz

004          Paket daha önceden gönderilmiş

005          Paket dosyası boş olamaz

006          Dosya bulunamadı + (Açıklama)

007          IO Error

008          Error


    9 Test ve Onay
e-Arşiv izni almak isteyen mükelleflerin ve özel entegratörlerin, bu kılavuzda
anlatıldığı şekilde, test ortamındaki e-arsiv webservis metotlarını sorunsuz bir şekilde
kullanabiliyor olması gerekmektedir. Servisleri sorunsuz bir şekilde kullanabilen
mükellefin/özel entegratörün, durumunu Gelir İdaresi Başkanlığına bildirmesi ve
gerçek ortama geçiş talep etmesi gerekmektedir. Gelir İdaresi Başkanlığınca, onay
talep eden mükellefin/özel entegratörün e-Arsiv Webservis kullanım verileri, fatura
ve rapor örnekleri incelenir,(örnekler, Tebliğde ve bu kılavuzlarda istenen tüm
bilgileri kapsayacak nitelikte olmalıdır) sorun teşkil eden bir durum yok ise yazı ile izin
verilerek gerçek ortamda yetkilendirme yapılacaktır.


    10 Test Erişim Adresi

         Test Adresi: https://test.efatura.gov.tr/earsiv/services/EArsivWsPort?wsdl


e-Arşiv Kılavuzu                                                                      Mart 2014
Versiyon : 1.0                                                                           25/25
