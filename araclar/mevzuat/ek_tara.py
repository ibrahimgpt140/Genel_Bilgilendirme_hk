#!/usr/bin/env python3
"""mevzuat.gov.tr belgelerindeki "tıklayınız" / "Ek" bağlantılarını indirip metne çevirir.

Belgenin sitedeki HTML'inde yer alan ve www.mevzuat.gov.tr ile www.resmigazete.gov.tr altındaki ek dosyalar
(pdf, doc, docx, rtf, xls, xlsx, htm, zip, rar) indirilir; metinleri belgenin yanındaki
`ekler/<no>-ek-<sıra>-<kısa-ad>.txt` dosyasına yazılır. Asıl dosyalar depoya konmaz; başlıkta kaynak adresi ve
SHA-256 değeri bulunur. Metin katmanı olmayan PDF'ler süre sınırı içinde OCR ile çevrilir.

Yeniden çalıştırılabilir: taranan belgeler `_ek_durum.json` dosyasında tutulur. Belge, ALINMA satırı değişmedikçe
(yani metni güncellenmedikçe) yeniden taranmaz; dosyası bulunan ek yeniden indirilmez. Hata veren veya OCR bekleyen
ekler sonraki çalıştırmada yeniden denenir.

Kullanım
  python3 araclar/mevzuat/ek_tara.py                      # taranmamış belgeler
  python3 araclar/mevzuat/ek_tara.py --sinir 20           # en çok 20 belge (deneme)
  python3 araclar/mevzuat/ek_tara.py --no 20083,22698     # yalnızca bu mevzuat numaraları
  python3 araclar/mevzuat/ek_tara.py --sure 100           # tarama en çok 100 dakika
  python3 araclar/mevzuat/ek_tara.py --ocr-dk 30          # OCR için en çok 30 dakika (0: OCR yapma)
  python3 araclar/mevzuat/ek_tara.py --yeniden            # durum dosyasına bakmadan bağlantıları yeniden oku
Son satır JSON özet. Gereken: requests, beautifulsoup4, markitdown, openpyxl, xlrd, LibreOffice, poppler,
tesseract (tur, eng); rar ve zip arşivleri için unar; yedek olarak antiword.

Site notları (22.12.2026): bağlantılar sayfada göreli yazılıdır ("9.5.20083-ek.pdf"); gerçek adresleri
/mevzuatmetin/yonetmelik/ veya /mevzuatmetin/ altındadır. Bulunmayan dosya 404 yerine 200 kodlu
/Anasayfa/ErrorPage sayfasına yönlenir; bu durumda ekler belgenin Resmî Gazete sayfasından tamamlanır. İsteklerin yaklaşık altıda biri yanıtsız kalır, yinelenir.
"""
import argparse, concurrent.futures as cf, datetime, hashlib, heapq, json, multiprocessing, os, pathlib, re, shutil, signal
import subprocess, sys, tempfile, threading, time, urllib.parse, zipfile

import requests
from bs4 import BeautifulSoup

KOK = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(KOK / "araclar" / "mevzuat"), str(KOK / "araclar" / "donustur")]
from mevzuat_tara import harf_say, html_metin, iframe_url, metin_zayif, norm, pdf_metin, slug  # noqa: E402

DURUM = pathlib.Path(__file__).with_name("_ek_durum.json")
KLASORLER = ["tebligler/tum", "tebligler/ilgili", "tebligler/genel-tebligler", "yonetmelikler/tum", "yonetmelikler/ilgili",
             "kanunlar/khk", "kanunlar/mulga"]
KAYNAK_RE = re.compile(r"^KAYNAK: https://www\.mevzuat\.gov\.tr/mevzuat\?MevzuatNo=([^&\s]+)&MevzuatTur=(\d+)&MevzuatTertip=(\d+)")
UZANTI = {".pdf", ".doc", ".docx", ".rtf", ".xls", ".xlsx", ".htm", ".html", ".zip", ".rar", ".ppt", ".pptx"}
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
ARALIK = 1.2                      # aynı siteye iki istek arasındaki en kısa süre (sn)
EN_BUYUK = 50 * 1024 * 1024       # tek metin dosyası sınırı (bayt)
BUGUN = datetime.date.today().strftime("%d.%m.%Y")
OCR_NOT = "OCR İLE ÇEVRİLDİ (Tesseract, Türkçe; {sayfa} sayfa; {tarih}). Rakam ve tarihleri kaynak PDF'ten teyit ediniz."

_kilit, _sira, _yerel = threading.Lock(), {}, threading.local()


class Yok(Exception):
    """Dosya sitede yok (404 veya ErrorPage)."""


