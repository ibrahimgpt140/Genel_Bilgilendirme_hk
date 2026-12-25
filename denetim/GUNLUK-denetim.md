# Günlük tarama denetimi

## 25.12.2026 — 0 kritik, 4 hata, 4 uyarı

🔴 **DİKKAT: resmigazete.gov.tr, mevzuat.gov.tr ve gib.gov.tr bu görevin ortamında kapalı; canlı doğrulama yapılamadı. Çözüm: denetim görevinin ayarında, günlük taramanın kullandığı 'Default' ortamını seçin.**

🔴 **DİKKAT: günlük tarama oturumunun kaydı okunamadı. Neden: bu ortamda list_events aracı yok.**

- Resmî Gazete: DOĞRULANAMADI (ağ izni). 12 kanun: DOĞRULANAMADI (ağ izni). İki erişim yoklaması da 403 verdi; `mukerrer_kontrol.py`, `tamlik_kontrol.py --kuru` ve `metin_yenile.py temel` bu nedenle çalıştırılmadı. `denetle.py` kapalı sitelerde beklememesi için `--cevrimici 0` ile tamamlandı; betik kritik veya hata bulmadı.
- HATA (yeni; TEYİT EDİLDİ — depo içi; canlı site açılamadı): eski ek · `tebligler/tum/2021/ekler/36216-ek-1-ek.txt` — bugünkü RG'de Enerji Kimlik Belgesi Uzmanları Tebliğinin Ek-1, Ek-2 ve Ek-3'ü değişti, Ek-4 eklendi (değişiklik tebliği md. 9). Tebliğ metni yenilendi; ek dosyası 22.12.2026 tarihli eski hâlinde kaldı ve Ek-4 yok. Kök neden: `araclar/mevzuat/metin_yenile.py` yalnızca ana metni yeniler, ekleri yenilemez. Öneri: metni yenilenen belge için ekler de yeniden indirilmeli (`araclar/mevzuat/ek_tara.py --no <numara>`; mevcut dosya yeniden indirilmediğinden önce eski ek kaldırılmalı).
- HATA (TEKRARLAYAN, 2. gün; TEYİT EDİLDİ — depo içi; canlı site açılamadı): eksik ek · `tebligler/tum/2026/47437-...txt`, `47429-...txt`, `47432-...txt` — metinler "Eki/Ekleri için tıklayınız" ile bitiyor, ekleri depoda yok. Kök neden: `ek_tara.py` günlük görev talimatında yer almıyor. Öneri: B4'ten sonra `python3 araclar/mevzuat/ek_tara.py --no <yeni numaralar> --ocr-dk 10` satırı eklenmeli; bu üç belge için bir kez çalıştırılmalı.
- HATA (TEKRARLAYAN, 2. gün; TEYİT EDİLDİ — Docs ve depodaki RG metni): sınıflama · Docs 24/12/2026 kaydı — Danıştay 13. Dairesinin 6183 sayılı Kanunla ilgili kararı (E.2026/4229, K.2026/2907) hâlâ "Orta"; ölçüte göre "Yüksek" olmalı. İçeriği doğrudur. Kök neden: talimat A3 yalnızca "düzenleme"yi Yüksek sayıyor. Öneri: A3'e "12 kanunun uygulanmasına ilişkin RG'de yayımlanan yargı kararları da Yüksek'tir" cümlesi eklenmeli.
- HATA (TEKRARLAYAN, 3. gün; günlük görevden değil; TEYİT EDİLDİ — depo içi, 3 örnek açıldı): kodlama · `resmi-gazete/` (ör. `2002/01/20020105.md`, `2004/10/20041021.md`, `2011/01/20110111.md`) — ekler ham ikili veri olarak duruyor. Bugünkü sayımda 50'den fazla NUL karakteri içeren 295 dosya var; 23.12'deki 215 sayısı başka ölçütle bulunduğundan artış anlamına gelmez. Kök neden: `araclar/rg/rg_cek.py` yalnız PDF ve görseli ayırıyor. Öneri: ekler `araclar/donustur/office_md.py` ile çevrilmeli.
- UYARI (TEKRARLAYAN, 12. gün): üç resmî site denetim ortamında 403; bugün eklenen duyuruların başlık ve tarihi kaynak sayfayla karşılaştırılamadı.
- UYARI (TEKRARLAYAN, 12. gün): oturum kaydı okunamadı; özet satırları, `--gun` / `--eksik` değerleri, betiklerin tamamının çalışıp çalışmadığı ve Word raporunun gönderimi DOĞRULANAMADI. Commit'lerde GİB, mevzuat.gov.tr, duyuru, RG, metin yenileme ve kılavuz izleri var.
- UYARI (TEKRARLAYAN, 4. gün): günlük görev talimatı B4, betiğin "gec_eklenen" ve "gec_hata" alanlarını anmıyor. Önerilen satır: 'Son satır JSON'u: "yeni", "yeni_cb_kararlari", "hata", "gec_eklenen", "gec_hata", "listede_yok", "metinsiz", "gun_disi_atlanan"; gec_hata doluysa özete yaz.' Betik komutlarının tamamı depodaki seçeneklerle uyumlu.
- UYARI (yeni): "SGK KAYSİS Tarama" 11:15'te tetiklendi, oturumun turu 11:16'da bitti; bugünkü kontrolün tamamlandığını gösteren kayıt yok (oturumdaki son durum notu 24.12.2026 tarihli). Tamamlanıp tamamlanmadığı DOĞRULANAMADI.
- YANLIŞ ALARM (3): mesaj_tutarsiz — cc7ecf7be'de sayılan 4 GİB dosyasının 2'si duyuru, 2'si 5 yılı dolan özelge işareti; bf60f65f6'da sayılan 1 dosya duyuru, RG dosyası ise aynı gün önceki commit'te eklenmiş.
- DÜZELDİ: `durum/eksikler.json`'daki 7 sayfa listeden çıkarıldı, liste boş; sayfaların gerçekten okunup okunmadığı oturum kaydı olmadığından görülemedi. Yataklı Tedavi Kurumları İşletme Yönetmeliğinin (3.85319) metni yenilendi.
- DOĞRU: günlük tarama iki kez commit üretti: cc7ecf7be (09:56) ve bf60f65f6 (11:18). Zamanlanmış çalışma 10:59'da başladı, 11:18'de bitti; ikisi de main'de. "rg", "gib" ve "mevzuat" 25.12.2026; "kaysis" 09.12.2026. RG'de değişen 6 metinden 5'i yenilendi, Gümrüksüz Satış Mağazaları Yönetmeliği (7.23831) bekleyen listesinde. Tehlikeli maddeler sigortası tarifesine ileri yürürlük notu, Motorlu Kara Taşıtları Yönetmeliğine mevzuat.gov.tr'nin işlemediği tarih (geçici md. 3: 1/7/2027) notu yazılmış.
- DOĞRU: Docs 25/12 kaydı tek, sayı 33471, Seviye A; 26 fihrist satırının tamamı karşılanmış, 17 RG bağlantısı depodaki fihristle aynı. Oran, tutar ve tarihler depodaki metinlerle örtüşüyor; uyuşmayan bilgi bulunmadı. Önceki tutarlar (1.101, 186.000 ve 313 TL) 2025 metinlerinden görüldü. Gümrük sekmesine iki satır işlenmiş. Asgari ücret kararı ve 12153 sayılı Karar yalnızca OCR metninden okundu, PDF görüntüsünden teyit DOĞRULANAMADI; asgari ücret ve destek tutarları kararda yazıyla da aynı geçiyor. GUNLUK-mevzuat.md'deki 14 başlık ADI satırlarıyla aynı.
- DİĞER COMMIT'LER: bugün başka oturum commit'i yok.
- BİLGİ: Word raporunun içeriği depoda olmadığından denetlenmedi. Patron PDF'i 5 maddeyle hazırlandı.

