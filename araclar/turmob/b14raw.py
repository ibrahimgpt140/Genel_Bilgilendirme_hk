import json,os,sys
R=os.environ['ARAC_SONUC']+'/mcp-remote-devices-Claude_Browser__javascript_tool-'
s=''
for i in sys.argv[2:]:
    t=json.load(open(R+i+'.txt'))[0]['text']; s+=json.loads(t[:t.rindex('\n\n(captured at')])
n,s=s.split('|',1); n=int(n); a=k=0; o=bytearray()
for c in s:
    a=(a<<14|(ord(c)-0x3400))&0xffffffff; k+=14
    while k>=8: k-=8; o.append((a>>k)&255)
open(sys.argv[1],'wb').write(o[:n]); print(n,len(o))
