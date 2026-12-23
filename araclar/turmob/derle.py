#!/usr/bin/env python3
"""TÜRMOB mevzuat arşivinden depoda bulunmayan resmî belgeleri diger-kaynaklar/turmob altına yazar."""
import json,re,os,sys,csv,collections,glob,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
T=os.environ.get('TURMOB_VERI','/tmp/tm').rstrip('/')+'/'; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/diger-kaynaklar/turmob/'
J=lambda f:json.load(open(T+f))
L=J('list.json')['mev'];cak=J('cak.json');ek=J('ek.json');dbe=J('db_eksik.json');k3=J('k3.json');fp=J('fp.json');iz=J('iz2.json');DUP=fp['DUP']
ocr=J('ocr.json') if os.path.exists(T+'ocr.json') else {}
izo=J('ocr_iz.json') if os.path.exists(T+'ocr_iz.json') else {}
son={str(i):str(v[-1]) for v in cak.values() for i in v}
dosya={}
for ad,v in cak.items():
    for i in v: dosya[str(i)]=ad
A='22.12.2026'
KL={'M.B. Duyurusu':'gib-hmb-duyurulari','SGK Duyurusu':'sgk-duyurulari','SGK Genel Yazı':'sgk-genel-yazilari','Genel Yazı':'diger-kurum-yazilari','SGK Genelgesi':'sgk-genelgeleri','Maliye Bakanlığı Sirküleri':'maliye-sirkulerleri','Maliye Bakanlığı Genelgesi':'maliye-genelgeleri','M.B. Basın Açıklaması':'basin-aciklamalari','Taslak':'taslaklar','Tasarı':'taslaklar','Resmi Gazete':'resmi-gazete'}
tr=str.maketrans('çğıöşüâîûÇĞİÖŞÜÂÎÛI','cgiosuaiucgiosuaiui')
def slug(s,n=70):
    s=re.sub(r'[^a-z0-9]+','-',s.translate(tr).lower()).strip('-')
    return s[:n].rsplit('-',1)[0] if len(s)>n else s
def tc(s):
    d=list(map(int,s)); return (sum(d[0:9:2])*7-sum(d[1:8:2]))%10==d[9] and sum(d[:10])%10==d[10]
def vk(s):
    d=list(map(int,s)); t=0
    for i in range(9):
        a=(d[i]+9-i)%10; b=(a*2**(9-i))%9; t+= 9 if a and not b else b
    return (10-t%10)%10==d[9]
def maske(t):
    t=re.sub(r'(?<!\d)[1-9]\d{10}(?!\d)',lambda m:'***********' if tc(m[0]) else m[0],t)
    return re.sub(r'(?<!\d)\d{10}(?!\d)',lambda m:'**********' if vk(m[0]) else m[0],t)
def temiz(t):
    t=t.replace('\r','').translate(str.maketrans({'Ġ':'İ','Ģ':'ş','ġ':'Ş','\u00a0':' ','\u00ad':'','\t':' ','\ufeff':'','\x0c':'\n','ș':'ş','Ș':'Ş'})); t=re.sub(r'(?im)^.*(İrtibat(?! numara)|bilgi için irtibat)\s*:.*$','[iletişim bilgisi çıkarıldı]',t)
    t=''.join(c for c in t if c=='\n' or ord(c)>=32); t=re.sub(r' {2,}',' ',t); t=re.sub(r' *\n *','\n',t); t=re.sub(r'\n{3,}','\n\n',t)
    return maske(t).strip()+'\n'
