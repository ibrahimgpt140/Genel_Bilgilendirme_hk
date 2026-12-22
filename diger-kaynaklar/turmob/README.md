# TÜRMOB kaynakları

> Bu dosya betikle üretilir (`araclar/turmob/derle4.py`). Tarama tarihi: 22.12.2026.

Türkiye Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirler Odaları Birliğinin sitesinden (https://www.turmob.org.tr) alınan belgelerdir. Site `gov.tr` uzantılı olmadığından belgeler ana mevzuat klasörlerinden ayrı tutulur. Yalnızca depodaki resmî metinlerde bulunmayan belgelerin metni alınmıştır; depoda bulunanların yalnızca yolu dizine yazılmıştır.

## Klasörler ve dizinler

| Yol | İçerik | Sayı |
|---|---|---|
| `mevzuat-arsivi/` | Bakanlık, GİB ve SGK genelge, genel yazı, duyuru ve taslakları | 1.207 |
| `mecburi-meslek-kararlari/` | Mecburi meslek kararları | 7 |
| `genelgeler/` | TÜRMOB genelgeleri | 18 |
| `haber-ekleri/` | Haberlere ekli GİB rehberleri (eski yıllar), GİB yazıları ve duyuruları | 46 |
| `dizin-mevzuat-arsivi.csv` | Sitedeki mevzuat arşivinin tamamı ve depodaki karşılığı | 12.322 |
| `dizin-haber-ekleri.csv` | Haberlere ekli dosyalar ve depodaki karşılığı | 170 |
| `dizin-sirkuler.csv` | TÜRMOB mevzuat sirkülerleri (başlık ve bağlantı) | 1.906 |
| `dizin-pratik-bilgi.csv` | Pratik bilgiler (başlık ve bağlantı) | 113 |
| `dizin-e-kutuphane.csv` | E-kütüphane yayınları (başlık ve bağlantı) | 4.715 |
| `gezilen-sayfalar.csv` | Gezilen, açılmayan ve atlanan sayfalar | 15.711 |
| `gezilen-dosyalar.csv` | Sayfalarda görülen dosya bağlantıları | 9.441 |

## Mevzuat arşivinin depoyla karşılaştırılması

| Tür | Depoda var | Eklendi | Yinelenen kayıt | Metni sitede yok | Alınmadı | Toplam |
|---|---|---|---|---|---|---|
| Resmi Gazete | 9.314 | 36 | 0 | 11 | 7 | 9.368 |
| M.B. Duyurusu | 406 | 530 | 5 | 140 | 2 | 1.083 |
| SGK Genelgesi | 292 | 114 | 1 | 8 | 0 | 415 |
| Maliye Bakanlığı Sirküleri | 332 | 1 | 0 | 1 | 0 | 334 |
| SGK Duyurusu | 30 | 202 | 0 | 75 | 4 | 311 |
| Taslak | 192 | 54 | 5 | 17 | 1 | 269 |
| SGK Genel Yazı | 113 | 61 | 10 | 53 | 0 | 237 |
| Genel Yazı | 14 | 141 | 0 | 36 | 0 | 191 |
| Maliye Bakanlığı Genelgesi | 29 | 54 | 1 | 6 | 0 | 90 |
| M.B. Basın Açıklaması | 4 | 14 | 0 | 4 | 0 | 22 |
| Tasarı | 2 | 0 | 0 | 0 | 0 | 2 |
| **Toplam** | **10.728** | **1.207** | **22** | **351** | **14** | **12.322** |

- **Depoda var:** Belgeden alınan örnek parçalar depodaki metinde bulundu ya da belge numarası veya Resmî Gazete sayısı eşleşti. Satır satır karşılaştırma değildir.
- **Eklendi:** Depodaki resmî metinlerde bulunmadığı için TÜRMOB kopyasından alındı; `gov.tr` metniyle karşılaştırılmadı.
- **Metni sitede yok:** Kayıt listede duruyor ancak dosyası açılmıyor, boş ya da üzerine başka belge yazılmış.
- **Alınmadı:** Nedeni dizinin son sütunundadır.

## Kullanırken dikkat edilecekler

- "OCR İLE ÇEVRİLDİ" notlu metinlerde rakam ve tarihler kaynak belgeden teyit edilmeden kullanılmaz.
- Dosya adındaki tarih, TÜRMOB'un kayıt tarihidir; belgenin kendi tarihi metinden okunur.
- Eski yıllara ait rehber, genelge ve duyurular yürürlükten kalkmış olabilir.
- `resmi-gazete/2000`–`resmi-gazete/2021` yolları, Resmî Gazete arşivinin bu yılları depoya birleştirildiğinde açılır.
- T.C. kimlik veya vergi kimlik numarası denetiminden geçen sayılar metinlerde yıldızla kapatılmıştır.

## Gezinme özeti ve kapsam dışı bırakılanlar

- Gezilen sayfa: 14.979 (14.278 açıldı, 165 ölü bağlantı, 536 sayfada sitenin kendi sunucu hatası). Site dışına yönlendiren haber: 124.
- Sirküler, kitap, dergi ve bültenler TÜRMOB'un telifli yayınıdır; metinleri alınmadı, başlık ve bağlantıları dizine yazıldı.
- Disiplin kurulu kararları kişi adı içerdiğinden alınmadı.
- Şifre isteyen bölümler (e-Birlik, Emsal Yargı Kararları) açılmadı.
- Vefat ilanları, fotoğraf ve video sayfaları, anlaşmalı kuruluşlar ve vergi takvimleri atlandı (608 bağlantı).