def getir(url, deneme=7):
    """İçerik baytları. İstek başlangıçları site başına en az ARALIK sn aralıklıdır."""
    if not hasattr(_yerel, "s"):
        _yerel.s = requests.Session()
        _yerel.s.headers["User-Agent"] = UA
    site, son = urllib.parse.urlsplit(url).netloc, None
    for i in range(deneme):
        with _kilit:
            t = max(time.time(), _sira.get(site, 0) + ARALIK)
            _sira[site] = t
        time.sleep(max(0, t - time.time()))
        try:
            r = _yerel.s.get(url, timeout=(10, 20))
            if "ErrorPage" in r.url or r.status_code == 404:
                raise Yok("sitede yok")
            if r.status_code == 200 and r.content:
                return r.content
            son = f"HTTP {r.status_code}"
        except requests.RequestException as e:
            son = type(e).__name__
        time.sleep(i)
    raise RuntimeError(f"indirilemedi ({son})")


# ---------------------------------------------------------------- bağlantılar
def adaylar(href):
    """Bağlantının denenecek adresleri. Ek dosyası değilse veya izinli site dışındaysa boş liste."""
    href = re.sub(r"\s*[\r\n]+\s*", " ", href.strip()).replace("\\", "/")
    p = urllib.parse.urlsplit(href)
    if p.scheme not in ("", "http", "https"):
        return []
    yol = urllib.parse.unquote(p.path)
    if pathlib.PurePosixPath(yol).suffix.strip().lower() not in UZANTI:
        return []
    site = re.sub(r"^www\.", "", p.netloc.split(":")[0].lower())
    q = lambda y: urllib.parse.quote(y, safe="/()+,;=@!$&'*~")
    if site == "resmigazete.gov.tr":
        # Yalnızca günün sayfası (fihrist) olan bağlantılar ek değildir
        if not yol.lower().startswith("/eskiler/") or re.search(r"/\d{8}(M\d+)?\.html?$", yol, re.I):
            return []
        return ["https://www.resmigazete.gov.tr" + q(yol)]
    if site not in ("", "mevzuat.gov.tr"):
        return []
    ad = yol.rsplit("/", 1)[-1].strip()
    liste = [f"https://www.mevzuat.gov.tr/mevzuatmetin/{k}{q(ad)}" for k in ("yonetmelik/", "")]
    if "/" in yol.strip("/") and site:
        tam = "https://www.mevzuat.gov.tr" + q(yol)
        liste = [tam] + [u for u in liste if u.lower() != tam.lower()]
    return liste


def baglantilar(html):
    s, gorulen, out = BeautifulSoup(html, "html.parser"), set(), []
    for a in s.find_all("a", href=True):
        u = adaylar(a["href"])
        if u and u[0].lower() not in gorulen:
            gorulen.add(u[0].lower())
            out.append({"adres": u, "ad": re.sub(r"\s+", " ", a.get_text(" ")).strip()[:120]})
    return out


def baslik_anahtari(s):
    """Başlık eşleme: "(Tebliğ No: 2017/9)" ile "(No: 2017/9)" ve uzun/kısa çizgi farkları yok sayılır"""
    s = slug(re.sub(r"&#?\w+;", " ", s), 2000).replace("standard", "standart")
    return "-".join(x for x in s.split("-") if x not in ("teblig", "no", "sayili"))


def rg_ekleri(b):
    """Ek mevzuat.gov.tr'de açılmıyorsa belgenin Resmî Gazete'deki sayfasında yer alan ekler. Belge günün
    fihristinde başlığıyla tek olarak bulunamazsa boş liste (yanlış belgenin eki alınmasın)."""
    m = re.match(r"(\d\d)\.(\d\d)\.(\d{4}) / \d+(.*)", b["rg"])
    if not m or int(m.group(3)) < 2000:
        return []
    g, a, y, kalan = m.groups()
    muk = re.search(r"(\d*)\.? ?m[üu]k", kalan, re.I)
    for son in ([f"M{muk.group(1) or 1}"] if muk else []) + [""]:
        dizin = f"https://www.resmigazete.gov.tr/eskiler/{y}/{a}/"
        try:
            s = BeautifulSoup(getir(f"{dizin}{y}{a}{g}{son}.htm").decode("cp1254", "replace"), "html.parser")
        except (Yok, RuntimeError):
            continue
        hedef = {x["href"] for x in s.find_all("a", href=re.compile(rf"^{y}{a}{g}{son}-\d+\.html?$", re.I))
                 if baslik_anahtari(x.get_text(" ")) == baslik_anahtari(b["adi"])}
        if len(hedef) != 1:
            continue
        h = BeautifulSoup(getir(dizin + hedef.pop()).decode("cp1254", "replace"), "html.parser")
        for x in h.find_all("a", href=True):
            x["href"] = urllib.parse.urljoin(dizin, x["href"].strip())
        return [l for l in baglantilar(str(h)) if "resmigazete" in l["adres"][0]]
    return []


