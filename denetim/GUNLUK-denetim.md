# Günlük tarama denetimi

## 21.12.2026 — 0 kritik, 2 hata, 3 uyarı

- HATA (TEKRARLAYAN, 5. gün; TEYİT EDİLDİ — depo içi; açık): betik_hatasi · `araclar/gib/gib_tara.py` calistir() — `gib/ozelgeler/README.md` sınırı bugün "2021-12-21 tarihinden eski" oldu, sayaç hâlâ 16297; tarihi 2021-12-13…20 olan 11 özelge `bes_yil: gecerli` / "✓ geçerli" görünüyor (yanlış bilgi niteliğinde). Öneri: calistir() yeni_asan dosyalarında `bes_yil:` satırını ASILDI yapıp dizin_yaz()'ı sonra çağırmalı.
- HATA (TEKRARLAYAN, 6. gün; açık): metin_kisa · `cumhurbaskanligi/kararlar/2026/12131-...txt` — 720 bayt, yalnızca kapak; ÖTV tutarları eki yok. Kök neden: `araclar/mevzuat/mevzuat_tara.py` görüntü PDF'i OCR'a almıyor. Öneri: kısa metinli PDF'ler "OCR BEKLİYOR" işaretlenmeli.
- UYARI (yeni): günlük commit 6acf7c1 GitHub'a 07:08:36Z (10:08) push edilmiş — zamanlanmış görev ise 10:41'de tetiklendi (SUCCEEDED, 10:54) ve commit üretmedi; oturumda "unpushed_work" işareti var. Commit'i hangi oturumun yaptığı denetimden görülemiyor (elle/erken çalıştırma olasılığı). Öneri: görev özetinde "değişiklik yok" gerekçesi ve itilmemiş dosyalar (büyük olasılıkla `_durum.json` zaman damgaları) kontrol edilmeli.
- UYARI (TEKRARLAYAN, 8. gün): denetim ortamında www.resmigazete.gov.tr 403 (ağ izni); 21.12 Docs kaydı depodaki fihristten (`resmi-gazete/2026/12/20261221.md`) teyit edildi, canlı siteyle karşılaştırılamadı.
- UYARI (TEKRARLAYAN, 8. gün): görev oturum kaydı okunamadı (list_trigger_runs aracı yok); dolaylı kontrol: durum/son-tarama.json rg 20.12→21.12, gib/mevzuat 18.12→21.12 (Pazartesi, iş günü — doğru; pencere 4 gün); RG dizinine yalnız 21.12 (6 satır); mevzuat `_durum.json` yeni 0, hata yok; tam tarama izi yok.
- DOĞRU: Docs 21/12 kaydı tek, sayı 33467, Seviye A, Seviye B/C kalan gün yok; "YMM işini etkileyen düzenleme yok" — 2 üniversite yönetmeliği (Ağrı İbrahim Çeçen Üni. lisansüstü, KTÜ Medikal Cihaz merkezi) + ilan bölümü + DİBS = 6 fihrist satırı; vergi/SGK/gümrük maddesi yok, İlgisiz sınıflaması doğru. Görev talimatı değişmedi (14.12), araclar'da betik değişikliği yok → komutlar argparse ile uyumlu. KAYSİS: commit'te "0 yeni"; ayrı KAYSİS görevi 11:07'de SUCCEEDED, yeni PR/commit yok.
- BİLGİ: denetle.py: 0/0/0, 1 bilgi (resmigazete.gov.tr 403). GUNLUK-mevzuat.md'ye bugün bölüm eklenmedi (doğru; mevzuat.gov.tr/KAYSİS 0 yeni). Günlük Word raporu depoya yazılmadığı için içeriği denetlenemedi.

## 20.12.2026 — 0 kritik, 2 hata, 2 uyarı

