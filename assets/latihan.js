// Isian angka di dalam materi: diperiksa di tempat, isinya diingat, tidak dinilai.
import { nilai } from './periksa.js'

const simpanan = 'bdh:latihan:' + document.body.dataset.page
let isi = {}
const muat = () => { try { isi = JSON.parse(localStorage.getItem(simpanan)) ?? {} } catch { /* mode privat */ } }
muat()

for (const form of document.querySelectorAll('.prose .isian')) {
  const no = form.closest('.soal').id
  const kunci = JSON.parse(form.querySelector('.isian__kunci').textContent)
  const kotak = [...form.querySelectorAll('[data-i]')]
  const pesan = form.querySelector('.isian__pesan')
  const tulis = () => kotak.forEach((k, i) => { if (k !== document.activeElement) k.value = isi[no]?.[i] ?? '' })
  tulis()
  addEventListener('storage', e => { if (e.key === simpanan) { muat(); tulis() } })
  kotak.forEach(k => {
    k.addEventListener('input', () => {
      k.classList.remove('is-benar', 'is-belum')
      muat() // mungkin sudah diisi di tab lain
      isi[no] = kotak.map(x => x.value)
      try { localStorage.setItem(simpanan, JSON.stringify(isi)) } catch { /* mode privat */ }
    })
  })
  form.addEventListener('submit', e => {
    e.preventDefault()
    const hasil = kotak.map((k, i) => nilai(kunci[i], k.value))
    if (hasil.every(h => h.kosong)) { pesan.className = 'isian__pesan'; pesan.textContent = 'Isi dulu jawabannya.'; kotak[0].focus(); return }
    hasil.forEach((h, i) => {
      kotak[i].classList.toggle('is-benar', h.ok)
      kotak[i].classList.toggle('is-belum', !h.ok && !h.kosong)
    })
    const ok = hasil.filter(h => h.ok).length
    pesan.className = 'isian__pesan ' + (ok === hasil.length ? 'is-benar' : 'is-belum')
    pesan.textContent = ok === hasil.length ? 'Benar.' : (hasil.length > 1 ? ok + ' dari ' + hasil.length + ' sudah benar. ' : 'Belum. ') + (hasil.find(h => h.pesan)?.pesan ?? '')
  })
}
