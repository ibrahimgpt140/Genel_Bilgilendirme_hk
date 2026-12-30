#!/usr/bin/env python3
"""KDV iade rehberleri, GİB rehber/form/tablo sayfaları ile ÖKC, e-Belge ve e-Defter sitelerindeki
yeni ve değişen belgeleri bulur, depoya metin olarak yazar.

Kaynaklar: gib.gov.tr (envanter.py ile bütün sayfalar; duyuru ekleri hariç, onları duyuru_tara.py alır),
ynokc.gib.gov.tr, ebelge.gib.gov.tr, www.edefter.gov.tr.
ÖKC sitesinin duyuruları duyuru arşivi sayfasından bulunur; eki olmayan duyurunun metni sayfanın kendisinden alınır.
gib.gov.tr okunamazsa hata yazılır, öteki sitelerin kontrolü sürer.
Karşılaştırma: durum/kilavuz-baglantilari.json (adres -> dosya boyutu). Bu kayıt yoksa ilk çalışma, depodaki
belgeleri kayıtlı boyutlarıyla karşılaştırır, kalan adresleri başlangıç listesine yazar.
Yazılan yer: KDV iade rehberleri kilavuzlar/kdv-iade-rehberleri/, diğerleri kilavuzlar/gib-site/ (özgün yol + ".md").
Alınmayan: arşiv paketi (zip, rar), sınav/kariyer/kurumsal dosyalar, kişi veya firma listesi (bağlantısı bildirilir).
İndirilemeyen belge listeye işlenmez; sonraki çalışmada yeniden denenir.
Boyutu aynı kalan içerik değişikliği görülmez; boyutunu indirmeden bildirmeyen eski adresler pazartesi, KDV iade rehberleri her çalışmada ölçülür.
Kullanım (depo kökünde): python3 araclar/gib/kilavuz_kontrol.py [--ocr 10] [--gecici KLASÖR]
Son satır JSON özettir."""
import argparse, concurrent.futures as cf, contextlib, datetime as dt, hashlib, html, io, json, pathlib, re, subprocess, sys, tempfile, time
import urllib.parse as u

KOK = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(KOK / "araclar/gib"), str(KOK / "araclar/donustur")]
import duyuru_tara as dy, envanter

DURUM = KOK / "durum/kilavuz-baglantilari.json"
SITE = ("ynokc.gib.gov.tr", "ebelge.gib.gov.tr", "www.edefter.gov.tr")
ARSIV = "https://ynokc.gib.gov.tr/Home/DuyuruArsiv"
DUYURU = re.compile(r"^https://ynokc\.gib\.gov\.tr/Home/DuyuruDetay/\d+$")
SAYFA = re.compile(r"^https://ynokc\.gib\.gov\.tr/Home/(DuyuruDetay/\d+|PdfListeleme\?Id=\d+)$")
HREF = re.compile(r"""<a\b[^>]*?\shref=(["'])(.*?)\1[^>]*>(.*?)</a>""", re.S | re.I)  # adresin içinde kesme işareti olabilir
UZ = re.compile(r"\.(pdf|docx?|xlsx?|zip|rar)$", re.I)
KDV = "arsiv/fileadmin/kdv_iade/"


def curl(*a):
    return subprocess.run(["curl", "-sSL", "-m", "40", "--retry", "3", "--retry-all-errors", "-A", dy.UA, *a], capture_output=True).stdout.decode("utf-8", "replace")


def sayfalar(liste):
    """Sayfaları okur, liste sırasıyla HTML ya da hata kodu (3 haneli metin) verir. GİB siteleri art arda isteklerde
    bağlantıyı sıfırladığı için okunamayanlar giderek daha seyrek ve daha az koşutlukla yeniden istenir."""
    def tek(p):
        r = subprocess.run(["curl", "-sSL", "-m", "40", "-A", dy.UA, "-w", "\n%{http_code}", p], capture_output=True)
        t = r.stdout.decode("utf-8", "replace")
        return t[:-4] if r.returncode == 0 and t[-3:] == "200" else "000" if r.returncode else t[-3:]
    son = {}
    for bekle, kosut in ((0, 4), (5, 2), (15, 2), (30, 1), (45, 1)):
        kalan = [p for p in liste if son.get(p, "000") in ("000", "429", "500", "502", "503", "504")]
        if not kalan:
            break
        time.sleep(bekle)
        with cf.ThreadPoolExecutor(kosut) as ex:
            son.update(zip(kalan, ex.map(tek, kalan)))
    return [son[p] for p in liste]