- HATA (TEKRARLAYAN, 4. gün; açık): betik_hatasi · `araclar/gib/gib_tara.py` calistir() — `gib/ozelgeler/README.md` sınırı "2021-12-18 tarihinden eski", sayaç hâlâ 16297; 13–17.12.2021 tarihli 11 özelge `bes_yil: gecerli` görünüyor. Bugün GİB taranmadı (Pazar), araclar'da değişiklik yok. Öneri: calistir() yeni_asan dosyalarında `bes_yil:` satırını ASILDI yapıp dizin_yaz()'ı sonra çağırmalı.
- HATA (TEKRARLAYAN, 5. gün; açık): metin_kisa · `cumhurbaskanligi/kararlar/2026/12131-...txt` — 720 bayt, yalnızca kapak; ÖTV tutarları eki yok. Kök neden: `araclar/mevzuat/mevzuat_tara.py` görüntü PDF'i OCR'a almıyor. Öneri: kısa metinli PDF'ler "OCR BEKLİYOR" işaretlenmeli.
- UYARI (TEKRARLAYAN, 7. gün): denetim ortamında www.resmigazete.gov.tr 403 (ağ izni); 20.12 Docs özeti depodaki resmî metinden (`resmi-gazete/2026/12/20261220.md`) teyit edildi, canlı siteyle karşılaştırılamadı.
- UYARI (TEKRARLAYAN, 7. gün): görev oturum kaydı okunamadı (list_trigger_runs aracı yok); dolaylı kontrol: durum/son-tarama.json rg 19.12→20.12, gib/mevzuat 18.12'de kaldı (Pazar, iş günü değil — doğru); RG dizinine yalnız 20.12 (6 satır) eklendi; tam tarama izi yok.
- DOĞRU: görev 10:41'de tetiklendi, SUCCEEDED (10:44); commit 0f9efd0 10:43, push başarılı. Docs 20/12 kaydı tek, sayı 33466, Seviye A, Seviye B/C kalan gün yok; 0 Yüksek + 1 Orta (Hafif Çelik Binalar yönetmeliği: md. 5 "1/1/2027"→"1/1/2028", md. 2 (ek) 1/1/2028'de yürürlükte — resmî metinle aynı, bağlantı -1 doğru) + 5 İlgisiz (KSÜ lisansüstü yönetmeliği, 3 ilan bölümü, DİBS değerleri) = 6 fihrist satırı. Vergi/SGK/gümrük maddesi yok. Görev talimatı komutları argparse ile uyumlu (araclar'da değişiklik yok).
- BİLGİ: denetle.py: 0/0/0, 1 bilgi (resmigazete.gov.tr 403). GUNLUK-mevzuat.md'ye bugün bölüm eklenmedi (doğru). Günlük Word raporu depoya yazılmadığı için içeriği denetlenemedi.

## 19.12.2026 — 0 kritik, 2 hata, 2 uyarı

- HATA (TEKRARLAYAN, 3. gün; TEYİT EDİLDİ — depo içi; açık): betik_hatasi · `araclar/gib/gib_tara.py` calistir() — README sınırı "2021-12-18 tarihinden eski", sayaç 16297; tarihi 2021-12-13…17 olan 11 özelge (ör. 32154, 33558, 27256) hâlâ `bes_yil: gecerli` / "✓ geçerli" (yanlış bilgi niteliğinde). Bugün GİB taranmadı (Cumartesi), durum değişmedi. Öneri: calistir() yeni_asan dosyalarında `bes_yil:` satırını ASILDI yapıp dizin_yaz()'ı sonra çağırmalı.
- HATA (TEKRARLAYAN, 4. gün; açık): metin_kisa · `cumhurbaskanligi/kararlar/2026/12131-...txt` — 720 bayt, yalnızca kapak; ÖTV tutarları eki yok. Kök neden: `araclar/mevzuat/mevzuat_tara.py` görüntü PDF'i OCR'a almıyor. Öneri: kısa metinli PDF'ler "OCR BEKLİYOR" işaretlenmeli.
- UYARI (TEKRARLAYAN, 6. gün): denetim ortamında www.resmigazete.gov.tr 403 (ağ izni); 19.12 Docs özetleri depodaki resmî metinden (`resmi-gazete/2026/12/20261219.md`) teyit edildi, canlı siteyle karşılaştırılamadı.
- UYARI (TEKRARLAYAN, 6. gün): görev oturum kaydı okunamadı (list_trigger_runs aracı yok); dolaylı kontrol: durum/son-tarama.json rg 18.12→19.12, gib/mevzuat 18.12'de kaldı (Cumartesi, iş günü değil — doğru); RG dizinine yalnız 19.12 (11 satır) eklendi; tam tarama izi yok.
- DOĞRU: görev 10:41'de tetiklendi, SUCCEEDED (10:48); commit dc2ccf4 10:47, push başarılı. Docs 19/12 kaydı tek, sayı 33465, Seviye A, Seviye B/C kalan gün yok; 0 Yüksek + 3 Orta satırı (Yapı Müteahhitleri, Resmî İlan ve Reklam, EPDK yönetmelik + kurul kararları) + 3 İlgisiz + 4 ilan satırı = 11 fihrist satırı. Yapı Müteahhitleri (bilanço/gelir tablosu/ciro, ücretler; md. 20: 1/1/2027) ve Resmî İlan (5953, banka aracılığıyla ödeme, SGK bildirimi/vergi tahakkuku; yayım, 1/1/2027, 1/7/2027) depodaki resmî metinle aynı; bağlantılar (-2, -5, -4, -7.pdf) doğru. Vergi/SGK/gümrük maddesi İlgisiz sayılmamış. Görev talimatı komutları argparse ile uyumlu (araclar'da değişiklik yok).
- BİLGİ: denetle.py: 0/0/0, 1 bilgi (resmigazete.gov.tr 403). GUNLUK-mevzuat.md'ye bugün bölüm eklenmedi (doğru; mevzuat.gov.tr/KAYSİS taranmadı). Günlük Word raporu depoya yazılmadığı için içeriği denetlenemedi.

