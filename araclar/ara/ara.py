#!/usr/bin/env python3
"""Mevzuat bankası yerel arama aracı (SQLite FTS5 + kural tabanlı atıf haritası).

Yapay zekâ kullanmaz; aynı girdi her zaman aynı sonucu verir.
Dizin dosyası depoya girmez (.dizin/ klasörü .gitignore'dadır), her makinede kurulur.

Kullanım
  python3 araclar/ara/ara.py kur                     # dizini sıfırdan kur (~birkaç dk)
  python3 araclar/ara/ara.py kur --guncelle          # yalnız değişen/yeni dosyaları işle
  python3 araclar/ara/ara.py ara "kdv iadesi teminat" [-n 20] [--yol gib/ozelgeler] [--yil 2020-2026]
  python3 araclar/ara/ara.py ara '"kanun yararına" bozma' # tırnak = tam ifade
  python3 araclar/ara/ara.py atif "KDVK 29"          # 3065 s.K. 29. maddeye atıf yapan belgeler
  python3 araclar/ara/ara.py atif 3065               # kanuna (madde fark etmeksizin) atıflar
  python3 araclar/ara/ara.py atif "E2020/6223"       # Danıştay esas numarasına atıflar
  python3 araclar/ara/ara.py madde "VUK 359"         # depodaki madde metninin dosya yolu ve metni
  python3 araclar/ara/ara.py atiflari <dosya-yolu>   # bir belgenin içindeki tüm atıflar
  python3 araclar/ara/ara.py durum                   # dizin istatistiği

Arama Türkçe karakter ve büyük/küçük harf duyarsızdır (İ/ı/I/i, ş/s, ğ/g, ç/c, ö/o, ü/u eşlenir).
Kelime sonuna * konursa önek araması yapılır: iade* -> iade, iadesi, iadesinin ...
"""
import argparse
import hashlib
import multiprocessing
import os
import re
import sqlite3
import sys
import signal
import time

signal.signal(signal.SIGPIPE, signal.SIG_DFL)

KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DB = os.path.join(KOK, ".dizin", "mevzuat.db")
UZANTI = (".md", ".txt")
ATLA_KLASOR = {".git", ".dizin", "node_modules", "__pycache__"}
AZAMI_BOYUT = 32 * 1024 * 1024  # bütçe eklerini taşıyan RG günleri 10-25 MB

# Kısaltma -> kanun numarası (yalnız depoda yer alan ve meslekte yerleşik kısaltmalar)
KISALTMA = {
    "vuk": "213", "kdvk": "3065", "gvk": "193", "kvk": "5520", "otvk": "4760", "otv": "4760",
    "dvk": "488", "hk": "492", "aatuhk": "6183", "iyuk": "2577", "ttk": "6102", "vivk": "7338",
    "mtvk": "197", "emlak": "1319", "gk": "4458", "sgk": "5510", "hmk": "6100", "tbk": "6098",
}
KANUN_ADI = {
    "213": "Vergi Usul Kanunu", "3065": "Katma Değer Vergisi Kanunu", "193": "Gelir Vergisi Kanunu",
    "5520": "Kurumlar Vergisi Kanunu", "4760": "Özel Tüketim Vergisi Kanunu", "488": "Damga Vergisi Kanunu",
    "492": "Harçlar Kanunu", "6183": "Amme Alacaklarının Tahsil Usulü Hk. Kanun", "2577": "İdari Yargılama Usulü Kanunu",
    "6102": "Türk Ticaret Kanunu", "7338": "Veraset ve İntikal Vergisi Kanunu", "197": "Motorlu Taşıtlar Vergisi Kanunu",
    "1319": "Emlak Vergisi Kanunu", "4458": "Gümrük Kanunu", "5510": "Sosyal Sigortalar ve GSS Kanunu",
}

