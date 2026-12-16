---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "e-Sigorta Poliçesi Teknik Kılavuzu"
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/e-Sigorta_Policesi_Teknik_Kilavuzu_V1.1.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/earsivmevzuat.html"
sayfa: 19
sha256: 43924669dee816c48a2e8abec58cae88bb36be182c11350d5699d48a3e154dbe
boyut_bayt: 1030959
donusturme: "pdftotext"
alindi: 2026-12-16
---

# e-Sigorta Poliçesi Teknik Kılavuzu

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-SİGORTA POLİÇESİ
 TEKNİK KILAVUZU


               Eylül 2023
                ANKARA
          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
                   Yayım
    Versiyon                     Eklenen/Silinen/Değişen Bölüm                 Açıklama
                    Tarihi
       1.0       16.05.2022                   --                 Kılavuzun ilk yayım tarihi
                                                                 2.1 XSD Gösterimi Başlıklı Bölümü
       1.1       22.09.2023
                                                                 Güncellenmiştir.
                                                                 3.1. e-Sigorta Poliçesi Elemanları-
       1.1       22.09.2023                                      Detay Başlıklı Bölümü
                                                                 Güncellenmiştir.


e-Sigorta Poliçesi Teknik Kılavuzu                                                  Eylül/2023
Versiyon : 1.1                                                                          2 / 19
İçindekiler
1.Giriş ...................................................................................................................................................................... 5
2. e-Sigorta Poliçesi Veri Formatı ............................................................................................................................ 5
   2.1.XSD Gösterimi ............................................................................................................................................... 6
3. Elektronik Sigorta Poliçesi ................................................................................................................................... 7
   3.1. e-Sigorta Poliçesi Elemanları-Detay ............................................................................................................. 7
      3.1.1 eSigortaPoliceBelgeNo ........................................................................................................................... 7
      3.1.2 UUID ....................................................................................................................................................... 7
      3.1.3 duzenlenmeTarihi .................................................................................................................................. 7
      3.1.4 duzenlenmeZamani................................................................................................................................ 7
      3.1.5 policeBaslamaTarihi ............................................................................................................................... 8
      3.1.6 policeBitisTarihi ...................................................................................................................................... 8
      3.1.7 grupPoliceNo.......................................................................................................................................... 8
      3.1.8 policeBilgileri .......................................................................................................................................... 8
      3.1.8.1 policeNo .............................................................................................................................................. 8
      3.1.8.2 yenilemeNo ......................................................................................................................................... 9
      3.1.8.3 zeyilNo................................................................................................................................................. 9
      3.1.9 policeParaBirimi ..................................................................................................................................... 9
      3.1.10 kurulusBilgileri ..................................................................................................................................... 9
      3.1.10.1 kurulusKodu ...................................................................................................................................... 9
      3.1.10.2 kurulusVKN...................................................................................................................................... 10
      3.1.10.3 kurulusUnvan .................................................................................................................................. 10
      3.1.10.4 kurulusAdres ................................................................................................................................... 10
      3.1.10.5 kurulus_ilce_adi .............................................................................................................................. 10
      3.1.10.6 kurulus_ilce_kodu ........................................................................................................................... 10
      3.1.10.7 kurulus_il_adi .................................................................................................................................. 10
      3.1.10.8 kurulus_il_kodu............................................................................................................................... 11
      3.1.10.9 kurulus_ulke_kodu.......................................................................................................................... 11
      3.1.11 sigortaIslemTipi .................................................................................................................................. 11
      3.1.12 sigortaBedeliLimitTipi ........................................................................................................................ 11
      3.1.13 sigortaBedeliDoviz ............................................................................................................................. 11
      3.1.14 sigortaBedeli ...................................................................................................................................... 12
      3.1.15 acenteBilgileri .................................................................................................................................... 12
      3.1.15.1 acenteKodu ..................................................................................................................................... 12
      3.1.15.2 acenteAdSoyadUnvan ..................................................................................................................... 12
      3.1.15.3 acenteKimlikTipi .............................................................................................................................. 13
      3.1.15.4 acenteKimlikNo ............................................................................................................................... 13
      3.1.16 sigortaEttirenBilgileri ......................................................................................................................... 13
      3.1.16.1 kimlikTipi ......................................................................................................................................... 13
      3.1.16.2 kimlikNo .......................................................................................................................................... 14
      3.1.16.3 adSoyadUnvan ................................................................................................................................ 14
      3.1.16.4 uyruk ............................................................................................................................................... 14
      3.1.17 sigortaliBilgileri................................................................................................................................... 14
      3.1.17.1 kimlikTipi ......................................................................................................................................... 14
      3.1.17.2 kimlikNo .......................................................................................................................................... 15
      3.1.17.3 adSoyadUnvan ................................................................................................................................ 15
      3.1.17.4 uyruk ............................................................................................................................................... 15
      3.1.18 riskBilgileri .......................................................................................................................................... 15
      3.1.18.1 riskKodu .......................................................................................................................................... 15
      3.1.18.2 aciklama .......................................................................................................................................... 16
      3.1.19 bransListesi ........................................................................................................................................ 16
      3.1.19.1 hazineBransKodu ............................................................................................................................ 16
      3.1.19.2 netPrimDoviz................................................................................................................................... 16
      3.1.19.3 netPrim ........................................................................................................................................... 17