## 18.12.2026 — 0 kritik, 2 hata, 2 uyarı

- HATA (TEKRARLAYAN, 2. gün; TEYİT EDİLDİ — depo içi): betik_hatasi · `araclar/gib/gib_tara.py` calistir() — README sınırı "2021-12-18 tarihinden eski" diye ilerledi ama sayaç hâlâ 16297; tarihi 2021-12-13…17 olan 11 özelge (bugün dolan 30239 dahil; ör. 32154, 33558, 27256) dosyada `bes_yil: gecerli`, dizinde "✓ geçerli" görünüyor (yanlış bilgi niteliğinde). Öneri: calistir() yeni_asan dosyalarında `bes_yil:` satırını ASILDI yapıp dizin_yaz()'ı sonra çağırmalı.
- HATA (TEKRARLAYAN, 3. gün; açık): metin_kisa · `cumhurbaskanligi/kararlar/2026/12131-...txt` — 720 bayt, yalnızca kapak; ÖTV tutarları eki yok. Kök neden: `araclar/mevzuat/mevzuat_tara.py` görüntü PDF'i OCR'a almıyor. Öneri: kısa metinli PDF'ler "OCR BEKLİYOR" işaretlenmeli.
- UYARI (TEKRARLAYAN, 5. gün): denetim ortamında www.resmigazete.gov.tr 403 (ağ izni); Yargıtay 9. HD kararlarının (OCR) esas/karar no ve tarihleri resmî PDF görüntüsünden teyit edilemedi — depodaki OCR metni ve Docs aynı (E.2026/10178 K.2026/8036 24.09.2026; E.2026/13517 K.2026/9212 08.10.2026).
- UYARI (TEKRARLAYAN, 5. gün): görev oturum kaydı okunamadı (list_trigger_runs aracı yok); dolaylı kontrol: durum/son-tarama.json rg/gib/mevzuat 17.12→18.12 (1 gün); RG dizinine yalnız 18.12 (17 satır); `araclar/mevzuat/_durum.json` hata yok; tam tarama izi yok.
- DOĞRU: görev 10:41'de tetiklendi, SUCCEEDED (10:50); commit e91de98 10:49, push başarılı. Docs 18/12 kaydı tek, sayı 33464, Seviye A, Seviye B/C kalan gün yok; 6 Yüksek başlık (5 madde) + 4 Orta + 7 İlgisiz = 17 fihrist satırı. GVGT 336 (7587/5, GVK 113, %10, en fazla üç yıl, iki yıl çıkış yasağı, VUK 353/1-2 iki kez ceza, yayımında yürürlük), Defterdarlık Yönetmeliği (29261 s. RG 8/2/2015 yönetmeliği md. 37 ile kaldırıldı), TCMB 2026/14 (otuz bin/yüz seksen bin → kırk bin/iki yüz bin; BDDK 17/12/2026-11619; 1/12–31/12/2026 referans; md. 1 1/1/2027, diğerleri yayımında), 2026/15-16, geri kazanım payı %27,83 (1/1/2027) depodaki resmî metinle aynı; Yüksek başlıklar fihristte, bağlantılar doğru (-7, -1, -8, -9, -10, -13). Görev talimatı komutları argparse ile uyumlu (araclar'da betik değişikliği yok).
- BİLGİ: denetle.py: 0/0/0, 1 bilgi (resmigazete.gov.tr 403). GİB: 1 tebliğ (GVGT 336), 1 özelgenin (2021-12-17) 5 yılı doldu. mevzuat.gov.tr 0 yeni; GUNLUK-mevzuat.md'ye bugün bölüm eklenmedi (doğru). SGK KAYSİS commit'te "0 yeni"; ayrıntı görev oturumunda. Günlük Word raporu depoya yazılmadığı için içeriği denetlenemedi.

