---
tur: Duyuru eki
baslik: "MEDULA_Kullanim_Kilavuzu_3_1_0_20120121.pdf"
duyuru: "Medula Kullanım Kılavuzu Güncellenmiştir."
tarih: 2012-01-21
kaynak: https://www.sgk.gov.tr/Download/DownloadFile?f=1673a0d1-f045-41fc-bd9b-e4a279015f5c.pdf&d=38f1d2de-dff7-457c-a812-c29444ed1b4a
sha256: 4c49b1588c074c30e8cabebbcada8989f0dcd579c107988ecc1cf46238c298ae
yontem: pdftotext
alindi: 2026-12-22
---

# MEDULA_Kullanim_Kilavuzu_3_1_0_20120121.pdf

SOSYAL GÜVENLĠK KURUMU
   GENEL SAĞLIK SĠGORTASI
   MEDULA WEB SERVĠSLERĠ
   KULLANIM KILAVUZU
   21.01.2012

   Sürüm: 3.1.0

   © 2006-2011 Sosyal Güvenlik Kurumu

GSS Medula Web Servisleri Kullanım Kılavuzu   z

ĠÇĠNDEKĠLER
GĠRĠġ ..................................................................................................................................................................................................................................................................... 24
1   GENEL BĠLGĠLER .................................................................................................................................................................................................................................... 24
   SÜREÇ AÇIKLAMALARI ....................................................................................................................................................................................................................................... 25
2   KULLANICI ADI VE ġĠFRELER ............................................................................................................................................................................................................ 26
   2.1   WEB SERVĠSLERĠNDE ġĠFRE GÖNDERĠLMESĠ ............................................................................................................................................................................................. 27
   2.2   YÖNETĠCĠ ġĠFRESĠ VE WEB UYGULAMASI ................................................................................................................................................................................................. 27
3   SÜREÇLER VE METOTLARI ................................................................................................................................................................................................................. 27
   3.1   HASTA KABUL SÜRECĠ VE METODLARI ..................................................................................................................................................................................................... 28
   3.2   HĠZMET KAYIT SÜRECĠ VE METOTLARI ..................................................................................................................................................................................................... 30
   3.3   FATURA KAYIT SÜRECĠ VE METOTLARI .................................................................................................................................................................................................... 31
4   WEB SERVĠS METOTLARI DETAY AÇIKLAMALARI .................................................................................................................................................................... 32
   4.1 HASTA KABUL METOTLARI ....................................................................................................................................................................................................................... 32
   4.1.1  HastaKabul Metodu ........................................................................................................................................................................................................................ 32
   4.1.2  Hasta Kabul Oku Metodu ................................................................................................................................................................................................................ 39
   4.1.3  Hasta Kabul Iptal Metodu ............................................................................................................................................................................................................... 41
   4.1.4  Hasta Çıkış Kayıt Metodu ............................................................................................................................................................................................................... 42
   4.1.5  Hasta Çıkış İptal Metodu ................................................................................................................................................................................................................ 43
   4.1.6  Hasta Yatış Oku Metodu ................................................................................................................................................................................................................. 43
   4.1.7  Başvuru Takip Oku Metodu............................................................................................................................................................................................................. 45
   4.1.8  SevkBildir Metodu ........................................................................................................................................................................................................................... 46
   4.1.9  UpdateTedaviTipi Metodu.............................................................................................................................................................................................................. 47
   4.1.10   UpdateProvizyonTipi Metodu.................................................................................................................................................................................................... 47
   4.2 HĠZMET KAYIT METOTLARI ...................................................................................................................................................................................................................... 48
   4.2.1  HizmetKayit Metodu ........................................................................................................................................................................................................................ 48
   4.2.2  HizmetKaydıOku Metodu ................................................................................................................................................................................................................ 75
   4.2.3  HizmetKaydiIptal Metodu ............................................................................................................................................................................................................... 77
   4.3 FATURA BĠLGĠSĠ KAYIT METOTLARI ......................................................................................................................................................................................................... 78
   4.3.1  FaturaKayit Metodu ........................................................................................................................................................................................................................ 78
   4.3.2  FaturaIptal Metodu ......................................................................................................................................................................................................................... 80
   4.3.3  FaturaOku Metodu .......................................................................................................................................................................................................................... 81
   4.3.4  FaturaTutarOku Metodu ................................................................................................................................................................................................................. 83

Genel Sağlık Sigortası   2

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   4.4 RAPOR BĠLGĠSĠ KAYIT METOTLARI ........................................................................................................................................................................................................... 86
   4.4.1 RaporBilgisiKaydet Metodu ............................................................................................................................................................................................................ 86
   4.4.2 TakipNoileRaporBilgisiKaydet Metodu ........................................................................................................................................................................................ 104
   4.4.3 RaporBilgisiBul Metodu ................................................................................................................................................................................................................ 105
   4.4.4 RaporBilgisiSil Metodu ................................................................................................................................................................................................................. 106
   4.4.5 RaporUzat Metodu ........................................................................................................................................................................................................................ 106
   4.4.6 IlacRaporDuzelt Metodu ............................................................................................................................................................................................................... 107
   4.4.7 RaporBilgisiBulRaporTakipNodan Metodu .................................................................................................................................................................................. 108
   4.4.8 RaporBilgisiBulTCKimlikNodan Metodu ...................................................................................................................................................................................... 109
   4.5 YARDIMCI WEB SERVĠS METOTLARI ....................................................................................................................................................................................................... 110
   4.5.1 SaglikTesisiAra Metodu ................................................................................................................................................................................................................ 110
   4.5.2 DoktorAra Metodu ........................................................................................................................................................................................................................ 111
   4.5.3 TakipAra Metodu .......................................................................................................................................................................................................................... 112
   4.5.4 IlacAra Metodu ............................................................................................................................................................................................................................. 113
   4.5.5 getOrneklenmisTakipler Metodu ................................................................................................................................................................................................... 115
   4.5.6 kesintiYapilmisIslemler Metodu .................................................................................................................................................................................................... 116
   4.5.7 etkinMaddeSutKuraliGetir Metodu ............................................................................................................................................................................................... 117
   4.5.8 etkinMaddeleriOku Metodu........................................................................................................................................................................................................... 119
   4.5.9 teshisleriOku Metodu .................................................................................................................................................................................................................... 120
   4.6 TAKĠP FORMU KAYIT METOTLARI ........................................................................................................................................................................................................... 122
   4.6.1 takipFormuKaydet Metodu ........................................................................................................................................................................................................... 122
   4.6.2 takipFormuOku Metodu ................................................................................................................................................................................................................ 132
   4.6.3 takipFormuSil Metodu................................................................................................................................................................................................................... 133
   4.7 TAAHHÜT KAYIT METOTLARI ................................................................................................................................................................................................................ 134
   4.7.1 disTaahhutKayit Metodu ............................................................................................................................................................................................................... 134
   4.7.2 okuDisTaahhut Metodu ................................................................................................................................................................................................................. 136
   4.7.3 silDisTaahhut Metodu ................................................................................................................................................................................................................... 136
   4.7.4 okuKisiDisTaahhut Metodu........................................................................................................................................................................................................... 136
   4.7.5 Taahhüt Diş Şeması....................................................................................................................................................................................................................... 137
5   SIKÇA SORULAN SORULAR................................................................................................................................................................................................................ 138

Genel Sağlık Sigortası   3

GSS Medula Web Servisleri Kullanım Kılavuzu   z

DeğiĢen Bölümler
Versiyon   3.1.0
Yayınlanma Tarihi   21.01.2012
DeğiĢen Bölümler   -Özel durumlara "A", "Robotik cerrahi kullanılmıĢ tedavi." Eklendi.
   - Takip Tarihi 21.01.2012 tarihi ve sonrası olan durumlarda aĢağıdaki kontroller ekendi.
   - Robotik iĢlem özel durum beyanı varsa robotik sut kodlarını %50 fazla öde
   - Evde bakım hizmetinin paket gelmesi engellendi.
   - Yeni eklenen yeĢil alan muyanesi içeren takiplere bağlı takip alındığından hizmet kayıt yapılması engellendi, yine
   yeĢil alan muayenesi ile sadece tanı ödenmesi sağlandı.
   -YeĢil alan muayenesi ile acil‟de dahi katılım payı alınması ve bu katılım payının eczaneden tahsili ile ilgili düzenleme
   yapıldı.
   - Evde bakım hizmetinin ayaktan gelebilmesi sağlandı.

Versiyon   3.1.0
Yayınlanma Tarihi   11.01.2012
DeğiĢen Bölümler   -Hizmet kayıtta 100 adet olan bir kerede gelebilen iĢlem sınırı 50 olarak düzenlenmiĢtir.

Versiyon   3.1.0
Yayınlanma Tarihi   05.01.2012
DeğiĢen Bölümler   -Ftr ve Eswt vücut bölge kodları değiĢmiĢtir.Yeni eklene kodlar
   12:Sağ Omuz Bölgesi
   13:Sol Omuz Bölgesi
   14: Sağ Dirsek Bölgesi
   15: Sol Dirsek Bölgesi

Genel Sağlık Sigortası   4

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   16: Sağ El-El Bileği Bölgesi
   17: Sol El-El Bileği Bölgesi
   18: Sağ Kalça Bölgesi
   19: Sol Kalça Bölgesi
   20: Sağ Diz Bölgesi
   21: Sol Diz Bölgesi
   22: Sağ Ayak-Ayak Bileği Bölgesi
   23: Sol Ayak-Ayak Bileği Bölgesi

Versiyon   3.1.0
Yayınlanma Tarihi   03.01.2012
DeğiĢen Bölümler   -01.01.2012 itibari ile Devredilen Kurum bilgisine 12: S.G.K seçeneği eklenmiĢtir.
   -01.01.2012 itibari ile Özel durum bilgisine
   0:Organ,doku ve kök hücre nakli uygulanan hasta
   4:YeĢil kart Sağlık Bakanlığı sevkli hasta
   seçenekleri eklenmiĢtir.
   Daha önceki 0:Muayene Bedeli Ġstemiyorum ve 4:1 Nisan 2010 Öncesi Rehabilitasyon Raporlu seçenekleri kaldırılmıĢtır.
   Muayene bedeli istemiyorum yerine 1:ĠĢlem Tutarını Talep Etmiyorum özel durumu kullanılacaktır.
   -01.01.2012 sonrası provizyon alırken spas‟a geçen illerde direkt TC kimlik no ile , spas‟a geçmeyen illerde ise devredilen kurum bilgisi olarak
   yeĢil kartlı hastalar 4, S.G.K için 12, c-3 2022 65 yaĢ kapsamında olanlar ise 6 seçeneği kullanılacaktır.
   - 01.01.2012 sonrası Gss li olmadığını beyan tüm vatandaĢlar , 60/g sigortalısı olarak Sosyal Güvenlik Kurumu tarafından resen tescil iĢlemi
   yapıldığından, spas‟a geçen illerde direkt TC kimlik no ile , spas‟a geçmeyen illerde ise devredilenKurum 17 : 60-g isteğe bağlı sigortalılar
   seçilerek provizyon alınacaktır.
   -01.01.2012 itibari ile YeĢil kartlı, S.G.K. veya yaĢ65 üzerinden provizyon alan hastaların özel hastane ya da üniversite hastanelerinde hizmet
   alabilmeleri için provizyon tipi acil ya da tedavi tipi FTR,HBO,Onkolojik,ESWL,Diyaliz‟den biri olmalı ya da özel durum "4";"YeĢil kart
   Sağlık Bakanlığı sevkli hasta." seçilmeli ya da özel durum "0"; "Organ,doku ve kök hücre nakli uygulanan hasta." seçilmelidir.
   -Sadece 01.01.2012 tarihinde yeĢil kartlı, S.G.K. veya yaĢ65 provizyonu alırken direkt yatan takibe izin verilecektir, bu takipler %100
   incelenecektir.
   -01.01.2012 itibari ile YeĢil kart, S.G.K. ve c-3 2022 65 yaĢ hastaları tüp bebek iĢlemlerinde daha önce tüp bebek teĢhisleri ile girilmiĢ ve
   aktif durumda olan raporlarına bakılarak, miadlı iĢlem kontrollerinde her bir rapor 1 adet iĢlem olarak sayılacaktır.
   -TBMM web servisi daha önce eklenmiĢ olan Devredilen Kurum 23: TBMM için 01.01.2012 tarihinde açılacaktır.Kurum bilgisi 23
   seçildiğinde takip numarası dönülmeyip kiĢinin TBMM mensubu olup olmadığı bilgisi dönülecektir.

Genel Sağlık Sigortası   5

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Versiyon   3.1.0
Yayınlanma Tarihi   07.12.2011
DeğiĢen Bölümler   - İlaç raporu kaydederken IlacTeshisBilgiDVO bilgisi altındaki String taniKodu alanı yerineTaniBilgisiDVO[] dizisi eklenmiştir.İlaç
   rapor kayıtların teşhiş ile ilişkili tanılar bu TaniBilgisiDVO[] dizisi ile gelmelidir.İlaç raporlarında RaporDVO altındaki
   TaniBilgisiDVO[] dizisi kullanılmayacaktır.Ayrıca sgk portalında 05.12.2011 tarihinde yayınlanan teşhis ve tanı kodları ile ilgili
   excel belgesi incelenerek ,ilaç raporlarında hangi teşhis ile hangi tanıların gelebileceği hbys’lere tanımlanmalıdır.

Versiyon   3.1.0
Yayınlanma Tarihi   28.11.2011
DeğiĢen Bölümler   - Malzeme bilgilerine KDV bilgisi eklendi. KDV 8 ya da 18 gönderilerek malzeme kdv oranı tesisin beyanına bırakıldı.(TEST
   ORTAMINDA)

Versiyon   3.1.0
Yayınlanma Tarihi   22.11.2011
DeğiĢen Bölümler   - SPAS’a geçmeyen illerde kapsam türün zorunlu olarak devam etmektedir. Stajyer avukatlar ile ilgili SPAS’a geçmeyen illerde
   sorunlar gelmektedir. SPAS’a geçmeyen illerde stajyer avukatlar için kapsam türü bilgisi “20” gönderilerek provizyon alınmalıdır.
   -Tedavisi yatarak devam eden hastaların kemik iligi doku bankalari’nda kemik iliği tedavisi görebilmesi için, kemik iligi doku
   bankası olarak tanımlı olan tesislerde Yatan takibe bağlı ayaktan kemik iliği tedavisi alabilmesi ve böylece bir tesiste yatarken
   kemik iligi doku bankası tesisi olan başka bir tesiste kemik iliği tedavisi görebilmesi sağlanmıştır.

Versiyon   3.1.0
Yayınlanma Tarihi   31.10.2011
DeğiĢen Bölümler   -Provizyon Tiplerine Doğal Afet(“D”) seçeneği eklendi.

Versiyon   3.1.0

Genel Sağlık Sigortası   6

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Yayınlanma Tarihi   25.10.2011
DeğiĢen Bölümler   -SPAS‟a geçen illerde 25.02.2011 tarihi sonrası Trafik kazası provizyonlarında GSS kapsamında olmayan kiĢilerede
   provizyon verilmeye baĢlanmıĢtır.

Versiyon   3.1.0
Yayınlanma Tarihi   24.10.2011
DeğiĢen Bölümler   -Provizyon servisinde trafik kazalarında plaka numarası dizisi alınmaya baĢlandı.(Test ortamı)

Versiyon   3.1.0
Yayınlanma Tarihi   19.10.2011
DeğiĢen Bölümler   -FaturalanmıĢ takibe bağlı uzayan yatıĢ takibi alınabilmesi sağlandı.(Daha önce faturalanmıĢ takibe bağlı
   komplikasyon takibi alarak faturalama iĢlemi yapma ile aynı yöntem izlenecek.)
   -Hizmet Kayıt Bilgilerine KanBilgisiDVO bilgisi eklendi. (Gerçek ortama ileride açıklanacak bir tarihte atılacak)
   -Malzeme bilgilerine lot,partiKodu,seriNumarası,sonKullanimTarihi alanları eklendi.( Gerçek ortama ileride
   açıklanacak bir tarihte atılacak)
   -ProvizyonCevapDVO da HastaBilgileri bilgisine devredilenKurum eklendi.( ġu an test ortamında gerçek ortama
   12.10.2011 tarihinde geçilecek.)

Versiyon   3.1.0
Yayınlanma Tarihi   08.08.2011
DeğiĢen Bölümler   Yardımcı ĠĢlemler web servisine katilimPayıUcreti metodu eklenmiĢtir.
   - Tesis kodu ve evrak referans numarası kullanılarak her bir takip numarasına ait katılım payı kesinti bilgilerine
   ulaĢmanızı sağlar.

Genel Sağlık Sigortası   7

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Versiyon   3.1.0
Yayınlanma Tarihi   20.06.2011
DeğiĢen Bölümler   26.07.2010 tarihindeki Organ nakli ile ilgili açıklamanın yanlış anlaşıldığı fark edilmiştir.

   SUT un 4.5.2. Organ, Doku ve Kök Hücre Nakli Tedavileri - 4.5.2.A- Organ nakli maddesinde ;

   “Kurum sağlık yardımlarından yararlandırılanlara organ veya doku nakline gerek görülmesi halinde,
   2238 sayılı “Organ ve Doku Alınması, Saklanması, Aşılanması ve Nakli Hakkında Kanun” hükümleri
   dikkate alınmak şartıyla, organ veya doku nakli tedavilerine ilişkin giderler ile verici
   durumundaki kişinin bu tedaviye ilişkin giderleri Kurum tarafından karşılanır.” denilmektedir.”

   Bu madde gereğince vericiye (donöre) ait işlemlerin MEDULA üzerinden faturalandırılabilmesi için;

   “Hasta Kabul” sürecinde “donorTCKimlikNo” alanı eklenmiştir. Bu alan dolu gönderildiğinde alıcının
   üzerinden donör takibinin alınması sağlanmaktadır. Alınan bu takip ile kaydedilen hizmetler donöre
   yapılan işlemleri tanımlamaktadır. Organ nakli yapılan kişi (alıcı) için provizyon alınırken
   “hastaTCKimlikNo” alanı dolu ”donorTCKimlikNo” alanı boş gönderilmelidir.

Versiyon   3.1.0
Yayınlanma Tarihi   16.06.2011
DeğiĢen Bölümler   -Test ortamında TBMM mensuplarının Kapsam bilgisi TBMM, TCK No ve Tarih bilgisi girerek müstehaklık durum sorgulaması yapabilmeleri
   sağlandı.
   - Test ortamında Devredilen Kurum bilgisine TBMM eklendi.

Versiyon   3.1.0
Yayınlanma Tarihi   30.05.2011

Genel Sağlık Sigortası   8

GSS Medula Web Servisleri Kullanım Kılavuzu   z

DeğiĢen Bölümler   -SSK lı çalıĢan hastaların provizyon alımında aynı zamanda gaziliği var ise provizyon gaziliği üzerinden verilip, sonuç mesajında
   0008-İşlem başarı ile sona erdi.3713 sayılı kanuna göre provizyon almıştır. 1005 sayılı kanuna göre provizyon almıştır. Notu
   dönülecektir.

Versiyon   3.1.0
Yayınlanma Tarihi   30.05.2011
DeğiĢen Bölümler   -31.05.2011 tarihi itibari ile Hizmet kayıt yatıĢ iĢlemlerine açıklama alanı eklenecek.

   -31.05.2011 tarihi itibari ile Özel durum alanına 9 : ” Yoğun bakımda paket iĢlem ödenmesi için gün doldurulmuĢtur” alanı eklenecek.

Versiyon   3.1.0
Yayınlanma Tarihi   18.04.2011
DeğiĢen Bölümler   -Tedavi Tipi bilgisine 17, Evde Bakım Hizmeti hizmeti alanı eklendi.Bu provizyon yalnızca günübirlik tedavilerde gelebilecek ve günübirlik
   tedavi ödeme kurallarına göre geri ödemeleri yapılacak.

Versiyon   3.1.0
Yayınlanma Tarihi   05.04.2011
DeğiĢen Bölümler   -Devredilen kurum bilgisine

   Üniversite Yabancı Uyruklu Öğrenciler 19

   Stajyer Avukat 20

   AİHM 24

   değerleri eklendi.

Genel Sağlık Sigortası   9

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Versiyon   3.1.0
Yayınlanma Tarihi   24.03.2011
DeğiĢen Bölümler   -Hizmet kayıt yatıĢ iĢlemlerine açıklama alanı eklendi.
   -YurtdıĢı sigortalı provizyonu ertelenmiĢtir.

Versiyon   3.1.0
Yayınlanma Tarihi   22.03.2011
DeğiĢen Bölümler   Tahhüt iĢlemlerine , hastane tarafından kiĢiye kaydedilen taahhütlerin numaralarının okunabilmesi için
   okuKisiDisTaahhut metodu eklenmiĢtir.

Versiyon   3.1.0
Yayınlanma Tarihi   11.03.2011
DeğiĢen Bölümler   1.) Test ortamında FaturaKayitIslemleri servisine faturaTutarOku metodu eklenmiĢtir. 15.03.2010 tarihinden itibaren
   production ortamına da eklenecektir.
   2.) faturaTutarOku metodu ile iĢlem tutarlarından emin olunduktan sonra faturaKayit metodu kullanılmalıdır,
   faturaIptal metodu 1 kez çağırılmaya izin verilecektir.
   3.)15.03.2011 tarihinden itibaren diĢ protez müstehaklık sorgulamalarının hastaneler tarafından yapılabilmesi için
   taahhüt servisi açılacaktır.
   4.) FTRRaporBilgisiDVO nesnesine tedaviTuru alanı eklenmiĢtir. Ayaktan veya Yatarak olduğu gönderilecektir.
   DeğiĢiklikler test ortamına aktarılmıĢtır. 18.03.2011 2010 tarihinden itibaren production ortamına da eklenecektir.

Genel Sağlık Sigortası   10

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Versiyon   3.1.0
Yayınlanma Tarihi   03.02.2011
DeğiĢen Bölümler   1- Katılım payı alınmayacak ICD10 kodu ile muayene iĢlemi faturalanacaksa, muayene iĢlemi altında özel durum
   alanında aĢağıdaki seçeneklerden birisi gönderilmelidir.
   6-Muayene katılım payından muaf olması için gerekli sağlık kurulu raporu var.
   8-Muayene katılım payından muaf olması için gerekli sağlık kurulu raporu yok.
   2- RaporEtkinMaddeDVO sınıfındaki kullanimDozBirim alanına aĢağdaki birimlerler eklenmiĢtir:
   9- Mikrolitre
   A- Bin Ünite
   B- Milyon Ünite

Versiyon   3.1.0
Yayınlanma Tarihi   13.01.2011
DeğiĢen Bölümler   RaporEtkinMaddeDVO sınıfındaki kullanimDozBirim alanına 8- Mikrogram eklenmiĢtir.

Versiyon   3.1.0
Yayınlanma Tarihi   30.12.2010
DeğiĢen Bölümler   Ġlaç rapor kayıt ederken etkin maddeler için ilaç kullanım doz bilgilerinin girilebilmesi için değiĢiklik yapılmıĢtır.
   DeğiĢiklikler RaporEtkinMaddeDVO da yapılmıĢtır. Tedavi Ģemasının zorunlu olduğu etkin maddelerde doz
   bilgilerinin girilmesi zorunludur. Diğer etkin maddelerde isteğe bağlıdır.
   Ġlaç rapor düzelt metodundan, rapora etkin madde ve ICD10 eklenebilmesi için IlacRaporDuzeltDVO da değiĢiklik
   yapılmıĢtır.

   Not: DeğiĢiklikler test ortamına aktarılmıĢtır. 06.01.2011 tarihinde gerçek ortama aktarılacaktır. Test
   ortamındaki etkin maddeler kurumumuz portalında 29.12.2010 tarihinde duyuruda bulunan etkin maddelerdir.
   Yardımcı iĢlemler servisi altındaki etkinMaddeleriOku metodu kullanılarak etkin maddeleri sisteminize

Genel Sağlık Sigortası   11

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   aktarabilirsiniz.

Versiyon   3.1.0
Yayınlanma Tarihi   28.12.2010
DeğiĢen Bölümler
   TahlilTipiVO’ya Kan gazları ve Glukoz tolerans testi için tahlil tipleri eklendi.

   ÖNEMLĠ NOT: Reçete verilmiĢ veya verilmemiĢ ilaç raporlarında sadece açıklama alanında değiĢiklik yapılacaksa,
   4.4 RAPOR BĠLGĠSĠ KAYIT METOTLARI altında 4.4.6 IlacRaporDuzelt Metodu kullanılarak raporun
   açıklama alanına ekleme yapılabilir. Eğer HBYS sisteminizde bu değiĢikliği yapabileceğiniz menü yoksa HBYS
   sisteminizin yazılımcıları ile görüĢünüz.

Versiyon   3.1.0
Yayınlanma Tarihi   17.12.2010
DeğiĢen Bölümler   Sistemde diĢ protezleri için taahhüt kaydı alınacaktır. Sistem devreye alındıktan sonra taahhüt kaydı olmaksızın diĢ protez giriĢi
   yapılamayacaktır. Yapılan değiĢiklikler;
    Hizmet kaydında DisBilgisiDVO değiĢti. Sayfa 41
    Taahhüt kayıt web servisi eklendi. Sayfa 105,106,107,108
    Taahhüt servisinin test eriĢim adresi eklendi. Sayfa 109

   Sistemin ne zaman devreye alınacağı ayrıca duyurulacaktır.

   Test ortamında istisnai hal provizyonu için aĢağıdaki eklemeler yapılmıĢtır.

   Kapsam türü:
   19- Acil Hal

   Provizyon tipi:
   C :Acil Hal

Genel Sağlık Sigortası   12

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   H :BulaĢıcı Hastalık
   R :KoruyucuSağlık
   L: Analık
   G :Afet SavaĢ Grev Lokavt
   U:Bakıma Muhtaç

Versiyon   3.1.0
Yayınlanma Tarihi   24.11.2010
DeğiĢen Bölümler   Ġlaç raporları kaydedilirken IlacTeshisBilgiDVO’da ICD10 kodu zorunluluğu kaldırılmıĢtır. IlacTeshisBilgiDVO ’da ki ICD10 kodu
   sayısı az gelmesi durumunda TaniBilgisiDVO kullanılabilir.
   Örnek 1

   IlacTeshisBilgiDVO
   teshisKodu   ICD10Kodu   baslangicTarihi   bitisTarihi
   20   A00   01.11.2010   01.12.2010
   21   A01   01.11.2010   01.12.2010
   22   A02   01.11.2010   01.12.2010

   TaniBilgisiDVO
   taniKodu
   A03
   A04

   Örnek 2

   IlacTeshisBilgiDVO
   teshisKodu   ICD10Kodu   baslangicTarihi   bitisTarihi
   20   01.11.2010   01.12.2010
   21   01.11.2010   01.12.2010
   22   01.11.2010   01.12.2010

Genel Sağlık Sigortası   13

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   TaniBilgisiDVO
   taniKodu
   A03
   A04

   Örnek 3

   IlacTeshisBilgiDVO
   teshisKodu   ICD10Kodu   baslangicTarihi   bitisTarihi
   20   A00   01.11.2010   01.12.2010
   21   01.11.2010   01.12.2010
   22   01.11.2010   01.12.2010

   TaniBilgisiDVO
   taniKodu
   A03
   A04

Versiyon   3.1.0
Yayınlanma Tarihi   04.11.2010
DeğiĢen Bölümler   ESWLTasBilgisiDVO’da tasLokalizasyonKodu alanında gönderilecebilecek seçeneklerden 1-Mesane kaldırıldı, 4-Böbrek eklendi.
   EtkinMaddeSUTKuraliDVO nesnesindeki teshisler String dizisi yerine TeshisDVO dizisi, branĢlar String disizi yerine BransListDVO
   dizisi gelecek Ģekilde değiĢtirildi.
   Not: Bu değiĢiklikler 04.11.2010 akĢamında gerçek ortama aktarılacaktır.

Versiyon   3.1.0
Yayınlanma Tarihi   19.10.2010
DeğiĢen Bölümler
   Kod   Adı
   47   07.01.3 - (Eski Kodu=07.03) Diabetes Insipitus

Genel Sağlık Sigortası   14

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   50   07.02.1 - (Eski Kodu=07.06) Diabetes Mellitus
   51   07.02.1.1 - (Eski Kodu=95.00) Tip I Diabetes Mellitusda strip kullanim raporu
   52   07.02.1.2 - (Eski Kodu=96.00) Insulin kullanan Tip II Diabetes Mellitusda strip kullanim raporu
   53   07.02.1.3 - (Eski Kodu=98.00) Gestasyonel diyabette strip kullanim raporu
   54   07.02.1.4 - (Eski Kodu=99.00) Sadace oral antidiyabetik kullanan Diabetus Mellitusda strip kullanim raporu
   244   07.02.1.5 - (01.04.2010 Öncesi rapor) Diabetes Mellitus
   246   07.02.1.6 - Diabetes Mellitus(Esatenid başlangıç raporu)
   247   07.02.1.7 - Diabetes Mellitus(Esatenid idame raporu)
   145   10.12.1 ---> Diabetik noropati

   Yukardaki teĢhis kodları ile ilaç raporu kaydedilebilmesi için hastaya ait en fazla 90 gün öncesine ait Diyabet takip formu olması lazım. Bu
   nedenle ilaç raporu kaydederken takip formu numarası gönderilebilmesi için IlacRaporDVO da takipFormuNo eklenmiĢtir. 01.11.2010
   tarihinde gerçek ortama aktarılacaktır.
   Not: Bu değiĢiklikler 19.10.2010 akĢamında test ortamına aktarılmıĢtır.

Versiyon   3.1.0
Yayınlanma Tarihi   14.10.2010
DeğiĢen Bölümler   - TahlilSonucDVO ve TetkikveRadyolojiBilgisiDVO’da sonuc alanının +,- ya da sayılsal olma zorunluluğu kaldırıldı.
   - FTRRaporBilgisiDVO nesnesindeki ftrVucutBolgesiKodu’na 11: Tüm Vücut Bölgesi eklenmiĢtir.
   -Yardımcı ĠĢlemler web servisine etkinMaddeleriOku ve teshisleriOku metodları eklenmiĢtir.

   Not: Bu değiĢiklikler 14.10.2010 akĢamında gerçek ortama aktarılacaktır.

