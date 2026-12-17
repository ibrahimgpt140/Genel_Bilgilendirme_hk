---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "tıklayınız."
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/Karekod_Standardi_Kilavuzu_V.1.2.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 19
sha256: 0db9831aac2ca29e713024eedbef6f76514aef46edae919ce6236c93d95c8be4
boyut_bayt: 733557
donusturme: "pdftotext"
alindi: 2026-12-16
---

# tıklayınız.

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

KAREKOD STANDARDI
               KILAVUZU


                  Kasım 2023
                   ANKARA
          GELİR İDARESİ BAŞKANLIĞI
Uygulama ve Veri Yönetimi Daire Başkanlığı (III)
               Yayım
Versiyon                      Eklenen/Silinen/Değişen Bölüm                        Açıklama
               Tarihi
  1.0       17.02.2023                         --                     Kılavuzun ilk yayım tarihi
                              “3 Karekod Bilgilerinin Gösterimi”      Karekod un gösterimi ile ilgili
  1.1       27.07.2023
                                  başlıklı bölüm eklenmiştir.         açıklamalar yapılmıştır.
                                  “2.1.1 Yolcu Beraber Eşya           Yolcu Beraber Eşya senaryosunda
                             Senaryosunda Oluşturulan e-Fatura        oluşturulan e-Fatura Belgesinde
  1.2       06.11.2023
                             Belgesinde Karekod Bilgileri” başlıklı   olması gereken Karekod Bilgileri
                                      bölüm eklenmiştir.              eklenmiştir.
                                “2.6 e-Sigorta Komisyon Gider
                                                                      İlgili bölümden “Toplam Komisyon
  1.2       06.11.2023       Belgesinde Karekod Bilgileri” başlıklı
                                                                      Tutarı” alanı çıkarılmıştır.
                                    bölüm güncellenmiştir.


Karekod Standardı Kılavuzu                                                                 Kasım 2023
Versiyon 1.2                                                                                 2 / 19
İçindekiler
1 Giriş ............................................................................................................................... 4
2 e-Belgelerde Karekod Bilgileri ........................................................................................ 4
   2.1 e-Fatura Belgesinde Karekod Bilgileri ................................................................................... 4
   2.1.1 Yolcu Beraber Eşya Senaryosunda Oluşturulan e-Fatura Belgesinde Karekod Bilgileri ......... 6
   2.2 e-Arşiv Fatura Belgesinde Karekod Bilgileri .......................................................................... 8
   2.3 e-İrsaliye Belgesinde Karekod Bilgileri ................................................................................ 10
   2.4 e-SMM Belgesinde Karekod Bilgileri .................................................................................. 11
   2.5 e-MM Belgesinde Karekod Bilgileri .................................................................................... 13
   2.6 e-Sigorta Komisyon Gider Belgesinde Karekod Bilgileri ....................................................... 14
   2.7 e-Döviz ve Kıymetli Maden Alım Satım Belgesinde Karekod Bilgileri ................................... 16
   2.8 e-Adisyon Belgesinde Karekod Bilgileri .............................................................................. 18

3 Karekod Bilgilerinin Gösterimi ...................................................................................... 19


Karekod Standardı Kılavuzu                                                                                             Kasım 2023
Versiyon 1.2                                                                                                             3 / 19
1 Giriş


509 Sıra No.lu Vergi Usul Kanunu Genel Tebliğin “IV.1.3. e-Faturada Bulunması Gereken
Bilgiler”, “IV.2.3. e-Arşiv Faturada Bulunması Gereken Bilgiler”, “IV.3.3. e-İrsaliyede Bulunması
Gereken Bilgiler”, “IV.4.3. e-Serbest Meslek Makbuzunda Bulunması Gereken Bilgiler”, “IV.5.3.
e-Müstahsil Makbuzunda Bulunması Gereken Bilgiler”, “IV.8.3. e-Sigorta Komisyon Gider
Belgesinde Bulunması Gereken Bilgiler”, “IV.10.3. e-Döviz Alım-Satım Belgesinde Bulunması
Gereken Bilgiler” ve “IV.12.3. e-Adisyon Belgesinin Düzenlenmesi ve Belgede Bulunması
Gereken Bilgiler” başlıklı bölümlerinde “Başkanlık sistemlerinden elektronik ortamda
sorgulanması, doğrulanması ve görüntülenmesine imkân vermek üzere, Başkanlık tarafından
bilgi içeriği belirlenen karekod veya barkod (Başkanlık tarafından ebelge.gib.gov.tr adresinden
yapılan duyuruda belirtilecek tarihten itibaren).” Açıklaması yapılmış olup e-belgelerde
bulunması gereken bilgi olarak düzenlenmiştir.

Bu kapsamda işbu kılavuz e-fatura, e-arşiv fatura, e-irsaliye, e-serbest meslek makbuzu, e-
müstahsil makbuzu, e-sigorta komisyon gider belgesi, e-döviz ve kıymetli maden alım satım
belgesi ve e-adisyon belgesi olarak düzenlenen e-belgelerde yer alacak karekod alanında hangi
bilgilerin yer alacağı ve bu bilgilerin veri standartları konusunda mükelleflerimizi
bilgilendirmek amacıyla hazırlanmıştır.


2 e-Belgelerde Karekod Bilgileri


2.1 e-Fatura Belgesinde Karekod Bilgileri


e-Fatura belgesinde Karekod üzerinde bulunması gereken bilgiler ve bu bilgilerin UBL alan
adları, karekod alan adları ve kullanım açıklamaları aşağıdaki tabloda gösterilmektedir.


Karekod Standardı Kılavuzu                                                          Kasım 2023
Versiyon 1.2                                                                          4 / 19
        Bilgiler                UBL Alan Adı              Karekod Alan Adı                   Açıklama
                           AccountingSupplierPart
                                                                             Mükellefin 10 haneli vergi kimlik numarası.
Gönderen VKN               y/Party/PartyIdentificati   “vkntckn”             “PartyIdentification/ID”        elemanının
                           on/ID                                             “schemeID” özelliği zorunludur.

                           AccountingSupplierPart
                                                                             Mükellefin 11 haneli T.C. Kimlik Numarası.