KISISEL={'21158'} # kişi ve işyeri adı geçen özelge: yalnız künye
r1=J('r119t.json'); r1o=J('r119o.json'); dbo=J('dbo.json')
UZ={'19655':'20142','19667':'daha sonraki','20011':'daha sonraki'} # aynı adla üzerine yazılmış, başlık-metin karşılaştırmasıyla görüldü
BOZUK={'17611','17615'} # yazı tipi çözülemeyen PDF: OCR
KR='diger-kaynaklar/turmob/mecburi-meslek-kararlari/'
RGA={'21497':'resmi-gazete/2026/01/20260115.md','21500':'resmi-gazete/2026/01/20260116.md','21523':'resmi-gazete/2026/03/20260307.md','21547':'resmi-gazete/2026/04/20260430.md','21548':'resmi-gazete/2026/04/20260430.md','21549':'resmi-gazete/2026/05/20260501.md','21557':'resmi-gazete/2026/05/20260509.md','21145':'resmi-gazete/2025/03/20250330.md','15463':'resmi-gazete/2018/07/20180731.md','5350':KR+'2013-28850-haksiz-rekabetle-mucadele-yazilimi.txt'}
DZ=J('duzelt.json') # PDF metinlerinin konum bilgisiyle yeniden çekilmiş hâli, görüntüden okunanlar
YI={k[1:]:v for k,v in J('yt_iz.json').items() if k[0]=='m'}
SK='sgk/kaysis/genelgeler/'
VAR2={'3542':'resmi-gazete/2011/07/20110729.md','8865':'resmi-gazete/2016/04/20160401.md','21524':SK+'2026-8-asgari-ucret-destegi-hakkinda-05-03-2026-tarihli-ve-2026-8-sayili-gene.txt','2860':SK+'2010-91-turkiye-almanya-sosyal-guvenlik-sozlesme-ayliklarina-ait-islemlerin-ta.txt','3449':SK+'2011-48-yurtdisi-borclanma-ve-tahsis-islemleri-hakkinda-08-06-2011-tarihli-ve.txt','11238':SK+'2016-21-kisa-vadeli-sigorta-kollari-uygulamalari-hakkinda-29-09-2016-tarihli-v.txt','19322':SK+'2021-9-2013-11-sayili-genelgede-degisiklik-yapan-2021-9-sayili-genelge.txt'}
KO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
yk=lambda p:re.sub(r'^(/home/claude/genel_bilgilendirme_hk/|/tmp/tm/rg/|/tmp/ekd/|RG:)','',p.replace(KO,''))
VAR2.update({k:yk(c[0][0]) for k,(n,t,c) in YI.items() if c and c[0][1]/n>=.9 and k not in VAR2})
out={} # id->yol
def yaz(i,t,don,extra=''):
    if i in VAR2 or i=='19574': return
    y=DZ['yt'].get(i)
    if i in DZ['ocr']: t,don,extra=DZ['ocr'][i],'PDF sayfa görüntüsünden OCR (Tesseract, Türkçe)','NOT: OCR İLE ÇEVRİLDİ. Rakam ve tarihleri kaynaktan teyit ediniz.\n'
    elif i=='5027': t=DZ['5027']
    elif y and len(re.sub(r'\s','',y))>=.7*len(re.sub(r'\s','',t)): t=y
    elif y: print('kısa',i,len(y),len(t))
    b,tur,tar=L[i][:3]; g,a,y=tar.split('.')
    if tur=='Resmi Gazete' and tar=='30.12.2007': y,p='tarihsiz','tarihsiz'
    else: p=y+a+g
    d=R+'mevzuat-arsivi/'+KL[tur]+'/'+y+'/'; os.makedirs(d,exist_ok=True)
    f=d+f'{p}-{i}-{slug(b)}.txt'
    h=f"KAYNAK: https://www.turmob.org.tr/mevzuat/Pdf/{i}\nADI: {b}\nTÜR: {tur} (TÜRMOB mevzuat arşivi)\nTÜRMOB KAYIT TARİHİ: {tar if y!='tarihsiz' else 'sitede 30.12.2007 (toplu kayıt tarihi; belgenin tarihi değildir)'}\nALINMA: {A}\nDÖNÜŞTÜRME: {don}\nDURUM: gov.tr kaynağıyla karşılaştırılmadı; depodaki resmî metinlerde bulunmadığı için TÜRMOB kopyasından alındı.\n{extra}\n"
    open(f,'w',encoding='utf-8').write(h+temiz(t)); out[i]=f[len(R):]