Versiyon   3.1.0
Yayınlanma Tarihi   27.09.2010
DeğiĢen Bölümler   DiabetTakipFormuDVO ve DiabetTakipFormuKayitDVO’daki kanBasanci alanı kaldırıldı. sissistolikKanBasinci ve
   diyastolikKanBasinci alanları eklenmiştir. VKİ alanı değiştirilmiştir. VKİ’de vucüt kitle indeksi değeri tam
   olarak gönderilecektir. Örn:22.3

Genel Sağlık Sigortası   15

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   Not: 01.10.2010 tarihinde aşağıdaki değişiklikler gerçek ortamına
   aktarılacak.
   -ESWL işlemlerinin rapor ile gönderilmesi
   -Etkin Madde ile ilaç raporu kaydı
   -Diyabet Takip Formu kaydı.
   -Anomali fazla dişlerin kaydedilmesi
   - Tahlil işlemi kaydederken tetkik sonuçlarının da alınması (TahlilBilgisiDVO sınıfından sonuc ve birim alanları
   çıkarılmış onun yerine TahlilBilgisiDVO sınıfına TahlilSonucDVO[] dizisi eklenmiştir.)
   -Radyoloji işlemi kaydedilirken radyoloji sonucunun da alınması ( Sonuç alanı double olarak tanımlıydı String
   olarak değiştirildi)
   -Fatura kayıt sırasında tüm işlemler için kdv hariç fiyat gönderilmesi
   -Radyoloji ve Diğer işlemlerde kesi bilgisi alınmaya başlanacak
   -Sigortalının son adli vaka,trafik kazası ve iş kazası bilgileri provizyon cevap esnasında SigortaliAdliGecmisi
   arrayi olarak dönecek.

Versiyon   3.1.0
Yayınlanma Tarihi   26.08.2010
DeğiĢen Bölümler   Muayene katılım payı alınmayacak tanılarda muayene katılım payının alınmaması için Muayene bilgisinde ozel durum
   alanında “6: Muayene katılım payından muaf olması için gerekli sağlık kurulu raporu vardır.” gönderilerek beyan
   edilmelidir.

Genel Sağlık Sigortası   16

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Versiyon   3.1.0
Yayınlanma Tarihi   15.07.2010
DeğiĢen Bölümler   ProvizyonCevapDVO‟ya SigortaliAdliGecmisDVO[] eklendi.Sigortalıya en son alınan Adli Vaka, Trafik Kazası ve ĠĢ Kazası provizyon
   bilgilerinin dönmesi sağlandı.

Versiyon   3.1.0
Yayınlanma Tarihi   09.07.2010
DeğiĢen Bölümler   DiabetTakipFormuKayitDVO‟da tanılar ICD10 olarak gönderilecek. Listede olmayan hastalıklar içinde digerHastalikTaniKodu alanından
   ICD10 kodu gönderilecek.
   DiabetTakipFormuKayitDVO‟ya glukoMetre, insulinPompasi, insulinPompasiVerTarihi ve insulinPompasiDegTarihi alanları eklendi.
   TakipFormuHastalikDVO‟ya aĢağıdaki hastalıklar eklenmiĢtir.
   12: Hiperkolesterolemi
   13: Hiperlipidemi

Genel Sağlık Sigortası   17

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Versiyon   3.1.0
Yayınlanma Tarihi   01.07.2010
DeğiĢen Bölümler   ESWL iĢlemlerinde rapor kontrolü yapılacaktır. Bu nedenle ESWL raporlarının kaydedilebilmesi için
   ESWLRaporBilgisiDVO da değiĢiklikler yapılmıĢtır.

   Ġlaç raporları kaydedilirken Etkin Madde kodu ile birlikte kaydedilecektir. Etkin Madde kodları kurumumuz sitesinde
   ayrıca duyurulmuĢtur. IlacRaporDVO‟ya RaporEtkinMaddeDVO eklenmiĢtir. RaporDVO‟ya IlacTeshisBilgiDVO
   eklenmiĢtir. Ġlaç raporları kaydedilirken TeshisBilgisiDVO ve TaniBilgisiDVO yerine IlacTeshisBilgiDVO
   kullanılacaktır.

   Ġlaç raporlarındaki etkin maddeler için SUT kurallarının okunabileceği Yardımcı iĢlemler web servisi altındaki
   etkinMaddeSutKuraliGetir metodu geliĢtirilmiĢtir.

   Diabetes Mellitus hastaları için takip formu Medula Sistemine kaydedilecektir. Takip Formu kayıt,okuma ve silme
   metotları 4.6 -Takip Formu Kayıt Metotları baĢlığı altında bulunmaktadır.

   Hizmet kayıttaki diĢ iĢlemleri kaydedilirken alt ve üst çenin sağ ve sol tarafı için birer tane diĢ hizmeti
   kaydedilebilmesi için DisBilgisiDVO da değiĢiklik yapılmıĢtır. DisBilgisiDVO‟a sagAltCeneAnomaliDis,
   sagUstCeneAnomaliDis, solAltCeneAnomaliDis ve solUstCeneAnomaliDis eklenmiĢtir.

   ProvizyonGirisDVO da test ortamında yakinlikKodu alanı eklenmiĢtir.YurtdıĢı sigortalı provizyonu için bu alan
   kullanılacaktır.

   TahlilBilgisiDVO sınıfına sonuc ve birim alanları eklenmiĢtir. Sonuç alanı tahlil bilgisinin sonuç değeri için
   kullanılırken, birim alanı da sonuc alanının birimini tutmak için kullanılır.

   TetkikveRadyolojiBilgisiDVO sınıfına sonuc, birim ve aciklama alanları eklenmiĢtir. Sonuç alanı tetkik ve radyoloji
   bilgisinin sonuç değeri için kullanılırken, birim alanı da sonuc alanının birimini tutmak için kullanılır. Açıklama da
   istenirse radyolojik tetkike ait 200 karakterlik açıklama yapmak için oluĢturulmuĢtur.

Genel Sağlık Sigortası   18

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   HizmetDetayDVO‟daki epikriz özet bilgisi için kullanılan aciklama alanı da 255 karakterden 1000 karaktere
   çıkarılmıĢtır. Örnekleme sonunda artık epikriz rapor özeti çıktısı alınabilecek ve bu 1000 karakterlik alan da bu çıktıda
   görüntülenebilecektir.

   Not: Bu değiĢiklikler test sunucusunda yapılmıĢtır. HBYS sistemlerinde gerekli değiĢiklikleri yapabilmek için
   test servislerini kullanınız.
   Gerçek ortamdaki sağlık tesis bilgileri (sözleĢme,doktor,vs.) test ortamına aktarılmıĢtır. Test ortamındaki tesis
   muayene kullanıcılarının Ģifreleri 123456 olarak değiĢtirilmiĢtir. Tesislerin Ģifrelerini değiĢtirmeleri
   gerekmektedir.

Versiyon   3.1.0
Yayınlanma Tarihi   02.04.2010
DeğiĢen Bölümler   Yardımcı ĠĢlemler web servisine kesintiYapilanIslemler metodu eklenmiĢtir.
   - Tesis kodu ve evrak referans numarası kullanılarak evrak referans numarasına ait katılım payı kesintileri ve inceleme
   birimi tarafından yapılmıĢ kesinti bilgilerine ulaĢmanızı sağlar.

Versiyon   3.1.0
Yayınlanma Tarihi   29.03.2010
DeğiĢen Bölümler   Provizyon tipi alanına K: Kurum Sevki alanı eklendi.( Sut‟un 4.2.B-14 maddesine bakınız. )
   Takip tipi alanına S: Kurum Sevkli Kontrol Muayenesi alanı eklendi. (Sut‟un 4.2.1.B-2 maddesine bakınız.)
   AmeliyatveGirisimBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.
   DigerIslemBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.
   DisBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.

Genel Sağlık Sigortası   19

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   HastaYatisBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.
   IlacBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.
   KonsultasyonBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.
   MalzemeBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.
   MuayeneBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.
   TahlilBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.
   TaniBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.
   TetkikveRadyolojiBilgisiDVO sınıfına “ozelDurum” String alanı eklendi.
   DeğiĢiklikler 01.04.2010 tarihinden itibaren geçerli olacaktır.
   Rf ajan bedelleri iĢleme dahil edildiği için Rf seçeneği kaldırılmıĢtır.
   Kurum sevkli(Sgk ilgili birimlerince sevk edilen) iĢlemler %100 örneklenecektir.
   Yenidoğan takibini bebeğin kendisiyle devam etmek için yeni doğan takibine bağlı takip alırken bebeğin tc‟si,
   devredilen kurum ve sigortali türü bilgisi ile provizyon alınır.Diğer durumlarda bağlı takip alırken tc göndermeyin.

Versiyon   3.0.2
Yayınlanma Tarihi   03.03.2010
DeğiĢen Bölümler   Yeni Medula V3 gerçek ortam web servis URL adresleri ;
   (Eski adresler 29.03.2010 tarihine kadar geçerlidir)
   Hasta Kabul Süreci:
   • https://medula.sgk.gov.tr/medulaws/services/HastaKabulIslemleri/wsdl/HastaKabulIslemleri.wsdl
   Hizmet Kayıt Süreci:
   • https://medula.sgk.gov.tr/medulaws/services/HizmetKayitIslemleri/wsdl/HizmetKayitIslemleri.wsdl
   Faturalama Süreci:
   • https://medula.sgk.gov.tr/medulaws/services/FaturaKayitIslemleri/wsdl/FaturaKayitIslemleri.wsdl
   Yan Süreçler:
   Rapor Bilgisi Kayıt :

Genel Sağlık Sigortası   20

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   • https://medula.sgk.gov.tr/medulaws/services/RaporIslemleri/wsdl/RaporIslemleri.wsdl
   Yardımcı web servisler :
   • https://medula.sgk.gov.tr/medulaws/services/YardimciIslemler/wsdl/YardimciIslemler.wsdl

Versiyon   3.0.2
Yayınlanma Tarihi   28.01.2010
DeğiĢen Bölümler   Yardımcı ĠĢlemler web servisine getOrneklenmisTakipler metodu eklenmiĢtir.

Versiyon   3.0.2
Yayınlanma Tarihi   20.08.2009
DeğiĢen Bölümler   RaporKaydet sürecindeki RaporGirisDVO değiĢtirildi.
   Not1: ESWT ve FTR iĢlemleri için Rapor zorunlu hale getirildi. FTR ve ESWT raporlarının süresi 1 yıldır.
   Aynı vücut bölgesi için 1 yıl içinde sadece 1 tane ESWT veya FTR raporu alınabilir. 1 kiĢi 1 yıl içinde farklı
   vücüt bölgelerinden toplamda en fazla 2 tane ESWT veya FTR raporu alabilir.

   Rapor sürecine iki tane metod eklendi.
   -raporBilgisiBulRaporTakipNodan: Rapor takip numarası ile rapor bilgilerine ulaĢmanızı sağlar.
   -raporBilgisiBulTCKimlikNodan : TC kimlik numarası ile belirli rapor türündeki raporların bilgilerine ulaĢmanızı
   sağlar.

   Not2 : 01.09.2009 tarihinde bu değiĢiklikler gerçek ortama aktarılacaktır. Medula V3 gerçek ve test ortamı
   URL adresleri klavuzun sonunda yer alan sıkça sorulan sorular bölümünde yer almaktadır.

Genel Sağlık Sigortası   21

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Versiyon   3.0.1
Yayınlanma Tarihi   06.07.2009
DeğiĢen Bölümler   18 yaĢ altı için provizyon isteklerinde medula sistemi provizyon iĢleminin yanı sıra hata kodu olarak 9000 ve uyarı
   mesajı olarak da “Provizyon sorgulamasını yaptığınız çocuğun ana yada babasına ait TC kimlik numarası adı, soyadı,
   ve ikametgah adresi bilgileri ile GSS tescili için mahalinizdeki SGK Ġl/Merkez Müdürlüğüne baĢvurması için
   yönlendiriniz!” Ģeklinde bir uyarı mesajı dönecektir.Sorgulama sonucunda provizyon iĢlemi gerçekleĢtirilecek olup
   yine takip no dönecektir, 9000 hata kodu hata olarak değerlendirilmemelidir. Uyarı mesajı olarak algılanıp saglık
   hizmeti alan kiĢiye mesajda belirtildiği üzere yönlendirme iĢlemi yapılmalıdır.

Versiyon   3.0.1
Yayınlanma Tarihi   21.05.2009
DeğiĢen Bölümler   *updateTedaviTipiOnkoloji metodu çıkarıldı. updateTedaviTipi metodu eklendi.
   *updateProvizyonTipi metodu eklendi.
   *HastaYatisOkuCevapDVO‟ya yeni doğan tarih,yeni doğan çocuk sıra no ve donör TCK alanları eklendi.
   *HizmetOkuCevapDVO içinde HizmetDVO‟ya odemeSorguDurum alanı eklendi.
   *TakipDVO‟ya yeni doğan tarih ve yeni doğan çocuk sıra no alanları eklendi.

   Not: Hasta yatıĢı kapatıldıktan sonra paket iĢlem girilemiyordu.Eğer yatıĢ kapatıldıktan sonra 15 gün içerisinde
   ayaktan ilk takip alınmamıĢsa ya da baĢka ayaktan üzerinden bağlı ayaktan takip alınmamıĢsa yani ameliyat sonrası 15
   gün kontrol muayenesi kuralını ihlal edecek bir takip alınmamıĢsa sistem yatıĢı kapatılmıĢ yatan takibine paket iĢlem
   girmeye izin verecektir.

Versiyon   3.0
Yayınlanma Tarihi   27.03.2009
DeğiĢen Bölümler   *updateTedaviTipiOnkoloji metodu eklendi.

Genel Sağlık Sigortası   22

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   Not : Medula V3 gerçek ortam URL adresleri klavuzun sonunda yer alan sıkça sorulan sorular bölümünde yer
   almaktadır.

Versiyon   3.0
Yayınlanma Tarihi   20.02.2009
DeğiĢen Bölümler    TakipAra metodunun giriĢ ve çıkıĢ parametrelerinin içeriği değiĢmiĢtir.
    TakipDVO „ya sevkDurumu alanı eklendi.
    HastaBilgileriDVO „ya sigortaliTuru alanı eklendi.
    Tedavi Tipi alanına 16 : ESWT değeri eklendi.
    HizmetOkuGirisDVO „ ya hizmetSunucuRefNolari parametresi eklenmiĢitir.

Versiyon   3.0
Yayınlanma Tarihi   02.02.2009
DeğiĢen Bölümler   * Sevk Bildir metodu eklendi.
   * Takip tipi alanına
   Y : Yoğun Bakım
   P : Hizmetin Ġptal Olması veya Yarım Kalması
   eklendi.
   * Tedavi Tipi alanına 15 : Plazmaferez Tedavisi değeri eklendi.
   * HastaBilgileriDVO dan sosyalGuvenlikNo, karneNo, yakinlikKodu bilgileri çıkarılmıĢtır.
   * HastaCıkısCevapDVO ‟ya yatisBaslangicTarihi, yatisBitisTarihi alanları eklenmiĢtir.
   * HastaCikisIptal metodunun giriş parametresi HastaCikisIptalDVO olarak değişmiştir.
   * HastaYatışOkuCevapDVO aynı hasta basvurusuna birden fazla yatış kaydı olabilecek durumlar
   için güncellenmiştir.
   * FaturaGirisDVO ve FaturaCevapDVO „ya faturaRefNo alanı eklenmiĢtir.
   * Takip oku metodunda TakipDVO „ya faturaTeslimNo alanı eklenmiĢtir.

Genel Sağlık Sigortası   23

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Versiyon   3.0
Yayınlanma Tarihi   26.12.2008
DeğiĢen Bölümler   Kalvuz da hatalı ve eksik bilgiler düzeltilmiĢtir. Düzeltilen bölümler sarı renkle gösterilmiĢtir.

Giriş
GSS Medula Sistemi‟nin üçüncü versiyonu, 1 Aralık 2008 tarihinde GSS Yönetmelik çalıĢmalarına paralel olarak geliĢtirilmiĢtir. Sistem, Sağlık
Bakanlığı hastaneleri, Üniversite hastaneleri, özel hastaneler ve tanı/tedavi kuruluĢları tarafından kullanılacaktır.
Bu doküman, GSS Web Servisleri‟nin adaptasyonunu yapacak olan yazılım firmaları ve diğer ilgililer için kullanım kılavuzu niteliği
taĢımaktadır. Web Servisleri metotları, bu metotların giriĢ (input) ve çıkıĢ (output) parametreleri, dokümanda detaylı olarak açıklanmaktadır.
Sistemin iĢleyiĢi ve süreçler hakkında detaylı bilgi ise Genel Bilgilendirme dokümanından bulunmaktadır.
Doküman, sırasıyla
      genel bilgiler,
      kullanıcı adı ve Ģifreler,
      süreçler ve metotları,
      metot detay açıklamaları
bölümlerini içermektedir.

1   Genel Bilgiler
GSS Medula Sistemi, Java Teknolojileri ile hazırlanmıĢ olup, IBM WebSphere Application Server üzerinde sunulmaktadır.
Hastane yazılımlarında, üçüncü versiyonuna adaptasyon çalıĢmalarının yapılabilmesi için sistem, ilk olarak GSS test ortamında sunulacaktır.
GSS tarafından açıklanacak olan ikinci bir tarihte ise üçüncü versiyon gerçek ortama aktarılacak, aynı anda ikinci versiyon durdurulacaktır.

Genel Sağlık Sigortası   24

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Ġkinci versiyonu halen kullanmakta olan sağlık tesisleri, üçüncü versiyon gerçek ortama aktarılana kadar ikinci versiyonu kullanmaya devam
edecektir. Bu tesislerimiz, üçüncü versiyon için adaptasyon çalıĢmalarına baĢlamalı ve GSS tarafından ilan edilen tarihte üçüncü versiyona
geçmelidir. Web servilerinin test ve gerçek ortam URL adresleri Sıkça Sorulan Sorular bölümünde verilmektedir.

   Süreç Açıklamaları
Yeni versiyonda, sağlık tesislerince iĢletilecek üç ana, bir yan süreç bulunmaktadır. Ana süreçler:
      Hasta Kabul Süreci
      Hizmet Kayıt Süreci
      Fatura Kayıt Süreci
      Yan süreçler ise aĢağıdaki gibidir:
   o Rapor Bilgisi Kayıt
   o Yardımcı Servisler

BaĢhekim veya sağlık tesisi yöneticisi tarafından iĢletilecek son süreç ise
      Dönem sonlandırma ve evrak üst yazısının (dilekçe) oluĢturulmasıdır.

Genel Sağlık Sigortası   25

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   GSS Sağlık Sistemi
   Web Servisleri   Web Uygulaması

   • Hasta Kabul
   • Hizmet Kayıt   • Dönem Sonlandırma
   • Fatura Bilgisi Kayıt   • Üst yazı oluşturma
   • Rapor Bilgisi Kayıt

   Hastane Şifresi   Başhekim Şifresi

   ġema 1- GSS Sağlık Ödeme Sistemi (Medula) Üçüncü Versiyonu

   HBYS   Başhekim / Hastane Yöneticisi
2   Kullanıcı Adı ve Şifreler
GSS Medula sistemi, sağlık tesislerine iki ayrı ara yüz (interface) sunmaktadır:
      Sistemsel entegrasyonu sağlamak ve ana/yan süreçleri iĢletmek için web servisleri,
      BaĢhekim veya yönetici tarafından kullanılacak ve dönem sonlandırma/evrak üst yazısı oluĢturmak için kullanılacak web uygulaması.
Web servislerine, GSS tarafından her sağlık tesisine bir adet olmak üzere verilecek olan kullanıcı adı ve Ģifre ile ulaĢılabilirken, web
uygulamasına eriĢecek baĢhekim veya yöneticiler için GSS sisteminde kiĢisel kullanıcı adı ve Ģifre oluĢturulacaktır. Özetle, GSS Medula
Sistemi‟nde her sağlık tesisinin iki adet kullanıcı adı ve Ģifresi bulunacaktır:
      Tesis ġifresi: Web servisleri tarafından kullanılmak üzere
      Yönetici ġifresi: BaĢhekim veya yönetici tarafından web uygulamasında kullanılmak üzere

Genel Sağlık Sigortası   26

GSS Medula Web Servisleri Kullanım Kılavuzu   z

2.1   Web Servislerinde Şifre Gönderilmesi
Web servislerinde HTTP Basic Authentication yöntemi kullanılmaktadır. Bunun için web servis isteklerinde (request), tesis kullanıcı adı ve
Ģifresi HTTP Header içinde GSS sunucusuna gönderilmelidir. Web servisleri teknolojisi ile oturum (session) bilgisini muhafaza etmenin henüz
standart bir yolu olmadığı için, kullanıcı adı ve Ģifrenin her SOAP isteminde (request) gönderilmesi gerekmektedir.

2.2   Yönetici Şifresi ve Web Uygulaması
Yönetici Ģifresi ile girilen GSS web uygulamasında, baĢhekim veya yöneticiler aĢağıdaki iĢlemleri yapabileceklerdir:
    Dönem sonlandırma
    Evrak üst yazısı oluĢturma
    Ödemeleri takip edebilme
Web uygulamasının URL adresi Sıkça Sorulan Sorular bölümünde açıklanmaktadır.

3   Süreçler ve Metotları
Bu bölümde, GSS Medula süreçlerini iĢletebilmek için kullanılacak web servis metotları açıklanmaktadır. Süreçlerin iĢletilmesinde yapılan
hataların sağlık tesisleri tarafından düzeltilebilmesi amacıyla ana metotlar için düzeltme ve silme fonksiyonları eklenmiĢtir. Web servis metotları
aĢağıdaki gibidir:

   Hasta Kabul
      HastaKabul
      HastaKabulOku
      HastaKabulIptal
      HastaCikisKayit
      HastaCikisIptal
      HastaYatisOku
      BasvuruAltindakiTakipleriOku
      SevkBildir
      UpdateTedaviTipi
      UpdateProvizyonTipi

Genel Sağlık Sigortası   27

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   Hizmet Kayıt
      HizmetKayit
      HizmetKaydiOku
      HizmetKaydiIptal

   Fatura Kayıt
      FaturaKayit
      FaturaOku
      FaturaIptal
      FaturaTutarOku

3.1   Hasta Kabul Süreci ve Metodları
   Sağlık hizmeti alan kiĢinin sağlık hizmet sunucusuna baĢvurması ile baĢlayan süreçtir. Bu süreçte sağlık hizmeti alacak kiĢinin bilgileri ile
   tesisin bilgileri alınarak kiĢiye sağlık hizmetinin verilip verilmeyeceğinin kontrolü yani müstehaklık sorgulaması ve tesisin SGK kurumu ile
   anlaĢmalı olup olmadığının kontrolleri yapılarak Hasta için bir HastaBaĢvuruNo ve bu numara ile iliĢkili bir takip numarası üretilir. Sağlık
   hizmet sunucusunda verilen hizmetler bu takip numarası ile takip edilir. Sağlık hizmet sunucusunda hastanın tedavisi boyunca aynı
   HastaBaĢvuruNo‟suna bağlı aynı veya faklı branĢlarda birden fazla takip verilebilir bu takipler birbiri ile iliĢkilidirler, verilen hizmetler bu
   takip numaraları aracılığıyla takip edilir.

   Metot Adı   Açıklama
 HastaKabul   Bu metodumuz hasta kabul iĢlemleri için oluĢturulmuĢ bir metoddur. Metodumuz aldığı parametrelerin
   geçerliliğini kontrol edip gönderilen parametrelere göre özel durumlar varsa onların kontrolü yapıldıktan
   sonra sağlık hizmeti alacak kiĢiye sağlık hizmetinin verilip verilmeyeceğinin kontrolü yani müstehaklık
   sorgulaması ve tesisin SGK kurumu ile anlaĢmalı olup olmadığının kontrolleri yapılarak hasta için bir
   HastaBaĢvuruNo ve bu numara ile iliĢkili bir takip numarası üretilir verilen hizmetler bu takip numarası
   ile takip edilir. Hasta kabul metodunda yenilik olarak iliĢkili takip alma mantığı getirilmiĢtir. GiriĢ
   objesinde göreceğiniz üzere takip no alanı bu iĢ için kullanılacaktır.Ġlk takip alıĢlarda bu alan boĢ

Genel Sağlık Sigortası   28

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   gönderilecektir. Daha sonra bağlı takip alma isteklerinde bu alana üzerinden yeni bir takip alınmak istenen
   ilk takibin numarası gönderilecektir. Örneğin hastaya ilk takip olarak ayaktan bir takip alınmıĢ olsun hasta
   yatıĢa geçirildiğinde yatan takibi alınırken takip no alanına ayaktan takibin numarası gönderilmelidir.
   Sistem hangi durumda ilk hangi durumda bağlı takip alınması gerektiğini ve bağlı takibin ne olması
   gerektiğini uyarı mesajları ile yönlendirecektir.
 HastaKabulOku   HastaKabulOku metodumuz sağlık tesisine ait gönderilen takip numarasından sisteme kaydedilmiĢ olan
   hasta kabul bilgilerini okumak için kullanılacaktır.
 HastaCikisKayit   Yeni versiyonda hasta yatıĢ ve çıkıĢ bilgileri online olarak alınacaktır.Hastaya bir yatan takibi alındığında
   ilk yatan takibinin takip tarihi ile sistem tarafından otomatik bir yatıĢ baĢlangıcı yapılacaktır.Hasta taburcu
   edildiğinde bu metod kullanılarak hasta çıkıĢ tarihi kaydedilmelidir.
 HastaCikisIptal   Bu metodumuz hatalı girilmiĢ olan hasta çıkıĢları iptal edebilmek için oluĢturulmuĢtur. Girilen bilgilere
   göre hasta yatıĢ kaydı bulunur ve bu kaydın hasta çıkıĢ tarihi iptal edilir.
 HastaKabulIptal   Bu metodumuz hasta kabulleri iptal edebilmek için oluĢturulmuĢtur. Gönderilen takip numarasına ait
   hasta kabul bilgileri gerekli kontroller yapıldıktan sonra silinir. Fatura kaydı oluĢturulmuĢ bir takip
   silinemez öncelikle fatura kaydı silinmelidir. Takip silindiğinde o takip için hizmet kaydı ile girilmiĢ olan
   ödeme sorgusu ve buna bağlı hizmetleride otomatik olarak silinecektir.
 HastaYatisOku   Bu metodumuz hasta yatıĢ kaydını okumak için kullanılacaktır.
 BasvuruTakipOku   Bu metodumuz hastaya ait olan HastaBasvuruNo ile iliĢkili tüm takipleri okumak için kullanılacaktır.
 SevkBildir   Hastaya ayaktan takip alındığında ayaktan aynı branĢtan 10 gün içeresinde baĢka bir tesis aynı hastaya
   takip alabilmesi için ancak ilk tesisin ayaktan takip üzerinden sevk bildiriminde buluması ve diğer tesisin
   sevk bildirimi yapılmıĢ olan takip üzerinden bağlı takip alması gerekir. Sevk Bildirimi yapılmaz ise baĢka
   tesiste o hastaya 10 gün içerisinde aynı branĢtan takip verilmez.
 UpdateTedaviTipi   Bu metodumuz takibin ödeme sorgusu yapılmamıĢ, takibe ait iĢlem gönderilmemiĢ ise takibin tedavi
   tipini değiĢtirmek için kullanılır. Normal den diğer uygun olan tedavi tiplerine dönüĢüm yapar.
 UpdateProvizyonTipi   Bu metodumuz takibin ödeme sorgusu yapılmamıĢ, takibe ait iĢlem gönderilmemiĢ ise takibin provizyon
   tipini değiĢtirmek için kullanılır. Provizyon tipi N: Normal‟den I : ĠĢ kazası , A : Acil , T : Trafik
   kazası ,V : Adli Vaka , M : Meslek hastalığına değiĢtirilebilir.

Genel Sağlık Sigortası   29

GSS Medula Web Servisleri Kullanım Kılavuzu   z

3.2   Hizmet Kayıt Süreci ve Metotları
   Bu süreç sağlık hizmet sunucusu tarafından sağlık yardımından yararlanan kiĢiye verilen hizmetlerin MEDULA sistemine kaydedildiği
süreçtir. Ġlk hasta kabul sürecinde hasta için alınan Hasta BaĢvuru No ve Takip numarası üzerinden iĢlemler kaydedilecektir. Hazırlanacak yapı
ile iĢlemlerin hastaya yapılıp yapılamayacağına dair tüm kontroller yapılarak iĢlem kaydı alınacaktır bu aĢamada bir hata var ise cevap online
olarak karĢı tarafa bildirilecektir. Tedavi süresince yapılan iĢlemler takip numarası üzerinden kontrollü iĢlemler için iĢlem yapılmadan önce veya
günlük yada belirli aralıklarla veya tedavi bitiminde topluca gönderilebilecektir. Bazı büyük hastanelerde hastaya verilen hizmetlerin çok olması
ve bunların topluca tek seferde gönderilmeye çalıĢılması hem kendilerinin hem de sistemin performansını kötü etkilemekte çoğu zaman
yoğunluktan zaman aĢımına uğrayarak kayıt gerçekleĢtirilememektedir, yeni yapı ile parçalı gönderilmesi sağlanarak bu tür sorunlar ortadan
kalkacaktır. Yine EK8 ve EK9 yer alan güne, tedaviye veya hastaya bağlı maksimum adet sınırlamaları olan iĢlemler için tesisin kendisi
tarafından yapılıp yapılamayacağını öğrenebileceği bir yapı bu sürecin metodları kullanılarak gerçekleĢtirilmiĢ olacaktır.

   Metot Adı   Açıklama
 HizmetKayit   HizmetKayit metodumuz yapılan hizmetleri sisteme kaydetmek için tasarlanmıĢtır. Bu metodumuz birçok
   parametre almaktadır. Bu parametreler; Hasta Basvuru No, Takip No, Sağlık Tesisi Kodu, Tanı Bilgileri,
   Muayene Bilgileri, Konsultasyon Bilgileri, var ise DiĢ Bilgileri, var ise YatıĢ Bilgileri, var ise Diğer iĢlem
   Bilgileri, var ise Malzeme Bilgileri, var ise Ameliyat ve Girisim Bilgileri, var ise Tetkik ve Radyoloji
   Bilgileri, var ise Tahlil Bilgileri, var ise Ġlaç Bilgileri. Gönderilen parametrelerin gerekli incelemelerden
   geçirildikten sonra veritabanına hizmetiniz kaydedilir. ĠĢlemlerin hastaya yapılıp yapılamayacağına dair
   tüm kontroller bu aĢamada yapılarak iĢlem kaydı alınır bu aĢamada bir hata var ise cevap online olarak
   karĢı tarafa bildirilir.
 HizmetKaydiOku   Bu metodumuz hizmet kayıtlarının bilgilerine ulaĢabilmek için oluĢturulmuĢtur. Üç adet parametre alır.
   Bunlar sağlık tesisi kodu, takip numarası, ve opsiyonel olarak iĢlem sıra numaraları. ĠĢlem sıra numarası
   gönderilmemiĢse gönderilen takip numarasına ait bütün iĢlem bilgileri çekilir. GönderilmiĢ ise sadece o
   iĢlemlerin bilgileri çekilir. Diğer web servis metodları gibi bu metodumuz da girilen parametrelerin
   geçerliliğini kontrol eder. Hatasız olarak devam ederse bu metodumuz,ilgili hizmet kaydın bilgilerini geri
   döner.

