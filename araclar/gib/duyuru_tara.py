#!/usr/bin/env python3
"""GİB, SGK ve KGK duyurularını depoya ekler (yeniden çalıştırılabilir; var olanı atlar).

Kaynaklar ve çıktı klasörleri:
  gib   gib.gov.tr duyuru servisi (duyuru/listPublish; 1 mevzuat, 2 sistem, 3 sınav-kariyer, 4 diğer).
        2. türdekiler Dijital Vergi Dairesinden gelir; ekleri dijital.gib.gov.tr'den okunur.
        -> gib/duyurular/<yıl>/<tarih>-<kısa-ad>.md
  sgk   www.sgk.gov.tr/duyuru (tüm birimler)          -> sgk/duyurular/<yıl>/
  kgk   www.kgk.gov.tr Duyurular + Son Yayımlananlar  -> kilavuzlar/diger-kurumlar/kgk.gov.tr/duyurular/<yıl>/
Hazine ve Maliye Bakanlığı (hmb.gov.tr) sayfaları içeriği ms.hmb.gov.tr'den yüklediği için burada yoktur
(22.12.2026: bulut ortamının ağı bu sunucuya kapalı).

Ekler: PDF, Word ve HTML ekleri metne çevrilip duyurunun yanına "-ek1.md" olarak yazılır. Metin katmanı
olmayan PDF "OCR BEKLİYOR" notuyla yazılır, ardından Türkçe OCR yapılır (tesseract varsa). Depoda zaten
bulunan ek yinelenmez, yolu yazılır. Excel, arşiv ve görsel dosyalarının yalnızca bağlantısı yazılır.

Kişisel veri: sınav, atama, sıralama listelerinin ekleri ile satış, ihale ve ilanen tebliğ duyuruları alınmaz;
geçerli TCKN'ler ve "VKN" ibaresini izleyen numaralar maskelenir.

Kullanım:
  python3 araclar/gib/duyuru_tara.py guncelle                 # üç kaynak, yalnızca yeniler (günlük tarama)
  python3 araclar/gib/duyuru_tara.py tam --kaynak sgk         # bütün liste sayfaları
  python3 araclar/gib/duyuru_tara.py tam --kaynak kgk         # KGK: 1'den itibaren bütün içerik numaraları
  python3 araclar/gib/duyuru_tara.py ocr [--kaynak sgk]       # yalnızca bekleyen OCR işleri
  python3 araclar/gib/duyuru_tara.py dizin                    # yalnızca README dizinleri
Son satır JSON özettir. Durum <klasör>/_durum.json dosyasındadır. Gereken: beautifulsoup4, poppler (pdftotext),
isteğe bağlı tesseract-ocr-tur ve LibreOffice (eski .doc).
"""
import argparse, base64, collections, concurrent.futures as cf, csv, hashlib, html as htmlmod, json, os, pathlib
import re, subprocess, sys, tempfile, threading, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

from bs4 import BeautifulSoup

BURASI = pathlib.Path(__file__).resolve().parent
DEPO = BURASI.parents[1]
sys.path[:0] = [str(BURASI), str(BURASI.parent / "donustur")]
from envanter import anahtar  # noqa: E402
from gib_tara import metne, slug  # noqa: E402

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
BUGUN = datetime.now(timezone.utc).strftime("%Y-%m-%d")
KLASOR = {"gib": DEPO / "gib/duyurular", "sgk": DEPO / "sgk/duyurular",
          "kgk": DEPO / "kilavuzlar/diger-kurumlar/kgk.gov.tr/duyurular"}
KURUM = {"gib": "Gelir İdaresi Başkanlığı (GİB)", "sgk": "Sosyal Güvenlik Kurumu (SGK)",
         "kgk": "Kamu Gözetimi, Muhasebe ve Denetim Standartları Kurumu (KGK)"}
GIB = "https://gib.gov.tr/api/gibportal/duyuru/listPublish"
CDN = "https://cdn.gib.gov.tr/api/gibportal-file/file/getFile?objectKey="
DIJITAL = "https://dijital.gib.gov.tr/apigateway/notice/duyuru/"
GIB_TUR = {1: "mevzuat", 2: "sistem-uygulama", 3: "sinav-kariyer", 4: "diger"}
AYLAR = {a: i for i, a in enumerate(["oca", "şub", "mar", "nis", "may", "haz", "tem", "ağu", "eyl", "eki", "kas", "ara"], 1)}
EN_BUYUK_EK = 25 * 2**20
EN_UZUN_METIN = 1_500_000
OCR_SAYFA = 60
# Kişi adı listesi içerebilecek duyurular: ekleri alınmaz, uzun gövde kesilir
KISISEL = re.compile(r"s[ıi]nav|m[üu]lakat|aday|atama|atanma|yerle[şs]tir|as[iı]l ve yedek|kazanan|ba[şs]ar[ıi]l[ıi] olan|"
                     r"rekortmen|s[ıi]ralama|ilk (100|y[üu]z|1000)|en [çc]ok vergi|personel al[ıi]m|naklen|m[üu]naklen|"
                     r"y[üu]kselme|unvan de[ğg]i[şs]|g[öo]reve ba[şs]la|kura |ba[şs]sa[ğg]l[ıi][ğg]|borçlu(lar)?[ıi]? liste", re.I)
