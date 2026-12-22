#!/usr/bin/env python3
"""Resmî Gazete'nin 2000'li yıllarında sayfa görseli (GIF/JPG) olarak yayımlanan maddeleri Türkçe OCR ile metne çevirir.

rg_cek.py böyle maddelerde görsel adreslerini "[Görsel olarak yayımlanan bölümler]" başlığı altında listeler.
Bu betik her görseli indirir, tesseract ile okur ve listeyi "OCR İLE ÇEVRİLDİ" notlu metinle değiştirir;
her sayfanın kaynak görsel adresi korunur. Rakam ve tarihler dayanak gösterilmeden önce görselden teyit edilir.

Kullanım:
  python3 araclar/ocr/rg_gorsel_ocr.py --sure 100 [--is 4] [--yol resmi-gazete/2003]
  python3 araclar/ocr/rg_gorsel_ocr.py --oncelikli --sure 100   # yalnızca vergi, SGK, gümrük, ticaret, mali konular ve kanunlar
  python3 araclar/ocr/rg_gorsel_ocr.py --say [--oncelikli]
Yarıda kesilirse yeniden çalıştırmak yeterlidir; çevrilmiş maddeler atlanır. Son satır JSON özettir.
Gereken: tesseract (tur dil paketi).
"""
import argparse, concurrent.futures as cf, json, os, pathlib, re, subprocess, sys, time

KOK = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOK / "araclar" / "rg"))
import rg_cek

BASLIK = "[Görsel olarak yayımlanan bölümler]"
LISTE_RE = re.compile(re.escape(BASLIK) + r"\n((?:https?://\S+\n?)+)")
# Madde adı ya da başlığında aranır (büyük harfe çevrilmiş metin)
ONCELIK = re.compile(
    r"VERGİ|\bKDV\b|\bÖTV\b|KATMA DEĞER|ÖZEL TÜKETİM|\bHARÇ|DAMGA|GÜMRÜK|İTHALAT|İHRACAT|\bFAİZ|GECİKME ZAMMI|TEŞVİK|DEVLET YARDIM|"
    r"YATIRIM|SOSYAL GÜVENLİK|SİGORTA|\bSSK\b|BAĞ-KUR|EMEKLİ SANDIĞI|ASGARİ ÜCRET|KAMBİYO|TÜRK PARASI|SERBEST BÖLGE|TAHSİL|AMME|MALİYE|"
    r"MALİ MÜŞAVİR|MUHASEBE|MUHASEBAT|MİLLİ EMLAK|DEFTERDAR|SERMAYE PİYASASI|\bSERİ\s*:|BANKA|TİCARET|ŞİRKET|KOOPERATİF|KANUN HÜKMÜNDE|"
    r"GELİRLER GENEL|YENİDEN DEĞERLEME|ENFLASYON|BÜTÇE|DANIŞTAY|\bİHALE KANUNU|İHALELERİ|DÖNER SERMAYE|KAYNAK KULLANIMI|İSTİSNA|MUAFİYET|"
    r"TRANSİT|DAHİLDE İŞLEME|HARİÇTE İŞLEME|KAMU İHALE (?:TEBLİĞ|GENEL|YÖNETMELİ)|İŞ KANUNU|İŞYERİ|İŞ SAĞLIĞI|SİRKÜLER")
# Aylık firma listeleri (teşvik/izin belgeleri) ve kişi işlemleri: uzun, düzenleyici değil; önceliğe girmez
LISTE = re.compile(r"BELGE[^\n]*LİSTE|LİSTESİ[^\n]*BELGE|SEKTÖREL DAĞILIM|VEKÂLET ETME|VEKALET ETME")
KANUN = re.compile(r"^_[^·\n]*(?:KANUN|TBMM)", re.I)


def oncelikli_mi(bolum):
    """bolum: '### ad ... _kategori · Kaynak: ..._' ile başlayan madde metni."""
    bas = bolum[:1500].split("\n\n", 2)[:2]
    b = "\n".join(bas).replace("i", "İ").upper()
    if LISTE.search(b):
        return False
    return bool(ONCELIK.search(b)) or any(KANUN.search(x) for x in bas)


