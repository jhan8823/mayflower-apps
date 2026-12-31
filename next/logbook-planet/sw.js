// network first: always the newest app when online, last copy when offline
const C='mf-planner-planet-v1';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
e.respondWith(fetch(r,{cache:'no-cache'}).then(x=>{if(x.ok){const c=x.clone();caches.open(C).then(k=>k.put(r,c));}return x;}).catch(()=>caches.match(r,{ignoreSearch:true}).then(x=>x||Response.error())));});
