const nameCache = 'bdh-e1e0df5fb8'
const paths = ["./","00-mulai-di-sini.html","assets/buku.css","assets/catalog.js","assets/diagrams.css","assets/favicon.svg","assets/fonts/atkinson-hyperlegible-mono-latin-wght-normal.woff2","assets/fonts/atkinson-hyperlegible-next-latin-wght-italic.woff2","assets/fonts/atkinson-hyperlegible-next-latin-wght-normal.woff2","assets/fonts/besley-latin-wght-normal.woff2","assets/gambar/grafik-1.png","assets/gambar/grafik-2.png","assets/gambar/grafik-3.png","assets/gambar/grafik-4.png","assets/gambar/grafik-5.png","assets/halus.css","assets/lab.js","assets/page.js","assets/progress-core.js","assets/quiz-core.js","assets/quiz.js","assets/site.css","assets/sql/sql-wasm.js","assets/sql/sql-wasm.wasm","assets/store.js","assets/ui.js","da-01-apa-itu-data-analyst.html","da-02-excel-fondasi.html","da-03-excel-rumus-inti.html","da-04-excel-lookup-tanggal-teks.html","da-05-excel-data-cleaning.html","da-06-excel-pivottable.html","da-07-excel-visualisasi-dashboard.html","da-08-statistik-untuk-analis.html","da-09-langkah-berikutnya.html","hr-01-peta-dunia-hr.html","hr-02-rekrutmen-dan-seleksi.html","hr-03-onboarding-dan-pengembangan.html","hr-04-manajemen-kinerja.html","hr-05-kompensasi-dan-aturan-ketenagakerjaan.html","hr-06-engagement-dan-hubungan-karyawan.html","hr-07-people-analytics.html","hr-08-karier-dan-portofolio.html","index.html","kunci-jawaban.html","latihan/kantor.db","latihan/latihan-people-analytics.xlsx","latihan/python-people-analytics.ipynb","lembar-kerja.html","progres.html","py-01-dasar-python.html","py-02-pandas.html","py-03-meringkas-dan-membersihkan.html","py-04-grafik-dan-statistik.html","sq-01-mengambil-data.html","sq-02-meringkas-data.html","sq-03-menggabungkan-tabel.html","sq-04-query-bertingkat.html","ujian.html"]

self.addEventListener('install', event => event.waitUntil((async () => {
  const cache = await caches.open(nameCache)
  // 'reload' melewati cache HTTP browser. Tanpa ini, simpanan baru bisa terisi file versi lama.
  const fresh = paths.map(path => new Request(path, { cache: 'reload' }))
  try { await cache.addAll(fresh) }
  catch { await Promise.allSettled(fresh.map(request => cache.add(request))) }
  await self.skipWaiting()
})()))

self.addEventListener('activate', event => event.waitUntil((async () => {
  const keys = await caches.keys()
  await Promise.all(keys.filter(key => key.startsWith('bdh-') && key !== nameCache).map(key => caches.delete(key)))
  await self.clients.claim()
})()))

async function serve(request, html) {
  const cache = await caches.open(nameCache).catch(() => null)
  const cached = () => cache?.match(request).catch(() => undefined)
  if (!html) {
    const hit = await cached()
    if (hit) return hit
  }
  try {
    const response = await fetch(request, { cache: 'no-cache' })
    if (response.ok && cache) await cache.put(request, response.clone()).catch(() => {})
    return response
  } catch {
    if (html) return await cached() || await cache?.match('index.html') || Response.error()
    return Response.error()
  }
}

self.addEventListener('fetch', event => {
  const req = event.request
  const url = new URL(req.url)
  if (req.method !== 'GET' || url.origin !== self.location.origin) return
  event.respondWith(serve(req, req.mode === 'navigate' || url.pathname.endsWith('.html') ||
    req.headers.get('accept')?.includes('text/html')))
})
