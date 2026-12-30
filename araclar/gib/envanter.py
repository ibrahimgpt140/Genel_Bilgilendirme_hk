#!/usr/bin/env python3
"""GİB sitesinin dosya envanteri ve depoyla karşılaştırma ("eksik kontrolü").

Neden: gib.gov.tr'deki bazı sayfaların (ör. KDV İadeleri Rehberi, Yayınlar, Yararlı
Bilgiler, Mali Tablolar) belge listeleri API'de değil, sitenin JavaScript dosyalarına
gömülüdür. Yalnızca API ve menü taranırsa bu belgeler gözden kaçar (16.12.2026).
Bu araç dört kaynağı birlikte okur:
  1. Menü API'si (menu/listMenuLocation) ve her menü sayfasının içerik API'si (findBySlug)
  2. Her sayfanın HTML'i, sayfa içi bağlantılar (iki tur) ve sitenin tüm JS dosyaları
     (iç içe çağrılanlar dahil)
  3. Duyuru API'si (duyuru/listPublish, tür 1-4; 1 mevzuat, 2 sistem, 3 sınav/kariyer, 4 diğer)
  4. Depodaki dosya yolları ve kaynak (objectKey) alanları

Çıktı (--cikti klasörü, varsayılan gib/_envanter):
  site_dosyalari.csv  sitede bulunan tüm dosya bağlantıları ve depodaki durumu
  eksik.csv           depoda olmayanlar, önceliğe göre (A ilgili, B eski/tarihsel, C ilgisiz)
  sayfalar.csv        taranan sayfalar ve HTTP durumu
Elle tutulan: depodaki_kopyalar.csv (adres -> depodaki dosya; SHA-256 eşleşmesi, mükerrer adres,
bilerek atlanan) okunur ve bu adresler VAR sayılır.
Ham indirmeler --gecici klasöründe tutulur (depoya girmez).

Kullanım:
  python3 araclar/gib/envanter.py            # tam tarama (~5-10 dk) + karşılaştırma
  python3 araclar/gib/envanter.py --yeniden-indirme-yok   # yalnızca önceki ham verilerle karşılaştır

Durum değerleri: VAR (dosya veya metni depoda), YALNIZ_ATIF (depoda yalnızca bağlantısı
geçiyor), YOK. Eşleştirme dosya yolunun son 2-3 parçasıyla yapılır; sonuç yol göstericidir,
şüpheli satırlar elle kontrol edilir.
"""
import argparse, collections, concurrent.futures as cf, csv, glob, hashlib, json, os, re
import subprocess, urllib.parse

SITE = "https://gib.gov.tr"
API = SITE + "/api/gibportal"
DEPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DUYURU_TURLERI = {1: "mevzuat", 2: "sistem", 3: "sinav-kariyer", 4: "diger"}


def curl(url, hedef, veri=None):
    if os.path.exists(hedef) and os.path.getsize(hedef) > 0:
        return 200
    kom = ["curl", "-s", "-L", "--max-time", "90", "--retry", "4", "--retry-delay", "3", "--retry-all-errors", "-o", hedef, "-w", "%{http_code}"]
    if veri is not None:
        kom += ["-X", "POST", "-H", "Content-Type: application/json", "-d", json.dumps(veri)]
    r = subprocess.run(kom + [url], capture_output=True, text=True)
    if r.returncode and os.path.exists(hedef):
        os.remove(hedef)  # yarım inen dosya tam sayılmasın
    try:
        return int(r.stdout)
    except ValueError:
        return 0


def ad(s):
    return hashlib.md5(s.encode()).hexdigest()[:12]


def menu_duzlestir(menu):
    cikti = []

    def gez(n, iz):
        iz = iz + [n.get("title") or ""]
        if n.get("path"):
            cikti.append({"yol": "/" + n["path"].strip("/"), "slug": n.get("slug"), "iz": " > ".join(iz)})
        for c in n.get("children") or []:
            gez(c, iz)

    for loc in menu["resultContainer"]["menuLocations"]:
        gez(loc["menu"], [])
    return cikti


ATLA = re.compile(r"^/(mevzuat/kanun/|mevzuat/arama|duyuru-arsivi/.+/.+|_next|api/|en/)")
ROTA = re.compile(r'(?:https?://(?:www\.)?gib\.gov\.tr)?(?<![\w.])(/(?:yardim|kurumsal|iletisim|mukellef|vergi|'
                  r'duyuru|e-|kariyer|mevzuat|gib|sss|ozel|basin|yayin)[a-z0-9_\-/]*)')
