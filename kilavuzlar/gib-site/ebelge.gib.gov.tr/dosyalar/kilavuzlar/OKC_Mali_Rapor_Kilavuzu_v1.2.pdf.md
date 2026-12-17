---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/OKC_Mali_Rapor_Kilavuzu_v1.2.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 15
sha256: 22b1921b820967ce553d9925ead52d8a360c0258f54d0ac83c4467b1cec8ec61
boyut_bayt: 587220
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

PERAKENDE MAL SATIŞLARI İLE

                 HİZMET İFALARINA İLİŞKİN

          MALİ RAPOR BİLDİRİM KILAVUZU

                 (ÖKC Mali Rapor Kılavuzu)


                                    Aralık 2017 - ANKARA


                                   GELİR İDARESİ BAŞKANLIĞI
                          Denetim ve Uyum Yönetimi Daire Başkanlığı (I)
ÖKC Mali Rapor Kılavuzu                                                   Aralık 2017
Versiyon : 1.2                                                                  1/15
Versiyon         Yayım    Eklenen/Silinen/Değişen Bölüm               Açıklama
                 Tarihi
   1.0       21.11.2017                 --                Kılavuzun ilk yayım tarihi
                                                          - Şema değişiklikleri.
                              Bölüm 3.1 Güncellendi.
                                                          - Bazı elemanlar çıkarıldı.
   1.1       27.11.2017      Bölüm 3.3.2 Güncellendi.
                                                          - Eski Nesik ÖKC'ler için
                               Bölüm 4 Güncellendi.
                                                          güncellemeler yapıldı.
   1.2       08.12.2017      Bölüm 3.3.2 Güncellendi.     - Şema güncellendi.


ÖKC Mali Rapor Kılavuzu                                                        Aralık 2017
Versiyon : 1.2                                                                          2/15
1     Giriş ........................................................................................................................... 5

2     ÖKC Mali Raporu Veri Formatı ................................................................................. 5

3     Mali Raporu .............................................................................................................. 6

    3.1     XSD Gösterimi .................................................................................................... 6

    3.2     ÖKC Mali Raporu Elemanları-Genel ................................................................... 6

    3.3     ÖKC Mali Raporu Elemanları-Detay ................................................................... 7

      3.3.1          Baslik ......................................................................................................... 7

          3.3.1.1      versiyon ............................................................................................................. 8
          3.3.1.2      mukellef ............................................................................................................. 8
          3.3.1.3      hazirlayan .......................................................................................................... 8
          3.3.1.4      raporNo ............................................................................................................. 8
          3.3.1.5      donemBaslangicTarihi ....................................................................................... 8
          3.3.1.6      donemBitisTarihi ............................................................................................... 9
          3.3.1.7      bolumBaslangicTarihi ........................................................................................ 9
          3.3.1.8      bolumBitisTarihi ................................................................................................ 9
          3.3.1.9      bolumNo ............................................................................................................ 9
          3.3.1.10        signature ........................................................................................................ 9

      3.3.2          zRapor ..................................................................................................... 10

          3.3.2.1      okcSicilNo ........................................................................................................ 10
          3.3.2.2      zRaporNo ......................................................................................................... 11
          3.3.2.3      satis.................................................................................................................. 11
          3.3.2.4      duzenlenenFisAdet .......................................................................................... 12
          3.3.2.5      nakitSatisToplamTutar .................................................................................... 12
          3.3.2.6      nakitDisiSatisToplamTutar............................................................................... 12
          3.3.2.7      kumulatif ......................................................................................................... 12
            3.3.2.7.1 vergi........................................................................................................... 13
            3.3.2.7.2 SatisTutar .................................................................................................. 13
            3.3.2.7.3 fisAdet ....................................................................................................... 13
          3.3.2.8      duzenlenenBilgiFisTutar .................................................................................. 13
          3.3.2.9      duzenlenenBilgiFisAdet ................................................................................... 14

4     ÖKC Mali Raporunun Hazırlanması ve Gönderilme Zamanı ................................... 15
ÖKC Mali Rapor Kılavuzu                                                                                                      Aralık 2017
Versiyon : 1.2                                                                                                                        3/15
ÖKC Mali Rapor Kılavuzu   Aralık 2017
Versiyon : 1.2                  4/15
    1 Giriş