def adres(k):
    return k if k.startswith("http") else dy.cdn(k)


def boyut(k, bilinen=False):
    for _ in range(3):
        c = curl("-I", u.quote(adres(k), safe=":/%?=&"))
        m = re.findall(r"(?i)^HTTP\S+ (\d+)|^content-length: (\d+)", c, re.M)
        kod = [x for x, _ in m if x]; n = [int(y) for _, y in m if y]
        if kod and kod[-1] == "200":
            if n and n[-1]:
                return k, n[-1]
            if bilinen and dt.date.today().weekday():  # indirmeden boyut bildirmeyen ~200 adres yalnızca pazartesi ölçülür
                return k, 0
            b = curl("-o", "/dev/null", "-w", "%{http_code} %{size_download}", u.quote(adres(k), safe=":/%?=&")).split()  # boyut bildirmeyen adres
            return k, int(b[1]) if b and b[0] == "200" else 0
        if kod and kod[-1] == "404":
            return k, -1
        if kod and kod[-1] == "400" and "Dosya bulunamad" in curl(u.quote(adres(k), safe=":/%?=&")):  # GİB'de ölü bağlantı
            return k, -1
        time.sleep(1)
    return k, -2


def hedef(k):
    if k.startswith(KDV):
        return KOK / "kilavuzlar/kdv-iade-rehberleri" / (k[len(KDV):] + ".md")
    return KOK / "kilavuzlar/gib-site" / ((re.sub(r"^https?://", "", k) if k.startswith("http") else k) + ".md")


def depodaki():
    """adres -> (dosya, boyut); boyut bilinmiyorsa 0."""
    d = {}
    for p in (KOK / "kilavuzlar").rglob("*.md"):
        with p.open(encoding="utf-8", errors="replace") as h:
            b = h.read(3000)
        m = re.search(r'^kaynak: "?([^"\n]+)', b, re.M)
        if m:
            k = m[1].split("objectKey=", 1)[-1]
            n = re.search(r"^boyut_bayt: (\d+)", b, re.M)
            d[u.unquote(k).replace("http://", "https://")] = (p, int(n[1]) if n else 0)
    for p in (KOK / "kilavuzlar/kdv-iade-rehberleri").rglob("*.doc*"):
        if p.suffix != ".md":
            d[KDV + p.relative_to(KOK / "kilavuzlar/kdv-iade-rehberleri").as_posix()] = (pathlib.Path(f"{p}.md"), p.stat().st_size)
    return d


def duyuru_metni(s):
    """ÖKC duyuru sayfasının (başlık, metin) ikilisi; sayfa beklenen yapıda değilse (None, None)."""
    m = re.search(r'<h4\s[^>]*text-primary[^>]*>(.*?)</h4>(.*?)<div\s+class="container-fluid footer', s, re.S)
    if not m or "Sayfa Bulunamadı" in s:
        return None, None
    g = re.sub(r"(?is)<(script|style)\b.*?</\1>|<!--.*?-->", "", m[2])
    g = re.sub(r"(?i)<li\b[^>]*>", "\n\n- ", re.sub(r"\s+", " ", g))
    g = re.sub(r"(?i)</(p|div|h\d|tr|ul|ol|table)>|<br\s*/?>", "\n\n", g)
    g = html.unescape(re.sub(r"<[^>]+>", " ", g)).replace("\xa0", " ")
    p = [x.strip() for x in re.sub(r"[ \t]+", " ", g).split("\n")]
    return dy.temiz(m[1]), "\n\n".join(x for x in p if x and x != "-")


