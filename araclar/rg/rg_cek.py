#!/usr/bin/env python3
"""Resmî Gazete'yi (resmigazete.gov.tr) güne göre depoya metin olarak kaydeder.

Her gün için resmi-gazete/YYYY/AA/YYYYAAGG.md dosyası yazılır:
  - künye (tarih, sayı, kaynak adres) ve mükerrer sayılar,
  - fihrist: bölüm / başlık / madde adı / bağlantı (ilanlar dahil tüm başlıklar),
  - seçilen maddelerin tam metni (aşağıdaki "metin alınmayanlar" dışında kalanlar).
resmi-gazete/dizin.csv her maddeyi tek satırda tutar (aramaya ve listelemeye esas).

Metin alınmayanlar: İlân bölümü, atama kararları, üniversite/yükseköğretim yönetmelikleri,
konusu vergi, gümrük, ticaret veya ekonomi ile ilgisi olmayan milletlerarası andlaşmalar.
Bunlar fihristte başlık ve bağlantıyla yer alır.

Kullanım:
  python3 araclar/rg/rg_cek.py --bas 2022-01-01 --bit 2026-12-01 [--is 4] [--yeniden]
  python3 araclar/rg/rg_cek.py --bas 2000-06-27 --bit 2021-12-31 --gun-is 6   # eski yıllar (en eski web sayfası 27.06.2000)
  python3 araclar/rg/rg_cek.py --son 3 --eksik 7 --ocr 20   # günlük görev: son 3 gün, 7 gün içindeki boşluklar, yeni taranmış metinlere OCR
Dizin: 2022 ve sonrası dizin.csv'de, 27.06.2000-31.12.2021 dizin-2000-2021.csv'dedir.
Sonuç özeti son satırda JSON olarak yazılır.
"""
import argparse, concurrent.futures as cf, csv, datetime as dt, html, io, json, os, re, subprocess, sys, tempfile, time
import threading
import urllib.error, urllib.parse, urllib.request

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HEDEF = os.path.join(KOK, "resmi-gazete")
SITE = "https://www.resmigazete.gov.tr/eskiler"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
AYLAR = ["", "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

METIN_YOK_KATEGORI = re.compile(r"ATAMA KARAR|İLÂN|İLAN", re.I)
METIN_YOK_BASLIK = re.compile(r"ÜNİVERSİTESİ|YÜKSEKOKUL|YÜKSEK TEKNOLOJİ ENSTİTÜSÜ|LİSANSÜSTÜ|ÖNLİSANS VE LİSANS", re.I)
ANDLASMA_ILGILI = re.compile(r"VERGİ|GÜMRÜK|TİCARET|YATIRIM|EKONOMİK|MALİ|SOSYAL GÜVENLİK|KAMBİYO|SERBEST BÖLGE|FİNANSMAN|KREDİ|İKRAZ", re.I)


# Site isteklerin yaklaşık altıda birini yanıtsız bırakıyor, yanıt verdiklerini ~1 sn içinde veriyor (22.12.2026 ölçümü):
# ilk denemeler kısa zaman aşımlıdır, son denemeler uzun bekler.
BAGLANTI = threading.BoundedSemaphore(16)  # siteye aynı anda en çok 16 istek


def getir(url, deneme=7):
    if "resmigazete.gov.tr" not in url:  # fihristteki dış bağlantı (ör. kik.gov.tr); ağ izni yoksa beklemeye değmez
        deneme = min(deneme, 2)
    url = urllib.parse.quote(url, safe="%/:=&?~#+!$,;'@()*[]")  # "16122010 Mükerrer" gibi klasör adları
    son = None
    for t in range(deneme):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with BAGLANTI, urllib.request.urlopen(req, timeout=6 if t < 3 else 30) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, b""
            son = e
        except Exception as e:
            son = e
        time.sleep(0.5 + t)
    raise RuntimeError(f"{url}: {son}")


def coz(b):
    for enc in ("utf-8", "windows-1254"):
        try:
            return b.decode(enc)
        except UnicodeDecodeError:
            pass
    return b.decode("windows-1254", "replace")


SATIR_ICI = re.compile(r"(?i)</?(?:span|font|b|i|u|em|strong|sup|sub|a|o:p|st1:\w+|ins|del|small|big)(?:\s[^>]*)?/?>")


def duz(s):
    s = re.sub(r"(?is)<(script|style|xml)\b.*?</\1>", " ", s)
    s = re.sub(r"(?is)<!--.*?-->", " ", s)  # Word'den üretilmiş sayfalardaki koşullu yorumlar ve biçim artıkları
    s = re.sub(r"\s+", " ", s)  # HTML'de kaynak satır sonu boşluktur; satırlar aşağıdaki etiketlerden oluşur
    s = re.sub(r"(?i)<br\s*/?>|</p>|</tr>|</div>|</h\d>", "\n", s)
    s = SATIR_ICI.sub("", s)  # Word kelimeyi ortadan bölebiliyor: <span>K</span><span>urumlar</span>
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s).replace("\xa0", " ")
    satir = [re.sub(r"[ \t]+", " ", x).strip() for x in s.split("\n")]
    out, bos = [], 0
    for x in satir:
        if x:
            out.append(x); bos = 0
        elif not bos:
            out.append(""); bos = 1
    return "\n".join(out).strip()