JS_ROTA = re.compile(r'(?:href|url|link|path|slug)\s*:\s*"(/[a-z0-9_\-/]+)"')
PARCA = re.compile(r"/_next/static/chunks/[A-Za-z0-9_\-]+\.js")


def tara(g):
    for d in ("html", "api", "js", "duyuru"):
        os.makedirs(os.path.join(g, d), exist_ok=True)
    curl(API + "/menu/listMenuLocation", f"{g}/menu.json", {"ilkodu": "UNIVERSAL"})
    sayfalar = {m["yol"]: m for m in menu_duzlestir(json.load(open(f"{g}/menu.json")))}
    sayfalar.setdefault("/", {"yol": "/", "slug": None, "iz": "Ana sayfa"})

    def sayfa_cek(p):
        m = sayfalar[p]
        if p.startswith("/http"):
            return p, 0
        st = curl(SITE + p, f"{g}/html/{ad(p)}.html")
        if m.get("slug"):
            curl(f"{API}/menuPageContent/findBySlug?slug={m['slug']}", f"{g}/api/{m['slug']}.json")
        return p, st

    def js_cek():
        for _ in range(4):
            var = set(os.listdir(f"{g}/js"))
            ref = set()
            for f in glob.glob(f"{g}/html/*.html"):
                ref |= {x.split("/")[-1] for x in PARCA.findall(open(f, errors="ignore").read())}
            for f in glob.glob(f"{g}/js/*.js"):
                ref |= set(re.findall(r"\b[a-z0-9_\-]{12,14}\.js\b", open(f, errors="ignore").read()))
            yeni = sorted(ref - var)
            if not yeni:
                return
            with cf.ThreadPoolExecutor(6) as ex:
                list(ex.map(lambda c: curl(f"{SITE}/_next/static/chunks/{c}", f"{g}/js/{c}"), yeni))
            for c in yeni:  # 404 olanlar (modül adları) boş dosya bırakır; tekrar denenmesin
                if not os.path.exists(f"{g}/js/{c}"):
                    open(f"{g}/js/{c}", "w").close()

    durum = {}
    for tur in range(4):
        bekleyen = [p for p in sayfalar if p not in durum]
        if not bekleyen:
            break
        with cf.ThreadPoolExecutor(4) as ex:
            for p, st in ex.map(sayfa_cek, sorted(bekleyen)):
                durum[p] = st
        js_cek()
        metin = [open(f, errors="ignore").read() for f in glob.glob(f"{g}/html/*.html") + glob.glob(f"{g}/api/*.json")
                 + glob.glob(f"{g}/js/*.js")]
        for t in metin:
            for r in set(ROTA.findall(t)) | set(JS_ROTA.findall(t)):
                r = r.rstrip("/")
                if r and r not in sayfalar and not ATLA.match(r) and len(r) < 200:
                    sayfalar[r] = {"yol": r, "slug": None, "iz": "(bağlantı)"}
    for t, adi in DUYURU_TURLERI.items():  # servis sayfa başına en çok 1.000 kayıt veriyor
        for s in range(20):
            hedef = f"{g}/duyuru/{t}-{adi}-{s}.json"
            curl(f"{API}/duyuru/listPublish?page={s}&size=1000", hedef, {"type": t, "ilkodu": "UNIVERSAL"})
            try:
                if json.load(open(hedef))["resultContainer"].get("last", True):
                    break
            except (ValueError, KeyError):
                break
        okunan, toplam = 0, None
        for f in glob.glob(f"{g}/duyuru/{t}-{adi}-*.json"):
            try:
                rc = json.load(open(f))["resultContainer"]
                okunan += len(rc["content"])
                toplam = rc.get("totalElements")
            except (ValueError, KeyError):
                pass
        print(f"duyuru {adi}: {okunan}/{toplam}" + ("" if okunan == toplam else "  UYARI: eksik okundu"))
    with open(f"{g}/sayfalar.json", "w") as f:
        json.dump({p: dict(sayfalar[p], http=durum.get(p)) for p in sayfalar}, f, ensure_ascii=False)


DOSYA = re.compile(r"objectKey=([^\"'\s\\<>&]+)|(https?://[a-z0-9.\-]*gib\.gov\.tr/[^\"'\s\\)<>]+?"
                   r"\.(?:pdf|docx?|xlsx?|zip|rar|pptx?|txt|xml|xsd|htm|html))", re.I)
