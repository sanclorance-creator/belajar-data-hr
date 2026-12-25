// Animasi saat batu keempat jadi cincin, dan sekali lagi saat kesepuluhnya jadi: cincin datang dari segala penjuru, berputar makin rapat, meledak jadi cahaya, lalu berjajar.
import { JALUR } from './catalog.js'

let URUT = [], N = 4 // petak yang cincinnya tampil: empat yang pertama jadi, atau semuanya
const WARNA = { da: [25, 201, 139], sq: [74, 130, 255], py: [255, 156, 26], pb: [232, 190, 40], st: [160, 104, 255], ed: [40, 200, 224], hr: [255, 82, 56], mk: [255, 84, 150], sl: [168, 214, 40], ku: [168, 192, 232] }
const DIAM = 2 // dari 13 bingkai ayunan (kisi 4 x 4, tiap 5 derajat), nomor yang posisinya sama dengan gambar diam
const rgba = (w, a) => 'rgba(' + w[0] + ',' + w[1] + ',' + w[2] + ',' + a + ')'
const jepit = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x))
const mulus = x => x * x * (3 - 2 * x)
const pantul = x => 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2
const muat = src => new Promise((ok, gagal) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => gagal(new Error(src)); i.src = src })
function el(tag, kelas = '', teks = '') {
  const x = document.createElement(tag)
  if (kelas) x.className = kelas
  if (teks) x.textContent = teks
  return x
}

