---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/e-Sigorta_Policesi_Teknik_Kilavuzu_V1.0.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 18
sha256: 4a451af977c0764c20fa36480ba462509fc2985ab1f055f5ef079d14aadf99c8
boyut_bayt: 711674
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-SİGORTA POLİÇESİ
 TEKNİK KILAVUZU


               Mayıs 2022
                ANKARA
          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
                   Yayım
    Versiyon                     Eklenen/Silinen/Değişen Bölüm                 Açıklama
                    Tarihi
       1.0       16.05.2022                   --                 Kılavuzun ilk yayım tarihi


e-Sigorta Poliçesi Teknik Kılavuzu                                                  Mayıs/2022
Versiyon : 1.0                                                                          2 / 18
İçindekiler
1.Giriş ...................................................................................................................................................................... 5
2. e-Sigorta Poliçesi Raporu Veri Formatı ............................................................................................................... 5
   2.1.XSD Gösterimi ............................................................................................................................................... 6
3. Elektronik Sigorta Poliçesi ................................................................................................................................... 6
   3.1. e-Sigorta Poliçesi Elemanları-Detay ............................................................................................................. 6
      3.1.1 kurulusKodu ........................................................................................................................................... 6
      3.1.2 kurulusVKN............................................................................................................................................. 6
      3.1.3 kurulusUnvan ......................................................................................................................................... 6
      3.1.4 kurulusAdres .......................................................................................................................................... 6
      3.1.5 kurulus_ilce_adi ..................................................................................................................................... 7
      3.1.6 kurulus_ilce_kodu .................................................................................................................................. 7
      3.1.7 kurulus_il_adi ......................................................................................................................................... 7
      3.1.8 kurulus_il_kodu...................................................................................................................................... 7
      3.1.9 kurulus_ulke_kodu................................................................................................................................. 7
      3.1.10 policeNumarasi .................................................................................................................................... 7
      3.1.11 yenilemeNo .......................................................................................................................................... 8
      3.1.12 zeyilNo.................................................................................................................................................. 8
      3.1.13 policeBitisTarihi .................................................................................................................................... 8
      3.1.14 policeBaslamaTarihi ............................................................................................................................. 8
      3.1.15 grupPoliceNo........................................................................................................................................ 8
      3.1.16 policeTanzimTarihi ............................................................................................................................... 9
      3.1.17 policeParaBirimi ................................................................................................................................... 9
      3.1.18 sigortaBedeliLimitTipi .......................................................................................................................... 9
      3.1.19 sigortaBedeliDvz .................................................................................................................................. 9
      3.1.20 sigortaBedeli ........................................................................................................................................ 9
      3.1.21 acenteNumarası ................................................................................................................................. 10
      3.1.22 acenteAdUnvan.................................................................................................................................. 10
      3.1.23 acenteKimlikTipi ................................................................................................................................. 10
      3.1.24 acenteKimlikNo .................................................................................................................................. 10
      3.1.25 sigortaEttirenList ................................................................................................................................ 10
      3.1.25.1 sigortaEttirenKimlikTipi ................................................................................................................... 11
      3.1.25.2 sigortaEttirenKimlikNo .................................................................................................................... 11
      3.1.25.3 sigortaEttirenAdUnvan ................................................................................................................... 11
      3.1.25.4 sigortaEttirenSoyad......................................................................................................................... 11
      3.1.25.5 sigortaEttirenUyruk ......................................................................................................................... 12
      3.1.26 sigortaliList ......................................................................................................................................... 12
      3.1.26.1 sigortaliKimlikTipi ............................................................................................................................ 12
      3.1.26.2 sigortaliKimlikNo ............................................................................................................................. 12
      3.1.26.3 sigortaliAdUnvan............................................................................................................................. 13
      3.1.26.4 sigortaliSoyad .................................................................................................................................. 13
      3.1.26.5 sigortaliUyruk .................................................................................................................................. 13
      3.1.27 riskList ................................................................................................................................................ 13
      3.1.27.1 riskKodu .......................................................................................................................................... 13
      3.1.27.2 riskAciklama .................................................................................................................................... 14
      3.1.28 bransList ............................................................................................................................................. 14
      3.1.28.1 hazineBransKodu ............................................................................................................................ 14
      3.1.28.2 netPrimDvz...................................................................................................................................... 14
      3.1.28.3 netPrim ........................................................................................................................................... 15
      3.1.28.4 bsmvTutariDvz ................................................................................................................................ 15
      3.1.28.5 bsmvTutari ...................................................................................................................................... 15
      3.1.28.6 ghTutariDvz ..................................................................................................................................... 15
      3.1.28.7 ghTutari ........................................................................................................................................... 15
      3.1.28.8 thgfTutari ........................................................................................................................................ 16
e-Sigorta Poliçesi Teknik Kılavuzu                                                                                                           Mayıs/2022
Versiyon : 1.0                                                                                                                                     3 / 18
     3.1.28.9 thgfTutariDvz .................................................................................................................................. 16
     3.1.28.10 ysvTutariDvz .................................................................................................................................. 16
     3.1.28.11 ysvTutari........................................................................................................................................ 16
     3.1.29 sigortaIslemTipi .................................................................................................................................. 17
     3.1.30 belgeNumarasi ................................................................................................................................... 17
     3.1.31 maliMuhur ......................................................................................................................................... 17
     3.1.32 UUID ................................................................................................................................................... 17