## 24.12.2026 — 0 kritik, 3 hata, 11 uyarı

🔴 **DİKKAT: resmigazete.gov.tr, mevzuat.gov.tr ve gib.gov.tr bu görevin ortamında kapalı; canlı doğrulama yapılamadı. Çözüm: denetim görevinin ayarında, günlük taramanın kullandığı 'Default' ortamını seçin.**

🔴 **DİKKAT: günlük tarama oturumunun kaydı okunamadı. Neden: bu ortamda list_events aracı yok.**

- Resmî Gazete: DOĞRULANAMADI (ağ izni). 12 kanun: DOĞRULANAMADI (ağ izni). İki erişim yoklaması da 403 verdi; `mukerrer_kontrol.py`, `tamlik_kontrol.py --kuru` ve `metin_yenile.py temel` bu nedenle çalıştırılmadı. `denetle.py --cevrimici 40` kapalı siteleri beklerken durduruldu, `--cevrimici 0` ile tamamlandı.
- HATA (yeni; TEYİT EDİLDİ — depo içi; canlı site açılamadı): eksik ek · `tebligler/tum/2026/47437-...txt` — Sayaç Tamir ve Ayar Ücret Tarifesinin (MSÜGGM 2026/1) ücret tablosu depoda yok; metin "Eki için tıklayınız" ile bitiyor, 2025 tarifesinin eki ise `tebligler/tum/2025/ekler/42780-ek-1-ek.txt` olarak var. 23.12.2026'da giren 47429 ve 47432'nin ekleri de yok. Kök neden: ekleri indiren `araclar/mevzuat/ek_tara.py` günlük görev talimatında yer almıyor. Öneri: B4'ten sonra `python3 araclar/mevzuat/ek_tara.py --no <yeni numaralar> --ocr-dk 10` satırı eklenmeli; 47429, 47432 ve 47437 için bir kez çalıştırılmalı.
- HATA (yeni; TEYİT EDİLDİ — Docs ve depodaki RG metni): sınıflama · Docs 24/12/2026 kaydı — Danıştay 13. Dairesinin 6183 sayılı Kanuna göre haczedilen paraya ilişkin kararı (E.2026/4229, K.2026/2907) "Orta" yazılmış; denetim ölçütüne göre takip edilen kanunla ilgili madde "Yüksek" olmalı. İçeriği doğrudur. Kök neden: talimat A3 yalnızca "düzenleme"yi Yüksek sayıyor, bu tür yargı kararını açıkça belirtmiyor. Öneri: A3'e "12 kanunun uygulanmasına ilişkin RG'de yayımlanan yargı kararları da Yüksek'tir" cümlesi eklenmeli.
- HATA (TEKRARLAYAN, 2. gün; günlük görevden değil; TEYİT EDİLDİ — depo içi, 3 örnek açıldı): kodlama · `resmi-gazete/` (dün sayılan 215 dosya; ör. `2002/01/20020105.md`, `2004/10/20041021.md`, `2011/01/20110111.md`) — Excel, Word ve RAR ekleri ham ikili veri olarak duruyor. Kök neden: `araclar/rg/rg_cek.py` madde_metni() yalnız PDF ve görseli ayırıyor. Öneri: ekler `araclar/donustur/office_md.py` ile çevrilmeli.
- UYARI (7; yeni): `durum/eksikler.json`'da 24.12.2026 tarihli 7 sayfa bekliyor: ebelge.gib.gov.tr (6: ana adres, anasayfa, earsivhakkinda, earsivmevzuat, ebiletmevzuat, efaturabasvuru) ve edefter.gov.tr (1: uyumluluk başvurusu). Neden: bağlantı sıfırlandı. 12 sayfanın 5'i KAYSİS görevinde bilgisayardan tamamlandı.
- UYARI (TEKRARLAYAN, 11. gün): üç resmî site denetim ortamında 403; bugün eklenen 4 duyurunun başlık ve tarihi kaynak sayfayla karşılaştırılamadı.
- UYARI (TEKRARLAYAN, 11. gün): oturum kaydı okunamadı; özet satırları, `--gun` / `--eksik` değerleri, betiklerin tamamının çalışıp çalışmadığı ve Word raporunun gönderimi DOĞRULANAMADI. Commit'te GİB, mevzuat.gov.tr, duyuru, RG, metin yenileme ve kılavuz izleri var; tam tarama izi yok.
- UYARI (TEKRARLAYAN, 3. gün): günlük görev talimatı B4, betiğin "gec_eklenen" ve "gec_hata" alanlarını anmıyor. Önerilen satır: 'Son satır JSON'u: "yeni", "yeni_cb_kararlari", "hata", "gec_eklenen", "gec_hata", "listede_yok", "metinsiz", "gun_disi_atlanan"; gec_hata doluysa özete yaz.' Betik komutlarının tamamı depodaki seçeneklerle uyumlu.
- UYARI (yeni): günlük tarama 14:47'de elle yeniden başlatıldı ve 14:48'de iptal edildi (CANCELLED); commit üretmedi. Sabahki tamamlanan çalışma esas alındı.
- YANLIŞ ALARM (1): mesaj_tutarsiz — 149d313b5'te sayılan 8 GİB dosyasının 2'si karar, 2'si 5 yılı dolan özelge işareti, 4'ü duyuru ve ekidir.
- DÜZELDİ: "SGK KAYSİS Tarama" bugün 11:15'te tetiklendi; 1038 kayıt karşılaştırıldı, yeni kayıt yok (PR 20).
- DOĞRU: günlük tarama 10:59'da başladı, commit 149d313b5 11:15'te main'e girdi. Üç durum tarihi 24.12.2026; "kaysis" 09.12.2026, günlükteki en yeni KAYSİS bölümüyle aynı. RG'de değişen 8 yönetmelikten 7'sinin metni yenilendi, Yataklı Tedavi Kurumları İşletme Yönetmeliği (3.85319) bekleyen listesinde; 718 sayılı Karara 12144 değişikliği NOT ile işlendi.
- DOĞRU: Docs 24/12 kaydı tek, sayı 33470, Seviye A; RG bağlantıları depodaki fihristle aynı. Rakam ve tarihler depodaki metinlerle örtüşüyor, uyuşmayan bilgi bulunmadı. %1,5 GİB bilgi notundan, 1.880 ve 2.000 TL mevzuat.gov.tr PDF metninden de görüldü. 12139, 12141 ve 12142 sayılı kararlardaki rakamlar ile Danıştay kararının tarih ve sayıları yalnızca OCR metninden bakıldı; PDF görüntüsünden teyit DOĞRULANAMADI. GUNLUK-mevzuat.md'deki 7 başlık ADI satırlarıyla aynı.
- DİĞER COMMIT'LER: abf38e303 (435 No.lu VUK Tebliği ve 33 GİB kaydının metni), c91d151f0 (Anayasa metin karşılaştırmasına eklendi), a61edcb8a (UBL-TR Kod Listeleri V1.44). İçerikleri ayrıca denetlenmedi.
- BİLGİ: Word raporunun içeriği depoda olmadığından denetlenmedi. Patron PDF'i 5 maddeyle hazırlandı.