let aktif = false
export async function tamat(h) {
  if (aktif || h.cincin < 4) return
  aktif = true
  const semua = h.cincin === Object.keys(JALUR).length
  URUT = Object.values(h.jalur).filter(j => j.tamat).slice(0, semua ? 10 : 4).map(j => j.jalur)
  N = URUT.length
  const tenang = matchMedia('(prefers-reduced-motion: reduce)').matches
  const d = el('dialog', semua ? 'tamat tamat--semua' : 'tamat')
  d.setAttribute('aria-labelledby', 'tamat-judul')
  const kanvas = el('canvas')
  kanvas.setAttribute('aria-hidden', 'true')
  const tutup = el('button', 'btn btn--ghost btn--sm tamat__tutup', 'Tutup')
  tutup.type = 'button'
  const teks = el('div', 'tamat__teks')
  const judul = el('h2', '', semua ? 'Sepuluh batu, lengkap.' : 'Empat batu, empat cincin.')
  judul.id = 'tamat-judul'
  const jam = Math.round(h.menit / 60)
  const ket = el('p', '', (semua ? 'Semua petak' : URUT.map(j => JALUR[j].nama).join(', ').replace(/, ([^,]*)$/, ', dan $1')) + ' sudah di tanganmu. ' + h.kuasai + ' modul, sekitar ' + jam + ' jam belajar, selesai ' + new Date().toLocaleDateString('id-ID', { day: 'numeric', month: 'long', year: 'numeric' }) + '.')
  const aksi = el('div', 'baris-aksi')
  const ulang = el('button', 'btn btn--ghost', 'Putar lagi')
  ulang.type = 'button'
  const simpan = el('button', 'btn btn--primary', 'Simpan gambar')
  simpan.type = 'button'
  simpan.onclick = () => kanvas.toBlob(b => { const a = el('a'); a.href = URL.createObjectURL(b); a.download = semua ? 'sepuluh-batu.png' : 'empat-batu.png'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000) })
  aksi.append(simpan, ulang)
  teks.append(judul, ket, aksi)
  d.append(kanvas, tutup, teks)
  document.body.append(d)
  d.showModal()
  let hidup = true
  tutup.onclick = () => d.close()
  d.addEventListener('close', () => { hidup = false; aktif = false; d.remove() })

  const muatSemua = (awal, akhir) => Promise.all(URUT.map(async j => [j, await muat('assets/batu/' + awal + JALUR[j].batu + akhir)])).then(Object.fromEntries)
  // Tanpa jaringan, lembar ayunan mungkin tidak ada. Gambar diam selalu tersimpan.
  const [diam, ayun] = await Promise.all([muatSemua('', '-4.webp'), muatSemua('ayun-', '.webp').catch(() => null)])
  if (!hidup) return
  const c = kanvas.getContext('2d')
  let L, T, r
  function ukur() {
    r = Math.min(devicePixelRatio || 1, 1.5)
    L = d.clientWidth; T = d.clientHeight
    kanvas.width = L * r; kanvas.height = T * r
  }
  ukur()
  addEventListener('resize', ukur)
  d.addEventListener('close', () => removeEventListener('resize', ukur))

  // n: bingkai ayunan 0 sampai 12, boleh pecahan. guling: putaran di bidang layar.
  function cincin(j, x, y, s, n, guling, alfa = 1, tetap = ayun ? 0 : 1) {
    c.save()
    c.translate(x, y)
    c.rotate(guling)
    if (tetap < 1) {
      const g = ayun[j], sel = g.width / 4, k = jepit(n, 0, 12), i = Math.min(11, Math.floor(k))
      const satu = (m, a) => { c.globalAlpha = a; c.drawImage(g, (m % 4) * sel, Math.floor(m / 4) * sel, sel, sel, -s / 2, -s / 2, s, s) }
      satu(i, alfa)
      if (k - i > 0.02) satu(i + 1, alfa * (k - i))
    }
    if (tetap > 0) { c.globalAlpha = alfa * tetap; c.drawImage(diam[j], -s / 2, -s / 2, s, s) }
    c.restore()
  }
  function cahaya(x, y, rad, w, a) {
    if (a <= 0 || rad <= 0) return
    const g = c.createRadialGradient(x, y, 0, x, y, rad)
    g.addColorStop(0, rgba(w, a)); g.addColorStop(0.35, rgba(w, a * 0.38)); g.addColorStop(1, rgba(w, 0))
    c.fillStyle = g
    c.fillRect(x - rad, y - rad, rad * 2, rad * 2)
  }

  const DATANG = 1.9, PUTAR = 5.0, LEDAK = 5.15, JAJAR = 6.9
  let jejak, serpih, mulai
  function posisi(i, t) {
    const pusatX = L / 2, pusatY = T * 0.44
    const besar = Math.min(L, T) * 0.31
    const sudut = -Math.PI * 0.75 + i * 2 * Math.PI / N
    const a = sudut + (t < DATANG ? 0.35 * t : 0.35 * DATANG + 0.35 * (t - DATANG) + 1.55 * Math.max(0, t - DATANG) ** 2)
    const masuk = mulus(jepit(t / DATANG))
    const rapat = mulus(jepit((t - 2.6) / (PUTAR - 2.6)))
    const rad = besar * (1 + 2.6 * (1 - masuk)) * (1 - 0.93 * rapat)
    return { x: pusatX + Math.cos(a) * rad * 1.18, y: pusatY + Math.sin(a) * rad, s: Math.min(L, T) * (0.27 - 0.1 * rapat) * (N > 4 ? 0.68 : 1) }
  }
  function awal() {
    jejak = Object.fromEntries(URUT.map(j => [j, []]))
    serpih = null
    mulai = performance.now()
    d.classList.remove('is-selesai')
  }
  function debu(t) {
    for (let i = 0; i < 46; i++) {
      const w = WARNA[URUT[i % N]]
      const x = ((Math.sin(i * 91.7) * 0.5 + 0.5) * L + t * (5 + i % 7)) % L
      const y = ((Math.cos(i * 57.3) * 0.5 + 0.5) * T - t * (7 + i % 5) + T * 9) % T
      c.fillStyle = rgba(w, 0.24 + 0.24 * Math.sin(t * 1.4 + i))
      c.fillRect(x, y, 2, 2)
    }
  }
  function gambarJajar(t) {
    const sempit = L < 700, n = N > 4 ? (sempit ? 3 : 5) : sempit ? 2 : 4, baris = Math.ceil(N / n) // kolom dan baris saat berjajar
    const s = Math.min(L / (n + (sempit ? 0.1 : 0.3)), T * (N > 4 ? (sempit ? 0.165 : 0.31) : sempit ? 0.29 : 0.5))
    const y0 = N > 4 ? T * (sempit ? 0.15 : 0.2) : T * (sempit ? 0.2 : 0.36)
    URUT.forEach((j, i) => {
      const tunda = i * (N > 4 ? 0.06 : 0.11), b = Math.floor(i / n), isi = b < baris - 1 ? n : N - b * n // banyak cincin di baris ini
      const k = pantul(jepit((t - LEDAK - 0.25 - tunda) / 1.15))
      const x1 = L / 2 + (i % n - (isi - 1) / 2) * s * (sempit ? 1 : 1.03)
      const y1 = y0 + b * s * 0.95
      const x = L / 2 + (x1 - L / 2) * k, y = T * 0.44 + (y1 - T * 0.44) * k + Math.sin(t * 1.1 + i) * 5
      c.globalCompositeOperation = 'lighter'
      cahaya(x, y, s * 0.82, WARNA[j], 0.42 * jepit(k) + 0.06 * Math.sin(t * 1.7 + i * 1.3))
      c.globalCompositeOperation = 'source-over'
      const u = t - LEDAK - 0.1 - tunda
      cincin(j, x, y, s * jepit(k, 0, 1.15), DIAM + 9 * (1 - mulus(jepit(u / 1.55))), -6.283 * (1 - jepit(u / 1.5)) ** 3, 1, ayun ? jepit((u - 1.5) / 0.3) : 1)
    })
  }
  function lukis(t) {
    c.setTransform(r, 0, 0, r, 0, 0)
    c.globalCompositeOperation = 'source-over'
    c.fillStyle = '#030404'
    c.fillRect(0, 0, L, T)
    c.globalCompositeOperation = 'lighter'
    debu(t)
    if (t < LEDAK) {
      const rapat = mulus(jepit((t - 2.6) / (PUTAR - 2.6)))
      cahaya(L / 2, T * 0.44, Math.min(L, T) * (0.15 + 0.75 * rapat), [255, 224, 180], 0.72 * rapat ** 2)
      URUT.forEach((j, i) => {
        const p = posisi(i, t)
        const J = jejak[j]
        J.push([p.x, p.y])
        if (J.length > 34) J.shift()
        for (let k = 1; k < J.length; k++) {
          const u = k / J.length
          c.strokeStyle = rgba(WARNA[j], u * u * 0.6)
          c.lineWidth = u * p.s * 0.2
          c.lineCap = 'round'
          c.beginPath(); c.moveTo(...J[k - 1]); c.lineTo(...J[k]); c.stroke()
        }
        cahaya(p.x, p.y, p.s * 0.95, WARNA[j], 0.5)
      })
      c.globalCompositeOperation = 'source-over'
      const pudar = 1 - jepit((t - 4.7) / 0.4)
      URUT.forEach((j, i) => {
        const p = posisi(i, t)
        const guling = (1 - mulus(jepit(t / DATANG))) * (i % 2 ? 1.5 : -1.5) + 0.55 * Math.max(0, t - 2.3) ** 2
        cincin(j, p.x, p.y, p.s, 6 + 5.8 * Math.sin(t * 2.6 + i * 1.57), guling, jepit(t / 0.6) * pudar)
      })
    } else {
      serpih ??= Array.from({ length: L < 700 ? 130 : 260 }, (_, i) => { const a = Math.random() * 6.283, v = 180 + Math.random() ** 2 * 1250; return { a, v, w: WARNA[URUT[i % N]], b: 2 + Math.random() * 5, p: Math.random() * 6, m: 1.2 + Math.random() * 1.9 } })
      const u = t - LEDAK
      URUT.forEach((j, i) => {
        const p = jepit((u - i * 0.36 / N) / 1.5)
        if (p <= 0 || p >= 1) return
        c.strokeStyle = rgba(WARNA[j], (1 - p) ** 1.6 * 0.95)
        c.lineWidth = 3 + 26 * (1 - p) ** 2
        c.beginPath(); c.arc(L / 2, T * 0.44, Math.hypot(L, T) * 0.62 * (1 - (1 - p) ** 2.4), 0, 6.283); c.stroke()
      })
      for (const q of serpih) {
        if (u > q.m) continue
        const jauh = q.v * (1 - Math.exp(-2.1 * u)) / 2.1
        const x = L / 2 + Math.cos(q.a) * jauh, y = T * 0.44 + Math.sin(q.a) * jauh + 90 * u * u
        const a = (1 - u / q.m) ** 1.4
        c.save(); c.translate(x, y); c.rotate(q.p + u * 5)
        c.fillStyle = rgba(q.w, a)
        c.beginPath(); c.moveTo(-q.b, 0); c.lineTo(0, -q.b * 0.62); c.lineTo(q.b * 1.1, 0); c.lineTo(0, q.b * 0.75); c.fill()
        c.restore()
      }
      gambarJajar(t)
      const kilat = 1 - jepit(u / 0.55)
      // Ledakannya hangat dan hanya di tengah. Tidak ada kilatan putih satu layar.
      if (kilat > 0) { c.globalCompositeOperation = 'lighter'; cahaya(L / 2, T * 0.44, Math.hypot(L, T) * (0.62 - 0.2 * kilat), [255, 214, 158], 0.62 * kilat ** 1.4) }
    }
    if (t > JAJAR) d.classList.add('is-selesai')
  }
  awal()
  if (tenang) mulai -= (JAJAR + 2) * 1000
  ulang.onclick = awal
  // window.__tamatWaktu dipakai pengujian untuk melompat ke detik tertentu.
  ;(function jalan() {
    if (!hidup) return
    lukis(window.__tamatWaktu ?? (performance.now() - mulai) / 1000)
    if (tenang && window.__tamatWaktu == null) return
    requestAnimationFrame(jalan)
  })()
}
