# TÜRMOB tarama araçları

`diger-kaynaklar/turmob/` klasörünü üreten betiklerdir.

| Dosya | İşlev |
|---|---|
| `site_gez.js` | Sitede açık bir tarayıcı sekmesinde çalışır; sayfaları ve dosyaları toplar |
| `b14.py`, `b14raw.py` | Sekmeden parça parça alınan veriyi çözer (`ARAC_SONUC`: parçaların klasörü) |
| `jbd.c`, `ocr2.py` | Sayfa görüntülerini açar ve Tesseract ile metne çevirir |
| `iz.py` | Belgelerden alınan örnek parçaları depodaki metinlerde arar |
| `derle.py`, `derle2.py`, `derle3.py`, `derle4.py` | Bu sırayla çalıştırılır; metinleri, dizinleri ve README dosyasını yazar |

`TURMOB_VERI` ham verinin klasörüdür (varsayılan `/tmp/tm`). Ham veri depoya konmaz.