## 17.12.2026 — 0 kritik, 2 hata, 2 uyarı

- HATA (yeni; TEYİT EDİLDİ — depo içi): betik_hatasi · `araclar/gib/gib_tara.py` calistir() — 5 yılı yeni dolan özelgeleri yalnızca `gib/GUNLUK.md`'ye yazıyor, dosyalardaki `bes_yil: gecerli` alanını ASILDI yapmıyor; `dizin_yaz()` bu alanı okuduğu için `gib/ozelgeler/README.md` sayacı 16297'de kaldı ve 10 özelge (tarih 13–16.12.2021; ör. 32154, 33558, 27256) sınır 2021-12-17 olduğu halde "✓ geçerli" görünüyor (yanlış bilgi niteliğinde). Öneri: calistir() yeni_asan dosyalarında `bes_yil:` satırını ASILDI'ya çevirip sonra dizin_yaz() çağırmalı.
- HATA (TEKRARLAYAN, 2. gün; açık): metin_kisa · `cumhurbaskanligi/kararlar/2026/12131-...txt` — yalnızca kapak; karar eki (ÖTV tutarları) yok. Kök neden: `araclar/mevzuat/mevzuat_tara.py` görüntü PDF'i OCR'a almıyor. Öneri: kısa metinli PDF'ler "OCR BEKLİYOR" işaretlenmeli.
- UYARI (TEKRARLAYAN, 4. gün): denetim ortamında www.resmigazete.gov.tr ve www.mevzuat.gov.tr 403 (ağ izni); TCMB reeskont %36,75 / avans %37,75 resmî PDF görüntüsünden teyit edilemedi — depodaki OCR metni ve Docs aynı.
- UYARI (TEKRARLAYAN, 4. gün): görev oturum kaydı okunamadı (list_trigger_runs aracı yok); dolaylı kontrol: durum/son-tarama.json rg/gib/mevzuat 16.12→17.12 (1 gün); RG dizinine yalnız 17.12 (18 satır); `araclar/mevzuat/_durum.json` hata 0; tam tarama izi yok.
- DOĞRU: görev 10:41'de tetiklendi, SUCCEEDED (10:51); commit f9c3f67 10:50, push başarılı. Docs 17/12 kaydı tek, sayı 33463, Seviye A, Seviye B/C kalan gün yok; 2 Yüksek + 5 Orta + 11 İlgisiz = 18 fihrist satırı. TCMB oranları, önceki oranlar (%38,75/%39,75, RG 20.12.2025 s. 33113), yürürlük (yayımı tarihi); AYM E.2024/150 K.2026/65 iptal/ret hükümleri (35/B, 35/C, 99/3-4, 99/A-3, 101/3; 99/B, 110/A, 110/B ret; 9 ay), E.2026/22 (İmar 18/14 ibare iptal, 9 ay), E.2026/115 (KTK 104/1 ret), 2024/59944 (KDV tevkifatı, ihlal yok), 2020/23815 (icap nöbet, ihlal) depodaki resmî metinle aynı; Yüksek başlıklar fihristte, bağlantılar doğru (-4, -5). Görev talimatı komutları argparse ile uyumlu (araclar'da yalnız yeni envanter.py eklendi).
- BİLGİ: denetle.py: 0/0/0, 1 bilgi (resmigazete.gov.tr 403). GİB: 3 özelgenin (2021-12-16) 5 yılı doldu. SGK KAYSİS commit'te "0 yeni"; ayrıntı görev oturumunda. Günlük Word raporu depoya yazılmadığı için içeriği denetlenemedi.

