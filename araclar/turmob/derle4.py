#!/usr/bin/env python3
"""Gezilen sayfa ve dosya kaydı, e-kütüphane dizini ve README."""
import json,csv,re,collections,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import derle as D
R=D.R; d=D.J('sy.json'); E=D.J('ekk.json')['ek']; B='https://www.turmob.org.tr'
AD=re.compile(r'(?i)vefat|ba[şs]sa[ğg]l|taziye|kaybettik|anma t')
def dz(ad,bas,rows):
    with open(R+ad,'w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f); w.writerow(bas); w.writerows(rows)
def neden(u):
    for k,n in (('AramizdanAyrilanlar','vefat ilanları; kişi adları'),('medyaPortali','fotoğraf ve video'),('anlasmali','anlaşmalı kuruluş indirimleri'),('Ziyaret','ziyaret fotoğrafları'),('akvim','vergi takvimi')):
        if k.lower() in u.lower(): return n
    return 'mevzuatla ilgisiz sayfa'
def oku(p): return list(csv.DictReader(open(R+p,encoding='utf-8-sig')))
def main():
    S=d['sayfa']; rows=[]
    kis=lambda u:re.sub(r'([0-9a-f]{12}/).*',r'\1',u) if re.search(r'(?i)/(BasinBulteni|haberler)/.*(vefat-?i-|vefati|vafati|ba[sş]+a[gğ]l|taziye|acimiz)',u) and 'mucbir' not in u else u
    for u,(st,ti,fr,fin) in S.items(): rows.append([B+kis(u) if u.startswith('/') else kis(u),{200:'açıldı',404:'ölü bağlantı (404)',500:'sitede sunucu hatası (500); ikinci denemede de açılmadı'}.get(st,st),'' if AD.search(ti) or AD.search(u) else ti,fr])
    for u in d['yon']: rows.append([u,'site dışına yönlendiriyor; açılmadı','',''])
    for u,fr in d['dis']: rows.append([u,'atlandı: '+neden(u),'',fr.replace(B,'')])
    dz('gezilen-sayfalar.csv',['adres','durum','baslik','bulundugu_sayfa'],rows)
    dz('gezilen-dosyalar.csv',['adres','baglanti_metni','bulundugu_sayfa'],[[B+u if u.startswith('/') else u,'' if 'disiplin' in u.lower() else a,fr] for u,(st,a,fr) in d['dosya'].items()])
    dz('dizin-e-kutuphane.csv',['baslik','bolumler','adres'],[[v[0],', '.join(v[1]),f'{B}/ekutuphane/download/{k}'] for k,v in E.items()])
    m=oku('dizin-mevzuat-arsivi.csv'); T=collections.defaultdict(collections.Counter)
    for r in m: T[r['tur']][r['durum']]+=1
    dr=['depoda var','eklendi','yinelenen kayıt','metni sitede yok','alınmadı']; top=collections.Counter(r['durum'] for r in m); h=collections.Counter(r['durum'] for r in oku('dizin-haber-ekleri.csv')); c=collections.Counter(v[0] for v in S.values())
    f=lambda n:f'{n:,}'.replace(',','.')
    say=lambda p:sum(len(fs) for _,_,fs in os.walk(R+p))
    t=f'''# TÜRMOB kaynakları

> Bu dosya betikle üretilir (`araclar/turmob/derle4.py`). Tarama tarihi: {D.A}.

Türkiye Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirler Odaları Birliğinin sitesinden (https://www.turmob.org.tr) alınan belgelerdir. Site `gov.tr` uzantılı olmadığından belgeler ana mevzuat klasörlerinden ayrı tutulur. Yalnızca depodaki resmî metinlerde bulunmayan belgelerin metni alınmıştır; depoda bulunanların yalnızca yolu dizine yazılmıştır.

## Klasörler ve dizinler

| Yol | İçerik | Sayı |
|---|---|---|
| `mevzuat-arsivi/` | Bakanlık, GİB ve SGK genelge, genel yazı, duyuru ve taslakları | {f(say('mevzuat-arsivi'))} |
| `mecburi-meslek-kararlari/` | Mecburi meslek kararları | {say('mecburi-meslek-kararlari')} |
| `genelgeler/` | TÜRMOB genelgeleri | {say('genelgeler')} |
| `haber-ekleri/` | Haberlere ekli GİB rehberleri (eski yıllar), GİB yazıları ve duyuruları | {say('haber-ekleri')} |
| `dizin-mevzuat-arsivi.csv` | Sitedeki mevzuat arşivinin tamamı ve depodaki karşılığı | {f(len(m))} |
| `dizin-haber-ekleri.csv` | Haberlere ekli dosyalar ve depodaki karşılığı | {sum(h.values())} |
| `dizin-sirkuler.csv` | TÜRMOB mevzuat sirkülerleri (başlık ve bağlantı) | {f(len(oku('dizin-sirkuler.csv')))} |
| `dizin-pratik-bilgi.csv` | Pratik bilgiler (başlık ve bağlantı) | {len(oku('dizin-pratik-bilgi.csv'))} |
| `dizin-e-kutuphane.csv` | E-kütüphane yayınları (başlık ve bağlantı) | {f(len(E))} |
| `gezilen-sayfalar.csv` | Gezilen, açılmayan ve atlanan sayfalar | {f(len(rows))} |
| `gezilen-dosyalar.csv` | Sayfalarda görülen dosya bağlantıları | {f(len(d['dosya']))} |

## Mevzuat arşivinin depoyla karşılaştırılması

| Tür | {' | '.join(x[0].upper().replace('I','I')+x[1:] for x in dr)} | Toplam |
|---|{'---|'*(len(dr)+1)}
'''+''.join(f"| {k} | {' | '.join(f(v[x]) for x in dr)} | {f(sum(v.values()))} |\n" for k,v in sorted(T.items(),key=lambda x:-sum(x[1].values())))+f'''| **Toplam** | {' | '.join('**'+f(top[x])+'**' for x in dr)} | **{f(len(m))}** |

- **Depoda var:** Belgeden alınan örnek parçalar depodaki metinde bulundu ya da belge numarası veya Resmî Gazete sayısı eşleşti. Satır satır karşılaştırma değildir.
- **Eklendi:** Depodaki resmî metinlerde bulunmadığı için TÜRMOB kopyasından alındı; `gov.tr` metniyle karşılaştırılmadı.
- **Metni sitede yok:** Kayıt listede duruyor ancak dosyası açılmıyor, boş ya da üzerine başka belge yazılmış.
- **Alınmadı:** Nedeni dizinin son sütunundadır.

## Kullanırken dikkat edilecekler

- "OCR İLE ÇEVRİLDİ" notlu metinlerde rakam ve tarihler kaynak belgeden teyit edilmeden kullanılmaz.
- Dosya adındaki tarih, TÜRMOB'un kayıt tarihidir; belgenin kendi tarihi metinden okunur.
- Eski yıllara ait rehber, genelge ve duyurular yürürlükten kalkmış olabilir.
- `resmi-gazete/2000`–`resmi-gazete/2021` yolları, Resmî Gazete arşivinin bu yılları depoya birleştirildiğinde açılır.
- Türk Ceza Kanunu veya vergi kimlik numarası denetiminden geçen sayılar metinlerde yıldızla kapatılmıştır.

## Gezinme özeti ve kapsam dışı bırakılanlar

- Gezilen sayfa: {f(len(S))} ({f(c[200])} açıldı, {c[404]} ölü bağlantı, {c[500]} sayfada sitenin kendi sunucu hatası). Site dışına yönlendiren haber: {len(d['yon'])}.
- Sirküler, kitap, dergi ve bültenler TÜRMOB'un telifli yayınıdır; metinleri alınmadı, başlık ve bağlantıları dizine yazıldı.
- Disiplin kurulu kararları kişi adı içerdiğinden alınmadı.
- Şifre isteyen bölümler (e-Birlik, Emsal Yargı Kararları) açılmadı.
- Vefat ilanları, fotoğraf ve video sayfaları, anlaşmalı kuruluşlar ve vergi takvimleri atlandı ({f(len(d['dis']))} bağlantı).
'''
    t=t.replace('Türk Ceza Kanunu veya vergi kimlik numarası denetiminden geçen sayılar','T.C. kimlik veya vergi kimlik numarası denetiminden geçen sayılar')
    open(R+'README.md','w',encoding='utf-8').write(t); print(t)
if __name__=='__main__': main()