Genel Sağlık Sigortası   30

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 HizmetKaydiIptal   Bu metodumuz istenilen hizmet kayıtlarının bilgilerini silebilmek için oluĢturulmuĢtur. Üç adet parametre
   alır. Bunlar sağlık tesisi kodu, takip numarası, ve opsiyonel olarak iĢlem sıra numaraları. ĠĢlem sıra
   numarası gönderilmemiĢse gönderilen takip numarasına ait bütün iĢlem bilgileri ve ödeme sorgu kaydı
   silinir. GönderilmiĢ ise sadece o iĢlemlerin bilgileri silinir. Diğer web servis metodları gibi bu metodumuz
   da girilen parametrelerin geçerliliğini kontrol eder. Hatasız olarak devam ederse bu metodumuz, ilgili
   hizmet kaydın bilgilerini siler.

3.3   Fatura Kayıt Süreci ve Metotları
   Bu süreç iki numaralı Hizmet Kayıt Sürecinde tedavi boyunca yapılmıĢ ve kaydedilmiĢ iĢlemlerin faturalanmasının gerçekleĢtirileceği
süreçtir. Hasta BaĢvuru numarasına bağlı olan o tedavi boyunca alınmıĢ faturalanmamıĢ tüm iliĢkili takipler faturalamaya birlikte
gönderilecektir. Böylelikle tedavi boyunca yapılmıĢ tüm iĢlemler aynı döneme faturalanması sağlanacak , değerlendirilmesi birlikte yapılacak ve
o tedavinin tüm aĢamaları gösterilebilecektir. Bu süreçte iliĢkili tüm takipler değerlendirilerek gönderilmiĢ olan tüm iĢlemlerin ve takiplerin
fiyatlanması online gerçekleĢtirilecektir ve hastanın o tedavisi için bir fatura kaydı oluĢturularak toplam fatura fiyatı tesislere dönülecektir. Eğer
hastanın yatıĢı varsa hasta yatıĢı kapatılmadan o tedaviyle iliĢkili hiçbir takip faturalanamıyacaktır. FaturalanmıĢ bir yatıĢ aralığına geriye dönük
aynı veya farklı tesis de hiçbir takip verilmeyecektir.

   Metot Adı   Açıklama
 FaturaKayit   Bu metod fatura kaydetmek için oluĢturulmuĢtur. Hasta BaĢvuru numarasına bağlı olan o tedavi boyunca
   alınmıĢ tüm iliĢkili takipler faturalamaya birlikte gönderilecektir. Tüm takipler değerlendirilerek
   gönderilmiĢ olan tüm iĢlemlerin ve takiplerin fiyatlanması online gerçekleĢtirilecektir ve hastanın o
   tedavisi için bir fatura kaydı oluĢturularak toplam fatura fiyatı fatura bilgileri ile birlikte tesislere
   dönülecektir.
 FaturaKaydiOku   Bu metod bir faturaya ait bilgileri okumak için kullanılacaktır.
 FaturaKaydiIptal   Bu metod faturayı iptal etmek için oluĢturulmuĢtur. Gönderilen parametrelerin geçerliliği kontrol
   edildikten sonra gönderilen FaturaTeslimNo ları ile ilgili faturalar gerekli güncellemeler yapılarak iptal
   edilir.

Genel Sağlık Sigortası   31

GSS Medula Web Servisleri Kullanım Kılavuzu   z

4   Web Servis Metotları Detay Açıklamaları
Bu bölümde, GSS Sağlık Ödeme Sistemi web servis metotlarının giriĢ (input) ve çıkıĢ (output) parametreleri açıklanmaktadır.

4.1   Hasta Kabul Metotları
4.1.1 HastaKabul Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 HastaKabul   ProvizyonGirisDVO (bkz. Tablo 4.1.1.a)   ProvizyonCevapDVO (bkz. Tablo 4.1.1.b)

Tablo – 4.1.1.a: ProvizyonGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 saglikTesisKodu   Tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 hastaTCKimlikNo   Hastanın TC Kimlik   String   11   Evet *   Hastanın TC Kimlik numarası.
   Numarası
   Not : Takip No alanı dolu iken bu bilginin gönderilmesi
   zorunlu değildir. Gönderilen takip deki bilgi esas alınır.
 sigortaliTuru   Sigortalı Türü   String   1   Evet *   Sigortalının çalıĢan, emekli gibi türünü bildiren alandır.

   Kullanılacak Kodlar:
   1 : ÇalıĢan
   2 : Emekli
   3 : SSK Kurum Personeli
   4 : Diğer

   Not : Takip No alanı dolu iken bu bilginin gönderilmesi
   zorunlu değildir. Gönderilen takip deki bilgi esas alınır.
 bransKodu   BranĢ Kodu   String   4   Evet   Hizmetin verildiği branĢın kodu

Genel Sağlık Sigortası   32

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 devredilenKurum   Hastanın devredilen   String   1   Evet *   Sosyal güvenlik kurumları, SGK adı altında birleĢmeden
   kurumu   önce hastanın hangi güvenlik kurumuna bağlı olduğu.

   Kullanılacak Kodlar:
   1 : SSK
   2 : Bağkur
   3 : Emekli Sandığı
   4 : YeĢil Kart
   5 : Vatansız ve sığınmacılar
   6 : 2022 sayılı 65 yaĢını doldurmuĢ muhtaç, güçsüz ve
   kimsesiz Türk vatandaĢlarına aylık bağlanması hakkında
   kanun hükümlerine göre aylık alan kiĢiler
   7: 1005 sayılı Ġstiklal Madalyası verilmiĢ bulunanlara vatani
   hizmet tertibinden Ģeref aylığı bağlanması hakkında kanun
   hükümlerine göre Ģeref aylığı alan kiĢiler
   10: 2828 sayılı Sosyal Hizmetler ve Çocuk Esirgeme
   Kurumu kanunu hükümlerine göre korunma, bakım ve
   rehabilitasyon hizmetlerinden ücretsiz faydalanan kiĢiler
   12: S.G.K.
   14 : Mütekabiliyet esası da dikkate alınmak Ģartıyla, oturma
   izni almıĢ yabancı ülke vatandaĢlarından yabancı bir ülke
   mevzuatı kapsamında sigortalı olmayan kiĢiler,
   15 : 25/8/1999 tarihli ve 4447 sayılı Kanun gereğince iĢsizlik
   ödeneği ve ilgili kanunları gereğince kısa çalıĢma
   ödeneğinden yararlandırılan kiĢiler,
   17 : 60-g isteğe bağlı sigortalılar
   18 : 18 yaĢ altı sosyal güvenlik kapsamında olmayan kiĢiler
   19 : Üniversite Yabancı Uyruklu Öğrenciler
   20 : Stajyer Avukat
   21 : Kapsam DıĢı
   99 : YurtdıĢı sigortalılar
   22 :Acil Hal
   23: TBMM
   24: AĠHM
   Not:
   3292 sayılı Vatani Hizmet Tertibi Aylıklarının bağlanması
   hakkında kanun hükümlerine göre aylık alan kiĢiler,

Genel Sağlık Sigortası   33

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   2330 sayılı Nakdi tazminat ve aylık bağlanması hakkında
   kanun hükümlerine göre aylık alan kiĢiler,
   Harp Malullüğü aylığı alanlar ile Terörle Mücadele kanunu
   kapsamında aylık alan kiĢiler,
   2913 sayılı Dünya Olimpiyat ve Avrupa ġamp. KazanmıĢ
   sporculara ve bunların ailelerine aylık bağlanması hakkında
   kanun hükümlerine göre aylık alan kiĢiler için devredilen
   kurum kodu olarak Emekli Sandığı (3) göndermeleri
   gerekmektedir.

   Not : Takip No alanı dolu iken bu bilginin gönderilmesi
   zorunlu değildir. Gönderilen takip deki bilgi esas alınır.
   23:TBMM

 provizyonTarihi   Provizyon alınıĢ tarihi   String   10   Evet   Hastanın tesise provizyon için baĢvurduğu tarih
   “dd.mm.yyyy” formatında
 provizyonTipi   Provizyonun türü   String   1   Evet *   Kullanılacak Kodlar:
   N : Normal
   I : ĠĢ kazası
   A : Acil
   T : Trafik kazası
   V : Adli Vaka
   M : Meslek hastalığı
   K : Kurum Sevki
   C :Acil Hal
   H :BulaĢıcı Hastalık
   R :KoruyucuSağlık
   L: Analık
   G :Afet SavaĢ Grev Lokavt
   U :Bakıma Muhtaç
   D: Doğal Afet
   Not : Takip No alanı dolu iken bu bilginin gönderilmesi
   zorunlu değildir. Gönderilen takip deki bilgi esas alınır.
 takipTipi   Takibin tipi   String   1   Evet   Kullanılacak Kodlar:
   N : Normal
   E : EĢlik Eden Hastalık
   U : Uzayan YatıĢ

Genel Sağlık Sigortası   34

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   K : Komplikasyon
   T : Tanı Amaçlı Günübirlik
   Y : Yoğun Bakım
   P : Hizmetin Ġptal Olması veya Yarım Kalması
   S : Kurum Sevkli Kontrol Muayenesi
 takipNo   Takip numarası   String   N/A   Hayır   Varolan bir ilk takip den iliĢkili bir bağlı takip üretmek için
   kullanılacaktır. Üzerinden takip üretmek istediğimiz takibin
   takip numarası gönderilmelidir. Ġlk takip alınıĢlarında bu alan
   boĢ gönderilmelidir.

 yeniDoganBilgisi   Yeni Doğan bebeklerin   YeniDoganBilgisiDVO   Hayır   Alınmak istenen takip yeni doğan için ise bu bilginin
   bilgisi   gönderilmesi gerekmektedir. Yeni doğan takipleri bebeğin
   annesi üzerinden açılmalıdır.
   (Bkz. Tablo 4.1.1.d)

   Not : Takip No alanı dolu iken bu bilginin gönderilmesi
   gerekli değildir. Gönderilen takip deki bilgi esas alınır.

 yatisBitisTarihi   YatıĢ BitiĢ Tarihi   String   10   Hayır   Geriye dönük yatan takibi alınmak istendiğinde eğer hastanın
   yatıĢı bitmiĢ ve taburcu edilmiĢ ise (geriye dönük kapalı yatıĢ
   isteği ) Yatan takipleri için bu alanda yatıĢ bitiĢ tarihinin
   gönderilmesi gerekmektedir. “dd.mm.yyyy” formatında
 tedaviTuru   Tedavi Türü   String   1   Evet   A : "Ayakta Tedavi"
   Y : "Yatarak Tedavi"
   G : "Günübirlik Tedavi"
 tedaviTipi   Tedavi Tipi   String   1   Evet   0, "Normal Sorgu"
   1, "Diyaliz"
   2, "Fiziksel tedavi ve rehabilitasyon"
   4, "Kemik iliği"
   5, "Kök hücre nakli"
   6, "Ekstrakorporeal fotoferez tedavisi"
   7, "Hiperbarik oksijen tedavisi"
   8, "ESWL"
   9, "Ağız Protez tedavisi"
   10, "Ketem"
   11, " Tüp Bebek 1"
   12, " Tüp Bebek 2"

Genel Sağlık Sigortası   35

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   13, "DiĢ Tedavisi"
   14, ”Onkolojik Tedavi”
   15, “Plazmaferez Tedavisi”
   16, “ESWT”
   17,”Evde Bakım Hizmeti”
 donorTCKimlikNo   Donörün TC Kimlik   String   11   Hayır   Alınmak istenen takip Donör için ise bu bilginin
   Numarası   gönderilmesi gerekmektedir. Donör takipleri Alıcı üzerinden
   açılmalıdır.

   Not : Takip No alanı dolu iken bu bilginin gönderilmesi
   gerekli değildir. Gönderilen takip deki bilgi esas alınır.

 yakinlikKodu(Test   Yakınlık Kodu   String   Hayır   YurtdıĢı sigortalı provizyon alabilmek için bu alanın
 ortamında)   gönderilmesi gerekemektedir.
 plakaNo   Plaka numaraları   String[]   Evet*   Trafik kazalarında zorunlu plaka numarası bilgisi
   alınmaktadır

Tablo – 4.1.1.b: ProvizyonCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunlu   Açıklama
   k
 sonucKodu   Sonuç kodu   String   4   Provizyon alma iĢleminin sonucu. 0000 (sıfır) ise provizyon hatasız
   olarak verilmiĢtir. 0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 takipNo   Takip numarası   String   N/A   Provizyon alma iĢlemi sonucu GSS tarafından üretilen takip numarası.
   Hastaya, provizyonu alan sağlık tesisinde yapılacak tüm iĢlemler ve
   ödeme bilgisi bu numaradan takip edilecektir.
 hastaBilgileri   Hastanın GSS sisteminde   HastaBilgileriDVO   N/A   Bkz. Tablo 4.1.1.c
   kayıtlı bilgileri
 hastaBasvuruNo   Hastanın BaĢvuru   String   N/A   Hastanın tesise tedavi için ilk baĢvurusunda ilk takip alıĢında takip no
   Numarası   ile birlikte Hasta BaĢvuru No da üretilir. Tedavi boyunca üretilen tüm
   takipler bu hasta baĢvuru numarası ile iliĢkilidir.
 sigortaliAdliGecmisi   Sigortalı Adli GeçmiĢi   SigortaliAdliGecmisDVO[]   N/A   Hastanın en son alınmıĢ Adli vaka, trafik kazası ve iĢ kazası provizyon
   bilgilerini döner.

Genel Sağlık Sigortası   36

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.1.1.b.1: SigortaliAdliGecmisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 tckNo   Hasta TC Kimlik No   String   11   Hastanın TC Kimlik Numarası

 provTipi   Provizyon Tipi   String   1   Provizyon Tipi

 provTarihi   Provizyon Tarihi   String   10   Provizyon Tarihi

Tablo – 4.1.1.c: HastaBilgileriDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 tcKimlikNo   Hasta TC Kimlik No   String   11   Hastanın TC Kimlik Numarası

 ad   Hastanın adı   String   50   Hastanın adı

 soyad   Hastanın soyadı   String   50   Hastanın soyadı

 cinsiyet   Hastanın cinsiyeti   String   1   Değerler:
   E : Erkek
   K : Kadın
 dogumTarihi   Hastanın doğum tarihi   String   10   dd.MM.yyyy formatında

 sigortaliTuru   Sigortalı Türü   String   1   1 : ÇalıĢan
   2 : Emekli
   3 : SSK Kurum Personeli
   4 : Diğer
 devredilenKurum   Devredilen Kurum   String   1   Sosyal güvenlik kurumları, SGK adı altında birleĢmeden önce hastanın
   hangi güvenlik kurumuna bağlı olduğu.

   Kullanılacak Kodlar:
   1 : SSK
   2 : Bağkur
   3 : Emekli Sandığı
   4 : YeĢil Kart

Genel Sağlık Sigortası   37

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   5 : Vatansız ve sığınmacılar
   6 : 2022 sayılı 65 yaĢını doldurmuĢ muhtaç, güçsüz ve kimsesiz Türk
   vatandaĢlarına aylık bağlanması hakkında kanun hükümlerine göre
   aylık alan kiĢiler
   7: 1005 sayılı Ġstiklal Madalyası verilmiĢ bulunanlara vatani hizmet
   tertibinden Ģeref aylığı bağlanması hakkında kanun hükümlerine göre
   Ģeref aylığı alan kiĢiler
   10: 2828 sayılı Sosyal Hizmetler ve Çocuk Esirgeme Kurumu kanunu
   hükümlerine göre korunma, bakım ve rehabilitasyon hizmetlerinden
   ücretsiz faydalanan kiĢiler
   12: S.G.K.
   14 : Mütekabiliyet esası da dikkate alınmak Ģartıyla, oturma izni almıĢ
   yabancı ülke vatandaĢlarından yabancı bir ülke mevzuatı kapsamında
   sigortalı olmayan kiĢiler,
   15 : 25/8/1999 tarihli ve 4447 sayılı Kanun gereğince iĢsizlik ödeneği
   ve ilgili kanunları gereğince kısa çalıĢma ödeneğinden yararlandırılan
   kiĢiler,
   17 : Yukarıdaki bentlerin dıĢında kalan ve baĢka bir ülkede sağlık
   sigortasından yararlanma hakkı bulunmayan vatandaĢlar, isteğe tabi
   sigortalılar
   18 : 18 yaĢ altı sosyal güvenlik kapsamında olmayan kiĢiler

   Not:
   3292 sayılı Vatani Hizmet Tertibi Aylıklarının bağlanması hakkında
   kanun hükümlerine göre aylık alan kiĢiler,
   2330 sayılı Nakdi tazminat ve aylık bağlanması hakkında kanun
   hükümlerine göre aylık alan kiĢiler,
   Harp Malullüğü aylığı alanlar ile Terörle Mücadele kanunu
   kapsamında aylık alan kiĢiler,
   2913 sayılı Dünya Olimpiyat ve Avrupa ġamp. KazanmıĢ sporculara
   ve bunların ailelerine aylık bağlanması hakkında kanun hükümlerine
   göre aylık alan kiĢiler için devredilen kurum kodu olarak Emekli
   Sandığı (3) göndermeleri gerekmektedir.

Tablo – 4.1.1.d: YeniDoganBilgiDVO

Genel Sağlık Sigortası   38

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 dogumTarihi   Bebeğin Doğum Tarihi   String   10   Bebeğin Doğum Tarihi (“dd.mm.yyyy” formatında)

 cocukSira   Bebeğin sıra numarası   Integer   Doğumda 1 den fazla bebek olması durumunda(ikiz,üçüz vb) alınan
   takibin kaçıncı bebeğe ait olduğu bilgisi.
   Örneğin, doğum esnasında iki bebek dünyaya gelmiĢ ise cocukSira
   bilgisi; 1. bebek için “1”, 2. bebek için “2” olmalıdır. Tek bebek için
   cocukSira bilgisi “1” olmalıdır.

4.1.2 Hasta Kabul Oku Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 HastaKabulOku   TakipOkuGirisDVO (bkz. Tablo 4.1.2.a)   TakipDVO (bkz. Tablo 4.1.2.b)

Tablo – 4.1.2.a: TakipOkuGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 saglikTesisKodu   Tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 takipNo   Takip Numarası   String   N/A   Evet   Detay bilgileri sorgulanmak istenen takibin numarası. Tesis sadece
   kendi takip numaralarını sorgulayabilecektir.
 yeniTedaviTipi   Yeni tedavi tipi   Ġnteger   Hayır   Tedavi tipini değiĢtirmek için ilgili metot çağırıldığında kullanılır.

Tablo – 4.1.2.b: TakipDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   Takip okuma iĢleminin sonucu. 0000(sıfır) ise iĢlem hatasız
   sonuçlanmıĢtır. 0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 takipNo   Takip numarası   String   N/A   Takip numarası kontrol amacı ile geri döndürülmektedir.

Genel Sağlık Sigortası   39

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 ilkTakipNo   Ġlk Takip Numarası   String   N/A   Sorgulanan takip bağlı takip ise yani baĢka bir takip üzerinden
   üretilmiĢ ise o ilk takibin numarası bu alanda belirtilecektir.
 takipTarihi   Takip Tarihi   String   10   Takibin alınıĢ tarihi
   dd.MM.yyyy formatında
 kayitTarihi   Kayıt Tarihi   String   10   Takibin GSS sistemine kaydedildiği tarih
   dd.MM.yyyy formatında
 tesisKodu   Tesis kodu   Integer   Takibi oluĢturan sağlık tesisinin kodu

 bransKodu   BranĢ Kodu   String   4   Hizmetin verildiği branĢın kodu

 donorTCKimlikNo   Donörün TC Kimlik   String   11   Donörün TC Kimlik Numarası
   Numarası
 hastaBasvuruNo   Hastanın Basvuru   String   N/A   Takibin iliĢkili olduğu Hasta BaĢvuru numarası
   Numarası
 takipTipi   Takip Tipi   String   1   N : Normal
   E : EĢlik Eden Hastalık
   U : Uzayan YatıĢ
   K : Komplikasyon
   T : Tanı Amaçlı Günübirlik
   Y : Yoğun Bakım
   P : Hizmetin Ġptal Olması veya Yarım Kalması
 tedaviTuru   Tedavi Turu   String   1   A : "Ayakta Tedavi"
   Y : "Yatarak Tedavi"
   G : "Günübirlik Tedavi"
 takipDurumu   Takibin Durumu   String   1   Değerleri:
   0 : Ödeme sorgusu yapılmadı
   1 : Ödeme sorgusu yapıldı
 proviyonTipi   Provizyon Tipi   String   1   Değerleri:
   N : Normal
   I : ĠĢ kazası
   A : Acil
   T : Trafik kazası
   V : Adli Vaka
   M : Meslek hastalığı

 HastaBilgileri   Hastanın GSS sisteminde   HastaBilgileriDVO   N/A   Bkz. Tablo 4.1.1.c
   kayıtlı bilgileri

Genel Sağlık Sigortası   40

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 tedaviTipi   Tedavi Tipi   String   1   0, "Normal Sorgu"
   1, "Diyaliz"
   2, "Fiziksel tedavi ve rehabilitasyon"
   4, "Kemik iliği"
   5, "Kök hücre nakli"
   6, "Ekstrakorporeal fotoferez tedavisi"
   7, "Hiperbarik oksijen tedavisi"
   8, "ESWL"
   9, "Ağız Protez tedavisi"
   10, "Ketem"
   11, " Tüp Bebek 1"
   12, " Tüp Bebek 2"
   13, "DiĢ Tedavisi"
   14, ”Onkolojik Tedavi”
   15,” Plazmaferez Tedavisi”
   16, “ESWT”
 faturaTeslimNo   Fatura Teslim No   String   N/A   Eğer takip faturalanmıĢ ise bu alanda takibin faturalanmıĢ olduğu
   faturanın fatura teslim numarası dönülecektir.
 sevkDurumu   Sevk Durumu   String   1   E : Sevk Bildirimi yapılmıĢ.
   H: Sevk Bildirimi yapılmamıĢ.
 yeniDoganDogumTarihi   Yeni doğan doğum tar.   String   10   YatıĢ yeni doğan ise yeni doğanın doğum tarihi.
 yeniDoganCocukSiraNo   Yeni doğan çocuk sıra   String   N/A   YatıĢ yeni doğan ise yeni doğan çocuk sıra no.

4.1.3 Hasta Kabul Iptal Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 HastaKabulIptal   TakipSilGirisDVO (bkz. Tablo 4.1.3.a)   TakipSilCevapDVO (bkz. Tablo 4.1.3.b)

Tablo – 4.1.3.a: TakipSilGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama

Genel Sağlık Sigortası   41

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   mi?
 saglikTesisKodu   Tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 takipNo   Takip numarası   String   N/A   Evet   Silinmek istenen takip numarası. Tesisin, sadece kendisine ait takipler
   silinebilir.

Tablo – 4.1.3.b : TakipSilCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 takipNo   Takip numarası   String   N/A   Silinen takip numarası kontrol için dönülecektir.

4.1.4 Hasta Çıkış Kayıt Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 HastaCikisKayit   HastaCikisDVO (bkz. Tablo 4.1.4.a)   HastaCikisCevapDVO (bkz. Tablo 4.1.4.b)

Tablo – 4.1.4.a : HastaCikisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama   Gerekli mi?
 hastaBasvuruNo   Hasta BaĢvuru No   String   N/A   Takibin iliĢkili olduğu Hasta   Evet
   BaĢvuru numarası
 hastaCikisTarihi   Hasta ÇıkıĢ Tarihi   String   10   Yatan hastanın yatıĢı bitirildiği ve   Evet
   taburcu edildiği tarih
 saglikTesisKodu   Tesis Kodu   Integer   Sağlık tesisinin GSS tarafından   Evet
   verilmiĢ kodu

Tablo – 4.1.4.b : HastaCikisCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama

Genel Sağlık Sigortası   42

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 yatisBaslangicTarihi   YatıĢ BaĢlangıç Tarihi   String   10   Hasta yatıĢ baĢlangıç tarihi

 yatisBitisTarihi   YatıĢ BitiĢ Tarihi   String   10   Hasta yatıĢ çıkıĢ tarihi , taburcu tarihi

4.1.5 Hasta Çıkış İptal Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 HastaCikisIptal   HastaCikisIptalDVO (bkz. Tablo 4.1.4.a)   HastaCikisCevapDVO (bkz. Tablo 4.1.4.b)

Tablo – 4.1.5.a : HastaCikisIptalDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama   Gerekli mi?
 hastaBasvuruNo   Hasta BaĢvuru No   String   N/A   Takibin iliĢkili olduğu Hasta   Evet
   BaĢvuru numarası
 hastaCikisTarihi   Hasta ÇıkıĢ Tarihi   String   10   Yatan hastanın yatıĢı bitirildiği ve   Evet
   taburcu edildiği tarih
 yeniHastaCikisTarihi   Yeni Hasta ÇıkıĢ Tarihi   String   10   Yatan hastanın yatıĢ bitiĢ tarihinin   Hayır
   yerine geçecek yeni bitiĢ tarihi
 saglikTesisKodu   Tesis Kodu   Integer   Sağlık tesisinin GSS tarafından   Evet
   verilmiĢ kodu

4.1.6 Hasta Yatış Oku Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi

Genel Sağlık Sigortası   43

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 HastaYatisOku   HastaYatisOkuDVO (bkz. Tablo 4.1.6.a)   HastaYatisOkuCevapDVO   (bkz.   Tablo
   4.1.6.b)

Tablo – 4.1.6.a : HastaYatisOkuDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama   Gerekli mi?
 hastaBasvuruNo   Hasta BaĢvuru No   String   N/A   Takibin iliĢkili olduğu Hasta   Evet
   BaĢvuru numarası
 saglikTesisKodu   Tesis Kodu   Integer   Sağlık tesisinin GSS tarafından   Evet
   verilmiĢ kodu

Tablo – 4.1.6.b : HastaYatisOkuCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunlu   Açıklama
   k
 saglikTesisiKodu   Tesis Kodu   String   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 hastaBasvuruNo   Hasta BaĢvuru No   String   N/A   Takibin iliĢkili olduğu Hasta BaĢvuru numarası

 basvuruYatisBilgileri   BaĢvuru YatıĢ Bilgileri   BasvuruYatisBilgileriDVO[]   BaĢvuruya bağlı yatıĢları tutan array (bkz. Tablo 4.1.6.c)
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 yeniDoganDogumTarihi   Yeni doğan doğum tar.   String   10   YatıĢ yeni doğan ise yeni doğanın doğum tarihi.
 yeniDoganCocukSiraNo   Yeni doğan çocuk sıra   String   N/A   YatıĢ yeni doğan ise yeni doğan çocuk sıra no.
 donorTck   Donör TC Kimlik No   String   N/A   YatıĢ donör ise donörün TC Kimlik Numarası.

Tablo – 4.1.6.c : BasvuruYatisBilgileriDVO

Genel Sağlık Sigortası   44

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 Parametre Adı   Açık Adı   Tipi   Uzunlu   Açıklama
   k
 baslangicTarihi   YatıĢ BaĢlangıç Tarihi   String   10   YatıĢın baĢladığı tarih

 bitisTarihi   YatıĢ BitiĢ Tarihi   String   10   YatıĢın bittiği hastanın taburcu olduğu tarih

 durum   YatıĢ aralığının   String   1   “0” : FaturalanmamıĢ
   Faturalanma Durumu   “1” : FaturalanmıĢ

4.1.7 Başvuru Takip Oku Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 BasvuruTakipOku   BasvuruTakipOkuDVO (bkz. Tablo 4.1.7.a)   BasvuruTakipOkuCevapDVO   (bkz.   Tablo
   4.1.7.b)

Tablo – 4.1.7.a : BasvuruTakipOkuDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama   Gerekli mi?
 hastaBasvuruNo   Hasta BaĢvuru No   String   N/A   Takibin iliĢkili olduğu Hasta   Evet
   BaĢvuru numarası
 saglikTesisKodu   Tesis Kodu   Integer   Sağlık tesisinin GSS tarafından   Evet
   verilmiĢ kodu

Tablo – 4.1.7.b : BasvuruTakipOkuCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 basvuruTakip   Takiplerin Listesi   BasvuruTakipDVO[]   BaĢvuruya ait takiplerin listesi, BasvuruTakipDVO için Bkz. Tablo
   4.1.7.c
 hastaBasvuruNo   Hasta BaĢvuru No   String   N/A   Takibin iliĢkili olduğu Hasta BaĢvuru numarası

Genel Sağlık Sigortası   45

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.

