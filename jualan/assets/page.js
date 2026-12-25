import { decodeProgress } from './progress-core.js'
import { store } from './store.js'
import { PAGES, QUIZZES, JALUR, LEVEL, TAHAP, UJIAN, AMBANG, SOAL_PRAKTIK, PROYEK, BONUS, BUKA } from './catalog.js'
import { hitung, hitungBonus, titikKurva, LANGKAH } from './level.js'
import { pasangSenter, pasangKurva, pasangMenyusul } from './batu.js'

const byId = id => document.getElementById(id)
const semua = (q, akar = document) => [...akar.querySelectorAll(q)]
const slug = document.body.dataset.page
const halaman = PAGES.find(p => p.slug === slug)
const angka = n => String(Math.round(n * 10) / 10).replace('.', ',')

function el(tag, kelas = '', teks = '') {
  const x = document.createElement(tag)
  if (kelas) x.className = kelas
  if (teks !== '') x.textContent = teks
  return x
}
function daftar(isi, kelas = '') {
  const ul = el('ul', kelas)
  for (const t of isi) ul.append(el('li', '', t))
  return ul
}
function tautan(teks, url, kelas) {
  const a = el('a', kelas, teks)
  a.href = url
  return a
}
export const gambarBatu = (jalur, tahap, akhiran = '') => 'assets/batu/' + JALUR[jalur].batu + '-' + tahap + akhiran + '.webp'

// ---------- batu ikut tahap ----------
function gantiBatu(h) {
  for (const b of semua('[data-batu-untuk]')) {
    const j = h.jalur[b.dataset.batuUntuk]
    const [siang, senter] = b.querySelectorAll('img')
    for (const [img, akhiran] of [[siang, ''], [senter, '-senter']]) {
      const url = gambarBatu(j.jalur, j.tahap, akhiran)
      if (img && img.getAttribute('src') !== url) img.src = url
    }
    b.style.setProperty('--tembus', j.maju)
  }
  try { localStorage.setItem('coba-bdh:tahap', JSON.stringify(Object.fromEntries(Object.values(h.jalur).map(j => [j.jalur, j.tahap])))) } catch { /* mode privat */ }
}

const ketTahap = j => {
  if (j.tahap === 4) return JALUR[j.jalur].nama_batu + ' sudah jadi cincin. Semua level ' + JALUR[j.jalur].nama + ' lulus.'
  const mulai = j.langkah ? j.langkah + ' dari ' + LANGKAH + ' langkah selesai. ' : 'Belum ada langkah yang selesai. '
  return mulai + (j.tahap === 0 ? 'Batunya masih bongkahan.' : 'Batunya sudah ' + j.namaTahap.toLowerCase() + '.') + (j.tahap ? ' Kamu sudah bisa: ' + JALUR[j.jalur].posisi[j.tahap - 1].replace(/^./, c => c.toLowerCase()) : '')
}