GORSEL = re.compile(r"\.(png|jpe?g|gif|svg|webp|ico|css|js)$", re.I)


def anahtar(s):
    while s.endswith(")") and s.count(")") > s.count("("):  # Markdown/JS kapanış parantezi
        s = s[:-1]
    s = urllib.parse.unquote(urllib.parse.unquote(s)).replace("\\u002F", "/").strip()
    return re.sub(r"(?<!:)/{2,}", "/", s)


def baslik_bul(s, i):
    m = re.findall(r'(?:title|baslik|name|label|text)\\?"?\s*[:=]\s*\\?"([^"\\]{3,200})', s[max(0, i - 400):i])
    return m[-1] if m else ""


def dosyalari_cikar(g):
    sayfalar = json.load(open(f"{g}/sayfalar.json"))
    hmap = {ad(p): p for p in sayfalar}
    bag = {}
    kaynaklar = (glob.glob(f"{g}/html/*.html") + glob.glob(f"{g}/api/*.json") + glob.glob(f"{g}/js/*.js")
                 + glob.glob(f"{g}/duyuru/*.json"))
    for f in kaynaklar:
        s = open(f, errors="ignore").read()
        nerede = os.path.basename(f)
        if "/html/" in f:
            nerede = "sayfa " + hmap.get(nerede[:-5], nerede)
        elif "/duyuru/" in f:
            nerede = "duyuru " + re.sub(r"-\d+$", "", nerede[:-5])
        for m in DOSYA.finditer(s):
            if m.group(1):
                k = anahtar(m.group(1))
            else:
                u = m.group(2)
                k = anahtar(u.split("objectKey=", 1)[1]) if "objectKey=" in u else anahtar(u)
            if "${" in k or "`" in k:
                continue
            e = bag.setdefault(k, {"baslik": "", "nerede": set()})
            e["nerede"].add(nerede)
            if not e["baslik"]:
                e["baslik"] = baslik_bul(s, m.start())
    return bag


def depo_durumu(bag):
    dosyalar = subprocess.run(["git", "-C", DEPO, "ls-files"], capture_output=True, text=True).stdout.splitlines()
    son = set()
    for f in dosyalar:
        p = re.sub(r"\.md$", "", f).lower().split("/")
        son.add("/".join(p[-2:]))
        son.add("/".join(p[-3:]))
    rg = subprocess.run(["rg", "-o", "--no-filename", "-N", "-g", "!*.json", r"objectKey=[^\"'\s)<>&\]]+", DEPO],
                        capture_output=True, text=True).stdout.splitlines()
    atif = {anahtar(x[10:]).lower() for x in rg}
    kay = subprocess.run(["rg", "-o", "--no-filename", "-N", r"^kaynak: .*objectKey=[^\"\s]+",
                          os.path.join(DEPO, "kilavuzlar"), os.path.join(DEPO, "gib", "uluslararasi")],
                         capture_output=True, text=True).stdout.splitlines()
    kaynak = {anahtar(x.split("objectKey=", 1)[1]).lower() for x in kay}
    kopya = os.path.join(DEPO, "gib", "_envanter", "depodaki_kopyalar.csv")
    if os.path.exists(kopya):  # aynı belgenin başka adresi veya depoda başka klasördeki kopyası (SHA-256 ile)
        for r in csv.DictReader(open(kopya)):
            kaynak.add(anahtar(r["anahtar"]).lower())
    sonuc = {}
    for k in bag:
        kl = k.lower()
        p = kl.split("/")
        if kl in kaynak or "/".join(p[-2:]) in son or "/".join(p[-3:]) in son:
            sonuc[k] = "VAR"
        elif kl in atif:
            sonuc[k] = "YALNIZ_ATIF"
        else:
            sonuc[k] = "YOK"
    return sonuc


def yil(s):
    m = re.findall(r"(?<!\d)(19[89]\d|20[0-3]\d)(?!\d)", s)
    return max(map(int, m)) if m else None