e-Sigorta Poliçesi Teknik Kılavuzu                                                                                                           Eylül/2023
Versiyon : 1.1                                                                                                                                     3 / 19
     3.1.19.4 bsmvTutariDoviz ............................................................................................................................. 17
     3.1.19.5 bsmvTutari ...................................................................................................................................... 17
     3.1.19.6 ghTutariDoviz .................................................................................................................................. 17
     3.1.19.7 ghTutari ........................................................................................................................................... 17
     3.1.19.8 thgfTutari ........................................................................................................................................ 18
     3.1.19.9 thgfTutariDoviz ............................................................................................................................... 18
     3.1.19.10 ysvTutariDoviz ............................................................................................................................... 18
     3.1.19.11 ysvTutari........................................................................................................................................ 18
4. e-Sigorta Poliçesi Standardı .............................................................................................................................. 19
5 Elektronik Sigorta Poliçesi Raporlarının Hazırlanması ....................................................................................... 19
6 Elektronik Sigorta Poliçesi Raporlarının Başkanlık Sistemine Aktarımı .............................................................. 19


e-Sigorta Poliçesi Teknik Kılavuzu                                                                                                  Eylül/2023
Versiyon : 1.1                                                                                                                            4 / 19
1.Giriş

509 sıra numaralı Vergi Usul Kanunu Genel Tebliği ile getirilen Elektronik Sigorta Poliçesi (e-Sigorta
Poliçesi) Uygulaması kapsamında sigorta, emeklilik ve reasürans şirketleri ile sigorta ve emeklilik
aracılarının kağıt ortamda düzenlediği sigorta poliçelerinin elektronik ortamda düzenlemesi ve oluşan
elektronik belgelerin imzalanması ile raporlarının ise mali mühür ve zaman damgalı olarak onaylanması
ve oluşturulan raporların Başkanlık sistemine aktarılması süreçleri bu kılavuzda açıklanmıştır.
Bu kılavuz, e-Sigorta Poliçesi Uygulamasına ilişkin yazılım geliştireceklerin teknik konularda ihtiyaç
duyabilecekleri bilgileri vermek amacıyla hazırlanmıştır.
Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup Language-Genişletilebilir
İşaretleme Dili) ve adı geçen diğer kavramlar hakkında temel düzeyde bilgi sahibi olunması
gerekmektedir.
Kılavuzda verilen örnekler, şema yapısında yer alan elemanların kullanım şeklini gösterme amacıyla
hazırlanmış olup, mükelleflerin hazırlayacağı raporlarda elemanların kullanımı bakımından bağlayıcı
değildir.


2. e-Sigorta Poliçesi Veri Formatı

Bu kılavuz, e-sigorta poliçesi uygulaması kapsamında hazırlanan belgelerde yer alan elemanlara ait XSD,
tanımlama, kullanım şekilleri, kardinaliteler hakkında bilgi vermek ve örnek kullanım şekillerini
göstermek amacı ile hazırlanmıştır.
Kılavuz içerisinde Sigorta Poliçesi belgesine ilişkin her bir eleman açıklanırken aşağıdaki tablo yapısı
kullanılmıştır.


      [Eleman: adı]                                    [Eleman: Türkçe karşılığı]
      Diyagram                Bu satırda anlatılan elemanın diyagramı sunulmaktadır.
      Kardinalite             Bu bölümde elemanın kardinalitesi sunulmaktadır.
                              Kardinaliteler aşağıdaki şekilde olabilir:
                              Zorunlu(1): Eleman zorunlu ve mutlaka bir tane bulunmak
                              zorundadır.
                              Zorunlu(1..n): Eleman zorunlu ve en az bir tane bulunmak zorundadır.
                              Eleman birden fazla tekrarlayabilir.
                              Seçimli(0..1): Eleman seçimlidir ve en çok bir tane bulunabilir.
                              Seçimli(0..n): Eleman seçimlidir ve birden fazla tekrarlayabilir.
                              Bağımlı(1): Eleman seçimlidir ve mutlaka 1 tane bulunabilir.
                              Bağımlı(0..1): Eleman bağımlıdır ve en çok bir tane bulunabilir.
                              Bağımlı(0..n):Eleman bağımlıdır ve birden fazla tekrarlayabilir.
      Açıklama                Elemanın ne amaçla kullanıldığı bu bölümde açıklanmaktadır.


e-Sigorta Poliçesi Teknik Kılavuzu                                                    Eylül/2023
Versiyon : 1.1                                                                            5 / 19
      Kullanım                Elemanın nasıl kullanılacağı, diğer elemanlar arasındaki ilişkiler,
                              elemanın veri tipi, elemandaki kısıtlar detaylı olarak bu bölümde
                              açıklanır. Karmaşık elemanların gösterdiği ortak
                              sınıflar ayrıca “Bknz.” ile referans verilmektedir.
      Örnek                   Eleman için bir veya daha çok XML örneği bu bölümde
                              sunulmaktadır.


2.1.XSD Gösterimi

e-Sigorta Poliçesi belgesine attach yöntemi eklenecek sigorta poliçesinin verilerini gösterir XML’e ait
XSD şemasının ana elemanlarının gösterimi aşağıdaki gibidir.


e-Sigorta Poliçesi Teknik Kılavuzu                                                    Eylül/2023
Versiyon : 1.1                                                                            6 / 19
3. Elektronik Sigorta Poliçesi

3.1. e-Sigorta Poliçesi Elemanları-Detay


3.1.1 eSigortaPoliceBelgeNo
 eSigortaPoliceBelgeNo                      e-Sigorta Poliçesi Belge Numarası
 Kardinalite             Zorunlu(1)
                         Üç haneli TSB tarafından tanımlanan Sigorta Şirketinin kuruluş kodu ile
                         dört hanesi belgenin düzenlendiği yılı kalan dokuz hane ise sigorta şirketi
 Açıklama                tarafından üretilecek tekil numarayı ifade edecek şekilde, 16 haneli belge
                         numarasının sigorta şirketleri tarafından oluşturularak poliçe üzerinde
                         yer alması beklenmektedir.
 Kullanım                Nümerik
 Örnek                   < eSigortaPoliceBelgeNo>PLC2022000000001</eSigortaPoliceBelgeNo >


