"""UYAP Mevzuat ve İçtihat Programından (mevzuat.adalet.gov.tr) alınan kararları depoya yazar.
Kullanım: python3 depoya_yaz_uyap.py REPO ALINMA_TARIHI METIN_KLASORU kunye1.jsonl [kunye2.jsonl ...]
- Danıştay vergi daireleri ve VDDK: kararlar/danistay/<daire>/<yıl>/E.._K...md + dizin/<daire>-<yıl>.csv
- Yargıtay, kanun yararına bozma, ilk derece ve istinaf: kararlar/adli-yargi/<grup>/<yıl>/ + dizin.csv
Var olan dosyanın ve dizin satırının üzerine yazılmaz; yalnızca eksik olan eklenir.
"""
import sys, os, json, csv, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kisisel_veri import maskele, adlar, numaralar
REPO, ALINMA, METIN = sys.argv[1:4]; KUNYE = sys.argv[4:]
DAN = os.path.join(REPO, 'kararlar', 'danistay'); ADLI = os.path.join(REPO, 'kararlar', 'adli-yargi')
SLUG = {'Vergi Dava Daireleri Kurulu': 'vddk', '3. Daire': '3-daire', '4. Daire': '4-daire', '7. Daire': '7-daire', '9. Daire': '9-daire'}
GRUP = {'YARGITAYKARARI': 'yargitay', 'KYB': 'kanun-yararina-bozma', 'YERELHUKUK': 'ilk-derece-hukuk', 'ISTINAFHUKUK': 'istinaf-hukuk'}
MAHKEME = {'DANISTAYKARAR': 'Danıştay', 'YARGITAYKARARI': 'Yargıtay', 'KYB': 'Yargıtay (kanun yararına bozma)', 'YERELHUKUK': 'İlk derece hukuk mahkemesi', 'ISTINAFHUKUK': 'Bölge adliye mahkemesi'}
VUK = 'Vergi Usul Kanunu'
KONU_RE = [('Sahte belge', r'sahte\s+(belge|fatura)'),
           ('KDV iadesi', r'kdv\s+iades|katma\s+değer\s+vergisi\s+iades|mahsuben\s+iade|özel\s+esaslar'),
           ('Vergi ziyaı', r'vergi\s+ziyaı\s+cezas'), ('Tebligat', r'tebligat'), (VUK, r'vergi\s+usul\s+kanun'),
           ('KDV Kanunu', r'katma\s+değer\s+vergisi\s+kanun|3065\s+sayılı|kdv\s+kanun')]
kucuk = lambda t: t.replace('İ', 'i').replace('I', 'ı').lower()
def konu(t):
    k = kucuk(t); r = {g for g, p in KONU_RE if re.search(p, k)}
    if re.search(r'iade\s+talebi', k) and re.search(r'katma\s+değer\s+vergisi', k): r.add('KDV iadesi')
    return r
DEVIR = re.compile(r'devredilmesine\s+karar\s+verilmiş\s+olup.{0,200}?gönderilmesine', re.S)
def metne(h):
    h = re.sub(r'<(style|script)\b.*?</\1>', '', h, flags=re.I | re.S)
    t = re.sub(r'<br\s*/?>|</(p|div|tr|li|h\d)\s*>', '\n', h, flags=re.I); t = re.sub(r'</td\s*>', ' ', t, flags=re.I)
    t = html.unescape(re.sub(r'<[^<>]+>', '', t)).replace('\xa0', ' ').replace('\ufeff', '')
    t = re.sub(r'[ \t]+', ' ', t); t = '\n'.join(s.strip() for s in t.split('\n'))
    return re.sub(r'\n{3,}', '\n\n', t).strip()
ad = lambda x: f"E{x['esas'].replace('/', '-')}_K{x['karar'].replace('/', '-')}"
def tarih_iso(s): return '-'.join(reversed(s.split('.'))) if s else ''
kayit = {}
for f in KUNYE:
    for l in open(f, encoding='utf-8'):
        o = json.loads(l)
        if 'id' not in o: continue
        k = kayit.setdefault(o['id'], dict(o, vuk=False, kapsam=False)); k['kapsam'] |= not o['ad'].startswith('tum'); k['vuk'] |= o['ad'].startswith(('vuk', 'yarg', 'kyb'))
