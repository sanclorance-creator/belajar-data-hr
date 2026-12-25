// Senter: arahkan kursor (atau jari) ke batu, cahayanya tembus dari belakang. Seperti orang memeriksa batu akik.
// Yang bergerak hanya posisi dan keterangan lapisan yang sudah jadi (transform dan opacity), jadi halaman tidak dilukis ulang.
const tenang = matchMedia('(prefers-reduced-motion: reduce)')
const batas = (n, a, b) => Math.min(b, Math.max(a, n))

export function pasangSenter() {
  const panggung = document.querySelector('[data-panggung]')
  const cahaya = panggung?.querySelector('.panggung__cahaya')
  // x, y = pusat cahaya dihitung dari tengah batu, dalam satuan lebar batu. n = terangnya, 0 sampai 1.
  const batu = [...document.querySelectorAll('.batu')].filter(b => b.querySelector('.batu__jendela'))
    .map(el => ({ el, jendela: el.querySelector('.batu__jendela'), gambar: el.querySelector('.batu__senter'), kini: { x: 0, y: 0, n: 0 }, tuju: { x: 0, y: 0, n: 0 } }))
  if (!batu.length) return
  const lampu = { kini: { x: 0, y: 0, n: 0 }, tuju: { x: 0, y: 0, n: 0 } }
  let titik = null
  let bingkai = 0
  let lalu = 0

  // Kejar tujuannya sedikit demi sedikit. Hasilnya sama di layar 60 Hz maupun 144 Hz.
  function kejar(s, dt, laju) {
    const p = 1 - Math.exp(-dt * laju)
    let sisa = 0
    if (s.kini.n < 0.02 && s.tuju.n > 0) { s.kini.x = s.tuju.x; s.kini.y = s.tuju.y }
    for (const k of ['x', 'y', 'n']) {
      const beda = s.tuju[k] - s.kini[k]
      s.kini[k] += beda * p
      sisa = Math.max(sisa, Math.abs(beda))
    }
    return sisa
  }
  function bidik(b, k, x, y, n) {
    b.tuju.x = batas((x - k.left) / k.width - 0.5, -1.2, 1.2)
    b.tuju.y = batas((y - k.top) / k.height - 0.5, -1.2, 1.2)
    b.tuju.n = n
  }
  function arahkan() {
    if (!titik) return
    const [x, y] = titik
    for (const b of batu) {
      const k = b.el.getBoundingClientRect()
      if (!k.width || k.bottom < -200 || k.top > innerHeight + 200) { b.tuju.n = 0; continue }
      const jarak = Math.hypot(Math.max(k.left - x, 0, x - k.right), Math.max(k.top - y, 0, y - k.bottom)) / k.width
      const n = Math.max(0, 1 - jarak * 1.6)
      if (n) bidik(b, k, x, y, n)
      else b.tuju.n = 0
    }
    if (cahaya) {
      const k = panggung.getBoundingClientRect()
      lampu.tuju.x = x - k.left
      lampu.tuju.y = y - k.top
      lampu.tuju.n = y < k.bottom ? 1 : 0
    }
  }
  function gambar(t) {
    const dt = batas((t - lalu) / 1000, 0.001, 0.05)
    lalu = t
    arahkan()
    let sisa = 0
    for (const b of batu) {
      if (!b.kini.n && !b.tuju.n) continue
      const s = kejar(b, dt, 16)
      if (!b.tuju.n && b.kini.n < 0.004) b.kini.n = 0
      else sisa = Math.max(sisa, s)
      // Jendelanya bergeser ke arah kursor, gambarnya digeser balik sebesar itu juga: batunya diam, cahayanya yang jalan.
      const { x, y, n } = b.kini
      b.jendela.style.transform = 'translate3d(' + (x * 100 / 1.4).toFixed(2) + '%,' + (y * 100 / 1.4).toFixed(2) + '%,0)'
      b.gambar.style.transform = 'translate3d(' + (-x * 100).toFixed(2) + '%,' + (-y * 100).toFixed(2) + '%,0)'
      b.jendela.style.opacity = n.toFixed(3)
    }
    if (cahaya) {
      const s = kejar(lampu, dt, 9)
      sisa = Math.max(sisa, Math.min(1, s / 200))
      cahaya.style.transform = 'translate3d(' + lampu.kini.x.toFixed(1) + 'px,' + lampu.kini.y.toFixed(1) + 'px,0)'
      cahaya.style.opacity = lampu.kini.n.toFixed(3)
    }
    bingkai = sisa > 0.003 ? requestAnimationFrame(gambar) : 0
  }
  const jalan = () => { if (!bingkai) { lalu = performance.now(); bingkai = requestAnimationFrame(gambar) } }
  let sapuan = null
  const catat = e => { sapuan?.(); titik = [e.clientX, e.clientY]; jalan() }
  addEventListener('pointermove', catat, { passive: true })
  addEventListener('pointerdown', catat, { passive: true })
  const padam = () => { titik = null; lampu.tuju.n = 0; for (const b of batu) b.tuju.n = 0; jalan() }
  document.documentElement.addEventListener('pointerleave', padam)
  // Di layar sentuh, cahaya padam saat jari diangkat atau halaman digulir. Menekan lama tidak memunculkan menu gambar.
  let sentuh = false
  addEventListener('pointerdown', e => { sentuh = e.pointerType !== 'mouse' }, { passive: true })
  for (const n of ['pointerup', 'pointercancel']) addEventListener(n, e => { if (e.pointerType !== 'mouse') padam() }, { passive: true })
  addEventListener('contextmenu', e => { if (sentuh && e.target.closest?.('.batu')) e.preventDefault() })

  // Saat halaman ditinggalkan, senternya langsung dimatikan. Kalau tidak, cahayanya masih menyala waktu halaman dibuka lagi lewat tombol kembali.
  addEventListener('pagehide', () => {
    sapuan?.()
    cancelAnimationFrame(bingkai)
    bingkai = 0
    titik = null
    for (const s of [lampu, ...batu]) s.kini.n = s.tuju.n = 0
    for (const b of batu) b.jendela.style.opacity = 0
    if (cahaya) cahaya.style.opacity = 0
  })

  if (panggung && !tenang.matches) window.bdhPertama?.then(pertama => { if (pertama && !titik) sapu() })
  // Sapuan pembuka di beranda, hanya saat baru datang: cahaya lewat dari batu pertama ke batu terakhir.
  function sapu() {
    const deret = batu.filter(b => panggung.contains(b.el))
    const kotak = deret.map(b => b.el.getBoundingClientRect())
    if (!kotak[0]?.width) return
    const awal = kotak[0].left - kotak[0].width * 0.6
    const akhir = kotak.at(-1).right + kotak[0].width * 0.6
    const mulai = performance.now() + 450
    let hidup = true
    sapuan = () => { hidup = false; sapuan = null }
    requestAnimationFrame(function langkah(t) {
      if (!hidup) return
      const p = batas((t - mulai) / 2200, 0, 1)
      const x = awal + (p < 0.5 ? 2 * p * p : 1 - (2 - 2 * p) ** 2 / 2) * (akhir - awal)
      deret.forEach((b, i) => { const k = kotak[i]; bidik(b, k, x, k.top + k.height * 0.52, p < 1 ? Math.max(0, 1 - Math.abs(x - k.left - k.width / 2) / k.width * 0.95) : 0) })
      jalan()
      if (p < 1) requestAnimationFrame(langkah)
      else sapuan = null
    })
  }
}