def dosya_adi(url):
    return urllib.parse.unquote(url.rsplit("/", 1)[-1]).strip()


def anahtar(url):
    """Aynı ekin farklı yazılmış adreslerini eşlemek için: site + küçük harfli dosya adı."""
    return ("rg:" if "resmigazete" in url else "mz:") + dosya_adi(url).lower()


def kisa_ad(no, url):
    ad = re.sub(r"\.[A-Za-z]+$", "", dosya_adi(url))
    ad = re.sub(rf"^\d+\.\d+\.{re.escape(no)}", "", ad)
    s = slug(ad, 40)
    return "ek" if s == "adsiz" else s


def var_olanlar(belge, no):
    """Belgenin depoda bulunan ekleri: ekler/<no>-*.txt (KAYNAK satırı), eski düzen ekler/<no>/<asıl dosya>.md ve
    metni doğrudan belgeye işlenmiş ek (belgenin METİN KAYNAĞI satırındaki adres)"""
    d, out = belge.parent / "ekler", {}
    m = re.search(r"(?m)^METİN KAYNAĞI: (.*)$", belge.read_text(encoding="utf-8", errors="replace").split("\n\n", 1)[0])
    for u in re.findall(r"https?://[^\s;)]+", m.group(1)) if m else []:
        out[anahtar(u)] = belge
    for f in d.glob(f"{no}-*.txt"):
        with f.open(encoding="utf-8", errors="replace") as fh:
            ilk = fh.readline().strip()
        if ilk.startswith("KAYNAK: "):
            out[anahtar(ilk[8:])] = f
    for f in (d / no).glob("*.md"):
        out["mz:" + urllib.parse.unquote(f.name[:-3]).lower()] = f
    return out


# ---------------------------------------------------------------- dönüştürme
class OcrGerek(Exception):
    """Metin katmanı yok; pdf: OCR'a verilecek PDF baytları."""

    def __init__(self, pdf):
        super().__init__("OCR gerekli")
        self.pdf = pdf


def tur_bul(veri, url):
    b = veri[:4096].lstrip()
    if b.startswith(b"%PDF") or b"%PDF-" in veri[:1024]:
        return ".pdf"
    if b.startswith(b"{\\rtf"):
        return ".rtf"
    if b.startswith(b"Rar!"):
        return ".rar"
    uz = pathlib.PurePosixPath(dosya_adi(url)).suffix.lower()
    if b.startswith(b"PK"):
        with tempfile.TemporaryFile() as f:
            f.write(veri)
            adlar = " ".join(zipfile.ZipFile(f).namelist())
        return ".docx" if "word/document" in adlar else ".xlsx" if "xl/workbook" in adlar else ".pptx" if "ppt/presentation" in adlar else ".zip"
    if b.startswith(b"\xd0\xcf\x11\xe0"):
        # Word belgesine gömülü Excel tablosu, Excel belgesine gömülü Word nesnesi olabilir: ikisi de varsa uzantıya bakılır
        if "PowerPoint Document".encode("utf-16-le") in veri:
            return ".ppt"
        kelime, kitap = ("WordDocument".encode("utf-16-le") in veri, "Workbook".encode("utf-16-le") in veri)
        if kelime != kitap:
            return ".doc" if kelime else ".xls"
        return ".xls" if uz in (".xls", ".xlsx") else ".doc"
    if b.startswith((b"\xff\xfe", b"\xfe\xff")):
        b = veri[:4096].decode("utf-16", "ignore").encode()
    if re.search(rb"<(!doctype|html|head|body|table|meta)", b, re.I):
        # Word/Excel'den kaydedilmiş HTML dosyaları gerçektir; sitenin hata sayfası değildir
        if uz in (".htm", ".html") or re.search(rb"microsoft|mso-|office", veri[:20000], re.I):
            return ".htm"
        raise RuntimeError("dosya yerine HTML sayfası geldi")
    raise RuntimeError("tanınmayan dosya türü")


