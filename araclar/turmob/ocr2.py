import json,struct,subprocess,os,re
from multiprocessing import Pool
b=open('img.bin','rb').read(); n=struct.unpack('>I',b[:4])[0]; H=json.loads(b[4:4+n]); o=4+n; J=[]
os.makedirs('sc',exist_ok=True)
for k,i,w,h,l in H: J.append((k,i,w,h,o,l)); o+=l
def f(j):
    k,i,w,h,o,l=j; p=f'sc/{k}_{i:02d}'
    if not os.path.exists(p+'.txt'):
        subprocess.run(['./jbd','img.bin',str(o),str(l),str(w),str(h),p+'.pbm'],check=True)
        subprocess.run(['tesseract',p+'.pbm',p,'-l','tur','--dpi','150'],env={**os.environ,'OMP_THREAD_LIMIT':'1'},stderr=subprocess.DEVNULL)
if __name__=='__main__':
    print(len(J),o,len(b)); 
    with Pool(4) as P: P.map(f,J,chunksize=2)
    T={}
    for k,i,*_ in J: T.setdefault(k,[]).append(open(f'sc/{k}_{i:02d}.txt').read())
    json.dump({k:'\n\n'.join(v) for k,v in T.items()},open('ocr_ham.json','w'),ensure_ascii=False); print('BITTI',len(T))