Bu Kılavuzda ; 30/9/2017 tarih ve 30196 sayılı Resmi Gazete’de yayımlanan 483 Sıra No.lu Vergi
Usul Kanunu Genel Tebliğinin 3. Maddesinde belirtilen “Mevcut Eski Nesil ÖKC’leri Mali
Hafızaları Doluncaya Kadar Kullanma İmkanı Getirilen Mükellefler” başlıklı bölümünde
bahsedilen ve 4. Bölümünde belirtilen şartları yerine getiren mükelleflerin kullanmakta
oldukları ÖKC’lerde kayıtlı bilgilere ilişkin mali raporların formatı, içeriği, XML şema yapısı,
GİB’e bildirilme usulü ve zamanı gibi hususlar açıklanmaktadır.

ÖKC mali raporları bu kılavuzda belirtilen şemaya göre oluşturulmalıdır. Kılavuzda yer alan
açıklamaların anlaşılabilmesi için XML (eXtensible Markup Language-Genişletilebilir İşaretleme
Dili) ve adı geçen diğer kavramlar hakkında temel düzeyde bilgi sahibi olunması gerekmektedir.

Kılavuzlarda verilen örnekler, şema yapısında yer alan elemanların kullanımının şeklini
gösterme amacıyla hazırlanmış olup, mükelleflerin hazırlayacağı raporlarda elemanların
kullanımı bakımından bağlayıcı değildir.


    2 ÖKC Mali Raporu Veri Formatı
ÖKC mali rapor formatında bulunan elemanların kullanım şeklinin açıklanması, XSD ( XML
Schema Definition- XML Şema Gösterimi) gösterimi, elemanların tanımlanması, kardinaliteleri
ve örnek kullanımlarının gösterimi bu bölümde açıklanmıştır.

ÖKC mali raporuna ilişkin her bir eleman açıklanırken aşağıdaki tablo yapısı kullanılmıştır.

 *Eleman: Adı+                                      *Eleman: Tanımı+
 Kardinalite              Bu bölümde elemanın kardinalitesi sunulmaktadır. Kardinaliteler
                          aşağıdaki şekilde olabilir:
                          Zorunlu(1): Eleman zorunlu ve mutlaka bir tane bulunmak
                          zorundadır.
                          Zorunlu(1..n): Eleman zorunlu ve en az bir tane bulunmak
                          zorundadır. Eleman birden fazla tekrarlayabilir.
                          Seçimli(0..1): Eleman seçimlidir ve en çok bir tane bulunabilir.
                          Seçimli(0..n): Eleman seçimlidir ve birden fazla tekrarlayabilir.
 Açıklama                 Elemanın ne amaçla kullanıldığı bu bölümde açıklanmaktadır.
 Kullanım                 Elemanın nasıl kullanılacağı, diğer elemanlar arasındaki ilişkiler,
                          elemanın veri tipi, elemandaki kısıtlar detaylı olarak bu bölümde
                          açıklanır.
 Örnek                    Eleman için bir veya daha çok XML örneği bu bölümde
                          sunulmaktadır.


ÖKC Mali Rapor Kılavuzu                                                              Aralık 2017
Versiyon : 1.2                                                                              5/15
      3 Mali Raporu
      3.1 XSD Gösterimi

ÖKC Mali rapor belgesi oluşturulurken kullanılacak olan şema e-Arşiv(eArsiv.xsd)şemasıdır. ÖKC
Mali rapor belgesi oluştururken e-Arşiv şemasındaki sadece ökc mali raporuyla ilgili alanlar
kullanılmalıdır. Diğer alanlar kullanılmayacaktır.

ÖKC mali rapor belgesine ait XSD şemasının ana elemanlarının gösterimi aşağıdaki gibidir.


      3.2 ÖKC Mali Raporu Elemanları-Genel