def html_coz(veri):
    if veri[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return veri.decode("utf-16", "replace")
    m = re.search(rb"charset=[\"']?([\w-]+)", veri[:3000], re.I)
    for k in ((m.group(1).decode() if m else "utf-8"), "utf-8", "cp1254"):
        try:
            return veri.decode(k)
        except (UnicodeDecodeError, LookupError):
            pass
    return veri.decode("cp1254", "replace")


def soffice(yol, hedef, d):
    """Her çağrı kendi profiliyle çalışır; böylece eş zamanlı dönüştürme yapılabilir."""
    profil = pathlib.Path(tempfile.gettempdir()) / f"ek-lo-{os.getpid()}"
    p = subprocess.Popen(["soffice", f"-env:UserInstallation=file://{profil}", "--headless", "--convert-to", hedef, "--outdir", str(d),
                          str(yol)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    try:
        p.wait(120)
    except subprocess.TimeoutExpired:  # bazı belgelerde LibreOffice sonsuz döngüye giriyor; alt süreçleriyle birlikte kapatılır
        os.killpg(p.pid, signal.SIGKILL)
        p.wait()
        shutil.rmtree(profil, ignore_errors=True)
        raise RuntimeError("LibreOffice süresi aşıldı")
    out = pathlib.Path(d) / (yol.stem + "." + hedef)
    if not out.exists():
        raise RuntimeError("LibreOffice dönüştüremedi")
    return out


def sadelestir(t):
    """Gömülü görsel verisini atar, tablo dolgusu boşlukları ve boş satırları azaltır."""
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"data:image/[^\s)\"']+", "", t)
    t = re.sub(r"(?m)^[ |:-]*$\n?", lambda m: m.group(0) if "-" in m.group(0) else "\n", t)
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"(\S) {3,}(?=\|)", r"\1 ", t)).strip()


def bozuk(metin):
    """Yazı tipi eşlemesi hatalı metin: Latin/Yunan harfi, noktalama ve simge dışındaki karakterler belirgin sayıda"""
    yabanci = sum(1 for c in metin if ord(c) > 0x24F and not (0x370 <= ord(c) < 0x530 or 0x1E00 <= ord(c) < 0x2C00 or 0xF000 <= ord(c) < 0xF100
                                                           or ord(c) in (0x2C6, 0x2DC, 0xFB01, 0xFB02, 0xFEFF, 0xFFFD)))
    return yabanci > max(20, 0.01 * len(metin))


def taranmis(metin, pdf, ofis=False):
    """PDF'in metin katmanı yetersiz mi? İçindekiler noktaları ve form çizgileri hesaba katılmaz. Word'den üretilen
    PDF'te metin gerçektir; yalnızca sayfalar neredeyse boşsa (belge görsellerden oluşuyorsa) OCR gerekir."""
    metin = re.sub(r"[._…·-]{3,}", " ", metin)
    if bozuk(metin):
        return True
    if ofis:
        m = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", "-"], input=pdf, capture_output=True).stdout.decode("utf-8", "replace"))
        return harf_say(metin) < 40 * (int(m.group(1)) if m else 1)
    return metin_zayif(metin, pdf)


def cevir(veri, url, derinlik=0, gorulen=()):
    """(metin, yöntem). Metin katmanı yetersiz PDF'te OcrGerek."""
    uz = tur_bul(veri, url)
    if uz == ".pdf":
        t = pdf_metin(veri[veri.find(b"%PDF"):])
        if taranmis(t, veri):
            raise OcrGerek(veri)
        return t.replace("\f", "\n"), "pdftotext"
    if uz == ".htm":
        return html_metin(html_coz(veri)), "HTML metni"
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / ("a" + uz)
        f.write_bytes(veri)
        if uz in (".zip", ".rar"):
            return arsiv(f, d, derinlik, gorulen)
        if uz in (".ppt", ".pptx"):
            veri = soffice(f, "pdf", tempfile.mkdtemp(dir=d)).read_bytes()
            t = pdf_metin(veri)
            if taranmis(t, veri, ofis=True):
                raise OcrGerek(veri)
            return t.replace("\f", "\n"), "LibreOffice PDF çıktısı ve pdftotext"
        from office_md import excel_metin, markitdown_metin
        if uz in (".xls", ".xlsx"):
            try:
                return excel_metin(f), "openpyxl/xlrd (hücre biçimine göre)"
            except Exception:
                return excel_metin(soffice(f, "xlsx", tempfile.mkdtemp(dir=d))), "LibreOffice ve openpyxl"
        asil = f
        if uz != ".docx":
            try:
                f = soffice(f, "docx", tempfile.mkdtemp(dir=d))
            except RuntimeError:
                return yalin_metin(asil, uz)
        try:
            # MarkItDown büyük belgede çok yavaştır; onlar sayfa düzeninden okunur
            with zipfile.ZipFile(f) as z:
                buyuk = z.getinfo("word/document.xml").file_size > 300_000
                resimli = any(x.startswith("word/media/") for x in z.namelist())
            t = "" if buyuk else sadelestir(markitdown_metin(f))
        except Exception:
            t, resimli = "", False
        satir = [x for x in t.split("\n") if x.strip()]
        dagilmis = "|" not in t and len(satir) > 30 and sum(len(x) <= 25 for x in satir) > 0.6 * len(satir)
        # Metin kutusundaki yazılar ve sekmeyle/çerçeveyle kurulmuş tablolar sayfa düzeninden okunur
        if len(norm(t)) < 40 or dagilmis or bozuk(t) or (resimli and len(norm(t)) < 300):
            try:
                t2 = soffice(f, "pdf", tempfile.mkdtemp(dir=d)).read_bytes()
            except RuntimeError:
                return yalin_metin(f, ".docx")
            t = pdf_metin(t2)
            if taranmis(t, t2, ofis=True) or (resimli and len(norm(t)) < 300):  # içerik görselde
                raise OcrGerek(t2)
            return t.replace("\f", "\n"), "LibreOffice PDF çıktısı ve pdftotext"
        return t, "MarkItDown" + ("" if uz == ".docx" else " (LibreOffice ile ön dönüştürme)")