Gönderen TCKN              y/Party/PartyIdentificati   “vkntckn”             “PartyIdentification/ID”        elemanının
                           on/ID                                             “schemeID” özelliği zorunludur.

                           AccountingCustomerPar
                                                                             Mükellefin 10 haneli vergi kimlik numarası.
Alıcı VKN                  ty/Party/PartyIdentifica    “avkntckn”            “PartyIdentification/ID”        elemanının
                           tion/ID                                           “schemeID” özelliği zorunludur.

                           AccountingCustomerPar
                                                                             Mükellefin 11 haneli T.C. Kimlik Numarası.
Alıcı TCKN                 ty/Party/PartyIdentifica    “avkntckn”            “PartyIdentification/ID”        elemanının
                           tion/ID                                           “schemeID” özelliği zorunludur.

                                                                             Kullanılan senaryodur. Kullanım/Örnek:
                                                                             Temel        Fatura/Ticari        Fatura/Özel
SENARYO                    Profile ID                  “senaryo”             Fatura/İhracat Fatura/Yolcu Beraberi
                                                                             Eşya/Kamu Fatura Hal Tipi Fatura/Standart
                                                                             Kod Fatura
                                                                             Bu elemanda UBL-TR içerisinde yer alan
                                                                             fatura tiplerine ait kodlar yazılacaktır.
FATURA TİPİ                InvoiceTypeCode             “tip”                 Kullanım/Örnek:
                                                                             Satış/İade/Tevkifat/Tevkifat              İade
                                                                             /İstisna/Özel Matrah/İhraç Kayıtlı
                                                                             Belgenin düzenlenme tarihi
FATURA TARİHİ              IssueDate                   “tarih”
                                                                             Kullanım/Örnek: Yıl-Ay-Gün
                                                                             Üç haneli alfanumerik birim kod ile 4
                                                                             hanesi belgenin düzenlendiği mali yılı
                                                                             gösteren 13 haneli müteselsil numaranın
FATURA NO                  ID                          “no”
                                                                             birleşiminden meydana gelen Belge
                                                                             Numarası.
                                                                             Kullanım/Örnek: GIB2023000000001
                                                                             Evrensel Tekil Tanımlama Numarası.
ETTN                       UUID                        “ettn”                Kullanım/Örnek:        534C0F4F-1064-4F9C-
                                                                             AB66-84C19C741C28
                                                                             Belgenin Para Birimi
Belge Para Birimi          DocumentCurrencyCode        “parabirimi”
                                                                             Kullanım/Örnek: TRY / USD / EUR
                           LegalMonetary/LineExte
Mal Hizmet Tutarı                                      “malhizmettoplam”     Mal Hizmet Toplam Tutar
                           nsionAmount
Mal Hizmet KDV Matrahı     TaxTotal/TaxSubTotal/T
                                                       “kdvmatrah()”         Mal Hizmet KDV Matrahı
                           axableAmount
                           TaxTotal/TaxSubTotal/T
Hesaplanan KDV Tutarı                                  “hesaplanankdv()”     Hesaplanan KDV Toplam Tutar
                           axAmount
                           LegalMonetary/TaxInclu
Vergi Dahil Toplam Tutar                               “vergidahil”          Vergiler Dahil Toplam Tutar
                           siveAmount
                           LegalMonetary/Payable
Ödenecek Tutar                                         “odenecek”            Ödenecek Tutar
                           Amount


   Karekod Standardı Kılavuzu                                                                Kasım 2023
   Versiyon 1.2                                                                                5 / 19
   ÖRNEK KAREKOD OKUTULDUĞUNDA AŞAĞIDAKİ GİBİ GÖZÜKMEKTEDİR.

   {"vkntckn":"1111111111",

   "avkntckn":"1111111111",

   "senaryo":"TEMELFATURA",

   "tip":"SATIS",

   "tarih":"2022-08-17",

   "no":"GIB2022000000001",

   "ettn":"04e26a62-7c00-46d0-878c-6f7c60834525",

   "parabirimi":"TRY",

   "malhizmettoplam":"1000.00",

   "kdvmatrah(8)":"1000.00",

   "hesaplanankdv(8)":"80.00",

   "vergidahil":"1080.00",

   "odenecek":"1080.00"}


   2.1.1 Yolcu Beraber Eşya Senaryosunda Oluşturulan e-Fatura Belgesinde Karekod
   Bilgileri


   Yolcu Beraber Eşya senaryosu ile oluşturulan e-fatura belgesinde Karekod üzerinde bulunması
   gereken bilgiler ve bu bilgilerin UBL alan adları, karekod alan adları ve kullanım açıklamaları
   aşağıdaki tabloda gösterilmektedir.

       Bilgiler                 UBL Alan Adı           Karekod Alan Adı                  Açıklama
                         AccountingSupplierPart
                                                                          Mükellefin 10 haneli vergi kimlik numarası.
Gönderen VKN             y/Party/PartyIdentificati   “vkntckn”            “PartyIdentification/ID”        elemanının
                         on/ID                                            “schemeID” özelliği zorunludur.

                         AccountingSupplierPart
                                                                          Mükellefin 11 haneli T.C. Kimlik Numarası.
Gönderen TCKN            y/Party/PartyIdentificati   “vkntckn”            “PartyIdentification/ID”        elemanının
                         on/ID                                            “schemeID” özelliği zorunludur.


   Karekod Standardı Kılavuzu                                                            Kasım 2023
   Versiyon 1.2                                                                            6 / 19
                           AccountingCustomerPar
                                                                          Mükellefin 10 haneli vergi kimlik numarası.
Alıcı VKN                  ty/Party/PartyIdentifica   “avkntckn”          “PartyIdentification/ID”        elemanının
                           tion/ID                                        “schemeID” özelliği zorunludur.

                           AccountingCustomerPar
                                                                          Mükellefin 11 haneli T.C. Kimlik Numarası.