// ---------- beranda ----------
function beranda(state, h) {
  for (const u of semua('[data-ukur]')) { const j = h.jalur[u.dataset.ukur]; u.style.setProperty('--maju', j.maju); u.setAttribute('aria-label', 'Kemajuan ' + JALUR[j.jalur].nama + ': ' + Math.round(j.maju * 100) + ' persen') }
  const akhir = PAGES.find(p => p.slug === state.last && p.jalur)
  const bonus = akhir && BONUS[akhir.jalur]
  // jalur terakhir dulu; kalau sudah tamat, jalur lain yang belum; kalau semuanya sudah, ke Proyek
  const bisa = j => j?.berikut && !j.berikut.dikunci
  const lain = Object.values(h.jalur).find(bisa)
  const tuju = bonus && hitungBonus(state, akhir.jalur).berikut ? { ...hitungBonus(state, akhir.jalur).berikut, jalur: akhir.jalur, nama: bonus.nama }
    : akhir && bisa(h.jalur[akhir.jalur]) ? { ...h.jalur[akhir.jalur].berikut, jalur: akhir.jalur, nama: JALUR[akhir.jalur].nama }
      : akhir && lain ? { ...lain.berikut, jalur: lain.jalur, nama: JALUR[lain.jalur].nama } : null
  const lanjut = byId('continue-link')
  if (tuju) {
    lanjut.href = tuju.url
    lanjut.dataset.jalur = tuju.jalur
    lanjut.title = tuju.teks
    byId('continue-label').textContent = 'Lanjut ' + tuju.nama
  } else if (!lain) {
    lanjut.href = BUKA < 4 ? '#lengkap' : 'proyek.html'
    byId('continue-label').textContent = BUKA < 4 ? 'Lihat versi lengkap' : 'Kerjakan proyek'
  }
  for (const li of semua('[data-empat]')) li.classList.toggle('is-punya', h.jalur[li.dataset.empat].tahap === 4)
  const lengkap = byId('empat-lengkap')
  if (lengkap) lengkap.hidden = h.cincin < 4
}

function kotak(k, j) {
  const isi = n => k.querySelector('[data-isi="' + n + '"]')
  isi('level').textContent = j.tahap === 4 ? 'Lulus Senior' : j.namaLevel
  isi('ket').textContent = ketTahap(j)
  const bisa = isi('bisa')
  isi('judul-bisa').textContent = j.bisa.length ? 'Yang sudah kamu bisa (' + j.bisa.length + ')' : 'Yang sudah kamu bisa'
  bisa.parentElement.classList.toggle('kosong', !j.bisa.length)
  if (j.bisa.length) {
    bisa.replaceChildren(daftar(j.bisa.slice(-6).reverse()))
    if (j.bisa.length > 6) bisa.append(tautan('Lihat semua di Progres', 'progres.html#rapor-' + j.jalur, 'posisi__semua'))
  } else bisa.replaceChildren(el('p', 'posisi__ket', 'Belum ada. Kemampuan pertamamu muncul di sini setelah satu modul selesai dibaca dan kuisnya lulus.'))
  const t = isi('tombol')
  isi('judul-lanjut').textContent = j.tahap === 4 ? 'Selesai' : j.target ? 'Supaya naik ke ' + j.target : 'Supaya jadi cincin'
  if (j.berikut) {
    const sisa = LANGKAH / 4 - j.kini.langkah
    isi('lanjut').textContent = j.berikut.teks + (j.berikut.dikunci ? ' Progres di sini bisa kamu bawa ke sana.' : ' Setelah itu ' + (sisa > 1 ? 'tinggal ' + (sisa - 1) + ' langkah lagi di level ini.' : 'level ini lulus.'))
    t.textContent = j.berikut.tombol
    t.href = j.berikut.url
  } else { isi('lanjut').textContent = 'Tidak ada lagi yang harus dikerjakan di sini. Ulangi kuisnya kapan saja supaya tidak lupa.'; t.textContent = 'Lihat rapor'; t.href = 'progres.html#rapor-' + j.jalur }
  const p = titikKurva(j.maju)
  const kurva = k.querySelector('.kurva')
  kurva.style.setProperty('--sampai', j.maju * 100 + '%')
  kurva.style.setProperty('--x', p.x + '%')
  kurva.style.setProperty('--y', p.y + '%')
  for (const b of semua('.kurva__batu', kurva)) b.classList.toggle('is-punya', Number(b.dataset.tahap) <= j.tahap)
  for (const s of semua('[data-sumbu]', kurva)) s.classList.toggle('is-kini', Number(s.dataset.sumbu) === Math.min(j.tahap + 1, 4))
  for (const l of j.levels.slice(0, BUKA)) {
    const n = l.modul.filter(m => m.kuasai).length
    const hitungan = k.querySelector('[data-hitung="' + l.id.replace('-l', '-') + '"]')
    hitungan.textContent = l.lulus ? '✓ lulus' : n + '/3'
    for (const m of l.modul) {
      const a = k.querySelector('[data-modul="' + m.slug + '"]')
      a.classList.toggle('is-kuasai', m.kuasai)
      a.querySelector('[data-cek="baca"]').classList.toggle('is-ok', m.baca)
      const c = a.querySelector('[data-cek="kuis"]')
      c.classList.toggle('is-ok', m.kuis)
      c.textContent = m.skor == null ? 'Kuis minimal ' + AMBANG.kuis : 'Kuis ' + m.skor + ' dari 10'
    }
    const u = k.querySelector('[data-ujian="' + l.id + '"] [data-cek="ujian"]')
    u.classList.toggle('is-ok', l.ujianLulus)
    u.textContent = l.ujian == null ? 'Teori' : 'Teori ' + l.ujian + ' dari 10'
    const p = k.querySelector('[data-ujian="' + l.id + '"] [data-cek="praktik"]')
    p.classList.toggle('is-ok', l.praktikLulus)
    p.textContent = l.praktik == null ? 'Praktik' : 'Praktik ' + l.praktik + ' dari ' + SOAL_PRAKTIK
  }
  if (!k.dataset.tabSiap) { k.dataset.tabSiap = '1'; pilihTab(k, Math.min(j.tahap + 1, 4)) }
}