Tablo – 4.1.7.b : BasvuruTakipDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 takipNo   Takip numarası   String   N/A   Takip numarası.

 takipFaturaDurumu   Takibin Fatura Durumu   String   N/A   0- Ödeme sorgusu yapılmamıĢ.
   1- Ödeme sorgusu yapılmıĢ,faturalanmamıĢ
   2- Ödeme sorgusu yapılmıĢ ve faturalanmıĢ

4.1.8 SevkBildir Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 SevkBildir   SevkBildirGirisDVO (bkz. Tablo 4.1.8.a)   SevkBildirSonucDVO (bkz. Tablo 4.1.8.b)

Tablo – 4.1.8.a : SevkBildirGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama   Gerekli mi?
 takipNo   Takip Numarası   String   N/A   Takip numarası.   Evet

 tesisKodu   Tesis Kodu   Integer   Sağlık tesisinin GSS tarafından   Evet
   verilmiĢ kodu
 sevkEdilisTarihi   Sevk EdiliĢ Tarihi   String   10   dd.mm.yyyy formatında   Evet

Genel Sağlık Sigortası   46

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.1.8.b : SevkBildirSonucDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 takipNo   Takip Numarası   String   N/A   Takip numarası.

 sevkEdilisTarihi   Sevk EdiliĢ Tarihi   String   10   dd.mm.yyyy formatında

 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.

4.1.9 UpdateTedaviTipi Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 updateTedaviTipi   TakipOkuGirisDVO (bkz. Tablo 4.1.2.a)   TakipDVO (bkz. Tablo 4.1.2.b)

4.1.10   UpdateProvizyonTipi Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 updateProvizyonTipi   ProvizyonDegistirGirisDVO   (bkz.   Tablo ProvizyonDegistirCevapDVO   (bkz.   Tablo
   4.1.10.a)   4.1.10.b)

Tablo – 4.1.10.a : ProvizyonDegistirGirisDVO

Genel Sağlık Sigortası   47

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama   Gerekli mi?
 takipNo   Takip Numarası   String   N/A   Takip numarası.   Evet

 tesisKodu   Tesis Kodu   Integer   Sağlık tesisinin GSS tarafından   Evet
   verilmiĢ kodu
 yeniProvizyonTipi   Yeni provizyon tipi   String   N/A   Yeni provizyon tipi   Evet

Tablo – 4.1.10.b : ProvizyonDegistirCevapDVO

 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 takipNo   Takip Numarası   String   N/A   Takip numarası.

 yeniProvizyonTipi   Yeni provizyon tipi   String   N/A   Yeni provizyon tipi

 hastaBasvuruNo   Hasta baĢvuru no   String   4   Hasta baĢvuru numarası

 sonucKodu   Sonuç kodu   String   N/A   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.

4.2   Hizmet Kayıt Metotları
4.2.1 HizmetKayit Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 HizmetKayit   HizmetKayitGirisDVO (bkz. Tablo 4.2.1.a)   HizmetKayitCevapDVO (bkz. Tablo 4.2.1.b)

Tablo – 4.2.1.a: HizmetKayitGirisDVO
Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?

Genel Sağlık Sigortası   48

GSS Medula Web Servisleri Kullanım Kılavuzu   z

ameliyatveGirisimBilgileri   Ameliyat Bilgileri   AmeliyatveGirisimBilgisiDVO[   N/A   Hayır   Bkz. Tablo 4.2.1.c
   array olarak   ]
   gönderilir
digerIslemBilgileri   Diğer ĠĢlem Bilgileri   DigerIslemBilgisiDVO [ ]   N/A   Hayır   Bkz. Tablo 4.2.1.d
   Array   olarak
   gönderilir
disBilgileri   DiĢ Bilgileri array   DisBilgisiDVO[ ]   N/A   Hayır   Bkz. Tablo 4.2.1.e
   olarak gönderilir
hastaBasvuruNo   Hasta BaĢvuru   String   N/A   Hayır
   Numarası
ilacBilgileri   Ġlaç Bilgileri array   IlacBilgisiDVO[ ]   N/A   Hayır   Bkz. Tablo 4.2.1.f
   olarak gönderilir
konsultasyonBilgileri   Konsültasyon   KonsultasyonBilgisiDVO[ ]   N/A   Hayır   Bkz. Tablo 4.2.1.g
   Bilgileri array olarak
   gönderilir
malzemeBilgileri   Malzeme Bilgileri   MalzemeBilgisiDVO[ ]   N/A   Hayır   Bkz. Tablo 4.2.1.h
   array olarak
   gönderilir
muayeneBilgisi   Muayene Bilgisi   MuayeneBilgisiDVO   N/A   Hayır   Bkz. Tablo 4.2.1.i

saglikTesisKodu   Tesis Kodu   Integer   Evet   Hizmet kaydını yapan tesisin kodu.

tahlilBilgileri   Tahlil Bilgileri array   TahlilBilgisiDVO[ ]   N/A   Hayır   Bkz. Tablo 4.2.1.j
   olarak gönderilir
takipNo   Takip Numarası   String   N/A   Evet   Hizmet kaydı yapılacak olan takip numarası.

tanilar   Tanılar array olarak   TaniBilgisiDVO[ ]   N/A   Hayır *   Bkz. Tablo 4.2.1.k
   gönderilir   * Her hizmet kaydında tanı gönderimi zorunlu
   olamasa da, her takip için en az bir tanı
   girilmesi zorunludur.
tetkikveRadyolojiBilgileri   Tetkik ve Radyoloji   TetkikveRadyolojiBilgisiDVO[   N/A   Hayır   Bkz. Tablo 4.2.1.l
   Bilgileri array olarak   ]
   gönderilir
hastaYatisBilgileri   Hasta YatıĢ Bilgileri   HastaYatisBilgisiDVO[ ]   N/A   Hayır *   Bkz. Tablo 4.2.1.o
   array olarak   *Yatan hasta takiplerinde yatıĢ bilgisi
   gönderilir   girilmesi zorunludur.

Genel Sağlık Sigortası   49

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.2.1.b: HizmetKayitCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   iĢleminin sonucu 0000 (sıfır) ise iĢlem hatasız olarak sonuçlanmıĢtır.
   0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 takipNo   Takip numarası   String   N/A   Takip numarası.

 hastaBasvuruNo   Hasta BaĢvuru Numarası   String   N/A   Hasta baĢvuru numarası.

 saglikTesisKodu   Tesis Kodu   Integer   Saglık tesisinin kodu.

 islemBilgileri   ĠĢlem Bilgileri   KayitliIslemBilgisiDVO   N/A   Bkz. Tablo 4.2.1.m

 hataliKayitlar   Hatalı Kayıtlar   HataliIslemBilgisiDVO   N/A   Bkz. Tablo 4.2.1.n

Tablo – 4.2.1.c: AmeliyatveGirisimBilgisi DVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 aciklama   Açıklama   String   255   Hayır   Yapılan iĢlem için varsa açıklama bilgisi bu alana
   girilmelidir.
 adet   Adet   Integer   Evet   Yapılan ĠĢlemin Adedi

 ayniFarkliKesi   Aynı kesi / seans bilgisi   String   1   Hayır   Değerler:
   1 Aynı seans + aynı kesi
   2 Farklı seans + farklı kesi
   3 Aynı seansta + farklı kesi
   4 Aynı seansta + farklı kesi + farklı klinik kod
   5 Aynı seansta + aynı kesi + farklı klinik kod
 bransKodu   BranĢ Kodu   String   4   Evet   ĠĢlemin yapıldığı branĢ kodu

 drTescilNo   Doktor tescil no   String   16   Evet   ĠĢlemini yapan doktorun diploma tescil numarası.