Alıcı TCKN                 ty/Party/PartyIdentifica   “avkntckn”          “PartyIdentification/ID”        elemanının
                           tion/ID                                        “schemeID” özelliği zorunludur.

                           BuyerCustomerParty/Pa
                                                                          Senaryosu Yolcu Beraber Fatura olan
Pasaport No                rty/Person/IdentityDoc     “pasaportno”        belgeler için Pasaport Numarasının
                           umentReference/ID                              eklenmesi zorunludur.

                                                                          Senaryosu Yolcu Beraber Fatura olan
                           TaxRepresentativeParty                         belgeler için Aracı Kurumun 10 haneli vergi
Aracı Kurum VKN                                       “aracikurumvkn”     kimlik numarası “PartyIdentification/ID”
                           /PartyIdentification/ID
                                                                          elemanının         “schemeID”          özelliği
                                                                          zorunludur.
                                                                          Kullanılan senaryodur. Kullanım/Örnek:
                                                                          Temel        Fatura/Ticari        Fatura/Özel
SENARYO                    Profile ID                 “senaryo”           Fatura/İhracat Fatura/Yolcu Beraberi
                                                                          Eşya/Kamu Fatura Hal Tipi Fatura/Standart
                                                                          Kod Fatura
                                                                          Bu elemanda UBL-TR içerisinde yer alan
                                                                          fatura tiplerine ait kodlar yazılacaktır.
FATURA TİPİ                InvoiceTypeCode            “tip”               Kullanım/Örnek:
                                                                          Satış/İade/Tevkifat/Tevkifat              İade
                                                                          /İstisna/Özel Matrah/İhraç Kayıtlı
                                                                          Belgenin düzenlenme tarihi
FATURA TARİHİ              IssueDate                  “tarih”
                                                                          Kullanım/Örnek: Yıl-Ay-Gün
                                                                          Üç haneli alfanumerik birim kod ile 4
                                                                          hanesi belgenin düzenlendiği mali yılı
                                                                          gösteren 13 haneli müteselsil numaranın
FATURA NO                  ID                         “no”
                                                                          birleşiminden meydana gelen Belge
                                                                          Numarası.
                                                                          Kullanım/Örnek: GIB2023000000001
                                                                          Evrensel Tekil Tanımlama Numarası.
ETTN                       UUID                       “ettn”              Kullanım/Örnek:        534C0F4F-1064-4F9C-
                                                                          AB66-84C19C741C28
                                                                          Belgenin Para Birimi
Belge Para Birimi          DocumentCurrencyCode       “parabirimi”
                                                                          Kullanım/Örnek: TRY / USD / EUR
                           LegalMonetary/LineExte
Mal Hizmet Tutarı                                     “malhizmettoplam”   Mal Hizmet Toplam Tutar
                           nsionAmount
Mal Hizmet KDV Matrahı     TaxTotal/TaxSubTotal/T
                                                      “kdvmatrah()”       Mal Hizmet KDV Matrahı
                           axableAmount
                           TaxTotal/TaxSubTotal/T
Hesaplanan KDV Tutarı                                 “hesaplanankdv()”   Hesaplanan KDV Toplam Tutar
                           axAmount
                           LegalMonetary/TaxInclu
Vergi Dahil Toplam Tutar                              “vergidahil”        Vergiler Dahil Toplam Tutar
                           siveAmount
                           LegalMonetary/Payable
Ödenecek Tutar                                        “odenecek”          Ödenecek Tutar
                           Amount


   Karekod Standardı Kılavuzu                                                              Kasım 2023
   Versiyon 1.2                                                                              7 / 19
   ÖRNEK KAREKOD OKUTULDUĞUNDA AŞAĞIDAKİ GİBİ GÖZÜKMEKTEDİR.

   {"vkntckn":"1111111111",

   "avkntckn":"1111111111",

   "pasaportno":"123654",

   "aracikurumvkn":"1111111111",

   "senaryo":"TEMELFATURA",

   "tip":"SATIS",

   "tarih":"2022-08-17",

   "no":"GIB2022000000001",

   "ettn":"04e26a62-7c00-46d0-878c-6f7c60834525",

   "parabirimi":"TRY",

   "malhizmettoplam":"1000.00",

   "kdvmatrah(8)":"1000.00",

   "hesaplanankdv(8)":"80.00",

   "vergidahil":"1080.00",

   "odenecek":"1080.00"}


   2.2 e-Arşiv Fatura Belgesinde Karekod Bilgileri


   e-Arşiv fatura belgesinde Karekod üzerinde bulunması gereken bilgiler ve bu bilgilerin UBL alan
   adları, karekod alan adları ve kullanım açıklamaları aşağıdaki tabloda gösterilmektedir.

       Bilgiler             UBL Alan Adı             Karekod Alan Adı                   Açıklama
                       AccountingSupplierPart
                                                                        Mükellefin 10 haneli vergi kimlik numarası.
Gönderen VKN           y/Party/PartyIdentificati   “vkntckn”            “PartyIdentification/ID”          elemanının
                       on/ID                                            “schemeID” özelliği zorunludur.

                       AccountingSupplierPart
                                                                        Mükellefin 11 haneli TC kimlik numarası.
Gönderen TCKN          y/Party/PartyIdentificati   “vkntckn”            “PartyIdentification/ID”         elemanının
                       on/ID                                            “schemeID” özelliği zorunludur.

                       AccountingCustomerPar
                                                                        Mükellefin 10 haneli vergi kimlik numarası.
Alıcı VKN              ty/Party/PartyIdentifica    “avkntckn”           “PartyIdentification/ID”          elemanının
                       tion/ID                                          “schemeID” özelliği zorunludur.


   Karekod Standardı Kılavuzu                                                            Kasım 2023
   Versiyon 1.2                                                                            8 / 19
                          AccountingCustomerPar
                                                                          Mükellefin 11 haneli TC kimlik numarası.
Alıcı TCKN                ty/Party/PartyIdentifica   “avkntckn”           “PartyIdentification/ID”         elemanının
                          tion/ID                                         “schemeID” özelliği zorunludur.

                                                                          Kullanılan senaryodur.