function pilihTab(k, level, fokus) {
  for (const t of semua('[role=tab]', k)) {
    const ini = Number(t.dataset.level) === level
    t.setAttribute('aria-selected', String(ini))
    t.tabIndex = ini ? 0 : -1
    byId(t.getAttribute('aria-controls')).hidden = !ini
    if (ini && fokus) t.focus()
  }
}
for (const k of semua('.kotak')) {
  k.querySelector('.tab').addEventListener('click', e => { const t = e.target.closest('[role=tab]'); if (t) { pilihTab(k, Number(t.dataset.level)) } })
  k.querySelector('.tab').addEventListener('keydown', e => {
    const kini = Number(k.querySelector('[aria-selected=true]').dataset.level)
    const ke = { ArrowRight: kini % 4 + 1, ArrowLeft: (kini + 2) % 4 + 1, Home: 1, End: 4 }[e.key]
    if (ke) { e.preventDefault(); pilihTab(k, ke, true) }
  })
}

// ---------- materi ----------
const mark = byId('mark-done')
function materi(state, h) {
  if (mark) {
    const selesai = !!state.done[slug]
    mark.setAttribute('aria-pressed', String(selesai))
    mark.textContent = selesai ? 'Sudah dibaca ✓' : 'Tandai selesai'
    mark.classList.toggle('btn--ghost', selesai)
    mark.classList.toggle('btn--primary', !selesai)
  }
  if (!halaman?.jalur) return
  const bonus = !!BONUS[halaman.jalur]
  const j = bonus ? hitungBonus(state, halaman.jalur) : h.jalur[halaman.jalur]
  if (!bonus) {
    for (const b of semua('[data-tahap-untuk]')) b.textContent = j.namaTahap
    for (const b of semua('[data-langkah-untuk]')) b.textContent = j.langkah + ' dari ' + LANGKAH + ' langkah ' + JALUR[j.jalur].nama
  }
  const s = document.querySelector('[data-selesai]')
  const m = (bonus ? j.modul : j.levels[halaman.level - 1].modul).find(x => x.slug === slug)
  const judul = s?.querySelector('h2')
  if (!judul) return
  const teks = s.querySelector('p')
  if (m.kuasai) {
    judul.textContent = 'Modul ini sudah kamu kuasai'
    teks.textContent = 'Kuismu ' + m.skor + ' dari 10. ' + (j.berikut ? 'Berikutnya: ' + j.berikut.teks : bonus ? 'Semua modul ' + BONUS[halaman.jalur].nama + ' sudah kamu kuasai.' : 'Semua level di jalur ini sudah lulus.')
  } else if (m.baca) {
    judul.textContent = 'Tinggal kuisnya'
    teks.textContent = m.skor == null ? 'Nilai minimal ' + AMBANG.kuis + ' dari 10 supaya modul ini dihitung kamu kuasai.' : 'Nilai terakhirmu ' + m.skor + '. Perlu ' + AMBANG.kuis + ' supaya modul ini dihitung kamu kuasai.'
  }
}

