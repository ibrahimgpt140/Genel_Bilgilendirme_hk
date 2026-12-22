// turmob.org.tr sekmesinde çalıştırılan yardımcılar (22.12.2026 taraması). Site buluttan açılmadığından tarayıcı sekmesinden okunur.
// T.work: bağlantı kuyruğunu gezer; PT: PDF metni; rast2+jbe: taranmış PDF'i sıkıştırılmış görsele çevirir; pk14: sonucu sekmeden aktarır.

T.add=(h,f,t)=>{if(mv.test(h)){T.disN=T.disN||{};T.disN[h]=1;return}oa(h,f,t)}

T.work=async()=>{T.active++;while(!T.stop&&Object.keys(T.pages).length<T.max){const it=T.q.shift();if(!it){if(T.active<=1||!T.busy)break;await new Promise(r=>setTimeout(r,500));continue}
 T.busy=(T.busy||0)+1;const [u,from]=it;try{const c=new AbortController();const to=setTimeout(()=>c.abort(),40000);const r=await fetch(u,{signal:c.signal});const ct=r.headers.get('content-type')||'';
 if(!/html/.test(ct)){T.files[u]={from,ct,st:r.status};c.abort()}else{const h=await r.text();const d=new DOMParser().parseFromString(h,'text/html');
 const links=[...d.querySelectorAll('a[href]')];links.forEach(a=>T.add(new URL(a.getAttribute('href'),r.url).href.toString(),u,a.textContent.trim().replace(/\s+/g,' ').slice(0,200)));
 const forms=[...d.forms].map(f=>f.getAttribute('action')+' '+f.method+' '+[...f.elements].map(e=>e.name).join(','));
 const ifr=[...d.querySelectorAll('iframe,embed,object')].map(e=>e.src||e.data||e.getAttribute('src'));
 d.querySelectorAll('script,style,nav,header,footer').forEach(e=>e.remove());
 T.pages[u]={st:r.status,fin:r.url,title:d.title,from,n:links.length,forms,ifr,text:(d.body?.innerText||d.body?.textContent||'').replace(/[ \t]+/g,' ').replace(/\s*\n\s*/g,'\n')};}
 clearTimeout(to)}catch(e){T.err.push([u,from,String(e)])}T.busy--;await new Promise(r=>setTimeout(r,350));}T.active--;}

window.PT=async u=>{const d=await P2.getDocument({url:u}).promise;let t='';for(let i=1;i<=d.numPages;i++){const c=await(await d.getPage(i)).getTextContent();let y=null;for(const x of c.items){const yy=Math.round(x.transform[5]);if(y!==null&&Math.abs(yy-y)>2)t+='\n';t+=x.str;y=yy}t+='\n\n'}return t}

window.rast2=async(url,key,W)=>{const P=VF.contentWindow.PDFJS;const d=await P.getDocument({url}).promise;const out=[];for(let i=1;i<=d.numPages;i++){const pg=await d.getPage(i);let v=pg.getViewport(1);v=pg.getViewport(W/Math.min(v.width,v.height));const c=VF.contentDocument.createElement('canvas');const w=c.width=Math.floor(v.width),h=c.height=Math.floor(v.height);const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,w,h);await pg.render({canvasContext:x,viewport:v,intent:'print'}).promise;const im=x.getImageData(0,0,w,h).data;const g=new Uint8Array(w*h);for(let q=0,o=0;q<w*h;q++,o+=4)g[q]=(im[o]*77+im[o+1]*150+im[o+2]*29)>>8<150?1:0;
const w8=Math.ceil(w/8);const b=new Uint8Array(w8*h);for(let y=1;y<h-1;y++)for(let q=1;q<w-1;q++){const p=y*w+q;if(!g[p])continue;const n=g[p-1]+g[p+1]+g[p-w]+g[p+w]+g[p-w-1]+g[p-w+1]+g[p+w-1]+g[p+w+1];if(n>=2)b[y*w8+(q>>3)]|=128>>(q&7)}
for(let y=h-1;y>0;y--)for(let q=0;q<w8;q++)b[y*w8+q]^=b[(y-1)*w8+q];
out.push([w,h,b]);pg.cleanup&&pg.cleanup()}d.destroy&&d.destroy();IMG2[key]=out}

window.jbe=(w,h,xb)=>{const w8=Math.ceil(w/8);const g=new Uint8Array((w+8)*(h+2));const W=w+8;const row=new Uint8Array(w8);
for(let y=0;y<h;y++){for(let i=0;i<w8;i++)row[i]^=xb[y*w8+i];const o=(y+2)*W+4;for(let x=0;x<w;x++)g[o+x]=row[x>>3]>>(7-(x&7))&1}
const P=new Uint16Array(65536).fill(2048);let low=0,range=0xFFFFFFFF,cache=0,cs=1;let out=new Uint8Array(1<<16),n=0;
const put=b=>{if(n==out.length){const q=new Uint8Array(n*2);q.set(out);out=q}out[n++]=b};
const sl=()=>{if(low<0xFF000000||low>=4294967296){const c=low>=4294967296?1:0;let t=cache;do{put((t+c)&255);t=255}while(--cs);cache=(low>>>24)&255;if(c)cache=Math.floor((low-4294967296)/16777216)&255}cs++;low=(low%16777216)*256};
for(let y=0;y<h;y++){const o=(y+2)*W+4,a=o-W,b=o-2*W;for(let x=0;x<w;x++){const c=(g[b+x-1]<<13|g[b+x]<<12|g[b+x+1]<<11|g[a+x-3]<<10|g[a+x-2]<<9|g[a+x-1]<<8|g[a+x]<<7|g[a+x+1]<<6|g[a+x+2]<<5|g[a+x+3]<<4|g[o+x-4]<<3|g[o+x-3]<<2|g[o+x-2]<<1|g[o+x-1]);
const p=P[c];const bd=(range>>>12)*p;if(!g[o+x]){range=bd;P[c]=p+((4096-p)>>4)}else{low+=bd;range=(range-bd)>>>0;P[c]=p-(p>>4)}while(range<16777216){range=(range*256)>>>0;sl()}}}
for(let i=0;i<5;i++)sl();return out.slice(0,n)}

window.pk14=async(name,obj)=>{const b=new Uint8Array(await new Response(new Blob([JSON.stringify(obj)]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());OUT[name]=b.length+'|'+enc14(b);return [OUT[name].length,OUT[name].length/248000,b.length]}

window.enc14=b=>{let o=[],a=0,n=0,s='';for(let i=0;i<b.length;i++){a=(a<<8|b[i])&0x3fffff;n+=8;if(n>=14){n-=14;o.push(0x3400+((a>>n)&0x3fff));if(o.length>8000){s+=String.fromCharCode(...o);o=[]}}}if(n)o.push(0x3400+((a<<(14-n))&0x3fff));return s+String.fromCharCode(...o)}

window.b64=b=>{let r='';for(let i=0;i<b.length;i+=30000)r+=String.fromCharCode(...b.subarray(i,i+30000));return btoa(r)}