3.1.2 UUID
 UUID                                                     UUID
 Kardinalite           Zorunlu(1)
                       Belgeyi hazırlayan mükellefin kendisi veya özel entegratör ise özel
 Açıklama
                       entegratörün oluşturduğu 36 karakterlik UUID numarasıdır.
 Kullanım              Alfa Nümerik
 Örnek                 <UUID>F47AC10B-58CC-4372-A567-0E02B2C3D479</UUID>


3.1.3 duzenlenmeTarihi
 duzenlenmeTarihi                            Düzenlenme Tarihi
 Kardinalite       Zorunlu  (1)
                   Poliçenin düzenlendiği (sözleşmenin imzalandığı, muhasebeleştiği) tarihi
 Açıklama
                   belirten alandır.
 Kullanım          Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek             < duzenlenmeTarihi >2021-01-01</ duzenlenmeTarihi >


3.1.4 duzenlenmeZamani
 duzenlenmeZamani                           Düzenlenme Zamanı
 Kardinalite       Zorunlu (1)
                   Poliçenin düzenlendiği (sözleşmenin imzalandığı, muhasebeleştiği) saati
 Açıklama
                   belirten alandır.
 Kullanım          Saat:Dakika:Saniye
 Örnek             < duzenlenmeZamani >14:50:00</ duzenlenmeZamani >


e-Sigorta Poliçesi Teknik Kılavuzu                                                      Eylül/2023
Versiyon : 1.1                                                                              7 / 19
3.1.5 policeBaslamaTarihi
 policeBaslamaTarihi                         Poliçe Başlama Tarihi
 Kardinalite         Zorunlu (1)
                     Poliçenin üzerinde yer alan sigorta teminatının yürürlüğe girdiği tarihi
 Açıklama
                     belirten alandır.
 Kullanım            Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek               <policeBaslamaTarihi>2021-01-01</policeBaslamaTarihi>


3.1.6 policeBitisTarihi
 policeBitisTarihi                                    Poliçe Bitiş Tarihi
 Kardinalite         Zorunlu   (1)
                     Sigorta teminatının sona erdiği tarihi belirten alandır. Genellikle poliçeler 1
 Açıklama            yıl (365 gün) sürelidir. Bazı ürünlerde bu süre 1 yıldan kısa olabileceği gibi, bazı
                     ürünlerde de uzun süreli olabilir.
 Kullanım            Yıl-Ay-Gün (YYYY-AA-GG)
 Örnek               <policeBitisTarihi>2021-12-31</policeBitisTarihi>


3.1.7 grupPoliceNo
 grupPoliceNo                                  Grup Poliçe Numarası
 Kardinalite       Seçimli (0...1)
                   Aynı sigorta ettiren tarafından, birden fazla kişi için aynı riskleri teminat altına
                   alan poliçe grup poliçesi olup bu poliçenin numarası grup poliçe numarasıdır.
                   Sigorta şirketinin kendi bünyesinde verdiği grup poliçe numarasının tutulduğu
 Açıklama          alandır.
 Kullanım          Alfa Nümerik
                   <grupPoliceNo>100001</grupPoliceNo> veya <grupPoliceNo>A100001</
 Örnek             grupPoliceNo>


3.1.8 policeBilgileri
 policeBilgileri                                          Poliçe Bilgileri
 Kardinalite          Zorunlu (1)
                      Sigorta şirketi tarafından “Yenileme Numarası” ve “Zeyil Numarası”
 Açıklama             bilgilerinin yazıldığı alandır.
 Kullanım             Alfa Nümerik
 Örnek                < policeBilgileri >0</ policeBilgileri >


3.1.8.1 policeNo
 policeNo                                              Poliçe Numarası
 Kardinalite            Zorunlu(1)
 Açıklama               Sigorta şirketi tarafından poliçeyi niteleyen numaradır.
 Kullanım               Alfa nümerik
 Örnek                  <policeNo>A100001</ policeNo>


e-Sigorta Poliçesi Teknik Kılavuzu                                                           Eylül/2023
Versiyon : 1.1                                                                                   8 / 19
3.1.8.2 yenilemeNo
 yenilemeNo                                        Yenileme Numarası
 Kardinalite       Zorunlu (1)
                   Sigorta şirketi tarafında, “Poliçe Numarası” ile beraber kullanılarak poliçeyi
 Açıklama          niteleyen alandır.
 Kullanım          Alfa Nümerik
 Örnek             <yenilemeNo>0</yenilemeNo>


3.1.8.3 zeyilNo
 zeyilNo                                             Zeyil Numarası
 Kardinalite           Zorunlu (1)
                       Poliçenin yürürlüğü sırasında meydana gelebilecek her türlü değişiklikleri
                       belirten, poliçenin ayrılmaz bir parçası olarak düşünülen ek sözleşmeyi
 Açıklama              niteleyen numaradır.
 Kullanım              Alfa Nümerik
 Örnek                 <zeyilNo>1</zeyilNo>


3.1.9 policeParaBirimi
 policeParaBirimi                                 Poliçe Para Birimi
 Kardinalite        Zorunlu (1)
                    Poliçede yer alan teminatlara ait prim, vergi, muafiyet gibi tutarsal kalemlerin
                    hangi para biriminden düzenlendiği bilgisinin tutulduğu alandır. İşlem hangi
 Açıklama
                    döviz tipi üzerinden yapılıyorsa, o döviz tipinin (ISO STANDARTI ÖR: TRY, USD,
                    EUR ) ISO standartlarına uygun kodu ile bildirim yapılacaktır.
 Kullanım           Alfa Nümerik
 Örnek              <policeParaBirimi>TRY</policeParaBirimi >


