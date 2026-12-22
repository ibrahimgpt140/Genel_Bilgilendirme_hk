import numpy as np, json,sys,os,re,collections
from multiprocessing import Pool
K=22
M=str.maketrans('çğıöşüâîûÇĞİÖŞÜÂÎÛIĢģĠġ','cgiosuaiucgiosuaiuissii')
rx=re.compile(r'[^a-z0-9]+')
def ns(s): return rx.sub('',s.translate(M).lower())
B=np.uint64(1099511628211)
inv=pow(1099511628211,-1,2**64)
def hs(b):
    # butun K pencerelerinin ozeti
    n=len(b)-K+1
    if n<=0: return np.zeros(0,np.uint64)
    a=np.frombuffer(b,np.uint8).astype(np.uint64)*np.uint64(0x9E3779B97F4A7C15); h=np.zeros(n,np.uint64)
    for i in range(K): h=h*B+(a[i:i+n]^(a[i:i+n]>>np.uint64(29)))
    return h
Q=None
def init(q):
    global Q; Q=q
def f1(p):
    try: s=open(p,errors='replace').read()
    except Exception: return p,None
    s=re.sub(r'-\n\s*','',s)
    h=hs(ns(s).encode())
    if not len(h): return p,None
    i=np.searchsorted(Q,h); i[i==len(Q)]=0
    r=np.unique(Q[i[Q[i]==h]]); return p,r if len(r) else None
def keys(t): 
    x=ns(t); return [x[j:j+K] for j in range(0,max(1,len(x)-K+1),K) if len(x[j:j+K])==K][:3]
def ara(D,files):  # D: id->[ornek metinler] ; doner id->(anahtar sayisi, [(dosya,isabet)..])
    ka={i:[k for p in ps for k in keys(p)] for i,ps in D.items()}
    allk=sorted({k for v in ka.values() for k in v}); h=np.array([hs(k.encode())[0] for k in allk],np.uint64) if allk else np.zeros(0,np.uint64)
    q=np.unique(h); hk=collections.defaultdict(set)
    ho=dict(zip(allk,h.tolist()))
    where=collections.defaultdict(list)
    with Pool(4,init,(q,)) as P:
        for p,r in P.imap_unordered(f1,files,64):
            if r is not None:
                for x in r.tolist(): where[x].append(p)
    out={}
    for i,ks in ka.items():
        c=collections.Counter()
        tum=0
        for k in set(ks):
            w=where.get(ho[k],()); tum+=bool(w)
            for p in w: c[p]+=1
        out[i]=(len(set(ks)),tum,c.most_common(3))
    return out
