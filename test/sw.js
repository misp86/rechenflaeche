// Startet sofort aus dem Speicher. Eine neue Fassung dieser Datei lädt im Hintergrund alles neu, die App weist dann darauf hin
const V='rftest-69 (01.01.2027 (106))',F=["./", "manifest.webmanifest", "../icon-192.png", "../atkinson-400.woff2", "../atkinson-700.woff2", "../caveat-400.woff2", "../caveat-700.woff2", "../caveat.woff2", "../courier-400.woff2", "../courier-700.woff2", "../lora-400.woff2", "../lora-700.woff2", "../patrick-400.woff2", "../pdf.min.js", "../pdf.worker.min.js"];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(f=>new Request(f,{cache:'no-cache'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('rftest-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||u.pathname.includes('/nextcloud-test/'))return;
 e.respondWith((async()=>{const c=await caches.open(V),da=await c.match(e.request,{ignoreSearch:true});if(da)return da;
  try{return await fetch(e.request)}catch(x){const r=e.request.mode==='navigate'&&await c.match('./');if(r)return r;throw x}})())});