def tek(s):
    return re.sub(r"\s+", " ", s).strip()


def adres(h, temel):
    """Bağlantıyı resmigazete.gov.tr adresine çevirir (eski sayfalar kapanmış alan adlarına da bağlantı veriyor)."""
    h = html.unescape(h).strip()
    if "main.aspx" in h:
        m = re.search(r"main=(http[^&\"]+)", h)
        h = m.group(1) if m else h
    if re.match(r"(?i)file:|[a-z]:\\", h):  # sayfayı hazırlayanın bilgisayarındaki yol
        h = re.split(r"[\\/]", h)[-1]
    h = re.sub(r"(?i)^https?://(?:rega\.(?:basbakanlik|tccb)\.gov\.tr|(?:www\.)?resmi-?gazete\.gov\.tr)", "https://www.resmigazete.gov.tr", h)
    if not re.match(r"(?i)https?://", h):
        h = urllib.parse.urljoin(temel + "/", h)
    return h.replace("http://", "https://")


def fihrist_coz(s, temel, gun=None):
    """Sayfayı paragraf sırasıyla dolaşır: başlıklar (bölüm/kategori) ve bağlantılı maddeler.

    2000-2004 sayfalarında metnin tamamı tek sayfadadır; maddeler "#5" gibi sayfa içi bağlantıdır.
    gun ("YYYYAAGG") verilirse önceki/sonraki güne ve başka günlerin mükerrerine giden bağlantılar atlanır.
    """
    s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s)
    s = re.sub(r"(?s)<!--.*?-->", " ", s)
    sayi = None
    duzmetin = tek(duz(re.sub(r"(?is)<title\b.*?</title>", " ", s)))  # sekme başlığı önceki günden kalmış olabiliyor
    # "7/6/2000 tarihli ve 657 sayılı Kanun" gibi atıflar sayı sanılmasın diye beş hane aranır
    m = re.search(r"Tarihli\s+ve\s+(\d{5})\s*Sayılı", duzmetin[:1500]) or re.search(r"Say[ıi]\s*:\s*(\d{5})\b", duzmetin[:1500]) \
        or re.search(r"Tarihli\s+ve\s+(\d{5})\s*Sayılı\s+Resm", duzmetin)
    if m:
        sayi = m.group(1)
    bolum = kategori = ""
    maddeler, mukerrer, tam_pdf = [], [], []
    for p in re.split(r"(?i)<p\b[^>]*>", s):
        linkler = [(a or b or c, t) for a, b, c, t in re.findall(
            r"(?is)<a\s[^>]*?href\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>\"']+))[^>]*>(.*?)</a>", p)]
        metin = tek(duz(p))
        if not metin:
            continue
        muk = [h for h, _ in linkler if re.search(r"\d{8}M\d+\.htm", h, re.I)]
        if muk:
            mukerrer += [adres(h, temel) for h in muk if not gun or re.search(gun + r"M\d+\.htm", h, re.I)]
            continue
        lk = []
        for h, t in linkler:
            ham = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"(?i)<br\s*/?>", " ", t))).replace("\xa0", " "))
            if ham.strip():
                lk.append((h, ham))
        if lk:
            for h, ham in lk:
                t = ham.strip()
                if re.fullmatch(r"\d{8}\.pdf", h):  # sayının tamamı
                    tam_pdf.append(h)
                    continue
                ad = re.sub(r"^[–—\-\s]+", "", t).strip()
                if not ad or re.fullmatch(r"[ÅÆ«»<>]+|Sayfa Başı|ÖNCEKİ|SONRAKİ", ad, re.I):
                    continue
                if re.fullmatch(r"#\d+", h):
                    url = f"{temel}/{gun}.htm{h}" if gun else h
                elif h.startswith("#"):
                    continue
                else:
                    url = adres(h, temel)
                    if gun and re.search(r"/\d{8}(?:M\d+)?\.html?$", url, re.I):  # gün sayfasının kendisi ya da komşu gün
                        continue
                    if gun and re.search(rf"/{gun}(?:M\d+)?\.pdf$", url, re.I):
                        tam_pdf.append(url)
                        continue
                # Aynı bağlantının devamı: ad, kelime ortasından bile bölünmüş olabiliyor ("Ka" + "rar")
                if maddeler and maddeler[-1]["url"] == url and not re.match(r"[–—\-]|\d{4}(?:/\d|\s)", t):
                    son = maddeler[-1]
                    son["ad"] = tek(son["_ham"] + ham)
                    son["_ham"] += ham
                    continue
                maddeler.append({"bolum": bolum, "kategori": kategori, "ad": ad, "url": url,
                                 "_ham": re.sub(r"^[–—\-\s]+", "", ham)})
        else:
            if len(metin) < 80 and not re.search(r"Tarihli ve|Sayı\s*:|ÖNCEKİ|SONRAKİ", metin):
                u = metin.upper()
                if "BÖLÜM" in u:
                    bolum, kategori = metin, ""
                elif u not in ("MEVZUAT", "T.C. RESMÎ GAZETE", "T.C.RESMÎ GAZETE", "RESMÎ GAZETE", "T.C."):
                    kategori = metin
    if not maddeler and tam_pdf:  # fihristi olmayan, yalnızca PDF'i konmuş sayı
        maddeler.append({"bolum": "", "kategori": "", "ad": "Sayının tamamı (PDF)", "url": adres(tam_pdf[0], temel)})
    for md in maddeler:
        md.pop("_ham", None)
    return sayi, maddeler, mukerrer


