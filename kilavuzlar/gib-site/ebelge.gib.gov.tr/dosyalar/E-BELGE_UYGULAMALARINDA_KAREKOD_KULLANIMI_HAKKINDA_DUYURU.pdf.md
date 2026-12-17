---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/E-BELGE_UYGULAMALARINDA_KAREKOD_KULLANIMI_HAKKINDA_DUYURU.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 1
sha256: 7821d2291fb09789c6b13091a6b033840f160604c1bed42a03364e29af4bd925
boyut_bayt: 114402
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

E-BELGE UYGULAMALARINDA KAREKOD KULLANIMI
                          HAKKINDA DUYURU


                                                                                   29/05/2024


Bilindiği üzere; e-Belge uygulamaları kapsamında düzenlenen belgelerde karekod kullanım
zorunluluğu getirilmiş ve www.ebelge.gib.gov.tr adresinde 17/2/2023 tarihinde yayınlanan
duyuru ve “Karekod Standardı Kılavuzu” nda konuyla ilgili detaylı açıklamalara yer verilmiştir.

Ancak uygulamanın başladığı 1/9/2023 tarihinden itibaren karekod eklenerek düzenlenmiş e-
Belgeler Başkanlığımızca kontrol edilmiş ve bazı belgelerin XML dosyalarında mükelleflerin
Qrcode ve Logolarını XML içerisine Base64 formatında AddinationalDocumentReference
alanına koyduğu tespit edilmiştir. Belgelerin bu şekilde düzenlenmesi XML boyutunun
büyümesine ve belge kontrollerinin uzamasına neden olmaktadır.

Düzenlenecek elektronik belgelerde;

   -   Belgeye ait Logo ve Jpeg.lerin XSLT içerisine konulması,
   -   Qrcode için https://ebelge.gib.gov.tr/anasayfa.html sitemizde yer alan UBL-
       TR1.2.1_Paketi içerisinde örnek olarak paylaşılan “general.xslt” ve “irsaliye.xslt
       dosyasında gösterildiği şekilde java kod bloğu kullanılarak oluşturulması,

gerekmektedir.

Duyurulur.
