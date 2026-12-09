const CACHE = 'gps-trace-v1';
const ASSETS = ['/', '/manifest.json', '/icon.svg'];

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

// Dùng bản đã lưu ngay (nhanh, chạy được khi mất mạng),
// đồng thời tải bản mới ở nền để lần mở sau được cập nhật.
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  if (new URL(req.url).origin !== location.origin) return;

  const key = req.mode === 'navigate' ? '/' : req;

  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const cached = await cache.match(key, { ignoreSearch: true });
    const network = fetch(req)
      .then(res => {
        if (res.ok && !res.redirected) cache.put(key, res.clone());
        return res;
      })
      .catch(() => null);

    if (cached) { e.waitUntil(network); return cached; }
    return (await network) || new Response('Đang offline và chưa có bản lưu.', { status: 503 });
  })());
});