4. e-Sigorta Poliçesi Standardı .............................................................................................................................. 18
5 Elektronik Sigorta Poliçesi Raporlarının Hazırlanması ....................................................................................... 18
6 Elektronik Sigorta Poliçesi Raporlarının Başkanlık Sistemine Aktarımı .............................................................. 18


e-Sigorta Poliçesi Teknik Kılavuzu                                                                                                   Mayıs/2022
Versiyon : 1.0                                                                                                                             4 / 18
1.Giriş

509 sıra numaralı Vergi Usul Kanunu Genel Tebliği ile getirilen Elektronik Sigorta Poliçesi (e-Sigorta
Poliçesi) Uygulaması kapsamında sigorta, emeklilik ve reasürans şirketleri ile sigorta ve emeklilik
aracılarının kağıt ortamda düzenlediği sigorta poliçelerinin elektronik ortamda düzenlemesi ve oluşan
elektronik belgelerin mali mühür ile raporlarının ise mali mühür ve zaman damgalı olarak
onaylanması ve oluşturulan raporların Başkanlık sistemine aktarılması süreçleri bu kılavuzda
açıklanmıştır.
Bu kılavuz, e-Poliçe Uygulamasına ilişkin yazılım geliştireceklerin teknik konularda ihtiyaç
duyabilecekleri bilgileri vermek amacıyla hazırlanmıştır.
Kılavuzda yer alan açıklamaların anlaşılabilmesi için XML (eXtensible Markup Language-Genişletilebilir
İşaretleme Dili) ve adı geçen diğer kavramlar hakkında temel düzeyde bilgi sahibi olunması
gerekmektedir.
Kılavuzda verilen örnekler, şema yapısında yer alan elemanların kullanım şeklini gösterme amacıyla
hazırlanmış olup, mükelleflerin hazırlayacağı raporlarda elemanların kullanımı bakımından bağlayıcı
değildir.


2. e-Sigorta Poliçesi Raporu Veri Formatı

Bu kılavuz, e-sigorta poliçesi uygulaması kapsamında hazırlanan belgelerde yer alan elemanlara ait
XSD, tanımlama, kullanım şekilleri, kardinaliteler hakkında bilgi vermek ve örnek kullanım şekillerini
göstermek amacı ile hazırlanmıştır.
Kılavuz içerisinde Sigorta belgesine ilişkin her bir eleman açıklanırken aşağıdaki tablo yapısı
kullanılmıştır.


      [Eleman: UBL adı]                                [Eleman: Türkçe karşılığı]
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
e-Sigorta Poliçesi Teknik Kılavuzu                                                     Mayıs/2022
Versiyon : 1.0                                                                            5 / 18
      Kullanım                Elemanın nasıl kullanılacağı, diğer elemanlar arasındaki ilişkiler,
                              elemanın veri tipi, elemandaki kısıtlar detaylı olarak bu bölümde
                              açıklanır. Karmaşık elemanların gösterdiği ortak
                              sınıflar ayrıca “Bknz.” ile referans verilmektedir.
      Örnek                   Eleman için bir veya daha çok XML örneği bu bölümde
                              sunulmaktadır.


2.1.XSD Gösterimi

e-Sigorta Poliçesine ait XSD şemasının ana elemanlarının gösterimi aşağıdaki gibidir.


3. Elektronik Sigorta Poliçesi

3.1. e-Sigorta Poliçesi Elemanları-Detay

3.1.1 kurulusKodu
kurulusKodu                                       Kuruluş Kodu
Kardinalite       Zorunlu(1)
                  Türkiye Sigorta ve Reasürans Şirketleri Birliği (TSB) tarafından tanımlanan
Açıklama          Sigorta Şirketinin kuruluş kodu
Kullanım          Alfa Nümerik
Örnek             <kurulusKodu>041</kurulusKodu>


3.1.2 kurulusVKN
kurulusVKN                                             Kuruluş VKN
Kardinalite           Zorunlu(1)
Açıklama              Sigorta Şirketinin Vergi Kimlik Numarası Bilgisi
Kullanım              Alfa Nümerik
Örnek                 <kurulusVKN>1234567890</kurulusVKN>


3.1.3 kurulusUnvan
kurulusUnvan                                 Kuruluş Unvan
Kardinalite       Zorunlu(1)
Açıklama          Sigorta Şirketinin Unvanı
Kullanım          Alfa Nümerik
Örnek             <kurulusUnvan>XXXSigortaA.Ş.</kurulusUnvan>


3.1.4 kurulusAdres
kurulusAdres                                  Kuruluş Adres
Kardinalite        Zorunlu(1)
Açıklama           Sigorta Şirketinin Adresi
Kullanım           Alfa Nümerik
Örnek              <kurulusAdres>Ankara_Caddesi_ABC_Plaza </kurulusAdres>
e-Sigorta Poliçesi Teknik Kılavuzu                                                    Mayıs/2022
Versiyon : 1.0                                                                            6 / 18
3.1.5 kurulus_ilce_adi
kurulus_ilce_adi                                   Kuruluş ilçe Adı
Kardinalite         Zorunlu(1)
Açıklama            Sigorta Şirketinin bağlı bulunduğu ilçe adı
Kullanım            Alfa Nümerik
Örnek               <kurulus_ilce_adi>KADIKÖY</kurulus_ilce_adi>


