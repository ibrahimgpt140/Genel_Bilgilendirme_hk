"""UYAP'tan alınan kararlarda künye tarihini karar metniyle karşılaştırır, kaynaktaki hatalı/eksik tarihi düzeltir.
Kullanım: python3 tarih_duzelt.py REPO
Künye tarihi metinde yoksa ya da yılı karar yılıyla uyuşmuyorsa, metindeki "… tarihinde/gününde oybirliği/oyçokluğu"
kalıbından karar yılına uyan tek tarih alınır. Bulunamazsa tarih değiştirilmez, `tarih_notu` ile işaretlenir.
"""
import sys, os, re, csv, glob
R = sys.argv[1]; AY = 'ocak şubat mart nisan mayıs haziran temmuz ağustos eylül ekim kasım aralık'.split()
kucuk = lambda t: t.replace('İ', 'i').replace('I', 'ı').lower()
G = r'(\d{1,2})\s*[./-]\s*(\d{1,2})\s*[./-]\s*(\d{4})'
KARAR = re.compile(G + r"\s*(?:tarihinde|gününde|günü|tarihli\s+oturumda)[^.]{0,60}?oy\s*(?:birliği|çokluğu)")
KARAR2 = re.compile(G + r"\s*(?:tarihinde|gününde|günü)[^.]{0,80}?karar\s+verildi")
def bak(yol):
    t = open(yol, encoding='utf-8').read()
    if 'mevzuat.adalet.gov.tr' not in t[:700] or '\ntarih_notu:' in t[:1100]: return None
    d = re.search(r'^karar_tarihi: "(.*)"$', t, re.M).group(1); yil = re.search(r'^karar_no: "(\d+)/', t, re.M).group(1)
    b = kucuk(t.split('## Karar metni', 1)[1]); p = d.split('.'); var = False
    if len(p) == 3:
        g, a, y = int(p[0]), int(p[1]), p[2]
        var = y == yil and bool(re.search(rf"(?<!\d)0?{g}\s*[./-]\s*0?{a}\s*[./-]\s*(?:{y}|{y[1:]}|{y[2:]})(?!\d)", b) or (a <= 12 and re.search(rf"\b0?{g}\s+{AY[a-1]}\s+{y}", b)))
    if var: return None
    ad = {f'{int(x):02d}.{int(z):02d}.{w}' for K in (KARAR, KARAR2) for x, z, w in K.findall(b) if w == yil and 1 <= int(z) <= 12}
    yok = 'boş' if len(p) != 3 else d
    if len(ad) == 1 and ad != {d}: yeni = ad.pop(); n = f'Kaynak künyesinde {yok}; karar metnindeki tarihe göre düzeltildi'
    else: yeni = d if len(p) == 3 else ''; n = f'Kaynak künyesindeki tarih ({yok}) karar metninden teyit edilemedi'
    bas, son = t.split('## Karar metni', 1)
    bas = bas.replace(f'karar_tarihi: "{d}"', f'karar_tarihi: "{yeni}"\ntarih_notu: "{n}"', 1)
    bas = re.sub(r'^(# .*) \(' + re.escape(d) + r'\)$', lambda m: m.group(1) + f' ({yeni or "tarih belirtilmemiş"})', bas, flags=re.M)
    open(yol, 'w', encoding='utf-8').write(bas + '## Karar metni' + son)
    return re.search(r'^belge_no: "(\d+)"', t, re.M).group(1), yeni, 'düzeltildi' in n
s = {}; duz = 0
for kok in ('danistay/vddk', 'danistay/3-daire', 'danistay/4-daire', 'danistay/7-daire', 'danistay/9-daire', 'adli-yargi'):
    for f in glob.glob(os.path.join(R, 'kararlar', kok, '**', '*.md'), recursive=True):
        if os.path.basename(f) == 'README.md': continue
        r = bak(f)
        if r: s[r[0]] = r[1]; duz += r[2]
for f in glob.glob(os.path.join(R, 'kararlar', '*', 'dizin', '*.csv')):
    if 'emsal' in f: continue
    r = list(csv.DictReader(open(f, encoding='utf-8-sig'))); deg = False
    for x in r:
        y = s.get(x['belge_no'], '' if x['karar_tarihi'] == 'None' else None)
        if y is not None and y != x['karar_tarihi']: x['karar_tarihi'] = y; deg = True
    if deg:
        with open(f, 'w', newline='', encoding='utf-8-sig') as w: c = csv.DictWriter(w, r[0].keys()); c.writeheader(); c.writerows(r)
print('tarihi düzeltilen', duz, 'teyit edilemeyen', len(s) - duz)
