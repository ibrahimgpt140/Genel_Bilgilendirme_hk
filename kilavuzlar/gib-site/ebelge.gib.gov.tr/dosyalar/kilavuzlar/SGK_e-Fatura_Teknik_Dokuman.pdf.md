---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "SGK e-Fatura Teknik Dokümana Ulaşmak İçin Tıklayınız..."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/SGK_e-Fatura_Teknik_Dokuman.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/efaturamevzuat.html"
sayfa: 6
sha256: e0e3d67d33d2fe945d9c09faaf9e2c59148724c7d96a36a94f9fcb9b83c4b48c
boyut_bayt: 947506
donusturme: "pdftotext"
alindi: 2026-12-16
---

# SGK e-Fatura Teknik Dokümana Ulaşmak İçin Tıklayınız...

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

e-Fatura Teknik Dokuman

SGK adına mu kelleflerin du zenleyeceği e-Faturalarda olması ğereken
o zel alanların tanımı ve içeriğ i


                                                                  29.09.2017

                                                                       Ver:1.0
1     GİRİŞ ................................................................................................................................................ 2
2     E-FATURA GRUPLARI VE ÖZEL ALANLAR ......................................................................................... 2
3     ÖZEL FATURA ALANLARI ................................................................................................................. 2
    3.1      Alanlar ..................................................................................................................................... 2
      3.1.1          İlave Fatura Tipi ............................................................................................................... 2
      3.1.2          Mükellef Kodu ................................................................................................................. 2
      3.1.3          Mükellef Adı .................................................................................................................... 2
      3.1.4          Dosya No ......................................................................................................................... 2
      3.1.5          Fatura Dönem Bilgisi (YIL-AY-GÜN) ................................................................................. 2
    3.2      Alan ve Alabileceği Değerler Tablosu ...................................................................................... 3
    3.3      E-Fatura Elemanları (UBL-TR Fatura) ...................................................................................... 3
4     SOSYAL GÜVENLİK KURUMUNA AİT FATURA BİLGİLERİ ................................................................. 5
1 GİRİŞ
      Sosyal Güvenlik Kurumu 01 Ekim 2017 tarihinden itibaren elektronik fatura (e-fatura)
uygulamasına dahil olacaktır. Konuya ilişkin teknik bilgiler aşağıda yer almaktadır.


2 E-FATURA GRUPLARI VE ÖZEL ALANLAR
        Kuruma gönderilecek e-faturalar belirlenen format ve standartlar açısından aşağıdaki
gibi gruplandırılmıştır.

   1. Sağlık Hizmet Sunucusu Faturaları
   2. Abonelik Faturaları
   3. Mal/Hizmet Alımı Kapsamında Gelen Faturalar
   4. Diğer Faturalar
Bu gruplara yönelik belirlenen format ve kurallar aşağıda açıklanmaktadır.


3 ÖZEL FATURA ALANLARI
3.1 Alanlar

3.1.1 İlave Fatura Tipi
      ILAVE_FATURA_TIPI: Gelen faturanın hangi gruba ait olduğu göstermektedir.

      SAGLIK_ECZ, SAGLIK_HAS, SAGLIK_OPT, SAGLIK_MED, ABONELIK, MAL_HIZMET ve
DIGER değerlerden birini alabilecektir.

3.1.2 Mükellef Kodu
      MUKELLEF_KODU: Sağlık Hizmeti Sunucusunun kurumda tanımlı kodudur.

3.1.3 Mükellef Adı
      MUKELLEF_ADI: Sağlık Hizmeti Sunucusu kurumda tanımlı adıdır.

3.1.4 Dosya No
      DOSYA_NO: Dosya numara bilgisidir.

3.1.5 Fatura Dönem Bilgisi (YIL-AY-GÜN)
      Faturanın hangi döneme ait olduğu bilgisini içerir.
   3.2 Alan ve Alabileceği Değerler Tablosu
                ILAVE_FATURA_TIPI   MUKELLEF_KODU        MUKELLEF_ADI        DOSYA_NO         DONEM
ECZANE          SAGLIK_ECZ          Eczane Sicil         Eczane Adı          Evrak No
                                    Numarası
HASTANE         SAGLIK_HAS          Sağlık Tesisi Kodu   Sağlık Tesisi Adı   Evrak Referans
                                                                             No
OPTİK           SAGLIK_OPT          Optisyenlik          Optisyenlik         Evrak No
                                    Müessesesi Tesis     Müessesesi Adı      (evrakId)
                                    Kodu
MEDİKAL         SAGLIK_MED          Satış Merkezi        Satış Merkezi Adı   Evrak No
                                    Kodu                                     (evrakId)
ABONELİK        ABONELIK                                                     Abone No

MAL/HİZMET      MAL_HIZMET                                                   Harcama
                                                                             Referans No
                                                                             (harcamaId)