3.1.6 kurulus_ilce_kodu
kurulus_ilce_kodu                                 Kuruluş ilçe Kodu
Kardinalite         Zorunlu(1)
Açıklama            Sigorta Şirketinin bağlı bulunduğu ilçe kodu
Kullanım            Nümerik
Örnek               <kurulus_ilce_kodu>34744</kurulus_ilce_kodu>


3.1.7 kurulus_il_adi
kurulus_il_adi                                       Kuruluş il Adı
Kardinalite          Zorunlu(1)
Açıklama             Sigorta Şirketinin bağlı bulunduğu il adı
Kullanım             Alfa Nümerik
Örnek                <kurulus_il_adi>İSTANBUL</kurulus_il_adi>


3.1.8 kurulus_il_kodu
kurulus_il_kodu                                    Kuruluş il Kodu
Kardinalite         Zorunlu(1)
Açıklama            Sigorta Şirketinin bağlı bulunduğu il kodu
Kullanım            Nümerik
Örnek               <kurulus_il_kodu>034</kurulus_il_kodu>


3.1.9 kurulus_ulke_kodu
kurulus_ulke_kodu                                 Kuruluş Ülke Kodu
Kardinalite         Zorunlu(1)
Açıklama            Sigorta Şirketinin bağlı bulunduğu Ülke kodu
Kullanım            Alfa Nümerik
Örnek               <kurulus_ulke_kodu>TR</kurulus_ulke_kodu>


3.1.10 policeNumarasi
policeNumarasi                                    Poliçe Numarası
Kardinalite       Zorunlu(1)
Açıklama          Sigorta şirketi tarafından poliçeyi niteleyen numaradır.
Kullanım          Alfa nümerik
Örnek             <PoliceNumarasi>A100001</ PoliceNumarasi>


e-Sigorta Poliçesi Teknik Kılavuzu                                           Mayıs/2022
Versiyon : 1.0                                                                  7 / 18
3.1.11 yenilemeNo
yenilemeNo                                        Yenileme Numarası
Kardinalite       Zorunlu (1)
                  Sigorta şirketi tarafında, “Poliçe Numarası” ile beraber kullanılarak poliçeyi
Açıklama          niteleyen alandır.
Kullanım          Alfa Nümerik
Örnek             <yenilemeNo>0</yenilemeNo>


3.1.12 zeyilNo
zeyilNo                                             Zeyil Numarası
Kardinalite           Zorunlu (1)
                      Poliçenin yürürlüğü sırasında meydana gelebilecek her türlü değişiklikleri
                      belirten, poliçenin ayrılmaz bir parçası olarak düşünülen ek sözleşmeyi
Açıklama              niteleyen numaradır.
Kullanım              Alfa Nümerik
Örnek                 <zeyilNo>1</zeyilNo>


3.1.13 policeBitisTarihi
policeBitisTarihi                                  Poliçe Bitiş Tarihi
Kardinalite         Zorunlu (1)
                    Sigorta teminatının sona erdiği tarihi belirten alandır. Genellikle poliçeler 1
Açıklama            yıl (365 gün) sürelidir. Bazı ürünlerde bu süre 1 yıldan kısa olabileceği gibi,
                    bazı ürünlerde de uzun süreli olabilir.
Kullanım            Yıl-Ay-Gün (YYYY-AA-GG)
Örnek               <policeBitisTarihi>2021-12-31</policeBitisTarihi>


3.1.14 policeBaslamaTarihi
policeBaslamaTarihi                         Poliçe Başlama Tarihi
Kardinalite         Zorunlu (1)
                    Poliçenin üzerinde yer alan sigorta teminatının yürürlüğe girdiği tarihi
Açıklama
                    belirten alandır.
Kullanım            Yıl-Ay-Gün (YYYY-AA-GG)
Örnek               <policeBaslamaTarihi>2021-01-01</policeBaslamaTarihi>


3.1.15 grupPoliceNo
grupPoliceNo                                 Grup Poliçe numarası
Kardinalite       Seçimli (0...1)
                  Aynı sigorta ettiren tarafından, birden fazla kişi için aynı riskleri teminat
                  altına alan poliçe grup poliçesi olup bu poliçenin numarası grup poliçe
                  numarasıdır. Sigorta şirketinin kendi bünyesinde verdiği grup poliçe
Açıklama          numarasının tutulduğu alandır.
Kullanım          Alfa Nümerik
                  <grupPoliceNo>100001</grupPoliceNo> veya <grupPoliceNo>A100001</
Örnek             grupPoliceNo>


e-Sigorta Poliçesi Teknik Kılavuzu                                                       Mayıs/2022
Versiyon : 1.0                                                                               8 / 18
3.1.16 policeTanzimTarihi
policeTanzimTarihi                           Poliçe Tanzim Tarihi
Kardinalite        Zorunlu (1)
                   Poliçenin düzenlendiği (sözleşmenin imzalandığı, muhasebeleştiği) tarihi
Açıklama
                   belirten alandır.
Kullanım           Yıl-Ay-Gün (YYYY-AA-GG)
Örnek              <policeTanzimTarihi>2021-01-01</policeTanzimTarihi>


