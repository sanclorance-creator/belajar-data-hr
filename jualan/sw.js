const nameCache = 'coba-bdh-051b36137b'
const paths = ["./","00-mulai-di-sini.html","404.html","assets/bank.json?v=e8375030","assets/batu.css?v=f01791b1","assets/batu.js?v=a35ae0ff","assets/batu/bacan-0-k.webp","assets/batu/bacan-0-senter.webp","assets/batu/bacan-0.webp","assets/batu/bacan-1-k.webp","assets/batu/bacan-1-senter.webp","assets/batu/bacan-1.webp","assets/batu/bacan-2-k.webp","assets/batu/bacan-2-senter.webp","assets/batu/bacan-2.webp","assets/batu/bacan-3-k.webp","assets/batu/bacan-3-senter.webp","assets/batu/bacan-3.webp","assets/batu/bacan-4-k.webp","assets/batu/bacan-4-senter.webp","assets/batu/bacan-4.webp","assets/batu/raflesia-0-k.webp","assets/batu/raflesia-0-senter.webp","assets/batu/raflesia-0.webp","assets/batu/raflesia-1-k.webp","assets/batu/raflesia-1-senter.webp","assets/batu/raflesia-1.webp","assets/batu/raflesia-2-k.webp","assets/batu/raflesia-2-senter.webp","assets/batu/raflesia-2.webp","assets/batu/raflesia-3-k.webp","assets/batu/raflesia-3-senter.webp","assets/batu/raflesia-3.webp","assets/batu/raflesia-4-k.webp","assets/batu/raflesia-4-senter.webp","assets/batu/raflesia-4.webp","assets/batu/spiritus-0-k.webp","assets/batu/spiritus-0-senter.webp","assets/batu/spiritus-0.webp","assets/batu/spiritus-1-k.webp","assets/batu/spiritus-1-senter.webp","assets/batu/spiritus-1.webp","assets/batu/spiritus-2-k.webp","assets/batu/spiritus-2-senter.webp","assets/batu/spiritus-2.webp","assets/batu/spiritus-3-k.webp","assets/batu/spiritus-3-senter.webp","assets/batu/spiritus-3.webp","assets/batu/spiritus-4-k.webp","assets/batu/spiritus-4-senter.webp","assets/batu/spiritus-4.webp","assets/batu/wonogiri-0-k.webp","assets/batu/wonogiri-0-senter.webp","assets/batu/wonogiri-0.webp","assets/batu/wonogiri-1-k.webp","assets/batu/wonogiri-1-senter.webp","assets/batu/wonogiri-1.webp","assets/batu/wonogiri-2-k.webp","assets/batu/wonogiri-2-senter.webp","assets/batu/wonogiri-2.webp","assets/batu/wonogiri-3-k.webp","assets/batu/wonogiri-3-senter.webp","assets/batu/wonogiri-3.webp","assets/batu/wonogiri-4-k.webp","assets/batu/wonogiri-4-senter.webp","assets/batu/wonogiri-4.webp","assets/catalog.js?v=d391e978","assets/diagrams.css?v=c16e37d0","assets/favicon.svg?v=5f2ca208","assets/fonts/atkinson-hyperlegible-mono-latin-wght-normal.woff2","assets/fonts/gantari-latin-wght-normal.woff2","assets/fonts/hanken-grotesk-latin-wght-italic.woff2","assets/fonts/hanken-grotesk-latin-wght-normal.woff2","assets/jual.css?v=acaf511b","assets/jual.js?v=54ca3b02","assets/lab.js?v=2810d4ee","assets/latihan.js?v=4a1703b0","assets/level.js?v=dc5a2625","assets/naik.js?v=39bd1712","assets/page.js?v=ea44948a","assets/periksa.js?v=9b63fcb9","assets/pindah.js?v=aa684b85","assets/praktik.js?v=a565bd53","assets/progress-core.js?v=7d00fd6b","assets/quiz-core.js?v=24987825","assets/quiz.js?v=d0783157","assets/sql/pekerja.js?v=3a3c329d","assets/sql/sql-wasm.js","assets/sql/sql-wasm.wasm","assets/store.js?v=0d415590","assets/ui.js?v=cc7907c7","da-01-apa-itu-data-analyst.html","da-02-excel-fondasi.html","da-03-excel-rumus-inti.html","excel.html","hr-01-peta-dunia-hr.html","hr-02-rekrutmen-dan-seleksi.html","hr-03-onboarding-dan-pengembangan.html","hr.html","index.html","kunci-jawaban.html","latihan/eksperimen-pelatihan.csv","latihan/kantor.db?v=f9c4bb62","latihan/latihan-people-analytics.xlsx","latihan/pelamar-per-bulan.zip","latihan/python-1-beginner.ipynb","lembar-kerja.html","praktik-excel-1.html","praktik-hr-1.html","praktik-python-1.html","praktik-sql-1.html","progres.html","py-01-dasar-python.html","py-02-pandas.html","py-05-logika-fungsi-error.html","python.html","sq-01-mengambil-data.html","sq-02-meringkas-data.html","sq-05-teks-tanggal-kosong.html","sql.html","ujian.html","unduhan.html"]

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
  await Promise.all(keys.filter(key => key.startsWith('coba-bdh-') && key !== nameCache).map(key => caches.delete(key)))
  await self.clients.claim()
})()))

// Kunjungan baru dan muat ulang memeriksa jaringan dulu. Pindah halaman di dalam situs langsung dari simpanan,
// supaya tidak ada jeda. Kalau ternyata ada versi baru, simpanan lama tidak dipakai sampai penggantinya siap.
let basi = false
async function serve(request, html, dalam) {
  const cache = await caches.open(nameCache).catch(() => null)
  const cari = opsi => cache?.match(request, opsi).catch(() => undefined)
  const hit = await cari(html ? { ignoreSearch: true } : undefined)
  if (hit && (!html || (dalam && !basi))) return hit
  try {
    const response = await fetch(request, { cache: 'no-cache' })
    if (html && hit && response.ok) {
      const [baru, simpanan] = await Promise.all([response.clone().text(), hit.clone().text()])
      if (baru !== simpanan) { basi = true; self.registration.update().catch(() => {}) }
    }
    if (response.ok && cache && !basi) await cache.put(request, response.clone()).catch(() => {})
    return response
  } catch {
    // Tanpa jaringan: abaikan bagian setelah tanda tanya (?level=..., ?v=...), berkasnya tetap sama.
    return hit || await cari({ ignoreSearch: true }) || (html && await cache?.match('index.html')) || Response.error()
  }
}

self.addEventListener('fetch', event => {
  const req = event.request
  const url = new URL(req.url)
  if (req.method !== 'GET' || url.origin !== self.location.origin) return
  const html = req.mode === 'navigate' || url.pathname.endsWith('.html') || req.headers.get('accept')?.includes('text/html')
  const dalam = req.referrer.startsWith(self.registration.scope) && !['reload', 'no-cache', 'no-store'].includes(req.cache)
  event.respondWith(serve(req, html, dalam))
})
