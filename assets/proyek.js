// Halaman satu proyek: angka kunci, petunjuk bertahap, rubrik, dan contoh jawaban yang terkunci.
import { store } from './store.js'
import { PROYEK } from './catalog.js'
import { nilai } from './periksa.js'

const KUNCI = 'bdh:proyek'
const lembar = document.querySelector('[data-proyek]')
const id = lembar.dataset.proyek
const proyek = PROYEK.find(p => p.id === id)
const cari = q => lembar.querySelector(q)
function muat() { try { return JSON.parse(localStorage.getItem(KUNCI)) ?? {} } catch { return {} } }
// j = isian, ok = nomor yang sudah benar, r = butir rubrik yang dicentang, p = petunjuk yang dibuka, c = contoh dibuka lebih awal
let c = { j: [], ok: [], r: [], p: 0, c: false, ...muat()[id] }
// Simpanan dibaca ulang tiap kali sebelum diubah, jadi dua tab yang terbuka bersamaan tidak saling menimpa.
function ubah(atur) {
  const semua = muat()
  c = { ...c, ...semua[id] }
  atur(c)
  try { localStorage.setItem(KUNCI, JSON.stringify({ ...semua, [id]: c })) } catch { /* mode privat */ }
  segarkan()
}

const form = cari('.isian')
const kunci = JSON.parse(form.querySelector('.isian__kunci').textContent)
const kotak = [...form.querySelectorAll('[data-i]')]
const pesan = form.querySelector('.isian__pesan')
const centang = [...lembar.querySelectorAll('[data-r]')]
const petunjuk = [...lembar.querySelectorAll('.petunjuk')]
const batas = centang.length - 2

function segarkan() {
  const angka = c.ok.length === kunci.length
  const rubrik = c.r.length >= batas
  petunjuk.forEach((p, i) => { p.hidden = i >= c.p })
  const b = document.getElementById('buka-petunjuk')
  b.hidden = c.p >= petunjuk.length
  b.textContent = c.p ? 'Buka petunjuk berikutnya' : 'Mentok? Buka petunjuk pertama'
  document.getElementById('rubrik-jumlah').textContent = c.r.length + ' dari ' + centang.length + ' terpenuhi'
  document.getElementById('contoh-isi').hidden = !(angka || c.c)
  document.getElementById('contoh-kunci').hidden = angka || c.c
  const selesai = (angka && rubrik) || store.getState().proyek[id]
  cari('[data-proyek-judul]').textContent = selesai ? 'Proyek selesai' : angka ? 'Angkanya sudah benar, tinggal laporannya' : c.ok.length ? c.ok.length + ' dari ' + kunci.length + ' angka benar' : 'Belum selesai'
  cari('[data-proyek-ket]').textContent = selesai ? 'Simpan laporannya. Yang ini layak masuk portofolio.'
    : angka ? 'Selesai kalau minimal ' + batas + ' dari ' + centang.length + ' butir rubrik terpenuhi. Sekarang ' + c.r.length + '.'
      : 'Proyek ini selesai kalau semua angka kunci benar dan minimal ' + batas + ' dari ' + centang.length + ' butir rubrik terpenuhi.'
  if (angka && rubrik) store.setProyek(id)
}

// Yang tersimpan ditulis ke halaman. Kotak yang sedang diketik dibiarkan.
function isiKotak() {
  kotak.forEach((k, i) => {
    if (k === document.activeElement) return
    const isi = c.j[i] ?? ''
    if (k.value !== isi) k.classList.remove('is-belum')
    k.value = isi
    k.classList.toggle('is-benar', c.ok.includes(i))
  })
  centang.forEach(x => { x.checked = c.r.includes(Number(x.dataset.r)) })
}
kotak.forEach((k, i) => k.addEventListener('input', () => {
  k.classList.remove('is-benar', 'is-belum')
  k.removeAttribute('aria-invalid')
  ubah(c => {
    c.j = kotak.map((x, n) => n === i ? x.value : c.j[n] ?? x.value)
    c.ok = c.ok.filter(x => x !== i)
  })
}))
form.addEventListener('submit', e => {
  e.preventDefault()
  const hasil = kotak.map((k, i) => nilai(kunci[i], k.value))
  if (hasil.every(h => h.kosong)) { pesan.className = 'isian__pesan'; pesan.textContent = 'Isi minimal satu angka dulu.'; kotak[0].focus(); return }
  hasil.forEach((h, i) => {
    kotak[i].classList.toggle('is-benar', h.ok)
    kotak[i].classList.toggle('is-belum', !h.ok && !h.kosong)
    if (!h.ok && !h.kosong) kotak[i].setAttribute('aria-invalid', 'true')
    else kotak[i].removeAttribute('aria-invalid')
  })
  ubah(c => { c.ok = hasil.flatMap((h, i) => h.ok ? [i] : []) })
  const semua = c.ok.length === kunci.length
  pesan.className = 'isian__pesan ' + (semua ? 'is-benar' : hasil.some(h => !h.ok && !h.kosong) ? 'is-belum' : '')
  pesan.textContent = semua ? 'Semua benar. Sekarang tulis laporannya, lalu nilai dengan rubrik di bawah.'
    : c.ok.length + ' dari ' + kunci.length + ' sudah benar. ' + (hasil.find(h => h.pesan)?.pesan ?? '')
})
centang.forEach(x => {
  const i = Number(x.dataset.r)
  x.addEventListener('change', () => ubah(c => { c.r = x.checked ? [...new Set([...c.r, i])] : c.r.filter(y => y !== i) }))
})
document.getElementById('buka-petunjuk').onclick = () => ubah(c => { c.p++ })
document.getElementById('buka-contoh').onclick = () => {
  if (!confirm('Contoh jawabannya berisi semua angka kunci. Tetap buka?')) return
  ubah(c => { c.c = true })
}
// Kotak query di dalam lipatan baru tahu tingginya setelah dibuka.
lembar.querySelectorAll('details').forEach(d => d.addEventListener('toggle', () => dispatchEvent(new Event('resize'))))
// Dibuka lagi lewat tombol kembali, atau baru dikerjakan di tab lain
function sinkron() {
  c = { ...c, ...muat()[id] }
  isiKotak()
  segarkan()
}
addEventListener('pageshow', e => { if (e.persisted) { store.segarkan(); sinkron() } })
addEventListener('storage', e => { if (e.key === KUNCI) sinkron() })
document.title = proyek.judul + ' | Belajar Data & HR'
isiKotak()
segarkan()