def md(x, t, konular, ok, n):
    url = f"https://mevzuat.adalet.gov.tr/ictihat/{x['id']}"; m = MAHKEME[x['tur']]; k = sorted(konular)
    bas = f"{'Danıştay ' if x['tur'] == 'DANISTAYKARAR' else ''}{x['daire']}"
    return f'''---
mahkeme: {m}
daire: {x['daire']}
esas_no: "{x['esas']}"
karar_no: "{x['karar']}"
karar_tarihi: "{x['tarih']}"
belge_no: "{x['id']}"
kaynak: {url}
alinma_tarihi: "{ALINMA}"
konular: [{', '.join(k)}]
dogrulama: "{'Esas ve karar numarası karar metninde bulundu' if ok else 'DOĞRULANMADI – künye karar metninde bulunamadı'}"{f'''
maskeleme: "Depoya yazılırken {n} yerde kişisel veri … ile değiştirildi"''' if n else ''}
---

# {bas} – E: {x['esas']}, K: {x['karar']} ({x['tarih']})

**Kaynak:** [UYAP Mevzuat ve İçtihat Programı, belge no {x['id']}]({url}) · İndirilme: {ALINMA}{(' · **Konular:** ' + ', '.join(k)) if k else ''}

## Karar metni

{t}
'''
say = {'yazilan': 0, 'zaten_var': 0, 'metinsiz': 0, 'dogrulanmayan': 0, 'maskelenen_karar': 0, 'yalniz_kunye': 0, 'devir': 0, 'bos': 0}; adli = {}
for id_, x in kayit.items():
    d4 = x['daire'] == '4. Daire' and tarih_iso(x['tarih']) > '2023-07-19'   # bu tarihten sonra idari dava dairesi
    x['atla'] = x['tur'] == 'DANISTAYKARAR' and (x['daire'] not in SLUG or (d4 and not x['kapsam']))
    if x['atla'] or not x['karar'] or not x['esas']: x['atla'] = True; continue
    y = x['karar'].split('/')[0]
    if x['tur'] == 'DANISTAYKARAR': kok, bagil = DAN, os.path.join(SLUG[x['daire']], y, ad(x) + '.md')
    else:
        kok, g = ADLI, GRUP[x['tur']]
        if g in ('yargitay', 'kanun-yararina-bozma'): s = kucuk(x['daire'])
        else: s = kucuk(x['daire'])
        s = re.sub(r'[^a-z0-9]+', '-', s.translate(str.maketrans('çğıöşüâî', 'cgiosuai'))).strip('-')
        bagil = os.path.join(g, y, f"{s}_{ad(x)}.md"); adli.setdefault(g, []).append(x)
    x['yol'] = bagil; yol = os.path.join(kok, bagil); kaynak = os.path.join(METIN, id_ + '.html'); x['konular'] = {VUK} if x['vuk'] else set()
    if os.path.exists(yol): say['zaten_var'] += 1; x['konular'] = konu(open(yol, encoding='utf-8').read().split('## Karar metni', 1)[-1]); continue
    if not os.path.exists(kaynak): say['metinsiz'] += x['kapsam']; continue
    t = metne(open(kaynak, encoding='utf-8').read())
    if len(t) < 150: say['bos'] += 1; continue
    x['konular'] = konu(t)   # etiket metinden: sitenin araması kelimenin geçmediği az sayıda kararı da getiriyor
    if x['tur'] != 'DANISTAYKARAR' and (adlar(t) or numaralar(t)): say['yalniz_kunye'] += 1; continue   # adli yargı kararlarında kişi adı sık geçer: metin alınmaz, künye ve bağlantı dizinde kalır
    if x['tur'] == 'YARGITAYKARARI' and len(t) < 4000 and DEVIR.search(kucuk(t)): x['konular'] = {'Dosya devri (esasa girilmedi)'}; say['devir'] += 1; continue   # iş bölümü nedeniyle gönderme kararı: içtihat değeri yok, yalnızca künye
    t, n = maskele(t); say['maskelenen_karar'] += n > 0
    tn = re.sub(r'\s+', '', t); ok = re.search(re.escape(x['esas']).replace('/', r'/(?:\d+-)?') + r'\D', tn) is not None and x['karar'] in tn; say['dogrulanmayan'] += not ok
    os.makedirs(os.path.dirname(yol), exist_ok=True); open(yol, 'w', encoding='utf-8').write(md(x, t, x['konular'], ok, n)); say['yazilan'] += 1
ALAN = ['daire', 'esas_no', 'karar_no', 'karar_tarihi', 'belge_no', 'konular', 'tam_metin', 'kaynak', 'alinma_tarihi']
def dizin(f, xs, kok):
    os.makedirs(os.path.dirname(f), exist_ok=True); r = {}
    if os.path.exists(f): r = {s['belge_no']: s for s in csv.DictReader(open(f, encoding='utf-8-sig'))}
    for x in xs:
        var = x['yol'] if os.path.exists(os.path.join(kok, x['yol'])) else ''
        s = r.get(x['id'])
        if s: s['konular'] = '; '.join(sorted({k for k in s['konular'].split('; ') if k} | x['konular'])); s['tam_metin'] = s['tam_metin'] or var
        else: r[x['id']] = dict(zip(ALAN, [x['daire'], x['esas'], x['karar'], x['tarih'], x['id'], '; '.join(sorted(x['konular'])), var, f"https://mevzuat.adalet.gov.tr/ictihat/{x['id']}", ALINMA]))
    def no(s):
        a, b = (s['karar_no'].split('/') + ['0'])[:2]; return (int(a), int(b), s['belge_no'])
    with open(f, 'w', newline='', encoding='utf-8-sig') as w:
        c = csv.DictWriter(w, ALAN); c.writeheader(); c.writerows(sorted(r.values(), key=no))
gr = {}
for x in kayit.values():
    if not x['atla'] and x['tur'] == 'DANISTAYKARAR': gr.setdefault((SLUG[x['daire']], x['karar'].split('/')[0]), []).append(x)
for (s, y), xs in gr.items(): dizin(os.path.join(DAN, 'dizin', f'{s}-{y}.csv'), xs, DAN)
for g, xs in adli.items(): dizin(os.path.join(ADLI, 'dizin', g + '.csv'), xs, ADLI)
print(json.dumps(say, ensure_ascii=False))
