// Ujian praktik: memeriksa isian angka, teks, dan pilihan, menerima hasil cek dari lab SQL, lalu menyimpan nilainya.
import { store } from './store.js'
import { AMBANG, SOAL_PRAKTIK } from './catalog.js'
import { yangKurang } from './level.js'
import { nilai } from './periksa.js'

const KUNCI = 'bdh:praktik'
const lembar = document.querySelector('[data-praktik]')
const id = lembar.dataset.praktik
const COBA = 3 // setelah sekian kali salah, pembahasan boleh dibuka

function muat() { try { return JSON.parse(localStorage.getItem(KUNCI)) ?? {} } catch { return {} } }
// Tiap soal: s = 'benar' | 'dibantu', n = berapa kali salah, j = isian terakhir
let catatan = muat()[id] ?? {}
// Hanya soal nomor ini yang ditulis, sisanya diambil dari simpanan. Jadi dua tab yang terbuka bersamaan tidak saling menimpa.
function simpan(no) {
  try {
    const semua = muat()
    const baru = { ...semua[id], [no]: catatan[no] } // yang kosong hilang sendiri waktu disimpan
    localStorage.setItem(KUNCI, JSON.stringify({ ...semua, [id]: baru }))
    catatan = baru
  } catch { /* mode privat: catatannya hanya ada di halaman ini */ }
}

const jumlahBenar = () => Object.values(catatan).filter(c => c?.s === 'benar').length

function segarkan() {
  const n = jumlahBenar()
  for (const t of lembar.querySelectorAll('.tugas')) {
    const c = catatan[t.dataset.tugas] ?? {}
    t.classList.toggle('is-benar', c.s === 'benar')
    t.classList.toggle('is-dibantu', c.s === 'dibantu')
    t.querySelector('.tugas__bahas').hidden = !c.s
    t.querySelector('[data-buka="bahas"]').hidden = !!c.s || (c.n ?? 0) < COBA
    t.querySelector('[data-buka="ulang"]').hidden = c.s !== 'dibantu'
    const tautan = lembar.querySelector('.toc__link[href="#tugas-' + t.dataset.tugas + '"]')
    tautan?.classList.toggle('is-benar', c.s === 'benar')
    tautan?.classList.toggle('is-dibantu', c.s === 'dibantu')
  }
  const terbaik = Math.max(n, store.getState().praktik[id] ?? 0)
  const lulus = terbaik >= AMBANG.praktik
  lembar.querySelector('[data-nilai-judul]').textContent = lulus ? 'Lulus praktik, ' + terbaik + ' dari ' + SOAL_PRAKTIK : n ? n + ' dari ' + SOAL_PRAKTIK + ' benar' : 'Belum ada yang benar'
  lembar.querySelector('[data-nilai-ket]').textContent = lulus
    ? yangKurang(store.getState(), id) + (terbaik < SOAL_PRAKTIK ? ' Soal praktik sisanya boleh dikerjakan kapan saja.' : '')
    : 'Benar minimal ' + AMBANG.praktik + ' dari ' + SOAL_PRAKTIK + ' untuk lulus praktik. Tinggal ' + (AMBANG.praktik - n) + ' lagi.'
}

const terakhir = {} // jawaban salah yang sama, diperiksa dua kali, dihitung sekali
function catat(t, benar) {
  const no = t.dataset.tugas
  const c = catatan[no] ??= {}
  if (c.s) return segarkan()
  const isi = [...t.querySelectorAll('[data-i], .lab__ketik')].map(k => k.value).join('\n')
  if (benar) c.s = 'benar'
  else if (terakhir[no] !== isi) c.n = (c.n ?? 0) + 1
  terakhir[no] = isi
  simpan(no)
  segarkan()
  if (benar) store.setPraktikBest(id, jumlahBenar())
}

// Isian yang tersimpan ditulis ke kotaknya. Kotak yang sedang diketik dibiarkan.
function isiKotak() {
  for (const t of lembar.querySelectorAll('.tugas')) {
    const c = catatan[t.dataset.tugas]
    t.querySelectorAll('[data-i]').forEach((k, i) => {
      const isi = c?.j?.[i] ?? ''
      if (k === document.activeElement || (k.value === isi && c?.s !== 'benar')) return
      k.value = isi
      k.classList.remove('is-belum')
      k.classList.toggle('is-benar', c?.s === 'benar')
    })
  }
}

