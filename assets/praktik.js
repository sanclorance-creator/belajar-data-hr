// Ujian praktik: memeriksa isian angka, teks, dan pilihan, menerima hasil cek dari lab SQL, lalu menyimpan nilainya.
import { store } from './store.js'
import { AMBANG, SOAL_PRAKTIK } from './catalog.js'

const KUNCI = 'bdh:praktik'
const lembar = document.querySelector('[data-praktik]')
const id = lembar.dataset.praktik
const COBA = 3 // setelah sekian kali salah, pembahasan boleh dibuka

function muat() { try { return JSON.parse(localStorage.getItem(KUNCI)) ?? {} } catch { return {} } }
// Tiap soal: s = 'benar' | 'dibantu', n = berapa kali salah, j = isian terakhir
let catatan = muat()[id] ?? {}
function simpan() {
  try { localStorage.setItem(KUNCI, JSON.stringify({ ...muat(), [id]: catatan })) } catch { /* mode privat */ }
}

// "1.234.567,89", "1234567.89", "Rp 1,2 juta" tidak: hanya angka biasa. "1.234" bisa berarti dua hal, jadi dua-duanya dicoba.
export function bacaAngka(teks) {
  const t = teks.toLowerCase().replace(/rp\.?/g, '').replace(/[−–]/g, '-').replace(/[\s%]/g, '').replace(/[a-z]+$/, '')
  if (!/^-?[\d.,]*\d[\d.,]*$/.test(t)) return []
  const titik = t.split('.').length - 1
  const koma = t.split(',').length - 1
  const angka = desimal => Number(desimal ? t.split(desimal === ',' ? '.' : ',').join('').replace(desimal, '.') : t.replace(/[.,]/g, ''))
  if (titik && koma) return [angka(t.lastIndexOf(',') > t.lastIndexOf('.') ? ',' : '.')]
  if (titik + koma === 0) return [Number(t)]
  if (titik + koma > 1) return [angka('')]
  const tanda = titik ? '.' : ','
  return /[.,]\d{3}$/.test(t) ? [angka(''), angka(tanda)] : [angka(tanda)]
}
const rapikan = t => String(t).toLowerCase().replace(/[.!]+$/, '').replace(/\s+/g, ' ').trim()

export function nilai(kunci, isi) {
  if (!isi.trim()) return { ok: false, kosong: true }
  if (kunci.t === 'pilih') return { ok: isi === kunci.k }
  if (kunci.t === 'teks') return { ok: kunci.k.some(k => rapikan(k) === rapikan(isi)) }
  const calon = bacaAngka(isi)
  if (!calon.length) return { ok: false, pesan: 'Tulis angkanya saja, misalnya 1.234,5.' }
  const cocok = f => calon.some(x => Math.abs(f(x) - kunci.k) <= kunci.tol + 1e-9)
  if (cocok(x => x)) return { ok: true }
  if (kunci.persen && cocok(x => x * 100)) return { ok: false, pesan: 'Hitunganmu benar, tapi tulis dalam persen: 12,5, bukan 0,125.' }
  if (cocok(x => -x)) return { ok: false, pesan: 'Angkanya sudah benar, tanda plus dan minusnya terbalik.' }
  if (kunci.k && calon.some(x => Math.abs(x / kunci.k - 1) < 0.004)) return { ok: false, pesan: 'Sudah sangat dekat. Bulatkan di langkah terakhir saja, dan jangan memotong desimal di tengah.' }
  return { ok: false }
}

const jumlahBenar = () => Object.values(catatan).filter(c => c.s === 'benar').length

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
    ? (terbaik < SOAL_PRAKTIK ? 'Sudah cukup untuk naik level. Sisanya boleh dikerjakan kapan saja.' : 'Semua soal selesai. Kerja bagus.')
    : 'Benar minimal ' + AMBANG.praktik + ' dari ' + SOAL_PRAKTIK + ' untuk lulus praktik. Tinggal ' + (AMBANG.praktik - n) + ' lagi.'
}

function catat(t, benar) {
  const no = t.dataset.tugas
  const c = catatan[no] ??= {}
  if (c.s) return segarkan()
  if (benar) c.s = 'benar'
  else c.n = (c.n ?? 0) + 1
  simpan()
  segarkan()
  if (benar) store.setPraktikBest(id, jumlahBenar())
}

for (const t of lembar.querySelectorAll('.tugas')) {
  const no = t.dataset.tugas
  const form = t.querySelector('.isian')
  if (form) {
    const kunci = JSON.parse(form.querySelector('.isian__kunci').textContent)
    const kotak = [...form.querySelectorAll('[data-i]')]
    const pesan = form.querySelector('.isian__pesan')
    kotak.forEach((k, i) => {
      k.value = catatan[no]?.j?.[i] ?? ''
      k.addEventListener('input', () => {
        k.classList.remove('is-benar', 'is-belum')
        ;(catatan[no] ??= {}).j = kotak.map(x => x.value)
        simpan()
      })
      if (catatan[no]?.s === 'benar') k.classList.add('is-benar')
    })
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
      t.querySelector('.lab__ulang')?.click()
    }
    simpan()
    segarkan()
  })
}

document.getElementById('praktik-ulang').onclick = () => {
  if (!confirm('Kosongkan semua jawaban di halaman ini? Nilai terbaikmu tetap tersimpan.')) return
  catatan = {}
  simpan()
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
addEventListener('pageshow', e => { if (e.persisted) { catatan = muat()[id] ?? {}; store.segarkan(); segarkan() } })
segarkan()
