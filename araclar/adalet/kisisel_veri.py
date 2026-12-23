"""Karar metninde kaynakta gözden kaçmış kişisel veriyi bulur (depo kuralı: CLAUDE.md, 6. bölüm).
adlar(t): taraf/kişi adı olduğu düşünülen ifadeler. Hâkim, savcı, kaynak gösterilen yazar ve emsal karar künyesindeki başvurucu adları sayılmaz.
maskele(t): kimlik/vergi/sicil numarası, cep telefonu, e-posta ve bulunan adları "…" ile değiştirir; (metin, adet) döner.
Kural tabanlıdır; kesin sonuç vermez.
"""
import re
B, K = 'A-ZÇĞİÖŞÜÂÎ', 'a-zçğıöşüâîû'
AD = rf'(?:[{B}][{K}]+|[{B}]{{2,}})'
ON_AD = """Ahmet Mehmet Mustafa Ali Hüseyin Hasan İbrahim İsmail Osman Yusuf Murat Ömer Ramazan Halil Süleyman Abdullah
Mahmut Recep Salih Fatma Ayşe Emine Hatice Zeynep Elif Meryem Şerife Zehra Sultan Hanife Merve Kadir Kemal
Hakan Yaşar Cemal Bekir Orhan Metin Kenan Selim Yasin Serkan Volkan Erkan Gökhan Burak Emre Onur Uğur Tuncay
Turgut Turan Nuri Necati Nihat Sedat Vedat Selahattin Şaban Şükrü Veli Yakup Yılmaz Zeki Ziya Adem Adnan
Bayram Bülent Celal Cengiz Cihan Çetin Dursun Engin Ercan Erdal Erdoğan Erol Fatih Ferhat Fikret Güven Hamza
Haydar Hikmet İdris İhsan İlhan İlker İrfan İsa Kazım Levent Lütfi Mesut Mevlüt Muammer Muhammed Muharrem Musa
Muzaffer Naci Nazım Nurettin Oğuz Okan Özgür Özkan Rasim Rıza Sabri Sami Sinan Şahin Şenol Şeref Tahir Tamer
Taner Tayfun Tolga Umut Vahap Vahit Yavuz Yunus Yüksel Zafer Gülsüm Hacer Havva Kübra Leyla Melek Meltem Nuray
Özlem Seda Selma Sevgi Sibel Songül Tülay Yasemin Abdurrahman Abdulkadir Abdülkadir Asım Asim Bilal Eyüp Fuat
Harun Kerim Rahmi Remzi Rüstem Seyfettin Timuçin Tuğran Duygu Mehtap Ayhan Aydın Cem Cemil Ekrem Ersin
Ferit Gürkan Hilmi Kamil Melih Necdet Nevzat Oktay Rıfat Sait Serdar Suat Tarık Turhan""".split()
ON = '(?:' + '|'.join(ON_AD) + ')'
ROL = r"(?:[Ss]anık|[Tt]anık|[Mm]ağdure?|[Kk]atılan|[Mm]üşteki|[Mm]üvekkili?|[Dd]avacı|[Dd]avalı|[Şş]üpheli|[Hh]ükümlü|[Mm]üteveffa|[Mm]urisi?|[Oo]rtağı|[Tt]emsilcisi|DAVACI|DAVALI|SANIK)"
KURUM = re.compile(r"Özet|Kanun|Müdür|Mahkeme|Daire|Başkan|Vergi|Sandı|Tutana|YMM|SMMM|İdare|Kurum|Kurul|Bakan|Belediye|Vekil|Savcı|Hazine|Banka|Şirket|Ticaret|Sanayi|Üniversite|Kooperatif|Sosyal|Maliye|Gelir|Gümrük|Türk|Anonim|Limited|Vakf|Vakıf|Dernek|Defterdar|Devlet|Genel|DİLEKÇE|HÜKM|HAKKINDA|TARAFINDAN|MÜDÜR|BAŞKAN|DAİRE|MAHKEME|Filo|Araç|Aracı|İmar|Plan|Liman|Asliye|Ağır|İş |Karar|Dava|Borçlar|Fon|Merkez|Mal|Orman|Müşavir|Ürün|SGK|Bayramı")
R_ROL = re.compile(rf"\b{ROL}\s*:?\s+({AD}(?:\s+{AD}){{1,2}}|{AD}(?=['’][{K}]))")
R_ISIM = re.compile(rf"(?<![.…{K}{B}])({AD}\s+{AD})\s+(?:isimli|adlı)\s+(?:şahıs|kişi|sanık|tanık|mükellef)")
R_ONAD = re.compile(rf"\b({ON}(?:\s+{ON})?\s+(?!Mah|Cad|Sok|Bul|Paşa)[{B}](?:[{K}]+|[{B}]+)(?:\s+[{B}](?:[{K}]+|[{B}]+))?)\b")
R_TEK = re.compile(rf"\b({ON})(?=['’](?:[ıiuü]n|n[ıiuü]n|[ae]|y[ae]|[ıiuü]|y[ıiuü]|d[ae]n|t[ae]n)\b)")
GOREV = re.compile(r"[Hh][âa]kim|HAKİM|HÂKİM|[Ss]avc[ıi]|SAVCI|\bÜye\b|\bÜYE\b|\bBaşkan(?:ı|vekili)?\b|\bBAŞKAN\b|Düşünce|DÜŞÜNCE|Tetkik")
YAZAR = re.compile(r"\bs\.\s*\d|[Kk]itabevi|[Kk]itapevi|Yay[ıi]n|Bas[ıi]m|Bask[ıi]|Prof|Doç|Dr\.|Dergi|Seçkin|Adalet Yay|Şerh|a\.g\.e|age\b|[Öö]ğreti|Hukuku")
EMSAL = re.compile(r"\bB\.\s*(?:No|N)|[Bb]aşvuru\s+(?:No|[Nn]umara)|AYM|AİHM|/Türkiye|Türkiye[’']ye|Caddesi|Cad\.|Sokak|Sokağı|Mahallesi|Bulvarı|Plaza|Sitesi")   # emsal karar künyesi ve adres adı
SAYI = re.compile(r"(?<![\d.,/-])[1-9]\d{9,10}(?![\d.,/]\d|\d)")
TEL = re.compile(r"(?<!\d)0?5\d\d[ -]?\d{3}[ -]?\d{2}[ -]?\d{2}(?!\d)")
EPOSTA = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b")
def adlar(t):
    r, haric = set(), set()
    for R in (R_ROL, R_ISIM, R_ONAD, R_TEK):
        for m in R.finditer(t):
            a = m.group(1); cev = t[max(0, m.start() - 90):m.end() + 90]
            if YAZAR.search(cev) or GOREV.search(cev) or EMSAL.search(cev): haric.add(a)
            elif not KURUM.search(a): r.add(a)
    return {a for a in r if not any(a in h for h in haric)}
def numaralar(t): return SAYI.findall(t) + TEL.findall(t) + EPOSTA.findall(t)
def maskele(t):
    n = 0
    for a in sorted(adlar(t), key=len, reverse=True):
        t, k = re.subn(rf"\b{re.escape(a)}\b", '…', t); n += k
    for R in (EPOSTA, TEL, SAYI): t, k = R.subn('…', t); n += k
    return t, n