3.1.17 policeParaBirimi
policeParaBirimi                                Poliçe Para Birimi
Kardinalite        Zorunlu (1)
                   Poliçede yer alan teminatlara ait prim, vergi, muafiyet gibi tutarsal
                   kalemlerin hangi para biriminden düzenlendiği bilgisinin tutulduğu alandır.
Açıklama
                   İşlem hangi döviz tipi üzerinden yapılıyorsa, o döviz tipinin (ISO STANDARTI
                   ÖR: TRY, USD, EUR ) ISO standartlarına uygun kodu ile bildirim yapılacaktır.
Kullanım           Alfa Nümerik
Örnek              <policeParaBirimi>TRY</policeParaBirimi >


3.1.18 sigortaBedeliLimitTipi
sigortaBedeliLimitTipi                         Sigorta Bedeli Limit Tipi
Kardinalite            Zorunlu  (1)
Açıklama               1=Limitli, 0=Limitsiz
Kullanım               Nümerik
Örnek                  <sigortaBedeliLimitTipi>1</ sigortaBedeliLimitTipi >


3.1.19 sigortaBedeliDvz
sigortaBedeliDvz                               Sigorta Bedeli (Dövizli)
Kardinalite        Bağımlı (1)
Açıklama           Bu alana Poliçe Para Birimi “TRY” dışında farklı bir para birimi girilmesi ve
                   Sigorta Bedeli Limit Tipi “Limitli” olması durumunda yabancı para birimi
                   yazılacaktır. Poliçe Para Birimi “TRY” dışında farklı bir para birimi girilmesi ve
                   Sigorta Bedeli Limit Tipi “Limitsiz” olması durumunda “0” girilmesi
                   beklenilmektedir.
Kullanım              Nümerik
Örnek                 <sigortaBedeliDvz>10</sigortaBedeliDvz>


3.1.20 sigortaBedeli
sigortaBedeli                                    Sigorta Bedeli (TRY)
Kardinalite        Zorunlu (1)
Açıklama           Bu alana Poliçe Para Birimi “TRY” olması durumunda Türk Lirası, dövizli
                   olması durumunda ve Sigorta Bedeli Limit Tipi “Limitli” olması durumunda
                   T.C Merkez Bankasınca belirlenen efektif alış kuruna göre hesaplanan Türk
                   Lirası karşılığı yazılacaktır. Sigorta Bedeli Limit Tipi “Limitsiz” olması
                   durumunda “0” girilmesi beklenilmektedir.


e-Sigorta Poliçesi Teknik Kılavuzu                                                        Mayıs/2022
Versiyon : 1.0                                                                                9 / 18
Kullanım             Nümerik
Örnek                <sigortaBedeli>10</sigortaBedeli>


3.1.21 acenteNumarası
acenteNumarası                                 Acente Numarası
Kardinalite      Zorunlu (1)
                 Sigorta şirketlerince Acente, Broker, Banka şubesi vb. kurumlara verilen tekil
Açıklama         özel (partaj) numaradır. Şirket bazında tekildir (unique), noktalama işareti
                 içerebilir.
Kullanım         Alfa Nümerik
Örnek            <acenteNumarası>A10001</acenteNumarası>


3.1.22 acenteAdUnvan
acenteAdUnvan                                   Acente Ad Unvan
Kardinalite       Zorunlu (1)
Açıklama          Sigorta şirketlerinin anlaşmalı oldukları acentenin ad-soyad/unvan bilgisidir.
Kullanım          Alfa Nümerik
Örnek             <acenteAdUnvan>AAAA SİGORTA</acenteAdUnvan>
                  <acenteAdUnvan>Ad Soyad</acenteAdUnvan>


3.1.23 acenteKimlikTipi
acenteKimlikTipi                              Acente Kimlik Tipi
Kardinalite        Zorunlu (1)
                   Acentenin Gerçek veya Tüzel olduğunun bilgisidir.
Açıklama
                   1 – Gerçek; 2 - Tüzel
Kullanım           Nümerik
Örnek              <acenteKimlikTipi>2</acenteKimlikTipi>


3.1.24 acenteKimlikNo
acenteKimlikNo                                Acente Kimlik Numarası
Kardinalite        Zorunlu (1)
                   Acentenin TCKN, YKN / VKN bilgisidir.
Açıklama           Acente Kimlik Tipi alanı 1 ise TCKN veya YKN (Yabancı Kimlik Numarası)
                   Acente Kimlik Tipi alanı 2 ise VKN gönderilmelidir.
Kullanım           Nümerik
Örnek              <acentekimlikNo>1234567890</acentekimlikNo>


3.1.25 sigortaEttirenList
sigortaliList                                   Sigorta Ettiren Liste
Kardinalite         Zorunlu (1…n)
                     Poliçede yer alan sigorta ettirenlere ait işlem adımlarına ait liste şeklinde
Açıklama             gönderim alanıdır.


e-Sigorta Poliçesi Teknik Kılavuzu                                                      Mayıs/2022
Versiyon : 1.0                                                                              10 / 18
                      Başlangıç ve bitiş adımlarının, başına “<sigortaEttirenList>” ve
Kullanım              sonuna“</sigortaEttirenList >” konularak işlem tamamlanır.
Örnek                 <sigortaEttirenList></sigortaEttirenList>


