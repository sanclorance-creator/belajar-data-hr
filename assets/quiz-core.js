export function shuffle(array, rng = Math.random) {
  const copy = [...array]
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1))
    ;[copy[i], copy[j]] = [copy[j], copy[i]]
  }
  return copy
}

const susun = (q, urutan) => ({ ...q, urutan, options: urutan.map(i => q.options[i]), answer: urutan.indexOf(q.answer) })
export const prepareQuestion = (q, rng) => susun(q, shuffle(q.options.map((_, i) => i), rng))

// Susun ulang kuis yang belum selesai: soal dan urutan pilihannya sama seperti waktu ditinggal.
// soal = [[idSoal, [urutan pilihan]], ...]. Hasilnya null kalau ada soal yang sudah tidak ada atau sudah berubah.
export function pulihkanSoal(questions, soal) {
  const round = soal.map(([id, urutan]) => {
    const q = questions.find(q => q.id === id)
    return q && urutan.length === q.options.length && q.options.every((_, i) => urutan.includes(i)) ? susun(q, urutan) : null
  })
  return round.length && round.every(Boolean) ? round : null
}

export function sampleExam(allQuestions, count = 30, perQuizMax = 2, rng = Math.random) {
  const seen = new Set()
  const counts = new Map()
  const selected = []
  const reserve = []
  for (const question of shuffle(allQuestions, rng)) {
    if (seen.has(question.id)) continue
    seen.add(question.id)
    const n = counts.get(question.quiz) ?? 0
    if (n < perQuizMax) selected.push(question)
    else reserve.push(question)
    counts.set(question.quiz, n + 1)
  }
  return shuffle(selected.concat(reserve).slice(0, count), rng)
}

// Kuis modul: 10 dari 30. Yang terakhir salah didahulukan (paling banyak 4), lalu yang belum pernah keluar, lalu yang paling lama tidak keluar.
// catatan = { idSoal: [benar 0/1, giliran] }
export function pilihKuis(questions, catatan = {}, count = 10, rng = Math.random) {
  const acak = shuffle(questions, rng)
  const salah = acak.filter(q => catatan[q.id]?.[0] === 0).slice(0, 4)
  const sisa = acak.filter(q => !salah.includes(q)).sort((a, b) => (catatan[a.id]?.[1] ?? 0) - (catatan[b.id]?.[1] ?? 0))
  return shuffle(salah.concat(sisa).slice(0, count), rng)
}

export function ringkasKuis(questions, catatan = {}) {
  const c = questions.map(q => catatan[q.id]).filter(Boolean)
  return { keluar: c.length, salah: c.filter(x => x[0] === 0).length }
}

export function scorePractice(answers) {
  return { correct: answers.filter(a => a.correct).length, total: answers.length }
}

export function percent(correct, total) {
  return total ? Math.round(correct * 100 / total) : 0
}

export function messageFor(correct, total, mode = 'practice') {
  const pct = percent(correct, total)
  if (mode === 'level') {
    if (pct === 100) return 'Lulus, semuanya benar.'
    if (pct >= 70) return 'Lulus. Buka lagi modul dari soal yang masih salah supaya makin kuat.'
    return 'Belum lulus. Lihat soal yang salah, baca lagi modulnya, lalu coba lagi.'
  }
  if (mode === 'exam') {
    if (pct >= 90) return 'Mantap, pemahamanmu sudah menyeluruh.'
    if (pct >= 70) return 'Bagus. Buka lagi modul dari soal yang masih salah.'
    if (pct >= 50) return 'Lumayan. Ulangi kuis per modul yang banyak salahnya, lalu coba ujian lagi.'
    return 'Tidak apa-apa. Kerjakan dulu kuis per modul, lalu coba ujian lagi.'
  }
  if (pct >= 90) return 'Mantap, kamu sudah menguasai modul ini.'
  if (pct >= 70) return 'Lulus. Cek lagi pembahasan soal yang masih salah.'
  if (pct >= 50) return 'Sedikit lagi. Baca ulang bagian yang terkait, lalu coba lagi.'
  return 'Tidak apa-apa. Baca lagi modulnya pelan-pelan, lalu coba lagi.'
}

export function parseInline(text) {
  return text.split(/`([^`]+)`/).map((value, i) => ({
    type: i % 2 ? 'code' : 'text', value
  })).filter(part => part.value)
}
