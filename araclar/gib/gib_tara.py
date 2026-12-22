#!/usr/bin/env python3
"""GİB mevzuat taraması (gib.gov.tr portalı).

Kaynak: https://gib.gov.tr/api/gibportal/mevzuat/<tur>/list  (portalın kendi API'si)
Her kayıt gib/<klasor>/<id>-<baslik>.md olarak yazılır (künye + tam metin).

Kullanım:
  python3 araclar/gib/gib_tara.py tam [--ozelge-baslangic 2025-09-01]
      Tüm türleri baştan çeker. Özelgeler yalnızca verilen tarihten itibaren.
  python3 araclar/gib/gib_tara.py guncelle --gun 4
      Günlük artımlı tarama: tarihi son N gün içinde olan kayıtlar ile tarihi ne olursa olsun DEPODA
      OLMAYAN kayıtlar yazılır. Tamamı eski ve depoda olan bir sayfada durulur. Tarih alanı olmayan
      türlerde yalnızca ilk sayfa okunur. Kanun maddeleri taranmaz (değişiklikler Resmî Gazete
      taramasıyla izlenir).
      Özelgeler kendi tarihlerinden aylar sonra yayımlandığı için özelge listesinin son
      OZELGE_GUN günü her çalıştırmada okunur (kullanıcı talimatı, 22.12.2026).
  python3 araclar/gib/gib_tara.py guncelle
      Tümünü yeniden tarar (API güncellenme tarihine göre sıralamaya izin
      vermiyor), yalnızca yeni/değişen dosyaları yazar ve gib/GUNLUK.md'ye ekler.
      Özelgelerin tamamı tutulur (kullanıcı talebi, 23.11.2026); 5 yılı aşanlar künyede ve
      dizinde ⚠ ile işaretlenir, o gün 5 yılı dolanlar günlüğe yazılır.
"""
import argparse, json, os, re, sys, time, urllib.request, html as htmlmod
from datetime import datetime, timedelta, timezone

try:
    from bs4 import BeautifulSoup
except ImportError:
    sys.exit("pip install beautifulsoup4")

API = "https://gib.gov.tr/api/gibportal/mevzuat/{}/list"
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "gib")

# tur (API) -> (klasör, Türkçe ad, tarih alanı, sayı alanı)
TURLER = {
    "teblig":        ("tebligler",      "Tebliğ",               "resmiGazeteTarih", "resmiGazeteSayi"),
    "sirkuler":      ("sirkuler",       "Sirküler",             "sirkulerTarih",    "sirkulerNo"),
    "ozelge":        ("ozelgeler",      "Özelge",               "ozelgeTarih",      "ozelgeNo"),
    "icGenelge":     ("ic-genelgeler",  "İç Genelge",           "tarih",            "sayi"),
    "genelYazilar":  ("genel-yazilar",  "Genel Yazı",           "tarih",            "sayi"),
    "yonetmelikler": ("yonetmelikler",  "Yönetmelik",           "resmiGazeteTarih", "resmiGazeteSayi"),
    "bkk":           ("bkk",            "Bakanlar Kurulu Kararı","resmiGazeteTarih", "no"),
    "cbk":           ("cbk",            "Cumhurbaşkanı Kararı", "resmiGazeteTarih", "no"),
    "gerekce":       ("gerekceler",     "Kanun Gerekçesi",      None,               None),
    "kkdf":          ("kkdf",           "KKDF",                 "timeCreatedAt",    None),
    "taslak":        ("taslaklar",      "Taslak",               "timePublishedAt",  None),
    "uluslararasi-anlasma": ("uluslararasi", "Uluslararası Anlaşma", "creationDate", None),
}
OZELGE_GUN = 730  # günlük taramada özelge listesinin geriye doğru okunan süresi (yayım gecikmesi için)
BES_YIL_TURLER = {"ozelge"}  # 5 yıl kuralının uygulandığı belge türleri