3.1.10 kurulusBilgileri
 kurulusBilgileri                                 Kuruluş Bilgileri
 Kardinalite         Zorunlu(1)
                     Türkiye Sigorta ve Reasürans Şirketleri Birliği (TSB) tarafından Sigorta
 Açıklama            Şirketinin bilgileri
 Kullanım            Alfa Nümerik
 Örnek               <kuruluşBilgileri>041</kurulusBilgileri>


3.1.10.1 kurulusKodu
 kurulusKodu                                       Kuruluş Kodu
 Kardinalite       Zorunlu(1)
                   Türkiye Sigorta ve Reasürans Şirketleri Birliği (TSB) tarafından tanımlanan
 Açıklama          Sigorta Şirketinin kuruluş kodu
 Kullanım          Alfa Nümerik
 Örnek             <kurulusKodu>041</kurulusKodu>


e-Sigorta Poliçesi Teknik Kılavuzu                                                      Eylül/2023
Versiyon : 1.1                                                                              9 / 19
3.1.10.2 kurulusVKN
 kurulusVKN                                          Kuruluş VKN
 Kardinalite        Zorunlu(1)
 Açıklama           Sigorta Şirketinin Vergi Kimlik Numarası Bilgisi
 Kullanım           Alfa Nümerik
 Örnek              <kurulusVKN>1234567890</kurulusVKN>


3.1.10.3 kurulusUnvan
 kurulusUnvan                                 Kuruluş Unvan
 Kardinalite       Zorunlu(1)
 Açıklama          Sigorta Şirketinin Unvanı
 Kullanım          Alfa Nümerik
 Örnek             <kurulusUnvan>XXXSigortaA.Ş.</kurulusUnvan>


3.1.10.4 kurulusAdres
 kurulusAdres                                  Kuruluş Adres
 Kardinalite        Zorunlu(1)
 Açıklama           Sigorta Şirketinin Adresi
 Kullanım           Alfa Nümerik
 Örnek              <kurulusAdres>Ankara_Caddesi_ABC_Plaza </kurulusAdres>

3.1.10.5 kurulus_ilce_adi
 kurulus_ilce_adi                                   Kuruluş İlçe Adı
 Kardinalite         Zorunlu(1)
 Açıklama            Sigorta Şirketinin bağlı bulunduğu ilçe adı
 Kullanım            Alfa Nümerik
 Örnek               <kurulus_ilce_adi>KADIKÖY</kurulus_ilce_adi>


3.1.10.6 kurulus_ilce_kodu
 kurulus_ilce_kodu                                 Kuruluş İlçe Kodu
 Kardinalite         Zorunlu(1)
 Açıklama            Sigorta Şirketinin bağlı bulunduğu ilçe kodu
 Kullanım            Nümerik
 Örnek               <kurulus_ilce_kodu>34744</kurulus_ilce_kodu>


3.1.10.7 kurulus_il_adi
 kurulus_il_adi                                      Kuruluş İl Adı
 Kardinalite         Zorunlu(1)
 Açıklama            Sigorta Şirketinin bağlı bulunduğu il adı
 Kullanım            Alfa Nümerik
 Örnek               <kurulus_il_adi>İSTANBUL</kurulus_il_adi>


e-Sigorta Poliçesi Teknik Kılavuzu                                           Eylül/2023
Versiyon : 1.1                                                                  10 / 19
3.1.10.8 kurulus_il_kodu
 kurulus_il_kodu                                    Kuruluş İl Kodu
 Kardinalite         Zorunlu(1)
 Açıklama            Sigorta Şirketinin bağlı bulunduğu il kodu
 Kullanım            Nümerik
 Örnek               <kurulus_il_kodu>034</kurulus_il_kodu>


3.1.10.9 kurulus_ulke_kodu
 kurulus_ulke_kodu                                 Kuruluş Ülke Kodu
 Kardinalite         Zorunlu(1)
 Açıklama            Sigorta Şirketinin bağlı bulunduğu Ülke kodu
 Kullanım            Alfa Nümerik
 Örnek               <kurulus_ulke_kodu>TR</kurulus_ulke_kodu>


3.1.11 sigortaIslemTipi
 sigortaIslemTipi                                Sigorta İşlem Tipi
 Kardinalite        Zorunlu (1)
                    1=Yeni Poliçe, 2=Tecditname (Yenileme) , 3=Zeyilname (Değişiklik) ,
 Açıklama
                    4=Yürürlüğü Alma, 5=İştira, 6=Vade Gelimi, 7=İptal, 8=Vefat, 9=Diğer
 Kullanım           Nümerik
 Örnek              <sigortaIslemTipi>1</sigortaIslemTipi>


3.1.12 sigortaBedeliLimitTipi
 sigortaBedeliLimitTipi                         Sigorta Bedeli Limit Tipi
 Kardinalite            Zorunlu  (1)
 Açıklama               1=Limitli, 0=Limitsiz
 Kullanım               Nümerik
 Örnek                  <sigortaBedeliLimitTipi>1</ sigortaBedeliLimitTipi >