SINAV_ILANI = re.compile(r"ilan[ıi]?\b|tarih|takvim|ba[şs]vuru|yap[ıi]lacak|a[çc][ıi]kland[ıi]", re.I)
SONUC = re.compile(r"sonu[çc]|aday|liste|kazanan|ba[şs]ar[ıi]l[ıi]|yedek|yerle[şs]|m[üu]lakat|s[öo]zl[üu]|atama|giri[şs] yer", re.I)
# Satış, ihale ve kişiye tebliğ ilanları: hiç alınmaz
ILAN = re.compile(r"sat[ıi][şs][ıi]? (ihale )?ilan|sat[ıi][şs] ihale|ihale ilan|ihalesi\b|kiralama ilan|icra sat[ıi][şs]|"
                  r"ilanen tebli[ğg](?!.*(tutar|s[ıi]n[ıi]r|had|usul|parasal))", re.I)
EK_METIN = {"pdf", "doc", "docx", "rtf", "htm", "html"}
OCR_BEKLIYOR = "METİN ÇIKARILAMADI — OCR BEKLİYOR"


# ---------------------------------------------------------------- ağ
class Ag:
    """Her sunucuya saniyede en çok bir istek başlatır (ARA); koşut iş parçacıkları aynı sırayı paylaşır."""
    ARA = 1.0
    IS = 3
    sira = {}
    kilit = threading.Lock()

    @classmethod
    def bekle(cls, sunucu):
        with cls.kilit:
            an = max(time.time(), cls.sira.get(sunucu, 0) + cls.ARA)
            cls.sira[sunucu] = an
        time.sleep(max(0, an - time.time()))

    @classmethod
    def toplu(cls, urller):
        """Adresleri koşut okur; sırayla (veri | hata) verir."""
        def tek(u):
            try:
                return cls.getir(u)
            except Exception as e:
                return e
        with cf.ThreadPoolExecutor(cls.IS) as h:
            yield from h.map(tek, urller)

    @classmethod
    def getir(cls, url, veri=None, deneme=4):
        sunucu = urllib.parse.urlsplit(url).netloc
        url = urllib.parse.quote(url, safe="%/:=&?~#+!$,;'@()*[]")
        hata = None
        for t in range(deneme):
            cls.bekle(sunucu)
            try:
                b = {"User-Agent": UA, "Accept-Language": "tr-TR"}
                if veri is not None:
                    b["Content-Type"] = "application/json"
                r = urllib.request.Request(url, headers=b, data=json.dumps(veri).encode() if veri is not None else None)
                with urllib.request.urlopen(r, timeout=90) as y:
                    if int(y.headers.get("Content-Length") or 0) > EN_BUYUK_EK:
                        raise RuntimeError("dosya çok büyük")
                    return y.read()
            except urllib.error.HTTPError as e:
                hata = e
                if e.code in (400, 401, 403, 404, 410):
                    break
            except RuntimeError:
                raise
            except Exception as e:
                hata = e
            time.sleep(3 * (t + 1))
        raise RuntimeError(f"{hata}"[:150])


# ---------------------------------------------------------------- yardımcılar
def tckn_mi(s):
    if s[0] == "0" or len(set(s)) == 1:
        return False
    d = [int(c) for c in s]
    return (sum(d[0:9:2]) * 7 - sum(d[1:8:2])) % 10 == d[9] and sum(d[:10]) % 10 == d[10]


def maskele(t):
    t = re.sub(r"(?<![\d.,/])\d{11}(?![\d/]|[.,]\d)", lambda m: "[TCKN maskelendi]" if tckn_mi(m.group()) else m.group(), t)
    return re.sub(r"((?:VKN|Vergi (?:Kimlik )?(?:No|Numaras[ıi]))\W{0,6})\d{10}(?!\d)", r"\1[VKN maskelendi]", t, flags=re.I)


def temiz(s):
    return re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def uzanti(ad):
    m = re.search(r"\.([A-Za-z]{3,4})$", ad.strip())
    return m.group(1).lower() if m else ""


