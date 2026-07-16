const CACHE_NAME = 'dynoinfinity-cache-v1';
const ASSETS_TO_CACHE = [
  '/',
  '/manifest.json',
  '/css/globals.css'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return cache.addAll(ASSETS_TO_CACHE);
    })
  );
});

self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request).then((cachedResponse) => {
      if (cachedResponse) {
        return cachedResponse; // Offline first strategy
      }
      return fetch(event.request).catch(() => {
        // Return custom offline indicator if offline database is triggered
        return new Response("DYNOINFINITY Offline Mode Active. local cognitive layers operational.");
      });
    })
  );
});