// ---------- proyek ----------
function kartuProyek(state) {
  let kerja = {}
  try { kerja = JSON.parse(localStorage.getItem('coba-bdh:proyek')) ?? {} } catch { /* mode privat */ }
  for (const p of PROYEK) {
    const k = document.querySelector('[data-proyek-kartu="' + p.id + '"]')
    const c = kerja[p.id]
    const selesai = state.proyek[p.id]
    k.classList.toggle('is-selesai', !!selesai)
    k.querySelector('[data-status]').textContent = selesai ? 'Selesai' : c?.ok?.length || c?.r?.length ? (c.ok?.length ?? 0) + ' dari ' + p.angka + ' angka kunci, ' + (c.r?.length ?? 0) + ' dari ' + p.rubrik + ' rubrik' : 'Belum dimulai'
  }
}

// ---------- progres ----------
function rapor(state, h) {
  const skor = Object.values(state.quiz)
  const pb = hitungBonus(state, 'pb').kuasai
  const ringkas = { 'Modul dikuasai': h.kuasai + ' / ' + Object.keys(h.jalur).length * BUKA * 3, 'Jam belajar': angka((h.menit + pb.reduce((n, m) => n + m.minutes, 0)) / 60), 'Rata-rata kuis': skor.length ? angka(skor.reduce((a, b) => a + b, 0) / skor.length) : '–' }
  if (BUKA === 4) Object.assign(ringkas, { 'Ujian akhir terbaik': state.exam == null ? '–' : state.exam + '%', 'Proyek selesai': Object.keys(state.proyek).length + ' / ' + PROYEK.length, 'Modul Power BI': pb.length + ' / 12' })
  byId('progress-summary').replaceChildren(...Object.entries(ringkas).map(([k, v]) => { const d = el('div'); d.append(el('dt', '', k), el('dd', '', v)); return d }))
  byId('rapor').replaceChildren(...Object.values(h.jalur).map(j => {
    const r = el('article', 'rapor__batu')
    r.dataset.jalur = j.jalur
    r.id = 'rapor-' + j.jalur
    const b = el('span', 'batu')
    b.style.setProperty('--tembus', j.maju)
    const img = el('img')
    img.src = gambarBatu(j.jalur, j.tahap)
    img.alt = ''
    b.append(img)
    const isi = el('div')
    const h3 = el('h3', '', JALUR[j.jalur].nama)
    h3.append(el('small', '', (j.tahap === 4 ? 'Lulus Senior' : j.namaLevel) + ', ' + j.langkah + ' dari ' + LANGKAH + ' langkah'))
    const u = el('span', 'ukur')
    u.style.setProperty('--maju', j.maju)
    u.append(el('i'))
    const kolom = el('div', 'rapor__kolom')
    const kiri = el('div')
    kiri.append(el('h4', '', 'Yang sudah kamu bisa'), j.bisa.length ? daftar(j.bisa, 'bisa') : el('p', 'kosongan', 'Belum ada. Selesaikan satu modul dan kuisnya dulu.'))
    const kanan = el('div')
    kanan.append(el('h4', '', j.tahap === 4 ? 'Selesai' : j.target ? 'Supaya naik ke ' + j.target : 'Supaya jadi cincin'))
    if (j.berikut?.dikunci) kanan.append(el('p', 'kosongan', j.berikut.teks + ' Progres di sini bisa kamu bawa ke sana.'), tautan(j.berikut.tombol, j.berikut.url, 'btn btn--primary btn--sm'))
    else if (j.berikut) {
      const sisa = j.kini.modul.flatMap(m => [!m.baca && 'Baca ' + m.title, !m.kuis && 'Kuis ' + m.title + (m.skor == null ? '' : ', nilaimu ' + m.skor)]).filter(Boolean)
      if (!j.kini.ujianLulus) sisa.push('Ujian teori ' + j.kini.nama)
      if (!j.kini.praktikLulus) sisa.push('Ujian praktik ' + j.kini.nama + (j.kini.praktik ? ', sudah benar ' + j.kini.praktik : ''))
      kanan.append(daftar(sisa), tautan(j.berikut.tombol, j.berikut.url, 'btn btn--primary btn--sm'))
    } else kanan.append(el('p', 'kosongan', 'Batunya sudah jadi cincin.'))
    kolom.append(kiri, kanan)
    isi.append(h3, u, kolom)
    r.append(b, isi)
    return r
  }))
  const kode = byId('sync-code')
  kode.replaceChildren()
  for (const [i, g] of store.exportCode().split('-').entries()) { if (i) kode.append('-', el('wbr')); kode.append(g) }
}