SENARYO                   ProfileID                  “senaryo”
                                                                          Kullanım/Örnek: EARSIVFATURA
                                                                          Bu elemanda UBL-TR içerisinde yer alan
                                                                          fatura tiplerine ait kodlar yazılacaktır.
                          InvoiceTypeCode                                 Kullanım/Örnek:
FATURA TİPİ                                          “tip”
                                                                          Satış/İade/Tevkifat/İstisna/Özel
                                                                          Matrah/İhraç Kayıtlı/Hal Tipi Fatura Satış/Hal
                                                                          Tipi Fatura Komisyoncu
                                                                          Belgenin düzenlenme tarihi.
FATURA TARİHİ             IssueDate                  “tarih”
                                                                          Kullanım/Örnek: Yıl-Ay-Gün
                                                                          Üç haneli alfanumerik birim kod ile 4 hanesi
                                                                          belgenin düzenlendiği yılı gösteren 13 haneli
FATURA NO                 ID                         “no”                 müteselsil      numaranın         birleşiminden
                                                                          meydana gelen Belge Numarası.
                                                                          Kullanım/Örnek: GIB2021000000001
                                                                          Evrensel Tekil Tanımlama Numarası.
ETTN                      UUID                       “ettn”               Kullanım/Örnek:         534C0F4F-1064-4F9C-
                                                                          AB66-84C19C741C28
                                                                          Belgenin Para Birimi
Belge Para Birimi         DocumentCurrencyCode       “parabirimi”
                                                                          Kullanım/Örnek: TRY / USD / EUR
                          LegalMonetary/LineExte
Mal Hizmet Tutarı                                    “malhizmettoplam”    Mal Hizmet Toplam Tutar
                          nsionAmount
Mal    Hizmet       KDV
                          TaxTotal/TaxSubTotal/T
                                                     “kdvmatrah()”        Mal Hizmet KDV Matrahı
Matrahı                   axableAmount

Hesaplanan KDV Tutarı     TaxTotal/TaxAmount         “hesaplanankdv ()”   Hesaplanan KDV Toplam Tutar
                          LegalMonetary/TaxInclu
Vergi Dahil     Toplam
                                                     “vergidahil”         Vergiler Dahil Toplam Tutar
Tutar                     siveAmount
                          LegalMonetary/Payable
Ödenecek Tutar                                       “odenecek”           Ödenecek Tutar
                          Amount


   ÖRNEK KAREKOD OKUTULDUĞUNDA AŞAĞIDAKİ GİBİ GÖZÜKMEKTEDİR.

   {"vkntckn":"1111111111",

   "avkntckn":"1111111111",

   "senaryo":"EARSIVFATURA",

   "tip":"SATIS",

   "tarih":"2022-08-17",

   "no":"GIB2022000000011",

   "ettn":"04e26a62-7c00-45d0-968c-6f7c60834525",

   "parabirimi":"TRY",


   Karekod Standardı Kılavuzu                                                               Kasım 2023
   Versiyon 1.2                                                                               9 / 19
    "malhizmettoplam":"500.00",

    "kdvmatrah(8)":"500.00",

    "hesaplanankdv (8)":"40.00",

    "vergidahil":"540.00",

    "odenecek":"540.00"}


    2.3 e-İrsaliye Belgesinde Karekod Bilgileri


    e-İrsaliye belgesinde Karekod üzerinde bulunması gereken bilgiler ve bu bilgilerin UBL alan
    adları, karekod alan adları ve kullanım açıklamaları aşağıdaki tabloda gösterilmektedir.

        Bilgiler             UBL Alan Adı            Karekod Alan Adı                    Açıklama
                        DespatchSupplierParty/                          Mükellefin 10 haneli vergi kimlik numarası.
GönderenVKN                                       “vkntckn”             “PartyIdentification/ID”              elemanının
                        PartyIdentification/ID
                                                                        “schemeID” özelliği zorunludur.
                                                                        Mükellefin 11 haneli TC kimlik numarası.
                        DespatchSupplierParty/
GönderenTCKN                                      “vkntckn”             “PartyIdentification/ID”              elemanının
                        PartyIdentification/ID
                                                                        “schemeID” özelliği zorunludur.
                        DespatchCustomerParty                           Mükellefin 10 haneli vergi kimlik numarası.
AlıcıVKN                                          “avkntckn”            “PartyIdentification/ID”              elemanının
                        /PartyIdentification/ID
                                                                        “schemeID” özelliği zorunludur.
                        DespatchCustomerParty                           Mükellefin 11 haneli TC kimlik numarası.
AlıcıTCKN                                         “avkntckn”            “PartyIdentification/ID”              elemanının
                        /PartyIdentification/ID
                                                                        “schemeID” özelliği zorunludur.
                                                                        Kullanılan senaryodur.
SENARYO                 ProfileID                 “senaryo”             Kullanım/Örnek: Temel İrsaliye/Hal Tipi
                                                                        İrsaliye
                        DespatchAdviceTypeCo                            Bu elemanda UBL-TR içerisinde yer alan
İRSALİYE TİPİ                                     “tip”                 irsaliye tiplerine ait kodlar yazılacaktır.
                        de
                                                                        Kullanım/Örnek: SEVK/MATBUDAN
                        IssueDate                                       Belgenin düzenlenme tarihi.
BELGE TARİHİ                                      “tarih”
                                                                        Kullanım/Örnek: Yıl-Ay-Gün
                                                                        Üç haneli alfanumerik birim kod ile 4 hanesi
                                                                        belgenin düzenlendiği yılı gösteren 13 haneli
BELGE NO                ID                        “no”                  müteselsil       numaranın         birleşiminden
                                                                        meydana gelen Belge Numarası.
                                                                        Kullanım/Örnek: GIB2021000000001
                                                                        Evrensel Tekil Tanımlama Numarası.
ETTN                    UUID                      “ettn”                Kullanım/Örnek:          534C0F4F-1064-4F9C-
                                                                        AB66-84C19C741C28
                        Shipment/Delivery/Des
