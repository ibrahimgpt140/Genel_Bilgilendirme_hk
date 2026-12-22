#!/usr/bin/env python3
"""Resmî Gazete arşivinde kişi ve mükellef bilgisini ayıklar (CLAUDE.md, 6. bölüm).

1. Yalnızca kişi veya firma dökümü olan maddelerin (vatandaşlık, ceza kaldırma, malvarlığı
   dondurma ve madalya kararları; teşvik, izin ve istisna belgesi listeleri) metnini çıkarır.
   Başlık, kaynak bağlantısı ve fihrist satırı kalır.
2. Kalan metinlerdeki T.C. kimlik ve vergi kimlik numaralarını "[TCKN gizlendi]" ve
   "[VKN gizlendi]" ile değiştirir.

Kullanım: python3 araclar/rg/gizle.py --yil 2000-2021 [--say]
"""
import argparse, collections, multiprocessing, pathlib, re

KOK = pathlib.Path(__file__).resolve().parents[2]
NOT = "> METİN ALINMADI: Kişi veya firma dökümü (CLAUDE.md, 6. bölüm). Metin için kaynak bağlantısına bakınız."
BOLUM = re.compile(r"(?m)^(?=### [^\n]*\n\n_[^\n]*Kaynak: )")
DUZENLEME = re.compile(r"(?i)yönetmeli|kanun(?:u|un|una|unda|)\b(?!.*(?:karar|tebliğ))|us[uû]l|protokol|ölüm ceza|anayasa mahkemesi")
KISI = re.compile(
    r"(?i)kişi(?:nin|ye|lerin)?\s*(?:\b.*)?vatandaşlı|vatandaşlığı?.*kişi|^(?:\S+ )?hükümlü.*ceza|ceza(?:sının|larının) kaldırılması"
    r"|övünç madalyası|listelenen kişi|bazı kişi.*mal ?varlı|mal ?varlı(?:ğının|klarının) dondurul")
BELGE = r"(?:teşvik|izin|istisnası|teslim|yeterlik)(?: ve yatırım izin)? belge"
FIRMA = re.compile(rf"(?i){BELGE}\w*.*(?:liste|dağılım|iptal)|belgeler ve yararlandırılan teşvik|(?:iptal|kapatılan).*{BELGE}")
ETIKET = r"T\.?\s?C\.?\s*kimlik|vatandaşlık|kimlik"
TCKN = [re.compile(rf"(?i)((?:{ETIKET})\s*(?:no|numara)\w*\.?\s*[:\-]?\s*)\d{{11}}(?!\d)"),
        re.compile(rf"(?i)()(?<!\d)\d{{11}}(?=\s*(?:{ETIKET})\s*n)")]
VKN = [re.compile(r"(?i)((?:vergi\s*(?:kimlik|sicil|dairesi)?|V\.?K\.?)\s*(?:no|numara)\w*\.?\s*[:\-]?\s*)\d{10}(?!\d)"),
       re.compile(r"(?i)()(?<!\d)\d{10}(?=\s*vergi\s*(?:kimlik\s*)?n)")]
YAKIN = re.compile(r"(?i)kimlik|nüfusa|doğumlu|T\.C\. ?no|vergi (?:no|numara)")
ONBIR = re.compile(r"(?<![\d.,/])\d{11}(?!\d|[.,/]\d)")


def tckn_mi(s):
    d = [int(x) for x in s]
    return bool(d[0]) and (sum(d[0:9:2]) * 7 - sum(d[1:8:2])) % 10 == d[9] and sum(d[:10]) % 10 == d[10]


def dokum_mu(baslik):
    """Madde yalnızca kişi veya firma dökümü mü? Düzenleyici işlemler (kanun, yönetmelik) hariç."""
    return not DUZENLEME.search(baslik) and bool(KISI.search(baslik) or FIRMA.search(baslik))


def gizle(metin):
    say = collections.Counter()
    parcalar = BOLUM.split(metin)
    for i, b in enumerate(parcalar[1:], 1):
        baslik, _, kalan = b.partition("\n\n")
        kunye, _, govde = kalan.partition("\n")
        if dokum_mu(baslik[4:]) and govde.strip() and NOT not in govde:
            parcalar[i] = f"{baslik}\n\n{kunye}\n\n{NOT}\n\n"
            say["dokum"] += 1
    metin = "".join(parcalar)
    for ad, kaliplar in (("TCKN", TCKN), ("VKN", VKN)):
        for k in kaliplar:
            metin, n = k.subn(rf"\1[{ad} gizlendi]", metin)
            say[ad] += n

    def yalin(m):
        cevre = metin[max(0, m.start() - 150):m.end() + 60]
        if tckn_mi(m.group()) and YAKIN.search(cevre):
            say["TCKN"] += 1
            return "[TCKN gizlendi]"
        return m.group()
    return ONBIR.sub(yalin, metin), say


def isle(is_):
    yol, yaz = is_
    eski = yol.read_bytes().decode("utf-8")
    yeni, say = gizle(eski)
    if yeni != eski and yaz:
        yol.write_bytes(yeni.encode("utf-8"))
    return say, yeni != eski


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--yil", required=True, help="2000-2021 veya 2024")
    ap.add_argument("--say", action="store_true", help="yalnızca say, dosyaya yazma")
    a = ap.parse_args()
    ilk, _, son = a.yil.partition("-")
    dosyalar = [p for y in range(int(ilk), int(son or ilk) + 1)
                for p in sorted((KOK / "resmi-gazete" / str(y)).glob("*/*.md"))]
    toplam, degisen = collections.Counter(), 0
    with multiprocessing.Pool() as havuz:
        for say, d in havuz.imap_unordered(isle, [(p, not a.say) for p in dosyalar], chunksize=40):
            toplam += say
            degisen += d
    print({"dosya": len(dosyalar), "degisen": degisen, **toplam})


if __name__ == "__main__":
    main()