def yalin_metin(f, uz):
    """LibreOffice'in çeviremediği belge için yedek yol"""
    if uz == ".docx":
        from office_md import markitdown_metin
        return sadelestir(markitdown_metin(f)), "MarkItDown"
    if uz != ".doc":
        raise RuntimeError("LibreOffice dönüştüremedi")
    r = subprocess.run(["antiword", "-w", "0", "-m", "UTF-8.txt", str(f)], capture_output=True, timeout=120)
    return r.stdout.decode("utf-8", "replace"), "antiword"


def arsiv(f, d, derinlik, gorulen=(), ocrla=False):
    """Arşivdeki belgelerin metinleri art arda. Açılan dosyalar yalnızca geçici klasöre yazılır.
    Taranmış belge varsa arşivin tamamı OCR kuyruğuna bırakılır; ocrla=True iken bunlar OCR ile çevrilir.
    İç içe arşivde üst arşivdekinin aynısı olan dosyalar (gorulen: SHA-256) yinelenmez."""
    if derinlik > 1:
        raise RuntimeError("iç içe arşiv")
    c = pathlib.Path(tempfile.mkdtemp(dir=d))
    # Eski Windows arşivlerinde Türkçe dosya adları cp857 ile yazılıdır (UTF-8 işaretli adlar etkilenmez)
    r = subprocess.run(["unar", "-q", "-D", "-e", "cp857", "-o", str(c), str(f)], capture_output=True, timeout=120)
    parca, atlanan, sayfa, ayni, ozet = [], [], 0, 0, set(gorulen)
    for p in sorted(x for x in c.rglob("*") if x.is_file() and not x.is_symlink()):
        ad = p.relative_to(c).as_posix()
        try:
            veri = p.read_bytes()
            h = hashlib.sha256(veri).hexdigest()
            if h in ozet:
                ayni += 1
                continue
            ozet.add(h)
            parca.append(f"[Dosya: {ad}]\n\n" + cevir(veri, p.name, derinlik + 1, ozet)[0].strip())
        except OcrGerek as e:
            if not ocrla:
                raise OcrGerek(f.read_bytes())
            m, s = ocr_yap(e.pdf, derinlik + 1, ozet)
            sayfa += s
            parca.append(f"[Dosya: {ad}; OCR]\n\n{m}")
        except Exception as e:
            atlanan.append(f"{ad} ({str(e)[:60]})")
    if ayni:
        parca.append(f"[Arşivde aynısı bulunan {ayni} dosya yinelenmedi]")
    if not parca:
        raise RuntimeError("arşivden metin alınamadı: " + ("; ".join(atlanan) or r.stderr.decode("utf-8", "replace"))[:200])
    if atlanan:
        parca.append("METNE ÇEVRİLEMEYEN DOSYALAR: " + "; ".join(atlanan))
    return "\n\n".join(parca), f"arşiv içeriği (unar){'; taranmış ' + str(sayfa) + ' sayfa OCR' if ocrla else ''}"


def ocr_yap(veri, derinlik=0, gorulen=()):
    """(metin, sayfa) — PDF veya içinde taranmış PDF bulunan arşiv"""
    if veri[:4] == b"Rar!" or veri[:2] == b"PK":
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / ("a.rar" if veri[:4] == b"Rar!" else "a.zip")
            f.write_bytes(veri)
            metin, yontem = arsiv(f, d, derinlik, gorulen, ocrla=True)
            return metin, int(re.search(r"taranmış (\d+)", yontem).group(1))
    return ocr_pdf(veri)


def ocr_pdf(veri):
    """(metin, sayfa). Türkçe model "%5" yazısını "965" okuyor; İngilizce modelle birlikte ve 300 dpi'de yüzde işareti büyük ölçüde korunur."""
    ortam, parca = dict(os.environ, OMP_THREAD_LIMIT="1"), []
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "a.pdf"
        f.write_bytes(veri[veri.find(b"%PDF"):])
        subprocess.run(["pdftoppm", "-r", "300", "-gray", "-png", str(f), str(f.with_name("s"))], check=True, capture_output=True, timeout=1800)
        for i, resim in enumerate(sorted(f.parent.glob("s-*.png"), key=lambda x: int(x.stem[2:])), 1):
            o = subprocess.run(["tesseract", str(resim), "-", "-l", "tur+eng"], check=True, capture_output=True, timeout=600, env=ortam)
            parca.append(f"[Sayfa {i}]\n" + o.stdout.decode("utf-8", "replace").strip("\f\n "))
            resim.unlink()
    return "\n\n".join(parca), len(parca)