Fiili Sevk Tarihi                                                       Ürünlerin Sevk Tarihi
                        patch/ActualDespatchD     “sevktarihi”
                                                                        Kullanım/Örnek: Yıl-Ay-Gün
                        ate


    Karekod Standardı Kılavuzu                                                            Kasım 2023
    Versiyon 1.2                                                                            10 / 19
                         Shipment/Delivery/Des
                                                                                  Ürünlerin Sevk Zamanı
Fiili Sevk Zamanı        patch/ActualDespatchTi    “sevkzamani”                   Kullanım/Örnek:
                         me                                                       00(Saat):00(Dakika):00(Saniye)

                         Shipment/Delivery/Carr

Taşıyıcı Bilgileri VKN   ierParty/                 “tasiyicivkn”                  Taşıyıcının 10 haneli kimlik numarası.
                         PartyIdentification/ID
                         Shipment/ShipmentStag                                    Firma taşımayı kendisi yapıyor ise plaka
                         e/TransportMeans/Roa                                     bilgisi girilmelidir.
Taşıyıcı Plaka Bilgisi                             “plaka”
                         dTransport/LicensePlate                                  LicensePlateID” elemanının “schemeID”
                         ID                                                       özelliği zorunludur.


    ÖRNEK KAREKOD OKUTULDUĞUNDA AŞAĞIDAKİ GİBİ GÖZÜKMEKTEDİR.

    {"vkntckn":"1111111111",

    "avkntckn":"1111111111",

    "senaryo":"TEMELIRSALIYE",

    "tip":"SEVK",

    "tarih":"2022-08-17",

    "no":"IRS2022000000001",

    "ettn":"04e35a51-7c00-45d0-968c-6f7c60834525",

    "sevktarihi":"2022-08-17",

    "sevkzamani":"09:32:13",

    "tasiyicivkn":"1111111111",

    "plaka":"06AA0606"}


    2.4 e-SMM Belgesinde Karekod Bilgileri


    e-SMM belgesinde Karekod üzerinde bulunması gereken bilgiler ve bu bilgilerin adları, karekod
    alan adları ve kullanım açıklamaları aşağıdaki tabloda gösterilmektedir.

           Bilgiler                  Karekod Alan Adı                                     Açıklama
GönderenVKN                   “vkntckn”                            Mükellefin 10 haneli vergi kimlik numarası zorunludur.
GönderenTCKN                  “vkntckn”                            Mükellefin 11 haneli TC kimlik numarası zorunludur.
AlıcıVKN                      “avkntckn”                           Mükellefin 10 haneli vergi kimlik numarası zorunludur.


    Karekod Standardı Kılavuzu                                                                     Kasım 2023
    Versiyon 1.2                                                                                     11 / 19
AlıcıTCKN                    “avkntckn”              Mükellefin 11 haneli TC kimlik numarası zorunludur.
                                                     Belgenin düzenlenme tarihi.
BELGE TARİHİ                 “tarih”
                                                     Kullanım/Örnek: Yıl-Ay-Gün
                                                     Üç haneli alfanumerik birim kod ile 4 hanesi belgenin
                                                     düzenlendiği yılı gösteren 13 haneli müteselsil numaranın
BELGE NO                     “no”
                                                     birleşiminden meydana gelen Belge Numarası.
                                                     Kullanım/Örnek: GIB2021000000001
                                                     Evrensel Tekil Tanımlama Numarası.
ETTN                         “ettn”                  Kullanım/Örnek:                534C0F4F-1064-4F9C-AB66-
                                                     84C19C741C28
                                                     Belgenin Para Birimi
Belge Para Birimi            “parabirimi”
                                                     Kullanım/Örnek: TRY / USD / EUR
Brüt Ücret Tutarı            “brutucret”             Brüt Ücret Tutarı.
Tahsil KDV Tutarı            “tahsilkdv”             Tahsil edilen KDV tutarı
KDV Tevkifat Tutarı          “kdvtevkifat”           KDV Tevkifat Tutarı

GV Stopaj Tutarı             “gvstopaj”              Gelir Vergisi Stopaj Tutarı

KDV Tutarı                   “kdvtutari”             KDV Tutarı

Net Ücret Tutarı             “netucret”              Toplam Tutarı
Tahsilat (Net Tahsilat)
                             “tahsilat”              Tahsil edilecek Tutar


    ÖRNEK KAREKOD OKUTULDUĞUNDA AŞAĞIDAKİ GİBİ GÖZÜKMEKTEDİR.

    {"vkntckn":"1111111111",

    "avkntckn":"1111111111",

    "tarih":"2022-08-17",

    "no":"GIB2022000000001",

    "ettn":"05e37a73-8c10-46d0-878c-6f7c60834525",

    "parabirimi":"TRY",

    "brutucret":"1000.00",

    "tahsilkdv":"90.00",

    "kdvtevkifat":"90.00",

    "gvstopaj":"200.00",

    "kdvtutari":"180.00",

    "netucret":"800.00",

    "tahsilat":"890.00"}


    Karekod Standardı Kılavuzu                                                       Kasım 2023
    Versiyon 1.2                                                                       12 / 19
       2.5 e-MM Belgesinde Karekod Bilgileri
       e-MM belgesinde Karekod üzerinde bulunması gereken bilgiler ve bu bilgilerin UBL alan adları,
       karekod alan adları ve kullanım açıklamaları aşağıdaki tabloda gösterilmektedir.

          Bilgiler              UBL Alan Adı              Karekod Alan Adı                    Açıklama
                           AccountingSupplierPart
                                                                             Mükellefin 10 haneli vergi kimlik numarası.
GönderenVKN                y/Party/PartyIdentificati   “vkntckn”             “PartyIdentification/ID”          elemanının
                           on/ID                                             “schemeID” özelliği zorunludur.

                           AccountingSupplierPart
                                                                             Mükellefin 11 haneli TC kimlik numarası.
GönderenTCKN               y/Party/PartyIdentificati   “vkntckn”             “PartyIdentification/ID”         elemanının
                           on/ID                                             “schemeID” özelliği zorunludur.

                           AccountingCustomerPar
                                                                             Mükellefin 10 haneli vergi kimlik numarası.