GORSEL_NOTU = "METİN ÇIKARILAMADI (madde sitede sayfa görseli olarak yayımlanmış; görsel adresleri aşağıda)"


def gorsel_ekle(t, ham, temel):
    """Metnin içinde görsel olarak yayımlanmış sayfa/tablo varsa adreslerini ekler; metin yoksa bunu açıkça yazar."""
    g = []
    for x in re.findall(r"(?is)<(?:img|v:imagedata)\s[^>]*?src\s*=\s*[\"']?([^\"'\s>]+\.(?:gif|jpe?g|png|bmp|tiff?))", ham):
        u = adres(x, temel)
        if re.search(r"/\d{8}[^/]*(?:/[^/]+)?$", u) and u not in g:  # yalnızca o günün dosyaları (süs görselleri değil)
            g.append(u)
    if not g:
        return t
    liste = "[Görsel olarak yayımlanan bölümler]\n" + "\n".join(g)
    if len(re.sub(r"\W", "", t)) < 150:
        return GORSEL_NOTU + "\n\n" + (t + "\n\n" if t else "") + liste
    return t + "\n\n" + liste


def sayfa_ici_metinler(s, temel):
    """2000-2004 sayfaları: {"5": madde metni}. Metin, <a name=5> ile bir sonraki numaralı çapa arasıdır."""
    s = re.sub(r"(?s)<!--.*?-->", " ", s)
    c = [(m.start(), m.group(1)) for m in re.finditer(r"(?i)<a\s[^>]*?name\s*=\s*[\"']?(\d+)[\"']?(?=[\s>])[^>]*>", s)]
    out = {}
    for i, (bas, ad) in enumerate(c):
        parca = s[bas:c[i + 1][0] if i + 1 < len(c) else len(s)]
        t = re.sub(r"(?m)^\s*Sayfa Başı\s*$", "", duz(parca)).strip()
        t = gorsel_ekle(t, parca, temel)
        out[ad] = (out[ad] + "\n\n" + t).strip() if ad in out else t
    return out


