// Menghitung posisi belajar dari progres yang tersimpan. Tanpa DOM, jadi mudah diuji.
import { PAGES, QUIZZES, JALUR, LEVEL, TAHAP, AMBANG, PRAKTIK, SOAL_PRAKTIK, BUKA } from './catalog.js'

const kuisDari = new Map(QUIZZES.map(q => [q.slug, q.id]))
export const LANGKAH = 32 // 4 level x (3 modul dibaca + 3 kuis lulus + ujian teori + ujian praktik)
// Di situs jualan hanya level sampai BUKA yang ada halamannya. Setelah itu langkah berikutnya menuju penawarannya.
const dikunci = level => ({ dikunci: true, teks: 'Level ' + level + ' ada di versi lengkap.', tombol: 'Lihat versi lengkap', url: 'index.html#lengkap' })

export function hitungJalur(state, jalur) {
  const levels = LEVEL.map((nama, i) => {
    const modul = PAGES.filter(p => p.jalur === jalur && p.level === i + 1).map(p => {
      const skor = state.quiz[kuisDari.get(p.slug)] ?? null
      const baca = !!state.done[p.slug]
      const kuis = skor != null && skor >= AMBANG.kuis
      return { ...p, skor, baca, kuis, kuasai: baca && kuis }
    })
    const id = jalur + '-l' + (i + 1)
    const ujian = state.level?.[id] ?? null
    const ujianLulus = ujian != null && ujian >= AMBANG.ujian
    const praktik = state.praktik?.[id] ?? null
    const praktikLulus = praktik != null && praktik >= AMBANG.praktik
    const langkah = modul.reduce((n, m) => n + m.baca + m.kuis, 0) + ujianLulus + praktikLulus
    return { nama, id, modul, ujian, ujianLulus, praktik, praktikLulus, langkah, lulus: ujianLulus && praktikLulus && modul.every(m => m.kuasai) }
  })
  // Tahap batu = jumlah level yang lulus berurutan dari bawah.
  let tahap = 0
  while (tahap < 4 && levels[tahap].lulus) tahap++
  const langkah = levels.reduce((n, l) => n + l.langkah, 0)
  const kini = levels[Math.min(tahap, 3)]
  const berikut = tahap === 4 ? null : tahap >= BUKA ? dikunci(LEVEL[tahap]) : langkahBerikut(kini)
  return {
    jalur, levels, tahap, langkah, maju: langkah / LANGKAH, kini, berikut,
    namaLevel: LEVEL[Math.min(tahap, 3)], namaTahap: TAHAP[tahap][0],
    target: tahap >= 3 ? null : LEVEL[tahap + 1],
    bisa: levels.flatMap(l => l.modul.filter(m => m.kuasai).flatMap(m => m.bisa)),
    kuasai: levels.flatMap(l => l.modul.filter(m => m.kuasai))
  }
}

// Jalur tambahan (Power BI): hanya modul dan kuis, tanpa batu dan tanpa ujian level.
export function hitungBonus(state, jalur) {
  const modul = PAGES.filter(p => p.jalur === jalur).map(p => {
    const skor = state.quiz[kuisDari.get(p.slug)] ?? null
    const baca = !!state.done[p.slug]
    const kuis = skor != null && skor >= AMBANG.kuis
    return { ...p, skor, baca, kuis, kuasai: baca && kuis }
  })
  const kini = modul.find(m => !m.kuasai)
  return { jalur, modul, kuasai: modul.filter(m => m.kuasai), kini, berikut: kini ? { teks: (kini.baca ? 'Kerjakan kuis ' : 'Baca ') + kini.title + '.', url: kini.slug + '.html' + (kini.baca ? '#kuis' : '') } : null }
}

// Kalimat penutup setelah satu ujian lulus: apa lagi yang dibutuhkan supaya levelnya lulus. id = 'da-l1' dan seterusnya.
export function yangKurang(state, id) {
  const [kode, l] = id.split('-l')
  const j = hitungJalur(state, kode)
  const level = j.levels[l - 1]
  const modul = level.modul.filter(m => !m.kuasai).length
  const kurang = [!level.ujianLulus && 'ujian teori', !level.praktikLulus && 'ujian praktik', modul && modul + ' modul yang belum kamu kuasai'].filter(Boolean)
  if (kurang.length) return 'Supaya level ' + level.nama + ' lulus, tinggal ' + kurang.join(', ').replace(/, ([^,]*)$/, kurang.length > 2 ? ', dan $1' : ' dan $1') + '.'
  return 'Level ' + level.nama + ' lulus.' + (j.tahap < l ? ' Batunya naik setelah level sebelumnya juga lulus.' : '')
}

function langkahBerikut(level) {
  for (const m of level.modul) {
    if (!m.baca) return { teks: 'Baca ' + m.title + '.', tombol: 'Buka modulnya', url: m.slug + '.html' }
    if (!m.kuis) return {
      teks: m.skor == null ? 'Kerjakan kuis ' + m.title + ', minimal ' + AMBANG.kuis + ' dari 10.'
        : 'Ulangi kuis ' + m.title + '. Nilaimu ' + m.skor + ', perlu ' + AMBANG.kuis + '.',
      tombol: 'Kerjakan kuis', url: m.slug + '.html#kuis'
    }
  }
  if (!level.ujianLulus) return {
    teks: level.ujian == null ? 'Tiga modulnya sudah kamu kuasai. Kerjakan ujian teori ' + level.nama + '.'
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