Genel Sağlık Sigortası   50

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Evet   Kaydedilen hizmete ait tesis tarafından belirlenen
   numarası   numara. Bu numara medula tarafından üretilecek olan
   “islemSiraNo”   ile   tesislerin   kayıtlarını
   eĢleĢtirebilmeleri amacıyla kullanılmalıdır.
 islemSiraNo   ĠĢlem Sıra Numarası   String   20   Hayır*   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken null gönderilmelidir. Kayıt sonrasında
   Medula tarafından doldurulup cevap olarak dönecektir.
 islemTarihi   ĠĢlem Tarihi   String   10   Evet   dd.mm.yyyy formatında. ĠĢlemin yapıldığı tarih.

 sagSol   Sağ taraf, sol taraf   String   1   Hayır   Değerler:
   1 Sağ
   2 Sol
   3 Sağ-Sol ayrımı yok
   Null gönderilmesi durumunda değeri “3” olarak
   kaydedilecektir.
 sutKodu   SUT Kodu   String   7   Evet   Yapılan iĢlemin SUT‟ da tanımlı olan kodu.

 Euroscore   Euroscore   String   1   Evet   0: Yok (KVC değil ise ,diğer durumlarda
   “0”
   gönderilmelidir )
   1: Düşük risk   (ĠĢlem tutarı %10 azaltılır.)
   2: Orta risk   (İşlem tutarının %100’ü
   ödenir.)
   3: Yüksek risk (ĠĢlem tutarı %10 arttırılır.(1 nisan
   2010 sonrası %15 arttırılır)
   EK9 listesindeki KVC ameliyatlarında risk
   kriterlerini
   belirlemek için kullanılır.

 ozelDurum   Ozel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli uygulanan
   hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen

Genel Sağlık Sigortası   51

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli hasta
   5: İmmünsuprese veya İmmün Yetmezliği Olan
   Hasta
   6:Muayene katılım payından muaf olması için
   gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli vaka'da
   nükseden veya devam eden tedavi
   8:Muayene katılım payından muaf olması için
   gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi için
   gün doldurulmuştur
   "A", "Robotik cerrahi kullanılmış tedavi."

Tablo – 4.2.1.d: DigerIslemBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi? Açıklama
 adet   Adet   Integer   Evet   Yapılan ĠĢlemin Adedi

 bransKodu   BranĢ Kodu   String   4   Evet   ĠĢlemin yapıldığı branĢ kodu

 sutKodu   SUT Kodu   String   Evet   Yapılan iĢlemin SUT‟ da tanımlı olan kodu.

 drTescilNo   Doktor tescil no   String   16   Evet   ĠĢlemini yapan doktorun tescil numarası.

 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Evet   Kaydedilen hizmete ait tesis tarafından belirlenen
   numarası   numara. Bu numara medula tarafından üretilecek
   olan “islemSiraNo” ile tesislerin kayıtlarını
   eĢleĢtirebilmeleri amacıyla kullanılmalıdır.
 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Hayır*   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken null gönderilmelidir. Kayıt sonrasında
   Medula tarafından doldurulup cevap olarak
   dönecektir.
 islemTarihi   ĠĢlem Tarihi   String   10   Evet   dd.mm.yyyy formatında. ĠĢlemin yapıldığı tarih.

Genel Sağlık Sigortası   52

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 raporTakipNo   Rapor Takip Numarası   String   8   Hayır *   Medulaya kaydedilen rapor için medula tarafından
   dönen kayıt numarası.
   *Sadece   Rapor   gerektiren iĢlemlerde
   zorunludur(Diyaliz,Ftr,vs.).
 ozelDurum   Özel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli uygulanan
   hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti
   Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen
   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli
   hasta
   5: İmmünsuprese veya İmmün Yetmezliği Olan
   Hasta
   6:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli
   vaka'da nükseden veya devam eden tedavi
   8:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi için
   gün doldurulmuştur
   "A", "Robotik cerrahi kullanılmış tedavi."

 ayniFarkliKesi   Aynı kesi / seans bilgisi   String   1   Hayır   Değerler:
   1 Aynı seans + aynı kesi
   2 Farklı seans + farklı kesi
   3 Aynı seansta + farklı kesi
   4 Aynı seansta + farklı kesi + farklı klinik kod
   5 Aynı seansta + aynı kesi + farklı klinik kod

Genel Sağlık Sigortası   53

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.2.1.e: DisBilgisi DVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 drTescilNo   Dr Tescil no   String   16   Evet   ĠĢlemini yapan doktorun tescil numarası.

 anomali   Anomali   String   1   Evet   E: Evet
   H: Hayır
 adet   Adet Bilgisi   Integer   Evet   Yapılan ĠĢlemin Adedi

 bransKodu   String   4   Evet   ĠĢlemin yapıldığı branĢ kodu

 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Evet   Kaydedilen hizmete ait tesis tarafından belirlenen
   numarası   numara. Bu numara medula tarafından üretilecek olan
   “islemSiraNo” ile tesislerin kayıtlarını
   eĢleĢtirebilmeleri amacıyla kullanılmalıdır.
 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Hayır*   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken null gönderilmelidir. Kayıt sonrasında
   Medula tarafından doldurulup cevap olarak dönecektir.
 islemTarihi   ĠĢlem Tarihi   String   10   Evet   dd.mm.yyyy formatında. ĠĢlemin yapıldığı tarih.

 sagAltCene   Sağ alt çenedeki diĢler   String   8   Evet*   *DiĢ ĠĢlemleri GiriĢ Kurallarına bakınız.
 sagSutAltCene   Çocukta sağ alt çenedeki   String   5   Evet*   *DiĢ ĠĢlemleri GiriĢ Kurallarına bakınız.
   süt diĢleri
 sagSutUstCene   Çocukta sağ üst çenedeki   String   5   Evet*   *DiĢ ĠĢlemleri GiriĢ Kurallarına bakınız.
   süt diĢleri
 sagUstCene   Sağ üst çenedeki diĢler   String   8   Evet*   *DiĢ ĠĢlemleri GiriĢ Kurallarına bakınız.
 solAltCene   Sol alt çenedeki diĢler   String   8   Evet*   *DiĢ ĠĢlemleri GiriĢ Kurallarına bakınız.
 solSutAltCene   Çocukta sol alt çenedeki   String   5   Evet*   *DiĢ ĠĢlemleri GiriĢ Kurallarına bakınız.
   süt diĢleri
 solSutUstCene   Çocukta sol üst çenedeki   String   5   Evet*   *DiĢ ĠĢlemleri GiriĢ Kurallarına bakınız.
   süt diĢleri
 solUstCene   Sol üst çenedeki diĢler   String   8   Evet*   *DiĢ ĠĢlemleri GiriĢ Kurallarına bakınız.
 sagAltCeneAnomaliDis   Sağ alt çene Anomali DiĢ   String   1   Evet   Sağ alt çenedeki anomali diĢe iĢlem yapılmıĢ
   Bilgisi

Genel Sağlık Sigortası   54

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   ise E gönderilecek.
 sagUstCeneAnomaliDis   Sağ üst çene Anomali   String   1   Evet   Sağ üst çenedeki anomali diĢe iĢlem yapılmıĢ
   DiĢ Bilgisi   ise E gönderilecek.
 solAltCeneAnomaliDis   Sol alt çene Anomali DiĢ   String   1   Evet   Sol alt çenedeki anomali diĢe iĢlem yapılmıĢ
   ise E gönderilecek.
 solUstCeneAnomaliDis   Sol üst çene Anomali DiĢ   String   1   Evet   Sol üst çenedeki anomali diĢe iĢlem yapılmıĢ
   Bilgisi   ise E gönderilecek.
 sutKodu   SUT Kodu   String   7   Evet   Yapılan iĢlemin SUT‟ da tanımlı olan kodu.

 ayniFarkliKesi   Kesi bilgisi   String   1   Hayır   Değerler:
   1 Aynı seans + aynı kesi
   2 Farklı seans + farklı kesi
   3 Aynı seansta + farklı kesi
   4 Aynı seansta + farklı kesi + farklı klinik kod
   5 Aynı seansta + aynı kesi + farklı klinik kod
 ozelDurum   Özel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli uygulanan
   hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen
   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli hasta
   5: İmmünsuprese veya İmmün Yetmezliği Olan
   Hasta
   6:Muayene katılım payından muaf olması için
   gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli vaka'da
   nükseden veya devam eden tedavi
   8:Muayene katılım payından muaf olması için
   gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi için
   gün doldurulmuştur

Genel Sağlık Sigortası   55

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   "A", "Robotik cerrahi kullanılmış tedavi."

 disTaahhutNo   DiĢ Taahhüt numarası   Integer   Hayır.   Taahhüt kaydı yapılan diĢ protez iĢlemleri için sistem
   devreye alındıktan sonra zorunlu olacaktır.

DiĢ ĠĢlemleri GiriĢ Kuralları:
   AĞIZ PLANI (YETİŞKİN DİŞLERİ)

   SAĞ ÜST ÇENE   SOL ÜST ÇENE

   ERİŞKİN   ERİŞKİN
   18   17   16   15   14   13   12   11   21   22   23   24   25   26   27   28
   DİŞLERİ   DİŞLERİ

   ERİŞKİN   ERİŞKİN
   48   47   46   45   44   43   42   41   31   32   33   34   35   36   37   38
   DİŞLERİ   DİŞLERİ

   SAĞ ALT ÇENE   SOL ALT ÇENE

YetiĢkin diĢleri, yukarıdaki Ģemada gösterildiği gibi 4 gruba ayrılmıĢtır: Sağ üst, sağ alt, sol üst ve sol alt çene. Her çeneye düĢen 8‟er diĢ Ģ emadaki
gibi numaralandırılmıĢtır. DisBilgisiDVO objesinde yer alan, sagAltCene, sagUstCene, solAltCene, solUstCene parametreleri, iĢlem yapılan diĢ
veya diĢleri GSS sistemine aktarmak için kullanılacaktır. Bu parametrelerde 8 diĢin her birisi için birer karakterlik alan bu lunmaktadır. ĠĢlem
yapılan diĢ, kendine ait yer E harfi doldurularak belirtilmelidir.
DiĢlerin kodlama sırası aĢağıdaki gibidir:

sagUstCene = 11 12 13 14 15 16 17 18

Genel Sağlık Sigortası   56

GSS Medula Web Servisleri Kullanım Kılavuzu   z

sagAltCene = 41 42 43 44 45 46 47 48
solUstCene = 21 22 23 24 25 26 27 28
solAltCene = 31 32 33 34 35 36 37 38

Örnek 1:
Yukarıdaki Ģemaya göre 15, 16 ve 36 numaralı diĢlere dolgu yapılmıĢ olsun. Bu bilgi yukarıda belirtilen 4 parametre kullanılarak Ģu Ģekilde
girilecektir. Yapılan iĢlemin BUT kodu ise sutKodu alanında gönderilmelidir. Burada _ iĢareti boĢluk anlamına gelmektedir.

sagUstCene = _ _ _ _ E E _ _
sagAltCene = _ _ _ _ _ _ _ _
solUstCene = _ _ _ _ _ _ _ _
solAltCene = _ _ _ _ _ E _ _

Örnek 2:
Alt çeneye total protez yapıldığını varsayalım. Bu bilgi aĢağıdaki gibi gönderilmelidir. Yapılan iĢlemin BUT kodu ise butKodu alanında
gönderilmelidir.

sagUstCene = _ _ _ _ _ _ _ _
sagAltCene = E E E E E E E E
solUstCene = _ _ _ _ _ _ _ _
solAltCene = E E E E E E E E

   Tablo 2 : Çocuk diĢ Ģeması :
   AĞIZ PLANI(SÜT DİŞLERİ)

   SAĞ ÜST ÇENE   SOL ÜST ÇENE

Genel Sağlık Sigortası   57

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   ÇOCUK   ÇOCUK
   55   54   53   52   51   61   62   63   64   65
   DİŞLERİ   DİŞLERİ

   ÇOCUK   ÇOCUK
   85   84   83   82   81   71   72   73   74   75
   DİŞLERİ   DİŞLERİ

   SAĞ ALT ÇENE   SOL ALT ÇENE

Çocuk diĢleri, yukarıdaki Ģemada gösterildiği gibi 4 gruba ayrılmıĢtır: Sağ üst, sağ alt, sol üst ve sol alt çene . Her çeneye düĢen 5‟er diĢ Ģemadaki
gibi numaralandırılmıĢtır. DisBilgisiDVO objesinde yer alan, sagSutAltCene, sagSutUstCene, solSutAltCene, solSutUstCene parametreleri, iĢlem
yapılan diĢ veya diĢleri GSS sistemine aktarmak için kullanılacaktır. Bu param etrelerde 5 diĢin her birisi için birer karakterlik alan bulunmaktadır.
ĠĢlem yapılan diĢ, kendine ait yer E harfi doldurularak belirtilmelidir.
DiĢlerin kodlama sırası aĢağıdaki gibidir:

sagSutUstCene = 51 52 53 54 55
sagSutAltCene = 81 82 83 84 85
solSutUstCene = 61 62 63 64 65
solSutAltCene = 71 72 73 74 75

Örnek 1:
Yukarıdaki Ģemaya göre 51, 52 ve 64 numaralı diĢlere dolgu yapılmıĢ olsun. Bu bilgi yukarıda belirtilen 4 parametre kullanılarak Ģu Ģekilde
girilecektir. Yapılan iĢlemin BUT kodu ise butKodu alanında gönderilmelidir. Burada _ iĢareti boĢluk anlamına gelmektedir.

sagSutUstCene = E E _ _ _
sagSutAltCene = _ _ _ _ _

Genel Sağlık Sigortası   58

GSS Medula Web Servisleri Kullanım Kılavuzu   z

solSutUstCene = _ _ _ E _
solSutAltCene = _ _ _ _ _ _

Tablo – 4.2.1.f: IlacBilgisi DVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi? Açıklama
 aciklama   Açıklama   String   255   Hayır   Ġlaç hakkında açıklama. Majistral ilaçlar için ilaç
   içeriği bilgisi.
 adet   Adet   Double   Evet   Ġlaç Adedi. Ġlaç Kullanım birimi parametresine
   dikkat edilmelidir. Bir ilacın Kullanım birimi
   Yardımcı Servislerden ilac ara metodu kullanılarak
   öğrenilebilir.
 barkod   Ġlacın barkodu   String   13   Hayır*   Ġlaç barkodu GSS sisteminde tanımlı olmalıdır.
   * Majistral ilaçlar haricinde zorunludur.
 hizmetSunucuRefNo   String   20   Evet   Kaydedilen hizmete ait tesis tarafından belirlenen
   numara. Bu numara medula tarafından üretilecek
   olan “islemSiraNo” ile tesislerin kayıtlarını
   eĢleĢtirebilmeleri amacıyla kullanılmalıdır.
 ilacTuru   Ġlacın Türü   String   1   Evet   1 : Barkodlu ilaç
   2 : Majistral ilaç
   3 : Radyofarmasötik Ajan
 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Hayır *   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken   null   gönderilmelidir.   Kayıt
   sonrasında Medula tarafından doldurulup cevap
   olarak dönecektir.
 islemTarihi   ĠĢlem Tarihi   String   10   Evet   dd.mm.yyyy formatında. Ġlacın kullanım tarihi.

 tutar   Ġlacın Tutarı   Double   Hayır   Majistral ilaç ve Radyofarmasötik Ajan için
   girilecektir.
 paketHaric   Peket hariç bilgisi   String   1   Evet   Ġlaç pakete dahil ise “0” gönderilmeli. Ġlaç paket
   hariç ise “1” gönderilmelidir.
 ozelDurum   Özel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli
   uygulanan hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti

Genel Sağlık Sigortası   59

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen
   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli
   hasta
   5: İmmünsuprese veya İmmün Yetmezliği
   Olan Hasta
   6:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli
   vaka'da nükseden veya devam eden tedavi
   8:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi
   için gün doldurulmuştur
   "A", "Robotik cerrahi kullanılmış
   tedavi."

Tablo – 4.2.1.g: KonsultasyonBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi? Açıklama
 bransKodu   BranĢ Kodu   String   4   Evet   ĠĢlemin yapıldığı branĢ kodu.

 drTescilNo   Doktor tescil no   String   16   Evet   ĠĢlemi yapan doktorun tescil numarası.

 sutKodu   SUT Kodu   String   Evet   Yapılan iĢlemin SUT‟ da tanımlı olan kodu.

 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Evet   Kaydedilen hizmete ait tesis tarafından belirlenen
   numarası   numara. Bu numara medula tarafından üretilecek
   olan “islemSiraNo” ile tesislerin kayıtlarını
   eĢleĢtirebilmeleri amacıyla kullanılmalıdır.
 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Hayır   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken null gönderilmelidir. Kayıt sonrasında
   Medula tarafından doldurulup cevap olarak
   dönecektir.

Genel Sağlık Sigortası   60

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 islemTarihi   Konsultasyon tarihi   String   10   Evet   dd.mm.yyyy formatında. ĠĢlemin yapılma tarihi.

 ozelDurum   Özel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli uygulanan
   hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti
   Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen
   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli
   hasta
   5: İmmünsuprese veya İmmün Yetmezliği Olan
   Hasta
   6:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli
   vaka'da nükseden veya devam eden tedavi
   8:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi için
   gün doldurulmuştur
   "A", "Robotik cerrahi kullanılmış tedavi."

Tablo – 4.2.1.h: MalzemeBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 kodsuzMalzemeAdi   Kodsuz malzemenin adi   String   100   Hayır*   *Malzeme türü=3 ise bu alan dolu olmalıdır.

 adet   Adet   Double   Evet   Kullanılan malzemenin adedi.

 barkod   UBB Malzeme Barkod   String   20   01.02.2008 tarihinden itibaren zorunlu olmuĢtur.
   Bilgisi

Genel Sağlık Sigortası   61

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Evet   Kaydedilen hizmete ait tesis tarafından
   numarası   belirlenen numara. Bu numara medula
   tarafından üretilecek olan “islemSiraNo” ile
   tesislerin kayıtlarını eĢleĢtirebilmeleri amacıyla
   kullanılmalıdır.
 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Hayır*   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken null gönderilmelidir. Kayıt
   sonrasında Medula tarafından doldurulup cevap
   olarak dönecektir.
 islemTarihi   ĠĢlem Tarihi   String   10   Evet   dd.mm.yyyy formatında.Malzemenin kullanılma
   tarihi.
 kodsuzMalzemeFiyati   Kodsuz malzemenin   Double   Evet   Burada gönderilen fiyat kullanılan malzemenin
   fiyatı   toplam fiyatı olmalıdır.
 malzemeKodu   Malzemenin Kodu   String   20   Hayır   Malzemenin kodu.

   BUT ve ES Protokol malzemeleri için kod alanı
   dolu olmalıdır.
 malzemeTuru   Malzemenin Türü   String   1   Evet   1 : BUT kodlu
   2 : Emekli Sandığı Protokol kodlu
   3 : kodsuz malzeme
 paketHaric   Paket hariç bilgisi   String   1   Evet   Malzeme pakete dahil ise “0” gönderilmeli.
   Malzeme paket hariç ise “1” gönderilmelidir.
 katkiPayi   Katkı payı bilgisi   String   1   Evet   Katkı payı varsa “E” gönderilmeli.
   Katkı payı yoksa “H” gönderilmeli
 ozelDurum   Özel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli
   uygulanan hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti
   Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen
   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli
   hasta
   5: İmmünsuprese veya İmmün Yetmezliği

Genel Sağlık Sigortası   62

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   Olan Hasta
   6:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli
   vaka'da nükseden veya devam eden
   tedavi
   8:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi
   için gün doldurulmuştur
   "A", "Robotik cerrahi kullanılmış
   tedavi."

 lot   Lot Bilgisi   String   100   Evet   Lot Bilgisi

 partiKodu   Parti Kodu Bilgisi   String   100   Evet   Parti Kodu Bilgisi

 seriNumarası   Seri Numarası   String   100   Evet   Seri Numarası

 sonKullanimTarihi   Son Kullanım Tarihi   String   Evet   Son Kullanım Tarihi

 kdv   KDV   Integer   2   Evet   Malzeme Kdv bilgisi

Tablo – 4.2.1.i: MuayeneBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 bransKodu   BranĢ Kodu   String   4   Evet   ĠĢlemin yapıldığı branĢ kodu.

 drTescilNo   Doktor tescil no   String   16   Evet   ĠĢlemi yapan doktorun tescil numarası.

 sutKodu   SUT Kodu   String   7   Evet   Yapılan iĢlemin SUT‟ da tanımlı olan kodu.

 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Evet   Kaydedilen hizmete ait tesis tarafından belirlenen
   numarası   numara. Bu numara medula tarafından üretilecek olan
   “islemSiraNo” ile tesislerin kayıtlarını
   eĢleĢtirebilmeleri amacıyla kullanılmalıdır.

Genel Sağlık Sigortası   63

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Hayır   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken null gönderilmelidir. Kayıt sonrasında
   Medula tarafından doldurulup cevap olarak dönecektir.
 muayeneTarihi   Muayene Tarihi   String   10   Evet   dd.mm.yyyy formatında. ĠĢlemin yapılma tarihi.

 ozelDurum   Özel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli uygulanan
   hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen
   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli hasta
   5: İmmünsuprese veya İmmün Yetmezliği Olan
   Hasta
   6:Muayene katılım payından muaf olması için
   gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli vaka'da
   nükseden veya devam eden tedavi
   8:Muayene katılım payından muaf olması için
   gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi için
   gün doldurulmuştur
   "A", "Robotik cerrahi kullanılmış tedavi."

Tablo – 4.2.1.j: TahlilBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi? Açıklama
 bransKodu   BranĢ Kodu   String   4   Evet   ĠĢlemin yapıldığı branĢ kodu.

 drTescilNo   Doktor tescil no   String   16   Evet   ĠĢlemi yapan doktorun tescil numarası.

Genel Sağlık Sigortası   64

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 sutKodu   SUT Kodu   String   7   Evet   Yapılan iĢlemin SUT‟ da tanımlı olan kodu.

 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Evet   Kaydedilen hizmete ait tesis tarafından belirlenen
   numarası   numara. Bu numara medula tarafından üretilecek
   olan “islemSiraNo” ile tesislerin kayıtlarını
   eĢleĢtirebilmeleri amacıyla kullanılmalıdır.
 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Hayır   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken   null   gönderilmelidir.   Kayıt
   sonrasında Medula tarafından doldurulup cevap
   olarak dönecektir.
 islemTarihi   ĠĢlem Tarihi   String   10   dd.mm.yyyy formatında

 Adet   Adet   Integer   Evet   ĠĢlemin adedi.

 ozelDurum   Özel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli
   uygulanan hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti
   Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen
   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli
   hasta
   5: İmmünsuprese veya İmmün Yetmezliği
   Olan Hasta
   6:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli
   vaka'da nükseden veya devam eden tedavi
   8:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi
   için gün doldurulmuştur
   "A", "Robotik cerrahi kullanılmış

Genel Sağlık Sigortası   65

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   tedavi."

 tahlilSonuclari   Tahlil Sonuçları   tr.gov.sgk.gss.dvo.TahlilS   tedaviTürü   Yapılan tahlillerin sonuç(ları)
   onucDVO[]   “yatarak   gönderilecektir.
   tedavi”
   olanlarda
   ve
   tedavi   türü
   “ayaktan
   tedavi” olup
   EK10C veya
   moleküler
   genetik iĢlemi
   olanlarda
   Evet

Tablo – 4.2.1.j.1: TahlilSonucDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 islemSiraNo   ĠĢlem Sıra   String   15   Evet   *Kaydedilen hizmete ait numaradır. Hizmet kaydederken null
   Numarası   gönderilmelidir. Kayıt sonrasında Medula tarafından doldurulup
   cevap olarak dönecektir.
 sonuc   Sonuç   String   15   Evet   Tahlilin sonuç bilgisi. Bu değer +, - veya sayısal bir
   değer olmak zorundadır.

Genel Sağlık Sigortası   66

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 tahlilTipi   Tahlil Tipi   String   6   Evet   0   Diğer
   Hemogram için tahlil tipi kodu:
   HEM102   WBC
   HEM103   NE%
   HEM104   NE#
   HEM105   LYM%
   HEM106   LYM#
   HEM107   MONO%
   HEM108   MONO#
   HEM109   EOS%
   HEM110   EOS#
   HEM111   BASO%
   HEM112   BASO#
   HEM113   RBC
   HEM114   HGB
   HEM115   HCT
   HEM116   MCV
   HEM117   MCH
   HEM118   MCHC
   HEM119   RDW
   HEM120   PLT
   HEM121   MPV
   Tam Idrar için tahlil tipi kodu:
   IDR102   Glukoz
   IDR103   Protein
   IDR104   (ERY) Hemoglobin
   IDR105   Lökosit
   IDR106   Spesifik G (Dansite)
   IDR107   pH
   IDR108   Keton
   IDR109   Bilirubin
   IDR110   Ürobilinojen

Genel Sağlık Sigortası   67

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   IDR111   Nitrit
   IDR112   Idrar Askorbik asit
   IDR113   Eritrosit
   IDR115   Lökosit
   IDR116   Bakteri
   IDR117   Mantar
   IDR118   Yassi Epitel
   IDR119   Renal Epitel
   IDR120   Sperm
   IDR121   Hiyalen Slendir
   IDR122   Granüler Slendir
   IDR123   Triple Fosfat Krista
   IDR125   CaOxm
   IDR126   Amorf Kristali
   IDR127   Ürik Asit Kristali
   IDR128   CaOxd
   IDR114   Lök
   Kan gazları için tahlil tipi kodu:
   KGAZ01   pH
   KGAZ02   pCO2
   KGAZ03   pO2
   KGAZ04   SO2
   KGAZ05   Na
   KGAZ06   K
   KGAZ07   iCa
   KGAZ08   tHb
   KGAZ09   Hct
   KGAZ10   BEECF
   KGAZ11   BE
   KGAZ12   BB
   KGAZ13   CHCO3
   KGAZ14   tcO2

Genel Sağlık Sigortası   68

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   KGAZ15   niCa
   KGAZ16   PAO2
   KGAZ17   Osm
   Glukoz tolerans testi için tahlil tipi kodu:
   OGTT01   AKŞ
   OGTT02   30 DAKİKA
   OGTT03   1 SAAT
   OGTT04   90 DAKİKA
   OGTT05   2 SAAT
   OGTT06   3 SAAT
   OGTT07   4 SAAT
   OGTT08   5 SAAT

 birim   Birim   String   15   Evet   Sonucun birimi.

Tablo – 4.2.1.k: TaniBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Hayır   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken null gönderilmelidir. Kayıt sonrasında
   Medula tarafından doldurulup cevap olarak dönecektir.
 birincilTani   Birincil Tanı   String   1   Evet   E: Evet
   H : Hayır
 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Evet   Kaydedilen hizmete ait tesis tarafından belirlenen
   numarası   numara. Bu numara medula tarafından üretilecek olan
   “islemSiraNo”   ile   tesislerin   kayıtlarını
   eĢleĢtirebilmeleri amacıyla kullanılmalıdır.
 taniKodu   Tanı Kodu   String   10   Evet   Tanının ICD10 kodu

Genel Sağlık Sigortası   69

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 taniTipi   Tanı Tipi   String   1   Evet   Değerler:
   1 : Ön tanı
   2 : Kesin tanı
   3 : Ayırıcı tanı
 ozelDurum   Özel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli uygulanan
   hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen
   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli hasta
   5: İmmünsuprese veya İmmün Yetmezliği Olan
   Hasta
   6:Muayene katılım payından muaf olması için
   gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli vaka'da
   nükseden veya devam eden tedavi
   8:Muayene katılım payından muaf olması için
   gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi için
   gün doldurulmuştur
   "A", "Robotik cerrahi kullanılmış tedavi."

Tablo – 4.2.1.l:
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 bransKodu   BranĢ Kodu   String   4   Evet   ĠĢlemin yapıldığı branĢ kodu.

 drTescilNo   Doktor tescil no   String   16   Evet   ĠĢlemi yapan doktorun tescil numarası.

 sutKodu   SUT Kodu   String   7   Evet   Yapılan iĢlemin SUT‟ da tanımlı olan kodu.

Genel Sağlık Sigortası   70

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Evet   Kaydedilen hizmete ait tesis tarafından belirlenen
   numarası   numara. Bu numara medula tarafından üretilecek
   olan “islemSiraNo” ile tesislerin kayıtlarını
   eĢleĢtirebilmeleri amacıyla kullanılmalıdır.
 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Hayır   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken   null   gönderilmelidir.   Kayıt
   sonrasında Medula tarafından doldurulup cevap
   olarak dönecektir.
 adet   Adet   Integer   evet   ĠĢlemin adedi..

 islemTarihi   ĠĢlem Tarihi   String   10   Evet   dd.mm.yyyy formatında

 ozelDurum   Özel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli
   uygulanan hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti
   Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen
   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli
   hasta
   5: İmmünsuprese veya İmmün Yetmezliği
   Olan Hasta
   6:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli
   vaka'da nükseden veya devam eden tedavi
   8:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi
   için gün doldurulmuştur
   "A", "Robotik cerrahi kullanılmış
   tedavi."

Genel Sağlık Sigortası   71

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 birim   Birim   String   15   Hayır   Sonucun birimi.
 Aciklama   Açıklama   String   200   Hayır   Radyolojik tetkiğe ilişkin açıklama
 sonuc   Sonuç   String   15   Hayır   Radyolojik tetkiğin sonuç bilgisi. +,-
   ya da sayısal bir değer olmak
   zorundadır.
 ayniFarkliKesi   Aynı kesi / seans bilgisi   String   1   Hayır   Değerler:
   1 Aynı seans + aynı kesi
   2 Farklı seans + farklı kesi
   3 Aynı seansta + farklı kesi
   4 Aynı seansta + farklı kesi + farklı klinik kod
   5 Aynı seansta + aynı kesi + farklı klinik kod

Tablo – 4.2.1.o: HastaYatisBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 bransKodu   BranĢ Kodu   String   4   Evet   YatıĢ iĢleminin yapıldığı branĢın kodu

 drTescilNo   Doktor tescil no   String   16   Evet   ĠĢlemi yapan doktorun tescil numarası.

 sutKodu   SUT Kodu   String   7   Evet   Yapılan iĢlemin SUT‟ da tanımlı olan kodu.

 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Evet   Kaydedilen hizmete ait tesis tarafından belirlenen
   numarası   numara. Bu numara medula tarafından üretilecek
   olan “islemSiraNo” ile tesislerin kayıtlarını
   eĢleĢtirebilmeleri amacıyla kullanılmalıdır.
 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Hayır   *Kaydedilen hizmete ait numaradır. Hizmet
   kaydederken   null   gönderilmelidir.   Kayıt
   sonrasında Medula tarafından doldurulup cevap
   olarak dönecektir.
 refakatciGunSayisi   Refakatçi Gün Sayısı   String   4   Hayır   Refakatçi yoksa boĢ gönderilmelidir.

 yatisBaslangicTarihi   YatıĢ BaĢlangıç Tarihi   String   10   Evet   dd.mm.yyyy formatında

 yatisBitisTarihi   YatıĢ BitiĢ Tarihi   String   10   Evet   dd.mm.yyyy formatında

Genel Sağlık Sigortası   72

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 ozelDurum   Özel Durum   String   1   Hayır   0: Organ,doku ve kök hücre nakli
   uygulanan hasta
   1: İşlem Tutarını Talep Etmiyorum
   2: 18 Yaş Öncesi Başlayan Ortodonti
   Tedavisi
   3: Acil İşlem (Hiperbarik Oksijen
   Tedavisinde acil gönderilmek istenen
   işlemler için)
   4: Yeşil kart Sağlık Bakanlığı sevkli
   hasta
   5: İmmünsuprese veya İmmün Yetmezliği
   Olan Hasta
   6:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu var.
   7:İş kazası, trafik kazası veya adli
   vaka'da nükseden veya devam eden tedavi
   8:Muayene katılım payından muaf olması
   için gerekli sağlık kurulu raporu yok.
   9:Yoğun bakımda paket işlem ödenmesi
   için gün doldurulmuştur
   "A", "Robotik cerrahi kullanılmış
   tedavi."

 aciklama   Açıklama   String   255   Hayır   Yatış açıklama alanı

Tablo – 4.2.1.m: KayitliIslemBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Sağlık tesisinin takip altındaki her iĢleme
   numarası   verdiği sıra numarası.
 islemSiraNo   ĠĢlem Sıra Numarası   String   15   Medula tarafından takip altındaki her iĢleme
   verilen sıra numarası.

Genel Sağlık Sigortası   73

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.2.1.n: HataliIslemBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 hataKodu   Hata Kodu   String   4   Hatanın kodu.

 hataMesaji   Hata Mesajı   String   N/A   Hataya ait açıklama

 hizmetSunucuRefNo   Hizmet sunucu referans   String   20   Sağlık tesisinin takip altındaki her iĢleme verdiği sıra
   numarası   numarası.
 oncekiIslemBilgisi   Önceki ĠĢlem Bilgisi   OncekiIslemBilgisiDVO   N/A   Bkz. Tablo 4.2.1.p

Tablo – 4.2.1.p: OncekiIslemBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 islemAdedi   ĠĢlem Adedi   Integer   ĠĢlem Adedi

 islemTarihi   ĠĢlem Tarihi   String   10   ĠĢlemin yapıldığı tarih “dd.mm.yyyy” formatında.

 saglikTesisKodu   Tesis Kodu   Integer   8   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 tesisAdi   Tesis Adı   String   100   Tesisin Adı

Tablo – 4.2.1.r: KanBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 isbtUniteNo   ĠSBT Ünite Numarası   String   13   ĠSBT Ünite Numarası

 isbtBilesenNo   ĠSBT BileĢen Numarası   String   8   ĠSBT BileĢen Numarası

 islemTarihi   ĠĢlem Tarihi   String   ĠĢlem Tarihi

 hizmetSunucuRefNo   Hizmet Sunucu Ref No   String   20   Sağlık tesisinin takip altındaki her iĢleme verdiği sıra numarası.

 sutKodu   Sut kodu   String   7   Sut Kodu

 drTescilNo   Dr Tescil No   String   16   Doktor Tescil Numarası

 adet   Adet   int   Adet

Genel Sağlık Sigortası   74

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 bransKodu   BranĢ   String   4   BranĢ Kodu

 islemSiraNo   ĠĢlem Sıra No   String   ĠĢlem Sıra No

 ozelDurum   Özel Durum   String   1   Özel Durum

4.2.2 HizmetKaydıOku Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 HizmetKaydiOku   HizmetOkuGirisDVO (bkz. Tablo 4.2.2.a)   HizmetOkuCevapDVO (bkz. Tablo 4.2.2.b)

Tablo – 4.2.2.a : HizmetOkuGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 islemSiraNumaralari   ĠĢlem Sıra Numaraları   String Array   N/A   Hayır   ĠslemSiraNo‟ ları üzerinden sadece belirlenen
   Array olarak   iĢlemleri okumak amacı ile kullanılmalıdır.
   BoĢ gelirse kayıtlı tüm iĢlemler okunur.
 hizmetSunucuRefNolari   Himet Referans Noları   String Array   N/A   Hayır   hizmetSunucuRefNo‟ları üzerinden sadece
   Array olarak   belirlenen iĢlemleri okumak amacı ile
   kullanılmalıdır. BoĢ gelirse kayıtlı tüm
   iĢlemler okunur.
   Not   :   islemSiraNumaralari   ve
   hizmetSunucuRefNolari her ikiside dolu
   olamaz.
 saglikTesisKodu   Tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 takipNo   Takip Numarası   String   N/A   Evet   Provizyon alma iĢlemi sonucu   GSS
   tarafından üretilen takip numarası.

Genel Sağlık Sigortası   75

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.2.2.b : HizmetOkuCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Açıklama
   uk
 hizmetler   Hizmet Bilgisi   HizmetDVO   N/A   Bkz. Tablo 4.2.2.c

 hastaBasvuruNo   Hasta BaĢvuru Numarası   String   10   Hasta kabulu sırasında verilen baĢvuru numarası.

 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000 (sıfır) ise iĢlem hatasız olarak
   sonuçlanmıĢtır. 0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.

Tablo – 4.2.2.c : HizmetDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 ameliyatveGirisimBilgileri   Ameliyat Bilgileri   AmeliyatveGirisimBilgisiDVO[   N/A   Bkz. Tablo 4.2.1.c
   array olarak   ]
   gönderilir
 digerIslemBilgileri   Diğer ĠĢlem Bilgileri   DigerIslemBilgisiDVO [ ]   N/A   Bkz. Tablo 4.2.1.d
   Array   olarak
   gönderilir
 disBilgileri   DiĢ Bilgileri array   DisBilgisiDVO[ ]   N/A   Bkz. Tablo 4.2.1.e
   olarak gönderilir
 ilacBilgileri   Ġlaç Bilgileri array   IlacBilgisiDVO[ ]   N/A   Bkz. Tablo 4.2.1.f
   olarak gönderilir
 konsultasyonBilgileri   Konsültasyon   KonsultasyonBilgisiDVO[ ]   N/A   Bkz. Tablo 4.2.1.g
   Bilgileri array olarak
   gönderilir
 malzemeBilgileri   Malzeme Bilgileri   MalzemeBilgisiDVO[ ]   N/A   Bkz. Tablo 4.2.1.h
   array olarak
   gönderilir
 muayeneBilgisi   Muayene Bilgisi   MuayeneBilgisiDVO   N/A   Bkz. Tablo 4.2.1.i

 tahlilBilgileri   Tahlil Bilgileri array   TahlilBilgisiDVO[ ]   N/A   Bkz. Tablo 4.2.1.j
   olarak gönderilir

Genel Sağlık Sigortası   76

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 takipNo   Takip Numarası   String   N/A

 tanilar   Tanılar array olarak   TaniBilgisiDVO[ ]   N/A   Bkz. Tablo 4.2.1.k
   gönderilir
 tetkikveRadyolojiBilgileri   Tetkik ve Radyoloji   TetkikveRadyolojiBilgisiDVO[   N/A   Bkz. Tablo 4.2.1.l
   Bilgileri array olarak   ]
   gönderilir
 hastaYatisBilgileri   Hasta YatıĢ Bilgileri   HastaYatisBilgisiDVO[ ]   N/A   Bkz. Tablo 4.2.1.o
   array olarak
   gönderilir
 odemeSorguDurum   Ödeme sorgunun   String   N/A
   durumu

4.2.3 HizmetKaydiIptal Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 HizmetKaydiIptal   HizmetIptalGirisDVO (bkz. Tablo 4.2.3.a)   HizmetIptalCevapDVO (bkz. Tablo 4.2.3.b)

Tablo – 4.2.3.a : HizmetIptalGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 islemSiraNumaralari   ĠĢlem Sıra Numaraları   String Array   N/A   Hayır   Sadece belirlenen iĢlemleri okumak amacı ile
   Array olarak   kullanılmalıdır. BoĢ gelirse kayıtlı tüm
   iĢlemler okunur.
 saglikTesisKodu   Tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 takipNo   Takip Numarası   String   N/A   Evet   Provizyon alma iĢlemi sonucu   GSS
   tarafından üretilen takip numarası.

Tablo – 4.2.3.b : HizmetIptalCevapDVO

Genel Sağlık Sigortası   77

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000 (sıfır) ise iĢlem hatasız olarak
   sonuçlanmıĢtır. 0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu
   alanda belirtilecektir.

4.3   Fatura Bilgisi Kayıt Metotları
4.3.1 FaturaKayit Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 FaturaBilgisiKaydet   FaturaGirisDVO (bkz. Tablo 4.3.1.a)   FaturaCevapDVO (bkz. Tablo 4.3.1.b)

Tablo – 4.3.1.a: FaturaGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 saglikTesisKodu   Tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 faturaTarihi   Fatura Tarihi   String   10   Evet   Tarih “dd.mm.yyyy” formatında.

 hastaBasvuruNo   Hastanın   BaĢvuru   String   N/A   Evet   Sağlık tesisi tarafından hastaya verilmiĢ olan baĢvuru
   Numarası   numarası.
 faturaRefNo   Faturanın Referans No   String   20   Evet   Faturanın tesis tarafından belirtilen referanas numarası

 hizmetDetaylari   Hizmet Detayları array   HizmetDetayDVO[]   N/A   Evet   Bkz. Tablo 4.3.1.c
   olarak

Tablo – 4.3.1.b: FaturaCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 sonucKodu   Sonuç kodu   String   4   iĢleminin sonucu 0000 (sıfır) ise iĢlem hatasız olarak
   sonuçlanmıĢtır. 0000‟dan farklı ise iĢlem hatalıdır.

Genel Sağlık Sigortası   78

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu
   alanda belirtilecektir.
 faturaTeslimNo   Fatura Teslim Numarası   String   N/A   Faturanın hatasız olarak kaydedildiğine dair döndürülen
   teslim numarası.
   Bu aĢamadan sonra, fatura teslim numarası, fatura
   iĢlemlerinde kullanılacaktır.
 faturaTutari   Fatura Tutarı   Double   Fatura için GSS tarafından hesaplanan tutar.

 hastaBasvuruNo   Hastanın BaĢvuru   String   N/A   Sağlık tesisi tarafından hastaya verilmiĢ olan baĢvuru
   Numarası   numarası.
 faturaRefNo   Faturanın Referans No   String   20   Faturanın tesis tarafından belirtilen referanas numarası

 hataliKayitlar   Hatalı kayıtlar array   FaturaHataDVO[ ]   NA   Faturanın hatalı olan kayıtlarının döndürüldüğü nesne
   olarak   Bkz. Tablo 4.3.1.d
 faturaDetaylari   Fatura Detayları array   FaturaDetayDVO[]   NA   Fatura detay bilgilerinin döndürüldüğü nesne
   olarak   Bkz. Tablo 4.3.1.e

Tablo – 4.3.1.c: HizmetDetayDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 aciklama   Açıklama   String   1000   Sağlık tesisi tarafından hastaya verilen hizmetin
   açıklaması.
 protokolNo   Protokol Numarası   String   Sağlık tesisi tarafından verilen protokol numarasıdır.

 taburcuKodu   Taburcu Kodu   String   1, "ġifa ile taburcu"
   2, "Haliyle taburcu"
   3, "Ölüm veya baĢka nedenle tedaviden vazgecme"
   4, "Eve gönderilme"
   5, "Aynı kapsamlı baska bir hastaneye sevk"
   6, "Daha kapsamlı baska bir hastaneye sevk"
   7, "Orta dereceli bir baska bakım kurulusuna sevk"
   8, "Aile hekimi bakımı altında eve gönderilme"
   9, "Hastane içinde baĢka bir branĢa sevk"
   10, "Vefat"
   11, "Diğer"

Genel Sağlık Sigortası   79

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 takipNo   Takip Numarası   String   N/A   Takip numarası

Tablo – 4.3.1.d: FaturaHataDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 takipNo   Takip numarası   String   N/A   Takip numarası

 hataKodu   Hata kodu   String   4   Hatanın kodu. 0000‟dan farklı ise hata vardır.

 hataMesaji   Hata mesajı   String   N/A   Hata açıklaması

Tablo – 4.3.1.e: FaturaDetayDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 takipNo   Takip numarası   String   N/A   Takip numarası

 takipToplamTutar   Fatura için hesaplanan   Double   Takip için hesaplanan toplam tutar GSS tarafından
   toplam tutar   gönderilecektir.
 islemDetaylari   ĠĢlem Detayları Array   IslemDetayDVO[]   N/A   ĠĢlem detay bilgilerinin döndürüldüğü nesne
   olarak   Bkz. Tablo 4.3.1.f

Tablo – 4.3.1.f: IslemDetayDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 islemSiraNo   ĠĢlem Sıra Numarası   String   20   Medula tarafından takip altındaki her iĢleme verilen sıra
   numarası.
 islemTutari   ĠĢlem Tutarı   Double   Takip altındaki iĢlemlerin kendine özgü tutarı.

4.3.2 FaturaIptal Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi

Genel Sağlık Sigortası   80

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 FaturaIptal   FaturaIptalGirisDVO (bkz. Tablo 4.3.2.a)   FaturaIptalCevapDVO (bkz. Tablo 4.3.2.b)

Tablo – 4.3.2.a: FaturaIptalGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 saglikTesisKodu   Tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 faturaTeslimNo   Fatura teslim numarası   String [] array   N/A   Evet   Silinecek fatura(lar)ın teslim numarası
   array olarak

Tablo – 4.3.2.b: FaturaIptalCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Açıklama
   uk
 sonucKodu   Sonuç kodu   String   4   iĢleminin sonucu 0000 (sıfır) ise iĢlem hatasız olarak
   sonuçlanmıĢtır. 0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 hataliKayitlar   Hatalı kayıtlar   FaturaIptalHataliKayitDVO [ ]   N/A   Silinemeyen fatura teslim numaralarının döndürüldüğü
   objedir.
   Bkz. Tablo 4.3.2.c

Tablo – 4.3.2.c: FaturaIptalHataliKayitDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Açıklama
   uk
 hataKodu   Hata kodu   String   4   Hatanın kodu

 hataMesaji   Hata mesajı   String   N/A   Hata açıklaması

 faturaTeslimNo   Fatura Teslim numarası   String   N/A   Hatadan dolayı silinemeyen fatura teslim numarası

4.3.3 FaturaOku Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi

Genel Sağlık Sigortası   81

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 FaturaOku   FaturaOkuGirisDVO (bkz. Tablo 4.3.3.a)   FaturaOkuCevapDVO (bkz. Tablo 4.3.3.b)

Tablo – 4.3.3.a: FaturaOkuGiris DVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 saglikTesisKodu   Tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ
   kodu
 faturaTeslimNo   Fatura teslim numarası   String   Evet *   Okunacak faturanın teslim numarası ,
   array olarak   fatura ref no boĢ ise dolu olmak
   zorundadır.
 faturaRefNo   Fatura referans no   String   20   Evet *   Okunacak faturanın referans numarasıdır.
   Fatura teslim no boĢ ise dolu olmak
   zorundadır.
 faturaTarihi   Fatura tarihi   String   Evet   Okunacak faturanın tarihidir. Faturanın
   tarihi dd.mm.yyyy formatındadır.

Tablo – 4.3.3.b: FaturaOkuCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Açıklama
   uk
 faturaRefNo   Fatura referans numarası   String   20   Okunan faturanın referans numarasıdır.

 faturaTarihi   Fatura tarihi   String   10   Faturanın tarihi dd.mm.yyyy formatında

 faturaTeslimNo   Fatura teslim numarası   String   N/A   Okunacak faturanın teslim numarası
   array olarak
 faturaTutari   Fatura tutarı   Double   Fatura için GSS tarafından hesaplanan tutar.

 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000 (sıfır) ise iĢlem hatasız olarak
   sonuçlanmıĢtır. 0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 faturaDetaylari   Faturanın Detay Bilgileri   FaturaCevapDetayDVO[]   N/A   Fatura detay bilgilerinin döndürüldüğü objedir.

Genel Sağlık Sigortası   82

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   Array olarak   Bkz. Tablo 4.3.3.c

Tablo – 4.3.3.c: FaturaCevapDetayDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Açıklama
   uk
 aciklama   Açıklama   String   255   Fatura Detay Bilgileri Açıklaması

 protokolNo   Protokol Numarası   String   20   Faturanın Protokol Numarası

 taburcuKodu   Taburcu Kodu   String   1, "ġifa ile taburcu"
   2, "Haliyle taburcu"
   3, "Tedaviden vazgecme"
   4, "Eve gönderilme"
   5, "Aynı kapsamlı baska bir hastaneye sevk"
   6, "Daha kapsamlı baska bir hastaneye sevk"
   7, "Orta dereceli bir baska bakım kurulusuna sevk"
   8, "Aile hekimi bakımı altında eve gönderilme"
   9, "Hastane içinde baĢka bir branĢa sevk"
   10, "Vefat"
   11, "Diğer"
 takipNo   Takip Numarası   String   N/A   Takip numarası.

 takipToplamTutar   Takip Toplam Tutarı   Double   Ġlgili takibin toplam tutarı.

 islemDetaylari   ĠĢlem Detay Bilgileri   IslemDetayDVO[ ]   N/A   ĠĢlem detay bilgilerinin döndürüldüğü nesne
   Array olarak   Bkz. Tablo 4.3.1.f

4.3.4 FaturaTutarOku Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 FaturaTutarOku   FaturaGirisDVO (bkz. Tablo 4.3.1.a)   FaturaCevapDVO (bkz. Tablo 4.3.1.b)

Tablo – 4.3.1.a: FaturaGirisDVO

Genel Sağlık Sigortası   83

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 saglikTesisKodu   Tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 faturaTarihi   Fatura Tarihi   String   10   Evet   Tarih “dd.mm.yyyy” formatında.

 hastaBasvuruNo   Hastanın   BaĢvuru   String   N/A   Evet   Sağlık tesisi tarafından hastaya verilmiĢ olan baĢvuru
   Numarası   numarası.
 faturaRefNo   Faturanın Referans No   String   20   Evet   Faturanın tesis tarafından belirtilen referanas numarası

 hizmetDetaylari   Hizmet Detayları array   HizmetDetayDVO[]   N/A   Evet   Bkz. Tablo 4.3.1.c
   olarak

Tablo – 4.3.1.b: FaturaCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 sonucKodu   Sonuç kodu   String   4   iĢleminin sonucu 0000 (sıfır) ise iĢlem hatasız olarak
   sonuçlanmıĢtır. 0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu
   alanda belirtilecektir.
 faturaTeslimNo   Fatura Teslim Numarası   String   N/A   Faturanın hatasız olarak kaydedildiğine dair döndürülen
   teslim numarası.
   Bu aĢamadan sonra, fatura teslim numarası, fatura
   iĢlemlerinde kullanılacaktır.
 faturaTutari   Fatura Tutarı   Double   Fatura için GSS tarafından hesaplanan tutar.

 hastaBasvuruNo   Hastanın BaĢvuru   String   N/A   Sağlık tesisi tarafından hastaya verilmiĢ olan baĢvuru
   Numarası   numarası.
 faturaRefNo   Faturanın Referans No   String   20   Faturanın tesis tarafından belirtilen referanas numarası

 hataliKayitlar   Hatalı kayıtlar array   FaturaHataDVO[ ]   NA   Faturanın hatalı olan kayıtlarının döndürüldüğü nesne
   olarak   Bkz. Tablo 4.3.1.d
 faturaDetaylari   Fatura Detayları array   FaturaDetayDVO[]   NA   Fatura detay bilgilerinin döndürüldüğü nesne
   olarak   Bkz. Tablo 4.3.1.e

Genel Sağlık Sigortası   84

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.3.1.c: HizmetDetayDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 aciklama   Açıklama   String   1000   Sağlık tesisi tarafından hastaya verilen hizmetin
   açıklaması.
 protokolNo   Protokol Numarası   String   Sağlık tesisi tarafından verilen protokol numarasıdır.

 taburcuKodu   Taburcu Kodu   String   1, "ġifa ile taburcu"
   2, "Haliyle taburcu"
   3, "Ölüm veya baĢka nedenle tedaviden vazgecme"
   4, "Eve gönderilme"
   5, "Aynı kapsamlı baska bir hastaneye sevk"
   6, "Daha kapsamlı baska bir hastaneye sevk"
   7, "Orta dereceli bir baska bakım kurulusuna sevk"
   8, "Aile hekimi bakımı altında eve gönderilme"
   9, "Hastane içinde baĢka bir branĢa sevk"
   10, "Vefat"
   11, "Diğer"
 takipNo   Takip Numarası   String   N/A   Takip numarası

Tablo – 4.3.1.d: FaturaHataDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 takipNo   Takip numarası   String   N/A   Takip numarası

 hataKodu   Hata kodu   String   4   Hatanın kodu. 0000‟dan farklı ise hata vardır.

 hataMesaji   Hata mesajı   String   N/A   Hata açıklaması

Tablo – 4.3.1.e: FaturaDetayDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 takipNo   Takip numarası   String   N/A   Takip numarası

Genel Sağlık Sigortası   85

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 takipToplamTutar   Fatura için hesaplanan   Double   Takip için hesaplanan toplam tutar GSS tarafından
   toplam tutar   gönderilecektir.
 islemDetaylari   ĠĢlem Detayları Array   IslemDetayDVO[]   N/A   ĠĢlem detay bilgilerinin döndürüldüğü nesne
   olarak   Bkz. Tablo 4.3.1.f

Tablo – 4.3.1.f: IslemDetayDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk Açıklama
 islemSiraNo   ĠĢlem Sıra Numarası   String   20   Medula tarafından takip altındaki her iĢleme verilen sıra
   numarası.
 islemTutari   ĠĢlem Tutarı   Double   Takip altındaki iĢlemlerin kendine özgü tutarı.

4.4   Rapor Bilgisi Kayıt Metotları
4.4.1 RaporBilgisiKaydet Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 RaporBilgisiKaydet   RaporGirisDVO (bkz. Tablo 4.4.1.a)   RaporCevapDVO (bkz. Tablo 4.4.1.b)

Tablo – 4.4.1.a RaporGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 analikRapor   Analık Raporu   AnalikIsgoremezlikRaporDVO   NA   Hayır   Analık ĠĢgöremezlik rapor kaydı için bu
   alan doldurulacaktır. Diğer alanlar
   NULL gönderilmelidir.
   Bkz Tablo 4.4.1.f
 dogumOncesiCalisabilirRapor   Doğum Öncesi   DogumOncesiCalisabilirRaporD   NA   Hayır   Doğum Öncesi ÇalıĢabilir Rapor kaydı
   ÇalıĢabilir Raporu   VO   için bu alan doldurulacaktır. Diğer
   alanlar NULL gönderilmelidir.
   Bkz Tablo 4.4.1.d
 dogumRapor   Doğum Raporu   DogumRaporDVO   NA   Hayır   Doğum Rapor kaydı için bu alan
   doldurulacaktır. Diğer alanlar NULL

Genel Sağlık Sigortası   86

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   gönderilmelidir.
   Bkz Tablo 4.4.1.e
 ilacRapor   Ġlaç Raporu   IlacRaporDVO   NA   Hayır   Ġlaç rapor (Ġlaç Kullanım ya da Ġlaç
   Muafiyet) kayıtları için bu alan
   doldurulacaktır. Diğer alanlar NULL
   gönderilmelidir.
   Bkz Tablo 4.4.1.h
 maluliyetRapor   Maluliyet Raporu   MaluliyetRaporDVO   NA   Hayır   Maluliyet rapor kaydı için bu alan
   doldurulacaktır. Diğer alanlar NULL
   gönderilmelidir.
   Bkz Tablo 4.4.1.j
 protezRapor   Protez Raporu   ProtezRaporDVO   NA   Hayır   Protez rapor kaydı için bu alan
   doldurulacaktır. Diğer alanlar NULL
   gönderilmelidir.
   Bkz Tablo 4.4.1.g
 tedaviRapor   Tedavi Raporu   TedaviRaporDVO   NA   Hayır   Tedavi rapor kaydı için bu alan
   doldurulacaktır. Diğer alanlar NULL
   gönderilmelidir.
   Bkz Tablo 4.4.1.i
 isgoremezlikRapor   ĠĢgöremezlik Raporu   IsgoremezlikRaporDVO   NA   Hayır   ĠĢgöremezlik Rapor (ĠĢ Kazası, Meslek
   Hastalığı ya da Hastalık) kayıtları için bu
   alan doldurulacaktır. Diğer alanlar
   NULL gönderilmelidir
   Bkz. Tablo 4.4.1.c
 kullaniciTesisKodu   Kullanıcı Tesis Kodu   Integer   Evet   Kullanıcının sağlık tesis kodu

Tablo – 4.4.1.b RaporCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 raporTakipNo   Rapora ait unique bilgi   Long   Kaydedilen her rapora ait sistem tarafından üretilen unique numaradır.

 analikRapor   Analık ĠĢgöremezlik   AnalikIsgoremezlikRapor   NA   Kaydedilen rapor analık iĢgöremezlik raporu ise bu obje dolu gelir.
   Raporu   DVO   Diğer objeler NULL gönderilmiĢtir.
   Bkz Tablo 4.4.1.f
 dogumOncesiCalisabilir   Doğum Öncesi   DogumOncesiCalisabilirR   NA   Kaydedilen rapor doğum öncesi çalıĢabilir raporu ise bu obje dolu
 Rapor   ÇalıĢabilir Raporu   aporDVO   gelir. Diğer objeler NULL gönderilmiĢtir

Genel Sağlık Sigortası   87

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   Bkz Tablo 4.4.1.d

 dogumRapor   Doğum Raporu   DogumRaporDVO   NA   Kaydedilen rapor doğum raporu ise bu obje dolu gelir. Diğer objeler
   NULL gönderilmiĢtir.
   Bkz Tablo 4.4.1.e
 ilacRapor   Ġlaç Raporu   IlacRaporDVO   NA   Kaydedilen rapor ilaç raporu (Ġlaç Kullanım ya da Ġlaç Muafiyet) ise bu
   obje dolu gelir. Diğer objeler NULL gönderilmiĢtir.
   Bkz Tablo 4.4.1.h
 maluliyetRapor   Maluliyet Raporu   MaluliyetRaporDVO   NA   Kaydedilen rapor maluliyet raporu ise bu obje dolu gelir. Diğer objeler
   NULL gönderilmiĢtir.
   Bkz Tablo 4.4.1.j
 protezRapor   Protez Raporu   ProtezRaporDVO   NA   Kaydedilen rapor protez raporu ise bu obje dolu gelir. Diğer objeler
   NULL gönderilmiĢtir.
   Bkz Tablo 4.4.1.g
 tedaviRapor   Tedavi Raporu   TedaviRaporDVO   NA   Kaydedilen rapor tedavi raporu ise bu obje dolu gelir. Diğer objeler
   NULL gönderilmiĢtir.
   Bkz Tablo 4.4.1.i
 isgoremezlikRapor   ĠĢgöremezlik Raporu   IsgoremezlikRaporDVO   NA   Kaydedilen rapor iĢgöremezlik raporu (ĠĢkazası, meslek hastalığı ya da
   hastalık) ise bu alan dolu gelir. Diğer objeler NULL gönderilmiĢtir
   Bkz. Tablo 4.4.1.c
 isgoremezlikRaporEkler   ĠĢgöremezlik Raporu   IsgoremezlikRaporEkDVO   NA   Tablo 4.4.1.ee
 i   Ekleri   []
 sonucAciklamasi   Sonuç Açıklaması   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 sonucKodu   Sonuç Kodu   Integer   ĠĢlem sonucunun kodu.
   0 (sıfır) - iĢlem hatasız olarak sonuçlanmıĢtır.
   0 dan farklı ise iĢlem hatalıdır.
 raporTuru   Rapor Türü   Integer   Kaydedilen raporun türü burada belirtilir.
   Değerleri:
   1 : Tedavi
   2 : ĠĢ Kazası
   3 : Meslek Hastalığı
   4 : Hastalık
   5 : Doğum Öncesi ÇalıĢabilir
   6 : Analık
   7 : Doğum
   8 : Protez

Genel Sağlık Sigortası   88

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   9 : Maluliyet
   10 : Ġlaç Kullanım
   11 : Ġlaç Muafiyet

Tablo – 4.4.1.c IsgoremezlikRaporDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporDVO   Rapor Bilgileri   RaporDVO   NA   Evet   Ana Rapor bilgileri burada gönderilmelidir
   Bkz. Tablo 4.6.1.k
 kontrolMu   Kontrol Mu   String   1   Evet   Değerleri:
   E : Evet (Kontrol)
   H : Hayır (ĠĢ baĢı)
 kontrolTarihi   Kontrol Tarihi   String   10   Evet   Kontrol E ise hastanın bir sonraki kontrol tarihi,
   Kontrol H ise hastanın iĢ baĢı tarihidir.
   (dd.mm.yyyy)
 hastaYatisVarMi   Hastanın YatıĢı Var Mı   String   1   Evet   Sigortalının hastanede yatıĢı varsa bu alan E
   olarak gönderilmeli ve hastaneye yatıĢ ve çıkıĢ
   tarihleri yatıslar array inde gönderilmelidir.
   Değerleri :
   E : Evet
   H : Hayır
 yatislar   YatıĢ bilgileri array   HastaYatisBilgisiDVO[]   NA   Hayır   hastaYatisVarMi alanı E gönderilmiĢse en az bir
   olarak gönderilir.   hasta yatıĢ bilgisi gönderilmelidir.
   Bkz. Tablo 4.4.1.l

Tablo – 4.4.1.d DogumOncesiCalisabilirRaporDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporDVO   Rapor Bilgileri   RaporDVO   NA   Evet   Bkz. Tablo 4.4.1.k

 bebekDogumTarihi   Bebek Doğum Tarihi   String   10   Evet   Bebeğin tahmini doğum tarihi. (dd.mm.yyyy)

 dogumIzniBaslangicTarihi   Doğum Ġzni BaĢlangıç   String   10   Evet   Doğum izninin baĢladığı tarih (dd.mm.yyyy)
   Tarihi

Genel Sağlık Sigortası   89

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.4.1.e DogumRaporDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporDVO   Rapor Bilgileri   RaporDVO   NA   Evet   Bkz. Tablo 4.4.1.k

 bebekDogumTarihi   Bebek Doğum Tarihi   String   10   Evet   Bebeğin doğum tarihi. (dd.mm.yyyy)

 cocukSayisi   Çocuk Sayısı   Integer   Evet   Doğan çocuk sayısı.

 canliCocukSayisi   Canlı Çocuk Sayısı   Integer   Evet   Canlı doğan çocuk sayısı.

 dogumTipi   Doğum Tipi   String   1   Evet   Değerleri:
   1 : Normal
   2 : Sezaryen
   3 : Forseps
 epizyotemi   Epizyotemi Mi   String   1   Hayır   Değerleri:
   E : Evet
   H : Hayır
 anesteziTipi   Anestezi Tipi   String   1   Hayır   Değerleri:
   1 : Genel
   2 : Spinal
   3 : Epidural
   4 : Lokal (Pudental)
 cocuklar   Çocuk Bilgileri array   CocukBilgisiDVO []   NA   Hayır   Canlı çocuk sayısı kadar çocuk bilgisi
   olarak gönderilecektir   gönderilmelidir.
   Bkz. Tablo 4.4.1.m

Tablo – 4.4.1.f   AnalikIsgoremezlikRaporDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporDVO   Rapor Bilgileri   RaporDVO   NA   Evet   Bkz. Tablo 4.4.1.k

 bebekDogumTarihi   Bebek Doğum Tarihi   String   10   Evet   Bebeğin tahmini doğum tarihi (dd.mm.yyyy)

 cocukSayisi   Çocuk Sayısı   Integer   Evet   Doğacak tahmini çocuk sayısı

Genel Sağlık Sigortası   90

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.4.1.g ProtezRaporDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporDVO   Rapor Bilgileri   RaporDVO   NA   Evet   Bkz. Tablo 4.4.1.k

 malzemeler   Protez malzeme   MalzemeBilgisiDVO[ ]   NA   Evet   Bkz Tablo 4.4.1.n
   bilgileri array olarak
   gönderilecektir.

Tablo – 4.4.1.h IlacRaporDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporDVO   Rapor Bilgileri   RaporDVO   NA   Evet   Bkz. Tablo 4.4.1.k

 raporEtkinMaddeler   Rapor Etkin Maddeleri   RaporEtkinMaddeDVO[ ]   Etkin Madde kodları Bkz. Tablo 4.4.1.ff

 takipFormuNo   Takip formu numarası   String   N/A   Hayır   Diyabet teĢhislerinden birisi ile ilaç raporu
   kaydediliyorsa hastanın takip formu numarası
   gönderilecek

Tablo – 4.4.1.i   TedaviRaporDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporDVO   Rapor Bilgileri   RaporDVO   NA   Evet   Bkz. Tablo 4.4.1.k

 islemler   Tedavi ĠĢlem bilgileri   TedaviIslemBilgisiDVO[ ]   NA   Evet   Sadece tedavi rapor türü olarak seçilen objeyi dolu
   array   olarak   gönderiniz. Diğerleri NULL olmalıdır.
   gönderilecektir.   Bkz. Tablo 4.4.1.o
 tedaviRaporTuru   Tedavi Rapor Türü   Ġnteger   NA   Evet   1: Diyaliz
   2: Hiperbarik Oksijen Tedavisi
   3: ESWT
   4: Tüpbebek Tedavisi
   5: Fizik Tedavi ve Rehabilitasyon
   6: ESWL

Genel Sağlık Sigortası   91

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.4.1.j   MaluliyetRaporDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporDVO   Rapor Bilgileri   RaporDVO   NA   Evet   Bkz. Tablo 4.4.1.k

 maluliyetYuzdesi   Maluliyet Yüzdesi   String   3   Evet   Maluliyet yüzdesi değeri 0 ile 100 arasında
   olmalıdır.
 aciklama   Açıklama   String   255   Hayır   Maluliyet raporu açıklaması

 bransGorusleri   BranĢ görüĢ bilgileri   BransGorusBilgisiDVO[]   NA   Evet   Bkz. Tablo 4.4.1.p
   array   olarak
   gönderilecektir

Tablo – 4.4.1.k RaporDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporBilgisi   Rapor Bilgisi   RaporBilgisiDVO   NA   Evet   Bkz. Tablo 4.4.1.r

 turu   Raporun türü   String   1   Evet   Değerleri:
   1 : Tedavi
   2 : ĠĢ Kazası
   3 : Meslek Hastalığı
   4 : Hastalık
   5 : Doğum Öncesi ÇalıĢabilir
   6 : Analık
   7 : Doğum
   8 : Protez
   9 : Maluliyet
   10 : Ġlaç Kullanım
   11 : Ġlaç Muafiyet
 baslangicTarihi   Rapor BaĢlangıç Tarihi   String   10   Hayır   Rapor baĢlangıç tarihi (dd.mm.yyyy)
   Protez ve Doğum öncesi çalıĢabilir raporu dıĢında
   kalan tüm raporlar için Evetdur.
 bitisTarihi   Rapor BitiĢ Tarihi   String   10   Hayır   Rapor bitis tarihi (dd.mm.yyyy)
   Protez raporu ve Doğum öncesi çalıĢabilir raporu
   dıĢında kalan tüm raporlar için Evetdur.

Genel Sağlık Sigortası   92

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 duzenlemeTuru   Rapor Düzenleme Türü   String   1   Evet   Değerleri:
   1 : Heyet
   2 : Tek Hekim
 hakSahibi   Hak Sahibi Bilgisi   HakSahibiBilgisiDVO   NA   Evet   Bkz. Tablo 4.4.1.s
   RaporBilgisiKaydetTakipNoDan   metodu
   kullanılıyorsa   bu   alan NULL   olarak
   gönderilmelidir. Takip Numarası kullanılarak hak
   sahibi bilgileri getirilecektir.
 protokolNo   Protokol Numarası   String   20   Hayır   Raporun protokol numarası

 protokolTarihi   Protokol Tarihi   String   10   Hayır   Raporun protokol tarihi (dd.mm.yyyy)

 durum   Rapor Durumu   String   1   Hayır   Bu alan boĢ gönderilecektir.
   Değerleri :
   1 : Taslak
 aciklama   Açıklama   String   1000   Hayır   Raporun açıklaması

 doktorlar   Doktor bilgileri array   DoktorBilgisiDVO[]   NA   Evet   Bkz. Tablo 4.4.1.t
   olarak gönderilecektir
 tanilar   Tani bilgileri array   TaniBilgisiDVO[]   NA   Hayır   Bkz. Tablo 4.4.1.u
   olarak gönderilecektir   Ġlaç raporlarında gönderilmeyecek.
 teshisler   TeĢhis Bilgileri   TeshisBilgisiDVO[]   NA   Hayır   Bkz. Tablo 4.4.1.v
   Ġlaç raporlarında gönderilmeyecek.
 ilacTeshisler   Ġlaç TeĢhis Bilgileri   IlacTeshisBilgiDVO[ ]   NA   Hayır   Ġlaç raporlarında gönderilmesi zorunlu.
   Bkz. Tablo 4.4.1.gg
 takipNo   Takip No   String   N/A   Hayır   Provizyon alma iĢlemi sonucu GSS tarafından
   üretilen takip numarası.
   RaporBilgisiKaydetTakipNoDan metodu
   kullanılıyorsa bu alan doludur.
 klinikTanı   Klinik Tanı   String   255   Hayır   Klinik tanı

Tablo – 4.4.1.l   HastaYatisBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 yatisTarihi   Hastane YatıĢ Tarihi   String   10   Evet   Hastaneye yatıĢ tarihi (dd.mm.yyyy)

Genel Sağlık Sigortası   93

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 cikisTarihi   Hastaneden ÇıkıĢ Tarihi   String   10   Evet   Hastaneden çıkıĢ tarihi (dd.mm.yyyy)

Tablo – 4.4.1.m CocukBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 cinsiyet   Cinsiyet   String   1   Evet   Doğan çocuğun cinsiyeti
   Değerleri:
   K : Kız
   E : Erkek
 kilo   Kilo   String   5   Evet   Doğan çocuğun kilosu (örn: 3,45)

 dogumSaati   Doğum Saati   String   5   Evet   Doğum Saati (ss:dd)

Tablo – 4.4.1.n MalzemeBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 malzemeKodu   Protez Malzeme Kodu   String   20   Hayır   malzemeTuru = 1 ya da 2 ise bu alan
   doldurulmalıdır.
 malzemeAdi   Protez Malzeme Adı   String   200   Hayır   malzemeTuru = 3 ise bu alan doldurulmalıdır.

 malzemeTuru   Protez Malzeme Türü   String   1   Evet   Değerleri:
   1 : BUT kodlu
   2 : Emekli Sandığı Protokol kodlu
   3 : kodsuz malzeme
 adet   Protez Malzeme sayısı   Integer   Evet   Malzeme adedi.

Tablo – 4.4.1.o TedaviIslemBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 diyalizRaporBilgisi   Diyaliz Rapor Bilgisi   DiyalizRaporBilgisiDVO   NA   Hayır   Kaydedilen rapor diyaliz raporu ise bu obje dolu
   gelir. Diğer objeler NULL gönderilmiĢtir.
   Bkz. Tablo 4.4.1.w

Genel Sağlık Sigortası   94

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 eswlRaporBilgisi   ESWL Rapor Bilgisi   ESWLRaporBilgisiDVO   NA   Hayır   Kaydedilen rapor ESWL raporu ise bu obje dolu
   gelir. Diğer objeler NULL gönderilmiĢtir.
   Bkz. Tablo 4.4.1.x
 eswtRaporBilgisi   ESWT Rapor Bilgisi   ESWTRaporBilgisiDVO   NA   Hayır   Kaydedilen rapor ESWT raporu ise bu obje dolu
   gelir. Diğer objeler NULL gönderilmiĢtir.
   Bkz. Tablo 4.4.1.y
 ftrRaporBilgisi   FTR Rapor Bilgisi   FTRRaporBilgisiDVO   NA   Hayır   Kaydedilen rapor FTR raporu ise bu obje dolu
   gelir. Diğer objeler NULL gönderilmiĢtir.
   Bkz. Tablo 4.4.1.z
 hotRaporBilgisi   HOT Rapor Bilgisi   HOTRaporBilgisiDVO   NA   Hayır   Kaydedilen rapor HOT raporu ise bu obje dolu
   gelir. Diğer objeler NULL gönderilmiĢtir.
   Bkz. Tablo 4.4.1.aa
 tupBebekRaporBilgisi   Tüp   Bebek   Rapor   TupBebekRaporBilgisiDVO   NA   Hayır   Kaydedilen rapor tüp bebek raporu ise bu obje
   Bilgisi   dolu gelir. Diğer objeler NULL gönderilmiĢtir.
   Bkz. Tablo 4.4.1.bb

Tablo – 4.4.1.p BransGorusBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 bransKodu   BranĢ Kodu   String   4   Evet   GörüĢ bildiren branĢın Sağlık Bakanlığı kodu.

 aciklama   Açıklama   String   255   Evet   BranĢın görüĢü

Tablo – 4.4.1.r RaporBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporTesisKodu   Rapor Tesis Kodu   Integer   Evet   Raporun düzenlendiği sağlık tesisi kodu
   RaporBilgisiKaydetTakipNoDan   metodu
   kullanılıyorsa sağlık tesisi kodu takip numarası
   kullanılarak bulunacağı için bu alan dikkate
   alınmayacaktır.
 tarih   Rapor Tarihi   String   10   Evet   Rapor tarihi (dd.mm.yyyy)

   NOT : Rapor veriliĢ tarihi bilgisi girilmelidir.

Genel Sağlık Sigortası   95

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 no   Rapor No   String   20   Evet   Rapor numarası

Tablo – 4.4.1.s HakSahibiBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 tckimlikNo   T.C. Kimlik Numarası   String   11   Hayır   Sigortalının T.C. Kimlik numarası, Karne No ve
   Sosyal Güvenlik numarası girilmemiĢ ise
   girilmelidir.
 karneNo   Karne No   String   Hayır   Sigortalının karne numarası T.C. Kimlik numarası
   girilmemiĢ ise girilmelidir.
 sosyalGuvenlikNo   Sosyal   Güvenlik   String   Hayır   Sigortalının sosyal güvenlik numarası T.C. Kimlik
   Numarası   numarası girilmemiĢ ise girilmelidir.
 yakinlikKodu   Yakınlık Kodu   String   4   Hayır   Bağkur‟lu hastalar için kullanılacaktır. Diğer
   devredilen kurumlara ait hastalar için boĢ
   bırakılacaktır.

   Bağkurlu hastaların 4 haneli yakınlık kodu bu
   alanda gönderilmelidir.
 sigortaliTuru   Sigortalı Türü   String   1   Evet   Kullanılacak kodlar :
   1 : ÇalıĢan
   2 : Emekli
   3 : Diğer
 devredilenKurum   Sosyal   Güvenlik   String   1   Evet   Sosyal güvenlik kurumları, SGK adı altında
   Numarası   birleĢmeden önce hastanın hangi güvenlik
   kurumuna bağlı olduğu.

   Kullanılacak Kodlar:
   1 : SSK
   2 : Bağkur
   3 : Emekli Sandığı
   4 : YeĢil Kart
   5 : Vatansız ve sığınmacılar
   6 : 2022 sayılı 65 yaĢını doldurmuĢ muhtaç,
   güçsüz ve kimsesiz Türk vatandaĢlarına aylık
   bağlanması hakkında kanun hükümlerine göre

Genel Sağlık Sigortası   96

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   aylık alan kiĢiler
   7: 1005 sayılı Ġstiklal Madalyası verilmiĢ
   bulunanlara vatani hizmet tertibinden Ģeref aylığı
   bağlanması hakkında kanun hükümlerine göre
   Ģeref aylığı alan kiĢiler
   10: 2828 sayılı Sosyal Hizmetler ve Çocuk
   Esirgeme Kurumu kanunu hükümlerine göre
   korunma, bakım ve rehabilitasyon hizmetlerinden
   ücretsiz faydalanan kiĢiler
   12: S.G.K.
   14 : Mütekabiliyet esası da dikkate alınmak
   Ģartıyla, oturma izni almıĢ yabancı ülke
   vatandaĢlarından yabancı bir ülke mevzuatı
   kapsamında sigortalı olmayan kiĢiler,
   15 : 25/8/1999 tarihli ve 4447 sayılı Kanun
   gereğince iĢsizlik ödeneği ve ilgili kanunları
   gereğince kısa çalıĢma ödeneğinden
   yararlandırılan kiĢiler,
   17 : Yukarıdaki bentlerin dıĢında kalan ve baĢka
   bir ülkede sağlık sigortasından yararlanma hakkı
   bulunmayan vatandaĢlar, isteğe tabi sigortalılar
   18 : 18 yaĢ altı sosyal güvenlik kapsamında
   olmayan kiĢiler

   Not:
   3292 sayılı Vatani Hizmet Tertibi Aylıklarının
   bağlanması hakkında kanun hükümlerine göre
   aylık alan kiĢiler,
   2330 sayılı Nakdi tazminat ve aylık bağlanması
   hakkında kanun hükümlerine göre aylık alan
   kiĢiler,
   Harp Malullüğü aylığı alanlar ile Terörle
   Mücadele kanunu kapsamında aylık alan kiĢiler,
   2913 sayılı Dünya Olimpiyat ve Avrupa ġamp.
   KazanmıĢ sporculara ve bunların ailelerine aylık
   bağlanması hakkında kanun hükümlerine göre
   aylık alan kiĢiler için devredilen kurum kodu

Genel Sağlık Sigortası   97

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   olarak Emekli Sandığı (3) göndermeleri
   gerekmektedir.

 provizyonTipi   Provizyon Tipi   String   1   Evet   Kullanılacak Kodlar:
   N : Normal
   I : ĠĢ kazası
   A : Acil
   T : Trafik kazası
   V : Adli Vaka
   M : Meslek hastalığı
   K : Kurum Sevki
   C :Acil Hal
   H :BulaĢıcı Hastalık
   R :KoruyucuSağlık
   L: Analık
   G :Afet SavaĢ Grev Lokavt
   U :Bakıma Muhtaç
   D: Doğal Afet
 provizyonTarihi   Provizyon Tarihi   String   10   Evet   Müstahaklık için girilmesi gereken provizyon
   tarihi. Rapor tarihi değil, rapor düzenlenmiĢ
   muayenenin açılıĢ tarihidir. (dd.mm.yyyy)
 adi   Sigortalının adı   String   50   Hayır   Bu alan boĢ bırakılacaktır.

 soyadi   Sigortalının soyadı   String   50   Hayır   Bu alan boĢ bırakılacaktır.

Tablo – 4.4.1.t   DoktorBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 drTescilNo   Doktor Tescil Numarası   String   16   Evet   Doktorun tescil numarası

 drAdi   Doktor Adı   String   50   Hayır   Doktorun adı

 drSoyadi   Doktor Soyadı   String   50   Hayır   Doktorun soyadı

 drBransKodu   Doktor BranĢ Kodu   String   4   Evet   Doktorun branĢının Sağlık Bakanlığı kodu

Genel Sağlık Sigortası   98

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 tipi   Tipi   String   1   Evet   Değerleri :
   1 : Raporu Ġsteyen Doktor
   2 : Raporu Düzenleyen Doktor

Tablo – 4.4.1.u TaniBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 taniKodu   Tanı Kodu   String   10   Evet   Tanının ICD 10 Kodu

Tablo – 4.4.1.v TeshisBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 baslangicTarihi   Rapor BaĢlangıç Tarihi   String   10   Evet   Rapor baĢlangıç tarihi (dd.mm.yyyy)

 bitisTarihi   Rapor BitiĢ Tarihi   String   10   Evet   Rapor bitis tarihi (dd.mm.yyyy)

 teshisKodu   TeĢhis Kodu   Integer   Evet   Rapora ait teĢhis kodu

Tablo – 4.4.1.w DiyalizRaporBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 refakatVarMi   Refakat Var mı   String   NA   Evet   E : Evet
   H : Hayır

 seansGun   Seans Gün Sayısı   Integer   Evet   Rapora ait Seans Gün Sayısı

 seansSayi   Seans Sayısı   Integer   Evet   Rapora ait Seans Sayısı

 butKodu   But Kodu   String   NA   Evet   But ĠĢlem Kodu

Tablo – 4.4.1.x ESWLRaporBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama

Genel Sağlık Sigortası   99

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   uk   mi?
 butKodu   But Kodu   String   NA   Evet   But ĠĢlem Kodu

 eswlRaporuTasSayisi   TaĢ Sayısı   Integer   Evet   Rapora ait TaĢ Sayısı

 eswlRaporuSeansSayisi   Seans Sayısı   Integer   Evet   Rapora Ait Seans Sayısı

 bobrekBilgisi   Rapor böbrek   taraf   Integer   Evet   1-Sağ Böbrek
   bilgisi   2-Sol Böbrek
 eswlRaporuTasBilgileri   ESWL Raporu   TaĢ   ESWLTasBilgisiDVO [ ]   NA   Evet   Bkz. Tablo 4.4.1.cc
   bilgileri

Tablo – 4.4.1.y ESWTRaporBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 eswtVucutBolgesiKodu   ESWT Vücut Bölgesi   Integer   Evet   12:Sağ Omuz Bölgesi
   Kodu   13:Sol Omuz Bölgesi
   14: Sağ Dirsek Bölgesi
   15: Sol Dirsek Bölgesi
   16: Sağ El-El Bileği Bölgesi
   17: Sol El-El Bileği Bölgesi
   18: Sağ Kalça Bölgesi
   19: Sol Kalça Bölgesi
   20: Sağ Diz Bölgesi
   21: Sol Diz Bölgesi
   22: Sağ Ayak-Ayak Bileği Bölgesi
   23: Sol Ayak-Ayak Bileği Bölgesi

 seansGun   Seans Gün Sayısı   Integer   Evet   Rapora ait Seans Gün Sayısı

 seansSayi   Seans Sayısı   Integer   Evet   Rapora ait Seans Sayısı

 butKodu   But Kodu   String   NA   Evet   But ĠĢlem Kodu

Tablo – 4.4.1.z FTRRaporBilgisiDVO

Genel Sağlık Sigortası   100

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 ftrVucutBolgesiKodu   FTR Vücut   Bölgesi   Integer   Evet   1: Yüz Bölgesi(Temporomandi bular eklem ve
   Kodu   fasial sinir uygulamaları, sağ ve sol uygulama tek
   uygulama olarak ödenir.)
   2: Boyun Bölgesi(Servikal Uygulama)
   3: Sırt Bölgesi(Torakal- Dorsal Uygulamalar)
   4: Bel Bölgesi(Lumbosakral Uygulamalar)
   12:Sağ Omuz Bölgesi
   13:Sol Omuz Bölgesi
   14: Sağ Dirsek Bölgesi
   15: Sol Dirsek Bölgesi
   16: Sağ El-El Bileği Bölgesi
   17: Sol El-El Bileği Bölgesi
   18: Sağ Kalça Bölgesi
   19: Sol Kalça Bölgesi
   20: Sağ Diz Bölgesi
   21: Sol Diz Bölgesi
   22: Sağ Ayak-Ayak Bileği Bölgesi
   23: Sol Ayak-Ayak Bileği Bölgesi
   11: Tüm Vücut Bölgesi
 seansGun   Seans Gün Sayısı   Integer   Evet   Rapora ait Seans Gün Sayısı

 seansSayi   Seans Sayısı   Integer   Evet   Rapora ait Seans Sayısı

 butKodu   But Kodu   String   NA   Evet   But ĠĢlem Kodu

 tedaviTuru   Tedavi türü   String   1   Evet   A:Ayaktan
   Y:Yatarak

Tablo – 4.4.1.aa HOTRaporBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 seansGun   Seans Gün Sayısı   Integer   Evet   Rapora ait Seans Gün Sayısı

 seansSayi   Seans Sayısı   Integer   Evet   Rapora ait Seans Sayısı

Genel Sağlık Sigortası   101

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 tedaviSuresi   Tedavi Süresi   Integer   Evet   Rapor Tedavi Süresi

Tablo – 4.4.1.bb TupBebekRaporBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 tupBebekRaporTuru   Tüp Bebek Türü   Integer   Evet   1: Bir hastalığın tedavisi amacıyla uygulanan tüp
   bebek iĢlemleri
   2: Diğer tüp bebek tedavisi iĢlemleri
 butKodu   But Kodu   String   NA   Evet   But ĠĢlem Kodu

Tablo – 4.4.1.cc ESWLTasBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 tasBoyutu   TaĢ Boyut Bilgisi   String   NA   Evet   TaĢ Boyut bilgisi mm cinsinden(Örnek 2x5)

 tasLokalizasyonKodu   TaĢ   Lokalizasyonu   Integer   Evet   2-Alt Üreter
   Kodu   3-Üst Üreter
   4-Böbrek

Tablo – 4.4.1.ee IsgoremezlikRaporEkDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 aciklama   Açıklama   String   NA   Evet   Açıklama

 bitisTarihi   BitiĢ Tarihi   String   NA   Evet   bitis tarihi (dd.mm.yyyy)

 durum   Durum   String   NA   Evet   1: Ġlk
   2: Ek
 duzenlemeTuru   Düzenleme Türü   String   NA   Evet   1: Heyet
   2: Tek Hekim
 hastaYatisVarMi   Hasta YatıĢı Var mı?   String   1   Evet   Sigortalının hastanede yatıĢı varsa bu alan E
   olarak gönderilmeli ve hastaneye yatıĢ ve çıkıĢ
   tarihleri yatıslar array inde gönderilmelidir.

Genel Sağlık Sigortası   102

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   Değerleri :
   E : Hastane YatıĢlı
   H : Hastane YatıĢsız
 kontrolMu   Kontrol mü?   String   NA   Evet   E: Evet
   H: Hayır
 kontrolTarihi   Kontrol Tarihi   String   NA   Evet   Kontrol Tarihi (dd.mm.yyyy)

 protokolNo   Protokol No   String   NA   Hayır   Protokol Tarihi

 protokolTarihi   Protokol Tarihi   String   NA   Hayır   Protokol Tarihi (dd.mm.yyyy)

 yatislar   YatıĢ bigileri   HastaYatisBilgisiDVO[ ]   NA   Evet   hastaYatisVarMi alanı E gönderilmiĢse en az bir
   hasta yatıĢ bilgisi gönderilmelidir.
   Bkz. Tablo 4.4.1.l
 raporBilgisiDVO   Rapor Bilgisi   RaporBilgisiDVO   NA   Evet   Bkz. Tablo 4.4.1.r

 doktorlar   Doktor Bilgileri   DoktorBilgisiDVO[ ]   NA   Evet   Bkz. Tablo 4.4.1.t

 Tanilar   Tanılar   TaniBilgisiDVO[ ]   NA   Evet   Bkz. Tablo 4.4.1.u

 kullaniciTesisKodu   Kullanıcı Tesis Kodu   Integer   Evet   Kullanıcının sağlık tesis kodu

Tablo – 4.4.1.ff RaporEtkinMaddeDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 etkinMaddeKodu   Etkin Madde Kodu   String   Evet   Etkin Madde Kodu

 kullanimDoz1   Kullanım Doz 1   Integer   Hayır   Günde kaç kez kullanılacağı Ör: 3(günde üç defa)

 kullanimDoz2   Kullanım Doz 2   Integer   Hayır   Bir seferde kullanılak doz miktarı Ör:1 tab,100 IU
   gibi
 kullanimDozBirim   Doz birimi   String   1   Hayır   1-Adet
   2- Mililitre
   3-Miligram
   4-Gram
   5-Damla
   6-Ünite

Genel Sağlık Sigortası   103

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   7-Kutu
   8-Mikrogram
   9- Mikrolitre
   A- Bin Ünite
   B- Milyon Ünite
 kullanimPeriyot   Kullanım Periyot   Integer   Hayır   Varsa ilacın kullanılacağı zaman Ör:7 günde bir,1
   yılda bir gibi
 kullanimPeriyotBirim   Kullanım Periyot Birim   String   1   Hayır   1-Dakika
   2-Saat
   3-Gün
   4-Hafta
   5-Ay
   6-Yıl
   7- Ömür Boyu

Tablo – 4.4.1.gg IlacTeshisBilgiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 baslangicTarihi   Rapor BaĢlangıç Tarihi   String   10   Evet   Rapor baĢlangıç tarihi (dd.mm.yyyy)

 bitisTarihi   Rapor BitiĢ Tarihi   String   10   Evet   Rapor bitis tarihi (dd.mm.yyyy)

 teshisKodu   TeĢhis Kodu   Integer   Evet   Rapora ait teĢhis kodu

 ICD10Kodu   Tanı Listesi   TaniBilgisiDVO[] ICD10Kodu   Evet   Rapora ait tanı kodları

4.4.2 TakipNoileRaporBilgisiKaydet Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 TakipNoileRaporBilgisiKaydet RaporGirisDVO (bkz. Tablo 4.4.1.a)   RaporCevapDVO (bkz. Tablo 4.4.1.b)

Genel Sağlık Sigortası   104

GSS Medula Web Servisleri Kullanım Kılavuzu   z

4.4.3 RaporBilgisiBul Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 RaporBilgisiBul   RaporSorguDVO (bkz. Tablo 4.4.3.a)   RaporCevapDVO (bkz. Tablo 4.4.1.b)

Tablo – 4.4.3.a RaporSorguDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gere   Açıklama
   kli
   mi?
 raporBilgisi   Rapor Bilgisi   RaporOkuDVO   Evet   Bkz. Tablo 4.4..3.c

 kullaniciTesisKodu   Kullanıcı Tesis Kodu   Integer   Evet   Kullanıcı tesis Kodu

Tablo – 4.4.3.c RaporOkuDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporTesisKodu   RaporVeren Tesis Kodu   Ġnteger   Evet   Raporu veren tesisin kodu

 no   Rapor Numarası   String   20   Evet   Raporun numarası

 tarih   Rapor Tarihi   String   10   Evet   “dd.mm.yyyy” formatında olmalıdır.

 Turu   Raporun Türü   String   1   Evet   Raporun türü
   Değerleri:
   1 : Tedavi
   2 : ĠĢ Kazası
   3 : Meslek Hastalığı
   4 : Hastalık
   5 : Doğum Öncesi ÇalıĢabilir
   6 : Analık
   7 : Doğum
   8 : Protez
   9 : Maluliyet
   10 : Ġlaç Kullanım

Genel Sağlık Sigortası   105

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   11 : Ġlaç Muafiyet

4.4.4 RaporBilgisiSil Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 RaporBilgisiSil   RaporSorguDVO (bkz. Tablo 4.4.3.a)   RaporCevapDVO (bkz. Tablo 4.4.1.b)

4.4.5 RaporUzat Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 RaporUzat   IsgoremezlikRaporEkDVO   (bkz.   Tablo RaporUzatCevapDVO (bkz. Tablo 4.4.5.b)
   4.4.5.a)

Tablo – 4.4.5.a IsgoremezlikRaporEkDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 raporBilgisi   Rapor Bilgisi   RaporBilgisiDVO   NA   Evet   Bkz. Tablo 4.4.1.r

 bitisTarihi   BitiĢ Tarihi   String   10   Evet   Raporun yeni bitiĢ tarihi (dd.mm.yyyy)

 duzenlemeTuru   Düzenleme Türü   String   10   Evet   Değerler:
   1 : Heyet
   2 : Tek Hekim
 kontrolMu   Kontrol Mu   String   1   Evet   Değerler :
   E : Evet (Kontrol)
   H : Hayır (ĠĢ BaĢı)
 kontrolTarihi   Kontrol Tarihi   String   10   Evet   Kontrol E ise hastanın bir sonraki kontrol tarihi,
   Kontrol H ise hastanın iĢ baĢı tarihidir.

Genel Sağlık Sigortası   106

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   (dd.mm.yyyy)

 protokolNo   Protokol No   String   20   Hayır   Protokol numarası

 protokolTarihi   Protokol Tarihi   String   10   Hayır   Protokol Tarihi (dd.mm.yyyy)

 durum   Durum   String   1   Hayır   Bu alan boĢ bırakılacaktır.

 aciklama   Açıklama   String   255   Hayır   ĠĢgöremezlik rapor uzatma açıklaması

 hastaYatisVarMi   Hastaneye YatıĢı Var   String   1   Evet   Değerler:
   Mı   1 : Evet
   2 : Hayır
 yatislar   YatıĢ bilgileri array   HastaYatisBilgisiDVO[]   NA   Hayır   Bkz. Tablo 4.4.1.l
   olarak gönderilir.   hastaYatisVarMi alanı E gönderilmiĢse en az bir
   hasta yatıĢ bilgisi gönderilmesi zorunludur.
 doktorlar   Doktor bilgileri array   DoktorBilgisiDVO[]   NA   Evet   Bkz. Tablo 4.4.1.t
   olarak gönderilecektir
 tanilar   Tani bilgileri array   TaniBilgisiDVO[]   NA   Evet   Bkz. Tablo 4.4.1.u
   olarak gönderilecektir
 kullaniciTesisKodu   Kullanıcı Tesis Kodu   Integer   Evet   Kullanıcının Sağlık Tesisi kodu

Tablo – 4.4.5.b RaporUzatCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç Kodu   Integer   ĠĢlem sonucunun kodu.
   0 (sıfır) - iĢlem hatasız olarak sonuçlanmıĢtır.
   0 dan farklı ise iĢlem hatalıdır.
 sonucAciklamasi   Sonuç Açıklaması   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 isgoremezlikRaporEk   ĠĢgöremezlik Raporu Eki   IsgoremezlikRaporEkDVO   NA   Bkz. Tablo 4.4.5.a

4.4.6 IlacRaporDuzelt Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi

Genel Sağlık Sigortası   107

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 IlacRaporDuzelt   IlacRaporDuzeltDVO (bkz. Tablo 4.4.6.a)   RaporCevapDVO (bkz. Tablo 4.4.1.b)

Tablo – 4.4.6.a IlacRaporDuzeltDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 drTescilNo   Dr diploma tescil   String   20   ĠĢlem sonucunun kodu.
   numarası   0 (sıfır) - iĢlem hatasız olarak sonuçlanmıĢtır.
   0 dan farklı ise iĢlem hatalıdır.
 duzeltmeBilgisi   Aciklama   String   2000   Ġlaç raporuna ek açıklama.

 duzeltmeTarihi   Düzeltmenin yapıldığı   String   10   “dd.mm.yyyy” formatında olmalıdır.
   tarih
 raporNo   Rapor Numarası   String   20   Raporun numarası

 raporTarihi   Rapor Tarihi   String   10   “dd.mm.yyyy” formatında olmalıdır.

 raporTuru   Rapor Türü   String   1   10 : Ġlaç Kullanım

 tesisKodu   Raporu veren tesis kodu   Integer   Raporu veren tesis kodu

 raporEtkinMaddeler   Etkin maddeler   RaporEtkinMaddeDVO[ ]   Bkz. Tablo – 4.4.1.ff

 tanilar   ICD10 tanılar   TaniBilgisiDVO[ ]   Bkz. Tablo 4.2.1.k

4.4.7 RaporBilgisiBulRaporTakipNodan Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 RaporBilgisiBulRaporTakipNodan RaporOkuRaporTakipNodanDVO   (bkz.   Tablo RaporCevapDVO (bkz. Tablo 4.4.1.b)
   4.4.7.a)

Tablo – 4.4.7.a RaporOkuRaporTakipNodanDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?

Genel Sağlık Sigortası   108

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 raporTakipNo   Rapor Takip Numarası   String   NA   Evet   Rapor Takip Numarası

 kullaniciTesisKodu   Kullanıcı Tesis Kodu   Integer   Evet   Kullanıcının sağlık tesis kodu

4.4.8 RaporBilgisiBulTCKimlikNodan Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 RaporBilgisiBulTCKimlikNodan RaporOkuTCKimlikNodanDVO   (bkz.   Tablo RaporCevapTCKimlikNodanDVO(bkz.   Tablo
   4.4.8.a)   4.4.8.b)

Tablo – 4.4.8.a RaporOkuTCKimlikNodanDVO
 Parametre Adı   Açık Adı   Tipi   Uzunl Gerekli   Açıklama
   uk   mi?
 tckimlikNo   Rapor Takip Numarası   String   NA   Evet   Rapor Takip Numarası

 turu   Raporun türü   String   1   Evet   Değerleri:
   1 : Tedavi
   2 : ĠĢ Kazası
   3 : Meslek Hastalığı
   4 : Hastalık
   5 : Doğum Öncesi ÇalıĢabilir
   6 : Analık
   7 : Doğum
   8 : Protez
   9 : Maluliyet
   10 : Ġlaç Kullanım
   11 : Ġlaç Muafiyet
 kullaniciTesisKodu   Kullanıcı Tesis Kodu   Integer   Evet   Kullanıcının sağlık tesis kodu

Tablo – 4.4.8.b RaporCevapTCKimlikNodanDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama

Genel Sağlık Sigortası   109

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 raporlar   Raporlar   RaporCevapDVO[ ]   NA   (bkz. Tablo 4.4.1.b)

 sonucAciklamasi   Sonuç Açıklaması   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 sonucKodu   Sonuç Kodu   Integer   ĠĢlem sonucunun kodu.
   0 (sıfır) - iĢlem hatasız olarak sonuçlanmıĢtır.
   0 dan farklı ise iĢlem hatalıdır.

4.5   Yardımcı Web Servis Metotları
4.5.1 SaglikTesisiAra Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 SaglikTesisiAra   SaglikTesisiAraGirisDVO (bkz. Tablo 4.5.1.a)   SaglikTesisiAraCevapDVO (bkz. Tablo 4.5.1.b)

Tablo – 4.5.1.a: SaglikTesisiAraGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 saglikTesisKodu   Tesis kodu   Integer   Evet   Bu metodu kullanan sağlık tesisinin kodu.

 saglikTesisAdi   Tesis adı   String   100   Hayır   Aranan sağlık tesisinin adı. Birkaç harf ile arama yapılabilmektedir.

 tesisIlKodu   Tesisin il kodu   String   2   Hayır   Aranan sağlık tesisinin il kodu

 tesisKodu   Tesis kodu   Integer   Hayır   Aranan sağlık tesisinin kodu biliniyorsa, diğer bilgilerinin getirilmesi
   için bu alan kullanılabilir. Değilse boĢ bırakılmalıdır.
 tesisTuru   Tesisin türü   String   2   Hayır   Aranan sağlık tesisinin tür kodu. Tesis tür kodu bilgisi için Sıkça
   Sorulan Sorular bölümüne bakınız.

Tablo – 4.5.1.b : SaglikTesisiAraCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.

Genel Sağlık Sigortası   110

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 tesisler   Tesis bilgileri aray   SaglikTesisiListDVO[ ]   NA   Bkz. Tablo 4.5.1.c
   olarak gönderilir

Tablo – 4.5.1.c : SaglikTesisiListDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 tesisIl   Tesisin il kodu   String   2   Tesisin il kodu

 tesisAdi   Tesis adı   String   100   Tesis adı

 tesisKodu   Tesisin kodu   Integer   Tesisin kodu

 tesisSinifKodu   Tesis sınıf kodu   String   2   Tesis sınıf kodu

 tesisTuru   Tesisin türü   String   2   Aranan sağlık tesisinin tür kodu. Tesis tür kodu bilgisi için Sıkça
   Sorulan Sorular bölümüne bakınız.

4.5.2 DoktorAra Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 DoktorAra   DoktorAraGirisDVO (bkz. Tablo 4.5.2.a)   DoktorAraCevapDVO (bkz. Tablo 4.5.2.b)

Tablo – 4.5.2.a: DoktorAraGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 drAdi   Doktor adı   String   30   Hayır   Aranan doktorun adı

 drSoyadi   Doktor soyadı   String   30   Hayır   Aranan doktorun soyadı

 drBransKodu   Doktor uzmanlık kodu   String   4   Hayır   Aranan doktorun branĢ kodu

 drDiplomaNo   Doktor diploma no   String   20   Hayır   Aranan doktorun diploma numarası

Genel Sağlık Sigortası   111

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 drTescilNo   Doktor tescil no   String   16   Hayır   Aranan doktorun diploma tescil numarası

 saglikTesisKodu   Sağlık tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

Tablo – 4.5.2.b : DoktorAraCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 doktorlar   Doktor bilgileri array   DoktorListDVO[ ]   Bkz. Tablo 4.5.2.c
   olarak gönderilir

Tablo – 4.5.2.c : DoktorListDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 drAdi   Doktor adı   String   30   Doktor adı

 drSoyadi   Doktor soyadı   String   30   Doktor soyadı

 drDiplomaNo   Doktor diploma no   String   20   Doktor diploma no

 drTescilNo   Doktor tescil no   String   16   Doktorun diploma tescil numarası

4.5.3 TakipAra Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 TakipAra   TakipAraGirisDVO (bkz. Tablo 4.5.3.a)   TakipAraCevapDVO (bkz. Tablo 4.5.3.b)

Tablo – 4.5.3.a: TakipAraGirisDVO

Genel Sağlık Sigortası   112

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 hastaTCK   Hastanın TC Kimlik   String   11   Evet   Hastanın TC Kimlik Numarası
   Numarası
 baslangicTarihi   Takip numarasının   String   10   Evet   “dd.mm.yyyy” formatında olmalıdır.
   aranacağı baĢlangıç tarihi
 bitisTarihi   Takip numarasının   String   10   Evet   “dd.mm.yyyy” formatında olmalıdır.
   aranacağı bitiĢ tarihi   Not : baĢlangıĢ ve bitiĢ tarih aralığı 1 ay dan fazla olamaz.
 sevkDurumu   Sevk bildirimi yapılmıĢ   String   1   Evet   E : Gönderilir ise hasta adına bildirilen aralıktaki sevk bildirimi
   yada yapılmamıĢ   yapılmıĢ takipleri getirir. (Tesis farketmeksizin)
   takipleri belirler   H : Gönderilir ise bildirilen aralıkta tesisin o hasta adına aldığı
   takiplerini getirir.
 saglikTesisKodu   Tesis kodu   Integer   Evet   Takibi arayan tesisin kodu

Tablo – 4.5.3.b : TakipAraCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   NA   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 takipler   Takip bilgileri aray   TakipDVO[]   NA   TakipDVO (bkz. Tablo 4.1.2.b)
   olarak gönderilir

4.5.4 IlacAra Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 IlacAra   IlacAraGirisDVO (bkz. Tablo 4.5.4.a)   IlacAraCevapDVO (bkz. Tablo 4.5.4.b)

Tablo – 4.5.4.a: IlacAraGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?

Genel Sağlık Sigortası   113

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 barkod   Ġlacın barkod numarası   String   13   Hayır   Ġlacın barkod numarası

 ilacAdi   Ġlacın adı   String   50   Hayır   Ġlacın adı

 saglikTesisKodu   Tesis kodu   int   Evet   Takibi arayan tesisin kodu

Tablo – 4.5.4.b : IlacAraCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 ilaclar   Ġlac bilgileri aray olarak   IlacListDVO[]   N/A   Bkz. Tablo 4.5.4.c
   gönderilir

Tablo – 4.5.4.c : IlacListDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 ilacFiyatlari   Ġlaç fiyat bilgisi   FiyatListDVO[]   NA   Bkz. Tablo 4.5.4.d

 kullanimBirimi   Ġlaç kullanım birimi   double   Ġlaç kullanım birimi

 barkod   Ġlaç barkodu   String   13   Ġlaç barkodu

 ilacAdi   Ġlaç adı   String   50   Ġlaç adı

Tablo – 4.5.4.d : FiyatListDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 fiyat   Ġlaç fiyat bilgisi   double   Ġlaç fiyat bilgisi

   NOT :T.C. Sağlık Bakanlığı tarafından yayınlanan KDV‟li

Genel Sağlık Sigortası   114

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   fiyatlardır.Ödeme Sorgulamada bu fiyat üzerinden indirim oranları ve
   KDV düĢülerek fiyat hesaplanmaktadır.
 gecerlilikTarihi   Ġlaç geçerlilik tarihi   String   10   Ġlaç geçerlilik tarihi

4.5.5 getOrneklenmisTakipler Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 getOrneklenmisTakipler   OrneklenmisTakiplerGirisDVO (bkz. Tablo 4.5.5.a)   OrneklenmisTakiplerCevapDVO (bkz. Tablo 4.5.5.b)

Tablo – 4.5.5.a : OrneklenmisTakiplerGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?
 evrakId   Evrak Referans No   Integer   Evet

 tesisKodu   Sağlık tesis kodu   Integer   Evet

Tablo – 4.5.5.b : OrneklenmisTakiplerCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 tesisKodu   Tesis Kodu   Integer   OrneklenmiĢ takipleri arayan tesisin kodu

 takipler   Takip numaraları array   String[]   Takip numaraları
   olarak gönderilir

Genel Sağlık Sigortası   115

GSS Medula Web Servisleri Kullanım Kılavuzu   z

4.5.6 kesintiYapilmisIslemler Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 kesintiYapilmisIslemler   EvrakKesintiGirisDVO (bkz. Tablo 4.5.6.a)   EvrakKesintiCevapDVO (bkz. Tablo 4.5.6.b)

Tablo – 4.5.6.a : EvrakKesintiGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?
 evrakReferansNo   Evrak Referans No   Integer   Evet

 tesisKodu   Sağlık tesis kodu   Integer   Evet

Tablo – 4.5.6.b : EvrakKesintiCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 evrakReferansNo   Evrak Referans No   Integer   Kesinti yapılmıĢ evrağa ait evrak referans numarası

 EvrakKesintiIslemDVO   Kesinti yapılan islemler   String[]   Bkz. Tablo 4.5.6.c
   array olarak gönderilir

Tablo – 4.5.6.c : EvrakKesintiIslemDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 takipNo   Takip No   String   N/A   Takip numarası

 islemSiraNo   ĠĢlem Sıra No   String   20   Hizmetin iĢlem sıra numarası

Genel Sağlık Sigortası   116

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 islemTarihi   islemTarihi   Date   Hizmetin yapıldığı iĢlem tarihi

 sutKodu   SUT Kodu   String   15   SUT Kodu

 islemAdi   SUT iĢlem adı   String   100   SUT Kodunun adı

 tutar   SUT kodu iĢlem tutari   double   SUT koduna ait iĢlem tutari

 kesintiTutari   Kesinti Tutarı   double   Ġnceleyici tarafından yapılmıĢ kesinti tutarı

 aciklama   Açıklama   String   255   Ġnceleyici tarafından yapılmıĢ kesintiye ait açıklama

 grupTuru   grupTuru   String   1   Ayaktan, Yatarak ve Günübirlik bilgileri içerir

 grupAdi   grupAdi   String   100   Ödeme grubunu gösterir bilgileri içerir

4.5.7 etkinMaddeSutKuraliGetir Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 etkinMaddeSutKuraliGetir   EtkinMaddeSUTGirisDVO (bkz. Tablo 4.5.7.a)   EtkinMaddeSUTCevapDVO (bkz. Tablo 4.5.7.b)

Tablo – 4.5.7.a : EtkinMaddeSUTGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 etkinMaddeKodu   Evrak Referans No   String   Evet   Etkin Madde kodu

 saglikTesisiKodu   Sağlık tesis kodu   Integer   Evet   Sağlık Tesisi kodu

 raporTarihi   Rapor Tarihi   String   Evet   Raporun yazılacağı tarih

Tablo – 4.5.7.b : EtkinMaddeSUTCevapDVO

Genel Sağlık Sigortası   117

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sutKurallari   Evrak Referans No   EtkinMaddeSUTKuraliDVO[ ]   Etkin Madde Kodunun kuralları Bkz. Tablo 4.5.7.c

 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız
   sonuçlanmıĢtır. 0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu
   alanda belirtilecektir.

Tablo – 4.5.7.b : EtkinMaddeSUTKuraliDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 bransKuralUygulama   BranĢ kural   String   N/A   BranĢ listesindeki branĢlarda ve/veya Ģeklinde uygulanacağı
   Uygulama ġekli   bilgisi
 branslar   BranĢlar   BransListDVO[]   N/A   Raporda bulunan doktorların branĢlarının listesi

 duzenlemeTuru   Düzenleme Türü   String   N/A   Heyet veya Tek Hekim sonucu döner

 teshisler   TeĢhisler   TeshisDVO[]   N/A   Raporda olması gereken teĢhislerin listesi

 tesisler   Tesisler   String[ ]   N/A   Raporun yazılması gereken tesisler

 kuralID   Kural ID   Integer   N/A   Kuralın IDsi

 sertifikalar   Sertifikalar   String[]   N/A   Raporda bulunan doktorların sertifika listesi

Tablo – 4.5.7.c : TeshisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 kodu   TeĢhis Kodu   int   N/A   TeĢhis Kodu

 adi   TeĢhis Adı   String   N/A   TeĢhis Adı

Tablo – 4.5.7.d : BransListDVO

 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama

Genel Sağlık Sigortası   118

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 bransKodu   BranĢ Kodu   String   N/A   BranĢ Kodu

 bransAdi   BranĢ Adı   String   N/A   BranĢ Adı

4.5.8 etkinMaddeleriOku Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 etkinMaddeleriOku   EtkinMaddeOkuGirisDVO (bkz. Tablo 4.5.8.a)   EtkinMaddeOkuCevapDVO (bkz. Tablo 4.5.8.b)

Tablo – 4.5.8.a : EtkinMaddeOkuGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 saglikTesisiKodu   Sağlık tesis kodu   Integer   Evet   Sağlık Tesisi kodu

Tablo – 4.5.8.b : EtkinMaddeOkuCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 etkinMaddeler   Etkin Maddeler   EtkinMaddeDVO [ ]   Etkin Madde Bkz. Tablo 4.5.8.c

 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız
   sonuçlanmıĢtır. 0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu
   alanda belirtilecektir.
Tablo – 4.5.8.c : EtkinMaddeDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 etkinMaddeKodu   Etkin Madde Kodu   String   N/A   Etkin Madde Kodu

 etkinMaddeAdi   Etkin Madde Adı   String   N/A   Etkin Madde Adı

 adetMiktar   Adet Miktar   String   N/A   Adet Miktar

 icerikMiktari   Ġçerik Miktarı   String   N/A   Ġçerik Miktarı

Genel Sağlık Sigortası   119

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 form   Form   String   N/A   Form

4.5.9 teshisleriOku Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 etkinMaddeleriOku   TeshisOkuGirisDVO (bkz. Tablo 4.5.9.a)   TeshisOkuCevapDVO (bkz. Tablo 4.5.9.b)

Tablo – 4.5.9.a : TeshisOkuGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 saglikTesisiKodu   Sağlık tesis kodu   Integer   Evet   Sağlık Tesisi kodu

Tablo – 4.5.9.b : TeshisOkuCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 teshisler   TeĢhisler   TeshisDVO[ ]   TeĢhisler Bkz. Tablo 4.5.9.c

 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız
   sonuçlanmıĢtır. 0000‟dan farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu
   alanda belirtilecektir.

Tablo – 4.5.9.c : TeshisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 kodu   Kodu   Integer   N/A   TeĢhis kodu

 adi   Adı   String   N/A   TeĢhis Adı

Genel Sağlık Sigortası   120

GSS Medula Web Servisleri Kullanım Kılavuzu   z

4.5.10   katılımPayıUcreti Metodu

   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 katilimPayiUcreti   KatilimPayiGirisDVO (bkz. Tablo 4.5.10.a)   KatilimPayiCevapDVO (bkz. Tablo 4.5.10.b)

Tablo – 4.5.10.a : KatilimPayiGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?
 evrakRefNo   Evrak Referans No   Integer   Evet

 saglikTesisKodu   Sağlık tesis kodu   Integer   Evet

Tablo – 4.5.10.b : KatilimPayiCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.
 evrakRefNo   Evrak Referans No   Integer   Kesinti yapılmıĢ evrağa ait evrak referans numarası

 KatilimPayiDVO   Katılım Payı alınan   String[]   Bkz. Tablo 4.5.10.c
   islemler array olarak
   gönderilir

Tablo – 4.5.10.c : KatilimPayiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 takipNo   Takip No   String   N/A   Takip numarası

 muayeneKatilimTutari   Muayene Katılım Payı   Double   Takip numarasına ait muayene katılım payı tutarı
   Tutarı

Genel Sağlık Sigortası   121

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 malzemeKatilimTutari   Malzeme Katılım Payı   Double   Takip numarasına ait malzeme katılım payı tutarı
   Tutarı
 tupBebekKatilimTutari   Tüp Bebek Katılım Payı   Double   Takip numarasına ait tüp bebek katılım payı tutarı
   Tutarı

4.6   Takip Formu Kayıt Metotları
4.6.1 takipFormuKaydet Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 takipFormuKaydet   TakipFormuKaydetGirisDVO (bkz. Tablo 4.6.1.a)   TakipFormuKaydetCevapDVO (bkz. Tablo 4.6.1.b)

Tablo – 4.6.1.a : TakipFormuKaydetGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 diabetTakipFormu   Diabetes Mellitus Takip   DiabetTakipFormuKayitD   Evet   Diabetes Mellitus Takip Formu Bilgileri Bkz. Tablo
   Formu   VO   4.6.1.c
 kullaniciTesisKodu   Sağlık tesis kodu   Integer   Evet   Sağlık Tesisi kodu

Tablo – 4.6.1.b : TakipFormuKaydetCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 diabetTakipFormu   Diabetes Mellitus Takip   DiabetTakipFormuDVO   Diabetes Mellitus Takip Formu Bilgileri Bkz. Tablo 4.6.1.d
   Formu
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.

Tablo – 4.6.1.c : DiabetTakipFormuKayitDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama

Genel Sağlık Sigortası   122

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 tcKimlikNo   TC Kimlik Numarası   String   11   Evet   Hastaya ait TC kimlik numarası

 ad   Ad   String   N/A   Evet   Ad bilgisi

 soyad   Soyad   String   N/A   Evet   Soyad bilgisi

 cepTel   Cep Telefonu   String   10   Evet   Cep Telefonu numarası Örn: 5xxxxxxxxx

 protokolNo   Protokol No   String   N/A   Evet   Protokol numarası

 vizitTarihi   Vizit Tarihi   String   10   Evet   Hastanın vizit tarihi. “dd.mm.yyyy” formatında

 saglikTesisiKodu   Sağlık tesis kodu   Integer   Evet   Sağlık Tesisi kodu

 cinsiyet   Hastanın cinsiyeti   String   1   Evet   Değerler: E : Erkek
   K : Kadın
 ikametTuru   Ġkamet Türü   Integer   Evet   Değerler:
   1: Ġl Merkezi
   2: Ġlçe Merkezi
   3:Belde
   4:Köy
   5:Mezra
   6:Diğer
 doktorBilgileri   Doktor Bilgileri   TakipFormuDoktorBilgisi   Evet   Bkz. Tablo 4.6.1.e
   DVO[ ]
 tani   Hasta Tanısı   String   Evet   Tanı ICD10 kodu

 taniTarihi   Tanı Tarihi   String   10   Evet   Hastanı tanıyı aldığı ilk tarih

 diabetEgitimi   Diabet Eğitimi Bilgisi   TakipFormuDiabetEgitimi   Evet   Bkz. Tablo 4.6.1.f
   DVO
 tibbiBeslenmeTedavisi   Tıbbı Beslenme Tedavisi   Integer   Evet   Değerler:
   (TBT)   1: TBT önerilmiĢ -> TBT'ye uyuyor.
   2: TBT önerilmiĢ -> TBT'ye ara sıra uyuyor.
   3: TBT önerilmiĢ -> TBT'ye hiç uyuyor.
   4: TBT önerilmiĢ -> Bilinmiyor.
   5: TBT önerilmemiĢ.
   6: Bilinmiyor
 egzersiz   Egzersiz   Integer   Evet   Değerler:

Genel Sağlık Sigortası   123

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   1: Egzersi ÖnerilmiĢ -> Düzenli egzersiz yapıyor
   2: Egzersi ÖnerilmiĢ -> Düzensiz egzersiz yapıyor.
   3: Egzersi ÖnerilmiĢ -> Egzersiz yapmıyor.
   4: Egzersi ÖnerilmiĢ -> Egzersiz için uygun bir hasta
   değil.
   5: Egzersi ÖnerilmiĢ -> Bilinmiyor.
   6: Egzersi ÖnerilmemiĢ
   7: Bilinmiyor
 hastaliklar   Hastalıklar   TakipFormuHastalikDVO[   Hastanın DM haricindeki hastalıkları. Bkz. Tablo
   ]   4.6.1.g
 basvuruNedeni   BaĢvuru Nedeni   Integer   Evet   Değerler:
   1: Genel Kontrol
   2: Hastalığı ile iliĢkili rutin muayene ve kontrol
   3: BaĢka bir branĢtan konsültasyon amaçlı
   4: Hastalığı ile iliĢkili akut metabolik
   komplikasyonlar
   5: Hastalığı ile iliĢkili akut kronik komplikasyon
   6: Ġlaç Yazdırma
 aliskanliklar   AlıĢkanlıklar   TakipFormuAliskanlikDV   Hastanın alıĢkanlıkları: Bkz. Tablo 4.6.1.h
   O[ ]
 glukoMetre   Gluko Metre   Strign   1   Evet   Değerler:
   V:Var
   Y:Yok
   B:Bilinmiyor
 kanSekeriTakipSayisi   Kan Ģekeri takip sayısı   Integer   Evet   Günlük Kan Ģekeri takip sayısı

 kullanilanIlaclar   Hastanın Kullandığı Ġlaç   TakipFormuKullanilanIlac   Bkz. Tablo 4.6.1.i
   Bilgileri   larDVO[ ]
 sistolikKanBasinci   Sistolik Kan Basıncı   Integer   Sistolik Kan Basıncı Değeri

 diyastolikKanBasinci   Diyastolik Kan Basıncı   Integer   Diyasistolik Kan Basıncı Değeri

 boy   Boy   Double   Evet   Hastanın boy bilgisi

 kilo   Kilo   Double   Evet   Hastanın Kilo Bilgisi

 vki   VKĠ   Double   Evet   Vücut kitle indeksi değeri Örn: 22.3

Genel Sağlık Sigortası   124

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 apg   APG   Double   Evet   Açlık Kan ġekeri değeri, Eğer bilinmiyorsa 0(sıfır)

 tpg   TPG   Double   Evet   Tokluk Kan ġekeri değeri, Eğer bilinmiyorsa 0(sıfır)

 hbA1c   HbA1c   Double   Evet   HbA1c değeri, Eğer bilinmiyorsa 0(sıfır)

 kreatinin   Kreatinin   Double   Evet   Kreatinin değeri, Eğer bilinmiyorsa 0(sıfır)

 trigliserid   Trigliserid   Double   Evet   Trigliserid değeri, Eğer bilinmiyorsa 0(sıfır)

 ldlKol   LDL-Kol   Double   Evet   LDL-Kol değeri, Eğer bilinmiyorsa 0(sıfır)

 hdlKol   HDL-Kol   Double   Evet   HDL-Kol değeri, Eğer bilinmiyorsa 0(sıfır)

 alt   ALT   Double   Evet   ALT değeri, Eğer bilinmiyorsa 0(sıfır)

 antiGAD   AntiGAD   String   1   Evet   Değerler:
   P:Pozitif
   N:Negatif
   B:Bilinmiyor
 ekg   EKG   Integer   Evet   Değerler:
   1:Normal
   2:Patolojik
   3:Bilinmiyor
 mikroalbuminuri   Mikroalbuminüri   String   1   Evet   Değerler:
   V:Var
   Y:Yok
   B:Bilinmiyor
 gozMuayenesi   Göz Muayenesi   Integer   Evet   Değerler:
   1: Normal
   2: Nonproliferatif RP
   3: Proliferatif RP
   4: Maküla Dönemi
   5: Katarakt
   6: Glokom
   7: Bilinmiyor
 periferikSensoryal   Periferik Sensoryal   String   1   Evet   Değerler:
   Nöropati   V:Var
   Y:Yok

Genel Sağlık Sigortası   125

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   B:Bilinmiyor

 koronerArterH   Koroner Arter H   String   1   Değerler:
   V:Var
   Y:Yok
   B:Bilinmiyor
 serebrovaskulerH   Serebrovasküler H   String   1   Evet   Değerler:
   V:Var
   Y:Yok
   B:Bilinmiyor
 ayakMuayenesi   Ayak Muayenesi   String   1   Evet   Değerler:
   V:Diabetik ülser var
   Y:Diabetik ülser yok
   B:Bilinmiyor
 akutKomplikasyon   Akut komplikasyonu   Integer   Evet   Akut Komplikasyon(Son 3 ay içinde)
   Değerler:
   1: YaĢanmadı
   2:DKA
   3:HHD
   4: Hipoglisemi
 yatisGun   Hasta YatıĢ Gün   Integer   Evet   Hastanın vizite yatıĢ gün sayısı

 ĠnsulinPompasi   Ġnsülin Pompasının olup   String   1   Evet   Değerler:
   olmadığı bilgisi   V:Var
   Y:Yok
   B:Bilinmiyor
 insulinPompasiVerTarih   Ġnsülin Pompası VeriliĢ   String   10   Ġnsülin Pompası VerilmiĢ ise VeriliĢ Tarihi
 i   tarihi
 insulinPompasiDegTarih   Ġnsülin Pompası   String   10   Ġnsülin Pompası VerilmiĢ ise DeğiĢtirme Tarihi
 i   DeğiĢtirme tarihi

Tablo – 4.6.1.d : DiabetTakipFormuDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 takipFormuNo   Takip Formu No   String   Kayıt sonucu sistem tarafından verilen takip formu numarası

 tcKimlikNo   TC Kimlik Numarası   String   11   Hastaya ait TC kimlik numarası

Genel Sağlık Sigortası   126

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 ad   Ad   String   N/A   Ad bilgisi

 soyad   Soyad   String   N/A   Soyad bilgisi

 cepTel   Cep Telefonu   String   10   Cep Telefonu numarası Örn: 5xxxxxxxxx

 protokolNo   Protokol No   String   N/A   Protokol numarası

 vizitTarihi   Vizit Tarihi   String   10   Hastanın vizit tarihi. “dd.mm.yyyy” formatında

 saglikTesisiKodu   Sağlık tesis kodu   Integer   Sağlık Tesisi kodu

 cinsiyet   Hastanın cinsiyeti   String   1   Değerler: E : Erkek
   K : Kadın
 ikametTuru   Ġkamet Türü   Integer   Değerler:
   1: Ġl Merkezi
   2: Ġlçe Merkezi
   3:Belde
   4:Köy
   5:Mezra
   6:Diğer
 doktorBilgileri   Doktor Bilgileri   TakipFormuDoktorBilgisi   Bkz. Tablo 4.6.1.e
   DVO[ ]
 tani   Hasta Tanısı   String   Hasta Tanı ICD10 kodu

 taniTarihi   Tanı Tarihi   String   10   Hastanı tanıyı aldığı ilk tarih

 diabetEgitimi   Diabet Eğitimi Bilgisi   TakipFormuDiabetEgitimi   Bkz. Tablo 4.6.1.f
   DVO
 tibbiBeslenmeTedavisi   Tıbbı Beslenme Tedavisi   Integer   Değerler:
   (TBT)   1: TBT önerilmiĢ -> TBT'ye uyuyor.
   2: TBT önerilmiĢ -> TBT'ye ara sıra uyuyor.
   3: TBT önerilmiĢ -> TBT'ye hiç uyuyor.
   4: TBT önerilmiĢ -> Bilinmiyor.
   5: TBT önerilmemiĢ.
   6: Bilinmiyor
 egzersiz   Egzersiz   Integer   Değerler:
   1: Egzersi ÖnerilmiĢ -> Düzenli egzersiz yapıyor
   2: Egzersi ÖnerilmiĢ -> Düzensiz egzersiz yapıyor.

Genel Sağlık Sigortası   127

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   3: Egzersi ÖnerilmiĢ -> Egzersiz yapmıyor.
   4: Egzersi ÖnerilmiĢ -> Egzersiz için uygun bir hasta değil.
   5: Egzersi ÖnerilmiĢ -> Bilinmiyor.
   6: Egzersi ÖnerilmemiĢ
   7: Bilinmiyor
 hastaliklar   Hastalıklar   TakipFormuHastalikDVO[   Hastanın DM haricindeki hastalıkları. Bkz. Tablo 4.6.1.g
   ]
 basvuruNedeni   BaĢvuru Nedeni   Integer   Değerler:
   1: Genel Kontrol
   2: Hastalığı ile iliĢkili rutin muayene ve kontrol
   3: BaĢka bir branĢtan konsültasyon amaçlı
   4: Hastalığı ile iliĢkili akut metabolik komplikasyonlar
   5: Hastalığı ile iliĢkili akut kronik komplikasyon
   6: Ġlaç Yazdırma
 aliskanliklar   AlıĢkanlıklar   TakipFormuAliskanlikDV   Hastanın alıĢkanlıkları: Bkz. Tablo 4.6.1.h
   O[ ]
 glukoMetre   Gluko Metre   Strign   1   Değerler:
   V:Var
   Y:Yok
   B:Bilinmiyor
 kanSekeriTakipSayisi   Kan Ģekeri takip sayısı   Integer   Günlük Kan Ģekeri takip sayısı

 kullanilanIlaclar   Hastanın Kullandığı Ġlaç   TakipFormuKullanilanIlac   Bkz. Tablo 4.6.1.i (Ġnsulin için ünitesi yazılacak)
   Bilgileri   larDVO[ ]
 sistolikKanBasinci   Sistolik Kan Basıncı   Integer   Sistolik Kan Basıncı Değeri

 diyastolikKanBasinci   Diyastolik Kan Basıncı   Integer   Diyasistolik Kan Basıncı Değeri

 boy   Boy   Double   Hastanın boy bilgisi

 kilo   Kilo   Double   Hastanın Kilo Bilgisi

 vki   VKĠ   Double   Vucüt kitle indeksi değeri

 apg   APG   Double   Açlık Kan ġekeri değeri, Eğer bilinmiyorsa 0(sıfır)

 tpg   TPG   Double   Tokluk Kan ġekeri değeri, Eğer bilinmiyorsa 0(sıfır)

Genel Sağlık Sigortası   128

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 hbA1c   HbA1c   Double   HbA1c değeri, Eğer bilinmiyorsa 0(sıfır)

 kreatinin   Kreatinin   Double   Kreatinin değeri, Eğer bilinmiyorsa 0(sıfır)

 trigliserid   Trigliserid   Double   Trigliserid değeri, Eğer bilinmiyorsa 0(sıfır)

 ldlKol   LDL-Kol   Double   LDL-Kol değeri, Eğer bilinmiyorsa 0(sıfır)

 hdlKol   HDL-Kol   Double   HDL-Kol değeri, Eğer bilinmiyorsa 0(sıfır)

 alt   ALT   Double   ALT değeri, Eğer bilinmiyorsa 0(sıfır)

 antiGAD   AntiGAD   String   1   Değerler:
   P:Pozitif
   N:Negatif
   B:Bilinmiyor
 ekg   EKG   Integer   Değerler:
   1:Normal
   2:Patolojik
   3:Bilinmiyor
 mikroalbuminuri   Mikroalbuminüri   String   1   Değerler:
   V:Var
   Y:Yok
   B:Bilinmiyor
 gozMuayenesi   Göz Muayenesi   Integer   Değerler:
   1: Normal
   2: Nonproliferatif RP
   3: Proliferatif RP
   4: Maküla Dönemi
   5: Katarakt
   6: Glokom
   7: Bilinmiyor
 periferikSensoryal   Periferik Sensoryal   String   1   Değerler:
   Nöropati   V:Var
   Y:Yok
   B:Bilinmiyor
 koronerArterH   Koroner Arter H   String   1   Değerler:
   V:Var
   Y:Yok

Genel Sağlık Sigortası   129

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   B:Bilinmiyor

 serebrovaskulerH   Serebrovasküler H   String   1   Değerler:
   V:Var
   Y:Yok
   B:Bilinmiyor
 ayakMuayenesi   Ayak Muayenesi   String   1   Değerler:
   V:Diabetik ülser var
   Y:Diabetik ülser yok
   B:Bilinmiyor
 akutKomplikasyon   Akut komplikasyonu   Integer   Akut Komplikasyon(Son 3 ay içinde)
   Değerler:
   1: YaĢanmadı
   2:DKA
   3:HHD
   4: Hipoglisemi
 yatisGun   Hasta YatıĢ Gün   Integer   Hastanın vizite yatıĢ gün sayısı

 ĠnsulinPompasi   Ġnsülin Pompasının olup   String   1   Değerler:
   olmadığı bilgisi   V:Var
   Y:Yok
   B:Bilinmiyor
 insulinPompasiVerTarih   Ġnsülin Pompası VeriliĢ   String   10   Ġnsülin Pompası VerilmiĢ ise VeriliĢ Tarihi
 i   tarihi
 insulinPompasiDegTarih   Ġnsülin Pompası   String   10   Ġnsülin Pompası VerilmiĢ ise DeğiĢtirme Tarihi
 i   DeğiĢtirme tarihi

Tablo – 4.6.1.e : TakipFormuDoktorBilgisiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 drTescilNo   Doktor tescil numarası   String   Evet   Doktor tescil numarası bilgisi

 drBransKodu   Doktor branĢ   String   4   Evet   Doktor BranĢ Kodu

 dmEgitimiAlmisMi   DM Eğitim almıĢ Mı   String   Evet   Değerler:
   E:Evet
   H:Hayır

Genel Sağlık Sigortası   130

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Tablo – 4.6.1.f : TakipFormuDiabetEgitimiDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 bireyselEgitimSayisi   Bireysel Eğitim Sayısı   Integer   Evet   Hastanın bireysel olarak aldığı DM eğitim sayısı

 grupEgitimiSayisi   Grup Eğitim Sayısı   Integer   Evet   Hastanın grup olarak aldığı DM eğitim sayısı

 dmEgitimiAlmisMi   DM Eğitim almıĢ Mı   String   Evet   Değerler:
   E:Evet
   H:Hayır

Tablo – 4.6.1.g : TakipFormuHastalikDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 hastalikKodu   Hastalık Kodu   Integer   Evet   Değerler:
   1: Hipertansiyon
   2: Koroner Arter Hst.
   3: Kanser
   4: Solunum S. Hst.
   5: Kalp Yetmezligi
   6: Kronik KC Hst.
   7: Periferik Arter Hst.
   8: Diabetik Ayak.
   9: Ampütasyon
   10: KBY
   11: Osteoporoz
   12: Hiperkolesterolemi
   13: Hiperlipidemi
   14: Ek hastalık yok.
   0:Diğer
 digerHastalikTaniKodu   Hastalık tanı kodu   String   Eğer hastalık kodu 0:Diğer seçilmiĢ ise listede
   olmayan hastalığın tanı kodu girilicek.

Tablo – 4.6.1.h : TakipFormuAliskanlikDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 aliskanlik   AlıĢkanlık Kodu   Integer   Evet   Değerler:
   1: Sigara

Genel Sağlık Sigortası   131

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   2:Alkol
   3: Çay Kahve
   4:Diğer

Tablo – 4.6.1.i : TakipFormuKullanilanIlaclarDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 barkod   Barkod   String   Evet   Barkod kodu

 gunlukDoz   Günlük Doz   String   Evet   Günlük kullanılan doz miktarı(Ġnsulin için ünitesi
   yazılacak)

4.6.2 takipFormuOku Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 takipFormuOku   TakipFormuOkuGirisDVO   (bkz.   Tablo TakipFormuOkuCevapDVO   (bkz.   Tablo
   4.6.2.a)   4.6.2.b)

Tablo – 4.6.2.a : TakipFormuOkuGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 tcKimlikNo   Hasta TC Kimlik   String   Evet   Hasta TC Kimlik Numarası
   Numarası
 saglikTesisKodu   Sağlık tesis kodu   Integer   Evet   Sağlık Tesisi kodu

Tablo – 4.6.2.b : TakipFormuOkuCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 diabetTakipFormu   Diabetes Mellitus Takip   DiabetTakipFormuDVO[ ]   Diabetes Mellitus Takip Formu Bilgileri Bkz. Tablo 4.6.1.d
   Formu
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.

Genel Sağlık Sigortası   132

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.

4.6.3 takipFormuSil Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 takipFormuSil   TakipFormuSilGirisDVO (bkz. Tablo 4.6.3.a)   TakipFormuSilCevapDVO (bkz. Tablo 4.6.3.b)

Tablo – 4.6.3.a : TakipFormuSilGirisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli mi?   Açıklama
 takipFormuNo   Takip Formu No   String   Evet   Takip Formu No

 saglikTesisKodu   Sağlık tesis kodu   Integer   Evet   Sağlık Tesisi kodu

Tablo – 4.6.3.b : TakipFormuSilCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   ĠĢleminin sonucu 0000(sıfır) ise iĢlem hatasız sonuçlanmıĢtır. 0000‟dan
   farklı ise iĢlem hatalıdır.
 sonucMesaji   Sonuç mesajı   String   N/A   Sonuç açıklaması. Hata durumunda, hatanın sebebi bu alanda
   belirtilecektir.

Genel Sağlık Sigortası   133

GSS Medula Web Servisleri Kullanım Kılavuzu   z

4.7   Taahhüt Kayıt Metotları
4.7.1 disTaahhutKayit Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 disTaahhutKayit   TaahhutKayitDVO (bkz. Tablo 4.7.1.a)   TaahhutCevapDVO   (bkz. Tablo 4.7.1.b)

Tablo – 4.7.1.a: TaahhutKayitDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 takipNo   Takip Numarası   String   Evet   Taahhüt girilecek olan diĢ tedavisinin takip numarası.

 saglikTesisKodu   Tesis kodu   Integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 taahhut   Taahhüt bilgileri   TaahhutDVO   N/A   Evet   bkz. Tablo 4.7.1.c
 taahhutDiss   Taahhüt edilen iĢlemler   TaahhutDisDVO[]   N/A   Evet   bkz. Tablo 4.7.1.d

Tablo – 4.7.1.b: TaahhutCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   “0000” kaydetme iĢleminin baĢarılı olduğunu, bunun dıĢındaki kodlar
   herhangibir hata durumunu ifade eder.
 sonucMesaji   Sonuç mesajı   String   Hata açıklaması.

 taahhutNo   Taahhüt numarası   Integer   Kaydedilen taahhüte sistemin ürettiği numara.

 taahhutCikti   Taahhüt çıktısı   byte[]   PDF formatında taahhüt çıktısı. Bu çıktı dıĢındaki herhangi bir çıktının
   geçerliliği yoktur.

Tablo – 4.7.1.c: TaahhutDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama

Genel Sağlık Sigortası   134

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   mi?
 hastaTCKimlikNo   Hastanın T.C. Kimlik   String   11   Evet   Hastanın T.C. Kimlik Numarası
   Numarası
 adressIlPlaka   Adres il plaka kodu   Integer   Evet   Adres il plaka kodu

 adressIlce   Adres ilçe adı   String   N/A   Evet   Adres ilçe adı. Ġlçe adının doğru yazılması önemlidir. Ġlçe adı plaka
   kodu verilen ilin herhangibir ilçesi ile eĢleĢmez ise kayıt yapılamaz.
 adressPostaKodu   Posta kodu   String   6   Evet   Posta kodu

 adressCaddeSokak   Cadde Sokak adı   String   50   Evet   Cadde Sokak adı

 adressDisKapiNo   DıĢ kapı numarası   String   15   Evet   DıĢ kapı numarası

 adressIcKapiNo   Ġç kapı numarası   String   15   Evet   Ġç kapı numarası

 adressTelefon   Telefon numarası   String   10   Evet   Telefon numarası

 adressEposta   E-posta adresi   String   50   Hayır   E-posta adresi

 taahhutAlanAd   Taahhüt alanın adı   String   30   Evet   Taahhüt alanın adı

 taahhutAlanSoyad   Taahhüt alanın soyadı   String   30   Evet   Taahhüt alanın soyadı

Tablo – 4.7.1.d: TaahhutDisDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 sutKodu   SUT iĢlem kodu   String   Evet   Taahhüt edilen iĢlemin SUT kodu.

 disNo   DiĢ tablosundaki DiĢ   Integer   Evet   DiĢin yada ağız bölgesinin ağız Ģemasındaki (bkz. Tablo 4.7.4)
   numarası   numarası.

Genel Sağlık Sigortası   135

GSS Medula Web Servisleri Kullanım Kılavuzu   z

4.7.2 okuDisTaahhut Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 disTaahhutKayit   TaahhutOkuDVO (bkz. Tablo 4.7.2.a)   TaahhutCevapDVO   (bkz. Tablo 4.7.1.b)

Tablo – 4.7.2.a: TaahhutOkuDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 saglikTesisKodu   Tesis kodu   String   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 taahhutNo   Taahhüt numarası.   Integer   Evet   Kaydedilen taahhüte sistemin ürettiği numara.

4.7.3 silDisTaahhut Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 disTaahhutKayit   TaahhutOkuDVO (bkz. Tablo 4.7.2.a)   TaahhutCevapDVO   (bkz. Tablo 4.7.1.b)

4.7.4 okuKisiDisTaahhut Metodu
   Metot Adı   GiriĢ Parametresi   ÇıkıĢ Parametresi
 okuKisiDisTaahhut   TaahhutKisiOkuDVO (bkz. Tablo 4.7.4.a)   TaahhutKisiCevapDVO   (bkz. Tablo 4.7.4.b)

Tablo – 4.7.4.a: TaahhutKisiOkuDVO

Genel Sağlık Sigortası   136

GSS Medula Web Servisleri Kullanım Kılavuzu   z

 Parametre Adı   Açık Adı   Tipi   Uzunluk   Gerekli   Açıklama
   mi?
 saglikTesisKodu   Tesis kodu   integer   Evet   Sağlık tesisinin GSS tarafından verilmiĢ kodu

 tcKimlikNo   KiĢinin T.C. Kimlik   long   Evet   Taahhutü okunacak kiĢinin T.C. Kimlik numarası
   numarası

Tablo – 4.7.4.b: TaahhutKisiCevapDVO
 Parametre Adı   Açık Adı   Tipi   Uzunluk   Açıklama
 sonucKodu   Sonuç kodu   String   4   “0000” kaydetme iĢleminin baĢarılı olduğunu, bunun dıĢındaki kodlar
   herhangibir hata durumunu ifade eder.
 sonucMesaji   Sonuç mesajı   String   Hata açıklaması.

 taahhutNo   Taahhüt numarası   Integer[]   KiĢinin tesis tarafından daha önce kaydedilmiĢ taahhütlerinin
   numaraları.

4.7.5 Taahhüt Diş Şeması
Taahhüt kaydında diĢ iĢlemleri kaydedilirken aĢağıdaki diĢ Ģemasına göre diĢ kodları gönderilecektir.

Tablo – 4.7.4 Ağız ġeması, bölge ve diĢ numaraları.
   SAĞ   SOL
   1 – TÜM AĞIZ   EriĢkin diĢleri numaraları
ÜST

   2- Üst Çene
   4 – Sağ Üst Çene   5 – Sol Üst Çene   Süt diĢleri numaraları

   Anomali bölge numaraları

Genel Sağlık Sigortası   Ağız bölge numaraları   137

GSS Medula Web Servisleri Kullanım Kılavuzu   z

   91   55 54 53 52 51 61 62 63 64 65   92
   18 17 16 15 14 13 12 11 21 22 23 24 25 26 27 28
   48 47 46 45 44 43 42 41 31 32 33 34 35 36 37 38
   93   85 84 83 82 81 71 72 73 74 75   94
ALT

   6 – Sağ Alt Çene   7 – Sol Alt Çene
   3- ALT Çene
   1 – TÜM AĞIZ
DiĢ taahhütü sadece ağız protez iĢlemleri için gönderilebilecektir. SUT ek 7 listesinden protez kodları; 404010, 404020, 404030, 404040,
404050, 404170, 404180, 404181, 404190, 404200, 404201, 404210, 404220, 404230, 404360, 404370, 404380, 404390, 404400, 404410,
404420. bu kodlar dıĢında taahhut giriĢi yapılamaz. Taahhut servisinin devreye alındığı tarihten sonra sistem taahhüt kaydı olmayan diĢ protez
iĢlem kayıtlarını kabul etmeyecektir.

5   Sıkça Sorulan Sorular
1) Medula V3 gerçek ortam web servis URL adresleri ;