// Gambar batu yang belum sampai muncul perlahan begitu selesai diunduh. Yang sudah ada di simpanan browser langsung tampil.
export function pasangMenyusul() {
  for (const g of document.querySelectorAll('.batu__siang, .isi-petak__kepala img')) {
    if (g.complete) continue
    g.classList.add('is-menyusul')
    const tampil = () => g.classList.remove('is-menyusul')
    g.addEventListener('load', () => g.decode().then(tampil, tampil), { once: true })
    g.addEventListener('error', tampil, { once: true })
  }
}

// Kurva menggambar dirinya sendiri saat batunya pertama kali dibuka, setelah perpindahan halamannya selesai.
export function pasangKurva() {
  const kotak = document.querySelectorAll('.kotak')
  if (!kotak.length) return
  // Satu kali saja untuk tiap batu. Setelah itu, atau saat kembali lewat tombol browser, kurvanya langsung utuh.
  const giliran = window.bdhSekali?.('kurva-' + kotak[0].dataset.jalur)
  if (!giliran) { kotak.forEach(k => k.classList.add('tampak')); return }
  const buka = k => (window.bdhSampai || Promise.resolve()).then(() => { k.classList.add('tampak'); giliran.tandai() })
  if (!('IntersectionObserver' in window)) { kotak.forEach(buka); return }
  const io = new IntersectionObserver(isi => {
    for (const { target, isIntersecting } of isi) if (isIntersecting) { io.unobserve(target); buka(target.closest('.kotak')) }
  }, { threshold: 0.3 })
  kotak.forEach(k => io.observe(k.querySelector('.kurva')))
}
