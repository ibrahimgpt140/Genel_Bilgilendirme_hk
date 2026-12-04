# Günlük tarama denetimi

## 04.12.2026 — 2 kritik, 2 hata, 1 uyarı

- KRİTİK (yanlış bilgi): Docs 4/12 kaydı ve Gümrük sekmesi — "%10 ceza indirimi uygulanamaz" yazılmış; GK 234/3 ve 235/6'ya göre kendiliğinden bildirimde cezalar yüzde on oranında uygulanır (indirim %90). Kod: yanlis_bilgi · Docs RG takibi 4/12/2026.
- KRİTİK (yanlış bilgi): Docs 2/12 kaydı — AYM E.2025/164 K.2026/105 "oyçokluğuyla iptal" yazılmış; iptal oybirliğiyle, dokuz ay erteleme oyçokluğuyla. Kod: yanlis_bilgi · Docs RG takibi 2/12/2026.
- HATA (TEKRARLAYAN, 3. gün): betik_hatasi · `araclar/mevzuat/_durum.json` — aynı 4 kayıt (7578 s. Kanun; 2012, 2013, 2014 yılı SMMM/YMM tebliğleri) "metin yarıdan fazla kısaldı" kuralıyla reddediliyor; elle karşılaştırma gerekir.
- HATA (görev talimatı): B3b'de `uluslararasi_cek.py <depo>` — betik argüman almıyor; etkisi yok.
- UYARI: `araclar/gib/uluslararasi_cek.py` yarıda kesilince dosyaları kesik bırakıyor (atomik yazma yok).