_TR = str.maketrans({
    "İ": "i", "I": "i", "ı": "i", "Ş": "s", "ş": "s", "Ğ": "g", "ğ": "g", "Ç": "c", "ç": "c",
    "Ö": "o", "ö": "o", "Ü": "u", "ü": "u", "Â": "a", "â": "a", "Î": "i", "î": "i", "Û": "u", "û": "u",
    "’": "'", "‘": "'", "`": "'",
})


def norm(s: str) -> str:
    """Türkçe katlama: karakter sayısını korur (her harf tek harfe eşlenir)."""
    return s.translate(_TR).lower()


# ---------------------------------------------------------------- atıf çıkarma (normalize metin üzerinde)
_EK = r"(?:'?\s*(?:inci|nci|uncu|ncu|ıncı|ncı|üncü|ncü)|\.)?"
RE_SAYILI = re.compile(r"\b(\d{3,4})\s*sayili\b")
RE_KISA = re.compile(r"\b(" + "|".join(sorted(KISALTMA, key=len, reverse=True)) + r")\b")
RE_MADDE = re.compile(
    r"\b(ek\s+|gecici\s+|mukerrer\s+)?(\d{1,3})(?:\s*/\s*([0-9]{1,2}|[a-z]{1,2})\b)?\s*" + _EK + r"\s*madde"
)
RE_KISA_MD = re.compile(
    r"\b(" + "|".join(sorted(KISALTMA, key=len, reverse=True)) + r")\b\.?\s*(?:md\.?|m\.|madde)\s*(\d{1,3})(?:\s*/\s*([0-9]{1,2}|[a-z]{1,2})\b)?"
)
RE_DOGRUDAN = re.compile(r"\b(\d{3,4})\s*sayili\s+[^.;:\"()]{0,120}?kanun\w*(?:'\w+)?\s*$")
RE_DOGRUDAN_KISA = re.compile(r"\b(vuk|kdvk|gvk|kvk|otvk|dvk|aatuhk|iyuk|ttk|vivk|mtvk)\b(?:'\w+)?\s*$")
RE_AYNI = re.compile(r"\bayni\s+kanun|\bsoz\s+konusu\s+kanun|\bbu\s+kanun")
RE_KARAR = re.compile(
    r"\be(?:sas)?\s*(?:no)?\s*[:.]?\s*(\d{4})\s*/\s*(\d{1,6})\s*[,;]?\s*k(?:arar)?\s*(?:no)?\s*[:.]?\s*(\d{4})\s*/\s*(\d{1,6})"
)


def atiflari_cikar(n: str, kendi_kanun: str | None = None):
    """Normalize metinden (tip, hedef) kümesi döndürür.
    tip: 'kanun' -> '3065' ; 'madde' -> '3065:29' / '3065:10/b' / '3065:gecici-5' ; 'karar' -> 'E2020/6223-K2021/3075'
    """
    out = set()
    # kanun anma noktaları (konum -> numara)
    anma = []
    for m in RE_SAYILI.finditer(n):
        anma.append((m.start(), m.end(), m.group(1)))
        out.add(("kanun", m.group(1)))
    for m in RE_KISA.finditer(n):
        no = KISALTMA[m.group(1)]
        if m.group(1) in ("hk", "gk", "sgk", "emlak", "otv"):
            continue  # belirsiz kısaltmalar yalnız 'md.' ile birlikte sayılır (RE_KISA_MD)
        anma.append((m.start(), m.end(), no))
        out.add(("kanun", no))
    anma.sort()
    for m in RE_KISA_MD.finditer(n):
        no = KISALTMA[m.group(1)]
        md = m.group(2) + (("/" + m.group(3)) if m.group(3) else "")
        out.add(("kanun", no))
        out.add(("madde", f"{no}:{md}"))
    # "N'inci maddesi" -> öncesindeki en yakın kanun anması (220 karakter içinde) ya da "aynı kanun"
    son_kanun = None
    ai = 0
    for m in RE_MADDE.finditer(n):
        s = m.start()
        while ai < len(anma) and anma[ai][1] <= s:
            son_kanun = (anma[ai][1], anma[ai][2])
            ai += 1
        hedef = None
        pen = n[max(0, s - 160):s]
        d = RE_DOGRUDAN.search(pen)
        if d:
            hedef = d.group(1)
        elif (k := RE_DOGRUDAN_KISA.search(pen)):
            hedef = KISALTMA[k.group(1)]
        elif RE_AYNI.search(n[max(0, s - 60):s]) and son_kanun:
            hedef = son_kanun[1]
        elif son_kanun and s - son_kanun[0] <= 220:
            hedef = son_kanun[1]
        if hedef is None and kendi_kanun and re.search(r"\bbu\s+kanun", n[max(0, s - 60):s]):
            hedef = kendi_kanun
        if not hedef:
            continue
        on = (m.group(1) or "").strip()
        md = m.group(2) + (("/" + m.group(3)) if m.group(3) else "")
        if on:
            md = f"{on}-{md}"
        out.add(("madde", f"{hedef}:{md}"))
    for m in RE_KARAR.finditer(n):
        out.add(("karar", f"E{m.group(1)}/{m.group(2)}-K{m.group(3)}/{m.group(4)}"))
    return out