3.1.25.1 sigortaEttirenKimlikTipi
sigortaEttirenKimlikTipi                        Sigorta Ettiren Kimlik Tipi
Kardinalite              Zorunlu (1)
                          Poliçede yer alan sigorta ettirene ait kimlik tipi bilgisidir.
                          1 - TC KİMLİK NO
Açıklama                  2 - VERGİ KİMLİK NO
                          3 - PASAPORT NO
                          4 - YABANCI KİMLİK NO
Kullanım                 Nümerik, AlfaNümerik
Örnek                    <sigortaEttirenKimlikTipi >1</sigortaEttirenKimlikTipi>


3.1.25.2 sigortaEttirenKimlikNo
sigortaEttirenKimlikNo                           Sigorta Ettiren Kimlik No
Kardinalite              Zorunlu (1)
                         Poliçede yer alan sigorta ettirene ait Türkiye Cumhuriyeti Kimlik
                         Numarası, Vergi Kimlik Numarası, Pasaport Numarası ve Yabancı Kimlik
Açıklama                 Numarası bilgisidir.
                         Kimlik Tipi 1 ise TCKN; 2 ise VKN; 3 ise PASAPORTNO; 4 ise YKN bilgisi
                         gönderilmelidir.
Kullanım                 Nümerik, AlfaNümerik
Örnek                    <sigortaEttirenKimlikNo>12345678901</sigortaEttirenKimlikNo>


3.1.25.3 sigortaEttirenAdUnvan
sigortaEttirenAdUnvan                          Sigorta Ettiren Ad Unvan
Kardinalite             Zorunlu (1)
Açıklama                Poliçede yer alan sigorta ettirene ait ad-soyad / unvan bilgisidir.
Kullanım                Alfa Nümerik
Örnek                   <sigortaEttirenAdUnvan>XXXX MEDİKAL HİZM.</sigortaEttirenAdUnvan >
                        <sigortaEttirenAdUnvan>Ad Soyad</sigortaEttirenAdUnvan >


3.1.25.4 sigortaEttirenSoyad
sigortaEttirenSoyad                               Sigorta Ettiren Soyad
Kardinalite             Zorunlu (1)
Açıklama                Poliçede yer alan sigorta ettirene ait soyad bilgisidir.
Kullanım                Alfa Nümerik
Örnek                   <sigortaEttirenSoyad>ANONİM ŞİR.</sigortaEttirenSoyad>


e-Sigorta Poliçesi Teknik Kılavuzu                                                         Mayıs/2022
Versiyon : 1.0                                                                                11 / 18
3.1.25.5 sigortaEttirenUyruk
sigortaEttirenUyruk                              Sigorta Ettiren Uyruk
Kardinalite           Zorunlu (1)
                      Poliçede yer alan sigorta ettirene ait uyruk bilgisidir.
Açıklama
                      1 – TC; 2 - YABANCI
Kullanım              Alfa Nümerik
Örnek                 < sigortaEttirenUyruk>1</sigortaEttirenUyruk>


3.1.26 sigortaliList
sigortaliList                                          Sigortali List
Kardinalite          Zorunlu (1…n)
                     Poliçede yer alan sigortalılara ait işlem adımlarına ait liste şeklinde gönderim
Açıklama
                     alanıdır.
                     Başlangıç ve bitiş adımlarının, başına “<sigortaliList>” ve sonuna
Kullanım             “</sigortaliList>” konularak işlem tamamlanır
Örnek                <sigortaliList>1</ sigortaliList>


3.1.26.1 sigortaliKimlikTipi
sigortaliKimlikTipi                               Sigortali Kimlik Tipi
Kardinalite         Zorunlu (1)
                     Poliçede yer alan sigortalılara ait kimlik tipi bilgisidir.
                     1 - TC KİMLİK NO
Açıklama             2 - VERGİ KİMLİK NO
                     3 - PASAPORT NO
                     4 - YABANCI KİMLİK NO
Kullanım            Nümerik
Örnek               <sigortaliKimlikTipi>1</sigortaliKimlikTipi>


3.1.26.2 sigortaliKimlikNo
sigortaliKimlikNo                                Sigortali Kimlik No
Kardinalite         Zorunlu (1)
                    Poliçede yer alan sigortalıya ait Türkiye Cumhuriyeti Kimlik Numarası, Vergi
                    Kimlik Numarası, Pasaport Numarası ve Yabancı Kimlik Numarası bilgisidir.
Açıklama
                    Kimlik Tipi 1 ise TCKN; 2 ise VKN; 3 ise PASAPORTNO; 4 ise YKN bilgisi
                    gönderilmelidir.
Kullanım            Nümerik, AlfaNümerik
Örnek               <sigortaliKimlikNo>12345678901</sigortaliKimlikNo>


e-Sigorta Poliçesi Teknik Kılavuzu                                                         Mayıs/2022
Versiyon : 1.0                                                                                 12 / 18
3.1.26.3 sigortaliAdUnvan
sigortaliAdUnvan                                  Sigortali Ad Unvan
Kardinalite         Zorunlu (1)
Açıklama            Poliçede yer alan sigortalılara ait ad-soyad / unvan bilgisidir.
Kullanım            Alfa Nümerik
Örnek               <sigortaliAdUnvan>XXXX MEDİKAL HİZM.</sigortaliAdUnvan>
                    <sigortaliAdUnvan>Ad Soyad</sigortaliAdUnvan>