def metin_al_mi(md):
    if re.search(r"İLÂN|İLAN", re.sub(r"\s", "", md["bolum"]), re.I) or "eskiilanlar" in md["url"] or METIN_YOK_KATEGORI.search(md["kategori"]):
        return False
    if re.search(r"YÖNETMELİK", md["kategori"], re.I) and METIN_YOK_BASLIK.search(md["ad"].upper()):
        return False
    if re.search(r"ANDLAŞMA|ANTLAŞMA", md["kategori"], re.I) and not ANDLASMA_ILGILI.search(md["ad"].upper()):
        return False
    return True


def pdf_metni(b):
    with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
        f.write(b); f.flush()
        r = subprocess.run(["pdftotext", "-q", f.name, "-"], capture_output=True, timeout=180)
    return r.stdout.decode("utf-8", "replace").strip()


def madde_metni(url):
    kod, b = getir(url)
    if kod == 404:
        return "KAYNAKTA BULUNAMADI (404)"
    if re.search(r"\.(jpe?g|png|tiff?|gif|bmp)$", url, re.I) or b[:3] in (b"\xff\xd8\xff", b"\x89PN"):
        return "METİN ÇIKARILAMADI — OCR BEKLİYOR (görsel dosya; kaynak bağlantıya bakınız)"
    if url.lower().endswith(".pdf") or b[:5] == b"%PDF-":
        t = pdf_metni(b)
        sayfa = max(1, t.count("\f") + 1)
        dolu = len(re.sub(r"\s", "", t))
        harf = len(re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû]", t))
        # Metin katmanı yok, yalnızca başlık satırı var ya da katman bozuk (yazı tipi eşlemesi olmadığı için
        # harf yerine "$ # !" gibi işaretler çıkıyor). Boşluksuz karakter sayısı bozuk katmanı yakalamadığı için
        # eşik harf sayısıyla ve harf oranıyla uygulanır.
        if harf < 150 * sayfa or harf < 0.5 * dolu:
            return ("METİN ÇIKARILAMADI — OCR BEKLİYOR (PDF taranmış görüntü; kaynak PDF'e bakınız)\n\n"
                    + (f"[PDF'ten çıkan kısmi metin]\n{t}" if t else ""))
        return t
    ham = coz(b)
    return gorsel_ekle(duz(ham), ham, url.rsplit("/", 1)[0])


def dogrudan_metin(ham, url, maddeler, temel):
    """Fihristi olmayan sayfalar (çoğunlukla 2000-2005 mükerrerleri): metin bağlantısız, doğrudan sayfadadır.
    Böyle bir metin varsa (madde kaydı, metin) döndürür; yoksa None."""
    if any("#" in md["url"] for md in maddeler):
        return None
    t = duz(re.sub(r"(?is)<(script|style).*?</\1>", " ", ham))
    if len(t) - sum(len(md["ad"]) for md in maddeler) < 1500 and (maddeler or len(re.sub(r"\W", "", t)) < 400 and "<img" not in ham.lower()):
        return None
    m = re.search(r"BÖLÜMÜ?\b", t)
    ad = tek(t[m.end() if m else 0:])[:160].rsplit(" ", 1)[0]
    return {"bolum": "", "kategori": "", "ad": "Sayfada doğrudan yayımlanan metin: " + ad, "url": url}, gorsel_ekle(t, ham, temel)


