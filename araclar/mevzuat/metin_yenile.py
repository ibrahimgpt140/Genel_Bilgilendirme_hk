#!/usr/bin/env python3
"""Resmî Gazete'de değiştirilen, depoda zaten bulunan metinleri mevzuat.gov.tr'den tek tek yeniler.

Neden: günlük tarama yalnızca yeni kayıtları ekler; değişen eski metin güncellenmez.
mevzuat.gov.tr değişikliği birkaç gün sonra işleyebildiği için metinler durum/bekleyen-metinler.json listesinde,
değişikliğin izi (etiket) metinde görülene kadar bekler.
Kullanım (depo kökünde):
  python3 araclar/mevzuat/metin_yenile.py ekle 9.19543 "RG-16/12/2026-33462"   # <MevzuatTur>.<MevzuatNo> ve etiket
  python3 araclar/mevzuat/metin_yenile.py calistir
  python3 araclar/mevzuat/metin_yenile.py temel    # 12 vergi kanunu, KDVGUT ve Anayasa: her çalışmada resmî metinle karşılaştırılır
Etiket: tebliğ ve yönetmelikte "RG-g/a/yyyy-sayı"; kanunda değiştiren kanunun numarası ve eğik çizgi ("7524/").
Son satır JSON özettir."""
import datetime as dt, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import mevzuat_tara as m

TEMEL = {"1.213": "VUK", "1.6183": "AATUHK", "1.193": "GVK", "1.5520": "KVK", "1.3065": "KDVK", "1.4760": "ÖTVK", "1.6802": "Gider Vergileri",
         "1.1319": "Emlak Vergisi", "1.197": "MTVK", "1.7338": "VİVK", "1.488": "Damga Vergisi", "1.492": "Harçlar", "9.19631": "KDVGUT", "1.2709": "Anayasa"}
LISTE = m.KOK / "durum/bekleyen-metinler.json"


def duz(s):
    return re.sub(r"\s+", "", s)


def govde(k):
    if "dir" in k:
        return (k["dir"] / "tam-metin.txt").read_text(encoding="utf-8", errors="replace")
    return m.ayir(k["yol"].read_text(encoding="utf-8", errors="replace"))[1]


def main():
    L = json.loads(LISTE.read_text(encoding="utf-8")) if LISTE.exists() else []
    bugun = dt.date.today()
    H, P = m.envanter()
    env = {}
    for k in H + P:  # mülga klasörü alınmaz: 2709 adresinde site yürürlükteki Anayasa'yı döndürür
        if "/mulga/" not in str(k.get("yol", "")):
            env.setdefault(f"{k['tur']}.{k['no']}", []).append(k)
    if sys.argv[1:2] == ["ekle"] and len(sys.argv) == 4 and re.fullmatch(r"\d+\.\w+", sys.argv[2]) and len(duz(sys.argv[3])) > 3:
        no, et = sys.argv[2], sys.argv[3]
        if no not in env:
            print(json.dumps({"hata": f"{no} depoda yok"}, ensure_ascii=False)); return
        if not any(x["no"] == no and x["etiket"] == et for x in L):
            L.append({"no": no, "etiket": et, "eklenme": bugun.isoformat()})
        o = {"bekleyen": len(L)}
    elif sys.argv[1:] == ["calistir"]:
        r = {"tarih": m.BUGUN_TR, "kip": "değişen metin", "degisen": [], "yeni": [], "listede_yok": []}
        o = {"degisen": r["degisen"], "tamamlanan": [], "bekleyen": [], "geciken": [], "hata": []}; kalan = []; bakilan = {}
        for x in L:
            try:
                if x["no"] not in bakilan:
                    bakilan[x["no"]] = True
                    for k in env[x["no"]]:
                        d = (m.pdf_kontrol if "dir" in k else m.html_kontrol)(k, False)
                        if d:
                            r["degisen"].append({**d, "tur": "Metin"})
                if all(duz(x["etiket"]) in duz(govde(k)) for k in env[x["no"]]):
                    o["tamamlanan"].append(x["no"]); continue
            except Exception as e:
                o["hata"].append([x["no"], str(e)[:200]])
            kalan.append(x)
            o["geciken" if (bugun - dt.date.fromisoformat(x["eklenme"])).days > 30 else "bekleyen"].append([x["no"], x["etiket"], x["eklenme"]])
        L = kalan
        m.gunluk(r)
    elif sys.argv[1:] == ["temel"]:
        r = {"tarih": m.BUGUN_TR, "kip": "temel vergi kanunları", "degisen": [], "yeni": [], "listede_yok": []}
        o = {"degisen": r["degisen"], "ayni": [], "depoda_yok": [], "hata": []}
        for no, ad in TEMEL.items():
            if no not in env:
                o["depoda_yok"].append(ad); continue
            for k in env[no]:
                try:
                    d = (m.pdf_kontrol if "dir" in k else m.html_kontrol)(k, False)
                    if d:
                        r["degisen"].append({**d, "tur": "Metin"})
                    else:
                        o["ayni"].append(ad)
                except Exception as e:
                    o["hata"].append([ad, str(e)[:200]])
        m.gunluk(r)
        print(json.dumps(o, ensure_ascii=False)); return
    else:
        sys.exit(__doc__)
    LISTE.parent.mkdir(exist_ok=True)
    LISTE.write_text(json.dumps(L, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(o, ensure_ascii=False))


if __name__ == "__main__":
    main()
