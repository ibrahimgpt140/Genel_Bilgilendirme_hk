#!/usr/bin/env python3
"""TÜRMOB haberlerine ekli resmî belgeler (GİB rehberleri, Bakanlık yazıları) ve gezilen sayfa/dosya kaydı."""
import json,re,os,sys,csv,shutil,urllib.parse as U
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import derle as D, derle2 as D2
R=D.R; h=D.J('ht.json'); iz=D.J('ht_iz.json'); oc=json.load(open(D.T+'h2/ocr_ham.json'))
YI={k[1:]:v for k,v in D.J('yt_iz.json').items() if k[0]=='h'}
VAR={'2013-11sayili-genelge.pdf':'sgk/kaysis/genelgeler/2013-11-2013-11-sayili-sigortalilik-islemleri-genelgesi.txt','ASGARI_UCRET_DESTEK_2016_4 GENELGE.pdf':'sgk/kaysis/genelgeler/2016-4-asgari-ucret-destegi-hakkinda-10-02-2016-tarihli-2016-4-sayili-genelge.txt','29961-6770-kanun.pdf':'resmi-gazete/2017/01/20170127.md'}
def main():
    shutil.rmtree(R+'haber-ekleri',ignore_errors=True); rows=[]
    for u,v in h.items():
        ad=U.unquote(u).split('/')[-1]; kl=U.unquote(u).split('/')[-2]; b=v[-1] if isinstance(v[-1],str) else ''
        if v[0]!='p': rows.append([ad,u,'alınmadı','Word dosyası; aynı belgenin PDF’i incelendi ya da matbu form']); continue
        v[3]=D.DZ['yh'].get(u) or v[3]
        n,t,c=max(iz.get(u,[1,0,[]]),YI.get(u,[1,0,[]]),key=lambda q:q[2][0][1]/q[0] if q[2] else 0); o=c[0][1]/n if c else 0; p=D.yk(c[0][0]) if c else ''
        k=[x for x,y in (('MB2018','MB_CYazisi'),('MB2016','CEVAP YAZISI')) if y in U.unquote(u)]
        gib=re.search(r'GIB|G[İi]B|VERGI REHBER|2016_|6770/basit',U.unquote(u)) and re.search(r'(?i)rehber|brosur|beyan|2016_|vergi',U.unquote(u)) and not re.search(r'1562016|YAZI|/1\.pdf|DUYURU|Bagis',U.unquote(u))
        if k:
            t0='\n'.join(l for l in oc[k[0]].split('\n') if not re.search(r'(?i)bilgi i[çgş]|telefo?n|efon n|teleton|faks|a aks|do[gğ]rulama|bel ?ge ?do|posta|posla|devlet mah|uzman|unanı|ır ananı|bu belge, 5070|İnternet adresi|g[oöa0]v[aâ. ]?.?t?r|gov.?lr|Modi Na|^ *[1-4] ?/?[1-5] *$|re O sb|^, az 3|in ei ii|^ç$|^&-|NOL?: TS|b[iıhbt]+[pt]?i?p?s',l)); A={'MB2018':('GİB yazısı: 7143 Sayılı Kanun Uygulamaları (matrah ve vergi artırımı)','25.07.2018','20180725-gib-7143-sayili-kanun-uygulamalari'),'MB2016':('GİB yazısı: Gözaltına alınan veya tutuklanan meslek mensupları hakkında','16.08.2016','20160816-gib-meslek-mensuplarinin-islemleri')}[k[0]]
            y='haber-ekleri/yazilar/'+A[2]+'.txt'; D2.yaz(y,u,A[0],'Gelir İdaresi Başkanlığının TÜRMOB’a cevap yazısı',f'TARİH: {A[1]}\nNOT: OCR İLE ÇEVRİLDİ. Rakam ve tarihleri kaynaktan teyit ediniz.\n',D2.OC,t0); rows.append([ad,u,'eklendi','diger-kaynaklar/turmob/'+y])
        elif 'KDV_DUYURU' in ad: rows.append([ad,u,'yinelenen kayıt','mevzuat arşivindeki 8872 numaralı kayıtla aynı duyuru'])
        elif ad=='GIB_DUYURU.pdf':
            A=('2016-kdv-1-belge-bilgileri-tablosu-kaldirildi','GİB duyurusu: 2016/03 dönemi KDV 1 beyannamesinde yapılan değişiklik') if 'KDV' in ad else ('20140220-tasdik-ettirilen-defter-bilgi-girisi','GİB duyurusu: Mükelleflerin tasdik ettirdikleri defter bilgi girişi')
            y='haber-ekleri/yazilar/'+A[0]+'.txt'; D2.yaz(y,u,A[1],'GİB duyurusu (TÜRMOB haber eki)','',D2.PDF,v[3]); rows.append([ad,u,'eklendi','diger-kaynaklar/turmob/'+y])
        elif ad in VAR: rows.append([ad,u,'depoda var',VAR[ad]])
        elif o>=.9: rows.append([ad,u,'depoda var',p])
        elif gib and n>20:
            yl=re.search(r'(20[12]\d)',kl+'/'+ad); yl=yl[1] if yl else 'tarihsiz'; bas=' '.join(x.strip() for x in v[3].split('\n') if x.strip())[:140]
            y=f'haber-ekleri/gib-rehberleri/{yl}/'+D.slug(re.sub(r'\.pdf$|\(\d\)','',ad))+'.txt'
            if os.path.exists(R+y): rows.append([ad,u,'yinelenen kayıt',y]); continue
            D2.yaz(y,u,ad,'GİB rehberi veya broşürü (TÜRMOB haber eki; eski yıl sürümü)',f'YIL: {yl}\nDURUM: Eski yıl sürümüdür; tutar ve oranlar güncel değildir.\n',D2.PDF,v[3]); rows.append([ad,u,'eklendi','diger-kaynaklar/turmob/'+y])
        else: rows.append([ad,u,'alınmadı','TÜRMOB yazısı, taslağı, formu ya da eski metin'+(f' (en yakın depo metni: {p})' if o>=.6 else '')])
    D2.dz('dizin-haber-ekleri.csv',['dosya','adres','durum','yol_veya_aciklama'],rows)
    import collections; print(collections.Counter(r[2] for r in rows)); [print(r[0],r[2],r[3][:90]) for r in rows if r[2]in('eklendi','alınmadı')]
if __name__=='__main__': main()
