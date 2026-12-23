#!/usr/bin/env python3
"""ÖKC, e-Belge ve e-Defter sitelerinde yeni ya da değişen kılavuz bağlantılarını bulur (belge indirmez).

İlk çalıştırma yalnızca başlangıç listesini yazar (durum/kilavuz-baglantilari.json); sonrakiler farkı bildirir.
Fark ölçütü: yeni adres veya aynı adreste değişen dosya boyutu. Boyutu aynı kalan değişiklik görülmez.
Kullanım (depo kökünde): python3 araclar/gib/kilavuz_kontrol.py
Son satır JSON özettir."""
import concurrent.futures as cf, html, json, pathlib, re, subprocess, urllib.parse as u

KOK = pathlib.Path(__file__).resolve().parents[2]
DURUM = KOK / "durum/kilavuz-baglantilari.json"
SITE = ("ynokc.gib.gov.tr", "ebelge.gib.gov.tr", "www.edefter.gov.tr")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"


def curl(*a):
    return subprocess.run(["curl", "-sSL", "-m", "40", "--retry", "2", "-A", UA, *a], capture_output=True).stdout.decode("utf-8", "replace")


def sayfa(p):
    s = curl("-w", "\n%{http_code}", p)
    return p, s[-3:], s


def boyut(a):
    m = re.findall(r"(?i)^HTTP\S+ (\d+)|^content-length: (\d+)", curl("-I", u.quote(a, safe=":/%?=&")), re.M)
    kod = [x for x, _ in m if x]; n = [int(y) for _, y in m if y]
    return a, n[-1] if n and kod and kod[-1] == "200" else 0


def main():
    say = {f"https://{s}/" for s in SITE}
    for s in SITE:
        for f in (KOK / "kilavuzlar/gib-site" / s).rglob("*.md"):
            with f.open(encoding="utf-8", errors="replace") as h:
                m = re.search(r'^gib_sayfa: "?([^"\n]+)', h.read(3000), re.M)
            if m and u.urlparse(m[1]).netloc in SITE:
                say.add(m[1])
    ad, hata = {}, []
    with cf.ThreadPoolExecutor(8) as ex:
        for p, kod, s in ex.map(sayfa, sorted(say)):
            if kod != "200":
                hata.append([p, kod]); continue
            for h, t in re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', s, re.S | re.I):
                a = u.unquote(u.urljoin(p, html.unescape(h.strip()))).split("#")[0].replace("http://", "https://")
                if u.urlparse(a).netloc in SITE and re.search(r"\.(pdf|docx?|xlsx?|zip|rar)$", a, re.I):
                    ad.setdefault(a, [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(t))).strip()[:120], p])
        boy = dict(ex.map(boyut, ad))
    ilk = not DURUM.exists()
    eski = {} if ilk else json.loads(DURUM.read_text(encoding="utf-8"))
    o = {"ilk_calisma": ilk, "sayfa": len(say), "baglanti": len(ad), "hata": hata,
         "yeni": [] if ilk else [[a, *ad[a]] for a in ad if a not in eski],
         "degisen": [[a, *ad[a], eski[a], boy[a]] for a in ad if eski.get(a) and boy[a] and eski[a] != boy[a]]}
    DURUM.parent.mkdir(exist_ok=True)
    DURUM.write_text(json.dumps({**eski, **{a: boy[a] or eski.get(a, 0) for a in ad}}, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(o, ensure_ascii=False))


if __name__ == "__main__":
    main()