def listeler(s, oncelikli):
    """Çevrilecek görsel listeleri; oncelikli ise yalnızca ilgili maddelerdekiler."""
    for m in LISTE_RE.finditer(s):
        if oncelikli and not oncelikli_mi(s[max(0, s.rfind("\n### ", 0, m.start()) + 1):m.start()]):
            continue
        yield m


NOT = ("OCR İLE ÇEVRİLDİ (Tesseract, Türkçe; {n} görsel sayfa; {tarih}). Bu bölüm sitede görsel olarak yayımlanmıştır; "
       "rakam ve tarihleri kaynak görselden teyit ediniz.")


def oku(url):
    """(metin, hata) döndürür."""
    try:
        kod, veri = rg_cek.getir(url)
        if kod == 404 or not veri:
            return None, "404"
        r = subprocess.run(["tesseract", "-", "-", "-l", "tur", "--psm", "6"], input=veri, capture_output=True, timeout=180,
                           env={**os.environ, "OMP_THREAD_LIMIT": "1"})
        if r.returncode:
            return None, r.stderr.decode("utf-8", "replace")[-120:]
        return r.stdout.decode("utf-8", "replace").strip(), None
    except Exception as e:
        return None, str(e)[:120]


def dosya_isle(p, havuz, bitis, oncelikli=False):
    s = p.read_text(encoding="utf-8")
    sayfa = hata = 0
    parcalar, son = [], 0
    for m in listeler(s, oncelikli):
        if time.time() > bitis:
            break
        urller = m.group(1).split()
        sonuc = list(havuz.map(oku, urller))
        if all(h and h != "404" for _, h in sonuc):  # geçici hata: liste kalsın, sonraki çalıştırmada yeniden denensin
            hata += len(urller)
            continue
        ok = sum(1 for _, h in sonuc if not h)
        sayfa += ok; hata += len(urller) - ok
        g = [NOT.format(n=len(urller), tarih=time.strftime("%d.%m.%Y"))]
        for u, (t, h) in zip(urller, sonuc):
            g.append(f"[Görsel: {u}]\n" + (t if not h else f"METİN ÇIKARILAMADI ({'görsel sitede yok' if h == '404' else h})"))
        once = s[son:m.start()]
        i = once.rfind(rg_cek.GORSEL_NOTU + "\n\n")
        if i > once.rfind("\n### "):  # madde artık metne çevrildi
            once = once[:i] + once[i + len(rg_cek.GORSEL_NOTU) + 2:]
        parcalar += [once, "\n\n".join(g) + "\n"]
        son = m.end()
    if parcalar:
        s = "".join(parcalar) + s[son:]
        gecici = p.with_suffix(".tmp")
        gecici.write_text(s, encoding="utf-8")
        gecici.replace(p)
    return sayfa, hata


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sure", type=float, default=60, help="dakika bütçesi"); ap.add_argument("--is", type=int, default=4)
    ap.add_argument("--yol", default="resmi-gazete"); ap.add_argument("--say", action="store_true")
    ap.add_argument("--oncelikli", action="store_true")
    a = ap.parse_args()
    t0 = time.time(); bitis = t0 + a.sure * 60
    dosyalar = [p for p in sorted((KOK / a.yol).rglob("*.md"))
                if p.name != "README.md" and any(True for _ in listeler(p.read_text(encoding="utf-8"), a.oncelikli))]
    if a.say:
        n = sum(len(m.group(1).split()) for p in dosyalar for m in listeler(p.read_text(encoding="utf-8"), a.oncelikli))
        print(json.dumps({"dosya": len(dosyalar), "gorsel": n})); return
    sayfa = hata = biten = 0
    with cf.ThreadPoolExecutor(getattr(a, "is")) as havuz:
        for p in dosyalar:
            if time.time() > bitis:
                break
            s, h = dosya_isle(p, havuz, bitis, a.oncelikli); sayfa += s; hata += h; biten += 1
            if biten % 50 == 0:
                print(f"  {biten}/{len(dosyalar)} dosya, {sayfa} sayfa, {int(time.time() - t0)} sn", file=sys.stderr, flush=True)
    print(json.dumps({"dosya": biten, "bekleyen_dosya": len(dosyalar) - biten, "sayfa": sayfa, "hata": hata,
                      "sure_sn": int(time.time() - t0)}))


if __name__ == "__main__":
    main()
