const C='haichizu-1',F=['./','index.html','manifest.webmanifest','icon-180.png','icon-192.png'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(F)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('haichizu-')&&n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
/* いつも最新を取りに行き、電波がないときだけ控えを使う */
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const q=r.clone();e.waitUntil(caches.open(C).then(c=>c.put(u.pathname,q)))}return r}).catch(()=>caches.match(u.pathname).then(r=>r||Response.error())))});
