# Adli yargı kararları (vergiyle ilgili)

Kaynak: [UYAP Mevzuat ve İçtihat Programı](https://mevzuat.adalet.gov.tr/) (T.C. Adalet Bakanlığı). Ana vergi içtihadı `kararlar/danistay/` altındadır; bu klasör onu tamamlar.

| Klasör | Kapsam (sitedeki arama) |
|---|---|
| `yargitay/` | Ceza Genel Kurulu, Hukuk Genel Kurulu, 11. ve 19. Ceza Dairelerinin "Vergi Usul Kanunu" geçen kararları; tüm dairelerin "vergi ziyaı" geçen kararları |
| `kanun-yararina-bozma/` | "Vergi Usul Kanunu" geçen kararlar |
| `ilk-derece-hukuk/` | İlk derece hukuk mahkemelerinin "vergi ziyaı" geçen kararları |
| `istinaf-hukuk/` | Bölge adliye mahkemesi hukuk dairelerinin "vergi ziyaı" geçen kararları |
| `dizin/*.csv` | Kapsamdaki tüm kararların künyesi ve resmî bağlantısı |

- `dizin` satırında `tam_metin` boşsa metin henüz alınmamıştır ya da karar yalnızca dosya devrinden ibarettir; karar `kaynak` bağlantısından okunur.
- Kaynakta açık kalmış kişi adı ve kimlik/vergi numaraları "…" ile değiştirilmiştir (`maskeleme` alanı); bu denetim kural tabanlıdır.
- 11. Ceza Dairesinin kararlarının çoğu VUK 359 (kaçakçılık suçu) davalarıdır; metinleri aşamalı olarak alınmaktadır. 2025'te iş bölümü değişikliği nedeniyle başka daireye gönderilen dosyaların kalıp kararlarında esasa girilmediği için yalnızca künye yazılmıştır (`konular`: "Dosya devri (esasa girilmedi)").
- Arama kelimesinin geçmesi, uyuşmazlığın esasının vergi olduğu anlamına gelmez; dayanak göstermeden önce metin okunur.
