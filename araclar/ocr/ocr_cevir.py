#!/usr/bin/env python3
"""Depodaki taranmış (metin katmanı olmayan) PDF ve görselleri Türkçe OCR ile metne çevirir.

Kapsam (Danıştay kararları hariç: kararlar/danistay altına dokunulmaz):
  1. resmi-gazete/**/*.md içinde "OCR BEKLİYOR" notlu madde bölümleri (bölümdeki "Kaynak:" adresi),
  2. "METİN ÇIKARILAMADI" / "OCR BEKLİYOR" notlu .txt/.md dosyaları (başlıktaki KAYNAK/PDF adresi),
  3. cumhurbaskanligi/ altında kaynağı PDF olup metni yalnızca başlık satırlarından ibaret .txt dosyaları.

Çevrilen metin "OCR İLE ÇEVRİLDİ" notuyla yazılır; asıl PDF adresi ve SHA-256 değeri korunur.
OCR rakam ve tarih hatası yapabilir: metin bulmak içindir, dayanak gösterilecekse kaynak PDF'e bakılır.

Öncelik: başlığında vergi, KDV, ÖTV, harç, gümrük, faiz, gecikme zammı, teşvik, SGK vb. geçenler önce;
sonra Anayasa Mahkemesi ve Cumhurbaşkanı kararları; en son milletlerarası andlaşmalar.

Kullanım:
  python3 araclar/ocr/ocr_cevir.py --sure 100 [--is 2] [--en-cok-sayfa 80] [--yol resmi-gazete/2026]
  python3 araclar/ocr/ocr_cevir.py --oncelikli --yol resmi-gazete/2020   # RG'de yalnızca vergi, SGK, gümrük, ticaret, mali konulu maddeler
  python3 araclar/ocr/ocr_cevir.py --say          # yalnızca bekleyen iş sayısı
Son satır JSON özet: cevrilen, bekleyen, hata, sure_sn.
Gereken: tesseract (tur dil paketi), pdftoppm (poppler).
"""
import argparse, concurrent.futures as cf, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, time
import urllib.request

KOK = pathlib.Path(__file__).resolve().parents[2]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
NOT = "OCR İLE ÇEVRİLDİ (Tesseract, Türkçe; {sayfa} sayfa; {tarih}). Rakam ve tarihleri kaynak PDF'ten teyit ediniz."
ONCELIK = re.compile(r"VERGİ|KDV|KATMA DEĞER|ÖTV|ÖZEL TÜKETİM|HARÇ|DAMGA|GÜMRÜK|İTHALAT|İHRACAT|FAİZ|GECİKME ZAMMI|"
                     r"KAYNAK KULLANIMINI DESTEKLEME|KKDF|TEŞVİK|DEVLET YARDIM|YATIRIM|SOSYAL GÜVENLİK|SİGORTA PRİM|ASGARİ ÜCRET|"
                     r"KONAKLAMA|KAMBİYO|TÜRK PARASI|SERBEST BÖLGE|TAHSİL|AMME|FON|MAKTU|HAD|İSTİSNA|MUAFİYET|ORAN", re.I)
BOLUM_RE = re.compile(r"(?ms)^### (?P<ad>[^\n]*)\n\n_(?P<meta>[^\n]*?)Kaynak: (?P<url>\S+?)_\n\n(?P<govde>METİN ÇIKARILAMADI — OCR BEKLİYOR.*?)(?=^### |\Z)")


def getir(url):
    son = None
    for t in range(6):  # resmigazete.gov.tr isteklerin bir kısmını yanıtsız bırakıyor: ilk denemeler kısa zaman aşımlı
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=8 if t < 3 else 90) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise RuntimeError("404")
            son = e
        except Exception as e:
            son = e
        time.sleep(1 + 2 * t)
    raise RuntimeError(str(son)[:150])