def tj(s):
    return json.dumps(s, ensure_ascii=False)


def coz(veri):
    for k in ("utf-8", "cp1254"):
        try:
            return veri.decode(k)
        except UnicodeDecodeError:
            pass
    return veri.decode("utf-8", "replace")


def kisisel_mi(baslik):
    """Kişi listesi olasılığı; salt sınav ilanı, tarih ve başvuru duyuruları kişisel sayılmaz."""
    return bool(KISISEL.search(baslik)) and not (SINAV_ILANI.search(baslik) and not SONUC.search(baslik))


class Durum:
    """<klasör>/_durum.json: duyuru kimliği -> dosya; ek anahtarı -> dosya."""

    def __init__(self, k):
        self.k, self.kok = k, KLASOR[k]
        self.yol = self.kok / "_durum.json"
        v = json.loads(self.yol.read_text(encoding="utf-8")) if self.yol.exists() else {}
        self.duyuru, self.ek = v.get("duyuru", {}), v.get("ek", {})
        self.dosyalar = {p.relative_to(self.kok).as_posix() for p in self.kok.rglob("*.md")} if self.kok.exists() else set()
        self.yeni, self.ekler, self.hatalar, self.n, self.bayt = [], 0, [], 0, 0

    def kaydet(self):
        self.kok.mkdir(parents=True, exist_ok=True)
        t = self.yol.with_suffix(".tmp")
        t.write_text(json.dumps({"son_tarama": BUGUN, "duyuru": dict(sorted(self.duyuru.items())),
                                 "ek": dict(sorted(self.ek.items()))}, ensure_ascii=False, indent=0), encoding="utf-8")
        t.replace(self.yol)

    def ad_al(self, tarih, baslik):
        taban = f"{tarih[:4] or 'tarihsiz'}/{tarih or 'tarihsiz'}-{slug(baslik, 60)}"
        ad, i = taban, 1
        while f"{ad}.md" in self.dosyalar:
            i += 1
            ad = f"{taban}-{i}"
        self.dosyalar.add(f"{ad}.md")
        return f"{ad}.md"

    def yaz(self, r, metin):
        p = self.kok / r
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(metin, encoding="utf-8")
        self.bayt += len(metin.encode())


def depodaki_ekler():
    """GİB dosya anahtarı (küçük harf) -> depodaki dosya."""
    h = {}
    for kok in ("kilavuzlar", "gib/uluslararasi", "tebligler/3568-gt-49"):
        for p in (DEPO / kok).rglob("*.md"):
            bas = p.open(encoding="utf-8", errors="ignore").read(3000)
            for m in re.finditer(r"objectKey=([^\"\s\])>,]+)", bas.split("\n---", 1)[0]):
                h.setdefault(anahtar(m.group(1)).lower(), p.relative_to(DEPO).as_posix())
    kopya = DEPO / "gib/_envanter/depodaki_kopyalar.csv"
    if kopya.exists():
        for r in csv.DictReader(kopya.open(encoding="utf-8")):
            if r["depodaki_dosya"] and (DEPO / r["depodaki_dosya"]).exists():
                h.setdefault(anahtar(r["anahtar"]).lower(), r["depodaki_dosya"])
    return h


# ---------------------------------------------------------------- ek dönüştürme
def ocr(veri, sayfa_sinir=OCR_SAYFA):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "a.pdf")
        pathlib.Path(f).write_bytes(veri)
        bilgi = subprocess.run(["pdfinfo", f], capture_output=True, text=True, errors="replace").stdout
        toplam = int((re.search(r"Pages:\s+(\d+)", bilgi) or [0, 1])[1])
        parca = []
        for i in range(1, min(toplam, sayfa_sinir) + 1):
            subprocess.run(["pdftoppm", "-r", "200", "-gray", "-png", "-singlefile", "-f", str(i), "-l", str(i), f, f"{d}/s"],
                           check=True, capture_output=True, timeout=120)
            o = subprocess.run(["tesseract", f"{d}/s.png", "-", "-l", "tur"], capture_output=True, timeout=300,
                               env=dict(os.environ, OMP_THREAD_LIMIT="1"))
            parca.append(f"[Sayfa {i}]\n" + o.stdout.decode("utf-8", "replace").strip())
        if toplam > sayfa_sinir:
            parca.append(f"[OCR {sayfa_sinir}. sayfada kesildi; belge {toplam} sayfa. Devamı için kaynağa bakınız.]")
        return "\n\n".join(parca), toplam