AlıcıVKN                   ty/Party/PartyIdentifica    “avkntckn”            “PartyIdentification/ID”          elemanının
                           tion/ID                                           “schemeID” özelliği zorunludur.

                           AccountingCustomerPar
                                                                             Mükellefin 11 haneli TC kimlik numarası.
AlıcıTCKN                  ty/Party/PartyIdentifica    “avkntckn”            “PartyIdentification/ID”         elemanının
                           tion/ID                                           “schemeID” özelliği zorunludur.

                                                                             Kullanılan senaryodur.
SENARYO                    ProfileID                   “senaryo”
                                                                             Kullanım/Örnek: EARSIVBELGE
                                                                             Bu elemanda UBL-TR içerisinde yer alan
TİPİ                       CreditNoteTypeCode          “tip”                 fatura tiplerine ait kodlar yazılacaktır.
                                                                             Kullanım/Örnek: MUSTAHSILMAKBUZU
                                                                             Belgenin düzenlenme tarihi.
BELGE TARİHİ               IssueDate                   “tarih”
                                                                             Kullanım/Örnek: Yıl-Ay-Gün
                                                                             Üç haneli alfanumerik birim kod ile 4 hanesi
                                                                             belgenin düzenlendiği yılı gösteren 13 haneli
BELGE NO                   ID                          “no”                  müteselsil      numaranın         birleşiminden
                                                                             meydana gelen Belge Numarası.
                                                                             Kullanım/Örnek: GIB2021000000001
                                                                             Evrensel Tekil Tanımlama Numarası.
ETTN                       UUID                        “ettn”                Kullanım/Örnek:         534C0F4F-1064-4F9C-
                                                                             AB66-84C19C741C28
                                                                             Belgenin Para Birimi
Belge Para Birimi          DocumentCurrencyCode        “parabirimi”
                                                                             Kullanım/Örnek: TRY / USD / EUR
Mal Hizmet Toplam          LegalMonetaryTotal/Lin
                                                       “malhizmettoplam”     Mal Hizmet Toplam Tutarı
Tutarı                     eExtensionAmount
                           TaxTotal/TaxSubTotal/T
GV Stopaj Tutarı                                       “gvstopaj”            Gelir Vergisi Stopaj Toplam Tutarı
                           axAmount
                           TaxTotal/TaxSubTotal/T
Mera Fonu Ücreti                                       “merafonu”            Mera Fonu Toplam Tutarı
                           axAmount
                           TaxTotal/TaxSubTotal/T
Borsa Tescil Ücreti                                    “borsatescilucreti”   Borsa Tescil Ücreti Toplam Tutarı
                           axAmount
Hesaplanan SGK Prim        TaxTotal/TaxSubTotal/T
                                                       "sgkprimkesintisi"    Hesaplanan SGK Prim Kesintisi
Kesintisi                  axAmount
                           LegalMonetaryTotal/Pa
Ödenecek Tutar                                         “odenecek”            Ödenecek Tutar
                           yableAmount

       Karekod Standardı Kılavuzu                                                              Kasım 2023
       Versiyon 1.2                                                                              13 / 19
   ÖRNEK KAREKOD OKUTULDUĞUNDA AŞAĞIDAKİ GİBİ GÖZÜKMEKTEDİR.

   {"vkntckn":"1111111111",

   "avkntckn":"1111111111",

   "senaryo":"EARSIVBELGE",

   "tip":"MUSTAHSILMAKBUZU",

   "tarih":"2022-08-17",

   "no":"GIB2022000000001",

   "ettn":"04e35a62-7c00-45d0-968c-6f7c60834525",

   "parabirimi":"TRY",

   "malhizmettoplam":"5000.00",

   "gvstopaj":"200.00",

   "merafonu":"100.00",

   "borsatescilucreti":92.00",

   "sgkprimkesintisi":"100.00",

   "odenecek":"4508.00"}


   2.6 e-Sigorta Komisyon Gider Belgesinde Karekod Bilgileri


   e-Sigorta Komisyon Gider belgesinde Karekod üzerinde bulunması gereken bilgiler ve bu
   bilgilerin UBL alan adları, karekod alan adları ve kullanım açıklamaları aşağıdaki tabloda
   gösterilmektedir.

        Bilgiler                 UBL Alan Adı           Karekod Alan Adı                   Açıklama
                           AccountingSupplierParty/
                                                                           Mükellefin 10 haneli vergi kimlik numarası.
Gönderen VKN               Party/PartyIdentification/   “vkntckn”          “PartyIdentification/ID”          elemanının
                           ID                                              “schemeID” özelliği zorunludur.

                           PartyName                                       Vergi kimlik numarası yazılması durumunda
Gönderen UNVAN                                          “unvan”
                                                                           Unvan yazılmalıdır.
                           AccountingCustomerParty
                                                                           Mükellefin 10 haneli vergi kimlik numarası.
Alıcı VKN                  /Party/PartyIdentification   “avkntckn”         “PartyIdentification/ID”          elemanının
                           /ID                                             “schemeID” özelliği zorunludur.

                                                                           Kullanılan senaryodur.
SENARYO                    ProfileID                    “senaryo”
                                                                           Kullanım/Örnek: EARSIVFATURA


   Karekod Standardı Kılavuzu                                                               Kasım 2023
   Versiyon 1.2                                                                               14 / 19
                                                                              Bu elemanda UBL-TR içerisinde yer alan tipe
                               CreditNoteTypeCode                             ait kodlar yazılacaktır.
TİPİ                                                     “tip”
                                                                              Kullanım/Örnek:
                                                                              SIGORTAKOMISYONGIDERBELGESI
                                                                              Belgenin düzenlenme tarihi.
BELGE TARİHİ                   IssueDate                 “tarih”
                                                                              Kullanım/Örnek: Yıl-Ay-Gün
                                                                              Üç haneli alfanumerik birim kod ile 4 hanesi
                                                                              belgenin düzenlendiği yılı gösteren 13 haneli
