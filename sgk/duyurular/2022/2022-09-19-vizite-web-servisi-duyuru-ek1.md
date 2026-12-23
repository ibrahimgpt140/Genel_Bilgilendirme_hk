---
tur: Duyuru eki
baslik: "Vizite Web Servisi Duyuru.docx"
duyuru: "Vizite Web Servisi Duyuru"
tarih: 2022-09-19
kaynak: https://www.sgk.gov.tr/Download/DownloadFile?f=10eb7d3c-b4fe-4528-9bd5-930e9c03aeb3.docx&d=edd7d180-9e59-46e7-88f0-00b3ec0c068d
sha256: 313f5b727aa6b7fc6d9ad9133c82871122537d80169a09edbe34699b11c25867
yontem: office_md
alindi: 2026-12-22
---

# Vizite Web Servisi Duyuru.docx

14.09.2022

**DUYURU**

WS\_VİZİTE

(4/A ÇALIŞANLAR İÇİN ÇALIŞMADI BİLDİRİM WEB SERVİSİ)

Sigortalıların istirahatli olduğu sürelerde çalışmadıklarının işverenleri tarafından Kurumumuza bildirilmesini sağlayan ve işletime açılmış olan “**vizite web servisi**” kılavuzunda güncelleme yapılmıştır.

Buna göre, mevcut metotlarda değişiklik ve eklenen yeni metot bilgilerine ekteki kılavuzdan erişim sağlanmaktadır.

Tüm ilgililere duyurulur.

