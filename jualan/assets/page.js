import { decodeProgress } from './progress-core.js'
import { store } from './store.js'
import { PAGES, JALUR, AMBANG, SOAL_PRAKTIK, PROYEK, DEMO, PETA, JUALAN } from './catalog.js'
import { BUKA, TERKUNCI, BATUKU, SEMUA, punya, batuUntuk, tertutup } from './akses.js'
import { hitung, titikKurva } from './level.js'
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
  if (j.tamat) return JALUR[j.jalur].nama_batu + ' sudah jadi cincin. Semua level ' + JALUR[j.jalur].nama + ' lulus.'
  const mulai = j.langkah ? j.langkah + ' dari ' + j.total + ' langkah selesai. ' : 'Belum ada langkah yang selesai. '
  return mulai + (j.tahap === 0 ? 'Batunya masih bongkahan.' : 'Batunya sudah ' + j.namaTahap.toLowerCase() + '.') + (j.lulus ? ' Kamu sudah bisa: ' + JALUR[j.jalur].posisi[j.lulus - 1].replace(/^./, c => c.toLowerCase()) : '')
}

// ---------- beranda ----------
function beranda(state, h) {
  for (const u of semua('[data-ukur]')) { const j = h.jalur[u.dataset.ukur]; u.style.setProperty('--maju', j.maju); u.setAttribute('aria-label', 'Kemajuan ' + JALUR[j.jalur].nama + ': ' + Math.round(j.maju * 100) + ' persen') }
  const akhir = PAGES.find(p => p.slug === state.last && p.jalur)
  // petak terakhir dulu; kalau sudah tamat, petak lain yang sudah dimulai; pengunjung baru diarahkan ke peta belajar
  const bisa = j => j?.berikut && !j.berikut.dikunci
  const sisa = Object.values(h.jalur).filter(bisa)
  const lain = sisa.find(j => j.langkah) ?? sisa[0]
  const tuju = akhir && bisa(h.jalur[akhir.jalur]) ? { ...h.jalur[akhir.jalur].berikut, jalur: akhir.jalur, nama: JALUR[akhir.jalur].nama }
      : (akhir || !SEMUA) && lain ? { ...lain.berikut, jalur: lain.jalur, nama: JALUR[lain.jalur].nama } : null
  const lanjut = byId('continue-link')
  if (tuju) {
    lanjut.href = tuju.url
    lanjut.dataset.jalur = tuju.jalur
    lanjut.title = tuju.teks
    byId('continue-label').textContent = 'Lanjut ' + tuju.nama
  } else if (!lain) {
    lanjut.href = DEMO ? '#lengkap' : SEMUA ? 'proyek.html' : 'progres.html'
    byId('continue-label').textContent = DEMO ? 'Lihat harga' : SEMUA ? 'Kerjakan proyek' : 'Lihat rapor'
  }
  const lengkap = byId('empat-lengkap')
  if (lengkap) {
    lengkap.hidden = h.cincin < 4
    byId('jml-cincin').textContent = ['empat', 'lima', 'enam', 'tujuh', 'delapan', 'sembilan', 'sepuluh'][h.cincin - 4] ?? 'empat'
    byId('cincinmu').style.setProperty('--n', [4, 5, 3, 4, 4, 5, 5][h.cincin - 4] ?? 4)
    byId('cincinmu').replaceChildren(...Object.values(h.jalur).filter(j => j.tamat).map(j => {
      const li = el('li', 'is-punya')
      const img = el('img')
      img.src = gambarBatu(j.jalur, 4, '-k')
      img.alt = ''
      li.append(img, JALUR[j.jalur].nama)
      return li
    }))
  }
}