BELGE NO                       ID                        “no”                 müteselsil      numaranın       birleşiminden
                                                                              meydana gelen Belge Numarası.
                                                                              Kullanım/Örnek: GIB2022000000001
                                                                              Evrensel Tekil Tanımlama Numarası.
ETTN                           UUID                      “ettn”               Kullanım/Örnek: 7ef629d7-5fea-4102-86d4-
                                                                              6620c963b071
                                                                              Belgenin Para Birimi
Belge Para Birimi              DocumentCurrencyCode      “parabirimi”
                                                                              Kullanım/Örnek: TRY

İhtihsal Komisyon Toplam       LegalMonetary/Allowanc
                                                         “istihsalkomisyon”   İstihsal Komisyon Toplam Tutarı
Tutarı                         eTotalAmount
İptal Komisyonu Toplam
                               LegalMonetary/ChargeTot
                                                         “iptalkomisyon”      İptal Komisyonu Toplam Tutarı
Tutarı                         alAmount


       ÖRNEK KAREKOD OKUTULDUĞUNDA AŞAĞIDAKİ GİBİ GÖZÜKMEKTEDİR.
       {"vkntckn": "1234567890",

        "avkntckn": "1234567890",

        "senaryo": "EARSIVBELGE",

        "tip": "SIGORTAKOMISYONGIDERBELGESI",

        "tarih": "2022-03-17",

        "no": "GIB2022000000001",

        "ettn": "7ef629d7-5fea-4102-86d4-6620c963b071",

        "parabirimi": "TRY",

        "istihsalkomisyon": "50",

        "iptalkomisyon": "40"}


       Karekod Standardı Kılavuzu                                                              Kasım 2023
       Versiyon 1.2                                                                              15 / 19
       2.7 e-Döviz ve Kıymetli Maden Alım Satım Belgesinde Karekod Bilgileri


       e-Döviz ve Kıymetli Maden Alım Satım belgesinde Karekod üzerinde bulunması gereken bilgiler
       ve bu bilgilerin UBL alan adları, karekod alan adları ve kullanım açıklamaları aşağıdaki tabloda
       gösterilmektedir.

          Bilgiler                UBL Alan Adı           Karekod Alan Adı                           Açıklama
                           AccountingSupplierParty/                                 Mükellefin 10 haneli vergi kimlik numarası.
GönderenVKN                                           “vkntckn”                     “PartyIdentification/ID”            elemanının
                           PartyIdentification/ID
                                                                                    “schemeID” özelliği zorunludur.
                                                                                    Mükellefin 11 haneli TC kimlik numarası.
                           AccountingSupplierParty/
GönderenTCKN                                          “vkntckn”                     “PartyIdentification/ID”            elemanının
                           PartyIdentification/ID
                                                                                    “schemeID” özelliği zorunludur.
                           AccountingCustomerParty                                  Mükellefin 10 haneli vergi kimlik numarası.
AlıcıVKN                                              “avkntckn”                    “PartyIdentification/ID”            elemanının
                           /PartyIdentification/ID
                                                                                    “schemeID” özelliği zorunludur.
                           AccountingCustomerParty                                  Mükellefin 11 haneli TC kimlik numarası.
AlıcıTCKN                                             “avkntckn”                    “PartyIdentification/ID”            elemanının
                           /PartyIdentification/ID
                                                                                    “schemeID” özelliği zorunludur.
                                                                                    Kullanılan senaryodur.
SENARYO                    ProfileID                  “senaryo”                     Kullanım/Örnek:                EDOVIZBELGE/
                                                                                    EKIYMETLIMADENBELGE
                                                                                    Bu elemanda UBL-TR içerisinde yer alan
TİPİ                       CreditNoteTypeCode         “tip”                         irsaliye tiplerine ait kodlar yazılacaktır.
                                                                                    Kullanım/Örnek: ALIM / SATIM
                           IssueDate                                                Belgenin düzenlenme tarihi.
BELGE TARİHİ                                          “tarih”
                                                                                    Kullanım/Örnek: Yıl-Ay-Gün
                                                                                    Üç haneli alfanumerik birim kod ile 4
                                                                                    hanesi belgenin düzenlendiği yılı gösteren
                                                                                    13      haneli      müteselsil      numaranın
BELGE NO                   ID                         “no”
                                                                                    birleşiminden meydana gelen Belge
                                                                                    Numarası.
                                                                                    Kullanım/Örnek: GIB2023000000001
                                                                                    Evrensel Tekil Tanımlama Numarası.
ETTN                       UUID                       “ettn”                        Kullanım/Örnek:         645C0F4F-1064-4F9C-
                                                                                    AB66-84C19C852C28
                           LegalMonetary/LineExten
Döviz/Kıymetli Maden
                                                      “miktari()”                   Döviz/Kıymetli Maden Miktarı.
Miktarı                    sionAmount
                           PaymentExchangeRate/Ca                                   EDOVIZBELGE senaryosunda
Uygulanan      Kur/Birim
                                                      “uygulanankur”/”birimfiyat”   “uygulanankur” ,EKIYMETLIMADENBELGE
Fiyat                      lculationRate
                                                                                    senaryosunda “birimfiyat” kullanılacaktır.
                                                                                    Döviz karşılığı yazılacaktır. Sadece
                           LegalMonetary/
Döviz Karşılığı                                       “dovizkarsiligi”              EDOVIZBELGE senaryosunda
                           LineExtensionAmount
                                                                                    kullanılacaktır.
                                                                                    Türk Lirası karşılığı yazılacaktır. Sadece
                           LegalMonetary/TaxInclusi
TL Karşılığı                                          “tlkarsiligi”                 EDOVIZBELGE senaryosunda
                           veAmount
                                                                                    kullanılacaktır.
                           LegalMonetary/PayableA
Toplam Tutar                                          “odenecek()”                  Ödenecek Tutar
                           mount

       Karekod Standardı Kılavuzu                                                                   Kasım 2023
       Versiyon 1.2                                                                                   16 / 19
ÖRNEK KAREKOD OKUTULDUĞUNDA AŞAĞIDAKİ GİBİ GÖZÜKMEKTEDİR.

EDOVIZBELGE Senaryosunda;