def simge_duzelt(t):
    """Symbol yazı tipindeki karşılaştırma işaretleri özel kullanım alanı koduyla gelir (U+F0B3 = ≥); rakamdan önce gelenler
    gerçek karşılığına çevrilir. U+F0A3 Wingdings'te onay kutusudur; ancak metinde başka Symbol işareti de varsa ≤ sayılır."""
    esle = {"\uf0b3": "≥", "\uf03c": "<", "\uf03e": ">"}
    if re.search("[\uf0b3\uf03c\uf03e\uf03d\uf044\uf02b]", t):
        esle["\uf0a3"] = "≤"
    return re.sub("([" + "".join(esle) + r"])([ \uf020]?)(?=%?[ \uf020]?\d)", lambda m: esle[m[1]] + (" " if m[2] else ""), t)


def cevir_guvenli(yol, url):
    """Süreç havuzunda çalışır: ('ok', metin, yöntem) / ('ocr', '', '') / ('hata', açıklama, '')"""
    try:
        t, y = cevir(pathlib.Path(yol).read_bytes(), url)
        t = simge_duzelt(t.replace("\0", "")).strip()
        if len(norm(t)) < 20:
            return "hata", "metin çıkmadı", ""
        return "ok", t, y
    except OcrGerek as e:
        pathlib.Path(yol).write_bytes(e.pdf)
        return "ocr", "", ""
    except subprocess.TimeoutExpired:
        return "hata", "dönüştürme süresi aşıldı", ""
    except Exception as e:
        return "hata", f"{type(e).__name__}: {e}"[:200], ""


# ---------------------------------------------------------------- yazma
def yaz(e, metin, yontem, sayfa=0):
    b = e["belge"]
    if len(metin.encode("utf-8")) > EN_BUYUK:
        raise RuntimeError("metin 50 MB sınırını aşıyor")
    hedef = b["yol"].parent / "ekler" / f"{b['no']}-ek-{e['sira']}-{kisa_ad(b['no'], e['url'])}.txt"
    hedef.parent.mkdir(exist_ok=True)
    bas = (f"KAYNAK: {e['url']}\nADI: {b['adi']} — EK: {e['ad'] or dosya_adi(e['url'])}\nANA BELGE: {b['yol'].relative_to(KOK).as_posix()}\n"
           f"TÜR: {b['tur_ad']} eki\nRESMÎ GAZETE: {b['rg']}\nALINMA: {BUGUN}\nDÖNÜŞTÜRME: {yontem}; şekil ve biçim için kaynak dosyaya bakınız\n"
           f"DOSYA SHA-256: {e['sha']}\n\n")
    if sayfa:
        bas += OCR_NOT.format(sayfa=sayfa, tarih=BUGUN) + "\n\n"
    hedef.write_text(bas + metin.strip() + "\n", encoding="utf-8")
    return hedef


