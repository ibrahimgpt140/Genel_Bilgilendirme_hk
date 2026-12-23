#!/usr/bin/env python3
"""12 vergi kanunu için tamlık kontrolü: GİB'deki bütün belge listeleri depoyla kimlik numarasıyla karşılaştırılır.

Kanunlar: 213, 6183, 193, 5520, 3065, 4760, 6802, 1319, 197, 7338, 488, 492.
Türler: tebliğ, sirküler, özelge, iç genelge, genel yazı, yönetmelik, BKK, CBK, gerekçe ve diğerleri (gib_tara.TURLER).
Depoda olmayan ya da GİB'de güncellenmiş belge yazılır (bütün kanunlar için), dizinler yenilenir.
Neden: günlük tarama tarihe göre çalışır; eski tarihli olup sonradan eklenen veya değişen belgeyi kaçırabilir.
Kullanım (depo kökünde, ~1-2 dk): python3 araclar/gib/tamlik_kontrol.py [--kuru | --maddeler]
--maddeler: GİB'deki kanun maddelerini (gib/kanunlar) de yeniler, yalnızca bu 12 kanun için.
Son satır JSON özettir; "tam_mi" yalnızca bütün listeler eksiksiz okunduysa ve eksik kalmadıysa true olur."""
import collections, contextlib, concurrent.futures as cf, io, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gib_tara as g

KANUN = ("213", "6183", "193", "5520", "3065", "4760", "6802", "1319", "197", "7338", "488", "492")


def liste(t):
    a = g.istek(t, 0, 500, "id"); L = a.get("content") or []
    with cf.ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda s: g.istek(t, s, 500, "id"), range(1, a.get("totalPages") or 1)):
            L += r.get("content") or []
    return a.get("totalElements") or 0, {str(k["id"]): k for k in L}


def dene(t):
    for _ in range(2):  # sayfalar okunurken kayıt eklenirse liste kayar; bir kez daha okunur
        n, d = liste(t)
        if len(d) == n:
            break
    return t, n, d


def maddeler():
    """kanunlari_tara() işlevini yalnızca 12 kanunla çalıştırır; genel dizin (README) olduğu gibi kalır."""
    asil, dizin = g._getir, os.path.join(g.KOK, "kanunlar", "README.md")
    with open(dizin, encoding="utf-8") as h:
        eski = h.read()

    def suz(url, govde=None):
        r = asil(url, govde)
        if url == g.KANUN_LISTE:
            r["content"] = [k for k in r["content"] if (k.get("kanunNo") or "").strip() in KANUN]
            if {(k.get("kanunNo") or "").strip() for k in r["content"]} != set(KANUN):
                raise RuntimeError("GİB kanun listesi eksik okundu")
        return r
    g._getir = suz
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return [[str(x)[:150] for x in d] for d in g.kanunlari_tara()]
    finally:
        g._getir = asil
        with open(dizin, "w", encoding="utf-8") as h:
            h.write(eski)


def main():
    kuru = "--kuru" in sys.argv[1:]
    say, o = collections.defaultdict(collections.Counter), {"eklenen": [], "guncellenen": [], "eksik_okunan": [], "hata": []}
    with cf.ThreadPoolExecutor(4) as ex:
        sonuc = list(ex.map(dene, g.TURLER))
    for t, n, d in sonuc:
        if len(d) != n:
            o["eksik_okunan"].append([t, len(d), n])
        klasor, ta = g.TURLER[t][0], g.TURLER[t][2]; yol = os.path.join(g.KOK, klasor)
        dep = {f.split("-", 1)[0]: f for f in os.listdir(yol) if f[0].isdigit()} if os.path.isdir(yol) else {}
        for i, k in d.items():
            no = (k.get("kanunNo") or "").strip()
            if no in KANUN:
                say[no][t] += 1
            if i in dep:
                with open(os.path.join(yol, dep[i]), encoding="utf-8") as h:
                    m = re.search(r"(?m)^gib_guncelleme: (\S*)", h.read(3000))
                if not m or m[1] == (k.get("updated_at") or "")[:19]:
                    continue
            kayit = [t, no, g.tarih(k, ta), re.sub(r"<[^>]+>", " ", k.get("title") or "").strip()[:150]]
            try:
                if not kuru:
                    kayit.append(os.path.relpath(g.yaz(t, k)[0], g.KOK))
                o["guncellenen" if i in dep else "eklenen"].append(kayit)
            except Exception as e:
                o["hata"].append([t, i, str(e)[:150]])
    if not kuru and (o["eklenen"] or o["guncellenen"]):
        g.dizin_yaz()
    if "--maddeler" in sys.argv[1:]:
        o["degisen_madde"] = maddeler()
    o["kanun_belge_sayisi"] = {n: sum(say[n].values()) for n in KANUN}
    o["tam_mi"] = not o["eksik_okunan"] and not o["hata"] and not (kuru and (o["eklenen"] or o["guncellenen"]))
    print(json.dumps(o, ensure_ascii=False))


if __name__ == "__main__":
    main()