3.1.13 sigortaBedeliDoviz
 sigortaBedeliDoviz                             Sigorta Bedeli (Dövizli)
 Kardinalite        Bağımlı (1)
 Açıklama           Bu alana Poliçe Para Birimi “TRY” dışında farklı bir para birimi girilmesi ve
                    Sigorta Bedeli Limit Tipi “Limitli” olması durumunda yabancı para birimi
                    yazılacaktır. Poliçe Para Birimi “TRY” dışında farklı bir para birimi girilmesi ve
                    Sigorta Bedeli Limit Tipi “Limitsiz” olması durumunda “0” girilmesi
                    beklenilmektedir.
 Kullanım              Nümerik
 Örnek                 <sigortaBedeliDoviz>10</sigortaBedeliDoviz>


e-Sigorta Poliçesi Teknik Kılavuzu                                                       Eylül/2023
Versiyon : 1.1                                                                               11 / 19
3.1.14 sigortaBedeli
 sigortaBedeli                                       Sigorta Bedeli (TRY)
 Kardinalite         Zorunlu (1)
 Açıklama            Bu alana Poliçe Para Birimi “TRY” olması durumunda Türk Lirası, dövizli olması
                     durumunda ve Sigorta Bedeli Limit Tipi “Limitli” olması durumunda T.C
                     Merkez Bankasınca belirlenen efektif alış kuruna göre hesaplanan Türk Lirası
                     karşılığı yazılacaktır. Sigorta Bedeli Limit Tipi “Limitsiz” olması durumunda “0”
                     girilmesi beklenilmektedir.

 Kullanım              Nümerik
 Örnek                 <sigortaBedeli>10</sigortaBedeli>


3.1.15 acenteBilgileri
 acenteBilgileri                                    Acente Bilgileri
 Kardinalite         Zorunlu (1)
                     Sigorta şirketlerince Acente, Broker, Banka şubesi vb. kurumlara ait bilgiler
 Açıklama
                     girilecektir.
 Kullanım            Alfa Nümerik
 Örnek               <acenteBilgileri> </acenteBilgileri>


3.1.15.1 acenteKodu
 acenteKodu                                         Acente Kodu
 Kardinalite        Zorunlu (1)
                    Sigorta şirketlerince Acente, Broker, Banka şubesi vb. kurumlara verilen tekil
 Açıklama           özel (partaj) numaradır. Şirket bazında tekildir (unique), noktalama işareti
                    içerebilir.
 Kullanım           Alfa Nümerik
 Örnek              <acenteKodu>A10001</acenteKodu>


3.1.15.2 acenteAdSoyadUnvan
 acenteAdSoyadUnvan                          Acente Ad Soyad Unvan
 Kardinalite          Zorunlu   (1)
                      Sigorta şirketlerinin anlaşmalı oldukları acentenin ad-soyad/unvan
 Açıklama
                      bilgisidir.
 Kullanım             Alfa Nümerik
 Örnek                <acenteAdUnvan>AAAA SİGORTA</acenteAdUnvan>
                      <acenteAdUnvan>Ad Soyad</acenteAdUnvan>


e-Sigorta Poliçesi Teknik Kılavuzu                                                        Eylül/2023
Versiyon : 1.1                                                                                12 / 19
3.1.15.3 acenteKimlikTipi
 acenteKimlikTipi                              Acente Kimlik Tipi
 Kardinalite        Zorunlu (1)
                    Acentenin Gerçek veya Tüzel olduğunun bilgisidir.
 Açıklama
                    1 – Gerçek; 2 - Tüzel
 Kullanım           Nümerik
 Örnek              <acenteKimlikTipi>2</acenteKimlikTipi>


3.1.15.4 acenteKimlikNo
 acenteKimlikNo                                Acente Kimlik Numarası
 Kardinalite        Zorunlu (1)
                    Acentenin TCKN, YKN / VKN bilgisidir.
 Açıklama           Acente Kimlik Tipi alanı 1 ise TCKN veya YKN (Yabancı Kimlik Numarası)
                    Acente Kimlik Tipi alanı 2 ise VKN gönderilmelidir.
 Kullanım           Nümerik
 Örnek              <acenteKimlikNo>1234567890</acenteKimlikNo>


3.1.16 sigortaEttirenBilgileri
 sigortaEttirenBilgileri                          Sigorta Ettiren Bilgileri
 Kardinalite             Zorunlu (1…n)
                         Poliçede yer alan sigorta ettirenlere ait işlem adımlarına ait liste şeklinde
 Açıklama                gönderim alanıdır.

                           Başlangıç ve bitiş adımlarının, başına “<sigortaEttirenBilgileri>”
 Kullanım                              ve sonuna“</sigortaEttirenBilgileri >” konularak işlem
                           tamamlanır.
 Örnek                     <sigortaEttirenBilgileri></sigortaEttirenBilgileri>


3.1.16.1 kimlikTipi
 kimlikTipi                                                  Kimlik Tipi
 Kardinalite                 Zorunlu (1)
                              Poliçede yer alan sigorta ettirene ait kimlik tipi bilgisidir.
                              1 - TC KİMLİK NO
 Açıklama                     2 - VERGİ KİMLİK NO
                              3 - PASAPORT NO
                              4 - YABANCI KİMLİK NO
 Kullanım                    Nümerik, AlfaNümerik
 Örnek                       <kimlikTipi >1</kimlikTipi>


e-Sigorta Poliçesi Teknik Kılavuzu                                                             Eylül/2023
Versiyon : 1.1                                                                                    13 / 19
3.1.16.2 kimlikNo
 kimlikNo                                                      Kimlik No
 Kardinalite                   Zorunlu (1)
                               Poliçede yer alan sigorta ettirene ait Türkiye Cumhuriyeti Kimlik
                               Numarası, Vergi Kimlik Numarası, Pasaport Numarası ve Yabancı Kimlik
 Açıklama                      Numarası bilgisidir.
                               Kimlik Tipi 1 ise TCKN; 2 ise VKN; 3 ise PASAPORTNO; 4 ise YKN bilgisi
                               gönderilmelidir.
 Kullanım                      Nümerik, AlfaNümerik
 Örnek                         <kimlikNo>12345678901</kimlikNo>