Hasta Kabul Süreci:
• http://medula.sgk.gov.tr/medulaws/services/HastaKabulIslemleri/wsdl/HastaKabulIslemleri.wsdl
Hizmet Kayıt Süreci:
• http://medula.sgk.gov.tr/medulaws/services/HizmetKayitIslemleri/wsdl/HizmetKayitIslemleri.wsdl
Faturalama Süreci:
• http://medula.sgk.gov.tr/medulaws/services/FaturaKayitIslemleri/wsdl/FaturaKayitIslemleri.wsdl
Yan Süreçler:
Rapor Bilgisi Kayıt :
• http://medula.sgk.gov.tr/medulaws/services/RaporIslemleri/wsdl/RaporIslemleri.wsdl

Genel Sağlık Sigortası   138

GSS Medula Web Servisleri Kullanım Kılavuzu   z

Yardımcı web servisler :
• http://medula.sgk.gov.tr/medulaws/services/YardimciIslemler/wsdl/YardimciIslemler.wsdl
Takip Formu web servisler :
• http://medula.sgk.gov.tr/medulaws/services/TakipFormuIslemleri/wsdl/TakipFormuIslemleri.wsdl
Taahhüt kayıt :
• http://medula.sgk.gov.tr/medulaws/services/TaahhutIslemleri/wsdl/TaahhutIslemleri.wsdl