def gun_isle(gun, isler, yeniden):
    yol = os.path.join(HEDEF, f"{gun:%Y}", f"{gun:%m}", f"{gun:%Y%m%d}.md")
    if os.path.exists(yol) and not yeniden:
        return {"gun": gun.isoformat(), "durum": "var"}
    temel = f"{SITE}/{gun:%Y}/{gun:%m}"
    kod, b = getir(f"{temel}/{gun:%Y%m%d}.htm")
    asil_yok = kod == 404 or not b
    sayfa_metni = "" if asil_yok else coz(b)
    if re.search(r"Resmî\s+Gazete\s+yayımlanma(?:maktadır|mıştır)", tek(duz(sayfa_metni)), re.I):
        asil_yok = True
    sayi, sayfalar, muk, ici = None, [], [], {}  # ici: sayfa içi bağlantı adresi -> metin
    if not asil_yok:
        sayi, maddeler, muk = fihrist_coz(sayfa_metni, temel, f"{gun:%Y%m%d}")
        sayfalar = [("", f"{temel}/{gun:%Y%m%d}.htm", maddeler)]
        if any("#" in md["url"] for md in maddeler):
            ici = {f"{temel}/{gun:%Y%m%d}.htm#{k}": v for k, v in sayfa_ici_metinler(sayfa_metni, temel).items()}
        if x := dogrudan_metin(sayfa_metni, f"{temel}/{gun:%Y%m%d}.htm", maddeler, temel):
            maddeler.append(x[0]); ici[x[0]["url"]] = x[1]
    gorulen, yoklanan = set(), 0
    while True:
        if muk:
            u = muk.pop(0).replace("http://", "https://")
        else:
            # Eski yıllarda mükerrer sayfası vardır ama asıl sayının sayfasından bağlantı verilmez: sıradaki numara yoklanır
            nolar = [int(m.group(1)) for x in gorulen if (m := re.search(r"M(\d+)\.htm", x, re.I))]
            n = max(nolar, default=0) + 1
            if n == yoklanan:
                break
            yoklanan = n
            u = f"{temel}/{gun:%Y%m%d}M{n}.htm"
        if u in gorulen:
            continue
        k2, b2 = getir(u)
        if k2 == 404 or not b2:
            if yoklanan and u.endswith(f"M{yoklanan}.htm") and not muk:
                break
            continue
        gorulen.add(u)
        muk_metni = coz(b2)
        muk_sayi, m2, muk2 = fihrist_coz(muk_metni, u.rsplit("/", 1)[0], f"{gun:%Y%m%d}")
        sayi = sayi or muk_sayi
        if any("#" in md["url"] for md in m2):  # mükerrerin sayfa içi bağlantıları kendi sayfasına aittir
            for md in m2:
                if "#" in md["url"]:
                    md["url"] = u + "#" + md["url"].split("#", 1)[1]
            ici.update({f"{u}#{k}": v for k, v in sayfa_ici_metinler(muk_metni, u.rsplit("/", 1)[0]).items()})
        if x := dogrudan_metin(muk_metni, u, m2, u.rsplit("/", 1)[0]):
            m2.append(x[0]); ici[u] = x[1]
        etiket = re.search(r"M(\d+)\.htm", u, re.I)
        sayfalar.append((f"{etiket.group(1)}. Mükerrer" if etiket else "Mükerrer", u, m2))
        muk += [x for x in muk2 if x.replace("http://", "https://") not in gorulen]
    if not sayfalar:
        return {"gun": gun.isoformat(), "durum": "yayın yok"}
    hepsi = [(e, md) for e, _, ms in sayfalar for md in ms]
    sec = [(e, md) for e, md in hepsi if metin_al_mi(md)]
    with cf.ThreadPoolExecutor(isler) as ex:
        metinler = list(ex.map(lambda x: _metin(x[1]["url"], ici), sec))
    tarih_yazi = f"{gun.day} {AYLAR[gun.month]} {gun.year}"
    out = [f"# Resmî Gazete — {gun:%d.%m.%Y}, Sayı {sayi or '?'}", "",
           f"- **Tarih / sayı:** {tarih_yazi} / {sayi or 'okunamadı'}",
           f"- **Kaynak:** {sayfalar[0][1]}"]
    for e, u, _ in [x for x in sayfalar if x[0]]:
        out.append(f"- **{e}:** {u}")
    out += [f"- **Alınma:** {dt.date.today():%d.%m.%Y} (resmigazete.gov.tr)",
            "- Metinler otomatik çıkarılmıştır; dayanak gösterilmeden önce kaynak sayfadan teyit ediniz.", "",
            "## Fihrist", "", "| Sayı | Bölüm | Başlık | Madde | Metin |", "|---|---|---|---|---|"]
    secset = {id(md) for _, md in sec}
    for e, md in hepsi:
        out.append(f"| {e or 'Asıl'} | {tek(md['bolum'])} | {md['kategori']} | [{md['ad'].replace('|', '/')}]({md['url']}) | {'aşağıda' if id(md) in secset else '—'} |")
    out += ["", "## Metinler", ""]
    for (e, md), t in zip(sec, metinler):
        out += [f"### {md['ad']}", "", f"_{(e + ' · ') if e else ''}{md['kategori']} · Kaynak: {md['url']}_", "", t, ""]
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    with open(yol, "w", encoding="utf-8") as f:
        f.write("\n".join(out).rstrip() + "\n")
    satirlar = [[gun.strftime("%d.%m.%Y"), sayi or "", e or "Asıl", md["bolum"], md["kategori"], md["ad"], md["url"],
                 os.path.relpath(yol, KOK) if id(md) in secset else ""] for e, md in hepsi]
    hatali = sum(1 for t in metinler if t.startswith(("HATA", "METİN ÇIKARILAMADI", "KAYNAKTA BULUNAMADI")))
    return {"gun": gun.isoformat(), "durum": "yazıldı", "sayi": sayi, "madde": len(hepsi), "metin": len(sec),
            "sorunlu": hatali, "satirlar": satirlar, "mukerrer": sum(1 for x in sayfalar if x[0])}


