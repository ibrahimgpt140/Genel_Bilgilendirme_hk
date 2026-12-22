# UYAP Mevzuat ve İçtihat Programı aktarımı

Kaynak: [mevzuat.adalet.gov.tr](https://mevzuat.adalet.gov.tr/) (T.C. Adalet Bakanlığı Bilgi İşlem Genel Müdürlüğü).

| Dosya | Görevi |
|---|---|
| `uyap_ictihat.js` | Karar künyelerini (`kunye`) ve tam metinleri (`metin`) çeker; kaldığı yerden sürer |
| `depoya_yaz_uyap.py` | Alınan metinleri depoya yazar; var olan dosyanın üzerine yazmaz |

## Kapsam

- **Danıştay:** Vergi Dava Daireleri Kurulu, 3., 4., 7. ve 9. Dairenin metninde "Vergi Usul Kanunu" ya da "Katma Değer Vergisi Kanunu" / "3065 sayılı" / "KDV Kanunu" geçen kararları (tüm yıllar). Dosyalar `kararlar/danistay/<daire>/<yıl>/` altındadır.
- **Yargıtay, ilk derece ve istinaf hukuk mahkemeleri, kanun yararına bozma:** `kararlar/adli-yargi/` (kapsamı oradaki README'de).

## Bilinmesi gerekenler

- Sitede vergi mahkemesi ve bölge idare mahkemesi vergi dava dairesi kararları **yayımlanmaz**.
- 2023 ve önceki yılların `kararlar/danistay/dizin/` dosyaları dairenin tüm kararlarını değil, yalnızca bu kapsama giren kararları gösterir.
- `konular` alanındaki "Vergi Usul Kanunu" ve "KDV Kanunu" etiketleri, metinde kanunun adının geçtiğini gösterir; uyuşmazlığın esasının bu kanundan doğduğu anlamına gelmez.
- Aynı künye iki belge numarasıyla kayıtlıysa tam metin tek dosyadır; dizinde iki belge numarası da durur.
- Site aşırı talepte 1 dakika beklenmesini ister; betik buna uyar. Aynı anda ikiden fazla kopya çalıştırılmamalıdır.
- Kararlar kaynakta anonimleştirilmiştir. Depo herkese açık olduğu için ek denetim yapılır (`kisisel_veri.py`): Danıştay kararlarında gözden kaçmış ad ve numaralar "…" ile değiştirilir ve dosyanın `maskeleme` alanında belirtilir; Yargıtay ve hukuk mahkemesi kararlarında kişi adı veya numara bulunursa tam metin alınmaz, yalnızca künye ve resmî bağlantı dizine yazılır. Denetim kural tabanlıdır, kesin sonuç vermez.