def ek_metin(veri, uz):
    """(metin, yöntem) döndürür; metin katmanı yoksa (None, 'ocr')."""
    if veri[:5] == b"%PDF-" or b"%PDF-" in veri[:1024]:
        with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
            f.write(veri)
            f.flush()
            t = subprocess.run(["pdftotext", "-layout", f.name, "-"], capture_output=True, timeout=180).stdout.decode("utf-8", "replace")
        sayfa = max(1, t.count("\f"))
        harf = len(re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]", t))
        if harf < 60 * sayfa or t.count("\ufffd") > 20:
            return None, "ocr"
        t = re.sub(r"[ \t]{3,}", "   ", t.replace("\f", "\n\n"))
        return re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+\n", "\n", t)).strip(), "pdftotext"
    if veri[:4] == b"PK\x03\x04" or veri[:4] == b"\xd0\xcf\x11\xe0" or uz in ("doc", "docx", "rtf"):
        from office_md import cevir
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "a." + (uz if uz in ("doc", "docx", "rtf") else "docx" if veri[:2] == b"PK" else "doc"))
            pathlib.Path(f).write_bytes(veri)
            c = cevir(pathlib.Path(f))
            return (c[0] if isinstance(c, tuple) else c).strip(), "office_md"
    if uz in ("htm", "html"):
        return metne(coz(veri)), "html"
    raise RuntimeError("tanınmayan biçim")


class Ekler:
    def __init__(self, d, gecici):
        self.d, self.gecici = d, pathlib.Path(gecici)
        self.gecici.mkdir(parents=True, exist_ok=True)
        self.depo = depodaki_ekler() if d.k == "gib" else {}

    def ham(self, k):
        return self.gecici / hashlib.md5(k.encode()).hexdigest()

    def indir(self, k, url):
        h = self.ham(k)
        if h.exists():
            return h.read_bytes()
        v = Ag.getir(url)
        if "/duyuru/export?" in url:
            v = base64.b64decode(json.loads(v)["file"])
        h.write_bytes(v)
        return v

    def isle(self, ekler, duyuru_yolu, baslik, tarih, kisisel):
        """ekler: [(anahtar, ad, url)]. Duyuru dosyasına yazılacak Markdown satırlarını döndürür."""
        satir, sira = [], 0
        alinacak = [(k, url) for k, ad, url in ekler if k.lower() not in self.depo and k not in self.d.ek and not kisisel
                    and not kisisel_mi(ad) and not ILAN.search(ad) and (uzanti(ad) or uzanti(k)) in EK_METIN]
        if len(alinacak) > 1:  # önbelleğe koşut indirme; hatalar aşağıda yeniden denenip kaydedilir
            def on(x):
                try:
                    self.indir(*x)
                except Exception:
                    pass
            with cf.ThreadPoolExecutor(Ag.IS) as h:
                list(h.map(on, alinacak))
        for k, ad, url in ekler:
            uz = uzanti(ad) or uzanti(k)
            bag = f"[{ad or k.rsplit('/', 1)[-1]}](<{url}>)"
            var = self.d.ek.get(k)
            if k.lower() in self.depo:
                goreli = os.path.relpath(DEPO / self.depo[k.lower()], (self.d.kok / duyuru_yolu).parent)
                satir.append(f"- {bag} — metni depoda: [{self.depo[k.lower()]}](<{goreli}>)")
                continue
            if var and var.endswith(".md"):
                satir.append(f"- {bag} — metni: [{var}](<{os.path.relpath(var, os.path.dirname(duyuru_yolu))}>)")
                continue
            if kisisel or kisisel_mi(ad) or ILAN.search(ad):
                satir.append(f"- {bag} — kişi veya mükellef bilgisi içerebileceği için alınmadı")
                continue
            if uz not in EK_METIN:
                satir.append(f"- {bag}")
                continue
            try:
                veri = self.indir(k, url)
                metin, yontem = ek_metin(veri, uz)
                if metin is not None and len(metin) < 40:
                    raise RuntimeError("boş metin")
                if metin and len(metin) > EN_UZUN_METIN:
                    raise RuntimeError("metin çok uzun")
            except Exception as e:
                self.d.ek[k] = f"hata: {e}"[:120]
                self.d.hatalar.append((k, str(e)[:100]))
                satir.append(f"- {bag} — metne çevrilemedi ({str(e)[:60]})")
                continue
            sira += 1
            r = duyuru_yolu[:-3] + f"-ek{sira}.md"
            while r in self.d.dosyalar:
                sira += 1
                r = duyuru_yolu[:-3] + f"-ek{sira}.md"
            self.d.dosyalar.add(r)
            self.d.yaz(r, "\n".join([
                "---", "tur: Duyuru eki", f"baslik: {tj(ad or k)}", f"duyuru: {tj(baslik)}", f"tarih: {tarih}",
                f"kaynak: {url}", f"sha256: {hashlib.sha256(veri).hexdigest()}", f"yontem: {yontem}", f"alindi: {BUGUN}",
                "---", "", f"# {ad or k}", "", maskele(metin) if metin else OCR_BEKLIYOR, ""]))
            self.d.ek[k] = r
            self.d.ekler += 1
            satir.append(f"- {bag} — metni: [{os.path.basename(r)}](<{os.path.basename(r)}>)")
        return satir