## 16.12.2026 — 0 kritik, 1 hata, 2 uyarı

- HATA (yeni; TEYİT EDİLDİ — depo içi karşılaştırma): metin_kisa · `cumhurbaskanligi/kararlar/2026/12131-bazi-mallara-uygulanan-ozel-tuketim-vergisi-tutarlarinin-yeniden-belir.txt` (89ec00c) — 191 karakter; yalnızca kapak (Karar Sayısı, tarih, imza) var, karar eki (MADDE 1–4: motorin 16,0166, 95 oktan 16,2777, 98 oktan 16,9937 TL/Litre; 11606 ve 11822 s. kararların kaldırılması) yok. Aynı belgenin RG PDF'i `resmi-gazete/2026/12/20261216.md`'de OCR ile tam. Kök neden: betik hatası — `araclar/mevzuat/mevzuat_tara.py` PDF metin katmanını OCR'sız alıyor, ek kısmı görüntü. Öneri: mevzuat_tara.py kısa/çöp metinli PDF'leri "OCR BEKLİYOR" işaretleyip OCR'a almalı (rg_cek.py'deki 281b48e düzeltmesi gibi).
- UYARI (TEKRARLAYAN, 3. gün): denetim ortamında www.resmigazete.gov.tr ve www.mevzuat.gov.tr 403 (ağ izni); 12131 s. CBK ÖTV tutarları (OCR) resmî PDF görüntüsünden teyit edilemedi — Docs ve depodaki OCR metni birbiriyle aynı; Docs kaydı "PDF görüntüsünden teyit edildi" diyor.
- UYARI (TEKRARLAYAN, 3. gün): görev oturum kaydı okunamadı (list_trigger_runs aracı yok); --gun/--eksik dolaylı kontrol: durum/son-tarama.json rg/gib/mevzuat 15.12→16.12 (1 gün); RG dizinine yalnız 16.12 (17 satır) eklendi; tam tarama izi yok.
- DOĞRU: görev 10:41'de tetiklendi, SUCCEEDED (10:54); commit 89ec00c 10:53. Docs 16/12 kaydı tek, sayı 33462, Seviye A; 7 Yüksek + 2 Orta + 6 İlgisiz = 17 fihrist satırı. ÖTV tutarları ve yürürlük, VUK 600 (1/1/2027), VUK 601 (azami 10 gün, yayımında yürürlük), 6563/6585 (%27,83; VUK 599; 1/1/2027), TCMB 2026/13 (geçici 16–17, 31/12/2026→28/1/2028), 4749 yönetmeliği (6/3), SEDDK ertelemeleri (1/1/2027→1/1/2028), 2521 Ek Madde 4 depodaki resmî metinle aynı; Yüksek başlıklar fihristte, bağlantılar doğru (-1, -5, -6, -7, -8, -13, -11). GUNLUK-mevzuat.md 16.12 başlığı ADI satırıyla aynı. Görev talimatı komutları argparse ile uyumlu (araclar'da betik değişikliği yok).
- BİLGİ: mevzuat.gov.tr listesinde artık görünmeyen 4 kayıt (VUK GT 334, 430, 537; Transfer Fiyatlandırması GT) — silinmedi, mülga olabilir; 403 nedeniyle doğrulanamadı. GİB: 2 özelgenin (2021-12-15) 5 yılı doldu. SGK KAYSİS commit'te "0 yeni"; ayrıntı görev oturumunda. Günlük Word raporu depoya yazılmadığı için içeriği denetlenemedi.

