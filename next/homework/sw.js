// 인터넷이 되면 늘 새 화면, 끊기면 마지막 화면
const C = 'mf-homework-v17';
self.addEventListener('install', (e) => { self.skipWaiting(); e.waitUntil(caches.open(C).then((c) => c.addAll(['./', 'app.js', 'app.css', 'logo.png', 'max.png', 'cargo.svg', 'plex-400.woff2', 'plex-700.woff2']))); });
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', (e) => { const r = e.request; if (r.method !== 'GET' || new URL(r.url).origin !== location.origin) return; e.respondWith(fetch(r, { cache: 'no-cache' }).then((x) => { if (x.ok) { const c = x.clone(); caches.open(C).then((k) => k.put(r, c)); } return x; }).catch(() => caches.match(r, { ignoreSearch: true }).then((x) => x || Response.error()))); });