def duyuru_yaz(d, eklr, kimlik, tur, baslik, tarih, kaynak, govde, ekler, ek_alan=(), ozet=""):
    """Tek duyuruyu yazar. Var olan kayıt yalnızca içeriği (ozet) değiştiyse yenilenir."""
    eski = d.duyuru.get(kimlik)
    if eski and (not ozet or eski.get("ozet") == ozet):
        return False
    baslik = temiz(baslik)[:400]
    if ILAN.search(baslik):
        d.duyuru[kimlik] = {"atlandi": "satış/ihale/ilanen tebliğ", "tarih": tarih, "baslik": maskele(baslik), "ozet": ozet}
        return False
    kisisel = kisisel_mi(baslik) or "sinav-kariyer" in str(ek_alan)
    r = (eski or {}).get("dosya") or d.ad_al(tarih, baslik)
    if kisisel and len(govde) > 6000:
        govde = "_(Metin kişi listesi içerebileceği için alınmadı; kaynak bağlantısına bakınız.)_"
    ek_satir = eklr.isle(ekler, r, baslik, tarih, kisisel)
    d.yaz(r, maskele("\n".join(
        ["---", f"tur: {tur}", f"kurum: {KURUM[d.k]}"] + [f"{a}: {v}" for a, v in ek_alan]
        + [f"baslik: {tj(baslik)}", f"tarih: {tarih}", f"kaynak: {kaynak}", f"alindi: {BUGUN}", "---", "", f"# {baslik}", "",
           govde.strip() or "_(Duyurunun metni yok; eklere bakınız.)_", ""]
        + (["## Ekler", ""] + ek_satir + [""] if ek_satir else []))))
    d.duyuru[kimlik] = {"dosya": r, "tarih": tarih, "ozet": ozet}
    d.yeni.append((tarih, baslik, r))
    d.n += 1
    if d.n % 25 == 0:
        d.kaydet()
        print(f"{d.k}: {d.n} duyuru, {d.ekler} ek, {d.bayt / 2**20:.1f} MB ({tarih})", flush=True)
    return True


# ---------------------------------------------------------------- kaynaklar
class Doldu(Exception):
    pass


def sinir_bak(d, a):
    if d.bayt > a.en_cok_mb * 2**20:
        raise Doldu(f"{a.en_cok_mb} MB sınırı aşıldı")


def gib(d, eklr, a):
    for tip in GIB_TUR:
        sayfa = 0
        while True:
            rc = json.loads(Ag.getir(f"{GIB}?page={sayfa}&size=1000&sortFieldName=startdate&sortType=DESC",
                                     {"type": tip, "ilkodu": "UNIVERSAL"}))["resultContainer"]
            for x in rc.get("content") or []:
                sinir_bak(d, a)
                gib_kayit(d, eklr, tip, x)
            sayfa += 1
            if rc.get("last", True) or sayfa > 30:
                break


def gib_kayit(d, eklr, tip, x):
    ham = x.get("description") or ""
    dj = (x.get("url") or "").split("#0/")[-1] if "dijital.gib.gov.tr/duyurular#0/" in (x.get("url") or "") else ""
    kimlik = f"dijital-{dj}" if dj else str(x["id"])
    ozet = hashlib.sha1((str(x.get("title")) + ham + str(x.get("fileNames"))).encode()).hexdigest()[:10]
    if d.duyuru.get(kimlik, {}).get("ozet") == ozet:
        return
    ekler, gorulen = [], set()

    def ekle(k, ad, url):
        if k and k not in gorulen:
            gorulen.add(k)
            ekler.append((k, ad, url))

    for f in x.get("fileNames") or []:
        ekle(anahtar(f), f.rsplit("/", 1)[-1], CDN + f)
    soup = BeautifulSoup(ham, "html.parser")
    for e in soup.find_all(["a", "img"]):
        u = e.get("href") or e.get("src") or ""
        if "objectKey=" in u:
            k = anahtar(u.split("objectKey=", 1)[1])
            ekle(k, k.rsplit("/", 1)[-1], CDN + k)
    if dj:
        try:
            det = json.loads(Ag.getir(f"{DIJITAL}duyuru-detay-getir?duyuruId={dj}"))
            for f in det.get("ekler") or []:
                k = f["dosyaKey"]
                ad = f["dosyaAdi"] + ("" if uzanti(f["dosyaAdi"]) else "." + (f.get("dosyaUzantisi") or ""))
                ekle("dijital:" + k, ad, f"{DIJITAL}export?key={urllib.parse.quote(k)}")
        except Exception as e:
            d.hatalar.append((kimlik, str(e)[:100]))
    tarih = (x.get("startdate") or x.get("ts") or "")[:10]
    baslik = temiz(x.get("title"))
    kaynak = x.get("url") if dj else f"https://gib.gov.tr/duyuru-arsivi/{GIB_TUR[tip]}/{x.get('slug') or x['id']}"
    tur = "Basın Açıklaması" if re.search(r"bas[ıi]n (a[çc][ıi]klama|duyuru|b[üu]lten)", baslik, re.I) else "Duyuru"
    duyuru_yaz(d, eklr, kimlik, tur, baslik, tarih, kaynak, metne(ham), ekler,
               [("gib_id", x.get("id") or dj), ("kategori", GIB_TUR[tip])], ozet)