# ---------------------------------------------------------------- dosya okuma
RE_FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def on_bilgi(metin: str):
    fm = {}
    m = RE_FM.match(metin)
    if m:
        for satir in m.group(1).splitlines():
            if ":" in satir and not satir.startswith(" "):
                k, v = satir.split(":", 1)
                fm[k.strip().lower()] = v.strip().strip('"').strip("'")
    baslik = fm.get("baslik") or fm.get("başlık") or fm.get("title")
    if not baslik:
        for satir in metin.splitlines()[:40]:
            if satir.startswith("#"):
                baslik = satir.lstrip("#").strip()
                break
    tarih = fm.get("tarih") or fm.get("karar_tarihi") or fm.get("rg_tarihi") or ""
    yil = None
    t = re.search(r"(19|20)\d\d", tarih)
    if t:
        yil = int(t.group(0))
    return {
        "tur": fm.get("tur") or fm.get("tür") or "",
        "baslik": (baslik or "")[:300],
        "tarih": tarih[:20],
        "yil": yil,
        "kaynak": fm.get("kaynak") or fm.get("url") or "",
    }


def dosyalari_gez():
    for kok, klasorler, dosyalar in os.walk(KOK):
        klasorler[:] = sorted(k for k in klasorler if k not in ATLA_KLASOR)
        for d in sorted(dosyalar):
            if d.lower().endswith(UZANTI):
                yield os.path.join(kok, d)


def kendi_kanun_no(yol: str):
    m = re.search(r"kanunlar/(?:tum/)?(?:[a-z-]*?-)?(\d{3,4})(?:-|/)", yol)
    return m.group(1) if m else None


# ---------------------------------------------------------------- veritabanı
SEMA = """
CREATE TABLE IF NOT EXISTS belge(id INTEGER PRIMARY KEY, yol TEXT UNIQUE, klasor TEXT, tur TEXT, baslik TEXT,
  tarih TEXT, yil INTEGER, kaynak TEXT, boyut INTEGER, ozet TEXT);
CREATE VIRTUAL TABLE IF NOT EXISTS fts USING fts5(baslik, metin, content='', contentless_delete=1,
  tokenize="unicode61 remove_diacritics 2");
CREATE TABLE IF NOT EXISTS atif(belge INTEGER, tip TEXT, hedef TEXT);
CREATE INDEX IF NOT EXISTS atif_hedef ON atif(tip, hedef);
CREATE INDEX IF NOT EXISTS atif_belge ON atif(belge);
CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY, v TEXT);
"""


def baglan():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    c = sqlite3.connect(DB)
    c.execute("PRAGMA journal_mode=WAL")
    c.execute("PRAGMA synchronous=OFF")
    c.executescript(SEMA)
    return c


