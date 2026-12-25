// Dialog naik level: batu lama disapu jadi batu baru, dengan percikan gerinda di garis sapuannya.
import { JALUR, TAHAP } from './catalog.js'

const tenang = matchMedia('(prefers-reduced-motion: reduce)').matches
function el(tag, kelas = '', teks = '') {
  const x = document.createElement(tag)
  if (kelas) x.className = kelas
  if (teks) x.textContent = teks
  return x
}

// dari = tahap batu sebelum naik; lulus = level yang baru saja lulus, atau null kalau baru semua modulnya yang dikuasai.
export function naikLevel(j, dari, lulus, setelah) {
  const v = JALUR[j.jalur]
  const d = el('dialog', 'naik')
  d.dataset.jalur = j.jalur
  d.setAttribute('aria-labelledby', 'naik-judul')
  const isi = el('div', 'naik__isi')
  const bingkai = el('div', 'naik__batu')
  for (const [kelas, t] of [['lama', dari], ['baru', j.tahap]]) {
    const i = el('img', kelas)
    i.src = 'assets/batu/' + v.batu + '-' + t + '.webp'
    i.alt = ''
    bingkai.append(i)
  }
  const kanvas = el('canvas')
  bingkai.append(kanvas)
  const kanan = el('div')
  const judul = el('h2', '', j.tamat ? v.nama_batu + ' jadi cincin' : lulus ? 'Naik ke ' + j.namaLevel : v.nama_batu + ' ' + TAHAP[j.tahap][0].toLowerCase())
  judul.id = 'naik-judul'
  const asal = lulus ?? j.kini
  kanan.append(judul, el('p', '', (lulus ? 'Level ' + lulus.nama + ' ' + v.nama + ' lulus. ' : 'Semua modul ' + asal.nama + ' ' + v.nama + ' kamu kuasai, tinggal ujiannya. ') + v.nama_batu + ' sekarang ' + TAHAP[j.tahap][0].toLowerCase() + '. ' + TAHAP[j.tahap][1]))
  const ul = el('ul')
  for (const b of asal.modul.map(m => m.bisa[0])) ul.append(el('li', '', b))
  kanan.append(el('p', '', 'Yang baru saja kamu kuasai:'), ul)
  const aksi = el('div', 'baris-aksi')
  if (j.berikut) {
    if (j.berikut.dikunci) kanan.append(el('p', '', j.berikut.teks + ' Progres di sini bisa kamu bawa ke sana.'))
    const a = el('a', 'btn btn--primary', j.berikut.dikunci || !lulus ? j.berikut.tombol : 'Mulai ' + j.namaLevel)
    a.href = j.berikut.url
    aksi.append(a)
  }
  const tutup = el('button', 'btn btn--ghost', setelah ? 'Lihat keempat cincinmu' : 'Tutup')
  tutup.type = 'button'
  const pamit = () => {
    if (tenang || d.classList.contains('is-tutup')) return d.close()
    d.classList.add('is-tutup')
    setTimeout(() => d.close(), 170)
  }
  tutup.onclick = pamit
  d.addEventListener('cancel', e => { e.preventDefault(); pamit() })
  aksi.append(tutup)
  kanan.append(aksi)
  isi.append(bingkai, kanan)
  d.append(isi)
  document.body.append(d)
  d.addEventListener('close', () => { d.remove(); setelah?.() })
  d.showModal()
  if (!tenang) percik(kanvas)
}

// Percikan mengikuti garis sapuan (kiri ke kanan, 1,9 detik setelah jeda 0,5 detik).
function percik(kanvas) {
  const r = Math.min(devicePixelRatio || 1, 2)
  const s = kanvas.clientWidth
  kanvas.width = kanvas.height = s * r
  const c = kanvas.getContext('2d')
  c.scale(r, r)
  c.globalCompositeOperation = 'lighter'
  const P = []
  const mulai = performance.now() + 500
  let lalu = mulai
  const lembut = p => p < 0.5 ? 4 * p ** 3 : 1 - (2 - 2 * p) ** 3 / 2
  requestAnimationFrame(function jalan(t) {
    if (!kanvas.isConnected) return
    const p = Math.min(1, Math.max(0, (t - mulai) / 1900))
    const dt = Math.min(0.05, Math.max(0, (t - lalu) / 1000))
    lalu = t
    const x = lembut(p) * s
    if (p > 0 && p < 1) for (let i = 0; i < 7; i++) {
      const a = -0.35 - Math.random() * 1.1
      const v = 120 + Math.random() * 320
      P.push({ x, y: s * (0.25 + Math.random() * 0.5), vx: Math.cos(a) * v, vy: Math.sin(a) * v, u: 0, m: 0.35 + Math.random() * 0.6 })
    }
    c.clearRect(0, 0, s, s)
    if (p > 0 && p < 1) {
      const g = c.createLinearGradient(x - 26, 0, x + 26, 0)
      g.addColorStop(0, 'rgba(255,236,200,0)'); g.addColorStop(0.5, 'rgba(255,240,214,.55)'); g.addColorStop(1, 'rgba(255,236,200,0)')
      c.fillStyle = g
      c.fillRect(x - 26, s * 0.08, 52, s * 0.84)
    }
    for (const q of P) {
      q.u += dt; q.vy += 620 * dt
      const ex = q.x + q.vx * 0.022, ey = q.y + q.vy * 0.022
      q.x += q.vx * dt; q.y += q.vy * dt
      const sisa = 1 - q.u / q.m
      if (sisa <= 0) continue
      c.strokeStyle = 'rgba(255,' + Math.round(150 + 90 * sisa) + ',' + Math.round(60 + 120 * sisa) + ',' + sisa + ')'
      c.lineWidth = 1.6
      c.beginPath(); c.moveTo(q.x, q.y); c.lineTo(ex, ey); c.stroke()
    }
    for (let i = P.length; i--;) if (P[i].u >= P[i].m) P.splice(i, 1)
    if (t < mulai + 3200) requestAnimationFrame(jalan)
  })
}