def tarih_coz(gun, ay, yil):
    return f"{yil}-{AYLAR.get(ay.strip().lower().replace('i̇', 'i')[:3], 0):02d}-{int(gun):02d}"


def sgk(d, eklr, a):
    kok, sayfa = "https://www.sgk.gov.tr", 0
    while True:
        s = BeautifulSoup(Ag.getir(f"{kok}/duyuru/index/TumBirimler?page={sayfa}"), "html.parser")
        kartlar = s.select("a.announcement-card")
        yeni = 0
        okunacak = [k["href"] for k in kartlar if k["href"].rsplit("/", 1)[-1] not in d.duyuru
                    and not ILAN.search(temiz(k.select_one(".announcement-title").get_text()))]
        ayrinti = dict(zip(okunacak, Ag.toplu([kok + u for u in okunacak])))
        for k in kartlar:
            sinir_bak(d, a)
            kimlik = k["href"].rsplit("/", 1)[-1]
            if kimlik in d.duyuru:
                continue
            yeni += 1
            g = lambda c: k.select_one(c).get_text(strip=True)
            tarih = tarih_coz(g(".date-day"), g(".date-month"), g(".date-year"))
            baslik, birim = temiz(g(".announcement-title")), temiz(g(".announcement-link"))
            url = kok + k["href"]
            if ILAN.search(baslik):
                duyuru_yaz(d, eklr, kimlik, "Duyuru", baslik, tarih, url, "", [])
                continue
            try:
                if isinstance(ayrinti[k["href"]], Exception):
                    raise ayrinti[k["href"]]
                ic = BeautifulSoup(ayrinti[k["href"]], "html.parser").select_one("div.announcement-detail-title").parent
            except Exception as e:
                d.hatalar.append((kimlik, str(e)[:100]))
                continue
            tam = ic.select_one("h1")
            govde = ic.select_one("div.speak-area")
            ekler = []
            for b in ic.select("div.document-item"):
                u = urllib.parse.urljoin(kok, b.select_one("a[href]")["href"])
                ekler.append((u.split("f=", 1)[-1].split("&")[0], temiz(b.select_one("span").get_text()), u))
            for b in (govde.select("a[href]") if govde else []):
                u = urllib.parse.urljoin(kok, b["href"].strip())
                if urllib.parse.urlsplit(u).netloc.endswith("sgk.gov.tr") and ("DownloadFile" in u or uzanti(u) in EK_METIN - {"htm", "html"}):
                    ekler.append((u.split("f=", 1)[-1].split("&")[0], urllib.parse.unquote(temiz(b.get_text()) or u.rsplit("/", 1)[-1]), u))
            duyuru_yaz(d, eklr, kimlik, "Duyuru", tam.get_text() if tam else baslik, tarih, url,
                       metne(str(govde)) if govde else "", ekler, [("birim", tj(birim))])
        sayfa += 1
        sonlar = [int(x) for x in re.findall(r"TumBirimler\?page=(\d+)", str(s))]
        if not kartlar or sayfa > max(sonlar or [0]) or (a.kip == "guncelle" and not yeni):
            break