def ocr(veri, url, en_cok):
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    with tempfile.TemporaryDirectory() as d:
        if veri[:5] == b"%PDF-":
            f = os.path.join(d, "a.pdf"); open(f, "wb").write(veri)
            sayfa = 0
            info = subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout
            m = re.search(r"Pages:\s+(\d+)", info); sayfa = int(m.group(1)) if m else 1
            son = min(sayfa, en_cok)
            subprocess.run(["pdftoppm", "-r", "200", "-gray", "-png", "-f", "1", "-l", str(son), f, os.path.join(d, "s")],
                           check=True, capture_output=True, timeout=900)
            resimler = sorted(pathlib.Path(d).glob("s-*.png"), key=lambda p: int(re.search(r"-(\d+)\.png", p.name).group(1)))
        elif re.search(r"\.(jpe?g|png|tiff?|gif|bmp)$", url, re.I) or veri[:3] in (b"\xff\xd8\xff", b"\x89PN"):
            f = os.path.join(d, "a.img"); open(f, "wb").write(veri); resimler = [pathlib.Path(f)]; sayfa = son = 1
        else:
            raise RuntimeError("PDF veya görsel değil")
        parcalar = []
        for i, r in enumerate(resimler, 1):
            out = subprocess.run(["tesseract", str(r), "-", "-l", "tur"], capture_output=True, timeout=600, env=env)
            parcalar.append(f"[Sayfa {i}]\n" + out.stdout.decode("utf-8", "replace").strip())
        metin = "\n\n".join(parcalar)
        if sayfa > son:
            metin += f"\n\n[OCR {son}. sayfada kesildi; belge {sayfa} sayfa. Devamı için kaynak PDF'e bakınız.]"
        return metin, sayfa


def oncelik(ad, yol):
    u = ad.upper()
    if ONCELIK.search(u):
        return 0
    if "ANAYASA MAHKEMESİ" in u or "cumhurbaskanligi" in yol or "KARAR" in u:
        return 1
    if re.search(r"ANDLAŞMA|ANLAŞMA|MUTABAKAT|PROTOKOL", u):
        return 3
    return 2


ONCELIKLI = False  # --oncelikli: RG bölümlerinde ölçüt rg_gorsel_ocr.oncelikli_mi


def bolumler(s):
    if ONCELIKLI:
        import rg_gorsel_ocr
    for m in BOLUM_RE.finditer(s):
        if not ONCELIKLI or rg_gorsel_ocr.oncelikli_mi(f"### {m.group('ad')}\n\n_{m.group('meta')}Kaynak: _"):
            yield m


def isleri_topla(yollar):
    isler = []  # (oncelik, dosya, tur, ad)
    kokler = [KOK / y for y in yollar] if yollar else [KOK]
    for kok in kokler:
        for p in kok.rglob("*"):
            if p.suffix not in (".md", ".txt") or not p.is_file():
                continue
            r = p.relative_to(KOK).as_posix()
            if r.startswith(("kararlar/danistay", ".git", "araclar")) or p.name == "README.md":
                continue
            try:
                s = p.read_text(encoding="utf-8")
            except Exception:
                continue
            if r.startswith("resmi-gazete/"):
                for m in bolumler(s):
                    isler.append((oncelik(m.group("ad"), r), r, "bolum", m.group("ad")))
                continue
            ad = (re.search(r"^ADI: (.*)$", s, re.M) or re.search(r"^# (.*)$", s, re.M))
            ad = ad.group(1) if ad else p.name
            if re.search(r"METİN ÇIKARILAMADI|OCR BEKLİYOR", s) and not s.startswith("OCR İLE") and "OCR İLE ÇEVRİLDİ" not in s:
                if pdf_adresi(s):
                    isler.append((oncelik(ad, r), r, "dosya", ad))
            elif r.startswith("cumhurbaskanligi/") and "OCR İLE ÇEVRİLDİ" not in s and re.match(r"KAYNAK: \S+\.pdf", s):
                govde = s.split("\n\n", 1)[1] if "\n\n" in s else ""
                if len(re.sub(r"\s", "", govde)) < 600:
                    isler.append((oncelik(ad, r), r, "dosya", ad))
    # aynı dosyadaki bölümler tek işte toplanır (dosya başına tek yazıcı)
    dosyalar = {}
    for o, r, tur, ad in isler:
        dosyalar.setdefault(r, [o, tur, 0])
        dosyalar[r][0] = min(dosyalar[r][0], o); dosyalar[r][2] += 1
    return sorted(((v[0], r, v[1], v[2]) for r, v in dosyalar.items()), key=lambda x: (x[0], x[1]), reverse=False)


