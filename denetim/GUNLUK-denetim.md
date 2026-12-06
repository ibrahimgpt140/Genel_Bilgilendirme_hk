# Günlük tarama denetimi

## 06.12.2026 — 2 kritik, 5 hata, 0 uyarı

- HATA (TEKRARLAYAN, 2. gün): gorev_calismadi — "Mevzuat günlük tarama" 05.12 ve 06.12'de tetiklenmedi (enabled false, suspension_reason: device_absent; last_run 04.12.2026 10:41); depoda görev commit'i yok. Kök neden: görev bilgisayara bağlı.
- HATA (TEKRARLAYAN, 2. gün): rg_gun_eksik · `resmi-gazete/2026/12/20261205.md` — RG 05.12.2026/33451 depoda ve Docs'ta hâlâ yok (12088 s. Çukurova TGB kararı, İşkolu tespit kararları, Yargıtay 9. HD kararı).
- HATA: rg_gun_eksik · `resmi-gazete/2026/12/20261206.md` — RG 06.12.2026/33452 depoda ve Docs'ta yok (Yüksek başlık yok; yalnızca kayıt eksik).
- HATA (TEKRARLAYAN, 5. gün): betik_hatasi · `araclar/mevzuat/_durum.json` — aynı 4 kayıt (7578 s. Kanun; 2012–2014 SMMM/YMM tebliğleri) "metin kısaldı" kuralıyla reddediliyor.
- HATA (görev talimatı, TEKRARLAYAN 3. gün): B3b `uluslararasi_cek.py <depo>` — betik argüman almıyor; etkisi yok.
- KRİTİK (yanlış bilgi, düzeltilmedi, 3. gün): Docs 4/12 — "%10 ceza indirimi uygulanamaz"; GK 234/3, 235/6'da ceza yüzde on oranında uygulanır.
- KRİTİK (yanlış bilgi, düzeltilmedi, 3. gün): Docs 2/12 — AYM E.2025/164 K.2026/105 "oyçokluğuyla iptal"; iptal oybirliğiyle, erteleme oyçokluğuyla.

## 05.12.2026 — 2 kritik, 4 hata, 0 uyarı

- HATA: gorev_calismadi — "Mevzuat günlük tarama" bugün tetiklenmedi (suspension_reason: device_absent; last_run 04.12.2026 10:41); depoda bugün commit yok. Kök neden: görev bilgisayara bağlı, bilgisayar kapalıydı.
- HATA: rg_gun_eksik · `resmi-gazete/2026/12/20261205.md` — RG 05.12.2026/33451 yayımlandı; depoda ve Docs'ta kaydı yok (12088 s. Çukurova TGB kararı, İşkolu tespit kararları, Yargıtay 9. HD kararı kaydedilmedi).
- HATA (TEKRARLAYAN, 4. gün): betik_hatasi · `araclar/mevzuat/_durum.json` — aynı 4 kayıt (7578 s. Kanun; 2012, 2013, 2014 SMMM/YMM tebliğleri) "metin kısaldı" kuralıyla reddediliyor (--kuru ile teyit).
- HATA (görev talimatı, TEKRARLAYAN 2. gün): B3b `uluslararasi_cek.py <depo>` — betik argüman almıyor; etkisi yok.
- KRİTİK (yanlış bilgi, düzeltilmedi, 2. gün): Docs 4/12 — "%10 ceza indirimi uygulanamaz"; GK 234/3, 235/6'da ceza yüzde on oranında uygulanır.
- KRİTİK (yanlış bilgi, düzeltilmedi, 2. gün): Docs 2/12 — AYM E.2025/164 K.2026/105 "oyçokluğuyla iptal"; iptal oybirliğiyle, erteleme oyçokluğuyla.

## 04.12.2026 — 2 kritik, 2 hata, 1 uyarı

- KRİTİK (yanlış bilgi): Docs 4/12 kaydı ve Gümrük sekmesi — "%10 ceza indirimi uygulanamaz" yazılmış; GK 234/3 ve 235/6'ya göre kendiliğinden bildirimde cezalar yüzde on oranında uygulanır (indirim %90). Kod: yanlis_bilgi · Docs RG takibi 4/12/2026.
- KRİTİK (yanlış bilgi): Docs 2/12 kaydı — AYM E.2025/164 K.2026/105 "oyçokluğuyla iptal" yazılmış; iptal oybirliğiyle, dokuz ay erteleme oyçokluğuyla. Kod: yanlis_bilgi · Docs RG takibi 2/12/2026.
- HATA (TEKRARLAYAN, 3. gün): betik_hatasi · `araclar/mevzuat/_durum.json` — aynı 4 kayıt (7578 s. Kanun; 2012, 2013, 2014 yılı SMMM/YMM tebliğleri) "metin yarıdan fazla kısaldı" kuralıyla reddediliyor; elle karşılaştırma gerekir.
- HATA (görev talimatı): B3b'de `uluslararasi_cek.py <depo>` — betik argüman almıyor; etkisi yok.
- UYARI: `araclar/gib/uluslararasi_cek.py` yarıda kesilince dosyaları kesik bırakıyor (atomik yazma yok).