3.1.16.3 adSoyadUnvan
 adSoyadUnvan                                            Ad Soyad Unvan
 Kardinalite                 Zorunlu (1)
 Açıklama                    Poliçede yer alan sigorta ettirene ait ad-soyad / unvan bilgisidir.
 Kullanım                    Alfa Nümerik
 Örnek                       <adSoyadUnvan>XXXX MEDİKAL HİZM.</adSoyadUnvan >
                             <adSoyadUnvan>Ad Soyad</adSoyadUnvan >


3.1.16.4 uyruk
 uyruk                                                        Uyruk
 Kardinalite              Zorunlu (1)
                          Poliçede yer alan sigorta ettirene ait uyruk bilgisidir.
 Açıklama
                          1 – TC; 2 - YABANCI
 Kullanım                 Alfa Nümerik
 Örnek                    < uyruk>1</uyruk>


3.1.17 sigortaliBilgileri
 sigortaliBilgileri                                   Sigortalı Bilgileri
 Kardinalite          Zorunlu (1…n)
                      Poliçede yer alan sigortalılara ait işlem adımlarına ait liste şeklinde gönderim
 Açıklama
                      alanıdır.
                      Başlangıç ve bitiş adımlarının, başına “<sigortaliList>” ve sonuna
 Kullanım             “</sigortaliList>” konularak işlem tamamlanır
 Örnek                <sigortaliBilgileri>1</ sigortaliBilgileri>

3.1.17.1 kimlikTipi
 kimlikTipi                                            Kimlik Tipi
 Kardinalite        Zorunlu (1)
                     Poliçede yer alan sigortalılara ait kimlik tipi bilgisidir.
                     1 - TC KİMLİK NO
 Açıklama            2 - VERGİ KİMLİK NO
                     3 - PASAPORT NO
                     4 - YABANCI KİMLİK NO
 Kullanım           Nümerik
 Örnek              <kimlikTipi>1</kimlikTipi>


e-Sigorta Poliçesi Teknik Kılavuzu                                                          Eylül/2023
Versiyon : 1.1                                                                                     14 / 19
3.1.17.2 kimlikNo
 kimlikNo                                                   Kimlik No
 Kardinalite            Zorunlu (1)
                        Poliçede yer alan sigortalıya ait Türkiye Cumhuriyeti Kimlik Numarası, Vergi
                        Kimlik Numarası, Pasaport Numarası ve Yabancı Kimlik Numarası bilgisidir.
 Açıklama
                        Kimlik Tipi 1 ise TCKN; 2 ise VKN; 3 ise PASAPORTNO; 4 ise YKN bilgisi
                        gönderilmelidir.
 Kullanım               Nümerik, AlfaNümerik
 Örnek                  <kimlikNo>12345678901</kimlikNo>


3.1.17.3 adSoyadUnvan
 adSoyadUnvan                                     Ad Soyad Unvan
 Kardinalite       Zorunlu (1)
 Açıklama          Poliçede yer alan sigortalılara ait ad-soyad / unvan bilgisidir.
 Kullanım          Alfa Nümerik
 Örnek             <adSoyadUnvan>XXXX MEDİKAL HİZM.</ adSoyadUnvan>
                   <adSoyadUnvan>Ad Soyad</ adSoyadUnvan>


3.1.17.4 uyruk
 uyruk                                                        Uyruk
 Kardinalite            Zorunlu (1)
                        Poliçede yer sigortalılara tarafa ait uyruk bilgisidir.
 Açıklama
                        1 – TC; 2 - YABANCI
 Kullanım               Alfa Nümerik
 Örnek                  <uyruk>1</uyruk>


3.1.18 riskBilgileri
 riskBilgileri                                          Risk Bilgileri
 Kardinalite         Zorunlu (1…n)
                     Poliçede yer alan riske ait bilgilerin liste şeklinde gönderim alanıdır.
 Açıklama
 Kullanım               Başlangıç ve bitiş adımlarının, başına “<riskBilgileri>”          ve sonuna
                        “</riskBilgileri>” konularak işlem tamamlanır
 Örnek                  <riskBilgileri></riskBilgileri>


3.1.18.1 riskKodu
 riskKodu                                                   Risk Kodu
 Kardinalite            Zorunlu (1)
                        Poliçede yer alan riske ait kod bilgisidir.
 Açıklama
                        1 – UAVT; 2 – Plaka; 3 – IMO; 4- Diğer
 Kullanım               AlfaNumeric
 Örnek                  <riskKodu>1</riskKodu>


e-Sigorta Poliçesi Teknik Kılavuzu                                                         Eylül/2023
Versiyon : 1.1                                                                                  15 / 19
3.1.18.2 aciklama
 aciklama                                                Açıklama
 Kardinalite           Zorunlu (1)
                       Bu alana Risk Kodu alanında seçilen riske karşılık kod bilgisine karşılık gelen
 Açıklama
                       Sigorta poliçe konu açıklama bilgisi girilecektir.
 Kullanım              Alfa Nümerik
 Örnek                 <aciklama>…….</aciklama>


3.1.19 bransListesi
 bransListesi                                        Branş Listesi
 Kardinalite        Zorunlu (1...n)
                    Poliçede yer alan branş kodlarına ait 3.1.28.1 - 3.1.28.11 adımlarına ait
                    liste şeklinde gönderim alanıdır.
 Açıklama
                    Başlangıç ve bitiş adımlarının, başına “<branstListesi>” ve sonuna
                    “</branstListesi>” konularak işlem tamamlanır.
 Kullanım           Alfa Nümerik
 Örnek              <branstListesi>…….</branstListesi>