def baglantilar(gecici):
    ad, hata, metin = {}, [], {}
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            envanter.tara(gecici); bag = envanter.dosyalari_cikar(gecici)
    except Exception as e:
        bag = {}; hata.append(["gib.gov.tr", f"site taranamadı: {type(e).__name__}: {e}"[:200]])
    for k, e in bag.items():
        if not UZ.search(k) or k.upper().startswith("DUYURU/") or k.startswith("http") and u.urlparse(k).netloc in SITE:
            continue
        if k.startswith(KDV) or envanter.oncelik(k, e)[0] == "A" and "duyuru" not in " ".join(e["nerede"]):
            ad[k] = [e["baslik"], "https://gib.gov.tr/yardim-ve-kaynaklar/kdv-iadeleri-rehberi" if k.startswith(KDV) else "https://gib.gov.tr"]
    if bag and len([k for k in ad if k.startswith(KDV)]) < 100:
        hata.append(["gib.gov.tr", "KDV iade rehberi sayfası okunamadı (100'den az bağlantı)"])
    say = {f"https://{s}/" for s in SITE} | {ARSIV}
    for s in SITE:
        for f in (KOK / "kilavuzlar/gib-site" / s).rglob("*.md"):
            with f.open(encoding="utf-8", errors="replace") as h:
                m = re.search(r'^gib_sayfa: "?([^"\n]+)', h.read(3000), re.M)
            if m and u.urlparse(m[1]).netloc in SITE:
                say.add(m[1])
    bakilan = set()
    while say - bakilan:  # ikinci turda ilk turun bulduğu duyuru ve belge listesi sayfaları okunur
        tur = sorted(say - bakilan); bakilan |= say
        for p, s in zip(tur, sayfalar(tur)):
            if len(s) == 3:
                hata.append([p, s]); continue
            baslik, govde = duyuru_metni(s) if DUYURU.match(p) else (None, None)
            if DUYURU.match(p) and not baslik:
                hata.append([p, "duyuru metni okunamadı"])
            ek = False
            for _, h, t in HREF.findall(s):
                a = u.unquote(u.urljoin(p, html.unescape(h.strip()))).split("#")[0].replace("http://", "https://")
                if SAYFA.match(a):
                    say.add(a)
                if u.urlparse(a).netloc in SITE and UZ.search(a):
                    t = dy.temiz(t)[:120]; ek = True
                    ad.setdefault(a, [baslik if baslik and re.search(r"(?i)dokümanı indirmek|^t[ıi]klay[ıi]n[ıi]z\W*$", t) else t, p])
            if govde and len(govde) > 100 and not ek:  # kısa olanlar yalnızca "tıklayınız" ve tarihten oluşur
                metin[p] = govde; ad[p] = [baslik, p]
    if not any(DUYURU.match(p) for p in bakilan):
        hata.append([ARSIV, "duyuru bağlantısı bulunamadı"])
    return ad, hata, metin


