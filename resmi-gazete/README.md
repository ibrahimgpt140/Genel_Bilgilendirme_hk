# Resmî Gazete arşivi (metin)

Kaynak: yalnızca **resmigazete.gov.tr** (`https://www.resmigazete.gov.tr/eskiler/YYYY/AA/YYYYAAGG.htm`).
Kapsam: **27.06.2000'den (sayı 24092) itibaren** her yayım günü ve mükerrer sayıları. Yeni günler, günlük mevzuat görevinde
`python3 araclar/rg/rg_cek.py --son 7` ile eklenir.

2000 öncesi sayılar arşive alınmamıştır. Gerekirse `https://www.resmigazete.gov.tr/arsiv/<sayı>.pdf`
adresinden (sayı 1–24093) tek tek okunur; bu PDF'ler taranmıştır ve metin katmanları hatalıdır.

## Yapı

| Yol | İçerik |
|---|---|
| `YYYY/AA/YYYYAAGG.md` | O günün künyesi (tarih, sayı, kaynak adres, mükerrer sayılar), fihristin tamamı (bölüm / başlık / madde / bağlantı) ve seçilen maddelerin tam metni |
| `dizin-2000-2021.csv` | 27.06.2000–31.12.2021 dizini (sütunlar `dizin.csv` ile aynı) |
| `dizin.csv` | 01.01.2022'den itibaren her madde tek satır: tarih, sayı, mükerrer, bölüm, kategori, madde adı, kaynak bağlantı, metin dosyası |

**Tam metni alınanlar:** Yasama, Yürütme ve İdare ile Yargı bölümlerindeki maddeler (kanunlar,
Cumhurbaşkanlığı kararnameleri, Cumhurbaşkanı kararları, yönetmelikler, tebliğler, genelgeler,
kurul kararları, Anayasa Mahkemesi ve Yargıtay/Danıştay kararları). Milletlerarası andlaşmalardan
yalnızca vergi, gümrük, ticaret, yatırım, ekonomi, mali konular ve sosyal güvenlikle ilgili olanlar.

**Yalnızca fihristte yer alanlar (başlık ve bağlantı):** İlân bölümü, atama kararları,
üniversite ve yükseköğretim yönetmelikleri, diğer milletlerarası andlaşmalar.

**2000–2021 arasında kişisel veri gereği metni çıkarılanlar:** yalnızca kişi veya firma dökümü olan
maddeler (vatandaşlık, ceza kaldırma, malvarlığı dondurma ve madalya kararları; teşvik, izin ve
istisna belgesi listeleri). Başlık ve kaynak bağlantısı durur, metnin yerinde `METİN ALINMADI` notu
bulunur. Kalan metinlerde etiketli T.C. kimlik ve vergi kimlik numaraları gizlenmiştir
(`araclar/rg/gizle.py`).

## Dikkat

- 2000'li yılların bir kısım maddesi sitede yalnızca sayfa görseli olarak yayımlanmıştır. 2000–2021
  arasında vergi, SGK, gümrük, ticaret ve mali konulu görseller ile taranmış PDF'ler OCR ile
  çevrilmiştir (çok uzun belgelerde ilk 80 sayfa); öteki konulardakiler OCR beklemektedir. OCR
  metnindeki rakam ve tarihler kaynaktan teyit edilir.
- Resmî Gazete sitesinde sayı numarası hatalı veya eksik olan günlerin dosyasında `Sayı notu` satırı bulunur.
- Resmî Gazete'deki PDF'lerin bir kısmı (özellikle Cumhurbaşkanı kararları, milletlerarası
  andlaşmalar ve Anayasa Mahkemesi kararları) **taranmış görüntüdür**. Bunlarda metin
  `METİN ÇIKARILAMADI — OCR BEKLİYOR` notuyla işaretlidir ve yalnızca PDF'teki başlık satırları
  yer alır. Bu metinler için kaynak PDF'e bakınız; OCR ile çevrildiklerinde not güncellenir.
- Metinler otomatik çıkarılmıştır. Dayanak gösterilmeden önce kaynak sayfadan teyit ediniz
  (CLAUDE.md, 3. bölüm: çift doğrulama).
- Arama: `python3 araclar/ara/ara.py ara "gecikme zammı" --yol resmi-gazete`
