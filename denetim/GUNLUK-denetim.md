# Günlük tarama denetimi

## 14.12.2026 — 0 kritik, 2 hata, 3 uyarı

- HATA (TEKRARLAYAN, 9. gün; bu kez neden farklı): betik_hatasi · `araclar/mevzuat/_durum.json` hata 12 — mevzuat.gov.tr görev ortamında HTTP 403; "mevzuat" tarihi 09.12'de kaldı. Öneri: ortamın izinli alan adlarına www.mevzuat.gov.tr eklenmeli.
- HATA (yeni, betik): `araclar/rg/rg_cek.py` madde_metni() — çöp metin katmanlı PDF bölümleri "OCR BEKLİYOR" işaretlenmiyor, --ocr bunlara girmiyor; 10–14.12'de 14 bölüm metinsiz (12107 s. CBK dahil). Öneri: eşik harf sayısıyla uygulanmalı.
- UYARI: SGK KAYSİS taranmadı (bilgisayara bağlantı yok).
- UYARI: denetim ortamında resmigazete.gov.tr / mevzuat.gov.tr / cdn.gib.gov.tr 403; 12107 (Bahamalar/Curaçao %0/%30) ve 12129 (%63) resmî PDF'ten teyit edilemedi.
- UYARI: görev oturum kaydı okunamadı; --gun/--eksik dolaylı kontrol (RG 10–14.12, GİB 2 kayıt; tam tarama izi yok).
- DOĞRU: Docs 10–14.12 kayıtları tek, sayılar 33456–33460 doğru, Seviye A; TTK, Gümrük, 7599, Rekabet, Danıştay KYB rakamları depo metniyle aynı; görev talimatı komutları argparse ile uyumlu.
- KAPANDI: B3b `uluslararasi_cek.py` talimat hatası (talimattan çıkarıldı); OCR arşiv commit'i var (653 belge, bekleyen 635); "metin kısaldı" reddi bugün görülmedi (mevzuat.gov.tr taranamadı).

## 09.12.2026 — 0 kritik, 3 hata, 5 uyarı

- HATA (TEKRARLAYAN, 8. gün): betik_hatasi · `araclar/mevzuat/_durum.json` hata 6 — --kuru ile aynı 5 "metin kısaldı" reddi (7578 s. Kanun, 2012–2014 SMMM/YMM tebliğleri, 6796 SAM Yönetmeliği); 6. hata ayrıntısı görev oturumunda.
- HATA (TEKRARLAYAN, 2. gün): OCR geçmiş arşiv commit'i yok (16:55 itibarıyla); `ocr_cevir.py --say` bekleyen 2150, 07.12'den beri aynı.
- HATA (görev talimatı, TEKRARLAYAN 6. gün): B3b `uluslararasi_cek.py <depo>` — betik argüman almıyor; etkisi yok.
- UYARI (TEKRARLAYAN, 2. gün): Docs 8/12 kaydında döviz kurları anılmıyor (sayı ve sonuç doğru).
- UYARI (TEKRARLAYAN, 2. gün): `kaysis_isle.py` Kullanım satırında `--desen`/`--ekle` yok.
- UYARI (TEKRARLAYAN, 2. gün): SAM yönetmeliği `yonetmelikler/ilgili/tesvik-yatirim/` altında.
- UYARI: commit 16:20'de (tetikleme 10:41; 5,5 saat).
- UYARI: --kuru'da 6731 s. CBK (RG 26.01.2023, acele kamulaştırma) "yeni" görünüyor; görev 0 yeni yazdı.
- DOĞRU: Docs 9/12 Danıştay 4. D. E:2026/1385 K:2026/3935 özeti PDF'ten teyit edildi (23/09/2026, oybirliği); 7–9/12 kayıtları tek, sayılar doğru; KAYSİS 3 yeni kayıt başlıkları ADI satırıyla aynı.

## 08.12.2026 — 0 kritik, 3 hata, 3 uyarı

- HATA (TEKRARLAYAN, 7. gün): betik_hatasi · `araclar/mevzuat/_durum.json` — "metin kısaldı" reddi (--kuru ile teyit): 7578 s. Kanun, 2012–2014 SMMM/YMM tebliğleri, 6796 SAM Yönetmeliği (RG 06.12.2026/33452 md. 8 ile yürürlükten kaldırıldı; kısalma mülga gösterimi).
- HATA (yeni): OCR geçmiş arşiv bugün işlenmedi — commit yok; `ocr_cevir.py --say` bekleyen 2150 (dünkü ile aynı). Ayrıntı görev oturumunda.
- HATA (görev talimatı, TEKRARLAYAN 5. gün): B3b `uluslararasi_cek.py <depo>` — betik argüman almıyor; etkisi yok.
- UYARI: Docs 8/12 kaydı 7/12 metninin kopyası; döviz kurları anılmıyor (sayı ve sonuç doğru).
- UYARI: `araclar/sgk/kaysis_isle.py` Kullanım satırında `--desen`/`--ekle` yok.
- UYARI: SAM yönetmelikleri `yonetmelikler/ilgili/tesvik-yatirim/` altında (yanlış sınıf).
- KAPANDI: Docs 5/12 Plastikler Yönetmeliği KRİTİK'i ve "5 Cumhurbaşkanı kararı" sayısı düzeltildi; görev 10:41'de zamanında tetiklendi.

## 07.12.2026 — 1 kritik, 3 hata, 3 uyarı

- KRİTİK (yanlış bilgi): Docs 5/12 Tek Kullanımlık Plastikler Yönetmeliği — "hazır gıda kapları 1/7/2029'dan yasak" yazılmış; md. 5/2-(g),(ğ) yalnızca EPS'den yapılmış gıda/içecek kaplarını yasaklar; işaretleme (md. 8, 1/1/2028) içecek kapları için değil, bardak/mendil/ped/tütün filtresi için.
- HATA (yeni, betik): `araclar/mevzuat/mevzuat_tara.py` haftalik `cb_kontrol` — taranmış PDF'ten çöp metin (denetim karakterleri) çıkınca 4.181 OCR'lı CB kararını "değişen" sayıp üzerine yazmaya çalışıyor; PDF SHA-256 aynı (teyit: 20.5.10020). Görev geri aldı; `_durum.json` degisen 4182 / hata 6 gösteriyor.
- HATA (TEKRARLAYAN, 6. gün): betik_hatasi — "metin kısaldı" reddi: 7578 s. Kanun, 2012–2014 SMMM/YMM tebliğleri + Dışişleri SAM yönetmeliği (RG 06.12.2026).
- HATA (görev talimatı, TEKRARLAYAN 4. gün): B3b `uluslararasi_cek.py <depo>` — betik argüman almıyor; etkisi yok.
- UYARI: Docs 5/12 ilgisiz kırılımı "6 Cumhurbaşkanı kararı" — doğrusu 5.
- UYARI: GUNLUK-mevzuat.md 12089–12091 ve 5651 başlıkları ADI satırıyla birebir değil (elle kısaltılmış).
- UYARI: görev 10:41 yerine 15:15'te tetiklendi.
- KAPANDI: Docs 4/12 "%10 ceza indirimi" ve 2/12 AYM "oyçokluğuyla iptal" düzeltildi; 05.12 ve 06.12 RG günleri depoya ve Docs'a yazıldı.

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