***URL :*** [***https://uyg.sgk.gov.tr/Ws\_Vizite/services/ViziteGonder***](https://uyg.sgk.gov.tr/Ws_Vizite/services/ViziteGonder)

**AÇIKLAMA:**

Rapor okuma metotları her seferinde gönderilen tarihten küçük olan 100 rapor bilgisini dönmektedir. Tekrar sorgulama yapıldığında bu raporların sorgu dışı kalması için bilişim sistemine kaydedildikten sonra “RaporOkunduKapat” metodu ile kapatılması gerekmektedir. Bu metot, raporu başarılı bir şekilde okunduğunu ve bir sonraki sorguya dahil olması gerektiğini belirtmektedir. Okunan raporların okundu olarak işaretlenmemesi diğer raporlara erişimi engelleyecektir.

Çalışılmadığına dair bildirim işleminin yapıldığı <https://uyg.sgk.gov.tr/vizite/welcome.do> uygulamasında geçerli kurallar, web servis için de geçerlidir. Aşağıda yer alan hata kodları ile karşılaşılmaması için gerekli kontrollerin kaynak sistemde yapıldıktan sonra metotların kullanılması sistemin sağlıklı çalışması için uygun olacaktır.

***METODLAR***

|  |  |  |
| --- | --- | --- |
|  | ***Metot Adı*** | ***Görevi*** |
| 1 | wsLogin | Webservis metotlarını kullanabilmek için kimlik doğrulama yapar. Sonucunda 30 dakikalık usrToken üretir. |
| 2 | [RaporArama](https://uyg.sgk.gov.tr/vizite/tarihGiris.do)Tarihile | Poliklinik tarihi, Girilen [Tarihten küçük olup, seçilen vaka türünde olan işveren yanında çalışan sigortalılara ait rapor özet bilgileri listelenir.](https://uyg.sgk.gov.tr/vizite/tarihGiris.do) |
| 3 | [RaporArama](http://localhost:9080/vizite/OnayGiris.do)KimlikNo | [Kimlik No ile](http://localhost:9080/vizite/OnayGiris.do) işveren yanında çalışan sigortalılara ait rapor özet bilgileri listelenir. |
| 4 | RaporOnay | 1. Veya 2. Metot ile işveren tarafından görüntülenen raporun ID si ile bu rapora çalışmazlık beyanı alınır |
| 5 | PersonelimDegildir | Kendine ait olmayan sigortalıyı ait olduğu işyerine aktarır |
| 6 | [IsverenIletisimBilgileri](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do) | [İşveren İletişim Bilgileri](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do) Ekler |
| 7 | [IsverenIletisimBilgileri](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do)Gorontu | [İşveren İletişim Bilgileri](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do) Görüntüler |
| 8 | [OnaylıRaporlar](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do)Tarihile | [İşyerine ait girilen tarih aralığındaki Onaylı tüm raporlar](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do)ı getiriliyor |
| 9 | RaporOkunduKapat | Okunan raporların kapanma işlemini yapar |
| 10 | [Onayl](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do)Iptal | İşyerine ait çalışan kişinin onaylanmış raporun onay (çalışmazlık bildirimi) iptali sağlanır. |
| 11 | ManuelCalismazlikBildirimiGiris | Manuel Çalışılmadığına dair bildirim işlemleri yapmasını sağlar işverenin |
| 12 | ManuelCalısmazlıkBildirimiGoruntu | [Kimlik No ile](http://localhost:9080/vizite/OnayGiris.do) işveren yanında çalışan sigortalılara ait manuel yapılan çalışmazlık bildirimleri görüntülenir |
| 13 | ManuelCalısmazlıkBildirimiSil | [Kimlik No ile](http://localhost:9080/vizite/OnayGiris.do) işveren yanında çalışan sigortalılara ait manuel yapılan çalışmazlık bildirimleri silinir. |
| 14 | HasIsKazSorguTCile | İş Kazası hastane provizyonun kimlik numarası ile sorgulandığı listedir. |
| 15 | HasIsKazSorguTarihle | İş Kazası hastane provizyonun iki tarih aralığında sorgulamasını listeler. |
| 16 | HasIsKazSorguKapat | 14 ve 15 nolu metodlar ile okunan ve kendi sisteminize kaydedilen hastane iş kazası vaka türünde provizyonun kapatılmasını ve 15 nolu metod ile ilk 100 kayıt okunabildiğinden listeye tekrar girmemesi sağlanmış olur.  Kapatılmış olması 14 nolu metod ile okunmasına engel değildir. |

***METOT 1:*** wsLogin

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  Ws Şifre | CHAR(11)  DECIMAL(4)  CHAR(36) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  Vizite uygulamasındaki Şifre |

***METOT 2:*** [RaporArama](https://uyg.sgk.gov.tr/vizite/tarihGiris.do)Tarihile

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  Tarih | DECIMAL(11)  DECIMAL(4)  CHAR(36)  Tarih(dd.mm.yyyy) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  wsLogin metodundan alınan cevap  Gönderilen tarihten küçük poliklinik tarihine sahip olan ilk 100 açık rapor dönecektir. |

***METOT 3:*** [RaporArama](http://localhost:9080/vizite/OnayGiris.do)KimlikNo

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi,  İşyeriKodu  WsToken,  TCKimlikNo | DECIMAL(11)  DECIMAL(4)  CHAR(36)  DECIMAL(11) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  İşyerinde çalışan sigortalı TC Kimlik No |

***METOT 4***: RaporOnay

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  TCKimlikNo  Vaka  MedulaRaporId  Tarih  NitelikDurumu | DECIMAL(11)  DECIMAL(4)  CHAR(36)  DECIMAL(11)  DECIMAL(1)  DECIMAL(18)  Tarih(dd.mm.yyyy)  CHAR(1) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  İşyerinde çalışan sigortalı TC Kimlik No  Vaka(*İş Kazası(1), Meslek Hastalığı (2), Hastalık(3), Analık(4)*)  Rapor Id  Sorgulanacak Tarih  (Çalışmamıştır (0),Çalışmıştır(1)) |

***METOT 5:*** PersonelimDegildir

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  TCKimlikNo  Vaka  MedulaRaporId | DECIMAL(11)  DECIMAL(4)  CHAR(36)  DECIMAL(11)  DECIMAL(1)  DECIMAL(18) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  İşyerinde çalışan sigortalı TC Kimlik NO  Vaka (*İş Kazası(1), Hastalık(3), Analık(4)*)  Rapor Id |

***METOT 6:*** [IsverenIletisimBilgileri](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do)

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  E-Posta  Cep Telefonu | DECIMAL(11)  DECIMAL(4)  CHAR(36)  CHAR(50)  CHAR(11) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  İşyerine ait e-posta  İşyerine ait telefon |

***METOT 7:*** [IsverenIletisimBilgileri](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do)Gorontu

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken | DECIMAL(11)  DECIMAL(4)  CHAR(36) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen |

***METOT 8:*** [OnaylıRaporlar](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do)Tarihile

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  Tarih1  Tarih2 | DECIMAL(11)  DECIMAL(4)  CHAR(36)  Tarih(dd.mm.yyyy)  Tarih(dd.mm.yyyy) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  Sorgulanacak tarih (başlama)  Sorgulanacak tarih (Bitiş) |

***METOT 9:*** RaporOkunduKapat

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  MedulaRaporId | DECIMAL(11)  DECIMAL(4)  CHAR(36)  DECIMAL(18) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  Rapor Id |

***METOT 10:*** [Onayl](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do)Iptal

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  MedulaRaporId | DECIMAL(11)  DECIMAL(4)  CHAR(36)  DECIMAL(18) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  Rapor Id |

***METOT 11: M***anuelCalismazlikBildirimiGiris

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  TCKimlikNo  RaporBaslangıc Tarihi  İşe Başlama Tarihi  Nitelik Durumu | DECIMAL(11)  DECIMAL(4)  CHAR(36)  DECIMAL(11)  Tarih(dd.mm.yyyy)  Tarih(dd.mm.yyyy)  CHAR(1) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  İşyerinde çalışan sigortalı TC Kimlik NO  Rapor Başlangıç tarihi  İşe Başlama tarihi  İstirahat Döneminde çalıştı mı ? Evet(E)-Hayır(H) |

***METOT 12:*** ManuelCalısmazlıkBildirimiGoruntu

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  TCKimlikNo | DECIMAL(11)  DECIMAL(4)  CHAR(36)  DECIMAL(11) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  İşyerinde çalışan sigortalı TC Kimlik NO |

***METOT 13:*** ManuelCalısmazlıkBildirimiSil

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  İd  TCKimlikNo | DECIMAL(11)  DECIMAL(4)  CHAR(36)  DECIMAL(18)  DECIMAL(11) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  Silinecek olan İd  İşyerinde çalışan sigortalı TC Kimlik NO |

***METOT 14:*** HastaneBildirimiIsKazasiKimlikNoProvizyonSorgulama

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  TCKimlikNo | DECIMAL(11)  DECIMAL(4)  CHAR(36)  DECIMAL(11) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  İşyerinde çalışan iş kazası sorgulanacak sigortalı TC Kimlik NO |

***METOT 15:*** HastaneBildirimiIsKazasiTarihileProvizyonSorgulama

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  Tarih1  Tarih2 | DECIMAL(11)  DECIMAL(4)  CHAR(36)  Tarih(dd.mm.yyyy)  Tarih(dd.mm.yyyy) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  Sorgulanacak tarih (başlama)  Sorgulanacak tarih (Bitiş) |

***METOT 16:*** HastaneBildirimiIsKazasiProvizyonOkunduKapat

|  |  |  |
| --- | --- | --- |
| ***Aldığı parametreler*** | ***Veri Tipi (insert)*** | ***Açıklama*** |
| KullaniciAdi  İşyeriKodu  WsToken  BildirimId | DECIMAL(11)  DECIMAL(4)  CHAR(36)  DECIMAL(18) | Vizite uygulamasındaki Kullanıcı Kodu  Vizite uygulamasındaki İşyeri Kodu  WsLogin cevabı dönen  BildirimId |

***Webservis Cevapları ve Açıklamaları***

***METOT 1:*** wsLogin metodu

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması |
| wsToken | işlem doğru ise 36 karakter token üretir |

***METOT 2:*** [RaporArama](https://uyg.sgk.gov.tr/vizite/tarihGiris.do)Tarihile

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| MEDULARAPORID | Sigortalı Raporu id |
| RAPORTAKIPNO | Sigortalı Raporu takip numarası |
| RAPORSIRANO | Sigortalı Raporu sıra numarası |
| TCKIMLIKNO | Sigortalı Tc kimlik numarası |
| SIGORTALIADSOYAD | Sigortalı Adı Soyadı |
| ABASTAR | Ayakta başlama tarihi |
| ABITTAR | Ayakta bitiş tarihi |
| YATRAPBASTAR | Yatarak rapor başlama tarihi |
| ISBASKONTTAR | İş bası kontrol tarihi |
| VAKA | Vaka kodu |
| VAKAADI | Vaka Adı |
| POLIKLINIKTAR | Poliklinik tarihi |
| RAPORDURUMU | Rapor durumu |
| YATRAPBITTAR | Yatarak rapor bitiş tarihi |

***METOT 3:*** [RaporArama](http://localhost:9080/vizite/OnayGiris.do)KimlikNo

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| TCKIMLIKNO | Sigortalı Tc kimlik numarası |
| AD | Sigortalı Adı |
| SOYAD | Sigortalı Soyadı |
| MEDULARAPORID | Sigortalı Raporu id |
| RAPORTAKIPNO | Sigortalı Raporu takip numarası |
| RAPORSIRANO | Sigortalı Raporu sıra numarası |
| POLIKLINIKTAR | Sigortalının poliklinik gidiği tarih |
| YATRAPBASTAR | Yatarak rapor başlangıç tarihi |
| ABASTAR | Ayakta başlama tarihi |
| ABITTAR | Ayakta bitiş tarihi |
| ISBASKONTTAR | İş bası kontrol tarihi |
| RAPORBITTAR | Rapor bitiş tarihi |
| ISVERENEBILDIRILDIGITARIH | İşverene Bildirildiği tarih |
| RAPORDURUMU | Rapor durumu |
| BASHEKIMONAYTARIHI | Başhekim onay tarihi |
| VAKA | Vaka kodu |
| VAKAADI | Vaka adı |
| TESISKODU | Tesis kodu |
| TESISADI | Tesis adı |
| CEZA | Ceza durumu |

***METOT 4***: RaporOnay

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması ( medulaRaporId , bildirimId ) |

***METOT 5:*** PersonelimDegildir

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması |

***METOT 6:*** [IsverenIletisimBilgileri](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do)

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması |

***METOT 7:*** [IsverenIletisimBilgileri](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do)Goruntu

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| Eposta | İşverene ait Eposta |
| Tel | İşverene ait Tel |

***METOT 8:*** [OnaylıRaporlar](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do)Tarihile

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| TCKIMLIKNO | Sigortalı Tc kimlik numarası |
| AD | Sigortalı Adı |
| SOYAD | Sigortalı Soyadı |
| MEDULARAPORID | Sigortalı Raporu id |
| RAPORTAKIPNO | Sigortalı Raporu takip numarası |
| RAPORSIRANO | Sigortalı Raporu sıra numarası |
| POLIKLINIKTAR | Sigortalının poliklinik gidiği tarih |
| ISBASKONTTAR | İş bası kontrol tarihi |
| ISKAZASITARI | İş kazası tarihi |
| ISKAZASITARIHI | İş kazası tarihi |
| VAKA | Vaka kodu |
| VAKAADI | Vaka adı |

***METOT 9:*** RaporOkunduKapat

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması |

***METOT 10:*** [Onayl](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do)Iptal

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması |

***METOT 11:*** ManuelCalismazlikBildirimiGiris

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması |

***METOT 12:*** ManuelCalısmazlıkBildirimiGoruntu

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| Mesaj | Mesaj (Açıklama) |
| SgksicilNo | Sigortalı sicil no |
| TcKimlikNo | Sigortalı Tc kimlik numarası |
| IstenAyrTarih | İşten Ayrılış tarihi |
| IseDonusTarih | İşe dönüş tarihi |
| IslemTar | İşlem tarihi |
| Adi | Adı |
| Soyadi | Soyadı |
| NitelikDurumu | Nitelik Durumu |
| NitelikBitisTarihi | Nitelik Bitiş tarihi |
| ID | İd |

***METOT 13:*** ManuelCalısmazlıkBildirimiSil

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması |

***METOT 14:*** HasIsKazSorguTCile

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması |
| BILDIRIMID | Bildirim Id |
| TCKIMLIKNO | Sigortalı Tc kimlik numarası |
| CINSIYET | Cinsiyeti |
| PROVIZYONTARIHI | Provizyon Tarihi |
| TESISADI | İş kazısı provizyonu alan sağlık tesisi adı |
| UNVANI | İş kazısı provizyonu alan sağlık tesisi Ünvan |
| ISLEMTUR | İşlem Türü |
| GIBSUBENO | Şube numarası |
| ISKAZASITARIHI | İş kazası tarihi |

***METOT 15:*** HasIsKazSorguTarihle

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması |
| BILDIRIMID | Bildirim Id |
| TCKIMLIKNO | Sigortalı Tc kimlik numarası |
| CINSIYET | Cinsiyeti |
| PROVIZYONTARIHI | Provizyon Tarihi |
| TESISADI | Tesis Adı |
| UNVANI | Ünvan |
| ISLEMTUR | İşlem Türü |
| GIBSUBENO | Şube numarası |
| ISKAZASITARIHI | İş kazası tarihi |

***METOT 16:*** HasIsKazSorguKapat

|  |  |
| --- | --- |
| **Döndüğü parametreler** | **Açıklama** |
| sonucKod | işlem sonucu |
| sonucAciklama | işlem açıklaması |

***Parametrik Alan Açıklamaları :***

|  |  |
| --- | --- |
| **Vaka Kodu** | **Vaka Adı** |
| **1** | İş Kazası |
| **2** | Meslek Hastalığı |
| **3** | Hastalık |
| **4** | Analık |

Rapor durumu

|  |  |
| --- | --- |
| **1** | Çalışır |
| **2** | Kontrol |
| **3** | Devamı Verildi |
| **4** | Sevkli |
| **5** | Hastane Kapattı |
| **6** | Çalışır Olup Çakışma Var |
| **7** | Kontrol olup çakışma var |
| **8** | Maluliyet Azaltılabilir çalışır |
| **9** | Maluliyet Sevk Çalışır |
| **10** | Analık Doğum Öncesi Çalışır |
| **11** | Analık Doğum Öncesi Çalışamaz |
| **12** | Analık Doğum Sonrası |
| **13** | Maluliyet Azaltılır Kontrol |
| **14** | Maluliyet Sevk Kontrol |
| **15** | Maluliyet Azaltılır Kontrol Devam Verildi |
| **16** | Maluliyet Sevk Kontrol Devam Verildi |

***Sonuç Kodu ve Sonuç Mesajları***

|  |  |  |
| --- | --- | --- |
| **METOD** | **Sonuç Kodu** | **Mesaj** |
| IsverenIletisimBilgileri | 0 | İşveren iletişim bilgileri başarıyla kaydedilmiştir. |
| IsverenIletisimBilgileri | 101 | Kullanıcı Adı Boş Olamaz |
| IsverenIletisimBilgileri | 102 | Kullanıcı Kodu Boş Olamaz |
| IsverenIletisimBilgileri | 104 | Token Boş Olamaz |
| IsverenIletisimBilgileri | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| IsverenIletisimBilgileri | 201 | Cep Telefonu Boş Olamaz |
| IsverenIletisimBilgileri | 202 | Eposta Boş Olamaz |
| IsverenIletisimBilgileri | 210 | TC Kimlik Numarası Boş Olamaz |
| [IsverenIletisimBilgileriGoruntu](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do) | 0 | Başarılı |
| [IsverenIletisimBilgileriGoruntu](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do) | 101 | Kullanıcı Adı Boş Olamaz |
| [IsverenIletisimBilgileriGoruntu](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do) | 102 | Kullanıcı Kodu Boş Olamaz |
| [IsverenIletisimBilgileriGoruntu](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do) | 104 | Token Boş Olamaz |
| [IsverenIletisimBilgileriGoruntu](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do) | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| [IsverenIletisimBilgileriGoruntu](https://uyg.sgk.gov.tr/vizite/iletisimGiris.do) | 501 | Kayıt Bulunamadı. |
| ManuelCalısmazlıkBildirimiGoruntu | 0 | Başarılı |
| ManuelCalısmazlıkBildirimiGoruntu | 101 | Kullanıcı Adı Boş Olamaz |
| ManuelCalısmazlıkBildirimiGoruntu | 102 | Kullanıcı Kodu Boş Olamaz |
| ManuelCalısmazlıkBildirimiGoruntu | 104 | Token Boş Olamaz |
| ManuelCalısmazlıkBildirimiGoruntu | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| ManuelCalısmazlıkBildirimiGoruntu | 210 | TC Kimlik Numarası Boş Olamaz |
| ManuelCalısmazlıkBildirimiGoruntu | 501 | Kayıt Bulunamadı. |
| ManuelCalısmazlıkBildirimiGoruntu | 901 | Girilen sigortalı bilgisi ilgili işyerinde çalışır görünmüyor. |
| ManuelCalısmazlıkBildirimiSil | 0 | Başarıyla Silinmiştir. |
| ManuelCalısmazlıkBildirimiSil | 101 | Kullanıcı Adı Boş Olamaz |
| ManuelCalısmazlıkBildirimiSil | 102 | Kullanıcı Kodu Boş Olamaz |
| ManuelCalısmazlıkBildirimiSil | 104 | Token Boş Olamaz |
| ManuelCalısmazlıkBildirimiSil | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| ManuelCalısmazlıkBildirimiSil | 203 | ID Boş Olamaz |
| ManuelCalısmazlıkBildirimiSil | 901 | Girilen sigortali bilgisi ilgili işyerinde çalışır görünmüyor. |
| ManuelCalısmazlıkBildirimiSil | 909 | Silinememiştir. |
| ManuelCalismazlikBildirimiGiris | 0 | Başarılı |
| ManuelCalismazlikBildirimiGiris | 101 | Kullanıcı Adı Boş Olamaz |
| ManuelCalismazlikBildirimiGiris | 102 | Kullanıcı Kodu Boş Olamaz |
| ManuelCalismazlikBildirimiGiris | 104 | Token Boş Olamaz |
| ManuelCalismazlikBildirimiGiris | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| ManuelCalismazlikBildirimiGiris | 204 | İseBaslamaTarihi Boş Olamaz |
| ManuelCalismazlikBildirimiGiris | 206 | NitelikDurumu Boş Olamaz |
| ManuelCalismazlikBildirimiGiris | 207 | RaporBaşlangıcTarihi Boş Olamaz |
| ManuelCalismazlikBildirimiGiris | 210 | TC Kimlik Numarası Boş Olamaz |
| ManuelCalismazlikBildirimiGiris | 301 | İseBaslamaTarihi formatınız doğru değil. Format (dd.mm.yyyy) olmalı |
| ManuelCalismazlikBildirimiGiris | 302 | RaporBaşlangıcTarihi formatınız doğru değil. Format (dd.mm.yyyy) olmalı |
| ManuelCalismazlikBildirimiGiris | 901 | Girilen sigortali bilgisi ilgili işyerinde çalışır görünmüyor. |
| ManuelCalismazlikBildirimiGiris | 906 | Sigortalıya ait girilen tarih aralığında bildirim bulunmaktadır. |
| ManuelCalismazlikBildirimiGiris | 907 | Başarız |
| OnayIptal | 0 | Rapor Onayı İptal Edildi. |
| OnayIptal | 101 | Kullanıcı Adı Boş Olamaz |
| OnayIptal | 102 | Kullanıcı Kodu Boş Olamaz |
| OnayIptal | 104 | Token Boş Olamaz |
| OnayIptal | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| OnayIptal | 205 | MedulaRaporId Boş Olamaz |
| OnayIptal | 502 | Rapor bulunamadı |
| OnayIptal | 904 | Rapor zaten onaylı değil |
| OnayIptal | 905 | Raporun Ödemesi Yapılmış, Onay Iptal Edilemez. |
| OnayIptal | 908 | İşlem Tamamlanamadı |
| [OnaylıRaporlarTarihile](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do) | 0 | Başarılı |
| [OnaylıRaporlarTarihile](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do) | 101 | Kullanıcı Adı Boş Olamaz |
| [OnaylıRaporlarTarihile](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do) | 102 | Kullanıcı Kodu Boş Olamaz |
| [OnaylıRaporlarTarihile](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do) | 104 | Token Boş Olamaz |
| [OnaylıRaporlarTarihile](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do) | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| [OnaylıRaporlarTarihile](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do) | 208 | Tarih Boş Olamaz |
| [OnaylıRaporlarTarihile](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do) | 209 | Tarih2 Boş Olamaz |
| [OnaylıRaporlarTarihile](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do) | 303 | Tarih formatınız doğru değil. Format (dd.mm.yyyy) olmalı |
| [OnaylıRaporlarTarihile](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do) | 304 | Tarih2 formatınız doğru değil. Format (dd.mm.yyyy) olmalı |
| [OnaylıRaporlarTarihile](https://uyg.sgk.gov.tr/vizite/onayliRaporGiris.do) | 503 | Sorguladığınız Tarih Aralığında Kayıt Bulunamadı. |
| PersonelimDegildir | 0 | Başarılı |
| PersonelimDegildir | 101 | Kullanıcı Adı Boş Olamaz |
| PersonelimDegildir | 102 | Kullanıcı Kodu Boş Olamaz |
| PersonelimDegildir | 104 | Token Boş Olamaz |
| PersonelimDegildir | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| PersonelimDegildir | 205 | MedulaRaporId Boş Olamaz |
| PersonelimDegildir | 210 | TC Kimlik Numarası Boş Olamaz |
| PersonelimDegildir | 211 | Vaka Boş Olamaz |
| PersonelimDegildir | 402 | TC Kimlik Numarası Uzunluk Hatası. |
| PersonelimDegildir | 403 | Vaka türü 1,2,3,4 olabilir |
| PersonelimDegildir | 502 | Rapor bulunamadı |
| RaporAramaKimlikNo | 0 | Başarılı |
| RaporAramaKimlikNo | 101 | Kullanıcı Adı Boş Olamaz |
| RaporAramaKimlikNo | 102 | Kullanıcı Kodu Boş Olamaz |
| RaporAramaKimlikNo | 104 | Token Boş Olamaz |
| RaporAramaKimlikNo | 105 | Kullanıcı Adı , Kullanıcı Kodu veya Şifre hatalı. Tekrar deneyin |
| RaporAramaKimlikNo | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| RaporAramaKimlikNo | 210 | TC Kimlik Numarası Boş Olamaz |
| RaporAramaKimlikNo | 505 | Sorguladığınız TC Kimlik No için Kayıt Bulunamadı. |
| RaporAramaKimlikNo | 910 | TC Kimlik Numaralı sigortalı bu işyerinde çalışmıyor |
| RaporAramaTarihile | 0 | Başarılı |
| RaporAramaTarihile | 101 | Kullanıcı Adı Boş Olamaz |
| RaporAramaTarihile | 102 | Kullanıcı Kodu Boş Olamaz |
| RaporAramaTarihile | 104 | Token Boş Olamaz |
| RaporAramaTarihile | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| RaporAramaTarihile | 208 | Tarih Boş Olamaz |
| RaporAramaTarihile | 303 | Tarih formatınız doğru değil. Format (dd.mm.yyyy) olmalı |
| RaporAramaTarihile | 503 | Sorguladığınız Tarih Aralığında Kayıt Bulunamadı.sssssss |
| RaporOkunduKapat | 0 | Rapor Başarıyla Kapatılmıştır. |
| RaporOkunduKapat | 101 | Kullanıcı Adı Boş Olamaz |
| RaporOkunduKapat | 102 | Kullanıcı Kodu Boş Olamaz |
| RaporOkunduKapat | 104 | Token Boş Olamaz |
| RaporOkunduKapat | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| RaporOkunduKapat | 205 | MedulaRaporId Boş Olamaz |
| RaporOkunduKapat | 902 | Rapor işyerine ait gözükmüyor. |
| RaporOkunduKapat | 911 | Rapor Kapatılamamıştır. |
| RaporOnay | 0 | Başarılı |
| RaporOnay | 101 | Kullanıcı Adı Boş Olamaz |
| RaporOnay | 102 | Kullanıcı Kodu Boş Olamaz |
| RaporOnay | 104 | Token Boş Olamaz |
| RaporOnay | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| RaporOnay | 205 | MedulaRaporId Boş Olamaz |
| RaporOnay | 206 | NitelikDurumu Boş Olamaz |
| RaporOnay | 208 | Tarih Boş Olamaz |
| RaporOnay | 210 | TC Kimlik Numarası Boş Olamaz |
| RaporOnay | 211 | Vaka Boş Olamaz |
| RaporOnay | 303 | Tarih formatınız doğru değil. Format (dd.mm.yyyy) olmalı |
| RaporOnay | 401 | NitelikDurumu 0 veya 1 olmalıdır |
| RaporOnay | 403 | Vaka türü 1,2,3,4 olabilir |
| RaporOnay | 502 | Rapor bulunamadı |
| RaporOnay | 601 | Girilen TC Kimlik Numarası Raporla Uyuşmuyor. |
| RaporOnay | 801 | Girdiğiniz Tarih Günün Tarihinden Büyük Olamaz. |
| RaporOnay | 802 | Girdiğiniz Tarih, Rapor Bitiş Tarihinden Büyük Olamaz. |
| RaporOnay | 803 | Girdiğiniz Tarih, Poliklinik Tarihinden Küçük olamaz. |
| RaporOnay | 804 | 10 gün ve daha kısa süreli raporları tek seferde onaylanabilir. |
| RaporOnay | 805 | Tarih Araligi En az 10 Gün Olmalıdır. |
| RaporOnay | 806 | Raporun Kalan Suresi En Az 10 Gün Olmalıdır. |
| RaporOnay | 825 | Aktarma süresinde doğum gerçekleştiğinden doğum öncesinde istirahat bulunmamaktadır.Rapor Arşive kaldırılmıştır! |
| wsLogin | 0 | Login başarılı. 30 dakikalık token oluşturuldu. |
| wsLogin | 101 | Kullanıcı Adı Boş Olamaz |
| wsLogin | 102 | Kullanıcı Kodu Boş Olamaz |
| wsLogin | 103 | Şifre Boş Olamaz |
| wsLogin | 105 | Kullanıcı Adı , Kullanıcı Kodu veya Şifre hatalı. Tekrar deneyin |
|  |  |  |
| HasIsKazSorguTCile | 101 | Kullanıcı Adı Boş Olamaz |
| HasIsKazSorguTCile | 102 | Kullanıcı Kodu Boş Olamaz |
| HasIsKazSorguTCile | 103 | Şifre Boş Olamaz |
| HasIsKazSorguTCile | 201 | TC Kimlik Numarası Boş Olamaz |
| HasIsKazSorguTCile | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| HasIsKazSorguTCile | 105 | Kullanıcı Adı , Kullanıcı Kodu veya Şifre hatalı. Tekrar deneyin |
| HasIsKazSorguTCile | 910 | TC Kimlik Numaralı sigortalı bu işyerinde çalışmıyor |
| HasIsKazSorguTarihle | 101 | Kullanıcı Adı Boş Olamaz |
| HasIsKazSorguTarihle | 102 | Kullanıcı Kodu Boş Olamaz |
| HasIsKazSorguTarihle | 103 | Şifre Boş Olamaz |
| HasIsKazSorguTarihle | 208 | Tarih Boş Olamaz |
| HasIsKazSorguTarihle | 104 | Token Boş Olamaz |
| HasIsKazSorguTarihle | 303 | Tarih formatınız doğru değil. Format (dd.mm.yyyy) olmalı |
| HasIsKazSorguTarihle | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| HasIsKazSorguKapat | 101 | Kullanıcı Adı Boş Olamaz |
| HasIsKazSorguKapat | 102 | Kullanıcı Kodu Boş Olamaz |
| HasIsKazSorguKapat | 104 | Token Boş Olamaz |
| HasIsKazSorguKapat | 212 | BildirimId Boş Olamaz |
| HasIsKazSorguKapat | 106 | Kullanıcı Adı , Kullanıcı Kodu, Token hatalı veya Token süresi dolmuştur. Tekrar token alınız. |
| HasIsKazSorguKapat | 921 | İş Kazasi Hastane Provizyonu Kapatılamamıştır. |
| HasIsKazSorguKapat | 922 | İş Kazasi Hastane Provizyonu İşyerine Ait Gözükmüyor. |
