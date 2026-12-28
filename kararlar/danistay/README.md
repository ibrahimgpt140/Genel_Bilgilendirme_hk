# Danıştay Kararları

Danıştay vergi dairelerinin ve Vergi Dava Daireleri Kurulunun (VDDK) kararları.
Kararlar yalnızca resmî kaynaktan, **Danıştay Karar Arama** (karararama.danistay.gov.tr,
arka ucu bedesten.adalet.gov.tr) sisteminden alınır.
22.12.2026'dan itibaren ikinci resmî kaynak, Adalet Bakanlığının
[UYAP Mevzuat ve İçtihat Programı](https://mevzuat.adalet.gov.tr/)'dır; hangi kararın
nereden alındığı dosyanın `kaynak` alanında yazar.

## Klasörler ve dosyalar

| Yol | İçerik |
|---|---|
| `vddk/<yıl>/`, `3-daire/<yıl>/`, `4-daire/<yıl>/`, `7-daire/<yıl>/`, `9-daire/<yıl>/` | Tam metni alınmış kararlar; klasör yılı **karar** yılıdır. Her karar `E<esas>_K<karar>.md` (künye + karar metni; ilk aktarımdaki 44 kararda ayrıca özet ve aynı adla `.pdf`) |
| `dizin/<daire>-<yıl>.csv` | Karar dizini: o daire ve karar yılındaki **tüm** kararların künyesi (daire, E/K, tarih, belge no, tam metin dosyası, kaynak bağlantısı) |
| `dizin/vergi-emsal-aramalari-2026-11-20.csv` | Önceki konu aramalarının (sahte belge, KDV iadesi, vergi ziyaı) 1.641 kararlık sonuç listesi |
| `ibk/` | **İçtihatları Birleştirme Kurulu kararları** (1965–2024, 98 karar; 52'si vergiyle ilgili; 1 kararın tam metni eksik). Kaynak: Danıştay *İBK Kararları Hakkında Karar Bülteni* (09.10.2025 güncellemesi). Her karar PDF + metin; taranmış olanlar OCR'lı (`ocr: true`). Dizin: `ibk/README.md` |
| `vddk-aykirilik/` | **VDDK aykırılığın giderilmesi kararları** (2020–2023, 16 karar): bölge idare mahkemesi kararları arasındaki çelişkiyi gideren, bağlayıcı Kurul kararları; README'de her kararın hükmü |
| `vddk-bultenleri/` | **VDDK gündem karar bültenleri** (49 bülten, 2019–2026) ve bültenlerde bağlantısı verilen **644 Kurul kararının** tam metni (`vddk-bultenleri/kararlar/`; 2019–2020 kararları dahil). Kaynak: danistay.gov.tr → Yayınlar → Kararlar Bülteni |
| `../../araclar/danistay/` | Tarama betikleri: `sayim.js` (daire × yıl sayımı), `dizin_tara.js` (künye dizini), `metin_cek.js` (tam metin), `depoya_yaz.py` (depoya yazma), `guncelle.py` (haftalık güncelleme), `ibk_bulten_cek.py` (İBK ve VDDK bültenleri) |

## Kapsam (28.12.2026 itibarıyla, UYAP aktarımı dâhil)

| Daire | Dizinde (2023 ve öncesi) | Dizinde (2024–2026) | Dizinde toplam | Tam metni olan |
|---|---|---|---|---|
| Vergi Dava Daireleri Kurulu | 2.525 | 2.068 | 4.593 | 4.593 |
| 3. Daire | 12.013 | 11.759 | 23.772 | 21.138 |
| 4. Daire | 13.312 | 182 | 13.494 | 13.494 |
| 7. Daire | 5.129 | 7.627 | 12.756 | 7.643 |
| 9. Daire | 8.793 | 12.686 | 21.479 | 15.806 |
| **Toplam** | **41.772** | **34.322** | **76.094** | **62.674** |

- **Tam metin kuralı:** Bu beş daire ve kurulun, UYAP aramasında "Vergi Usul Kanunu" veya KDV Kanunu geçen tüm yıllardaki 57.800 kararının tamamının metni alındı. Sitedeki ve depodaki sayılar daire bazında karşılaştırıldı.
- **2023 ve öncesi dizinleri** o yılların tüm kararlarını değil, yalnızca bu kapsamdaki kararları içerir. Dizinde bulunmayan eski bir karar "yok" sayılmaz; resmî siteden aranır.
- **Kişisel veri:** Kaynakta açık kalmış ad ve numaralar "…" ile değiştirilir ve dosyanın `maskeleme` alanında belirtilir. Denetim kural tabanlıdır.
- **Tarih:** Kaynak künyesindeki tarih metinle çelişiyorsa düzeltilir ya da teyit edilemediği yazılır (`tarih_notu`).

Aşağıdaki tablo ve notlar, UYAP aktarımından önceki durumu gösterir.

## Kapsam (21.12.2026 itibarıyla)

| Daire | Dizindeki karar (2024 / 2025 / 2026) | Tam metin | Tam metin kuralı |
|---|---|---|---|
| Vergi Dava Daireleri Kurulu | 1.012 / 933 / 123 | 2.068 kayıt | Tamamı |
| 3. Daire | 7.709 / 3.905 / 97 | 6.632 | Konu bazında + konu dışı aktarım sürüyor |
| 7. Daire | 4.929 / 2.606 / 32 | 1.627 | Konu bazında + konu dışı aktarım sürüyor |
| 9. Daire | 7.939 / 4.697 / 20 | 4.583 | Konu bazında + konu dışı aktarım sürüyor |
| **Toplam** | **34.002** | **14.910 kayıt** | |

**Konu dışı kararlar (01.12.2026'dan itibaren):** 3., 7. ve 9. Dairenin dizindeki konu dışı kararlarının tam metni de aşamalı olarak alınmaktadır (`depoya_yaz.py --tum`); bu dosyalarda `konular: []` olabilir. Kalan kararlar dizin CSV'lerinde `tam_metin` sütunu boş olanlardır.

**Konu bazında tam metin (3., 7. ve 9. Daire):** Karar Arama'da aşağıdaki kelimelerden biri geçen 2024–2026 kararlarının tamamı alındı.
Her konu × daire × yıl için alınan karar sayısı, Karar Arama'nın verdiği toplamla birebir eşleşti (11.240 tekil kayıt).

| Konu | Karar Arama'da aranan kelimeler |
|---|---|
| Sahte belge | "sahte belge", "sahte fatura" |
| KDV iadesi | "KDV iadesi", "katma değer vergisi iadesi", "iade talebi" + katma değer vergisi, "mahsuben iade", "özel esaslar" |
| Vergi ziyaı | "vergi ziyaı cezası" |
| Tebligat | tebligat |

Karar dosyalarında ve dizinde `konular` alanı bulunur. Konu, arama sonucuna ve karar metninde bu kelimelerin geçmesine göre işaretlenir (VDDK kararları da metinden işaretlendi).

| Konu | VDDK | 3. Daire | 7. Daire | 9. Daire |
|---|---|---|---|---|
| Sahte belge | 444 | 3.573 | 269 | 3.050 |
| Vergi ziyaı | 587 | 3.116 | 520 | 2.079 |
| KDV iadesi | 267 | 574 | 233 | 484 |
| Tebligat | 183 | 694 | 711 | 651 |

Notlar:
- Karar Arama'da bazı kararlar iki ayrı belge numarasıyla kayıtlı (yeniden yüklenmiş kayıtlar). Eski belge numarasının metni "döküman sistemde bulunamadı" hatası veriyor; aynı kararın yeni belge numarasındaki metni alındı (VDDK'da 13, 3. ve 9. Dairede 15 kayıt). Dizinde iki belge numarası da durur, tam metin dosyası tektir.
- Konu dışında kalan 3., 7. ve 9. Daire kararlarının yalnızca künyesi ve resmî bağlantısı dizindedir.
- 2026 kararları sisteme gecikmeli yükleniyor; haftalık güncellemeyle eklenir.
- İdari dava daireleri (2., 4. [19.07.2023 sonrası], 5., 6., 8., 10., 12., 13. Daire ve İDDK) bu kapsamda değil; 2024–2026 için toplam ~120.000 karar.

## Haftalık güncelleme

`python3 araclar/danistay/guncelle.py .` (depo kökünden; önce `araclar/danistay` içinde `npm install` ve `npx playwright install chromium`).
İçinde bulunulan ve önceki yıl için VDDK, 3., 7. ve 9. Dairenin karar sayısını dizinle karşılaştırır; artan daire-yılın künyelerini yeniden tarar, yeni kararların metnini çeker ve yazar: VDDK'da tamamı, 3., 7. ve 9. Dairede yalnızca metninde konu kelimelerinden biri geçenler.

## Karar dosyası şablonu

Her `.md` dosyasının başında şu alanlar bulunur: `daire`, `esas_no`, `karar_no`,
`karar_tarihi`, `belge_no`, `konu_grubu`, `sonuc`, `lehine` (Mükellef / İdare / Kısmen / Usul),
`oy`, `kesinlik`, `kaynak` (resmî bağlantı), `alinma_tarihi`, `dogrulama`.
Ardından kısa özet ve karar metni gelir.

## Kurallar

1. **Karar metni değiştirilmez.** Özet ve yorum ayrı başlık altındadır ve resmî metin değildir.
2. **Künye programla doğrulanır.** E/K numarası ve karar tarihi karar metninde aranır;
   bulunamazsa `dogrulama` alanına `DOĞRULANMADI` yazılır.
3. **Gerekçenin sahibi yazılır.** VDDK "Dairenin gerekçesiyle" diyorsa özet, gerekçenin
   hangi Daireye ait olduğunu belirtir.
4. **Oy ve kesinlik gösterilir** (oybirliği/oyçokluğu; kesin / karar düzeltme yolu açık).
5. Kararlar anonimleştirilmiş hâliyle saklanır; müşteri verisi bu klasöre girmez.

## Bilinen kısıtlar (Karar Arama)

- Her arama en fazla 100 sonuç döndürür; sayfalama yoktur. Varsayılan sıralama esas numarasına göre en yeniden eskiye.
- Tırnaklı kelime öbekleri kök yakalamaz (`"sahte belge düzenle"` 0 sonuç, `"sahte belge düzenleme"` çalışır).
- Detaylı aramadaki "Karar Numarası – Yıl" alanı otomasyonla güvenilir dolmuyor.
- Karar sayfası `?aranacakKelimeler=` parametresi olmadan içerik yüklemiyor.
- 2026 kararları sisteme gecikmeli yükleniyor.
- bedesten.adalet.gov.tr'ye doğrudan API isteği güvenlik kontrolüne takılıyor; arama yalnızca sitenin kendi arayüzüyle yapılır.
- 4. Daire, Danıştay Başkanlık Kurulunun 19.07.2023 tarihli ve 2023/32 sayılı kararıyla idari dava dairesine dönüştü; 4. Daire vergi kararları 2023'te biter. Sonrasında vergi uyuşmazlıklarına 3., 7., 9. Daire ve VDDK bakar.

## Hacim (20.11.2026 sayımı, "vergi" kelimesi geçen kararlar, tüm yıllar)

| Daire | Karar sayısı |
|---|---|
| VDDK | 6.537 |
| 3. Daire | 29.979 |
| 4. Daire (19.07.2023'e kadar) | 26.392 |
| 7. Daire | 23.531 |
| 9. Daire | 32.263 |
| Tüm Danıştay (idari daireler dahil) | 199.416 |

## Kayıt geçmişi

- **23.11.2026 – İlk aktarım.** 20–23.11.2026 tarihli önceki çalışmadan (ayrı Claude hesabı):
  44 kararın tam metni ve özeti, 1.641 tekil kararlık dizin, `danistay.js` betiği.
  Önceki çalışmada 44 kararın künyesi karar metinleriyle tek tek doğrulanmış, 13 özette
  düzeltme yapılmıştı. Aktarımda künyeler PDF metniyle yeniden programla karşılaştırıldı: 44/44 eşleşti.
  Aramalar: sahte belge kullanma, sahte belge düzenleme, KDV iadesi, vergi ziyaı cezası; VDDK, 3., 4., 7. ve 9. Daire.

- **23.11.2026 – 2024–2026 taraması.** VDDK, 3., 7. ve 9. Dairenin 2024, 2025 ve 2026 karar yıllarına ait tüm kararlarının künye dizini (33.698 kayıt) ve VDDK kararlarının tamamının tam metni (2.028 tekil karar). Tüm tam metinlerde esas ve karar numarası karar metninde programla bulundu.

- **23.11.2026 – Konu bazında tam metin.** 3., 7. ve 9. Dairenin 2024–2026 kararlarından sahte belge, KDV iadesi, vergi ziyaı ve tebligat konularına girenlerin tam metni (11.240 kayıt); dizine `konular` sütunu eklendi.

- **26.11.2026 – Günlük güncelleme.** 3. Daire 2025: 3.834 → 3.863, 2026: 72 → 97; 9. Daire 2025: 4.620 → 4.638 (dizine 72 künye). Konu kelimesi geçen 25 kararın tam metni eklendi (3. Daire 18, 9. Daire 7); doğrulanmayan künye yok. VDDK ve 7. Daire değişmedi.
- **29.11.2026 – Günlük güncelleme.** VDDK 2026: 98 → 112; 7. Daire 2025: 2.546 → 2.576; 9. Daire 2025: 4.638 → 4.639 (dizine 45 künye). 17 kararın tam metni eklendi (VDDK 14, 7. Daire 2, 9. Daire 1); doğrulanmayan künye yok. 3. Daire değişmedi.
- **01.12.2026 – Günlük güncelleme.** 7. Daire 2025: 2.576 → 2.591 (dizine 15 künye). Konu kelimesi geçen 1 kararın tam metni eklendi (7. Daire, KDV iadesi); doğrulanmayan künye yok. VDDK, 3. ve 9. Daire değişmedi.
- **01.12.2026 – Konu dışı kararlar (1. parti) ve 9. Daire 2026 dizini.** 3., 7. ve 9. Dairenin konu dışı 1.507 kararının tam metni eklendi (esas ve karar numarası her kararda metinde doğrulandı); 9. Daire 2026 dizini (20 karar) oluşturuldu. Kalan ≈19.000 konu dışı karar, Karar Arama sayfası üzerinden yavaş tempoda aşamalı alınacaktır.
- **07.12.2026 – Haftalık güncelleme.** VDDK 2026: 112 → 123; 7. Daire 2025: 2.591 → 2.606; 7. Daire 2026: 12 → 32 (dizine 46 künye). 17 kararın tam metni eklendi (VDDK 11, 7. Daire 6); doğrulanmayan künye yok. 3. Daire 2026'da Karar Arama 98 karar gösteriyor, dizinde 97 (1 künye alınamadı); 9. Daire değişmedi.
- **21.12.2026 – Haftalık güncelleme.** 3. Daire 2025: 3.894 → 3.905 (dizine 11 künye). Konu kelimesi geçen 6 kararın tam metni eklendi (sahte belge 4, vergi ziyaı 3, KDV iadesi 2; bir karar birden çok konuda); doğrulanmayan künye yok. VDDK, 7. ve 9. Daire değişmedi; 3. Daire 2026'da Karar Arama 98 karar gösteriyor, dizinde 97. Kapsam tablosu dizin CSV'lerindeki güncel sayılarla yenilendi.
- **22.12.2026 – UYAP aktarımı.** mevzuat.adalet.gov.tr'den VDDK, 3., 4., 7. ve 9. Dairenin "Vergi Usul Kanunu" veya KDV Kanunu geçen, tüm yıllardaki kararları alındı; depoda bulunmayanlar eklendi, var olan karar dosyaları değiştirilmedi. Betikler: `araclar/adalet/`. Aynı kaynaktan alınan Yargıtay ve hukuk mahkemesi kararları `kararlar/adli-yargi/` altındadır.
- **23.12.2026 – Haftalık güncelleme.** 3. Daire 2025: 3.928 → 3.949; 7. Daire 2025: 2.611 → 2.666; 9. Daire 2025: 4.697 → 4.727 (dizine 106 künye). Konu kelimesi geçen 28 kararın tam metni eklendi (3. Daire 2, 7. Daire 5, 9. Daire 21); doğrulanmayan künye yok. VDDK ve 2026 dizinleri değişmedi; bütün sayılar Karar Arama toplamlarıyla eşleşti.
- **28.12.2026 – Haftalık güncelleme.** 3. Daire 2025: 3.949 → 3.952 (dizine 3 künye). 3 kararın da tam metni eklendi (KDV Kanunu 2, KDV iadesi ve sahte belge 1, vergi ziyaı 1; bir karar birden çok konuda); doğrulanmayan künye yok. VDDK, 7. ve 9. Daire ile 2026 dizinleri değişmedi; bütün sayılar Karar Arama toplamlarıyla eşleşti.

## İlk aktarımdaki özetli kararlar (44)

Lehine dağılımı: Mükellef 18, İdare 18, Kısmen 7, Usul 1.

### Sahte Belge Kullanma (SMİYB) (11 karar)

| Daire | Esas | Karar | Tarih | Sonuç | Lehine | Oy / kesinlik |
|---|---|---|---|---|---|---|
| Vergi Dava Daireleri Kurulu | [2026/5](vddk/2026/E2026-5_K2026-158.md) | 2026/158 | 11.03.2026 | Temyiz reddi – onama | İdare | Oybirliği, Kesin |
| Vergi Dava Daireleri Kurulu | [2024/572](vddk/2026/E2024-572_K2026-89.md) | 2026/89 | 18.02.2026 | Davalı temyizi reddi (karar düzeltme yolu açık) | Usul | Oybirliği, Karar düzeltme yolu açık |
| 3. Daire | [2025/182](3-daire/2026/E2025-182_K2026-18.md) | 2026/18 | 26.01.2026 | Kısmen onama, kısmen bozma | Kısmen | Oyçokluğu, Kesin |
| 4. Daire | [2022/4298](4-daire/2023/E2022-4298_K2023-4242.md) | 2023/4242 | 19.06.2023 | Bozma | İdare | Oyçokluğu, Metinde kesin ibaresi yok |
| 4. Daire | [2022/7460](4-daire/2023/E2022-7460_K2023-3419.md) | 2023/3419 | 08.06.2023 | Onama | Mükellef | Oyçokluğu, Metinde kesin ibaresi yok |
| 9. Daire | [2025/4070](9-daire/2025/E2025-4070_K2025-5032.md) | 2025/5032 | 24.11.2025 | Kısmen bozma, kısmen onama | Kısmen | Oybirliği, Kesin |
| 9. Daire | [2023/6981](9-daire/2025/E2023-6981_K2025-4963.md) | 2025/4963 | 19.11.2025 | Kısmen bozma | Kısmen | Oybirliği, Kesin |
| 4. Daire | [2023/3461](4-daire/2023/E2023-3461_K2023-3756.md) | 2023/3756 | 14.06.2023 | Onama | Kısmen | Oybirliği, Metinde kesin ibaresi yok |
| Vergi Dava Daireleri Kurulu | [2024/128](vddk/2026/E2024-128_K2026-32.md) | 2026/32 | 28.01.2026 | Davalı temyizi reddi – onama | Mükellef | Oyçokluğu, Kesin |
| 4. Daire | [2023/4238](4-daire/2023/E2023-4238_K2023-4840.md) | 2023/4840 | 13.07.2023 | Düzelterek onama | Kısmen | Oybirliği, Metinde kesin ibaresi yok |
| 4. Daire | [2023/3276](4-daire/2023/E2023-3276_K2023-4918.md) | 2023/4918 | 13.07.2023 | Onama | İdare | Oybirliği, Metinde kesin ibaresi yok |

### Sahte Belge Düzenleme / İştirak (14 karar)

| Daire | Esas | Karar | Tarih | Sonuç | Lehine | Oy / kesinlik |
|---|---|---|---|---|---|---|
| Vergi Dava Daireleri Kurulu | [2024/157](vddk/2025/E2024-157_K2025-1058.md) | 2025/1058 | 03.12.2025 | Israr kararı bozuldu | İdare | Oybirliği, Kesin |
| Vergi Dava Daireleri Kurulu | [2024/338](vddk/2026/E2024-338_K2026-4.md) | 2026/4 | 28.01.2026 | Davalı temyizi reddi (karar düzeltme yolu açık) | Mükellef | Oyçokluğu, Karar düzeltme yolu açık |
| Vergi Dava Daireleri Kurulu | [2024/302](vddk/2026/E2024-302_K2026-44.md) | 2026/44 | 28.01.2026 | Davalı temyizi reddi – onama | Mükellef | Oyçokluğu, Kesin |
| Vergi Dava Daireleri Kurulu | [2025/491](vddk/2025/E2025-491_K2025-1162.md) | 2025/1162 | 24.12.2025 | Israr kararı bozuldu | İdare | Oybirliği, Kesin |
| Vergi Dava Daireleri Kurulu | [2024/1135](vddk/2025/E2024-1135_K2025-1154.md) | 2025/1154 | 24.12.2025 | Israr kararı bozuldu | İdare | Oyçokluğu, Kesin |
| 3. Daire | [2025/602](3-daire/2026/E2025-602_K2026-1739.md) | 2026/1739 | 09.04.2026 | Bozma | İdare | Oyçokluğu, Kesin |
| 3. Daire | [2025/2349](3-daire/2026/E2025-2349_K2026-471.md) | 2026/471 | 09.02.2026 | Bozma | İdare | Oybirliği, Kesin |
| 4. Daire | [2023/4014](4-daire/2023/E2023-4014_K2023-4415.md) | 2023/4415 | 21.06.2023 | Bozma | Mükellef | Oybirliği, Metinde kesin ibaresi yok |
| 9. Daire | [2025/2557](9-daire/2025/E2025-2557_K2025-6054.md) | 2025/6054 | 23.12.2025 | Bozma | İdare | Oybirliği, Kesin |
| 9. Daire | [2025/2556](9-daire/2025/E2025-2556_K2025-6058.md) | 2025/6058 | 23.12.2025 | Bozma | İdare | Oybirliği, Kesin |
| Vergi Dava Daireleri Kurulu | [2024/606](vddk/2026/E2024-606_K2026-87.md) | 2026/87 | 18.02.2026 | Davalı temyizi reddi – onama | Mükellef | Oybirliği, Kesin |
| Vergi Dava Daireleri Kurulu | [2024/118](vddk/2026/E2024-118_K2026-26.md) | 2026/26 | 28.01.2026 | Kısmen bozma, kısmen temyiz reddi | Kısmen | Oyçokluğu, Kesin |
| 9. Daire | [2025/2853](9-daire/2025/E2025-2853_K2025-5672.md) | 2025/5672 | 11.12.2025 | Bozma | İdare | Oybirliği, Kesin |
| 9. Daire | [2025/2309](9-daire/2025/E2025-2309_K2025-5671.md) | 2025/5671 | 11.12.2025 | Bozma | İdare | Oybirliği, Kesin |

### KDV (ve ÖTV) İadesi (12 karar)

| Daire | Esas | Karar | Tarih | Sonuç | Lehine | Oy / kesinlik |
|---|---|---|---|---|---|---|
| 3. Daire | [2025/5178](3-daire/2026/E2025-5178_K2026-529.md) | 2026/529 | 10.02.2026 | Bozma | Mükellef | Oyçokluğu, Kesin |
| 7. Daire | [2025/1557](7-daire/2025/E2025-1557_K2025-3790.md) | 2025/3790 | 20.11.2025 | Bozma | Mükellef | Oyçokluğu, Kesin |
| Vergi Dava Daireleri Kurulu | [2025/889](vddk/2026/E2025-889_K2026-137.md) | 2026/137 | 11.03.2026 | Davalı temyizi reddi – onama | Mükellef | Oybirliği, Kesin |
| Vergi Dava Daireleri Kurulu | [2025/888](vddk/2026/E2025-888_K2026-136.md) | 2026/136 | 11.03.2026 | Davalı temyizi reddi – onama | Mükellef | Oybirliği, Kesin |
| Vergi Dava Daireleri Kurulu | [2026/84](vddk/2026/E2026-84_K2026-65.md) | 2026/65 | 18.02.2026 | Davalı temyizi reddi | Mükellef | Oyçokluğu, Kesin |
| Vergi Dava Daireleri Kurulu | [2024/642](vddk/2026/E2024-642_K2026-66.md) | 2026/66 | 18.02.2026 | Davalı temyizi reddi | Mükellef | Oyçokluğu, Kesin |
| 4. Daire | [2020/5090](4-daire/2023/E2020-5090_K2023-4743.md) | 2023/4743 | 06.07.2023 | Bozma | İdare | Oyçokluğu, Metinde kesin ibaresi yok |
| 4. Daire | [2020/1128](4-daire/2023/E2020-1128_K2023-4146.md) | 2023/4146 | 15.06.2023 | Onama | İdare | Oybirliği, Metinde kesin ibaresi yok |
| 4. Daire | [2020/3574](4-daire/2023/E2020-3574_K2023-3499.md) | 2023/3499 | 13.06.2023 | Onama (gerekçe değiştirilerek) | Mükellef | Oybirliği, Metinde kesin ibaresi yok |
| 9. Daire | [2025/4877](9-daire/2025/E2025-4877_K2025-4453.md) | 2025/4453 | 21.10.2025 | Onama (tarafların temyizleri reddi) | Kısmen | Oybirliği, Kesin |
| 3. Daire | [2025/2966](3-daire/2026/E2025-2966_K2026-427.md) | 2026/427 | 05.02.2026 | Bozma | Mükellef | Oybirliği, Kesin |
| 7. Daire | [2023/834](7-daire/2025/E2023-834_K2025-745.md) | 2025/745 | 20.02.2025 | Onama | İdare | Oyçokluğu, Kesin |

### Vergi Ziyaı, Ceza, Tahsilat ve Usul (7 karar)

| Daire | Esas | Karar | Tarih | Sonuç | Lehine | Oy / kesinlik |
|---|---|---|---|---|---|---|
| Vergi Dava Daireleri Kurulu | [2024/144](vddk/2026/E2024-144_K2026-21.md) | 2026/21 | 28.01.2026 | Davalı temyizi reddi – ısrar kararı kesinleşti | Mükellef | Oyçokluğu, Kesin |
| 7. Daire | [2025/1853](7-daire/2025/E2025-1853_K2025-4291.md) | 2025/4291 | 11.12.2025 | Bozma | Mükellef | Oyçokluğu, Kesin |
| 9. Daire | [2023/8232](9-daire/2025/E2023-8232_K2025-4529.md) | 2025/4529 | 30.10.2025 | Bozma | İdare | Oybirliği, Kesin |
| Vergi Dava Daireleri Kurulu | [2024/1081](vddk/2025/E2024-1081_K2025-1106.md) | 2025/1106 | 24.12.2025 | Israr kararı bozuldu | İdare | Oyçokluğu, Kesin |
| 3. Daire | [2025/833](3-daire/2026/E2025-833_K2026-1608.md) | 2026/1608 | 06.04.2026 | Bozma | Mükellef | Oybirliği, Kesin |
| 3. Daire | [2025/5286](3-daire/2026/E2025-5286_K2026-1564.md) | 2026/1564 | 02.04.2026 | Bozma | Mükellef | Oyçokluğu, Kesin |
| 7. Daire | [2023/2596](7-daire/2025/E2023-2596_K2025-4373.md) | 2025/4373 | 18.12.2025 | Bozma (davalı temyizi) | İdare | Oyçokluğu, Kesin |