ÖKC Mali rapor belgesine ait XSD şemasında yer alan ana elemanların içeriğine ilişkin
açıklamalar, aşağıdaki tabloda yer almaktadır. ÖKC Mali rapor belgesinde baslik ve zRapor
alanları kullanılacaktır. Diğer alanlar diğer(e-arşiv,müstahsil makbuz..vb) raporlara aittir, ökc
mali rapor belgesiyle herhangi bir ilgisi yoktur.

 No              Eleman Adı                                            İçerik
  1    baslik                          Rapora ait başlık verileri.
  2    fatura                          Fatura verileri. (ÖKC mali raporunda bu alan
                                       kullanılmayacaktır)
  3    faturaIptal                     İptal edilmiş fatura verileri. (ÖKC mali raporunda bu alan
                                       kullanılmayacaktır)
  4    mustahsilMakbuz                 Müstahsil makbuz verileri. (ÖKC mali raporunda bu alan
                                       kullanılmayacaktır)
  5    mustahsilMakbuzIptal            İptal edilmiş müstahsil makbuz verileri. (ÖKC mali raporunda
                                       bu alan kullanılmayacaktır)
  6    serbestMeslekMakbuz             Serbest meslek makbuz verileri. (ÖKC mali raporunda bu alan

ÖKC Mali Rapor Kılavuzu                                                                 Aralık 2017
Versiyon : 1.2                                                                                6/15
 No              Eleman Adı                                         İçerik
                                        kullanılmayacaktır)
  7     serbestMeslekMakbuzIptal        İptal edilmiş serbest meslek makbuz verileri. (ÖKC mali
                                        raporunda bu alan kullanılmayacaktır)
  8     zRapor                          ÖKC mali raporundaki veriler.


Tabloda yer alan ökc mali rapor belgesine ait ana elemanların açıklamaları izleyen bölümde
yapılacaktır. Açıklama yöntemi olarak öncelikle elemanın adı, açıklaması, kullanım şekli ve
örneklere yer verilecektir.

      3.3 ÖKC Mali Raporu Elemanları-Detay

      3.3.1 Baslik

baslik                                     Başlık
Diyagram


Kardinalite               Zorunlu (1)
Açıklama                  Bu eleman, başlık bilgilerinin taşındığı gruptur.


ÖKC Mali Rapor Kılavuzu                                                                   Aralık 2017
Versiyon : 1.2                                                                                    7/15
3.3.1.1 versiyon

Version                                Versiyon Numarası
Kardinalite      Zorunlu(1)
Açıklama         Rapor belgesinin versiyon numarası yazılacaktır. Bu değer “1.0” dır.
Kullanım         1.0
Örnek            <versiyon>1.0</versiyon>


3.3.1.2 mukellef

Mukellef                              Mükellef
Kardinalite      Zorunlu(1)
                 Raporun sahibi mükellefin VKN ya da TCKN'sinin yazılacağı alandır.
Açıklama
                 Gerçek/Tüzel durumuna göre seçilmelidir.
Kullanım         Nümerik
Örnek            <vkn>9999999999</vkn> ya da
                 <tckn>99999999999</tckn>

3.3.1.3 hazirlayan

hazirlayan                             Hazırlayan
Kardinalite      Zorunlu(1)
                 Raporu hazırlayan mükellefin kendisi ise kendi VKN ya da TCKN'sinin, özel
Açıklama         entegratör ise özel entegratörün VKN’sinin yazılacağı alandır. Gerçek veya
                 Tüzel kişilik durumuna göre seçilmelidir.
Kullanım         Nümerik
Örnek            <vkn>9999999999</vkn> ya da
                 <tckn>99999999999</tckn>

3.3.1.4 raporNo

raporNo                                Rapor Numarası
Kardinalite      Zorunlu(1)
                 ÖKC Mali Rapor numarası yazılacaktır. Rapor numarası tekil olan UUID
Açıklama
                 formatında olmalıdır. Büyük-küçük harf duyarlılığı bulunmaktadır.
Kullanım         Alfa nümerik
Örnek            <raporNo>229ABF7D-16EF-498A-8FCE-0CAC221459CC</raporNo>


3.3.1.5 donemBaslangicTarihi

donemBaslangicTarihi                       Dönem Başlangıç Tarihi
Kardinalite          Zorunlu (1)
Açıklama             Z Raporunun dönem başlangıç tarihi yazılmalıdır.
Kullanım             Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                <donemBaslangicTarihi>