def pdf_adresi(s):
    m = re.search(r"^PDF: (\S+)", s, re.M) or re.search(r"^KAYNAK: (\S+\.(?:pdf|jpe?g|png))", s, re.M | re.I) \
        or re.search(r"^--- EK \(sayfadaki bağlantı\): (\S+)", s, re.M)
    return m.group(1) if m else None


def tarih():
    return time.strftime("%d.%m.%Y")


def dosya_isle(r, tur, en_cok, bitis):
    p = KOK / r
    s = p.read_text(encoding="utf-8")
    cevrilen = hata = 0
    if tur == "bolum":
        parcalar, son = [], 0
        for m in bolumler(s):
            if time.time() > bitis:
                break
            url = m.group("url")
            try:
                metin, sayfa = ocr(getir(url), url, en_cok)
                yeni = NOT.format(sayfa=sayfa, tarih=tarih()) + "\n\n" + metin.strip() + "\n\n"
                cevrilen += 1
            except Exception as e:
                hata += 1
                if str(e) != "404":
                    continue
                yeni = "KAYNAKTA BULUNAMADI (404)\n\n"
            parcalar.append(s[son:m.start("govde")]); parcalar.append(yeni); son = m.end("govde")
        parcalar.append(s[son:])
        s2 = "".join(parcalar)
    else:
        url = pdf_adresi(s)
        try:
            veri = getir(url)
            metin, sayfa = ocr(veri, url, en_cok)
        except Exception:
            return 0, 1
        bas, _, govde = s.partition("\n\n")
        govde = re.sub(r"(?m)^(METİN ÇIKARILAMADI|PDF SHA-256:)[^\n]*\n?", "", govde).strip()
        sha = "" if "SHA-256" in bas else f"\nPDF SHA-256: {hashlib.sha256(veri).hexdigest()}"
        s2 = (bas + sha + "\n\n" + NOT.format(sayfa=sayfa, tarih=tarih()) + "\n\n" + metin.strip() + "\n"
              + (f"\n[OCR öncesi çıkan metin]\n{govde}\n" if govde else ""))
        cevrilen = 1
    if s2 != s:
        p.write_text(s2, encoding="utf-8")
    return cevrilen, hata


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sure", type=float, default=100, help="dakika")
    ap.add_argument("--is", type=int, default=2)
    ap.add_argument("--en-cok-sayfa", type=int, default=80)
    ap.add_argument("--yol", action="append")
    ap.add_argument("--say", action="store_true")
    ap.add_argument("--oncelikli", action="store_true")
    a = ap.parse_args()
    global ONCELIKLI
    ONCELIKLI = a.oncelikli
    t0 = time.time(); bitis = t0 + a.sure * 60
    isler = isleri_topla(a.yol)
    toplam = sum(x[3] for x in isler)
    if a.say:
        from collections import Counter
        print(json.dumps({"dosya": len(isler), "belge": toplam, "oncelik": dict(Counter(x[0] for x in isler))}, ensure_ascii=False)); return
    cev = hat = 0
    with cf.ThreadPoolExecutor(getattr(a, "is")) as ex:
        bekleyen = {}
        it = iter(isler)
        def besle():
            while len(bekleyen) < getattr(a, "is") * 2 and time.time() < bitis:
                x = next(it, None)
                if x is None:
                    return
                bekleyen[ex.submit(dosya_isle, x[1], x[2], getattr(a, "en_cok_sayfa"), bitis)] = x
        besle()
        while bekleyen:
            done, _ = cf.wait(list(bekleyen), return_when=cf.FIRST_COMPLETED)
            for f in done:
                bekleyen.pop(f)
                try:
                    c, h = f.result()
                except Exception:
                    c, h = 0, 1
                cev += c; hat += h
                if (cev + hat) % 100 == 0:
                    print(f"  çevrilen {cev}, hata {hat}, {int(time.time() - t0)} sn", file=sys.stderr, flush=True)
            besle()
    kalan = sum(x[3] for x in isleri_topla(a.yol))
    print(json.dumps({"cevrilen": cev, "hata": hat, "bekleyen": kalan, "sure_sn": int(time.time() - t0)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