## 23.12.2026 — 0 kritik, 1 hata, 4 uyarı

🔴 **DİKKAT: resmigazete.gov.tr, mevzuat.gov.tr ve gib.gov.tr bu görevin ortamında kapalı; canlı doğrulama yapılamadı. Çözüm: denetim görevinin ayarında, günlük taramanın kullandığı 'Default' ortamını seçin.**

🔴 **DİKKAT: günlük tarama oturumunun kaydı okunamadı. Neden: bu ortamda list_events aracı yok.**

- KAPSAM: bu bölüm 16:37'deki denetimdir; aynı günün önceki denetiminin yerine geçer. Yanlış alarm: 10. Hata günlük görevden değil, 2000–2017 RG arşivinden kaynaklanıyor.
- Resmî Gazete: DOĞRULANAMADI (ağ izni). 12 kanun: DOĞRULANAMADI (ağ izni). `mukerrer_kontrol.py`, `tamlik_kontrol.py --kuru` ve `metin_yenile.py temel` siteler kapalı olduğu için çalıştırılmadı; iki erişim yoklaması da 403 verdi.
- HATA (yeni; 215 dosya; günlük görevden değil; TEYİT EDİLDİ — depo içi, bugün 3 örnek yeniden açıldı; canlı RG açılamadı): kodlama · `resmi-gazete/` (ör. `2002/01/20020105.md`, `2004/10/20041021.md`, `2011/01/20110111.md`) — ek olarak yayımlanmış Excel, Word ve RAR dosyaları metne çevrilmeden ham ikili veri olarak yazılmış. Kök neden: `araclar/rg/rg_cek.py` madde_metni() yalnız PDF ve görseli ayırıyor. Öneri: bu uzantılar `araclar/donustur/office_md.py` ile çevrilmeli (RAR önce açılmalı), sonra 215 dosya yenilenmeli.
- UYARI (TEKRARLAYAN, 10. gün): üç resmî site denetim ortamında 403 (ağ izni); çevrimiçi karşılaştırılan dosya 0. Bugün eklenen 3 duyurunun başlık ve tarihi de kaynak sayfayla karşılaştırılamadı.
- UYARI (TEKRARLAYAN, 10. gün): oturum kaydı okunamadı; özet satırları, `--gun` / `--eksik` değerleri, betiklerin tamamının çalışıp çalışmadığı ve Word raporunun gönderimi DOĞRULANAMADI. Dolaylı kontrol: commit'te GİB, mevzuat.gov.tr, duyuru ve metin yenileme izleri var; tam tarama izi yok. `mukerrer_kontrol`, `metin_yenile temel`, `tamlik_kontrol`, `kilavuz_kontrol` ve `office_md` için depoda bugünkü çalışmaya ait ayrı bir iz görülmedi (yeni bulgu yoksa iz bırakmayabilirler).
- UYARI (TEKRARLAYAN, 2. gün): günlük görev talimatı B4, betiğin "gec_eklenen" ve "gec_hata" alanlarını anmıyor. Önerilen satır: 'Son satır JSON'u: "yeni", "yeni_cb_kararlari", "hata", "gec_eklenen", "gec_hata", "listede_yok", "metinsiz", "gun_disi_atlanan"; gec_hata doluysa özete yaz.' Diğer betik komutları seçenek tanımlarıyla uyumlu.
- UYARI (yeni): "SGK KAYSİS Tarama" 15:16'da yeniden tetiklendi, son turu yaklaşık yarım dakika sürdü (15:16:47–15:17:15). Tarayıcı taramasının yapılıp yapılmadığı kayıttan görülemedi; bugün KAYSİS commit'i yok. Yeni kayıt yoksa mesaj ve commit olmaması normaldir.
- YANLIŞ ALARM (10): dosya_yok (8) — 47428 ve 47430–47436'nın `yonetmelikler/tum/kurum/2026/` kopyaları 87603f60c ile bilerek silindi, metinler `tebligler/tum/2026/` altında. mesaj_tutarsiz (2) — 3c3ca49a8'de ikinci GİB dosyası duyurudur; 62039e50f'de yalnızca 5 yıl işareti değişmiş.
- DÜZELDİ: Lisanslı Yediemin Depoları Ücret Tarifesi (47429) depoya girdi; 15:16 çalışmasının sonucu artık main'de; denetim talimatı 12 kanun düzenine göre güncellendi.
- DOĞRU: günlük tarama 15:16'da tetiklendi, 15:26'da SUCCEEDED; commit 3c3ca49a8 (15:26) main'de. Durum dosyasında üç tarih 23.12.2026; `eksikler.json` ve `bekleyen-metinler.json` boş. "kaysis" alanı yok; varsayılan 09.12.2026, günlükteki en yeni KAYSİS bölümüyle aynı.
- DOĞRU: 9 tebliğin metni (47428–47436) depodaki RG metniyle kelime kelime karşılaştırıldı; künye, site başlığı ve RG'de görsel olan tablolar dışında fark yok. Çevre cezaları tablosunda (a), (b), (c) bentlerinden bakılan 9 tutar, 2026 tutarları ve %27,83 ile yeniden hesaplandı, tutuyor. MEB Özel Eğitim Kurumları Yönetmeliği (16154) yenilenmiş, 1/4/2027'de yürürlüğe girecek hükümler NOT ile belirtilmiş.
- DOĞRU: Docs 23/12 kaydı tek, sayı 33469, Seviye A; önceki denetimden sonra yeni kayıt yok, 7/11–23/12 arasında eksik gün yok. Rakamlar ve bağlantılar depodaki RG metniyle aynı; EPDK 15128 (%50) yalnızca OCR metninden bakıldı. GUNLUK-mevzuat.md'deki başlıklar ADI satırlarıyla aynı.
- DİĞER COMMIT'LER: yargı taraması elle 15:18'de çalıştı (Danıştay 106 yeni; içerik denetlenmedi); PR 12, 16, 17 ve 19 birleştirildi; 8 mükerrer kopya silindi.
- BİLGİ: Word raporunun içeriği depoda olmadığından denetlenmedi. Patron PDF'i 5 maddeyle hazırlandı ve gönderildi; EPDK kararları PDF görüntüsünden teyit edilemediği için alınmadı.

