// Danıştay Karar Arama – sitenin kendi arayüzünden arama; filtreler arayüzde bulunan alanlarla (daire, karar no yıl/sıra, karar tarihi) sınırlıdır.
const { chromium } = require('playwright');
const BASE='https://karararama.danistay.gov.tr/';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
// Sayfanın yüklediği adalet.gov.tr/uyap yan istekleri (arasta, cdn.uyap) aramada gerekmiyor; ulaşılamadıklarında sayfayı dakikalarca bekletiyor.
const YAN_ISTEK=/arasta\.adalet\.gov\.tr|cdn\.uyap\.gov\.tr/;
async function yanIstekEngelle(p){ await p.route(u=>YAN_ISTEK.test(u.toString()),r=>r.abort()); }
const SAYFA=100;   // sitenin varsayılanı 10; 100 ile pencere bölme ihtiyacı azalır (14.12.2026 denendi)
async function open(b){
  const p=await b.newPage({viewport:{width:1280,height:1400}});
  await yanIstekEngelle(p);
  let birimler=null;
  p.on('response',async r=>{ if(r.url().includes('getBirimler')) { try{birimler=(await r.json()).data;}catch(e){} } });
  await p.goto(BASE,{waitUntil:'networkidle',timeout:60000});
  await p.getByText('Tamam',{exact:true}).click({timeout:3000}).catch(()=>{});
  await p.getByText('Detaylı Arama').click(); await p.waitForTimeout(800);
  p._birimler=()=>birimler;
  return p;
}
// q: {kw:[], daire:[], kararNoYil, siraStart, siraEnd, tarihStart, tarihEnd, sort:'DESC'}
async function search(p,q){
  if(p._used){ await p.goto(BASE,{waitUntil:'domcontentloaded',timeout:60000}); await p.getByText('Detaylı Arama').waitFor({timeout:30000}); await p.getByText('Tamam',{exact:true}).click({timeout:1500}).catch(()=>{}); await p.getByText('Detaylı Arama').click(); await p.waitForTimeout(500); }
  p._used=true;
  await p.unroute('**/getEmsalKarar').catch(()=>{});
  await p.route('**/getEmsalKarar', async route=>{
    const body=JSON.parse(route.request().postData()); const d=body.data;
    d.andKelimeler=q.kw||[]; d.birimAdiList=q.daire||[];
    d.kararNoYil=q.kararNoYil?String(q.kararNoYil):''; d.kararNoSiraStart=q.siraStart?String(q.siraStart):''; d.kararNoSiraEnd=q.siraEnd?String(q.siraEnd):'';
    d.kararTarihiStart=q.tarihStart||null; d.kararTarihiEnd=q.tarihEnd||null; if(q.sort) d.sortDirection=q.sort; d.pageSize=q.pageSize||SAYFA;
    await route.continue({postData:JSON.stringify(body)});
  });
  const inp=p.locator("input[placeholder=\"Kelime yazıp Enter'a basın...\"]:visible").first();
  if(!(await p.locator('.dx-tag:visible').count())){ await inp.click(); await inp.fill('x'); await inp.press('Enter'); }
  const rp=p.waitForResponse(r=>r.url().includes('getEmsalKarar'),{timeout:45000}); rp.catch(()=>{});
  await p.locator('.dx-button[aria-label="Sorgula"]').last().evaluate(el=>{el.scrollIntoView();});
  await p.locator('.dx-button[aria-label="Sorgula"]').last().click({force:true}).catch(async()=>{});
  const j=await (await rp).json();
  if(!j.data) return {err:JSON.stringify(j).slice(0,300)};
  return {total:j.data.total, list:(j.data.emsalKararList||[]).map(x=>({id:x.documentId,daire:x.birimAdi,esas:x.esasNo,karar:x.kararNo,tarih:x.kararTarihiStr,kyil:x.kararNoYil,ksira:x.kararNoSira,turu:x.kararTuru}))};
}
module.exports={open,search,sleep,chromium,yanIstekEngelle};