for (const t of lembar.querySelectorAll('.tugas')) {
  const no = t.dataset.tugas
  const form = t.querySelector('.isian')
  if (form) {
    const kunci = JSON.parse(form.querySelector('.isian__kunci').textContent)
    const kotak = [...form.querySelectorAll('[data-i]')]
    const pesan = form.querySelector('.isian__pesan')
    kotak.forEach(k => k.addEventListener('input', () => {
      k.classList.remove('is-benar', 'is-belum')
      ;(catatan[no] ??= {}).j = kotak.map(x => x.value)
      simpan(no)
    }))
    form.addEventListener('submit', e => {
      e.preventDefault()
      const hasil = kotak.map((k, i) => nilai(kunci[i], k.value))
      if (hasil.every(h => h.kosong)) { pesan.textContent = 'Isi dulu jawabannya.'; kotak[0].focus(); return }
      hasil.forEach((h, i) => {
        kotak[i].classList.toggle('is-benar', h.ok)
        kotak[i].classList.toggle('is-belum', !h.ok && !h.kosong)
        kotak[i].setAttribute('aria-invalid', String(!h.ok && !h.kosong))
      })
      const ok = hasil.filter(h => h.ok).length
      const benar = ok === hasil.length
      const saran = hasil.find(h => h.pesan)?.pesan
      pesan.className = 'isian__pesan ' + (benar ? 'is-benar' : 'is-belum')
      pesan.textContent = benar ? 'Benar.' : (hasil.length > 1 ? ok + ' dari ' + hasil.length + ' isian sudah benar. ' : 'Belum. ') + (saran ?? (hasil.some(h => h.kosong) ? 'Masih ada yang kosong.' : ''))
      // Yang belum lengkap diisi tidak dihitung sebagai percobaan yang salah.
      if (benar || !hasil.some(h => h.kosong)) catat(t, benar)
    })
  }
  t.addEventListener('bdh:cek', e => catat(t, e.detail.benar))
  t.addEventListener('click', e => {
    const b = e.target.closest('[data-buka]')
    if (!b) return
    if (b.dataset.buka === 'petunjuk') {
      const p = t.querySelector('.tugas__petunjuk')
      p.hidden = !p.hidden
      b.setAttribute('aria-expanded', String(!p.hidden))
      return
    }
    if (b.dataset.buka === 'bahas') (catatan[no] ??= {}).s = 'dibantu'
    else {
      delete catatan[no]
      form?.reset()
      form?.querySelectorAll('[data-i]').forEach(k => k.classList.remove('is-benar', 'is-belum'))
      delete terakhir[no]
      t.querySelector('.lab__ulang')?.click()
    }
    simpan(no)
    segarkan()
  })
}

document.getElementById('praktik-ulang').onclick = () => {
  if (!confirm('Kosongkan semua jawaban di halaman ini? Nilai terbaikmu tetap tersimpan.')) return
  catatan = {}
  for (const no in terakhir) delete terakhir[no]
  try { localStorage.setItem(KUNCI, JSON.stringify({ ...muat(), [id]: {} })) } catch { /* mode privat */ }
  for (const f of lembar.querySelectorAll('.isian')) {
    f.reset()
    f.querySelectorAll('[data-i]').forEach(k => k.classList.remove('is-benar', 'is-belum'))
    f.querySelector('.isian__pesan').textContent = ''
  }
  for (const l of lembar.querySelectorAll('.lab__ulang')) l.click()
  scrollTo({ top: 0 })
  segarkan()
}
store.subscribe(segarkan)
// Dibuka lagi lewat tombol kembali, atau baru dikerjakan di tab lain
function sinkron() {
  try { localStorage.getItem(KUNCI) } catch { return segarkan() }
  catatan = muat()[id] ?? {}
  isiKotak()
  segarkan()
}
addEventListener('pageshow', e => { if (e.persisted) { store.segarkan(); sinkron() } })
addEventListener('storage', e => { if (e.key === KUNCI || e.key === null) sinkron() })
isiKotak()
segarkan()
