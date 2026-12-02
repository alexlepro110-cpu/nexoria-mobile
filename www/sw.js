const CACHE_PREFIX = 'nexoria-mobile-';

self.addEventListener('install', () => {
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  // Supprime les anciens caches (v1/v2) qui pouvaient conserver le défi
  // JavaScript d'InfinityFree ou une ancienne version de la page.
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys
          .filter((key) => key.startsWith(CACHE_PREFIX))
          .map((key) => caches.delete(key))
      )
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  // Les pages sont toujours demandées au réseau, jamais servies depuis un
  // cache qui pourrait contenir le défi anti-bot d'InfinityFree.
  if (event.request.mode === 'navigate' || event.request.destination === 'document') {
    event.respondWith(fetch(event.request, { cache: 'no-store' }));
  }
});