2) Web servislerin test ortamındaki URL’leri nedir?
Hasta Kabul Süreci:
• http://saglikt.sgk.gov.tr/medulaws/services/HastaKabulIslemleri/wsdl/HastaKabulIslemleri.wsdl
Hizmet Kayıt Süreci:
• http://saglikt.sgk.gov.tr/medulaws/services/HizmetKayitIslemleri/wsdl/HizmetKayitIslemleri.wsdl
Faturalama Süreci:
• http://saglikt.sgk.gov.tr/medulaws/services/FaturaKayitIslemleri/wsdl/FaturaKayitIslemleri.wsdl
Yan Süreçler:
Rapor Bilgisi Kayıt :
• http://saglikt.sgk.gov.tr/medulaws/services/RaporIslemleri/wsdl/RaporIslemleri.wsdl
Yardımcı web servisler :
• http://saglikt.sgk.gov.tr/medulaws/services/YardimciIslemler/wsdl/YardimciIslemler.wsdl
Takip Formu web servisler :
• http://saglikt.sgk.gov.tr/medulaws/services/TakipFormuIslemleri/wsdl/TakipFormuIslemleri.wsdl
Taahhüt kayıt :
• http://saglikt.sgk.gov.tr/medulaws/services/TaahhutIslemleri/wsdl/TaahhutIslemleri.wsdl

Genel Sağlık Sigortası   139

GSS Medula Web Servisleri Kullanım Kılavuzu   z

3) Web servislerini test ortamında kullanmak için hangi bilgileri kullanmalıyım ne yapmalıyım?
Şu an gerçek ortamda Medula yı kullanan sağlık tesislerinin gerçek ortamdaki kullanıcı bilgileri, şifreleri, doktor bilgileri, sözleşme
bilgileri test ortamına da aktarılmıştır. Hastane otomasyon firmaları bu bilgileri kullanarak test ortamında yeni web servisleri ile
yazılımlarının entegrasyon sürecini gerçekleştirebilirler.
4) Teknik yardım için nasıl iletişim kurabilirim?
Sorularınızı medulayeniversiyon@sgk.gov.tr adresine iletebilirsiniz.

Genel Sağlık Sigortası   140