_ESKI = {}  # yol -> (belge no, özet); işçi süreçler fork ile devralır


def _isle(yol):
    """İşçi süreç: dosyayı okur, normalize eder, atıfları çıkarır. Değişmemişse yalnızca yolu döndürür."""
    rel = os.path.relpath(yol, KOK)
    try:
        if os.path.getsize(yol) > AZAMI_BOYUT:
            return rel, None
        with open(yol, "rb") as f:
            ham = f.read()
    except OSError:
        return rel, None
    oz = hashlib.sha1(ham).hexdigest()
    if rel in _ESKI and _ESKI[rel][1] == oz:
        return rel, None
    metin = ham.decode("utf-8", "replace")
    bi = on_bilgi(metin)
    n = norm(metin)
    return rel, (oz, len(ham), bi, norm(bi["baslik"]), n, atiflari_cikar(n, kendi_kanun_no(rel)))


def _sonuclar():
    """Dosyaları sırayı bozmadan işler; Linux/macOS'ta çekirdekler arasında bölüşür."""
    yollar = list(dosyalari_gez())
    n = min(os.cpu_count() or 1, 8)
    if n > 1 and "fork" in multiprocessing.get_all_start_methods():
        with multiprocessing.get_context("fork").Pool(n) as havuz:
            yield from havuz.imap(_isle, yollar, chunksize=16)
    else:
        yield from map(_isle, yollar)


def kur(guncelle=False):
    if not guncelle and os.path.exists(DB):
        for ek in ("", "-wal", "-shm"):
            if os.path.exists(DB + ek):
                os.remove(DB + ek)
    c = baglan()
    eski = {}
    if guncelle:
        eski = {y: (i, oz) for i, y, oz in c.execute("SELECT id, yol, ozet FROM belge")}
    t0 = time.time()
    gorulen = set()
    eklenen = degisen = 0
    _ESKI.clear()
    _ESKI.update(eski)
    for i, (rel, x) in enumerate(_sonuclar(), 1):
        gorulen.add(rel)
        if x is None:
            continue
        oz, boyut, bi, baslik, n, at = x
        if rel in eski:
            bid = eski[rel][0]
            c.execute("DELETE FROM fts WHERE rowid=?", (bid,))
            c.execute("DELETE FROM atif WHERE belge=?", (bid,))
            c.execute("DELETE FROM belge WHERE id=?", (bid,))
            degisen += 1
        else:
            eklenen += 1
        klasor = "/".join(rel.split("/")[:2])
        cur = c.execute(
            "INSERT INTO belge(yol,klasor,tur,baslik,tarih,yil,kaynak,boyut,ozet) VALUES(?,?,?,?,?,?,?,?,?)",
            (rel, klasor, bi["tur"], bi["baslik"], bi["tarih"], bi["yil"], bi["kaynak"], boyut, oz),
        )
        bid = cur.lastrowid
        c.execute("INSERT INTO fts(rowid, baslik, metin) VALUES(?,?,?)", (bid, baslik, n))
        if at:
            c.executemany("INSERT INTO atif VALUES(?,?,?)", [(bid, t, h) for t, h in at])
        if i % 5000 == 0:
            c.commit()
            print(f"  {i} dosya, {time.time() - t0:.0f} sn", flush=True)
    silinen = 0
    if guncelle:
        for rel, (bid, _) in eski.items():
            if rel not in gorulen:
                c.execute("DELETE FROM fts WHERE rowid=?", (bid,))
                c.execute("DELETE FROM atif WHERE belge=?", (bid,))
                c.execute("DELETE FROM belge WHERE id=?", (bid,))
                silinen += 1
    c.execute("INSERT OR REPLACE INTO meta VALUES('kuruldu', ?)", (time.strftime("%Y-%m-%d %H:%M"),))
    c.commit()
    c.execute("INSERT INTO fts(fts) VALUES('optimize')")
    c.commit()
    print(f"Tamam: {eklenen} yeni, {degisen} değişen, {silinen} silinen; {time.time() - t0:.0f} sn -> {os.path.relpath(DB, KOK)}")