J119=J('r119.json')
RGNO=J('rgno.json')
b='sitedeki dosya açılmıyor veya boş'
NEDEN={**{k:b for k in('1487','1686','3005','3200','3209','3752','4688','4747','8650','8861','19574','5027')},'1169':'yasalaşmış tasarı (6098 sayılı Kanun depoda); sıkıştırılmış dosya','17019':'kurum faaliyet raporu','17039':'kitap','17346':'kurum stratejik planı','257':'disiplin kurulu ilanı; kişi adları içeriyor','80':'2000 öncesi Resmî Gazete (arşiv kapsamı dışında)','87':'2000 öncesi Resmî Gazete (arşiv kapsamı dışında)','88':'2000 öncesi Resmî Gazete (arşiv kapsamı dışında)','103':'2000 öncesi Resmî Gazete (arşiv kapsamı dışında)','11400':'vergi takvimi (yalnız ilgili yıl için)','13060':'vergi takvimi (yalnız ilgili yıl için)','17986':'kanun teklifi (yürürlükteki mevzuat değil)','807':'sayı numarası sitede hatalı yazılmış; eşleştirilemedi'}
OLU={str(x[0]) for x in fp['WR'] if x[3] in(1245,3808)}-set(NEDEN)
def main():
    dbe['387']=open(T+'dbt/387.txt',encoding='utf-8-sig').read(); dbo['387'][0]='eksik'
    if os.path.isdir(R+'mevzuat-arsivi'): shutil.rmtree(R+'mevzuat-arsivi')
    PDF='sitedeki PDF’in metin katmanından; satır düzeni ve bazı sözcük aralıkları kaynaktan farklı olabilir'
    hed={}
    for i,t in ek.items(): hed.setdefault(son.get(i,i),t)
    for i,t in hed.items():
        if i in KISISEL or i in UZ or i in BOZUK or L[i][1]=='Resmi Gazete' and i not in ek: continue
        if len(re.sub(r'\s','',t))<80: continue
        yaz(i,t,PDF)
    for i,t in r1.items():
        if i in UZ or i in RGA or r1o[i][0]=='var' or len(re.sub(r'\s','',t))<80: continue
        yaz(i,t,'sitedeki Word dosyasından LibreOffice ile' if J119[i].get('b') else PDF)
    ana=collections.defaultdict(list)
    for k,t in dbe.items(): ana[k.split('_')[0]].append((int(k.split('_')[1]) if '_' in k else 0,t))
    for i,v in ana.items():
        t='\n\n'.join((f'[Dosya {n+1}]\n' if len(v)>1 else '')+x for n,(_,x) in enumerate(sorted(v)))
        if len(re.sub(r'\s','',t))<80: continue
        yaz(i,t,'Word/Excel dosyasından LibreOffice ile')
    for i,t in ocr.items():
        if izo.get(i,[0])[0]>=.7 or i in out: continue
        yaz(i,t,'taranmış belgeden OCR (Tesseract, Türkçe)','NOT: OCR İLE ÇEVRİLDİ. Rakam ve tarihleri kaynaktan teyit ediniz.\n')
    # dizin
    rows=[]
    c=collections.Counter()
    for i,v in L.items():
        d='';n=''
        if i in out: d,n='eklendi','diger-kaynaklar/turmob/'+out[i]
        elif son.get(i,i)!=i and k3[i][0]=='yok': d,n='metni sitede yok','aynı adlı dosyanın üzerine '+son[i]+' numaralı belge yazılmış'
        elif i in VAR2: d,n='depoda var',VAR2[i]
        elif i in UZ: d,n='metni sitede yok','aynı adlı dosyanın üzerine '+(UZ[i]+' numaralı' if UZ[i].isdigit() else UZ[i])+' belge yazılmış'
        elif i in RGA: d,n='depoda var',RGA[i]
        elif i in r1o and r1o[i][0]=='var': d,n='depoda var',yk(r1o[i][4])
        elif i in dbo and dbo[i][0]=='var': d,n='depoda var',yk(dbo[i][4])
        elif i in KISISEL: d,n='alınmadı','kişisel veri içeriyor'
        elif i in iz and iz[i][2] and iz[i][2][0][1]/max(1,iz[i][0])>=.7: d,n='depoda var',yk(iz[i][2][0][0])
        elif izo.get(i,[0])[0]>=.7: d,n='depoda var',yk(izo[i][1])
        elif k3[i][0]!='yok':
            p=yk(k3[i][1] or ''); d='depoda var'; n='resmi-gazete/%s/%s/%s.md'%(p[:4],p[4:6],p) if re.fullmatch(r'\d{8}',p) else ('sgk/kaysis/'+p if k3[i][0]=='sgkno' else p)
        elif v[1]=='Resmi Gazete' and str(v[3]) in RGNO: d,n='depoda var',yk('/tmp/tm/'+RGNO[str(v[3])])+' (aynı Resmî Gazete sayısı; metin tek tek karşılaştırılmadı)'
        elif i in OLU: d,n='metni sitede yok','sitedeki dosya bağlantısı ölü (404)'
        elif i in NEDEN: d,n=('metni sitede yok' if NEDEN[i].startswith('sitedeki dosya') else 'alınmadı'),NEDEN[i]
        elif i in DUP: d,n='yinelenen kayıt',DUP[i]+' numaralı kayıtla aynı metin'
        else: d,n='alınmadı',''
        c[(v[1],d)]+=1; rows.append([i,v[2],v[1],v[0],d,n])
    with open(R+'dizin-mevzuat-arsivi.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(['turmob_id','kayit_tarihi','tur','baslik','durum','yol_veya_aciklama']); w.writerows(rows)
    t=collections.defaultdict(dict)
    for (a,b),n in c.items(): t[a][b]=n
    for a in t: print(a,t[a])
    print(len(out),sum(os.path.getsize(R+x) for x in out.values())/1e6,'MB')
    al=[r for r in rows if r[4]=='alınmadı']; json.dump(al,open(T+'alinmadi.json','w'),ensure_ascii=False); print(len(al)); [print(*r[:4]) for r in al[:40]]
if __name__=='__main__': main()
