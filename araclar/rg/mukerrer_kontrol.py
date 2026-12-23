#!/usr/bin/env python3
"""Depoda dosyası bulunan günlerde sonradan yayımlanan mükerrer sayıları bulur ve ekler.

Neden: rg_cek.py dosyası olan günü yeniden okumaz; sabah alınan günün akşam çıkan mükerreri bu yüzden kaçar.
--duzelt: eksik günü rg_cek.py --yeniden ile yazar, günün önceki metinlerini (OCR ve düzeltmeler dâhil) aynen korur.
Kullanım (depo kökünde): python3 araclar/rg/mukerrer_kontrol.py --gun 10 [--duzelt] [--ocr 20]
Sonunda her günün canlı fihristi depodaki dosyayla madde madde karşılaştırılır ("dogrulama", "tam_mi").
Son satır JSON özettir."""
import argparse, concurrent.futures as cf, datetime as dt, json, os, pathlib, re, subprocess, sys, threading, time

KOK = pathlib.Path(__file__).resolve().parents[2]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
BEKLER = "METİN ÇIKARILAMADI"


def dosya(g):
    return KOK / f"resmi-gazete/{g:%Y/%m/%Y%m%d}.md"


def bak(g):
    if not dosya(g).exists():
        return None  # dosyası olmayan gün rg_cek.py --eksik ile alınır
    var = {int(x) for x in re.findall(rf"{g:%Y%m%d}M(\d+)\.htm", dosya(g).read_text(encoding="utf-8"))}
    eksik = []
    for n in range(1, 16):
        if n in var:
            continue
        for _ in range(6):
            r = subprocess.run(["curl", "-sL", "-m", "20", "-A", UA, "-o", os.devnull, "-w", "%{http_code} %{size_download}",
                                f"https://www.resmigazete.gov.tr/eskiler/{g:%Y/%m/%Y%m%d}M{n}.htm"], capture_output=True, text=True).stdout.split()
            if r and r[0] in ("200", "404"):
                break
        else:
            return {"gun": g.isoformat(), "hata": f"M{n} sayfası yanıt vermedi"}
        if r[0] == "404" or int(r[1]) < 500:
            break
        eksik.append(n)
    return {"gun": g.isoformat(), "eksik": eksik}


def sayfa(ad, g):
    for t in range(8):
        r = subprocess.run(["curl", "-sL", "-m", "8" if t < 4 else "30", "-A", UA, "-w", "\n%{http_code}",
                            f"https://www.resmigazete.gov.tr/eskiler/{g:%Y/%m}/{ad}.htm"], capture_output=True).stdout.decode("utf-8", "replace")
        if r[-3:] in ("200", "404"):
            return r[-3:], r
        time.sleep(1 + t)
    return "", ""


def dogrula(g):
    """Canlı fihristteki her madde bağlantısı depodaki günde var mı?"""
    ad, p, eksik, n = f"{g:%Y%m%d}", dosya(g), [], 0
    kod, h = sayfa(ad, g)
    if not kod:
        return {"gun": g.isoformat(), "sonuc": "SİTE YANITSIZ"}
    if kod == "404" or not re.search(rf"{ad}-\d", h):
        return {"gun": g.isoformat(), "sonuc": "YAYIN YOK" if not p.exists() else "YAYIN SAYFASI BOŞ, DEPODA DOSYA VAR"}
    if not p.exists():
        return {"gun": g.isoformat(), "sonuc": "GÜN DEPODA YOK"}
    s = p.read_text(encoding="utf-8")
    for x in [ad] + sorted(set(re.findall(rf"{ad}M\d+(?=\.htm)", s))):
        kod, h = (kod, h) if x == ad else sayfa(x, g)
        if kod != "200":
            return {"gun": g.isoformat(), "sonuc": f"SİTE YANITSIZ ({x})"}
        b = set(re.findall(rf"{x}-\d+(?:-\d+)*\.(?:htm|pdf)", h)); n += len(b)
        eksik += sorted(k for k in b if k not in s)
    return {"gun": g.isoformat(), "sonuc": "EKSİK MADDE" if eksik else "TAM", "madde": n, **({"eksik": eksik} if eksik else {}),
            **({"ocr_bekleyen": s.count(BEKLER)} if BEKLER in s else {})}


def bolumler(s):
    """Kaynak adresi -> bölümün metni ('### ' başlıklı maddeler)."""
    c = {}
    for b in re.split(r"\n(?=### )", s)[1:]:
        m = re.search(r"^_.*Kaynak: (\S+?)_$", b, re.M)
        if m:
            c[m[1]] = b
    return c