// ---------- semua halaman ----------
function perbarui(state) {
  const h = hitung(state)
  gantiBatu(h)
  byId('nav-progress').textContent = BUKA < 4 ? h.kuasai + ' dari ' + Object.keys(h.jalur).length * BUKA * 3 + ' modul dikuasai' : h.kuasai + ' modul dikuasai, ' + h.cincin + ' dari 4 batu jadi cincin'
  const b = Object.fromEntries(Object.keys(BONUS).map(j => [j, hitungBonus(state, j)]))
  for (const x of semua('[data-count-for]')) x.textContent = (h.jalur[x.dataset.countFor] ?? b[x.dataset.countFor]).kuasai.length + '/' + BUKA * 3
  for (const x of semua('[data-hitung-bonus]')) x.textContent = b[x.dataset.hitungBonus].kuasai.length + ' dari 12 modul dikuasai'
  for (const x of semua('[data-lanjut-bonus]')) {
    const { berikut, kuasai } = b[x.dataset.lanjutBonus]
    const mulai = kuasai.length || Object.keys(state.done).some(s => s.startsWith(x.dataset.lanjutBonus + '-'))
    if (mulai && berikut) { x.href = berikut.url; x.textContent = 'Lanjutkan'; x.title = berikut.teks }
    else if (!berikut) { x.href = 'proyek-satu-layar-untuk-direksi.html'; x.textContent = 'Kerjakan proyek dashboard' }
  }
  for (const x of semua('[data-modul-bonus]')) {
    const m = Object.values(b).flatMap(j => j.modul).find(m => m.slug === x.dataset.modulBonus)
    x.classList.toggle('is-selesai', m.kuasai)
    if (m.kuasai || m.baca || m.skor != null) x.querySelector('[data-status]').textContent = m.kuasai ? 'Dikuasai, kuis ' + m.skor + ' dari 10' : m.baca ? 'Sudah dibaca, tinggal kuisnya' : 'Kuis ' + m.skor + ' dari 10, belum ditandai selesai dibaca'
  }
  for (const x of semua('.side-nav__link[data-slug]')) {
    const p = PAGES.find(q => q.slug === x.dataset.slug)
    x.classList.toggle('is-done', p?.jalur ? (h.jalur[p.jalur] ?? b[p.jalur]).kuasai.some(m => m.slug === p.slug) : !!state.done[x.dataset.slug])
  }
  for (const k of semua('.kotak')) kotak(k, h.jalur[k.dataset.jalur])
  if (slug === 'home') beranda(state, h)
  if (slug === 'proyek') kartuProyek(state)
  else if (slug === 'progres') rapor(state, h)
  else materi(state, h)
  for (const li of semua('[data-pilih]')) {
    const [j, l] = li.dataset.pilih.split('-l')
    const lv = h.jalur[j].levels[l - 1]
    const kuasai = lv.modul.filter(m => m.kuasai).length
    const modul = li.querySelector('[data-nilai="modul"]')
    modul.textContent = kuasai + '/3 modul'
    modul.setAttribute('aria-label', kuasai + ' dari 3 modul dikuasai')
    li.classList.toggle('is-lengkap', kuasai === 3)
    for (const [jenis, skor, lulus, dari] of [['teori', lv.ujian, lv.ujianLulus, 10], ['praktik', lv.praktik, lv.praktikLulus, SOAL_PRAKTIK]]) {
      const s = li.querySelector('[data-nilai="' + jenis + '"]')
      s.closest('a').classList.toggle('is-lulus', lulus)
      s.textContent = skor == null ? 'Belum' : skor + '/' + dari
      s.setAttribute('aria-label', skor == null ? 'belum dikerjakan' : (lulus ? 'lulus, ' : 'belum lulus, ') + skor + ' dari ' + dari)
    }
  }
  return h
}