def belgeler(klasorler, nolar):
    out = []
    for k in klasorler:
        for p in sorted((KOK / k).rglob("*.txt")):
            if "ekler" in p.relative_to(KOK).parts:
                continue
            t = p.read_text(encoding="utf-8", errors="replace")
            m = KAYNAK_RE.match(t)
            if not m or (nolar and m.group(1) not in nolar):
                continue
            bas = t.split("\n\n", 1)[0]
            al = lambda a: (re.search(rf"(?m)^{a}: (.*)$", bas) or [None, ""])[1].strip()
            # Bağlantısı olması en muhtemel belgeler önce
            oncelik = 0 if re.search(r"t[ıi]klay", t, re.I) else 1 if re.search(r"\bE[Kk](\b|[Ll]|[İi]\b|-\d)", t) else 2
            out.append({"yol": p, "no": m.group(1), "tur": m.group(2), "tertip": m.group(3), "adi": al("ADI"), "tur_ad": al("TÜR"),
                        "rg": al("RESMÎ GAZETE"), "alinma": al("ALINMA"), "oncelik": oncelik})
    return sorted(out, key=lambda b: b["oncelik"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sinir", type=int, default=0); ap.add_argument("--no", default=""); ap.add_argument("--yol", action="append")
    ap.add_argument("--sure", type=float, default=0, help="dakika"); ap.add_argument("--ocr-dk", type=float, default=90, help="OCR toplamı / çekirdek sayısı")
    ap.add_argument("--mb", type=float, default=300, help="yeni metin toplamı sınırı"); ap.add_argument("--is", dest="isci", type=int, default=3)
    ap.add_argument("--oncelik", type=int, default=2, help="0: 'tıklayınız' geçenler, 1: ayrıca 'Ek' geçenler, 2: hepsi")
    ap.add_argument("--yeniden", action="store_true"); ap.add_argument("--yok-dene", action="store_true", help="sitede açılmayan eki olan belgeleri de yeniden dene")
    ap.add_argument("--durum", default="", help="başka bir durum dosyası")
    a = ap.parse_args()
    t0 = time.time()
    global DURUM
    DURUM = pathlib.Path(a.durum) if a.durum else DURUM
    durum = json.loads(DURUM.read_text(encoding="utf-8")) if DURUM.exists() else {}
    say = {"belge": 0, "baglanti": 0, "yazilan": 0, "vardi": 0, "sitede_yok": 0, "hata": 0, "ocr": 0, "ocr_bekleyen": 0, "bayt": 0}
    k_say, dur = threading.Lock(), threading.Event()

    def bitti(b):
        """Belge taranmış ve bekleyen eki yok."""
        d = durum.get(b["yol"].relative_to(KOK).as_posix())
        return d and d["alinma"] == b["alinma"] and not any(x["durum"] in ("hata", "ocr-bekliyor") + (("sitede-yok",) if a.yok_dene else ()) for x in d["ekler"])

    is_ = [b for b in belgeler(a.yol or KLASORLER, set(filter(None, a.no.split(",")))) if b["oncelik"] <= a.oncelik]
    is_ = [b for b in is_ if a.yeniden or not bitti(b)]
    toplam = len(is_)
    if a.sinir:
        is_ = is_[:a.sinir]
    gecici = tempfile.TemporaryDirectory(prefix="ek-tara-")
    onbellek = {}  # onbellek: aynı dosya birden çok belgeye ekliyse bir kez çevrilir

    def kaydet():
        with k_say:
            gecici_ad = DURUM.with_suffix(".tmp")
            gecici_ad.write_text(json.dumps(durum, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
            gecici_ad.replace(DURUM)

    def artir(k, n=1):
        with k_say:
            say[k] += n

    def yazildi(e, metin, yontem, sayfa=0):
        h = yaz(e, metin, yontem, sayfa)
        with k_say:
            e["kayit"].update(durum="ocr" if sayfa else "yazildi", dosya=h.name)
            e["kayit"].pop("neden", None)
        artir("yazilan"); artir("bayt", h.stat().st_size)
        if say["bayt"] > a.mb * 1024 * 1024:
            dur.set()

    def belge_isle(b):
        if dur.is_set() or (a.sure and time.time() - t0 > a.sure * 60):
            return
        r = b["yol"].relative_to(KOK).as_posix()
        kayit = {"alinma": b["alinma"], "ekler": []}
        try:
            html = getir(iframe_url(b["tur"], b["no"], b["tertip"])).decode("utf-8", "replace")
            if len(norm(html_metin(html))) < 20:
                raise RuntimeError("sayfa boş")
        except Exception as e:
            # Belgenin kendisi açılmadı: ALINMA boş bırakılır ki sonraki çalıştırmada yeniden denensin
            with k_say:
                durum[r] = {"alinma": "", "ekler": [], "neden": str(e)[:100]}
                say["hata"] += 1
            return
        gorsel = len(re.findall(r"<img\b", html, re.I))
        if gorsel:  # metne geçmeyen görsel sayısı (formül, şekil, örnek)
            kayit["gorsel"] = gorsel
        var = var_olanlar(b["yol"], b["no"])
        liste, rg_bakildi = baglantilar(html), False
        for sira, l in enumerate(liste, 1):  # sitede açılmayan ek varsa listeye Resmî Gazete'deki ekler katılır
            k = {"url": l["adres"][0], "durum": "hata"}
            kayit["ekler"].append(k)
            artir("baglanti")
            eski = next((var[anahtar(u)] for u in l["adres"] if anahtar(u) in var), None)
            if eski:
                k.update(durum="vardi", dosya=eski.name)
                artir("vardi")
                continue
            veri = None
            try:
                for u in l["adres"]:
                    try:
                        veri = getir(u)
                        k["url"] = u
                        break
                    except Yok:
                        continue
                if veri is None:
                    k["durum"] = "sitede-yok"
                    artir("sitede_yok")
                    if not rg_bakildi:
                        rg_bakildi = True
                        eldeki = {anahtar(u) for x in liste for u in x["adres"]}
                        liste += [x for x in rg_ekleri(b) if anahtar(x["adres"][0]) not in eldeki]
                    continue
                e = {"belge": b, "sira": sira, "ad": l["ad"], "url": k["url"], "sha": hashlib.sha256(veri).hexdigest(), "kayit": k}
                f = pathlib.Path(gecici.name) / e["sha"]
                with k_say:
                    is2 = onbellek.get(e["sha"])
                    if not is2:
                        f.write_bytes(veri)
                        is2 = onbellek[e["sha"]] = havuz.submit(cevir_guvenli, str(f), e["url"])
                s, metin, yontem = is2.result()
                if s == "ok":
                    yazildi(e, metin, yontem)
                    f.unlink(missing_ok=True)
                elif s == "ocr":
                    k["durum"] = "ocr-bekliyor"
                    ocr_ekle(e, f)
                else:
                    k["neden"] = metin
                    artir("hata")
                    f.unlink(missing_ok=True)
            except Exception as e:
                k["neden"] = str(e)[:200]
                artir("hata")
        with k_say:
            durum[r] = kayit
            say["belge"] += 1
            n = say["belge"]
        if n % 20 == 0:
            kaydet()
            print(f"  {n}/{len(is_)} belge, {int(time.time() - t0)} sn, {json.dumps(say)}, OCR bekleyen {len(ocr['sira'])}, OCR {int(ocr['sn'] / cekirdek)} sn", flush=True)

    # OCR taramayla birlikte yürür: kısa belgeler önce. Süre sınırı çekirdek sayısına bölünmüş toplam OCR süresidir.
    cekirdek = max(1, os.cpu_count() or 1)
    ocr = {"sn": 0.0, "sira": [], "grup": {}, "sonuc": {}}  # sira: (sayfa, sıra no, dosya) yığını
    tarama_bitti = threading.Event()

    def sayfa_say(f):
        m = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(f)], capture_output=True).stdout.decode("utf-8", "replace"))
        return int(m.group(1)) if m else 60  # arşiv: sayfa sayısı baştan bilinmez

    def ocr_ekle(e, f):
        n = sayfa_say(f)
        with k_say:
            sonuc = ocr["sonuc"].get(f)
            if not sonuc:  # aynı ek birden çok belgede olabilir: OCR bir kez yapılır
                if f not in ocr["grup"]:
                    heapq.heappush(ocr["sira"], (n, len(ocr["grup"]), f))
                ocr["grup"].setdefault(f, []).append(e)
        if sonuc:
            yazildi(e, sonuc[0], "OCR", sonuc[1])
            artir("ocr")

    def ocr_isci(i):
        while not dur.is_set():
            bitti_mi = tarama_bitti.is_set()
            with k_say:
                x = heapq.heappop(ocr["sira"]) if ocr["sira"] and (i < cekirdek // 2 or bitti_mi) else None
            if not x:
                if bitti_mi:
                    return
                time.sleep(1)
                continue
            n, _, f = x
            if ocr["sn"] + n * 5 > a.ocr_dk * 60 * cekirdek:  # sayfa başına en çok 5 sn; süreyi aşacak belgeye başlanmaz
                continue
            t, metin, neden = time.time(), None, ""
            try:
                metin, sayfa = ocr_yap(f.read_bytes())
                if len(norm(re.sub(r"\[Sayfa \d+\]", "", metin))) < 20:
                    metin, neden = None, "OCR metin bulamadı"
            except Exception as h:
                neden = str(h)[:200]
            with k_say:
                ocr["sn"] += time.time() - t
                liste = list(ocr["grup"][f])
                if metin:
                    ocr["sonuc"][f] = (metin, sayfa)
                else:
                    for e in liste:
                        e["kayit"]["neden"] = neden
                        if neden == "OCR metin bulamadı":  # yalnızca şekil/fotoğraf: yeniden denenmez
                            e["kayit"]["durum"] = "metin-yok"
            for e in liste if metin else []:
                try:
                    yazildi(e, metin, "OCR", sayfa)
                    artir("ocr")
                except Exception as h:
                    with k_say:
                        e["kayit"]["neden"] = str(h)[:200]
            f.unlink(missing_ok=True)

    ocr_havuz = [threading.Thread(target=ocr_isci, args=(i,), daemon=True) for i in range(cekirdek)]
    for x in ocr_havuz:
        x.start()
    with cf.ProcessPoolExecutor(a.isci, mp_context=multiprocessing.get_context("spawn")) as havuz, cf.ThreadPoolExecutor(12) as ag:
        list(ag.map(belge_isle, is_))
    kaydet()
    tarama_bitti.set()
    while any(x.is_alive() for x in ocr_havuz):
        time.sleep(20)
        kaydet()
    kaydet()

    say["ocr_bekleyen"] = sum(x["durum"] == "ocr-bekliyor" for d in durum.values() for x in d["ekler"])
    print(json.dumps(dict(say, kalan_belge=toplam - say["belge"], ocr_dk=round(ocr["sn"] / cekirdek / 60, 1),
                          sure_dk=round((time.time() - t0) / 60, 1), sinir_asildi=dur.is_set()), ensure_ascii=False))


if __name__ == "__main__":
    main()