def oncelik(k, e):
    """A: vergi uygulamasında doğrudan kullanılır ve 2021 ve sonrası; B: aynı türün eski sürümü
    veya tarihsel; C: kurumsal, istatistik, sınav, görsel. Kural tabanlıdır, elle gözden geçirilir."""
    kl, b, nerede = k.lower(), e["baslik"], " ".join(e["nerede"])
    yy = yil(k) or yil(b)
    if GORSEL.search(k):
        return "C", "görsel/kod"
    if re.search(r"sinav|kariyer|hizmetli|uzm(an)?yard|gelir_?uzman|mudyard|vdmud|egitimler|personel|sozlesmeli",
                 kl) or "3-sinav-kariyer" in nerede:
        return "C", "sınav/kariyer"
    if re.search(r"kurumsal/pdfs/malitablolar|istatistik|faaliyetrapor|kur_mali|yatirim_planlari|panel_konferans|"
                 r"defterdar|fileadmin/html/|stratejik|performans|basinbulten|fileadmin/haberler|fileadmin/images|"
                 r"iletisim/", kl):
        return "C", "kurumsal/istatistik/haber"
    if "mevzuatek" in kl or re.search(r"abn\.pdf|not\.pdf$|bilgi_?notu", kl):
        return "A", "açıklayıcı bilgi notu / mevzuat eki"
    if "yararli-bilgiler" in kl or "1385_" in nerede:
        return ("A" if (yy or 9999) >= 2021 else "B"), "yararlı bilgiler (oran, had, tablo)"
    if "ise-baslama-birakma" in kl or "1273_" in nerede:
        return "A", "beyanname formu/bildirim"
    if "infografik" in kl or "1272_" in nerede:
        return "A", "infografik"
    if kl.startswith(("page/", "mevzuat_")) or "varlik_barisi" in kl:
        return "A", "rehber/broşür/yayın"
    if re.search(r"beyannamerehberi|onceki-dokumanlar|yardim-kaynaklar/pdfs|flipbook|yayinlar|beyannameler", kl):
        return ("A" if yy and yy >= 2021 else "B"), "rehber/broşür/yayın"
    if kl.startswith("arsiv/kurumsal"):
        return "C", "kurumsal/istatistik/haber"
    if kl.startswith("duyuru/") or "fileadmin/duyurular" in kl or "user_upload" in kl or "cifte" in kl:
        if re.search(r"duyuru (1-mevzuat|2-sistem)|d_[12]\.json", nerede):
            return ("A" if (yy is None or yy >= 2021) else "B"), "duyuru eki (mevzuat/sistem)"
        return "B", "duyuru eki (diğer)"
    if k.startswith("http"):
        return "A", "alt alan (intvrg/ivd/ebeyanname) dosyası"
    return "B", "diğer"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gecici", default="/tmp/gib-envanter")
    ap.add_argument("--cikti", default=os.path.join(DEPO, "gib", "_envanter"))
    ap.add_argument("--yeniden-indirme-yok", action="store_true")
    a = ap.parse_args()
    if not a.yeniden_indirme_yok:
        tara(a.gecici)
    bag = dosyalari_cikar(a.gecici)
    durum = depo_durumu(bag)
    os.makedirs(a.cikti, exist_ok=True)
    say = collections.Counter()
    with open(f"{a.cikti}/site_dosyalari.csv", "w", newline="") as f1, \
            open(f"{a.cikti}/eksik.csv", "w", newline="") as f2:
        w1, w2 = csv.writer(f1), csv.writer(f2)
        w1.writerow(["anahtar", "durum", "oncelik", "grup", "baslik", "bulundugu_yer"])
        w2.writerow(["oncelik", "grup", "durum", "anahtar", "baslik", "bulundugu_yer"])
        satir = []
        for k, e in sorted(bag.items()):
            o, grp = oncelik(k, e)
            ner = "; ".join(sorted(e["nerede"])[:3])
            w1.writerow([k, durum[k], o, grp, e["baslik"], ner])
            say[(durum[k], o)] += 1
            if durum[k] != "VAR":
                satir.append([o, grp, durum[k], k, e["baslik"], ner])
        for s in sorted(satir):
            w2.writerow(s)
    sayfalar = json.load(open(f"{a.gecici}/sayfalar.json"))
    with open(f"{a.cikti}/sayfalar.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["yol", "http", "menu_izi", "slug"])
        for p, m in sorted(sayfalar.items()):
            w.writerow([p, m.get("http"), m.get("iz"), m.get("slug") or ""])
    print(f"sayfa {len(sayfalar)}, dosya bağlantısı {len(bag)}")
    for k, v in sorted(say.items()):
        print(f"  {k[0]:12} {k[1]}: {v}")


if __name__ == "__main__":
    main()