{"vkntckn":"1111111111",

"avkntckn":"1111111111",

"senaryo":"EDOVIZBELGE",

"tip":"ALIM",

"tarih":"2022-08-17",

"no":"GIB2022000000001",

"ettn":"04e26a62-7c00-46d0-878c-6f7c60834525",

"miktari(EUR)":"100.00",

"uygulanankur":"18.6543",

"dovizkarsiligi":"98.00",

"tlkarsiligi":"1865.43",

"odenecek(TRY)":"1865.43"}


EKIYMETLIMADENBELGE Senaryosunda;

{"vkntckn":"1111111111",

"avkntckn":"1111111111",

"senaryo":" EKIYMETLIMADENBELGE",

"tip":"ALIM",

"tarih":"2022-08-17",

"no":"GIB2022000000001",

"ettn":"04e26a62-7c00-46d0-878c-6f7c60834525",

"miktari(22C_XAU)":"5",

"birimfiyat":" 1754.38596",

"odenecek(TRY)":"8775.00"}


Karekod Standardı Kılavuzu                                  Kasım 2023
Versiyon 1.2                                                  17 / 19
       2.8 e-Adisyon Belgesinde Karekod Bilgileri


       e-Adisyon belgesinde Karekod üzerinde bulunması gereken bilgiler ve bu bilgilerin UBL alan
       adları, karekod alan adları ve kullanım açıklamaları aşağıdaki tabloda gösterilmektedir.

          Bilgiler                UBL Alan Adı          Karekod Alan Adı                    Açıklama
                           AccountingSupplierParty/                        Mükellefin 10 haneli vergi kimlik numarası.
GönderenVKN                                           “vkntckn”            “PartyIdentification/ID”              elemanının
                           PartyIdentification/ID
                                                                           “schemeID” özelliği zorunludur.
                                                                           Mükellefin 11 haneli TC kimlik numarası.
                           AccountingSupplierParty/
GönderenTCKN                                          “vkntckn”            “PartyIdentification/ID”              elemanının
                           PartyIdentification/ID
                                                                           “schemeID” özelliği zorunludur.
                           AccountingCustomerParty                         Mükellefin 10 haneli vergi kimlik numarası.
AlıcıVKN                                              “avkntckn”           “PartyIdentification/ID”              elemanının
                           /PartyIdentification/ID
                                                                           “schemeID” özelliği zorunludur.
                           AccountingCustomerParty                         Mükellefin 11 haneli TC kimlik numarası.
AlıcıTCKN                                             “avkntckn”           “PartyIdentification/ID”              elemanının
                           /PartyIdentification/ID
                                                                           “schemeID” özelliği zorunludur.
                                                                           Kullanılan senaryodur.
SENARYO                    ProfileID                  “senaryo”
                                                                           Kullanım/Örnek: EARSIVBELGE
                                                                           Bu elemanda UBL-TR içerisinde yer alan
TİPİ                       CreditNoteTypeCode         “tip”                irsaliye tiplerine ait kodlar yazılacaktır.
                                                                           Kullanım/Örnek: ADISYON
                           IssueDate                                       Belgenin düzenlenme tarihi.
BELGE TARİHİ                                          “tarih”
                                                                           Kullanım/Örnek: Yıl-Ay-Gün
                                                                           Üç haneli alfanumerik birim kod ile 4 hanesi
                                                                           belgenin düzenlendiği yılı gösteren 13 haneli
BELGE NO                   ID                         “no”                 müteselsil       numaranın         birleşiminden
                                                                           meydana gelen Belge Numarası.
                                                                           Kullanım/Örnek: GIB2021000000001
                                                                           Evrensel Tekil Tanımlama Numarası.
ETTN                       UUID                       “ettn”               Kullanım/Örnek:          645C0F4F-1064-4F9C-
                                                                           AB66-84C19C852C28
                           LegalMonetary/PayableA                          Ödenecek Tutar. Para birimi parantez içine
Ödenecek Tutar                                        “odenecek ()”
                           mount                                           yazılacaktır.
       ÖRNEK KAREKOD OKUTULDUĞUNDA AŞAĞIDAKİ GİBİ GÖZÜKMEKTEDİR.

       {"vkntckn":"1111111111",

       "avkntckn":"1111111111",

       "senaryo":"EARSIVBELGE",

       "tip":"ADISYON",

       "tarih":"2022-08-17",

       "no":"GIB2022000000001",

       "ettn":"04e26a62-7c00-46d0-878c-6f7c60834525",

       "odenecek(TRY)":"1080.00"}


       Karekod Standardı Kılavuzu                                                            Kasım 2023
       Versiyon 1.2                                                                            18 / 19
3 Karekod Bilgilerinin Gösterimi


Kılavuzun 2. bölümünde belirtilen alanları içerecek şekilde oluşturulan Karekod un ilgili
elektronik belgenin sağ üst köşesinde yer alması gerekmektedir.

509 Sıra No.lu Vergi Usul Kanunu Genel Tebliğin “V.5.2. e-Arşiv Faturanın Düzenlenmesi ve
İletilmesi” başlıklı bölümünde yer alan açıklamalara göre EPDK’dan alınan dağıtım veya tedarik
lisansları ile doğal gaz ve elektrik dağıtım ve satış faaliyetinde bulunanlar ile 8/1/2018 tarih ve
30295 sayılı Resmî Gazete’de yayımlanan Karayolu Taşıma Yönetmeliği uyarınca M1, M2 yetki
belgesi alan kargo ve lojistik işletmeleri ile Başkanlıktan yazılı izin alan mükelleflere kullanma
izni verilen el terminalleri aracılığıyla e-arşiv fatura düzenlemesi durumunda düzenlenen e-
arşiv faturaların kağıt çıktılarında karekod bilgisinin yer alması zorunluluğu bulunmamaktadır.
Ancak söz konusu faturaların elektronik ortamda saklanan dosyalarının karekod içerecek
şekilde görüntülenmesi gerekmektedir.


Karekod Standardı Kılavuzu                                                            Kasım 2023
Versiyon 1.2                                                                            19 / 19
