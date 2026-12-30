// Immer zuerst die neueste Version aus dem Netz, ohne Netz die gespeicherte
const V='rftest-25 (30.12.2026 (62))',F=["./", "manifest.webmanifest", "../icon-192.png", "../atkinson-400.woff2", "../atkinson-700.woff2", "../caveat-400.woff2", "../caveat-700.woff2", "../caveat.woff2", "../courier-400.woff2", "../courier-700.woff2", "../lora-400.woff2", "../lora-700.woff2", "../patrick-400.woff2", "../pdf.min.js", "../pdf.worker.min.js"];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(f=>new Request(f,{cache:'no-cache'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('rftest-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||u.pathname.includes('/nextcloud-test/'))return;
 e.respondWith((async()=>{const c=await caches.open(V),alt=()=>c.match(e.request,{ignoreSearch:true}).then(r=>r||(e.request.mode==='navigate'?c.match('./'):undefined));
  const netz=fetch(new Request(e.request.url,{cache:'no-cache'})).then(r=>{if(r.ok)e.waitUntil(c.put(e.request.url,r.clone()).catch(()=>{}));return r});netz.catch(()=>{});
  const da=await alt();if(!da)return netz;
  return Promise.race([netz.then(r=>r.ok?r:da,()=>da),new Promise(r=>setTimeout(()=>r(da),4000))])})())});