## 22.12.2026 — 3 kritik, 17 hata, 12 uyarı

- KRİTİK (yeni; TEYİT EDİLDİ — depo + Docs; canlı RG açılamadı): ocr_oran · `cumhurbaskanligi/kararlar/2026/12107-...txt` satır 47/49/51 (bugünkü günlük commit) ve `resmi-gazete/2026/12/20261210.md` satır 3229/3231/3233 — GVK 94/2 ve KVK 30/7 stopaj oranları "200", "900", "9630" yazılmış; doğrusu %0, %0, %30 (Docs 10/12/2026 kaydı, PDF görüntüsünden okunmuş; kaynak https://www.resmigazete.gov.tr/eskiler/2026/12/20261210-3.pdf). Kök neden: Tesseract "%" işaretini "9"/"2" okuyor, betikte denetimi yok. Öneri: iki dosyada üç oran düzeltilmeli; `araclar/mevzuat/mevzuat_tara.py` ve `araclar/rg/rg_cek.py` OCR çıktısında "%" bozulması şüphesini işaretlemeli.
- KRİTİK (yeni; günlük görevden değil, tam arşiv commit'i 24c3581; TEYİT EDİLDİ — depodaki RG arşivi): rg_sayi_yanlis · `kanunlar/mulga/133-...txt` — "09.03.2023 / 32128" ↔ RG arşivinde 10.03.2023 / 32128 (`resmi-gazete/2023/03/20230310.md`; 20230310-2.pdf). Yanlış olan tarih, sayı doğru. Kök neden: büyük olasılıkla mevzuat.gov.tr künyesi. Öneri: tarih 10.03.2023 yapılmalı.
- KRİTİK (yeni; tam arşiv commit'i 24c3581; TEYİT EDİLDİ — depodaki RG arşivi): rg_sayi_yanlis · `yonetmelikler/tum/kurum/2023/40235-...txt` — sayı "322231" ↔ 32231 (`resmi-gazete/2023/06/20230624.md`). Kök neden: büyük olasılıkla mevzuat.gov.tr künyesinde yazım hatası. Öneri: 32231 yapılmalı.
- HATA (yeni; 16 dosya; tam arşiv commit'i; resmî siteden DOĞRULANAMADI — ağ izni): metin_kisa · `tebligler/tum/` 2004 (13), 2010/14244, 2014/20083, 2016/22698 — açılıp bakılan üç dosyada (6020, 8874, 20083) yalnızca künye ya da "TIKLAYINIZ" var, tebliğ metni yok. Öneri: metin RG arşivinden/ekten alınmalı ya da dosyaya "METİN YOK" notu konmalı.
- HATA (yeni; tam arşiv taraması, günlük görev değil; ayrıntısı okunamadı): betik_hatasi · `araclar/mevzuat/_durum.json` — 08:25Z "haftalik" kipinde 19 kayıtta hata. Öneri: hatalı 19 kayıt o oturumun JSON çıktısından alınıp yeniden denenmeli.
- YANLIŞ ALARM (7): baslik_eksik — `kdv-genel-uygulama-28983`, `vuk-gt-509`, `gumruk-yonetmeligi` tam-metin.txt ile KVK md. 32 .md dosyası kendi biçiminde (KVK klasöründeki 77 maddenin hiçbirinde `baslik` alanı yok, `madde` alanı var). Kök neden: `araclar/denetim/denetle.py` kuralı. YANLIŞ ALARM (1): rg_baslik_yok 12107 — sitedeki ad RG fihristindeki addan farklı.
- UYARI (yeni): "%" bozulması başka OCR'lı kararlarda da var: `11257-...txt` satır 31 "en az 9620" (GVK 22/89), `11508-...txt` satır 88 ve 92 "ilave gümrük vergisi 960", `11485-...txt` satır 383 "963,15 / 963,5". Doğru değerler PDF'ten teyit edilmedi; tam liste değildir.
- UYARI (yeni): SGK KAYSİS günlük görevde taranamadı (commit iletisi: "KAYSİS taranamadı"; nedeni okunamadı). Ayrı KAYSİS görevi 11:07'de tetiklendi, SUCCEEDED; sonucuna dair commit yok.
- UYARI (yeni): günlük taramada mevzuat `_durum.json` "hata": 1 iken `mevzuat` tarihi 22.12'ye ilerletilmiş. Yeni betik geç eklenen kayıtların indirme hatasını "gec_hata"ya ayırdığı için kurala uygun olabilir; hangi kayıt olduğu okunamadı.
- UYARI (yeni): görev talimatı PR 10 ile değişen betiğin gerisinde — B4 "yalnızca pencere içindeki yeni kayıtları ekler" diyor, betik artık geç eklenenleri de alıyor. Önerilen satır: 'Son satır JSON'u: "yeni", "yeni_cb_kararlari", "hata", "gec_eklenen", "gec_hata", "listede_yok", "metinsiz", "gun_disi_atlanan"; gec_hata doluysa özete yaz.' Komut seçenekleri argparse ile uyumlu.
- UYARI (TEKRARLAYAN, 9. gün): denetim ortamında resmigazete.gov.tr 403 (ağ izni); mevzuat.gov.tr ve gib.gov.tr de 403. Çevrimiçi karşılaştırma (40 dosya) sonuçsuz kaldı, yarıda durduruldu; denetle.py `--cevrimici 0` ile çalıştırıldı.
- UYARI (TEKRARLAYAN, 9. gün): görev oturum kaydı okunamadı (list_trigger_runs aracı yok); `--gun` / `--eksik` değerleri doğrudan görülemedi. Dolaylı kontrol: üç alan 21.12→22.12 (beklenen GUN 2), RG dizinine yalnız 22.12 (7 satır), mevzuat 4 yeni; tam tarama izi yok.
- UYARI (yeni; 6 dosya; tam arşiv commit'i): html_artigi — `tebligler/tum/2005/7991`, `yonetmelikler/tum/kurum/` 1966/4666, 1967/4642, 1982/5572, 1999/6438, 2001/8080.
- KAPANDI: gib_tara.py 5 yıl işareti (sınırdan eski `bes_yil: gecerli` özelge kalmadı, sayaç 16308) ve 12131 sayılı ÖTV Kararının eksik eki (metin RG PDF'inden OCR'landı).
- DOĞRU: görev 10:41'de tetiklendi, SUCCEEDED (10:49); commit 969b737 10:49, push başarılı. Docs 22/12 kaydı tek, sayı 33468, Seviye A; 0 Yüksek + 1 Orta (Beşeri Tıbbi Ürünler: md. 5, 11, geçici 6, beş ülke ortalaması, yayımında yürürlük) + 2 İlgisiz + ilan satırları = 7 fihrist satırı; depodaki RG metniyle aynı, bağlantı -3 doğru. Vergi/SGK/gümrük maddesi atlanmamış. GUNLUK-mevzuat.md'deki 4 başlık ADI satırlarıyla aynı; Gümrük GT 219 tutarları RG arşivi ve Docs ile aynı.
- BİLGİ: 11822 ve 10768 sayılı Kararlar sitedeki listeden, dolayısıyla README dizininden düşmüş; dosyaları duruyor. 11822'yi 12131, 10768'i 12118 yürürlükten kaldırdı; dosyalara not düşülmesi yararlı olur. Günlük Word raporu depoya yazılmadığı için içeriği denetlenemedi.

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