def kgk(d, eklr, a):
    kok = "https://www.kgk.gov.tr"
    basliklar = {}
    for liste in ("1/0/Duyurular-", "2/0/Son-Yayımlananlar"):
        s = BeautifulSoup(Ag.getir(f"{kok}/Assignments/{liste}"), "html.parser")
        for o in s.select("div.v2-announcement-item"):
            b = o.select_one(".v2-anouncement-item-title a[href]")
            if not b:
                continue
            g = lambda c: o.select_one(f".v2-anouncement-item-date-{c}").get_text(strip=True)
            tarih, u = tarih_coz(g("day"), g("month"), g("year")), b["href"].strip()
            m = re.search(r"ContentAssignmentDetail/(\d+)", u)
            if m:
                basliklar[int(m.group(1))] = (temiz(b.get_text()), tarih)
            elif uzanti(u) == "pdf" and "BankaHesap" not in u:
                url = urllib.parse.urljoin(kok, u)
                k = urllib.parse.unquote(urllib.parse.urlsplit(url).path)
                duyuru_yaz(d, eklr, k, "Duyuru", b.get_text(), tarih, url, "", [(k, k.rsplit("/", 1)[-1], url)])
    bilinen = [int(k) for k in d.duyuru if k.isdigit()]
    ust = max(list(basliklar) + bilinen + [0])
    # Liste sayfaları yalnızca son kayıtları gösterir; eskiler içerik numarasıyla okunur
    aralik = range(1, ust + 15) if a.kip == "tam" else sorted(set(basliklar) | set(range(max(bilinen + [ust - 40]) + 1, ust + 15)))
    aralik = [no for no in aralik if str(no) not in d.duyuru and no >= a.kgk_bas]
    for no, sayfa in zip(aralik, Ag.toplu([f"{kok}/ContentAssignmentDetail/{no}/-" for no in aralik])):
        sinir_bak(d, a)
        url = f"{kok}/ContentAssignmentDetail/{no}/"
        try:
            if isinstance(sayfa, Exception):
                raise sayfa
            ic = BeautifulSoup(sayfa, "html.parser").select_one("div.v2-page-content")
        except Exception as e:
            d.hatalar.append((str(no), str(e)[:100]))
            continue
        z = re.search(r"Eklenme Tarihi:\s*(\d+)\.(\d+)\.(\d{4})", ic.get_text() if ic else "")
        if not z:
            continue
        ekler = []
        for b in ic.select("a[href]"):
            u = urllib.parse.urljoin(kok, b["href"].strip())
            if urllib.parse.urlsplit(u).netloc.endswith("kgk.gov.tr") and uzanti(u) in EK_METIN | {"xls", "xlsx", "zip"} and "/Error" not in u:
                k = urllib.parse.unquote(urllib.parse.urlsplit(u).path)
                if k not in [e[0] for e in ekler]:
                    ekler.append((k, k.rsplit("/", 1)[-1], u))
        for b in ic.select("a[href]"):  # paylaşım düğmeleri
            if b["href"].strip() == "#" or re.search(r"facebook\.com/share|twitter\.com/share|plus\.google|linkedin\.com/share|whatsapp|^javascript|^mailto:\?", b["href"]):
                b.decompose()
        govde = re.sub(r"(?s)^.*?\n?Paylaş\s*", "", metne(str(ic)), count=1)
        tarih = f"{z[3]}-{int(z[2]):02d}-{int(z[1]):02d}"
        baslik, tarih = basliklar.get(no, (None, tarih))
        if not baslik:
            konu = re.search(r"KONU\s*:?\s*([^\n]{8,300})", govde, re.I)
            satirlar = [x.strip() for x in govde.split("\n") if len(x.strip()) > 14 and not re.match(r"(Tarih|Say[ıi])\s*:", x.strip())]
            baslik = konu.group(1) if konu else (satirlar[0][:160] if satirlar else f"KGK duyurusu {no}")
        duyuru_yaz(d, eklr, str(no), "Duyuru", baslik, tarih, url, govde, ekler, [("kgk_no", no)])


