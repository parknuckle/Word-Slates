// A new release installs alongside the working copy. Let the browser switch
// workers only after the last old window closes, so levels and code stay paired.
importScripts('./offline-files.js');
const prefix = 'wordslates:' + self.registration.scope + ':';
const name = prefix + self.release;
const urls = self.files.map(file => new URL(file, self.registration.scope).href);
const paths = new Set(urls);

self.addEventListener('install', event => {
  event.waitUntil(caches.open(name).then(cache =>
    cache.addAll(urls.map(url => new Request(url, { cache: 'reload' })))));
});

self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    for (const key of await caches.keys()) {
      if (key.startsWith(prefix) && key !== name) await caches.delete(key);
    }
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET') return;
  const url = new URL(request.url);
  url.search = '';
  if (url.href === self.registration.scope) url.pathname += 'index.html';
  if (!paths.has(url.href)) return;
  event.respondWith((async () => {
    const cache = await caches.open(name);
    const hit = await cache.match(url.href);
    if (hit) return hit;
    const response = await fetch(request);
    if (response.ok && response.status === 200) await cache.put(url.href, response.clone());
    return response;
  })());
});

// Check the actual cache, including after storage pressure or a failed repair.
self.addEventListener('message', event => {
  if (event.data !== 'check-offline') return;
  event.waitUntil((async () => {
    const cache = await caches.open(name);
    const stored = new Set((await cache.keys()).map(r => r.url));
    const missing = urls.filter(url => !stored.has(url));
    if (missing.length) await cache.addAll(missing);
    event.ports[0].postMessage(true);
  })().catch(() => event.ports[0].postMessage(false)));
});