def bes_yil_siniri(bugun=None):
    """Bugünden 5 yıl önceki tarih (YYYY-AA-GG). Bu tarihten eski belge 5 yılı aşmıştır."""
    b = bugun or datetime.now(timezone.utc).date()
    try:
        return b.replace(year=b.year - 5).isoformat()
    except ValueError:  # 29 Şubat
        return b.replace(year=b.year - 5, day=28).isoformat()


TR = str.maketrans("çğıöşüÇĞİÖŞÜâîû", "cgiosuCGIOSUaiu")


def istek(tur, sayfa, boyut, sirala, yon="DESC"):
    url = f"{API.format(tur)}?page={sayfa}&size={boyut}&sortFieldName={sirala}&sortType={yon}"
    govde = json.dumps({"status": 2, "deleted": False}).encode()
    for deneme in range(5):
        try:
            r = urllib.request.Request(url, data=govde, method="POST",
                                       headers={"Content-Type": "application/json",
                                                "User-Agent": "Mozilla/5.0 ymm-mevzuat-bankasi"})
            with urllib.request.urlopen(r, timeout=120) as y:
                return json.load(y)["resultContainer"]
        except Exception as e:
            print(f"  ! {tur} s{sayfa}: {e}; tekrar", file=sys.stderr)
            time.sleep(3 * (deneme + 1))
    raise RuntimeError(f"{tur} sayfa {sayfa} alınamadı")


def slug(s, n=70):
    s = re.sub(r"<[^>]+>", " ", s or "").translate(TR).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:n].rstrip("-") or "kayit"