def al(k, bilgi, eski, bitis, sayfa=None):
    """Belgeyi indirir, metne çevirir, yazar; (yol, not) döndürür. sayfa: eki olmayan duyurunun metni."""
    if sayfa:
        if dy.liste_mi(sayfa):
            return None, dy.LISTE_NOTU
        yol = eski or hedef(k); yol.parent.mkdir(parents=True, exist_ok=True)
        yol.write_text(f'---\ntur: "GİB belgesi"\nbaslik: {dy.tj(bilgi[0])}\nkaynak: "{k}"\ngib_sayfa: "{k}"\n'
                       f'donusturme: "sayfa metni"\nalindi: {dt.date.today()}\n---\n\n# {bilgi[0]}\n\n{dy.maskele(sayfa)}\n', encoding="utf-8")
        return yol.relative_to(KOK).as_posix(), ""
    v = dy.Ag.getir(adres(k)); uz = dy.uzanti(k); yol = eski or hedef(k)
    if uz in ("xls", "xlsx"):
        from office_md import cevir
        with tempfile.TemporaryDirectory() as g:
            f = pathlib.Path(g) / f"a.{uz}"; f.write_bytes(v); c = cevir(f); t, y = (c[0] if isinstance(c, tuple) else c).strip(), "office_md"
    else:
        t, y = dy.ek_metin(v, uz)
    n = ""
    if t is None:
        if time.time() < bitis:
            t, s = dy.ocr(v); y = "tesseract"
            t = f"OCR İLE ÇEVRİLDİ (Tesseract, Türkçe; {s} sayfa; {dt.date.today():%d.%m.%Y}). Rakam ve tarihleri kaynak PDF'ten teyit ediniz.\n\n{t}"
        else:
            t, n = f"{dy.OCR_BEKLIYOR} (kaynak PDF'e bakınız)", "OCR bekliyor"
    if dy.liste_mi(t):
        return None, dy.LISTE_NOTU
    t = dy.maskele(t)
    yol.parent.mkdir(parents=True, exist_ok=True)
    if k.startswith(KDV):
        pathlib.Path(str(yol)[:-3]).write_bytes(v)
    yol.write_text(f'---\ntur: "{"GİB KDV iade rehberi" if k.startswith(KDV) else "GİB belgesi"}"\nbaslik: {dy.tj(bilgi[0] or k.rsplit("/", 1)[-1])}\n'
                   f'kaynak: "{adres(k)}"\ngib_sayfa: "{bilgi[1]}"\nsha256: {hashlib.sha256(v).hexdigest()}\nboyut_bayt: {len(v)}\n'
                   f'donusturme: "{y}"\nalindi: {dt.date.today()}\n---\n\n{t}\n', encoding="utf-8")
    return yol.relative_to(KOK).as_posix(), n


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--ocr", type=float, default=10); ap.add_argument("--gecici")
    a = ap.parse_args()
    bas = time.time()
    with tempfile.TemporaryDirectory() as g:
        ad, hata, metin = baglantilar(a.gecici or g)
    tarama = time.time()
    ilk = not DURUM.exists()
    liste = {} if ilk else json.loads(DURUM.read_text(encoding="utf-8"))
    with cf.ThreadPoolExecutor(12) as ex:
        boy = dict(ex.map(lambda k: boyut(k, bool(liste.get(k)) and not k.startswith(KDV)), [k for k in ad if k not in metin]))
    boy.update((k, len(t)) for k, t in metin.items())
    olcum = time.time()
    dep = depodaki(); bitis = time.time() + a.ocr * 60
    o = {"ilk_calisma": ilk, "baglanti": len(ad), "kdv_rehberi": sum(k.startswith(KDV) for k in ad),
         "okc_duyurusu_metinli": len(metin),
         "yeni": [], "degisen": [], "yalniz_baglanti": [], "bozuk_baglanti": 0, "hata": hata}
    for k in ad:
        n = boy[k]
        if n > 0 and k in liste and not liste[k]:
            liste[k] = n  # önceki çalışmada boyutu okunamamıştı
        if n == -1:
            o["bozuk_baglanti"] += 1; continue
        if n == -2:
            hata.append([k, "yanıt alınamadı"]); continue
        yol, eski = dep.get(k, (None, 0)); eski = liste.get(k) or eski
        yeni = k not in liste and yol is None and (not ilk or k.startswith(KDV))
        if not yeni and not (n and eski and n != eski):
            liste[k] = n or eski; continue
        if re.search(r"\.(zip|rar)$", k, re.I):
            o["yalniz_baglanti"].append([ad[k][0], adres(k), "paket"]); liste[k] = n; continue
        try:
            y, notu = al(k, ad[k], yol, bitis, metin.get(k))
        except Exception as e:
            if re.search(r"HTTP Error 40[04]", str(e)):  # GİB'de ölü bağlantı
                o["bozuk_baglanti"] += 1
            else:
                hata.append([k, str(e)[:150]])
            continue
        liste[k] = n
        if y:
            o["yeni" if yeni else "degisen"].append([ad[k][0], y, adres(k), notu])
        else:
            o["yalniz_baglanti"].append([ad[k][0], adres(k), notu])
    DURUM.parent.mkdir(exist_ok=True)
    DURUM.write_text(json.dumps(liste, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8")
    o["sure_sn"] = {"tarama": round(tarama - bas), "boyut": round(olcum - tarama), "belge": round(time.time() - olcum)}
    print(json.dumps(o, ensure_ascii=False))


if __name__ == "__main__":
    main()
