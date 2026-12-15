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
  python3 araclar/rg/rg_cek.py --son 3 --eksik 7 --ocr 20   # günlük görev: son 3 gün, 7 gün içindeki boşluklar, yeni taranmış metinlere OCR
Sonuç özeti son satırda JSON olarak yazılır.
"""
import argparse, concurrent.futures as cf, csv, datetime as dt, html, io, json, os, re, subprocess, sys, tempfile, time
import urllib.request

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HEDEF = os.path.join(KOK, "resmi-gazete")
SITE = "https://www.resmigazete.gov.tr/eskiler"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
AYLAR = ["", "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

METIN_YOK_KATEGORI = re.compile(r"ATAMA KARAR|İLÂN|İLAN", re.I)
METIN_YOK_BASLIK = re.compile(r"ÜNİVERSİTESİ|YÜKSEKOKUL|YÜKSEK TEKNOLOJİ ENSTİTÜSÜ|LİSANSÜSTÜ|ÖNLİSANS VE LİSANS", re.I)
ANDLASMA_ILGILI = re.compile(r"VERGİ|GÜMRÜK|TİCARET|YATIRIM|EKONOMİK|MALİ|SOSYAL GÜVENLİK|KAMBİYO|SERBEST BÖLGE|FİNANSMAN|KREDİ|İKRAZ", re.I)


def getir(url, deneme=4):
    son = None
    for t in range(deneme):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, b""
            son = e
        except Exception as e:
            son = e
        time.sleep(2 * (t + 1))
    raise RuntimeError(f"{url}: {son}")


def coz(b):
    for enc in ("utf-8", "windows-1254"):
        try:
            return b.decode(enc)
        except UnicodeDecodeError:
            pass
    return b.decode("windows-1254", "replace")


def duz(s):
    s = re.sub(r"(?is)<(script|style|xml)\b.*?</\1>", " ", s)
    s = re.sub(r"(?is)<!--.*?-->", " ", s)  # Word'den üretilmiş sayfalardaki koşullu yorumlar ve biçim artıkları
    s = re.sub(r"(?i)<br\s*/?>|</p>|</tr>|</div>|</h\d>", "\n", s)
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


def fihrist_coz(s, temel):
    """Sayfayı paragraf sırasıyla dolaşır: başlıklar (bölüm/kategori) ve bağlantılı maddeler."""
    s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s)
    sayi = tarih = None
    m = re.search(r"Tarihli\s+ve\s+(\d+)\s*Sayılı", tek(duz(s)))
    if m:
        sayi = m.group(1)
    bolum = kategori = ""
    maddeler, mukerrer = [], []
    for p in re.split(r"(?i)<p\b[^>]*>", s):
        linkler = re.findall(r'(?is)<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', p)
        metin = tek(duz(p))
        if not metin:
            continue
        if re.search(r"\d{8}M\d+\.htm", " ".join(h for h, _ in linkler), re.I):
            for h, _ in linkler:
                if re.search(r"\d{8}M\d+\.htm", h, re.I):
                    mukerrer.append(h if h.startswith("http") else f"{temel}/{h}")
            continue
        lk = [(h, tek(duz(t))) for h, t in linkler if tek(duz(t))]
        if lk:
            for h, t in lk:
                if re.fullmatch(r"\d{8}\.pdf", h):  # sayının tamamı
                    continue
                ad = re.sub(r"^[–—\-\s]+", "", t).strip()
                if not ad:
                    continue
                if "main.aspx" in h:
                    m2 = re.search(r"main=(http[^&\"]+)", h)
                    h = m2.group(1) if m2 else h
                url = h if h.startswith("http") else f"{temel}/{h}"
                maddeler.append({"bolum": bolum, "kategori": kategori, "ad": ad, "url": url.replace("http://", "https://")})
        else:
            u = metin.upper()
            if len(metin) < 80 and u == metin.upper() and not re.search(r"Tarihli ve", metin):
                if "BÖLÜM" in u:
                    bolum, kategori = metin, ""
                elif u not in ("MEVZUAT", "T.C. RESMÎ GAZETE", "RESMÎ GAZETE", "T.C."):
                    kategori = metin
    return sayi, maddeler, mukerrer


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
    return duz(coz(b))


def gun_isle(gun, isler, yeniden):
    yol = os.path.join(HEDEF, f"{gun:%Y}", f"{gun:%m}", f"{gun:%Y%m%d}.md")
    if os.path.exists(yol) and not yeniden:
        return {"gun": gun.isoformat(), "durum": "var"}
    temel = f"{SITE}/{gun:%Y}/{gun:%m}"
    kod, b = getir(f"{temel}/{gun:%Y%m%d}.htm")
    if kod == 404 or not b:
        return {"gun": gun.isoformat(), "durum": "yayın yok"}
    sayfa_metni = coz(b)
    if re.search(r"Resmî\s+Gazete\s+yayımlanmamaktadır", tek(duz(sayfa_metni)), re.I):
        return {"gun": gun.isoformat(), "durum": "yayın yok"}
    sayi, maddeler, muk = fihrist_coz(sayfa_metni, temel)
    sayfalar = [("", f"{temel}/{gun:%Y%m%d}.htm", maddeler)]
    gorulen = set()
    while muk:
        u = muk.pop(0).replace("http://", "https://")
        if u in gorulen:
            continue
        gorulen.add(u)
        k2, b2 = getir(u)
        if k2 == 404 or not b2:
            continue
        _, m2, muk2 = fihrist_coz(coz(b2), temel)
        etiket = re.search(r"M(\d+)\.htm", u, re.I)
        sayfalar.append((f"{etiket.group(1)}. Mükerrer" if etiket else "Mükerrer", u, m2))
        muk += [x for x in muk2 if x.replace("http://", "https://") not in gorulen]
    hepsi = [(e, md) for e, _, ms in sayfalar for md in ms]
    sec = [(e, md) for e, md in hepsi if metin_al_mi(md)]
    with cf.ThreadPoolExecutor(isler) as ex:
        metinler = list(ex.map(lambda x: _guvenli(madde_metni, x[1]["url"]), sec))
    tarih_yazi = f"{gun.day} {AYLAR[gun.month]} {gun.year}"
    out = [f"# Resmî Gazete — {gun:%d.%m.%Y}, Sayı {sayi or '?'}", "",
           f"- **Tarih / sayı:** {tarih_yazi} / {sayi or 'okunamadı'}",
           f"- **Kaynak:** {temel}/{gun:%Y%m%d}.htm"]
    for e, u, _ in sayfalar[1:]:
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
            "sorunlu": hatali, "satirlar": satirlar, "mukerrer": len(sayfalar) - 1}


def _guvenli(f, *a):
    try:
        return f(*a)
    except Exception as e:
        return f"HATA: metin alınamadı ({str(e)[:150]})"


def dizin_guncelle(sonuclar):
    yol = os.path.join(HEDEF, "dizin.csv")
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