3.1.26.4 sigortaliSoyad
sigortaliSoyad                                       Sigortali Soyad
Kardinalite         Zorunlu (1)
                    Poliçede yer alan sigortalılara ait soyad bilgisidir.
Açıklama
Kullanım            Alfa Nümerik
Örnek               <sigortaliSoyad>ANONİM ŞİR.</sigortaliSoyad>


3.1.26.5 sigortaliUyruk
sigortaliUyruk                                      Sigortali Uyruk
Kardinalite         Zorunlu (1)
                    Poliçede yer sigortalılara tarafa ait uyruk bilgisidir.
Açıklama
                    1 – TC; 2 - YABANCI
Kullanım            Alfa Nümerik
Örnek               <sigortaliUyruk>1</sigortaliUyruk>


3.1.27 riskList
riskKodu                                                  Risk List
Kardinalite           Zorunlu (1…n)
                      Poliçede yer alan riske ait bilgilerin liste şeklinde gönderim alanıdır.
Açıklama
Kullanım              Başlangıç ve bitiş adımlarının, başına “<riskList>”                  ve sonuna
                      “</riskList>” konularak işlem tamamlanır
Örnek                 <riskList></riskList>


3.1.27.1 riskKodu
riskKodu                                             Risk Kodu
Kardinalite       Zorunlu (1)
                  Poliçede yer alan riske ait kod bilgisidir.
Açıklama
                  1 – UAVT; 2 – Plaka; 3 – IMO; 4- Diğer
Kullanım          AlfaNumeric
Örnek             <riskKodu>1</riskKodu>


e-Sigorta Poliçesi Teknik Kılavuzu                                                               Mayıs/2022
Versiyon : 1.0                                                                                      13 / 18
3.1.27.2 riskAciklama
riskAciklama                                      Risk Açıklama
Kardinalite        Zorunlu (1)
                   Bu alana Risk Kodu alanında seçilen riske karşılık kod bilgisine karşılık gelen
Açıklama
                   Sigorta poliçe konu açıklama bilgisi girilecektir.
Kullanım           Alfa Nümerik
Örnek              <riskAciklama>…….</riskAciklama>


3.1.28 bransList
bransList                                            Branş Listesi
Kardinalite           Zorunlu (1...n)
                      Poliçede yer alan branş kodlarına ait 3.1.28.1 - 3.1.28.11 adımlarına ait
                      listeşeklinde gönderim alanıdır.
Açıklama
                      Başlangıç ve bitiş adımlarının, başına “<branstList>” ve sonuna
                      “</branstList>” konularak işlem tamamlanır.
Kullanım              Alfa Nümerik
Örnek                 <branstList>…….</branstList>


3.1.28.1 hazineBransKodu
hazineBransKodu                                  Hazine Branş Kodu
Kardinalite        Zorunlu (1)
                   Sigortacılık ve Özel Emeklilik Düzenleme ve Denetleme Kurumu (SEDDK)
                   tarafından belirlenen alt branş kodlarının tutulduğu alandır. İlgili poliçe
                   sigorta şirketi tarafında hangi branş kodları üzerinden muhasebeleştiriliyor
Açıklama
                   ise o branş kodlarının liste halinde gönderilmesi beklenmektedir.
                   Örnek ; 717 – Kara Araçları Kasko Sigortası , Kasko , 715 – Karayolları
                   Motorlu Araçlar Zorunlu Mali Sorumluluk Sigortası (Trafik Sigortası) vb.
Kullanım              Alfa Nümerik
Örnek                 <hazineBransKodu>717</hazineBransKodu>


3.1.28.2 netPrimDvz
netPrimDvz                                       Net Prim (Dövizli)
Kardinalite       Bağımlı (1)
                  Herhangi bir riske ilişkin olarak, sigortacının vermiş olduğu teminata karşılık
                  Sigorta Ettiren'in ödemekle yükümlü olduğu tutarın döviz cinsinden branş
Açıklama
                  prim toplamını içeren alandır. Poliçeye ait para biriminin Türk Lirası dışında
                  bir değer olması durumunda bu alanın dolu olması beklenmektedir.
Kullanım          Nümerik
Örnek             <netPrimDvz>10</netPrimDvz >


e-Sigorta Poliçesi Teknik Kılavuzu                                                      Mayıs/2022
Versiyon : 1.0                                                                              14 / 18
3.1.28.3 netPrim
netPrim                                             Net Prim (TRY)
Kardinalite           Zorunlu (1)
                      Herhangi bir riske ilişkin olarak, sigortacının vermiş olduğu branşa karşılık
Açıklama              Sigorta Ettiren'in ödemekle yükümlü olduğu tutarın Türk Lirası para
                      cinsinden branş prim toplamını içeren alandır.
Kullanım              Nümerik
Örnek                 <netPrim>10</netPrim>

3.1.28.4 bsmvTutariDvz
bsmvTutariDvz                   Banka ve Sigorta Muameleleri Vergisi (Dövizli)
Kardinalite       Seçimli(0..1)
                  Sigorta poliçesindeki risk için alınan Banka ve Sigorta Muameleleri Vergisinin