def duzelt(gun):
    p = dosya(dt.date.fromisoformat(gun)); eski = p.read_text(encoding="utf-8") if p.exists() else ""
    r = subprocess.run([sys.executable, str(KOK / "araclar/rg/rg_cek.py"), "--bas", gun, "--bit", gun, "--yeniden"], capture_output=True, text=True, cwd=KOK)
    try:
        o = json.loads(r.stdout.strip().splitlines()[-1])
    except (IndexError, ValueError):
        o = {"hata": r.stderr[-200:] or "çıktı yok"}
    if o.get("hata") or not o.get("yazildi"):
        if eski:
            p.write_text(eski, encoding="utf-8")
        return {"gun": gun, "hata": o.get("hata") or "yazılmadı"}
    yeni = p.read_text(encoding="utf-8"); e, y, geri = bolumler(eski), bolumler(yeni), 0
    for u, b in y.items():
        if u in e and b.strip() != e[u].strip() and not (BEKLER in e[u] and BEKLER not in b):  # eski metin (OCR, elle düzeltme) korunur
            yeni = yeni.replace(b, e[u].rstrip("\n") + "\n"); geri += 1
    p.write_text(yeni, encoding="utf-8")
    return {"gun": gun, "korunan_eski_metin": geri, "kaybolan_madde": sorted(set(e) - set(y))}


def ocr_tamamla(gunler, dakika):
    """Bekleyen taranmış metinleri OCR'lar: kısa belge önce, 4'ü birden; her belge bitince dosya kaydedilir.
    Kalan süreye sığmayacak belgeye (sayfa başına ~6 sn) başlanmaz, sonraki çalışmaya kalır."""
    sys.path.insert(0, str(KOK / "araclar/ocr"))
    import ocr_cevir as oc
    bitis, isler, hata, cev, kilit = time.time() + dakika * 60, [], [], [], threading.Lock()

    def indir(x):
        g, url = x
        try:
            v = oc.getir(url)
            m = re.search(rb"Pages:\s+(\d+)", subprocess.run(["pdfinfo", "-"], input=v, capture_output=True).stdout) if v[:5] == b"%PDF-" else None
            return int(m[1]) if m else 1, g, url, v
        except Exception as e:
            hata.append([url, str(e)[:100]])

    def isle(x):
        sayfa, g, url, v = x
        if time.time() + min(sayfa, 80) * 6 > bitis:
            return
        try:
            metin, n = oc.ocr(v, url, 80)
        except Exception as e:
            hata.append([url, str(e)[:100]]); return
        with kilit:
            p = dosya(dt.date.fromisoformat(g)); s = p.read_text(encoding="utf-8")
            m = next(k for k in oc.bolumler(s) if k.group("url") == url)
            p.write_text(s[:m.start("govde")] + oc.NOT.format(sayfa=n, tarih=oc.tarih()) + "\n\n" + metin.strip() + "\n\n" + s[m.end("govde"):], encoding="utf-8")
            cev.append(url)
    bekler = [(g, m.group("url")) for g in gunler for m in oc.bolumler(dosya(dt.date.fromisoformat(g)).read_text(encoding="utf-8"))]
    with cf.ThreadPoolExecutor(4) as ex:
        isler = sorted((x for x in ex.map(indir, bekler) if x), key=lambda x: x[0])
        list(ex.map(isle, isler))
    bitti = set(cev)
    return {"cevrilen": len(cev), "hata": hata[:10], "bekleyen": [[u, n] for n, _, u, _ in isler if u not in bitti]}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--gun", type=int, default=10); ap.add_argument("--duzelt", action="store_true")
    ap.add_argument("--ocr", type=float, default=0, help="yeni taranmış metinler için dakika bütçesi")
    ap.add_argument("--bugun", help="YYYY-AA-GG (sınama için)"); a = ap.parse_args()
    b = dt.date.fromisoformat(a.bugun) if a.bugun else dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).date()
    with cf.ThreadPoolExecutor(6) as ex:
        s = [x for x in ex.map(bak, [b - dt.timedelta(days=i) for i in range(max(1, min(a.gun, 30)))]) if x]
    ek = [x for x in s if x.get("eksik")]
    o = {"bakilan": len(s), "eksik": ek, "hata": [x for x in s if x.get("hata")]}
    if a.duzelt:
        o["duzeltilen"] = [duzelt(x["gun"]) for x in ek]
    if a.ocr:
        o["ocr"] = ocr_tamamla([x["gun"] for x in s if not x.get("hata")], a.ocr)
    gunler = [b - dt.timedelta(days=i) for i in range(max(1, min(a.gun, 30)))]

    def hepsi():
        with cf.ThreadPoolExecutor(4) as ex:
            return list(ex.map(dogrula, gunler))
    o["dogrulama"] = hepsi()
    onar = [x["gun"] for x in o["dogrulama"] if x["sonuc"] in ("EKSİK MADDE", "GÜN DEPODA YOK")]
    if a.duzelt and onar:
        o["onarilan"] = [duzelt(g) for g in onar]
        if a.ocr:
            o["ocr_onarim"] = ocr_tamamla([g for g in onar if dosya(dt.date.fromisoformat(g)).exists()], a.ocr)
        o["dogrulama"] = hepsi()
    o["tam_mi"] = not o["hata"] and all(x["sonuc"] in ("TAM", "YAYIN YOK") for x in o["dogrulama"])
    print(json.dumps(o, ensure_ascii=False))


if __name__ == "__main__":
    main()