ÖKC Mali Rapor Kılavuzu                                                            Aralık 2017
Versiyon : 1.2                                                                           8/15
                          2013-08-01</donemBaslangicTarihi>


3.3.1.6 donemBitisTarihi

donemBitisTarihi                                Dönem Bitiş Tarihi
Kardinalite               Zorunlu (1)
Açıklama                  Z Raporunun dönem bitiş tarihi yazılmalıdır.
Kullanım                  Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                     <donemBitisTarihi>
                          2013-08-31</donemBitisTarihi>

3.3.1.7 bolumBaslangicTarihi

bolumBaslangicTarihi                           Bölüm Başlangıç Tarihi
Kardinalite          Zorunlu (1)
                     Bu elemana z raporunun birden çok bölüme ayrılması halinde ilgili
Açıklama             bölümün başlangıç tarihi yazılacaktır. Tek bölüm ise dönem
                     başlangıç tarih ile aynı olacaktır.
Kullanım             Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                <bolumBaslangicTarihi>
                     2013-08-01</bolumBaslangicTarihi>

3.3.1.8 bolumBitisTarihi

bolumBitisTarihi                                    Bölüm Bitiş Tarihi
Kardinalite               Zorunlu (1)
                          Bu elemana z raporunun bölümlere ayrıldıysa ilgili bölümün bitiş
Açıklama
                          tarihi yazılacaktır. Tek bölüm ise dönem bitiş tarih ile aynı olacaktır.
Kullanım                  Yıl-Ay-Gün (YYYY-AA-GG)
Örnek                     <bolumBitisTarihi>
                          2013-08-01</bolumBitisTarihi>

3.3.1.9 bolumNo

bolumNo                                            Bölüm Numarası
Kardinalite               Zorunlu (1)
                          Bu elemana z raporu bölümlere ayrıldıysa ilgili bölümün bölüm
Açıklama
                          numarası yazılacaktır. Tek bölüm ise 1 yazılacaktır.
Kullanım                  Nümerik
Örnek                     <bolumNo>1</bolumNo>

3.3.1.10 signature

signature                                          İmza Bilgisi
Kardinalite               Zorunlu (1)
Açıklama                  Bu elemanda XADES-A imza bilgisi yer alacaktır.


ÖKC Mali Rapor Kılavuzu                                                                  Aralık 2017
Versiyon : 1.2                                                                                 9/15
    3.3.2 zRapor

Satir                                      Rapordaki Mali Veri Satırları
Diyagram


Kardinalite               Zorunlu(1..n)
                          Bu eleman z-rapor bilgilerinin taşındığı elemandır. Rapora konu olan
Açıklama                  mükellefin ökc cihaz bilgilerini ve yapılan satış işlemlerine ait mali
                          verileri tutar.


3.3.2.1 okcSicilNo

okcSicilNo                                OKC Sicil Numarası
Kardinalite      Zorunlu(1)
Açıklama         OKC'nin sicil numarası yazılacaktır.
Kullanım         Alfa nümerik
Örnek            <okcSicilNo>###############</okcSicilNo>


ÖKC Mali Rapor Kılavuzu                                                                Aralık 2017
Versiyon : 1.2                                                                              10/15
3.3.2.2 zRaporNo

zNoBaslangic                         Z No Başlangıç Numarası
Kardinalite      Zorunlu(1)
Açıklama         Z raporunun numarası yazılacaktır.
Kullanım         Alfa nümerik
Örnek            <zRaporNo>1</ zRaporNo >

3.3.2.3 satis

satis                                      Satış
Diyagram


Kardinalite               Zorunlu (1..n)
                          Belirtilen z raporunda yapılan satışların tutarını, alınan verginin
                          tipini, vergi oranını(yüzde) ve vergi tutarının yazıldığı elemandır.