# ---------------------------------------------------------------- OCR ve dizin
def ocr_yap(d, eklr, is_sayisi=3, sure=0):
    """Bekleyen ekleri OCR ile çevirir; (çevrilen, kalan) döndürür."""
    try:
        if "tur" not in subprocess.run(["tesseract", "--list-langs"], capture_output=True, text=True).stdout.split():
            raise FileNotFoundError
    except FileNotFoundError:
        print("uyarı: tesseract Türkçe yok; OCR atlandı")
        return 0, sum(OCR_BEKLIYOR in p.read_text(encoding="utf-8") for p in d.kok.rglob("*-ek*.md"))
    ters = {v: k for k, v in d.ek.items() if v.endswith(".md")}
    isler = [r for r in sorted(ters, reverse=True) if (d.kok / r).exists() and OCR_BEKLIYOR in (d.kok / r).read_text(encoding="utf-8")]
    bas, tamam = time.time(), 0

    def tek(r):
        if sure and time.time() - bas > sure:
            return None
        p = d.kok / r
        s = p.read_text(encoding="utf-8")
        try:
            metin, sayfa = ocr(eklr.indir(ters[r], re.search(r"\nkaynak: (.*)", s)[1]))
        except Exception as e:
            return f"{r}: {str(e)[:100]}"
        if len(re.findall(r"\w", metin)) < 40:
            return f"{r}: OCR boş sonuç verdi"
        s = s.replace("yontem: ocr", "yontem: OCR (Tesseract, Türkçe)").replace(
            OCR_BEKLIYOR, f"_OCR İLE ÇEVRİLDİ (Tesseract, Türkçe; {sayfa} sayfa; {BUGUN}). Rakam ve tarihleri kaynaktan teyit ediniz._\n\n"
            + maskele(metin))
        p.write_text(s, encoding="utf-8")
        return True

    with cf.ThreadPoolExecutor(is_sayisi) as h:
        for i, c in enumerate(h.map(tek, isler), 1):
            if c is True:
                tamam += 1
            elif c:
                d.hatalar.append(("ocr", c))
            if i % 50 == 0:
                print(f"{d.k}: OCR {i}/{len(isler)}", flush=True)
    return tamam, len(isler) - tamam


def dizin_yaz(d):
    if not d.kok.exists():
        return
    yillar = collections.defaultdict(list)
    for v in d.duyuru.values():
        if v.get("dosya") and (d.kok / v["dosya"]).exists():
            b = re.search(r"\nbaslik: (.*)", (d.kok / v["dosya"]).open(encoding="utf-8").read(2500))
            yillar[v["tarih"][:4]].append((v["tarih"], json.loads(b[1]) if b else v["dosya"], v["dosya"]))
    atlanan = sum(1 for v in d.duyuru.values() if v.get("atlandi"))
    s = [f"# {KURUM[d.k]} duyuruları ({sum(map(len, yillar.values()))} kayıt)", "",
         "Bu dizini `araclar/gib/duyuru_tara.py` üretir; elle değiştirmeyiniz. En yeni üsttedir.", "",
         f"Kişi veya mükellef bilgisi içerebilecek {atlanan} satış, ihale ve ilanen tebliğ duyurusu alınmamıştır.", "",
         "| Yıl | Kayıt |", "|---|---|"]
    s += [f"| [{y}](#{y}) | {len(yillar[y])} |" for y in sorted(yillar, reverse=True)]
    for y in sorted(yillar, reverse=True):
        s += ["", f"## {y}", "", "| Tarih | Başlık |", "|---|---|"]
        s += [f"| {t} | [{re.sub(r'([\\[\\]|])', ' ', b)}]({f}) |" for t, b, f in sorted(yillar[y], reverse=True)]
    (d.kok / "README.md").write_text("\n".join(s) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kip", choices=["guncelle", "tam", "ocr", "dizin"])
    ap.add_argument("--kaynak", choices=list(KLASOR), action="append", help="varsayılan: hepsi")
    ap.add_argument("--en-cok-mb", type=float, default=150, help="kaynak başına yeni metin sınırı")
    ap.add_argument("--gecici", default=os.path.join(tempfile.gettempdir(), "duyuru-ham"), help="ham dosya klasörü (depoya girmez)")
    ap.add_argument("--kgk-bas", type=int, default=0, help="KGK tam taramada başlangıç numarası")
    ap.add_argument("--ocr-yok", action="store_true")
    ap.add_argument("--ocr-is", type=int, default=3)
    ap.add_argument("--ocr-sure", type=int, default=0, help="OCR için en çok saniye (0: sınırsız)")
    a = ap.parse_args()
    ozet = {}
    for k in a.kaynak or list(KLASOR):
        d = Durum(k)
        eklr = Ekler(d, a.gecici)
        o = ozet[k] = {}
        try:
            if a.kip in ("guncelle", "tam"):
                {"gib": gib, "sgk": sgk, "kgk": kgk}[k](d, eklr, a)
        except Exception as e:  # bir sitenin kapalı olması ötekileri durdurmasın
            o["durdu"] = str(e)[:200]
        finally:
            if a.kip != "dizin":
                d.kaydet()
        if a.kip != "dizin" and not a.ocr_yok:
            o["ocr"], o["ocr_bekleyen"] = ocr_yap(d, eklr, a.ocr_is, a.ocr_sure)
        dizin_yaz(d)
        o.update(yeni=d.n, ek=d.ekler, mb=round(d.bayt / 2**20, 1), hata=len(d.hatalar), hatalar=d.hatalar[:10],
                 liste=[x[:2] for x in d.yeni[:30]])
    print(json.dumps(ozet, ensure_ascii=False))


if __name__ == "__main__":
    main()