3.1.19.1 hazineBransKodu
 hazineBransKodu                                  Hazine Branş Kodu
 Kardinalite        Zorunlu (1)
                    Sigortacılık ve Özel Emeklilik Düzenleme ve Denetleme Kurumu (SEDDK)
                    tarafından belirlenen alt branş kodlarının tutulduğu alandır. İlgili poliçe
                    sigorta şirketi tarafında hangi branş kodları üzerinden muhasebeleştiriliyor ise
 Açıklama
                    o branş kodlarının liste halinde gönderilmesi beklenmektedir.
                    Örnek ; 717 – Kara Araçları Kasko Sigortası , Kasko , 715 – Karayolları Motorlu
                    Araçlar Zorunlu Mali Sorumluluk Sigortası (Trafik Sigortası) vb.
 Kullanım              Alfa Nümerik
 Örnek                 <hazineBransKodu>717</hazineBransKodu>


3.1.19.2 netPrimDoviz
 netPrimDoviz                                     Net Prim (Dövizli)
 Kardinalite       Bağımlı (1)
                   Herhangi bir riske ilişkin olarak, sigortacının vermiş olduğu teminata karşılık
                   Sigorta Ettiren'in ödemekle yükümlü olduğu tutarın döviz cinsinden branş
 Açıklama
                   prim toplamını içeren alandır. Poliçeye ait para biriminin Türk Lirası dışında
                   bir değer olması durumunda bu alanın dolu olması beklenmektedir.
 Kullanım          Nümerik
 Örnek             <netPrimDoviz>10</netPrimDoviz >


e-Sigorta Poliçesi Teknik Kılavuzu                                                        Eylül/2023
Versiyon : 1.1                                                                                16 / 19
3.1.19.3 netPrim
 netPrim                                             Net Prim (TRY)
 Kardinalite           Zorunlu (1)
                       Herhangi bir riske ilişkin olarak, sigortacının vermiş olduğu branşa karşılık
 Açıklama              Sigorta Ettiren'in ödemekle yükümlü olduğu tutarın Türk Lirası para cinsinden
                       branş prim toplamını içeren alandır.
 Kullanım              Nümerik
 Örnek                 <netPrim>10</netPrim>


3.1.19.4 bsmvTutariDoviz
 bsmvTutariDoviz                 Banka ve Sigorta Muameleleri Vergisi (Dövizli)
 Kardinalite       Seçimli(0..1)
                   Sigorta poliçesindeki risk için alınan Banka ve Sigorta Muameleleri Vergisinin
 Açıklama          döviz cinsinden tutarının tutulduğu alandır. Poliçe üzerinde kesinti olması
                   durumunda gönderilecektir.
 Kullanım          Nümerik
 Örnek             <bsmvTutariDoviz>1</bsmvTutariDoviz>


3.1.19.5 bsmvTutari
 bsmvTutari                         Banka ve Sigorta Muameleleri Vergisi (TRY)
 Kardinalite        Seçimli(0..1)
                    Sigorta poliçesindeki risk için alınan Banka ve Sigorta Muameleleri Vergisinin
 Açıklama           TL cinsinden tutarının tutulduğu alandır. Poliçe üzerinde kesinti olması
                    durumunda gönderilecektir.
 Kullanım           Nümerik
 Örnek              <bsmvTutari>1</bsmvTutari>


3.1.19.6 ghTutariDoviz
 ghTutariDoviz                             Güvence Hesabı Payı (Dövizli)
 Kardinalite        Seçimli(0..1)
                    Poliçe priminin Güvence Hesabı Payına ait tutar bilgisini döviz para cinsinden
 Açıklama
                    içeren alandır. Poliçe üzerinde kesinti olması durumunda gönderilecektir.
 Kullanım           Nümerik
 Örnek              <ghTutariDoviz>1</ghTutariDoviz>


3.1.19.7 ghTutari
 ghTutari                                      Güvence Hesabı Payı (TRY)
 Kardinalite           Seçimli(0..1)
                       Poliçe priminin Güvence Hesabı Payına ait tutar bilgisini TL para cinsinden
 Açıklama
                       tutulduğu alandır. Poliçe üzerinde kesinti olması durumunda gönderilecektir.
 Kullanım              Nümerik
 Örnek                 <ghTutari>1</ghTutari>


e-Sigorta Poliçesi Teknik Kılavuzu                                                      Eylül/2023
Versiyon : 1.1                                                                              17 / 19
3.1.19.8 thgfTutari
 thgfTutari                              Trafik Geliştirme Hizmet Fonu (TRY)
 Kardinalite        Seçimli(0..1)
                    Poliçe primine dair trafik hizmet geliştirme fon tutarının poliçenin para birimi
                    cinsinden değeridir. Trafik Hizmetleri Geliştirme Fonu, 19.07.1998 tarih ve
                    23407 sayılı Resmi Gazetede yayımlanan Trafik Hizmetleri Geliştirme Fonu
 Açıklama
                    Yönetmeliği ile oluşturulmuştur. 2918 sayılı Karayolları Trafik Kanununun
                    değişik 91inci maddesine göre tahsil edilen % 5 Mali Sorumluluk Sigortası payı
                    bu fona aktarılır. Poliçe üzerinde kesinti olması durumunda gönderilecektir.
 Kullanım           Nümerik
 Örnek              <thgfTutari>1</thgfTutari>


