import json,re,os,sys,csv,urllib.parse as U,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import derle as D
R=D.R; c=D.J('core.json'); L=D.J('list.json'); A=D.A
YH=D.DZ['yh']
tx=lambda v:'\n'.join(v['text']) if isinstance(v.get('text'),list) else (v.get('text') or '')
ILT=re.compile(r'(?im)^.*(Ayrıntılı bilgi için|e-?Posta\s*:|Telefon No|Faks No|Asistan|KEP Adresi).*$')
def yaz(yol,url,ad,tur,ek,don,t):
    os.makedirs(os.path.dirname(R+yol),exist_ok=True)
    t=re.sub(r'(?s)Ayrıntılı bilgi için\s*:.{0,60}?Telefon No\s*:\s*[\d /]+','[iletişim bilgisi çıkarıldı]',D.temiz(t)); t=re.sub(r'[\w.]+ ?@ ?turmob ?\. ?org ?\. ?tr','[e-posta]',t)
    open(R+yol,'w',encoding='utf-8').write(f'KAYNAK: {url}\nADI: {ad}\nTÜR: {tur}\n{ek}ALINMA: {A}\nDÖNÜŞTÜRME: {don}\n\n'+t)
# kararlar
KA=[('20-Mecburi','1996-22535-emanet-para-makbuzu','26.01.1996 / 22535','RG metni resmî siteden teyit edilmedi (2000 öncesi arşiv taranmış görüntüdür).'),
('22586_ORT','1996-22586-ortaklik-burosu','20.03.1996 / 22586','RG metni resmî siteden teyit edilmedi (2000 öncesi arşiv taranmış görüntüdür).'),
('22-Mecburi','2001-24557-kase-kullanma','18.10.2001 / 24557',''),('23-Mecburi','2001-24557-vuk-mukerrer-227-beyanname-imzalama','18.10.2001 / 24557',''),('24-Mecburi','2001-24557-meslek-ahlak-kurallari','18.10.2001 / 24557',''),
('25-Mecburi','2017-30153-isyeri-hizmet-kalite-izleme','13.12.2013 / 28850; değişiklik 13.08.2017 / 30153',''),('26-Mecburi','2013-28850-haksiz-rekabetle-mucadele-yazilimi','13.12.2013 / 28850','')]
PDF='sitedeki PDF’in metin katmanından; satır düzeni ve bazı sözcük aralıkları kaynaktan farklı olabilir'
rg=lambda p:re.sub(r'[^a-zçğıöşü]','',open(D.T+'rg/resmi-gazete/'+p,encoding='utf-8').read().replace('I','ı').replace('İ','i').lower())
r01=rg('2001/10/20011018.md')
for a,ad,g,n in KA:
    k=[k for k in c if a in U.unquote(k)][0]; t=YH.get(k[2:]) or tx(c[k])
    if '24557' in ad:
        z=re.sub(r'[^a-zçğıöşü]','',D.temiz(t).replace('I','ı').replace('İ','i').lower()); P=[z[i:i+40] for i in range(200,len(z)-40,40)]; q=sum(p in r01 for p in P)/max(1,len(P)); n='Kararın adı, tarihi ve sayısı Resmî Gazete fihristinde doğrulandı (resmi-gazete/2001/10/20011018.md); maddeler Resmî Gazete sayfasında görsel olduğundan metin karşılaştırılamadı.'
    elif not n: n='Resmî Gazete ilanlar bölümünde yayımlandı; depodaki arşiv metninde yer almıyor, resmî siteden teyit edilmedi.'
    print(ad,len(t),n); yaz('mecburi-meslek-kararlari/'+ad+'.txt',k[2:],c[k]['m'][0],'TÜRMOB mecburi meslek kararı',f'RESMÎ GAZETE: {g}\nDURUM: {n}\n',PDF,t)
# genelgeler
oc=D.J('ocr_ham.json') if os.path.exists(D.T+'ocr_ham.json') else {}
im=lambda s:'\n\n'.join(open(D.T+'img/'+f).read() for f in sorted(os.listdir(D.T+'img')) if f.startswith(s+'_') and f.endswith('.pbm.txt'))
OC='taranmış belgeden OCR (Tesseract, Türkçe)'
for k,v in c.items():
    m=v['m'][0]
    if not('16/turmob-genelge' in str(v['m'][1:]) ): continue
    no=re.search(r'(20\d\d)/(\d)',m); no=f'{no[1]}-{no[2]}'; dn=re.search(r'(20\d\d)[-_](\d)',U.unquote(k).split('/')[-1]); dn=f'{dn[1]}-{dn[2]}' if dn else no
    if no=='2025-1': t,d,n=YH.get(k[2:]) or tx(v),PDF,''
    else:
        t=oc.get('G'+dn) or im(no) ; d=OC; n='NOT: OCR İLE ÇEVRİLDİ. Rakam ve tarihleri kaynaktan teyit ediniz.\n'
        if no!=dn or no=='2023-1': n+='NOT: Sitedeki başlık ile belgenin üzerindeki genelge numarası farklıdır ('+(dn.replace('-','/') if no!=dn else '2022/1')+').\n'
    print(no,dn,len(t)); 
    if t: yaz(f'genelgeler/{no}-genelge.txt',k[2:],m,'TÜRMOB genelgesi',n,d,t)
def dz(ad,bas,rows):
    with open(R+ad,'w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f); w.writerow(bas); w.writerows(rows)
B='https://www.turmob.org.tr'
dz('dizin-sirkuler.csv',['sayi_tarih','baslik','adres'],[[v[0],v[1],B+k.rsplit('/',1)[0]] for k,v in L['sir'].items()])
dz('dizin-pratik-bilgi.csv',['baslik','adres'],[[v[0],B+k.rsplit('/',1)[0]] for k,v in L['pra'].items()])