const bawaProgres = DEMO ? ' Progres di sini bisa kamu bawa ke sana.' : ''
function kotak(k, j) {
  const isi = n => k.querySelector('[data-isi="' + n + '"]')
  isi('level').textContent = j.tamat ? 'Lulus ' + j.namaLevel : j.namaLevel
  isi('ket').textContent = ketTahap(j)
  const bisa = isi('bisa')
  isi('judul-bisa').textContent = j.bisa.length ? 'Yang sudah kamu bisa (' + j.bisa.length + ')' : 'Yang sudah kamu bisa'
  bisa.parentElement.classList.toggle('kosong', !j.bisa.length)
  if (j.bisa.length) {
    bisa.replaceChildren(daftar(j.bisa.slice(-6).reverse()))
    if (j.bisa.length > 6) bisa.append(tautan('Lihat semua di Progres', 'progres.html#rapor-' + j.jalur, 'posisi__semua'))
  } else bisa.replaceChildren(el('p', 'posisi__ket', 'Belum ada. Kemampuan pertamamu muncul di sini setelah satu modul selesai dibaca dan kuisnya lulus.'))
  const t = isi('tombol')
  isi('judul-lanjut').textContent = j.tamat ? 'Selesai' : j.target ? 'Supaya naik ke ' + j.target : 'Supaya jadi cincin'
  if (j.berikut) {
    const sisa = j.kini.dari - j.kini.langkah
    isi('lanjut').textContent = j.berikut.teks + (j.berikut.dikunci ? bawaProgres : ' Setelah itu ' + (sisa > 1 ? 'tinggal ' + (sisa - 1) + ' langkah lagi di level ini.' : 'level ini lulus.'))
    t.textContent = j.berikut.tombol
    t.href = j.berikut.url
  } else { isi('lanjut').textContent = 'Tidak ada lagi yang harus dikerjakan di sini. Ulangi kuisnya kapan saja supaya tidak lupa.'; t.textContent = 'Lihat rapor'; t.href = 'progres.html#rapor-' + j.jalur }
  const p = titikKurva(j.maju)
  const kurva = k.querySelector('.kurva')
  kurva.style.setProperty('--sampai', j.maju * 100 + '%')
  kurva.style.setProperty('--x', p.x + '%')
  kurva.style.setProperty('--y', p.y + '%')
  for (const b of semua('.kurva__batu', kurva)) b.classList.toggle('is-punya', Number(b.dataset.tahap) <= j.tahap)
  for (const s of semua('[data-sumbu]', kurva)) s.classList.toggle('is-kini', Number(s.dataset.sumbu) === Math.min(j.lulus + 1, j.levels.length))
  for (const [i, l] of j.levels.entries()) {
    if (i >= Math.max(BUKA[j.jalur], 1)) break
    const n = l.modul.filter(m => m.kuasai).length
    const hitungan = k.querySelector('[data-hitung="' + l.id.replace('-l', '-') + '"]')
    if (hitungan) hitungan.textContent = l.lulus ? '✓ lulus' : n + '/' + l.modul.length
    for (const m of l.modul) {
      if (m.tutup) continue
      const a = k.querySelector('[data-modul="' + m.slug + '"]')
      a.classList.toggle('is-kuasai', m.kuasai)
      a.querySelector('[data-cek="baca"]').classList.toggle('is-ok', m.baca)
      const c = a.querySelector('[data-cek="kuis"]')
      c.classList.toggle('is-ok', m.kuis)
      c.textContent = m.skor == null ? 'Kuis minimal ' + AMBANG.kuis : 'Kuis ' + m.skor + ' dari 10'
    }
    if (i >= BUKA[j.jalur]) break
    const u = k.querySelector('[data-ujian="' + l.id + '"] [data-cek="ujian"]')
    u.classList.toggle('is-ok', l.ujianLulus)
    u.textContent = l.ujian == null ? 'Teori' : 'Teori ' + l.ujian + ' dari 10'
    const p = k.querySelector('[data-ujian="' + l.id + '"] [data-cek="praktik"]')
    p.classList.toggle('is-ok', l.praktikLulus)
    p.textContent = l.praktik == null ? 'Praktik' : 'Praktik ' + l.praktik + ' dari ' + SOAL_PRAKTIK
  }
  if (!k.dataset.tabSiap) { k.dataset.tabSiap = '1'; pilihTab(k, Number(/^#lv-([1-4])$/.exec(location.hash)?.[1]) || Math.min(j.lulus + 1, j.levels.length)) }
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
    const n = semua('[role=tab]', k).length
    const ke = { ArrowRight: kini % n + 1, ArrowLeft: (kini + n - 2) % n + 1, Home: 1, End: n }[e.key]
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
  const j = h.jalur[halaman.jalur]
  {
    for (const b of semua('[data-tahap-untuk]')) b.textContent = j.namaTahap
    for (const b of semua('[data-langkah-untuk]')) b.textContent = j.langkah + ' dari ' + j.total + ' langkah ' + JALUR[j.jalur].nama
  }
  const s = document.querySelector('[data-selesai]')
  const m = j.levels[halaman.level - 1].modul.find(x => x.slug === slug)
  const judul = s?.querySelector('h2')
  if (!judul) return
  const teks = s.querySelector('p')
  if (m.kuasai) {
    judul.textContent = 'Modul ini sudah kamu kuasai'
    teks.textContent = 'Kuismu ' + m.skor + ' dari 10. ' + (j.berikut ? 'Berikutnya: ' + j.berikut.teks : 'Semua level di petak ini sudah lulus.')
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
  const jumlah = PAGES.filter(p => p.jalur).length - TERKUNCI.length
  const ringkas = { 'Modul dikuasai': h.kuasai + ' / ' + jumlah, 'Jam belajar': angka(h.menit / 60), 'Rata-rata kuis': skor.length ? angka(skor.reduce((a, b) => a + b, 0) / skor.length) : '–' }
  if (!DEMO) Object.assign(ringkas, { 'Ujian akhir terbaik': state.exam == null ? '–' : state.exam + '%', 'Proyek selesai': Object.keys(state.proyek).length + ' / ' + PROYEK.length, 'Batu jadi cincin': h.cincin + ' / ' + BATUKU.length })
  byId('progress-summary').replaceChildren(...Object.entries(ringkas).map(([k, v]) => { const d = el('div'); d.append(el('dt', '', k), el('dd', '', v)); return d }))
  // Petak yang sudah dimulai tampil lengkap, sisanya cukup sebaris.
  const mulai = Object.values(h.jalur).filter(j => j.langkah)
  const belum = Object.values(h.jalur).filter(j => !j.langkah)
  const sisa_ = el('ul', 'rapor__belum')
  for (const j of belum) {
    const li = el('li')
    li.dataset.jalur = j.jalur
    li.id = 'rapor-' + j.jalur
    const img = el('img')
    img.src = gambarBatu(j.jalur, 0, '-k')
    img.alt = ''
    li.append(img, tautan(JALUR[j.jalur].nama, JALUR[j.jalur].rumah + '.html'), el('span', '', punya(j.jalur) ? j.total + ' langkah' : 'Belum kamu punya'))
    sisa_.append(li)
  }
  byId('rapor-belum').hidden = !belum.length
  byId('rapor-belum').lastElementChild.replaceWith(sisa_)
  byId('rapor').replaceChildren(...(mulai.length ? [] : [el('p', 'kosongan', 'Belum ada petak yang dimulai. Selesaikan satu modul, dan rapornya muncul di sini.')]), ...mulai.map(j => {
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
    h3.append(el('small', '', (j.tamat ? 'Lulus ' + j.namaLevel : j.namaLevel) + ', ' + j.langkah + ' dari ' + j.total + ' langkah'))
    const u = el('span', 'ukur')
    u.style.setProperty('--maju', j.maju)
    u.append(el('i'))
    const kolom = el('div', 'rapor__kolom')
    const kiri = el('div')
    kiri.append(el('h4', '', 'Yang sudah kamu bisa'), j.bisa.length ? daftar(j.bisa, 'bisa') : el('p', 'kosongan', 'Belum ada. Selesaikan satu modul dan kuisnya dulu.'))
    const kanan = el('div')
    kanan.append(el('h4', '', j.tamat ? 'Selesai' : j.target ? 'Supaya naik ke ' + j.target : 'Supaya jadi cincin'))
    if (j.berikut?.dikunci) kanan.append(el('p', 'kosongan', j.berikut.teks + bawaProgres), tautan(j.berikut.tombol, j.berikut.url, 'btn btn--primary btn--sm'))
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
  byId('nav-progress').textContent = h.kuasai + ' dari ' + (PAGES.filter(p => p.jalur).length - TERKUNCI.length) + ' modul dikuasai' + (h.cincin ? ', ' + h.cincin + ' batu jadi cincin' : '')
  for (const x of semua('[data-count-for]')) { const j = h.jalur[x.dataset.countFor]; x.textContent = j.kuasai.length + '/' + j.levels.flatMap(l => l.modul).filter(m => !m.tutup).length }
  for (const x of semua('[data-jalan]')) {
    const [j, l] = x.dataset.jalan.split('-l')
    const lv = h.jalur[j].levels[l - 1]
    x.classList.toggle('is-lulus', lv.lulus)
    x.querySelector('[data-jalan-status]').textContent = lv.lulus ? 'Lulus.' : lv.langkah ? lv.langkah + ' dari ' + lv.dari + ' langkah.' : ''
  }
  for (const x of semua('[data-peta-lanjut]')) {
    const tahap = PETA[x.dataset.petaLanjut].map(id => [h.jalur[id.slice(0, 2)], h.jalur[id.slice(0, 2)].levels[id.at(-1) - 1]])
    const kini = tahap.find(([, lv]) => !lv.lulus && lv.modul.some(m => !m.tutup && !m.kuasai)) ?? tahap.find(([, lv]) => !lv.lulus)
    if (!kini) { x.textContent = 'Kerjakan proyek'; x.href = 'proyek.html'; continue }
    const m = kini[1].modul.find(m => !m.tutup && !m.kuasai)
    x.textContent = (tahap.some(([, lv]) => lv.langkah) ? 'Lanjut ' : 'Mulai dari ') + JALUR[kini[0].jalur].nama
    x.href = m ? m.slug + '.html' : JALUR[kini[0].jalur].rumah + '.html'
  }
  for (const x of semua('.side-nav__link[data-slug]')) {
    const p = PAGES.find(q => q.slug === x.dataset.slug)
    x.classList.toggle('is-done', p?.jalur ? h.jalur[p.jalur].kuasai.some(m => m.slug === p.slug) : !!state.done[x.dataset.slug])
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
    modul.textContent = kuasai + '/' + lv.modul.length + ' modul'
    modul.setAttribute('aria-label', kuasai + ' dari ' + lv.modul.length + ' modul dikuasai')
    li.classList.toggle('is-lengkap', kuasai === lv.modul.length)
    for (const [jenis, skor, lulus, dari] of [['teori', lv.ujian, lv.ujianLulus, 10], ['praktik', lv.praktik, lv.praktikLulus, SOAL_PRAKTIK]]) {
      const s = li.querySelector('[data-nilai="' + jenis + '"]')
      s.closest('a').classList.toggle('is-lulus', lulus)
      s.textContent = skor == null ? 'Belum' : skor + '/' + dari
      s.setAttribute('aria-label', skor == null ? 'belum dikerjakan' : (lulus ? 'lulus, ' : 'belum lulus, ') + skor + ' dari ' + dari)
    }
  }
  return h
}

// Bandingkan sebelum dan sesudah: kabar kecil untuk satu langkah, dialog untuk naik level, animasi penuh saat batu keempat dan kesepuluh jadi cincin.
let lalu = perbarui(store.getState())
const capaian = s => JSON.stringify([s.done, s.quiz, s.level, s.praktik, s.proyek])
let tercatat = capaian(store.getState())
store.subscribe(state => {
  const kini = perbarui(state)
  if (document.prerendering) { lalu = kini; return }
  const naik = Object.values(kini.jalur).find(j => j.tahap > lalu.jalur[j.jalur].tahap)
  const maju = Object.values(kini.jalur).find(j => j.langkah > lalu.jalur[j.jalur].langkah)
  const lengkap = [4, Object.keys(JALUR).length].some(n => kini.cincin >= n && lalu.cincin < n)
  const dari = naik && lalu.jalur[naik.jalur]
  lalu = kini
  if (slug === 'progres') return
  const bertambah = capaian(state) !== tercatat
  tercatat = capaian(state)
  if (bertambah && !store.bisaSimpan()) return ingatkan()
  if (naik) import('./naik.js').then(m => m.naikLevel(naik, dari.tahap, naik.lulus > dari.lulus ? naik.levels[naik.lulus - 1] : null, lengkap ? () => import('./tamat.js').then(t => t.tamat(kini)) : null))
  else if (maju) kabar(maju)
})

let jeda
function pasangKabar(k, lama) {
  document.querySelector('.kabar')?.remove()
  k.setAttribute('role', 'status')
  document.body.append(k)
  clearTimeout(jeda)
  jeda = setTimeout(() => { k.classList.add('is-pergi'); setTimeout(() => k.remove(), 400) }, lama)
}
const TANPA_SIMPAN = 'Browser ini memblokir penyimpanan situs, jadi progresnya hilang begitu kamu pindah halaman. Izinkan cookie dan data situs di setelan browser, lalu muat ulang.'
let diingatkan = false
function ingatkan() {
  if (diingatkan) return
  diingatkan = true
  const k = el('div', 'kabar kabar--polos')
  k.dataset.jalur = 'pb'
  const isi = el('div')
  isi.append(el('b', '', 'Progresmu tidak tersimpan'), el('span', '', TANPA_SIMPAN))
  k.append(isi)
  pasangKabar(k, 14000)
}
if (slug === 'progres' && !store.bisaSimpan()) document.querySelector('.kepala p').textContent = 'Progresmu tidak tersimpan. ' + TANPA_SIMPAN
function kabar(j) {
  const k = el('div', 'kabar')
  k.dataset.jalur = j.jalur
  const img = el('img')
  img.src = gambarBatu(j.jalur, j.tahap, '-k')
  img.alt = ''
  const isi = el('div')
  const s = el('span', '', j.berikut ? 'Berikutnya: ' + j.berikut.teks + ' ' : 'Semua langkah selesai. ')
  if (j.berikut && !j.berikut.url.startsWith(slug + '.html')) s.append(tautan(j.berikut.tombol, j.berikut.url))
  isi.append(el('b', '', JALUR[j.jalur].nama_batu + ' makin jernih, ' + j.langkah + ' dari ' + j.total), s)
  k.append(img, isi)
  pasangKabar(k, 7000)
}

// Halaman yang disiapkan sebelum diklik, atau dibuka lagi lewat tombol kembali, memakai progres terbaru.
const sekarang = () => { lalu = perbarui(store.segarkan()) }
if (document.prerendering) document.addEventListener('prerenderingchange', () => { sekarang(); if (halaman) store.setLast(slug) }, { once: true })
else if (halaman) store.setLast(slug)
addEventListener('pageshow', e => { if (e.persisted) { sekarang(); if (halaman) store.setLast(slug) } })
if (halaman) {
  // Klik kedua dari klik dua kali tidak membatalkan tandanya.
  let klik = -1e4
  if (mark) mark.onclick = e => {
    if (e.timeStamp - klik < 500) return
    klik = e.timeStamp
    store.setDone(slug, !store.getState().done[slug])
  }
}
// Animasi empat batu hanya bisa dibuka kalau sudah ada empat cincin.
const bukaTamat = () => { if (lalu.cincin >= 4) import('./tamat.js').then(t => t.tamat(lalu)) }
byId('lihat-tamat')?.addEventListener('click', bukaTamat)
if (!DEMO && slug === 'home' && new URLSearchParams(location.search).has('tamat') && !document.prerendering) bukaTamat()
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
  else byId('akses').textContent = ' Akses atas nama ' + atasNama.replace(/-/g, ' ') + ', ' + (SEMUA ? 'semua batu.' : 'batu ' + BATUKU.map(j => JALUR[j].nama).join(', ') + '.')
  byId('akses').hidden = false
}
// Situs lengkap untuk pembeli sebagian batu: yang belum dimiliki ditandai di mana pun ia muncul, supaya tidak perlu diklik dulu untuk tahu.
if (!DEMO && !SEMUA) {
  const gembok = () => { const g = el('span', 'gembok'); g.setAttribute('aria-hidden', 'true'); return [g, el('span', 'sr-only', ', belum kamu punya')] }
  const belum = (q, akar) => semua(q, akar).filter(x => !punya(x.dataset.jalur))
  for (const s of belum('.slot[data-jalur]')) {
    s.classList.add('is-terkunci')
    s.querySelector('.slot__nama').append(el('small', '', 'Belum kamu punya'))
  }
  for (const d of belum('.side-nav__petak[data-jalur]')) d.remove()
  for (const p of semua('.side-nav__kelompok')) if (!p.nextElementSibling?.matches('.side-nav__petak')) p.remove()
  for (const li of belum('.pilih-ujian > [data-jalur]').flatMap(k => semua('li', k))) {
    li.className = 'is-kunci'
    li.removeAttribute('data-pilih')
    li.replaceChildren(li.querySelector('b'), ...gembok())
  }
  for (const k of belum('.kotak')) {
    const { nama, level } = JALUR[k.dataset.jalur]
    for (const t of semua('.tab__hitung', k)) t.replaceWith(...gembok())
    for (const m of semua('.modul[data-modul]', k)) {
      m.classList.add('modul--kunci')
      m.querySelector('h3').textContent = m.querySelector('h3').textContent
      m.querySelector('.modul__status').remove()
    }
    for (const [i, u] of semua('.modul--ujian', k).entries()) {
      const aksi = el('p', 'ujian__aksi')
      aksi.append(tautan('Lihat harganya', JUALAN + 'index.html?batu=' + k.dataset.jalur + '#lengkap', 'btn btn--primary btn--sm'))
      u.replaceChildren(el('h3', '', level[i] + ' terbuka dengan batu ' + nama), el('p', '', 'Modulnya, kuisnya, ujian teori, dan ujian praktiknya. Satu batu membuka semua level ' + nama + '.'), aksi)
    }
  }
  for (const a of semua('main a[href]').filter(a => tertutup(a.getAttribute('href')))) {
    const kartu = a.closest('.wb-card__actions')
    if (kartu) {
      const s = el('span', 'terkunci', 'Terbuka dengan batu ' + JALUR[batuUntuk(a.getAttribute('href'))].nama)
      s.append(...gembok())
      kartu.replaceChildren(s)
    }
    else if (a.matches('.pager__link')) a.remove()
    else {
      const s = el('span', a.className.replace('btn--primary', 'btn--ghost'))
      s.classList.add('terkunci')
      s.append(...a.childNodes, ...gembok())
      a.replaceWith(s)
    }
  }
  if (slug === 'proyek') document.querySelector('.kepala p').append(' ', el('b', '', 'Proyek terbuka setelah sepuluh batunya lengkap.'))
}
pasangMenyusul()
pasangSenter()
pasangKurva()
if (/^https?:$/.test(location.protocol) && 'serviceWorker' in navigator)
  Promise.resolve().then(() => navigator.serviceWorker.register('sw.js')).catch(() => {})