3.1.19.9 thgfTutariDoviz
 thgfTutariDoviz                       Trafik Geliştirme Hizmet Fonu (Dövizli)
 Kardinalite        Seçimli(0..1)
                    Poliçe primine dair trafik hizmet geliştirme fon tutarının poliçenin para birimi
                    cinsinden değeridir. Trafik Hizmetleri Geliştirme Fonu, 19.07.1998 tarih ve
                    23407 sayılı Resmi Gazetede yayımlanan Trafik Hizmetleri Geliştirme Fonu
 Açıklama
                    Yönetmeliği ile oluşturulmuştur. 2918 sayılı Karayolları Trafik Kanununun
                    değişik 91inci maddesine göre tahsil edilen % 5 Mali Sorumluluk Sigortası payı
                    bu fona aktarılır. Poliçe üzerinde kesinti olması durumunda gönderilecektir.
 Kullanım           Nümerik
 Örnek              <thgfTutariDoviz>1</thgfTutariDoviz>


3.1.19.10 ysvTutariDoviz
 ysvTutariDoviz                             Yangın Sigorta Vergisi (Dövizli)
 Kardinalite        Seçimli(0..1)
                    Poliçenin teminatı kapsamında T.C. sınırları dahilinde yerleşik rizikolar için
                    yangın primi üzerinden belediyelere ödenen ücretin döviz cinsinden
 Açıklama
                    tutulduğu alandır. Para birimi TL dışında olan para birimlerinde bu alan dolu
                    olabilir. Poliçe üzerinde kesinti olması durumunda gönderilecektir.
 Kullanım           Nümerik
 Örnek              <ysvTutariDoviz>1</ysvTutariDoviz>
 Kardinalite        Seçimli(0..1)


3.1.19.11 ysvTutari
 ysvTutari                                  Yangın Sigorta Vergisi (TRY)
 Kardinalite        Seçimli(0..1)
                    Poliçenin teminatı kapsamında T.C. sınırları dahilinde yerleşik rizikolar için
 Açıklama           yangın primi üzerinden belediyelere ödenen ücretin TL cinsinden tutulduğu
                    alandır. Poliçe üzerinde kesinti olması durumunda gönderilecektir.
 Kullanım           Nümerik
 Örnek              <ysvTutari>1</ysvTutari>


e-Sigorta Poliçesi Teknik Kılavuzu                                                      Eylül/2023
Versiyon : 1.1                                                                              18 / 19
4. e-Sigorta Poliçesi Standardı

e-Sigorta Poliçesi uygulamasında kullanılan elektronik belge formatı, üzerinde mali mühür taşımaya,
belge üzerinde doğrulamaya, görüntülemeye, istenen işlenebilir veri formatını taşımaya ve kâğıt baskı
almaya imkân veren genel tanınırlığa sahip bir format olmalıdır. Sigorta poliçesi formatı olarak XSD de
belirtilen format kullanılmalıdır.
Format olarak izinle PDF kullanılıyorsa PADES standardı kullanılarak mali mühür/ NES ile imzalanmalıdır.
PDF kullanılması durumunda PDF ekine sigorta poliçesinin verilerini gösterir sigorta poliçesi XML’i
(attach yöntemi ile) eklenmelidir. Ek olarak konulacak sigorta poliçesi verisi yayınlanan şema ve
şematron kurallarına uygun olmalıdır. PDF ekine eklenen dosyanın ayrıca imzalanması zorunlu değildir.
e-Sigorta poliçesinin alıcıya elektronik ortamda iletilmesi durumunda ileti mesajında elektronik
belgenin görüntülenmesinin, imza/mühür doğrulamasının ve gerektiğinde kağıt çıktı alınmasının nasıl
yapılacağına dair bilgi verilmelidir.
e-Sigorta poliçesinin alıcıya kağıt ortamda iletilmesi durumunda, alıcıya verilen kağıt çıktı üzerinde
okunacak format ve standartta, söz konusu poliçenin elektronik ortamda da hangi platformdan
indirilebileceği ve e-Sigorta Poliçesinin hangi tarihten itibaren Gelir İdaresi Başkanlığı Sistemleri
üzerinden sorgulanıp doğrulanabileceği hakkında bilgiye de yer verilmelidir.


5 Elektronik Sigorta Poliçesi Raporlarının Hazırlanması

e-Sigorta Poliçesi uygulamasına dahil olan mükelleflerce, e-Sigorta Poliçesi Uygulaması kapsamında
hazırlanan Elektronik Arşiv Raporlarının, bu kılavuzda yer alan açıklamalar ile bu kılavuzdaki bilgilere ve
kılavuz ekindeki şemada belirtilen standartlara uygun olarak XADES-A standardı kullanılarak mali mühür
ile zaman damgalı olarak imzalanması ve Başkanlıkça talep edilene kadar muhafaza edilmesi
gerekmektedir


6 Elektronik Sigorta Poliçesi Raporlarının Başkanlık Sistemine Aktarımı

e-Sigorta Poliçesi izni alan mükellefler, elektronik ortamda oluşturdukları poliçelere ilişkin, bu kılavuzda
açıklanan veri formatı ve standardına uygun olarak hazırlayacakları ve zaman damgalı olarak
imzalayacakları “e-Arşiv Raporu” dosyalarını Başkanlık sistemine yüklemeyeceklerdir.
Ancak Başkanlık, ebelge.gib.gov.tr adresinden duyurarak, e-Sigorta Poliçelerine ilişkin e-Arşiv
Raporlarının, Başkanlığın uzaktan erişimine açılmasını ya da e-Arşiv Uygulaması üzerinden
gönderilmesini talep edebilir.


e-Sigorta Poliçesi Teknik Kılavuzu                                                    Eylül/2023
Versiyon : 1.1                                                                            19 / 19
