// Install the complete release before switching the offline cache.
importScripts('./offline-files.js');
const prefix = 'wordslates:' + self.registration.scope + ':';
const name = prefix + self.release;
const urls = self.files.map(file => new URL(file, self.registration.scope).href);
const paths = new Set(urls);

self.addEventListener('install', event => {
  event.waitUntil((async () => {
    const cache = await caches.open(name);
    await cache.addAll(urls.map(url => new Request(url, { cache: 'reload' })));
    // One-time migration for builds without the update button. Existing
    // screens stay open, but the next launch can use the new menu.
    const legacy = ['ad41a9dd8380452a', '336e3cc5fb182e3d', 'fcd9c581935246a3'];
    const keys = await caches.keys();
    if (legacy.some(id => keys.includes(prefix + id))) await self.skipWaiting();
  })());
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
  if (event.data === 'apply-update') {
    event.waitUntil(self.skipWaiting());
    return;
  }
  if (event.data !== 'check-offline') return;
  event.waitUntil((async () => {
    const cache = await caches.open(name);
    const stored = new Set((await cache.keys()).map(r => r.url));
    const missing = urls.filter(url => !stored.has(url));
    if (missing.length) await cache.addAll(missing);
    event.ports[0].postMessage(true);
  })().catch(() => event.ports[0].postMessage(false)));
});
