self.addEventListener('install', () => self.skipWaiting())
self.addEventListener('activate', event => event.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith('coba-bdh-')) await caches.delete(k)
  await self.registration.unregister()
  for (const c of await self.clients.matchAll()) c.navigate(c.url).catch(() => {})
})()))
