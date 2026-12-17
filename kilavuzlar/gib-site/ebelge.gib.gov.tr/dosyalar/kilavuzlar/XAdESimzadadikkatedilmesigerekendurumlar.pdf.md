---
tur: "e-Belge (ebelge.gib.gov.tr)"
baslik: "bağlantıda"
kaynak: "https://ebelge.gib.gov.tr/dosyalar/kilavuzlar/XAdESimzadadikkatedilmesigerekendurumlar.pdf"
gib_sayfa: "https://ebelge.gib.gov.tr/duyurular.html"
sayfa: 1
sha256: 4beaae69ac62777dbe03f60a87e1e157b6069bfceb6167bbce3490018b8431aa
boyut_bayt: 20674
donusturme: "pdftotext"
alindi: 2026-12-16
---

# bağlantıda

> Kaynak PDF depoya konmadı; adres ve SHA-256 yukarıda.

XAdES İmzada Dikkat Edilmesi Gerekli Durumlar
1. SignedProperties için kullanılan reference elemanının type kullanımını zorunludur ve değer
   olarak http://uri.etsi.org/01903#SignedProperties girilmelidir.

   Örnek:
   <ds:Reference Id="SignedProperties-Reference" Type="http://uri.etsi.org/01903#SignedProperties" URI="#SignedProperties">


2. QualifyingProperties Target bölümündeki değer referans verilen imza(Signature) elemanının
   Id'sinin adresi olmalıdır.

   Örnek:
   <ds:Signature Id="Signature_TST2013000000766">
   ...
   <xades:QualifyingProperties Target="#Signature_TST2013000000766">