## 15.12.2026 — 0 kritik, 1 hata, 2 uyarı

- HATA (TEKRARLAYAN, 10. gün; TEYİT EDİLDİ — dosyadan): betik_hatasi · `araclar/mevzuat/_durum.json` hata 4 (e34f9f0, 10:58) — 11 yeni kayıt yazıldı ama 4 kayıt hatalı; görev "mevzuat" tarihini doğru biçimde 09.12'de bıraktı. Aynı gün ayrı oturumda `--gun 7 --kuru` 0 yeni / 0 hata verdi ve tarih elle 15.12'ye getirildi (5e80053, 16:11). Hata ayrıntısı görev oturumunda; kök neden büyük olasılıkla mevzuat.gov.tr erişimi (dün 403). Öneri: betik hata listesini `_durum.json`'a künyeyle yazmalı ki denetim görebilsin.
- UYARI (TEKRARLAYAN, 2. gün): görev oturum kaydı okunamadı (list_trigger_runs aracı yok); --gun/--eksik dolaylı kontrol: pencere RG 14→15.12 (1 gün), GİB 14→15.12, mevzuat.gov.tr 09→15.12 (7 gün); tam tarama izi yok.
- UYARI (TEKRARLAYAN, 2. gün): denetim ortamında resmigazete.gov.tr ve mevzuat.gov.tr 403; Docs 15/12 Danıştay 4. D. E:2026/1500 K:2026/3933 (OCR) resmî PDF'ten teyit edilemedi (depodaki OCR metniyle aynı).
- DOĞRU: Docs 15/12 kaydı tek, sayı 33461, Seviye A; 5957 s. Kanun tebliği (%27,83; 1.422.886,56 TL; 1/1/2027), Gümrük Seri No 220 (102 md. 3/2 tablo, yayımı tarihinde yürürlük), Milli Emlak 427 (1+3 yıl, toplam 4 yıl) resmî metinle aynı; Yüksek başlıklar fihristte, bağlantılar doğru (-7, -8, -6). GUNLUK-mevzuat.md 15.12 başlıkları ADI satırlarıyla aynı. Görev talimatı komutları argparse ile uyumlu.
- BİLGİ: SGK KAYSİS commit'te "0 yeni"; ayrı oturumda tarayıcıdan 1039/1039 karşılaştırıldı, eksik yok. Günlük Word raporu depoya yazılmadığı için içeriği denetlenemedi.
- KAPANDI: `rg_cek.py` çöp metin katmanı hatası düzeltildi (281b48e; 10–15.12 arası 29 bölüm OCR'landı, 12107 s. CBK dahil). OCR geçmiş arşiv tamamlandı (da7d435: 647 belge, bekleyen 0).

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
