// Senter: arahkan kursor (atau jari) ke batu, cahayanya tembus dari belakang. Seperti orang memeriksa batu akik.
const tenang = matchMedia('(prefers-reduced-motion: reduce)')
const tunggu = ms => new Promise(r => setTimeout(r, ms))

function sorot(batu, x, y, kuat) {
  const k = batu.getBoundingClientRect()
  if (!k.width) return
  batu.style.setProperty('--sx', ((x - k.left) / k.width * 100).toFixed(1) + '%')
  batu.style.setProperty('--sy', ((y - k.top) / k.height * 100).toFixed(1) + '%')
  batu.style.setProperty('--nyala', kuat.toFixed(3))
}

export function pasangSenter() {
  const batu = [...document.querySelectorAll('.batu')].filter(b => b.querySelector('.batu__senter'))
  if (!batu.length) return
  const panggung = document.querySelector('[data-panggung]')
  let bingkai = 0
  let titik = null
  let disentuh = false
  function gambar() {
    bingkai = 0
    if (!titik) return
    const [x, y] = titik
    for (const b of batu) {
      const k = b.getBoundingClientRect()
      if (k.bottom < -200 || k.top > innerHeight + 200) continue
      const dx = Math.max(k.left - x, 0, x - k.right)
      const dy = Math.max(k.top - y, 0, y - k.bottom)
      const jarak = Math.hypot(dx, dy) / k.width
      sorot(b, x, y, Math.max(0, 1 - jarak * 1.6))
    }
    if (panggung) {
      const k = panggung.getBoundingClientRect()
      const ada = y < k.bottom
      panggung.style.setProperty('--px', x - k.left + 'px')
      panggung.style.setProperty('--py', y - k.top + 'px')
      panggung.style.setProperty('--ada', ada ? 1 : 0)
    }
  }
  const catat = e => { disentuh = true; titik = [e.clientX, e.clientY]; bingkai ||= requestAnimationFrame(gambar) }
  addEventListener('pointermove', catat, { passive: true })
  addEventListener('pointerdown', catat, { passive: true })
  const padam = () => { titik = null; for (const b of batu) b.style.setProperty('--nyala', 0); panggung?.style.setProperty('--ada', 0) }
  document.documentElement.addEventListener('pointerleave', padam)
  // Di layar sentuh, cahaya padam saat jari diangkat atau halaman digulir. Menekan lama tidak memunculkan menu gambar.
  let sentuh = false
  addEventListener('pointerdown', e => { sentuh = e.pointerType !== 'mouse' }, { passive: true })
  for (const n of ['pointerup', 'pointercancel']) addEventListener(n, e => { if (e.pointerType !== 'mouse') { cancelAnimationFrame(bingkai); bingkai = 0; padam() } }, { passive: true })
  addEventListener('contextmenu', e => { if (sentuh && e.target.closest?.('.batu')) e.preventDefault() })

  // Sapuan pembuka di beranda: cahaya lewat dari batu pertama ke batu terakhir, judul ikut tersapu.
  if (!panggung) return
  const judul = panggung.querySelector('.sapu')
  if (tenang.matches || document.documentElement.classList.contains('pernah')) { judul.style.backgroundPosition = '0 0'; return }
  judul.animate([{ backgroundPosition: '100% 0' }, { backgroundPosition: '0 0' }], { duration: 2600, delay: 350, easing: 'cubic-bezier(.45,0,.25,1)', fill: 'both' })
  const deret = batu.filter(b => panggung.contains(b))
  ;(async () => {
    await tunggu(500)
    const mulai = performance.now()
    const lama = 2300
    ;(function langkah(t) {
      if (disentuh) return
      const p = Math.min(1, (t - mulai) / lama)
      const e = p < 0.5 ? 2 * p * p : 1 - (2 - 2 * p) ** 2 / 2
      const a = deret[0].getBoundingClientRect()
      const z = deret.at(-1).getBoundingClientRect()
      const x = a.left - a.width * 0.6 + e * (z.right + z.width * 0.6 - (a.left - a.width * 0.6))
      for (const b of deret) {
        const k = b.getBoundingClientRect()
        const jarak = Math.abs(x - (k.left + k.width / 2)) / k.width
        sorot(b, x, k.top + k.height * 0.52, Math.max(0, 1 - jarak * 0.95))
      }
      if (p < 1) requestAnimationFrame(langkah)
    })(mulai)
  })()
}

// Kurva menggambar dirinya sendiri saat kotaknya masuk layar.
export function pasangKurva() {
  const kotak = document.querySelectorAll('.kotak')
  if (!kotak.length) return
  if (!('IntersectionObserver' in window)) { kotak.forEach(k => k.classList.add('tampak')); return }
  const io = new IntersectionObserver(isi => {
    for (const { target, isIntersecting } of isi) if (isIntersecting) { target.closest('.kotak').classList.add('tampak'); io.unobserve(target) }
  }, { threshold: 0.3 })
  kotak.forEach(k => io.observe(k.querySelector('.kurva')))
}