def metne(html):
    if not html:
        return ""
    soup = BeautifulSoup(html, "html.parser")
    for im in soup.find_all("img", src=True):  # taranmış belge/tablo görselleri kaybolmasın
        im.replace_with(f"\n[Görsel: <{im['src']}>]\n")
    for a in soup.find_all("a", href=True):
        a.replace_with(f"{a.get_text(' ', strip=True)} <{a['href']}>")
    for tr in soup.find_all("tr"):
        hucre = [td.get_text(" ", strip=True) for td in tr.find_all(["td", "th"], recursive=False)]
        tr.replace_with(" | ".join(h for h in hucre if h) + "\n")
    for br in soup.find_all("br"):
        br.replace_with("\n")
    for p in soup.find_all(["p", "div", "li", "h1", "h2", "h3", "h4"]):
        p.append("\n")
    t = htmlmod.unescape(soup.get_text())
    t = re.sub(r"[ \t\xa0]+", " ", t)
    t = re.sub(r" *\n *", "\n", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def tarih(k, alan):
    v = k.get(alan) if alan else None
    return (v or "")[:10]


def yaz(tur, k):
    klasor, ad, ta, sa = TURLER[tur]
    d = os.path.join(KOK, klasor)
    os.makedirs(d, exist_ok=True)
    yol = os.path.join(d, f"{k['id']}-{slug(k.get('title'))}.md")
    for eski in os.listdir(d):  # başlık değiştiyse eski dosyayı kaldır
        if eski.startswith(f"{k['id']}-") and os.path.join(d, eski) != yol:
            os.remove(os.path.join(d, eski))
    baslik = re.sub(r"<[^>]+>", " ", k.get("title") or "").strip()
    maddeler = [re.sub(r"<[^>]+>", " ", m.get("title") or "").strip() for m in (k.get("maddeList") or [])]
    dosyalar = k.get("fileNames") or []
    satir = [
        "---",
        f"tur: {ad}",
        f"gib_id: {k['id']}",
        f"baslik: {json.dumps(baslik, ensure_ascii=False)}",
        f"tarih: {tarih(k, ta)}",
        f"sayi: {json.dumps(str(k.get(sa) or '') if sa else '', ensure_ascii=False)}",
        f"kanun: {json.dumps(((k.get('kanunNo') or '') + ' ' + (k.get('kanunTitle') or '')).strip(), ensure_ascii=False)}",
        f"kaynak: {k.get('siteLink') or k.get('link') or ''}",
        f"gib_guncelleme: {(k.get('updated_at') or '')[:19]}",
    ] + ([f"bes_yil: {('ASILDI' if tarih(k, ta) < bes_yil_siniri() else 'gecerli') if tarih(k, ta) else 'TARIHSIZ'}"]
         if tur in BES_YIL_TURLER else []) + [
        f"alindi: {datetime.now(timezone.utc).strftime('%Y-%m-%d')}",
        "---", "", f"# {baslik}", "",
    ]
    if maddeler:
        satir += ["**İlgili maddeler:** " + "; ".join(maddeler), ""]
    if dosyalar:
        satir += ["**Ekler:** " + ", ".join(
            f"<https://cdn.gib.gov.tr/api/gibportal-file/file/getFile?objectKey={f}>" for f in dosyalar), ""]
    satir += [metne(k.get("description")) or "_(Metin GİB portalında yok; kaynak bağlantısına veya eklere bakınız.)_", ""]
    yeni = "\n".join(satir)
    if os.path.exists(yol):
        eski = open(yol, encoding="utf-8").read()
        if re.sub(r"\nalindi: .*", "", eski) == re.sub(r"\nalindi: .*", "", yeni):
            return yol, False
    open(yol, "w", encoding="utf-8").write(yeni)
    return yol, True


def dizin_yaz():
    toplam = []
    for tur, (klasor, ad, *_ ) in TURLER.items():
        d = os.path.join(KOK, klasor)
        if not os.path.isdir(d):
            continue
        kayit = []
        for f in os.listdir(d):
            if not f.endswith(".md") or f == "README.md":
                continue
            bas = open(os.path.join(d, f), encoding="utf-8").read(3000)
            g = lambda a: (re.search(rf"\n{a}: (.*)", bas) or [None, ""])[1].strip().strip('"')
            kayit.append((g("tarih"), g("sayi"), g("kanun"), g("baslik"), f, g("bes_yil")))
        kayit.sort(key=lambda x: x[0], reverse=True)
        bes = tur in BES_YIL_TURLER
        asan = sum(1 for x in kayit if x[5] == "ASILDI")
        with open(os.path.join(d, "README.md"), "w", encoding="utf-8") as o:
            o.write(f"# GİB {ad} dizini ({len(kayit)} kayıt)\n\nKaynak: gib.gov.tr mevzuat. En yeni üstte.\n\n")
            if bes:
                o.write(f"**5 yıl sınırı:** {bes_yil_siniri()} tarihinden eski belgeler 5 yılı aşmıştır "
                        f"(⚠ işaretli, {asan} kayıt). GİB'de tarihi girilmemiş özelgeler \"? tarihsiz\" ile gösterilir.\n\n| Tarih | 5 yıl | Sayı | Kanun | Başlık |\n|---|---|---|---|---|\n")
            else:
                o.write("| Tarih | Sayı | Kanun | Başlık |\n|---|---|---|---|\n")
            for t, s, kn, b, f, by in kayit:
                b = b.replace("|", "/")
                isaret = ({"ASILDI": " | ⚠ aşıldı", "TARIHSIZ": " | ? tarihsiz"}.get(by, " | ✓")) if bes else ""
                o.write(f"| {t}{isaret} | {s.replace('|','/')} | {kn} | [{b}]({f}) |\n")
        toplam.append((ad, klasor, len(kayit)))
    return toplam


def durum_oku():
    p = os.path.join(KOK, "_durum.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def durum_yaz(d):
    os.makedirs(KOK, exist_ok=True)
    json.dump(d, open(os.path.join(KOK, "_durum.json"), "w"), ensure_ascii=False, indent=1)


def tara(ozelge_bas, gun_siniri=None):
    """Tüm türleri çeker; yalnızca yeni/değişen dosyaları yazar ve listesini döndürür.
    gun_siniri (YYYY-AA-GG) verilirse tarihi bu günden yeni olanlar ile depoda olmayanlar işlenir."""
    degisen = []
    for tur, (klasor, ad, ta, _) in TURLER.items():
        d_yol = os.path.join(KOK, klasor)
        depoda = {f.split("-", 1)[0] for f in os.listdir(d_yol) if f[0].isdigit()} if os.path.isdir(d_yol) else set()
        sinir = gun_siniri
        if gun_siniri and tur == "ozelge":
            sinir = min(gun_siniri, (datetime.now(timezone.utc).date() - timedelta(days=OZELGE_GUN)).isoformat())
        sirala = ta if tur == "ozelge" else "id"
        sayfa, n = 0, 0
        boyut = 100 if gun_siniri else 500
        while True:
            rc = istek(tur, sayfa, boyut, sirala)
            dur = False
            icerik = rc.get("content") or []
            if gun_siniri:
                if not ta:  # tarih alanı yok: yalnızca ilk sayfa
                    dur = True
                elif icerik and all(tarih(k, ta) and tarih(k, ta) < sinir and str(k["id"]) in depoda for k in icerik):
                    dur = True
            for k in icerik:
                if tur == "ozelge" and tarih(k, ta) and tarih(k, ta) < ozelge_bas:
                    dur = True
                    break
                if gun_siniri and ta and str(k["id"]) in depoda and (not tarih(k, ta) or tarih(k, ta) < sinir):
                    continue
                yol, d = yaz(tur, k)
                n += 1
                if d:
                    degisen.append((ad, tarih(k, ta), re.sub(r"<[^>]+>", " ", k.get("title") or "").strip(),
                                    os.path.relpath(yol, KOK)))
            print(f"{ad}: sayfa {sayfa+1}/{rc.get('totalPages')} -> {n}", flush=True)
            sayfa += 1
            if dur or sayfa >= (rc.get("totalPages") or 0):
                break
    return degisen


KANUN_LISTE = "https://gib.gov.tr/api/gibportal/mevzuat/kanun/filterList?page=0&size=1000&sortFieldName=priority&sortType=ASC"
MADDE_LISTE = ("https://gib.gov.tr/api/gibportal/mevzuat/madde/findByKanunId?kanunId={}&status=2"
               "&page=0&size=5000&sortFieldName=id&sortType=ASC")


def _getir(url, govde=None):
    for deneme in range(5):
        try:
            r = urllib.request.Request(url, data=govde, method="POST" if govde else "GET",
                                       headers={"Content-Type": "application/json",
                                                "User-Agent": "Mozilla/5.0 ymm-mevzuat-bankasi"})
            with urllib.request.urlopen(r, timeout=180) as y:
                return json.load(y)["resultContainer"]
        except Exception as e:
            print(f"  ! {url[:90]}: {e}; tekrar", file=sys.stderr)
            time.sleep(3 * (deneme + 1))
    raise RuntimeError(f"alınamadı: {url}")


def _yaz_degisirse(yol, yeni):
    if os.path.exists(yol):
        eski = open(yol, encoding="utf-8").read()
        if re.sub(r"\nalindi: .*", "", eski) == re.sub(r"\nalindi: .*", "", yeni):
            return False
    open(yol, "w", encoding="utf-8").write(yeni)
    return True


def kanunlari_tara():
    """GİB'deki tüm kanunları madde madde gib/kanunlar/<no>-<ad>/ altına yazar."""
    kok = os.path.join(KOK, "kanunlar")
    os.makedirs(kok, exist_ok=True)
    bugun = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    kanunlar = _getir(KANUN_LISTE, json.dumps({"status": 2, "deleted": False}).encode())["content"]
    degisen, dizin, gecerli_klasor = [], [], set()
    for kn in kanunlar:
        no = (kn.get("kanunNo") or str(kn["id"])).strip()
        ad = re.sub(r"<[^>]+>", " ", kn.get("title") or "").strip()
        klasor = f"{slug(no, 12)}-{slug(ad, 50)}"
        d = os.path.join(kok, klasor)
        os.makedirs(d, exist_ok=True)
        gecerli_klasor.add(klasor)
        maddeler = _getir(MADDE_LISTE.format(kn["id"]))["content"]
        maddeler.sort(key=lambda m: (m.get("priority") or 10**9, m["id"]))
        gecerli, satirlar = set(), []
        for sira, m in enumerate(maddeler, 1):
            mb = re.sub(r"<[^>]+>", " ", m.get("title") or "").strip()
            f = f"{sira:04d}-{m['id']}-{slug(mb, 50)}.md"
            gecerli.add(f)
            metin = metne(m.get("description")) or "_(Metin GİB portalında yok.)_"
            yeni = "\n".join([
                "---", "tur: Kanun maddesi", f"kanun: {json.dumps(no + ' ' + ad, ensure_ascii=False)}",
                f"gib_kanun_id: {kn['id']}", f"gib_madde_id: {m['id']}",
                f"madde: {json.dumps(mb, ensure_ascii=False)}", f"kaynak: {m.get('siteLink') or ''}",
                f"gib_guncelleme: {(m.get('updated_at') or '')[:19]}", f"alindi: {bugun}", "---", "",
                f"# {no} sayılı {ad} — {mb}", "", metin, ""])
            if _yaz_degisirse(os.path.join(d, f), yeni):
                degisen.append(("Kanun maddesi", (m.get("updated_at") or "")[:10], f"{no} s.K. {mb}",
                                os.path.relpath(os.path.join(d, f), KOK)))
            satirlar.append(f"| {sira} | [{mb.replace('|', '/')}]({f}) | {(m.get('updated_at') or '')[:10]} |")
        for f in os.listdir(d):  # GİB'den kaldırılan / yeniden adlandırılan maddeler
            if f.endswith(".md") and f != "README.md" and f not in gecerli:
                os.remove(os.path.join(d, f))
        rg = (kn.get("resmiGazeteTarih") or "")[:10]
        _yaz_degisirse(os.path.join(d, "README.md"),
                       f"# {no} sayılı {ad}\n\nKaynak: https://gib.gov.tr/mevzuat/kanun/{kn['id']} "
                       f"(GİB). Resmî Gazete: {rg} / {kn.get('resmiGazeteSayi') or ''}. "
                       f"{len(maddeler)} madde. GİB metni maddelerin önceki hallerini de içerir; "
                       f"güncel resmî konsolide metin için depodaki `kanunlar/` klasörüne de bakınız.\n\n"
                       "| Sıra | Madde | GİB güncelleme |\n|---|---|---|\n" + "\n".join(satirlar) + "\n")
        dizin.append((no, ad, len(maddeler), klasor))
        print(f"Kanun {no}: {len(maddeler)} madde", flush=True)
    for k in os.listdir(kok):
        if os.path.isdir(os.path.join(kok, k)) and k not in gecerli_klasor:
            print(f"  uyarı: GİB listesinde artık olmayan klasör: {k}")
    _yaz_degisirse(os.path.join(kok, "README.md"),
                   f"# GİB kanunları ({len(dizin)} kanun, madde madde)\n\nKaynak: gib.gov.tr mevzuat → kanunlar.\n\n"
                   "| Kanun No | Adı | Madde | Klasör |\n|---|---|---|---|\n" + "".join(
                       f"| {n} | {a.replace('|', '/')} | {c} | [{k}]({k}/README.md) |\n" for n, a, c, k in dizin))
    return degisen


def bes_yil_guncelle(sinir, onceki_sinir):
    """Özelge dosyalarındaki "bes_yil:" satırını bugünkü 5 yıl sınırına göre düzeltir ve
    önceki taramadan bu yana 5 yılı dolanları döndürür. (Eskiden satır yalnızca dosya yazılırken
    belirleniyordu; süresi sonradan dolan özelge dizinde "geçerli" görünmeye devam ediyordu.)"""
    yeni_asan = []
    for tur in BES_YIL_TURLER:
        kl = TURLER[tur][0]
        for f in os.listdir(os.path.join(KOK, kl)):
            if not (f[0].isdigit() and f.endswith(".md")):
                continue
            yol = os.path.join(KOK, kl, f)
            tam = open(yol, encoding="utf-8").read()
            bas = tam.split("\n---", 1)[0]
            t = (re.search(r"\ntarih: (.*)", bas) or [None, ""])[1].strip()
            if t and onceki_sinir <= t < sinir:
                yeni_asan.append((TURLER[tur][1], t, f))
            beklenen = ("ASILDI" if t < sinir else "gecerli") if t else "TARIHSIZ"
            m = re.search(r"\nbes_yil: (.*)", bas)
            if m and m.group(1).strip() != beklenen:
                open(yol, "w", encoding="utf-8").write(
                    tam.replace(f"\nbes_yil: {m.group(1)}", f"\nbes_yil: {beklenen}", 1))
    return yeni_asan


def calistir(ozelge_bas, gunluk, gun=0):
    durum = durum_oku()
    gun_siniri = (datetime.now(timezone.utc).date() - timedelta(days=gun)).isoformat() if gun else None
    sinir = bes_yil_siniri()
    ozelge_bas = ozelge_bas or min(durum.get("ozelge_baslangic", sinir), sinir)
    onceki_sinir = durum.get("bes_yil_siniri", sinir)
    degisen = tara(ozelge_bas, gun_siniri) + ([] if gun_siniri else kanunlari_tara())
    yeni_asan = bes_yil_guncelle(sinir, onceki_sinir)
    durum["bes_yil_siniri"] = sinir
    simdi = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    durum.update(son_tarama=simdi, ozelge_baslangic=min(ozelge_bas, durum.get("ozelge_baslangic", ozelge_bas)))
    durum_yaz(durum)
    dizin_yaz()
    if gunluk and (degisen or yeni_asan):
        g = os.path.join(KOK, "GUNLUK.md")
        eski = open(g, encoding="utf-8").read() if os.path.exists(g) else "# GİB mevzuat değişiklik günlüğü\n"
        bas, _, govde = eski.partition("\n")
        blok = f"\n## {simdi[:10]} taraması ({len(degisen)} yeni/güncellenen)\n\n" + "".join(
            f"- **{a}** {t} — [{b}]({y})\n" for a, t, b, y in degisen)
        if yeni_asan:
            blok += f"\n**5 yılı dolan belgeler ({len(yeni_asan)}):**\n\n" + "".join(
                f"- ⚠ {a} {t} — {f}\n" for a, t, f in yeni_asan)
        open(g, "w", encoding="utf-8").write(bas + "\n" + blok + govde)
    print(json.dumps({"degisen": len(degisen), "liste": degisen[:50], "bes_yil_siniri": sinir, "gun_siniri": gun_siniri,
                      "bes_yili_yeni_dolan": yeni_asan}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kip", choices=["tam", "guncelle", "dizin"])
    ap.add_argument("--ozelge-baslangic", default=None)
    ap.add_argument("--gun", type=int, default=0, help="yalnızca son N günün kayıtları (0: tümü)")
    a = ap.parse_args()
    if a.kip in ("tam", "guncelle"):
        calistir(a.ozelge_baslangic, gunluk=(a.kip == "guncelle"), gun=a.gun)
    else:
        s = bes_yil_siniri()
        print(len(bes_yil_guncelle(s, s)), "yeni dolan;", dizin_yaz())
