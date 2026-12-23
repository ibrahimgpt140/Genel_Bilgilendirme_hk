// UYAP Mevzuat ve İçtihat Programı (mevzuat.adalet.gov.tr) – karar künyesi ve tam metin çekme.
// İstekler sitenin kendi sayfası içinden, sitenin kullandığı açık uçlara yapılır. Site aşırı talepte
// 429 verip 1 dakika beklenmesini ister; betik bu süreye uyar.
//
// Künye: node uyap_ictihat.js kunye sorgular.json cikti.jsonl
//   sorgular.json: [{"ad":"vddk-2019","data":{"itemTypeList":["DANISTAYKARAR"],"birimAdi":"...","kararNoYil":2019,"phrase":"\"vergi usul kanunu\""}}, ...]
// Metin: node uyap_ictihat.js metin idler.txt cikti_klasoru [azami_saniye]
// Her iki kip de kaldığı yerden sürer (alınmış sorgu/karar yeniden istenmez).
const { chromium } = require('playwright'); const fs = require('fs');
const SITE = 'https://mevzuat.adalet.gov.tr/', UC = 'https://bedesten.adalet.gov.tr/emsal-karar/';
const SAYFA = 100, ARA_MS = 150;
const bekle = ms => new Promise(r => setTimeout(r, ms));
async function ac() {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.route(/\.(webp|ttf|png|svg|woff2?)(\?|$)/, r => r.abort());
  await p.goto(SITE, { waitUntil: 'load', timeout: 60000 });
  const iste = async (yol, data) => {
    for (let t = 0; t < 6; t++) {
      const r = await p.evaluate(async ([u, data]) => {
        try {
          const r = await fetch(u, { method: 'POST', headers: { 'Content-Type': 'application/json; charset=utf-8', AdaletApplicationName: 'UyapMevzuat' },
            body: JSON.stringify({ data, applicationName: 'UyapMevzuat', paging: true }), signal: AbortSignal.timeout(45000) });
          return { s: r.status, ra: r.headers.get('Retry-After'), t: await r.text() };
        } catch (e) { return { s: 0, t: String(e) }; }
      }, [UC + yol, data]);
      if (r.s === 200) { try { const j = JSON.parse(r.t); if (j.metadata?.FMTY === 'SUCCESS') return j.data; return { hata: j.metadata?.FMTE || r.t.slice(0, 200) }; } catch (e) { r.t = 'JSON değil: ' + r.t.slice(0, 120); } }
      // 429 tarayıcıda CORS hatası (0) olarak da görünebilir: ikisinde de en az 1 dakika beklenir
      const sn = r.s === 429 || r.s === 0 ? Math.max(Number(r.ra) || 0, 60) : 5 * (t + 1);
      console.log('bekleme', r.s, sn + ' sn', r.t.slice(0, 100)); await bekle(sn * 1000);
    }
    throw new Error('istek 6 denemede yanıt vermedi: ' + yol);
  };
  return { b, iste };
}
async function kunye(sorguF, cikti) {
  const biten = new Set(fs.existsSync(cikti) ? fs.readFileSync(cikti, 'utf8').split('\n').filter(Boolean).map(JSON.parse).filter(x => x.bitti).map(x => x.bitti) : []);
  const { b, iste } = await ac();
  for (const q of JSON.parse(fs.readFileSync(sorguF, 'utf8'))) {
    if (biten.has(q.ad)) continue;
    const gor = new Map(); let total = null, hata = null;
    for (let s = 1; total === null || (s - 1) * SAYFA < total; s++) {
      const d = await iste('searchDocuments', { pageSize: SAYFA, pageNumber: s, ...q.data, sortFields: ['KARAR_TARIHI'], sortDirection: 'desc' });
      if (d.hata) { hata = d.hata; break; }
      total = d.total || 0;
      for (const x of d.emsalKararList || []) gor.set(x.documentId, { ad: q.ad, id: x.documentId, tur: x.itemType?.name, daire: x.birimAdi, esas: x.esasNo, karar: x.kararNo, tarih: x.kararTarihiStr || '' });
      if (!(d.emsalKararList || []).length) break;
      await bekle(ARA_MS);
    }
    if (hata) { console.log('HATA', q.ad, hata); continue; }
    fs.appendFileSync(cikti, [...gor.values(), { bitti: q.ad, total, alinan: gor.size }].map(x => JSON.stringify(x)).join('\n') + '\n');
    console.log(q.ad, gor.size + '/' + total, gor.size === total ? '' : 'EKSİK');
  }
  await b.close();
}
async function metin(idF, out, azami) {
  fs.mkdirSync(out, { recursive: true }); const t0 = Date.now();
  const ids = fs.readFileSync(idF, 'utf8').split('\n').filter(Boolean).filter(id => !fs.existsSync(`${out}/${id}.html`));
  const { b, iste } = await ac(); let ok = 0, err = 0;
  for (const id of ids) {
    if (azami && Date.now() - t0 > azami * 1000) break;
    const d = await iste('getDocumentContent', { documentId: id });
    if (!d || d.hata || !d.content || !/html/.test(d.mimeType)) { err++; fs.appendFileSync(`${out}/_hatalar.txt`, `${id}\t${d?.hata || d?.mimeType || 'boş'}\n`); }
    else { fs.writeFileSync(`${out}/${id}.tmp`, Buffer.from(d.content, 'base64')); fs.renameSync(`${out}/${id}.tmp`, `${out}/${id}.html`); ok++; }
    await bekle(ARA_MS);
  }
  console.log('alınan', ok, 'hata', err, 'kalan', ids.length - ok - err, 'süre', Math.round((Date.now() - t0) / 1000) + ' sn'); await b.close();
}
const [kip, a, c, d] = process.argv.slice(2);
(kip === 'kunye' ? kunye(a, c) : kip === 'metin' ? metin(a, c, Number(d) || 0) : Promise.reject(new Error('kip: kunye | metin')))
  .catch(e => { console.error(e.message); process.exit(1); });