// Bandingkan sebelum dan sesudah: kabar kecil untuk satu langkah, dialog untuk naik level, animasi penuh kalau empat-empatnya jadi cincin.
let lalu = perbarui(store.getState())
store.subscribe(state => {
  const kini = perbarui(state)
  if (document.prerendering) { lalu = kini; return }
  const naik = Object.values(kini.jalur).find(j => j.tahap > lalu.jalur[j.jalur].tahap)
  const maju = Object.values(kini.jalur).find(j => j.langkah > lalu.jalur[j.jalur].langkah)
  const lengkap = kini.cincin === 4 && lalu.cincin < 4
  lalu = kini
  if (slug === 'progres') return
  if (naik) import('./naik.js').then(m => m.naikLevel(naik, lengkap ? () => import('./tamat.js').then(t => t.tamat(kini)) : null))
  else if (maju) kabar(maju)
})

let jeda
function kabar(j) {
  document.querySelector('.kabar')?.remove()
  const k = el('div', 'kabar')
  k.dataset.jalur = j.jalur
  k.setAttribute('role', 'status')
  const img = el('img')
  img.src = gambarBatu(j.jalur, j.tahap, '-k')
  img.alt = ''
  const isi = el('div')
  const s = el('span', '', j.berikut ? 'Berikutnya: ' + j.berikut.teks + ' ' : 'Semua langkah selesai. ')
  if (j.berikut && !j.berikut.url.startsWith(slug + '.html')) s.append(tautan(j.berikut.tombol, j.berikut.url))
  isi.append(el('b', '', JALUR[j.jalur].nama_batu + ' makin jernih, ' + j.langkah + ' dari ' + LANGKAH), s)
  k.append(img, isi)
  document.body.append(k)
  clearTimeout(jeda)
  jeda = setTimeout(() => { k.classList.add('is-pergi'); setTimeout(() => k.remove(), 400) }, 7000)
}

// Halaman yang disiapkan sebelum diklik, atau dibuka lagi lewat tombol kembali, memakai progres terbaru.
const sekarang = () => { lalu = perbarui(store.segarkan()) }
if (document.prerendering) document.addEventListener('prerenderingchange', () => { sekarang(); if (halaman) store.setLast(slug) }, { once: true })
else if (halaman) store.setLast(slug)
addEventListener('pageshow', e => { if (e.persisted) { sekarang(); if (halaman) store.setLast(slug) } })
if (halaman) {
  if (mark) mark.onclick = () => store.setDone(slug, !store.getState().done[slug])
}
// Animasi empat batu hanya bisa dibuka kalau keempatnya sudah jadi cincin.
const bukaTamat = () => { if (lalu.cincin === 4) import('./tamat.js').then(t => t.tamat(lalu)) }
byId('lihat-tamat')?.addEventListener('click', bukaTamat)
if (BUKA === 4 && slug === 'home' && new URLSearchParams(location.search).has('tamat') && !document.prerendering) bukaTamat()
// Tautan lama ke kotak di beranda
const lama = slug === 'home' && { '#kotak-da': 'excel', '#kotak-sq': 'sql', '#kotak-py': 'python', '#kotak-hr': 'hr' }[location.hash]
if (lama && !document.prerendering) location.replace(lama + '.html')

