# Resmî Gazete arşivi (metin)

Kaynak: yalnızca **resmigazete.gov.tr** (`https://www.resmigazete.gov.tr/eskiler/YYYY/AA/YYYYAAGG.htm`).
Kapsam: **01.01.2022'den itibaren** her yayım günü. Yeni günler, günlük mevzuat görevinde
`python3 araclar/rg/rg_cek.py --son 7` ile eklenir.

## Yapı

| Yol | İçerik |
|---|---|
| `YYYY/AA/YYYYAAGG.md` | O günün künyesi (tarih, sayı, kaynak adres, mükerrer sayılar), fihristin tamamı (bölüm / başlık / madde / bağlantı) ve seçilen maddelerin tam metni |
| `dizin.csv` | Her madde tek satır: tarih, sayı, mükerrer, bölüm, kategori, madde adı, kaynak bağlantı, metin dosyası |

**Tam metni alınanlar:** Yasama, Yürütme ve İdare ile Yargı bölümlerindeki maddeler (kanunlar,
Cumhurbaşkanlığı kararnameleri, Cumhurbaşkanı kararları, yönetmelikler, tebliğler, genelgeler,
kurul kararları, Anayasa Mahkemesi ve Yargıtay/Danıştay kararları). Milletlerarası andlaşmalardan
yalnızca vergi, gümrük, ticaret, yatırım, ekonomi, mali konular ve sosyal güvenlikle ilgili olanlar.

**Yalnızca fihristte yer alanlar (başlık ve bağlantı):** İlân bölümü, atama kararları,
üniversite ve yükseköğretim yönetmelikleri, diğer milletlerarası andlaşmalar.

## Dikkat

- Resmî Gazete'deki PDF'lerin bir kısmı (özellikle Cumhurbaşkanı kararları, milletlerarası
  andlaşmalar ve Anayasa Mahkemesi kararları) **taranmış görüntüdür**. Bunlarda metin
  `METİN ÇIKARILAMADI — OCR BEKLİYOR` notuyla işaretlidir ve yalnızca PDF'teki başlık satırları
  yer alır. Bu metinler için kaynak PDF'e bakınız; OCR ile çevrildiklerinde not güncellenir.
- Metinler otomatik çıkarılmıştır. Dayanak gösterilmeden önce kaynak sayfadan teyit ediniz
  (CLAUDE.md, 3. bölüm: çift doğrulama).
- Arama: `python3 araclar/ara/ara.py ara "gecikme zammı" --yol resmi-gazete`