Açıklama                  Örneğin %0 %1 %8 %18 KDV oranlı satışlar için bu alan
                          çoklanmalıdır.

                          <satis>
                                 <vergiAdi>KDV</vergiAdi>
                                 <vergiYuzde>0</vergiYuzde>
                                 <satisTutar>150</satisTutar>
                                 <vergiTutar>0</vergiTutar>
                              </Satis>
                              <satis>
                                 <vergiAdi>KDV</vergiAdi>
                                 <vergiYuzde>1</vergiYuzde>
                                 <satisTutar>1000</satisTutar>
Örnek
                                 <vergiTutar>10</vergiTutar>
                              </satis>
                              <satis>
                                 <vergiAdi>KDV</vergiAdi>
                                 <vergiYuzde>8</vergiYuzde>
                                 <satisTutar>1000</satisTutar>
                                 <vergiTutar>80</vergiTutar>
                              </satis>
                              <satis>
                                 <vergiAdi>KDV</vergiAdi>
ÖKC Mali Rapor Kılavuzu                                                                  Aralık 2017
Versiyon : 1.2                                                                                   11/15
                                <vergiYuzde>18</vergiYuzde>
                                <satisTutar>1000</satisTutar>
                                <vergiTutar>180</vergiTutar>
                              </satis>

3.3.2.4 duzenlenenFisAdet

duzenlenenFisAdet                     Duzenlenen Fiş Adeti
Kardinalite    Zorunlu(1)
Açıklama       Belirtilen z raporunda düzenlenen fiş adedinin yazılacağı eleman
Kullanım       Nümerik
Örnek          <duzenlenenFisAdet>110</ duzenlenenFisAdet >

3.3.2.5 nakitSatisToplamTutar

nakitSatisToplamTutar                  Nakit Satiş ToplamTutar
Kardinalite     Zorunlu(1)
Açıklama        Belirtilen z raporunda yapılan nakit satış tutarlarının yazılacağı eleman
Kullanım        Nümerik
Örnek           <nakitSatisToplamTutar>500</nakitSatisToplamTutar>

3.3.2.6 nakitDisiSatisToplamTutar

nakitDisiSatisToplamTutar               Nakit Dışı Satiş ToplamTutar
Kardinalite      Zorunlu(1)
Açıklama         Belirtilen z raporunda yapılan nakit dışı satış tutarlarının yazılacağı eleman
Kullanım         Nümerik
Örnek            <nakitDisiSatisToplamTutar>500</nakitDisiSatisToplamTutar >


3.3.2.7 kumulatif

kumulatif                                  Kümülatif
Diyagram


Kardinalite               Zorunlu (1)
                          ÖKC nin kullanılmaya başlandığı tarihten belirtilen son Z raporuna
                          kadar (son Z dahil) yapılan satışların kümülatif tutarı ile bu satışlara
Açıklama
                          istinaden tahsiledilen vergilerin kümülatif tutarının ve kümülatif fiş
                          adedinin yazıldığı eleman.


ÖKC Mali Rapor Kılavuzu                                                                  Aralık 2017
Versiyon : 1.2                                                                                12/15
    3.3.2.7.1 vergi

vergi                                     Vergi
Diyagram


Kardinalite               Zorunlu (1..n)
Açıklama                  Vergi adı ve kümülatif toplamının yazıldığı eleman.
                          <vergi>
                                   <vergiAdi>KDV</vergiAdi>
Örnek
                                   <tutar>650</tutar>
                          <vergi>

    3.3.2.7.2 SatisTutar

satisTutar                                Satış Tutarı
Kardinalite       Zorunlu(1)
                  ÖKC nin kullanılmaya başlandığı tarihten belirtilen son Z raporuna kadar
Açıklama
                  (son Z dahil) yapılan satışların kümülatif tutarının yazılacağı eleman.
Kullanım          Nümerik
Örnek             <satisTutar>2500</satisTutar>


    3.3.2.7.3 fisAdet

fisAdet                                   Fis Adeti
Kardinalite       Zorunlu(1)
                  ÖKC nin kullanılmaya başlandığı tarihten belirtilen son Z raporuna kadar
                  (son Z dahil) yapılan satışlara istinaden düzenlenen kümülatif fiş adetlerinin
Açıklama
                  yazılacağı eleman. Eski nesil ÖKC'ler için fiş adeti alınamıyorsa, bu elamana
                  0 yazılacaktır.