function pesan(teks, ok = true, x = byId('sync-msg')) {
  x.classList.toggle('is-ok', ok)
  x.classList.toggle('is-error', !ok)
  x.textContent = teks
}
if (slug === 'progres') {
  const tombol = byId('sync-copy')
  const label = tombol.textContent
  tombol.onclick = async () => {
    const kode = store.exportCode()
    try { await navigator.clipboard.writeText(kode) } catch {
      const r = document.createRange()
      r.selectNodeContents(byId('sync-code'))
      getSelection().removeAllRanges()
      getSelection().addRange(r)
      return pesan('Kodenya sudah disorot. Tekan Ctrl + C untuk menyalin.', false)
    }
    tombol.textContent = 'Tersalin'
    setTimeout(() => { tombol.textContent = label }, 1800)
    pesan('Kode disalin.')
  }
  for (const mode of ['merge', 'replace']) byId('sync-' + mode).onclick = () => {
    const input = byId('sync-input')
    if (mode === 'replace') {
      const d = decodeProgress(input.value)
      if (!d.ok) return pesan(d.error, false)
      if (!confirm('Ganti progres di perangkat ini dengan isi kode? Progres yang sekarang akan hilang.')) return
    }
    const { ok, diff, error } = store.importCode(input.value, mode)
    if (!ok) return pesan(error, false)
    input.value = ''
    if (mode === 'replace') return pesan('Progres di perangkat ini sudah diganti dengan isi kode.')
    if (!diff.pages && !diff.quizzes && !diff.levels && !diff.proyek && !diff.exam) return pesan('Kode valid, tapi tidak ada yang baru. Perangkat ini sudah sama atau lebih lengkap.')
    pesan('Berhasil digabung: ' + diff.pages + ' halaman, ' + diff.quizzes + ' nilai kuis, ' + diff.levels + ' nilai ujian level, dan ' + diff.proyek + ' proyek bertambah.')
  }
  byId('progress-reset').onclick = () => {
    if (!confirm('Hapus semua progres di perangkat ini?')) return
    store.reset()
    try { Object.keys(localStorage).filter(k => /^coba-bdh:(kuis|jalan|praktik|proyek|latihan:|lab:)/.test(k)).forEach(k => localStorage.removeItem(k)) } catch { /* mode privat */ }
    pesan('Progres di perangkat ini sudah dihapus.', true, byId('reset-msg'))
  }
}
// Situs lengkap di Cloudflare: gerbangnya (functions/_middleware.js) menulis nama di kode akses sebagai cookie, atau * untuk pemilik.
const atasNama = /(?:^|; )bdh_nama=([A-Z0-9-]+|\*)/.exec(document.cookie)?.[1]
if (atasNama && byId('akses')) {
  if (atasNama === '*') byId('akses').append(' Kamu masuk sebagai pemilik. ', tautan('Buat kode pembeli', '/kelola'))
  else byId('akses').textContent = ' Akses atas nama ' + atasNama.replace(/-/g, ' ') + '.'
  byId('akses').hidden = false
}
pasangMenyusul()
pasangSenter()
pasangKurva()
if (/^https?:$/.test(location.protocol) && 'serviceWorker' in navigator)
  Promise.resolve().then(() => navigator.serviceWorker.register('sw.js')).catch(() => {})