DİĞER           DIGER


   3.3 E-Fatura Elemanları (UBL-TR Fatura)
   e-Faturaların Sosyal Güvenlik Kurumu Harcama Birimleri ile eşleştirebilmek için faturalarda
   aşağıdaki bilgilerin olması gerekmektedir.

       ILAVE_FATURA_TIPI: Gelen faturanın hangi gruba ait olduğu göstermesi için ihtiyaç
        duyulmuştur. SAGLIK_ECZ, SAGLIK_HAS, SAGLIK_OPT, SAGLIK_MED, ABONELIK,
        MAL_HIZMET ve DIGER değerlerden birini alabilecektir.
       MUKELLEF_KODU: Sağlık Hizmeti Sunucusunun Kurumda tanımlı kodu (FATURA_TIPI =
        ABONELIK, MAL_HIZMET ve DIGER için bu alan boş olacaktır)
       MUKELLEF_ADI: Sağlık Hizmeti Sunucusunun Kurumda tanımlı adı (FATURA_TIPI =
        ABONELIK, MAL_HIZMET ve DIGER için bu alan boş olacaktır)
       DOSYA_NO: Dosya No bilgisi (FATURA_TIPI = DIGER için bu alan boş olacaktır)
       DÖNEM: Fatura Dönem Bilgisi (Tarih: YIL-AY-GUN), oluşan faturanın hangi döneme ait
        olduğu bilgisini içerir (FATURA_TIPI = MAL_HIZMET ve DIGER için bu alan boş olacaktır)
                    Elemanın Adı     Alt Elemanın Adı    Örnek Kullanım
ILAVE_FATURA_TIPI   AccountingCos    AccountingCost      <cbc:AccountingCost>SAGLIK_ECZ</cbc:Ac
                    t (Hesap Kodu)                       countingCost>
MUKELLEF_KODU       AdditionalDoc    DocumentReference   <cac:AdditionalDocumentReference>
                    umentReferen                         <cbc:ID>1234</cbc:ID>
                    ce (İlave                            <cbc:IssueDate>2008-08-
                    Dökümanı)                            13</cbc:IssueDate>
                                                         <cbc:DocumentTypeCode>MUKELLEF_KOD
                                                         U</cbc:DocumentTypeCode><cbc:Docume
                                                         ntType>15425689</cbc:DocumentType><c
                                                         bc:DocumentDescription>Eczane Sicil
                                                         Numarası</cbc: DocumentDescription >
                                                         </cac:AdditionalDocumentReference>
MUKELLEF_ADI        AdditionalDoc    DocumentReference   <cac:AdditionalDocumentReference>
                    umentReferen                         <cbc:ID>1234</cbc:ID>
                    ce (İlave                            <cbc:IssueDate>2008-08-
                    Dökümanı)                            13</cbc:IssueDate>
                                                         <cbc:DocumentTypeCode>MUKELLEF_ADI<
                                                         /cbc:DocumentTypeCode>
                                                         <cbc:DocumentType>DENEME
                                                         ECZANESİ</cbc:DocumentType><cbc:Docu
                                                         mentDescription>Eczane Adı</cbc:
                                                         DocumentDescription >
                                                         </cac:AdditionalDocumentReference>
DOSYA_NO            AdditionalDoc    DocumentReference   <cac:AdditionalDocumentReference>
                    umentReferen                         <cbc:ID>1234</cbc:ID>
                    ce (İlave                            <cbc:IssueDate>2008-08-
                    Dökümanı)                            13</cbc:IssueDate>
                                                         <cbc:DocumentTypeCode>DOSYA_NO</cb
                                                         c:DocumentTypeCode>
                                                         <cbc:DocumentType>798564</cbc:Docum
                                                         entType><cbc:DocumentDescription>Dökü
                                                         m No</cbc: DocumentDescription >
                                                         </cac:AdditionalDocumentReference>
DONEM               InvoicePeriod    StartDate EndDate   <cac:InvoicePeriod>
                    (Fatura                              <cbc:StartDate>2017-01-
                    Dönemi)                              01</cbc:StartDate>
                                                         <cbc:EndDate>2017-01-31</cbc:EndDate>
                                                         </cac:InvoicePeriod>


  Not: Sosyal Güvenlik Kurumu e-faturaları için InvoiceTypeCode SGK olarak gönderilmelidir.

  Schematron InvoiceTypeCode Sabitleri:

  <sch:let name="InvoiceTypeCodeList"
  value="',SATIS,IADE,TEVKIFAT,ISTISNA,OZELMATRAH,IHRACKAYITLI,SGK,'"/>

  Kullanım Örnek:

  <cbc:InvoiceTypeCode>SGK</cbc:InvoiceTypeCode>
4 SOSYAL GÜVENLİK KURUMUNA AİT FATURA BİLGİLERİ
Sosyal Güvenlik Kurumuna gönderilecek elektronik faturalarda Kuruma ait bilgiler
aşağıdadır.

  SOSYAL GÜVENLİK KURUMU BAŞKANLIĞI
          ÇANKAYA VERGİ DAİRESİ
           VERGİ NO: 7750409379