Kullanım          Nümerik
Örnek             <fisAdet>50</ fisAdet >

3.3.2.8 duzenlenenBilgiFisTutar

duzenlenenBilgiFisTutar                 Bilgi Fişi Tutar
Kardinalite     Zorunlu(1)
                Belirtilen Z Raporunda yapılan satışlara istinaden düzenlenen bilgi fişlerinin
Açıklama        tutarının yazılacağı eleman. Eski nesil ÖKC'ler için düzenlenen bilgi fişi tutarı
                alınamıyorsa, bu elemana 0 yazılacaktır.
Kullanım        Nümerik
Örnek           <duzenlenenBilgiFisTutar>500</ duzenlenenBilgiFisTutar >


ÖKC Mali Rapor Kılavuzu                                                               Aralık 2017
Versiyon : 1.2                                                                             13/15
3.3.2.9 duzenlenenBilgiFisAdet

duzenlenenBilgiFisAdet                 Bilgi Fiş Adet
Kardinalite     Zorunlu(1)
                Belirtilen Z Raporunda yapılan satışlara istinaden düzenlenen bilgi fişlerinin
Açıklama        adetinin yazılacağı eleman. Eski nesil ÖKC'ler için düzenlenen bilgi fişi adeti
                alınamıyorsa, bu elemana 0 yazılacaktır.
Kullanım        Nümerik
Örnek           <duzenlenenBilgiFisAdet>100</ duzenlenenBilgiFisAdet >


ÖKC Mali Rapor Kılavuzu                                                              Aralık 2017
Versiyon : 1.2                                                                            14/15
    4 ÖKC Mali Raporunun Hazırlanması ve Gönderilme
      Zamanı
        ÖKC Mali Raporları,

                Günlük,
                10’ar Günlük veya
                Aylık dönemler

        itibariyle bu Kılavuzun 3.3 maddesindeki bilgilere ve kılavuzda belirtilen standartlara
        göre hazırlanmalı ve XADES-A standardı kullanılarak mali mühür ile imzalanmalıdır.

                Seçilen raporlama dönemi aynı takvim yılı içerisinde değiştirilemez.

                Günlük olarak düzenlenen Mali Raporlarda, rapor döneminin başlangıç ve bitiş
                 tarihi bildirime konu edilen gün tarihi olmalıdır. Örneğin; 1/7/2018 gününe
                 ilişkin ÖKC’lerden düzenlenen Z Raporlarının bildirileceği, Mali Rapor’da
                 raporun başlangıç tarihi ile bitiş tarihi 1/7/2018 olarak yazılmalıdır.

                10’ar günlük olarak düzenlenen Raporlarda, rapor döneminin başlangıç ve bitiş
                 tarihi 10 günlük döneminin ilk günü ile son günü olarak bildirilmelidir. Ayın 31
                 gün olduğu durumlarda son dönem 11 gün olarak belirlenecektir. Örneğin;
                 21/7/2018 ila 31/7/2018 dönemine ilişkin ÖKC’lerden düzenlenen Z
                 Raporlarının bildirileceği, Mali Rapor’da raporun başlangıç tarihi 21/7/2018 ile
                 bitiş tarihi 31/7/2018 olarak yazılmalıdır.

                Aylık olarak düzenlenen Raporlarda, rapor döneminin başlangıç ve bitiş tarihi
                 ilgili ayın ilk günü ile son günü olarak bildirilmelidir. Örneğin; Temmuz 2018
                 ayına ilişkin ÖKC’lerden düzenlenen Z Raporlarının bildirileceği, Mali Rapor’da
                 raporun başlangıç tarihi 1/7/2018 ile bitiş tarihi 31/7/2018 olarak yazılmalıdır.

        Bu şekilde hazırlanan Mali Raporlar, ilgili dönemlerini (rapor döneminin bitiş tarihini)
        takip eden en çok 7 gün içerisinde GİB’e e-Arşiv Uygulaması üzerinden elektronik
        olarak gönderilmelidir.


ÖKC Mali Rapor Kılavuzu                                                              Aralık 2017
Versiyon : 1.2                                                                            15/15