def _metin(url, ici):
    if url in ici or "#" in url:
        return ici.get(url) or "KAYNAKTA BULUNAMADI (sayfa içi bağlantının karşılığı yok; o günün sayfasına bakınız)"
    return _guvenli(madde_metni, url)


def _guvenli(f, *a):
    try:
        return f(*a)
    except Exception as e:
        return f"HATA: metin alınamadı ({str(e)[:150]})"


DIZIN_ESKI = "dizin-2000-2021.csv"  # tamamlanmış yıllar; günlük görev bu dosyaya dokunmaz


def dizin_guncelle(sonuclar):
    for ad, sec in ((DIZIN_ESKI, lambda g: g < "2022"), ("dizin.csv", lambda g: g >= "2022")):
        x = [r for r in sonuclar if r.get("satirlar") and sec(r["gun"])]
        if x:
            _dizin_yaz(os.path.join(HEDEF, ad), x)


def _dizin_yaz(yol, sonuclar):
    eski = []
    if os.path.exists(yol):
        with open(yol, encoding="utf-8-sig") as f:
            eski = list(csv.reader(f))[1:]
    yeni_gunler = {r["gun"] for r in sonuclar if r.get("satirlar")}
    def iso(t):
        g, a, y = t.split("."); return f"{y}-{a}-{g}"
    eski = [r for r in eski if iso(r[0]) not in yeni_gunler]
    for r in sonuclar:
        eski += r.get("satirlar", [])
    eski.sort(key=lambda r: (iso(r[0]), r[2] != "Asıl", r[2]), reverse=False)
    with open(yol, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["tarih", "sayi", "mukerrer", "bolum", "kategori", "madde", "kaynak", "metin_dosyasi"])
        w.writerows(eski)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bas"); ap.add_argument("--bit"); ap.add_argument("--son", type=int)
    ap.add_argument("--is", type=int, default=4); ap.add_argument("--gun-is", type=int, default=3)
    ap.add_argument("--yeniden", action="store_true")
    ap.add_argument("--eksik", type=int, help="son N gün içinde depoda olmayan günleri de tamamla (ör. --son 3 --eksik 7)")
    ap.add_argument("--ocr", type=float, default=0, help="yeni yazılan günlerdeki taranmış metinleri OCR'la (dakika bütçesi)")
    a = ap.parse_args()
    bugun = dt.date.today()
    if a.son:
        bas, bit = bugun - dt.timedelta(days=a.son - 1), bugun
    else:
        bas = dt.date.fromisoformat(a.bas); bit = dt.date.fromisoformat(a.bit) if a.bit else bugun
    gunler = [bas + dt.timedelta(days=i) for i in range((bit - bas).days + 1)]
    if a.eksik and a.son and a.eksik > a.son:  # 3 günün dışında kalan günlerden yalnızca depoda olmayanlar
        for i in range(a.son, a.eksik):
            g = bugun - dt.timedelta(days=i)
            if not os.path.exists(os.path.join(HEDEF, f"{g:%Y}", f"{g:%m}", f"{g:%Y%m%d}.md")):
                gunler.append(g)
    gunler.sort(reverse=True)  # en yeniden eskiye
    sonuc, t0 = [], time.time()
    with cf.ThreadPoolExecutor(getattr(a, "gun_is")) as ex:
        for i, r in enumerate(ex.map(lambda g: _gun_guvenli(g, getattr(a, "is"), a.yeniden), gunler), 1):
            sonuc.append(r)
            if i % 50 == 0:
                print(f"  {i}/{len(gunler)} gün, {int(time.time() - t0)} sn", file=sys.stderr, flush=True)
                dizin_guncelle([x for x in sonuc if x.get("satirlar")]); [x.pop("satirlar", None) for x in sonuc]
    dizin_guncelle([x for x in sonuc if x.get("satirlar")])
    for x in sonuc:
        x.pop("satirlar", None)
    ozet = {"gun": len(gunler), "yazildi": sum(1 for x in sonuc if x["durum"] == "yazıldı"),
            "yayin_yok": sum(1 for x in sonuc if x["durum"] == "yayın yok"), "var": sum(1 for x in sonuc if x["durum"] == "var"),
            "hata": [x for x in sonuc if x["durum"] == "hata"], "sorunlu_metin": sum(x.get("sorunlu", 0) for x in sonuc),
            "madde": sum(x.get("madde", 0) for x in sonuc), "metin": sum(x.get("metin", 0) for x in sonuc), "sure_sn": int(time.time() - t0)}
    if a.ocr and ozet["yazildi"]:
        sys.path.insert(0, os.path.join(KOK, "araclar", "ocr"))
        import ocr_cevir
        bitis, cev, hat = time.time() + a.ocr * 60, 0, 0
        for x in sonuc:
            if x["durum"] != "yazıldı" or time.time() > bitis:
                continue
            g = dt.date.fromisoformat(x["gun"])
            r = f"resmi-gazete/{g:%Y}/{g:%m}/{g:%Y%m%d}.md"
            c, h = ocr_cevir.dosya_isle(r, "bolum", 80, bitis); cev += c; hat += h
        ozet["ocr_cevrilen"], ozet["ocr_hata"] = cev, hat
    print(json.dumps(ozet, ensure_ascii=False))


def _gun_guvenli(g, isler, yeniden):
    try:
        return gun_isle(g, isler, yeniden)
    except Exception as e:
        return {"gun": g.isoformat(), "durum": "hata", "hata": str(e)[:200]}


if __name__ == "__main__":
    main()