Açıklama          döviz cinsinden tutarının tutulduğu alandır. Poliçe üzerinde kesinti olması
                  durumunda gönderilecektir.
Kullanım          Nümerik
Örnek             <bsmvTutariDvz>1</bsmvTutariDvz>

3.1.28.5 bsmvTutari
bsmvTutari                        Banka ve Sigorta Muameleleri Vergisi (TRY)
Kardinalite       Seçimli(0..1)
                  Sigorta poliçesindeki risk için alınan Banka ve Sigorta Muameleleri Vergisinin
Açıklama          TL cinsinden tutarının tutulduğu alandır. Poliçe üzerinde kesinti olması
                  durumunda gönderilecektir.
Kullanım          Nümerik
Örnek             <bsmvTutari>1</bsmvTutari>


3.1.28.6 ghTutariDvz
ghTutariDvz                               Güvence Hesabı Payı (Dövizli)
Kardinalite        Seçimli(0..1)
                   Poliçe priminin Güvence Hesabı Payına ait tutar bilgisini döviz para cinsinden
Açıklama
                   içeren alandır. Poliçe üzerinde kesinti olması durumunda gönderilecektir.
Kullanım           Nümerik
Örnek              <ghTutariDvz>1</ghTutariDvz>


3.1.28.7 ghTutari
ghTutari                                      Güvence Hesabı Payı (TRY)
Kardinalite           Seçimli(0..1)
                      Poliçe priminin Güvence Hesabı Payına ait tutar bilgisini TL para cinsinden
Açıklama              tutulduğu alandır.      Poliçe üzerinde kesinti olması durumunda
                      gönderilecektir.
Kullanım              Nümerik
Örnek                 <ghTutari>1</ghTutari>


e-Sigorta Poliçesi Teknik Kılavuzu                                                       Mayıs/2022
Versiyon : 1.0                                                                               15 / 18
3.1.28.8 thgfTutari
thgfTutari                              Trafik Geliştirme Hizmet Fonu (TRY)
Kardinalite         Seçimli(0..1)
                    Poliçe primine dair trafik hizmet geliştirme fon tutarının poliçenin para
                    birimi cinsinden değeridir. Trafik Hizmetleri Geliştirme Fonu, 19.07.1998
                    tarih ve 23407 sayılı Resmi Gazetede yayımlanan Trafik Hizmetleri Geliştirme
Açıklama            Fonu Yönetmeliği ile oluşturulmuştur. 2918 sayılı Karayolları Trafik
                    Kanununun değişik 91inci maddesine göre tahsil edilen % 5 Mali Sorumluluk
                    Sigortası payı bu fona aktarılır. Poliçe üzerinde kesinti olması durumunda
                    gönderilecektir.
Kullanım            Nümerik
Örnek               <thgfTutari>1</thgfTutari>


3.1.28.9 thgfTutariDvz
thgfTutariDvz                         Trafik Geliştirme Hizmet Fonu (Dövizli)
Kardinalite         Seçimli(0..1)
                    Poliçe primine dair trafik hizmet geliştirme fon tutarının poliçenin para
                    birimi cinsinden değeridir. Trafik Hizmetleri Geliştirme Fonu, 19.07.1998
                    tarih ve 23407 sayılı Resmi Gazetede yayımlanan Trafik Hizmetleri Geliştirme
Açıklama            Fonu Yönetmeliği ile oluşturulmuştur. 2918 sayılı Karayolları Trafik
                    Kanununun değişik 91inci maddesine göre tahsil edilen % 5 Mali Sorumluluk
                    Sigortası payı bu fona aktarılır. Poliçe üzerinde kesinti olması durumunda
                    gönderilecektir.
Kullanım            Nümerik
Örnek               <thgfTutariDvz>1</thgfTutariDvz>


3.1.28.10 ysvTutariDvz
ysvTutariDvz                               Yangın Sigorta Vergisi (Dövizli)
Kardinalite        Seçimli(0..1)
                   Poliçenin teminatı kapsamında T.C. sınırları dahilinde yerleşik rizikolar için
                   yangın primi üzerinden belediyelere ödenen ücretin döviz cinsinden
Açıklama
                   tutulduğu alandır. Para birimi TL dışında olan para birimlerinde bu alan dolu
                   olabilir. Poliçe üzerinde kesinti olması durumunda gönderilecektir.
Kullanım           Nümerik
Örnek              <ysvTutariDvz>1</ysvTutariDvz>
Kardinalite        Seçimli(0..1)


3.1.28.11 ysvTutari
ysvTutari                                   Yangın Sigorta Vergisi (TRY)
Kardinalite         Seçimli(0..1)
                    Poliçenin teminatı kapsamında T.C. sınırları dahilinde yerleşik rizikolar için
Açıklama            yangın primi üzerinden belediyelere ödenen ücretin TL cinsinden tutulduğu
                    alandır. Poliçe üzerinde kesinti olması durumunda gönderilecektir.
Kullanım            Nümerik
Örnek               <ysvTutari>1</ysvTutari>
e-Sigorta Poliçesi Teknik Kılavuzu                                                      Mayıs/2022
Versiyon : 1.0                                                                              16 / 18
3.1.29 sigortaIslemTipi
sigortaIslemTipi                                Sigorta İşlem Tipi
Kardinalite        Zorunlu (1)
                   1=Yeni Poliçe, 2=Tecditname (Yenileme) , 3=Zeyilname (Değişiklik) ,
