// Menghitung posisi belajar dari progres yang tersimpan. Tanpa DOM, jadi mudah diuji.
import { PAGES, QUIZZES, JALUR, TAHAP, AMBANG, PRAKTIK, SOAL_PRAKTIK, JUALAN } from './catalog.js'
import { BUKA, TERKUNCI } from './akses.js'

const kuisDari = new Map(QUIZZES.map(q => [q.slug, q.id]))
const tutup = new Set(TERKUNCI)
// Yang belum dibeli: di situs jualan halamannya tidak dibuat, di situs lengkap ditahan gerbang. Langkah berikutnya menuju harganya.
const dikunci = (teks, jalur) => ({ dikunci: true, teks: teks + ' terbuka dengan batu ' + JALUR[jalur].nama + '.', tombol: 'Lihat harganya', url: JUALAN + 'index.html?batu=' + jalur + '#lengkap' })

export function hitungJalur(state, jalur) {
  const levels = JALUR[jalur].level.map((nama, i) => {
    const modul = PAGES.filter(p => p.jalur === jalur && p.level === i + 1).map(p => {
      const skor = state.quiz[kuisDari.get(p.slug)] ?? null
      const baca = !!state.done[p.slug]
      const kuis = skor != null && skor >= AMBANG.kuis
      return { ...p, skor, baca, kuis, kuasai: baca && kuis, tutup: tutup.has(p.slug) }
    })
    const id = jalur + '-l' + (i + 1)
    const ujian = state.level?.[id] ?? null
    const ujianLulus = ujian != null && ujian >= AMBANG.ujian
    const praktik = state.praktik?.[id] ?? null
    const praktikLulus = praktik != null && praktik >= AMBANG.praktik
    const langkah = modul.reduce((n, m) => n + m.baca + m.kuis, 0) + ujianLulus + praktikLulus
    return { nama, id, modul, ujian, ujianLulus, praktik, praktikLulus, langkah, dari: modul.length * 2 + 2, lulus: ujianLulus && praktikLulus && modul.every(m => m.kuasai) }
  })
  // Batunya punya empat tahap sesudah bongkahan. Petak empat level naik satu tahap tiap level lulus, berurutan dari bawah.
  // Petak dua level naik dua kali tiap level: saat semua modulnya dikuasai, lalu saat ujiannya lulus.
  const n = levels.length
  let lulus = 0
  while (lulus < n && levels[lulus].lulus) lulus++
  const kini = levels[Math.min(lulus, n - 1)]
  const tahap = lulus * 4 / n + (n === 2 && lulus < 2 && kini.modul.every(m => m.kuasai) ? 1 : 0)
  const langkah = levels.reduce((n, l) => n + l.langkah, 0)
  const total = levels.reduce((n, l) => n + l.dari, 0)
  const berikut = lulus === n ? null : langkahBerikut(kini, lulus < BUKA[jalur], jalur)
  return {
    jalur, levels, lulus, tahap, langkah, total, maju: langkah / total, kini, berikut, tamat: lulus === n,
    namaLevel: kini.nama, namaTahap: TAHAP[tahap][0],
    target: levels[lulus + 1]?.nama ?? null,
    bisa: levels.flatMap(l => l.modul.filter(m => m.kuasai).flatMap(m => m.bisa)),
    kuasai: levels.flatMap(l => l.modul.filter(m => m.kuasai))
  }
}

// Kalimat penutup setelah satu ujian lulus: apa lagi yang dibutuhkan supaya levelnya lulus. id = 'da-l1' dan seterusnya.
export function yangKurang(state, id) {
  const [kode, l] = id.split('-l')
  const j = hitungJalur(state, kode)
  const level = j.levels[l - 1]
  const modul = level.modul.filter(m => !m.kuasai).length
  const kurang = [!level.ujianLulus && 'ujian teori', !level.praktikLulus && 'ujian praktik', modul && modul + ' modul yang belum kamu kuasai'].filter(Boolean)
  if (kurang.length) return 'Supaya level ' + level.nama + ' lulus, tinggal ' + kurang.join(', ').replace(/, ([^,]*)$/, kurang.length > 2 ? ', dan $1' : ' dan $1') + '.'
  return 'Level ' + level.nama + ' lulus.' + (j.lulus < l ? ' Batunya naik setelah level sebelumnya juga lulus.' : '')
}

const modulTerbuka = level => level.modul.some(m => !m.tutup) || level.id.slice(-1) > 1
function langkahBerikut(level, terbuka, jalur) {
  for (const m of level.modul) {
    if (m.tutup) return dikunci(terbuka ? m.title : (modulTerbuka(level) ? 'Sisa petak ' : 'Petak ') + JALUR[jalur].nama, jalur)
    if (!m.baca) return { teks: 'Baca ' + m.title + '.', tombol: 'Buka modulnya', url: m.slug + '.html' }
    if (!m.kuis) return {
      teks: m.skor == null ? 'Kerjakan kuis ' + m.title + ', minimal ' + AMBANG.kuis + ' dari 10.'
        : 'Ulangi kuis ' + m.title + '. Nilaimu ' + m.skor + ', perlu ' + AMBANG.kuis + '.',
      tombol: 'Kerjakan kuis', url: m.slug + '.html#kuis'
    }
  }
  if (!terbuka) return dikunci('Ujian ' + level.nama, jalur)
  if (!level.ujianLulus) return {
    teks: level.ujian == null ? 'Semua modulnya sudah kamu kuasai. Kerjakan ujian teori ' + level.nama + '.'
      : 'Ulangi ujian teori ' + level.nama + '. Nilaimu ' + level.ujian + ', perlu ' + AMBANG.ujian + '.',
    tombol: 'Kerjakan teori', url: 'ujian.html?level=' + level.id
  }
  return {
    teks: level.praktik == null ? 'Tinggal ujian praktik ' + level.nama + '.'
      : 'Lanjutkan ujian praktik ' + level.nama + '. Sudah benar ' + level.praktik + ' dari ' + SOAL_PRAKTIK + ', perlu ' + AMBANG.praktik + '.',
    tombol: 'Buka praktik', url: PRAKTIK[level.id]
  }
}

export function hitung(state) {
  const jalur = Object.fromEntries(Object.keys(JALUR).map(j => [j, hitungJalur(state, j)]))
  const semua = Object.values(jalur)
  return { jalur, cincin: semua.filter(j => j.tahap === 4).length, kuasai: semua.reduce((n, j) => n + j.kuasai.length, 0), menit: semua.reduce((n, j) => n + j.kuasai.reduce((a, m) => a + m.minutes, 0), 0) }
}

// Kurva belajar yang sama dengan sumber/bangun.py: x 60..960, y dalam bidang setinggi 440.
export const kurvaY = x => 400 - 330 / (1 + Math.exp(-(x - 500) / 125))
export const titikKurva = maju => { const x = 60 + 900 * maju; return { x: x / 10, y: kurvaY(x) / 4.4 } }