# ---------------------------------------------------------------- sorgular
def fts_sorgu(q: str) -> str:
    """Kullanıcı ifadesini FTS5 sorgusuna çevirir. Tırnak içi ifade korunur; * önek; VEYA/OR, DEĞİL/NOT desteklenir."""
    q = norm(q)
    parca = re.findall(r'"[^"]+"|\S+', q)
    out = []
    for p in parca:
        if p in ("veya", "or"):
            out.append("OR")
        elif p in ("degil", "not"):
            out.append("NOT")
        elif p.startswith('"'):
            out.append('"' + re.sub(r"[^\w\s]", " ", p.strip('"')).strip() + '"')
        else:
            yildiz = p.endswith("*")
            w = re.sub(r"[^\w]", " ", p).split()
            for j, x in enumerate(w):
                out.append(f'"{x}"' + ("*" if yildiz and j == len(w) - 1 else ""))
    return " ".join(out)


def parca_bul(yol_abs: str, terimler, gen=220):
    try:
        with open(yol_abs, encoding="utf-8", errors="replace") as f:
            metin = f.read()
    except OSError:
        return ""
    metin = RE_FM.sub("", metin, count=1)
    n = norm(metin)
    en_iyi, en_puan = None, 0
    for t in terimler:
        for m in re.finditer(re.escape(t), n):
            s = m.start()
            pencere = n[max(0, s - gen // 2): s + gen]
            puan = sum(1 for u in terimler if u in pencere)
            if puan > en_puan:
                en_iyi, en_puan = s, puan
            break
    if en_iyi is None:
        return ""
    a = max(0, en_iyi - gen // 3)
    return " ".join(metin[a:a + gen].split())


def cmd_ara(a):
    c = baglan()
    q = fts_sorgu(a.sorgu)
    kosul, par = [], [q]
    if a.yol:
        kosul.append("b.yol LIKE ?")
        par.append(a.yol.rstrip("/") + "%")
    if a.yil:
        y = a.yil.split("-")
        kosul.append("b.yil BETWEEN ? AND ?")
        par += [int(y[0]), int(y[-1])]
    ek = (" AND " + " AND ".join(kosul)) if kosul else ""
    sql = (f"SELECT b.yol, b.baslik, b.tarih, bm25(fts, 4.0, 1.0) AS p FROM fts JOIN belge b ON b.id=fts.rowid "
           f"WHERE fts MATCH ?{ek} ORDER BY p LIMIT ?")
    par.append(a.n)
    try:
        sonuc = c.execute(sql, par).fetchall()
    except sqlite3.OperationalError as e:
        sys.exit(f"Sorgu hatası: {e}  (FTS sorgusu: {q})")
    toplam = c.execute(f"SELECT count(*) FROM fts JOIN belge b ON b.id=fts.rowid WHERE fts MATCH ?{ek}", par[:-1]).fetchone()[0]
    terimler = [t.strip('"*') for t in re.findall(r'"[^"]+"\*?', q)]
    print(f"{toplam} belge eşleşti; ilk {len(sonuc)} gösteriliyor  [sorgu: {q}]\n")
    for i, (yol, baslik, tarih, p) in enumerate(sonuc, 1):
        print(f"{i:>2}. {yol}" + (f"  ({tarih})" if tarih else ""))
        if baslik:
            print(f"    {baslik[:160]}")
        if not a.kisa:
            pc = parca_bul(os.path.join(KOK, yol), terimler)
            if pc:
                print(f"    … {pc} …")
        print()


def hedef_coz(s: str):
    s0 = s.strip()
    m = re.match(r"(?i)^E\s*[:.]?\s*(\d{4})\s*/\s*(\d+)(?:.*?K\s*[:.]?\s*(\d{4})\s*/\s*(\d+))?", s0)
    if m:
        if m.group(3):
            return "karar", f"E{m.group(1)}/{m.group(2)}-K{m.group(3)}/{m.group(4)}", False
        return "karar", f"E{m.group(1)}/{m.group(2)}-", True
    n = norm(s0).replace("md.", " ").replace("madde", " ").replace("m.", " ")
    p = n.split()
    if not p:
        sys.exit("Hedef boş.")
    no = KISALTMA.get(p[0], p[0])
    if not no.isdigit():
        sys.exit(f"Tanınmayan kanun: {p[0]}  (numara ya da {', '.join(sorted(KISALTMA))})")
    if len(p) == 1:
        return "kanun", no, False
    md = "-".join(p[1:]) if p[1] in ("ek", "gecici", "mukerrer") else p[1]
    return "madde", f"{no}:{md}", False


def cmd_atif(a):
    c = baglan()
    tip, hedef, onek = hedef_coz(a.hedef)
    if onek:
        rows = c.execute("SELECT DISTINCT b.yol, b.baslik, b.tarih, a.hedef FROM atif a JOIN belge b ON b.id=a.belge "
                         "WHERE a.tip=? AND a.hedef LIKE ? ORDER BY b.yol", (tip, hedef + "%")).fetchall()
    elif tip == "madde" and "/" not in hedef.split(":")[1]:
        rows = c.execute("SELECT DISTINCT b.yol, b.baslik, b.tarih, a.hedef FROM atif a JOIN belge b ON b.id=a.belge "
                         "WHERE a.tip=? AND (a.hedef=? OR a.hedef LIKE ?) ORDER BY b.yol", (tip, hedef, hedef + "/%")).fetchall()
    else:
        rows = c.execute("SELECT DISTINCT b.yol, b.baslik, b.tarih, a.hedef FROM atif a JOIN belge b ON b.id=a.belge "
                         "WHERE a.tip=? AND a.hedef=? ORDER BY b.yol", (tip, hedef)).fetchall()
    if a.yol:
        rows = [r for r in rows if r[0].startswith(a.yol.rstrip("/"))]
    tek = {}
    for r in rows:
        tek.setdefault(r[0], r)
    rows = list(tek.values())
    print(f"{len(rows)} belge -> {tip} {hedef}\n")
    gruplar = {}
    for r in rows:
        gruplar.setdefault("/".join(r[0].split("/")[:2]), []).append(r)
    for g, rr in sorted(gruplar.items(), key=lambda x: -len(x[1])):
        print(f"## {g} ({len(rr)})")
        for yol, baslik, tarih, h in rr[: a.n]:
            print(f"  - {yol}" + (f"  [{h}]" if h != hedef else "") + (f"  {baslik[:110]}" if baslik else ""))
        if len(rr) > a.n:
            print(f"  … +{len(rr) - a.n} belge (tümü için -n artırın)")
        print()


def madde_dosyasi(no: str, md: str):
    adaylar = []
    for kok in (os.path.join(KOK, "kanunlar"), os.path.join(KOK, "kanunlar", "tum")):
        if not os.path.isdir(kok):
            continue
        for d in os.listdir(kok):
            if re.search(rf"(^|-){no}($|-)", d) and os.path.isdir(os.path.join(kok, d)):
                adaylar.append(os.path.join(kok, d))
    on, sayi = "", md
    if "-" in md:
        on, sayi = md.split("-", 1)
        on = {"ek": "ek-madde-", "gecici": "gecici-madde-", "mukerrer": "mukerrer-madde-"}[on]
    else:
        on = "madde-"
    sayi = sayi.split("/")[0]
    bulunan = []
    for d in adaylar:
        for ad in os.listdir(d):
            m = re.match(rf"{on}0*{sayi}(\D|$)", ad)
            if m and ad.endswith((".txt", ".md")):
                bulunan.append(os.path.join(d, ad))
    return adaylar, bulunan


def cmd_madde(a):
    tip, hedef, _ = hedef_coz(a.hedef)
    if tip != "madde":
        sys.exit('Madde belirtin: örn. "VUK 359", "3065 29", "GVK gecici 67"')
    no, md = hedef.split(":")
    adaylar, bulunan = madde_dosyasi(no, md)
    if not bulunan:
        print(f"Kaynakta bulunamadı: {no} sayılı Kanun md. {md}. Bakılan klasörler: " +
              (", ".join(os.path.relpath(x, KOK) for x in adaylar) or "yok"))
        return
    for f in bulunan:
        print(f"=== {os.path.relpath(f, KOK)}")
        if not a.yol_yalniz:
            with open(f, encoding="utf-8", errors="replace") as h:
                print(h.read().strip())
        print()


def cmd_atiflari(a):
    c = baglan()
    rel = os.path.relpath(os.path.abspath(a.dosya), KOK) if os.path.exists(a.dosya) else a.dosya
    r = c.execute("SELECT id FROM belge WHERE yol=?", (rel,)).fetchone()
    if not r:
        sys.exit(f"Dizinde yok: {rel}")
    for tip, h in c.execute("SELECT tip, hedef FROM atif WHERE belge=? ORDER BY tip, hedef", r):
        ad = KANUN_ADI.get(h.split(":")[0], "") if tip != "karar" else ""
        print(f"{tip:6} {h}" + (f"  ({ad})" if ad else ""))


def cmd_durum(a):
    c = baglan()
    print("Kuruldu:", (c.execute("SELECT v FROM meta WHERE k='kuruldu'").fetchone() or ["-"])[0])
    print("Belge:", c.execute("SELECT count(*) FROM belge").fetchone()[0])
    print("Atıf:", c.execute("SELECT count(*) FROM atif").fetchone()[0])
    print("Dizin boyutu: %.0f MB" % (os.path.getsize(DB) / 1e6))
    print("\nKlasör bazında belge sayısı:")
    for k, n in c.execute("SELECT klasor, count(*) FROM belge GROUP BY klasor ORDER BY 2 DESC LIMIT 25"):
        print(f"  {n:>7}  {k}")
    print("\nEn çok atıf alan maddeler:")
    for h, n in c.execute("SELECT hedef, count(DISTINCT belge) FROM atif WHERE tip='madde' GROUP BY hedef ORDER BY 2 DESC LIMIT 15"):
        print(f"  {n:>7}  {h}  ({KANUN_ADI.get(h.split(':')[0], '')})")


def main():
    p = argparse.ArgumentParser(description="Mevzuat bankası yerel arama aracı")
    s = p.add_subparsers(dest="komut", required=True)
    k = s.add_parser("kur"); k.add_argument("--guncelle", action="store_true")
    r = s.add_parser("ara"); r.add_argument("sorgu"); r.add_argument("-n", type=int, default=15)
    r.add_argument("--yol"); r.add_argument("--yil"); r.add_argument("--kisa", action="store_true")
    t = s.add_parser("atif"); t.add_argument("hedef"); t.add_argument("-n", type=int, default=15); t.add_argument("--yol")
    m = s.add_parser("madde"); m.add_argument("hedef"); m.add_argument("--yol-yalniz", action="store_true")
    f = s.add_parser("atiflari"); f.add_argument("dosya")
    s.add_parser("durum")
    a = p.parse_args()
    if a.komut == "kur":
        kur(a.guncelle)
        return
    if not os.path.exists(DB):
        sys.exit("Dizin yok. Önce: python3 araclar/ara/ara.py kur")
    {"ara": cmd_ara, "atif": cmd_atif, "madde": cmd_madde, "atiflari": cmd_atiflari, "durum": cmd_durum}[a.komut](a)


if __name__ == "__main__":
    main()