Açıklama
                   4=Yürürlüğü Alma, 5=İştira, 6=Vade Gelimi, 7=İptal, 8=Vefat, 9=Diğer
Kullanım           Nümerik
Örnek              <sigortaIslemTipi>1</sigortaIslemTipi>


3.1.30 belgeNumarasi
belgeNumarasi                                  Belge Numarası
Kardinalite      Zorunlu(1)
                 Üç haneli TSB tarafından tanımlanan Sigorta Şirketinin kuruluş kodu ile dört
                 hanesi belgenin düzenlendiği yılı kalan dokuz hane ise sigorta şirketi
Açıklama         tarafından üretilecek tekil numarayı ifade edecek şekilde, 16 haneli belge
                 numarasının sigorta şirketleri tarafından oluşturularak poliçe üzerinde yer
                 alması beklenmektedir.
Kullanım         Nümerik
Örnek            <belgeNumarasi>PLC2022000000001</belgeNumarasi>


3.1.31 maliMuhur
maliMuhur                                           İmza Bilgisi
Kardinalite            Zorunlu (1)
                       Raporu hazırlayan mükellefin kendisi veya özel entegratör ise özel
Açıklama               entegratörün sahip olduğu mali mühürdür.


3.1.32 UUID
UUID                                                  UUID
Kardinalite           Zorunlu(1)
                      Raporu hazırlayan mükellefin kendisi veya özel entegratör ise özel
Açıklama
                      entegratörün oluşturduğu 36 karakterlik UUID numarasıdır.
Kullanım              Alfa Nümerik
Örnek                 <UUID>F47AC10B-58CC-4372-A567-0E02B2C3D479</UUID>


e-Sigorta Poliçesi Teknik Kılavuzu                                                 Mayıs/2022
Versiyon : 1.0                                                                         17 / 18
4. e-Sigorta Poliçesi Standardı

e-Sigorta Poliçesi uygulamasında kullanılan elektronik belge formatı, üzerinde mali mühür taşımaya,
belge üzerinde doğrulamaya, görüntülemeye, istenen işlenebilir veri formatını taşımaya ve kâğıt baskı
almaya imkân veren genel tanınırlığa sahip bir format olmalıdır. Sigorta poliçesi formatı olarak XSD de
belirtilen format kullanılmalıdır.
Format olarak izinle PDF kullanılıyorsa PADES standardı kullanılarak mali mühür/ NES ile
imzalanmalıdır. PDF kullanılması durumunda PDF ekine sigorta poliçesinin verilerini gösterir sigorta
poliçesi XML’i (attach yöntemi ile) eklenmelidir. Ek olarak konulacak sigorta poliçesi verisi yayınlanan
şema ve şematron kurallarına uygun olmalıdır. PDF ekine eklenen dosyanın ayrıca imzalanması
zorunlu değildir.
e-Sigorta poliçesinin alıcıya elektronik ortamda iletilmesi durumunda ileti mesajında elektronik
belgenin görüntülenmesinin, imza/mühür doğrulamasının ve gerektiğinde kağıt çıktı alınmasının nasıl
yapılacağına dair bilgi verilmelidir.
e-Sigorta poliçesinin alıcıya kağıt ortamda iletilmesi durumunda, alıcıya verilen kağıt çıktı üzerinde
okunacak format ve standartta, söz konusu poliçenin elektronik ortamda da hangi platformdan
indirilebileceği ve e-Sigorta Poliçesinin hangi tarihten itibaren Gelir İdaresi Başkanlığı Sistemleri
üzerinden sorgulanıp doğrulanabileceği hakkında bilgiye de yer verilmelidir.


5 Elektronik Sigorta Poliçesi Raporlarının Hazırlanması

e-Sigorta Poliçesi uygulamasına dahil olan mükelleflerce, e-Sigorta Poliçesi Uygulaması kapsamında
hazırlanan Elektronik Arşiv Raporlarının, bu kılavuzda yer alan açıklamalar ile bu kılavuzdaki bilgilere
ve kılavuz ekindeki şemada belirtilen standartlara uygun olarak XADES-A standardı kullanılarak mali
mühür ile zaman damgalı olarak imzalanması ve Başkanlıkça talep edilene kadar muhafaza edilmesi
gerekmektedir


6 Elektronik Sigorta Poliçesi Raporlarının Başkanlık Sistemine Aktarımı

e-Sigorta Poliçesi izni alan mükellefler, elektronik ortamda oluşturdukları poliçelere ilişkin, bu
kılavuzda açıklanan veri formatı ve standardına uygun olarak hazırlayacakları ve zaman damgalı olarak
imzalayacakları “e-Arşiv Raporu” dosyalarını Başkanlık sistemine yüklemeyeceklerdir.
Ancak Başkanlık, ebelge.gib.gov.tr adresinden duyurarak, e-Sigorta Poliçelerine ilişkin e-Arşiv
Raporlarının, Başkanlığın uzaktan erişimine açılmasını ya da e-Arşiv Uygulaması üzerinden
gönderilmesini talep edebilir.
e-Sigorta Poliçesi Teknik Kılavuzu                                                 Mayıs/2022
Versiyon : 1.0                                                                         18 / 18
