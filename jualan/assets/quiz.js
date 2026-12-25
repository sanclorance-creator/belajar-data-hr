import { store } from './store.js'
import { PAGES, QUIZZES, JALUR, UJIAN, AMBANG, BERKAS, PRAKTIK, DEMO } from './catalog.js'
import { BUKA, SEMUA } from './akses.js'
import { yangKurang } from './level.js'
import { prepareQuestion, pulihkanSoal, sampleExam, pilihKuis, ringkasKuis, scorePractice, percent, messageFor, parseInline } from './quiz-core.js'

// Rumus panjang turun baris setelah koma atau kurung buka, bukan di tengah kata.
function kode(teks) {
  const el = document.createElement('code')
  if (teks.length < 23) { el.className = 'utuh'; el.textContent = teks; return el }
  teks.split(/(?<=[,(|])(?=\S)(?<!\d,(?=\d))/).forEach((b, i) => el.append(...(i ? [document.createElement('wbr'), b] : [b])))
  return el
}

function node(tag, cls, text = '') {
  const el = document.createElement(tag)
  el.className = cls
  el.textContent = text
  return el
}

function inline(tag, cls, text) {
  const el = node(tag, cls)
  for (const { type, value } of parseInline(text))
    el.append(type === 'code' ? kode(value) : value)
  return el
}

function button(cls, label, action, variant = 'primary') {
  const el = node('button', 'btn btn--' + variant + ' quiz__' + cls, label)
  el.type = 'button'
  el.onclick = action
  return el
}

function focus(el) {
  el.tabIndex = -1
  el.focus({ preventScroll: true })
}

function reveal(section, el) {
  const { top } = el.getBoundingClientRect()
  if (top < 0 || top > innerHeight * 0.6) {
    const behavior = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'
    section.scrollIntoView({ block: 'start', behavior })
  }
}

// Bank soal ujian dimuat terpisah supaya halamannya ringan.
const petakDari = new Map(QUIZZES.map(q => [q.id, PAGES.find(p => p.slug === q.slug).jalur]))
const bankPetak = {}
const muatPetak = j => bankPetak[j] ??= fetch(BERKAS['assets/bank-' + j + '.json']).then(r => { if (!r.ok) throw new Error(r.status); return r.json() }).catch(e => { delete bankPetak[j]; throw e })
const muatBank = async kuis => Object.assign({}, ...await Promise.all([...new Set(kuis.map(q => petakDari.get(q.id)))].map(muatPetak)))

// Catatan soal yang pernah keluar, supaya kuis berikutnya memilih soal lain dan mengulang yang salah.
const KELUAR = 'coba-bdh:kuis'
const bacaKeluar = () => { try { return JSON.parse(localStorage.getItem(KELUAR)) ?? {} } catch { return {} } }
function catatKeluar(id, answers) {
  const semua = bacaKeluar()
  const c = semua[id] ??= {}
  const giliran = Math.max(0, ...Object.values(c).map(x => x[1])) + 1
  for (const { q, correct } of answers) c[q.id] = [Number(correct), giliran]
  try { localStorage.setItem(KELUAR, JSON.stringify(semua)) } catch { /* mode privat: kuis berikutnya tetap acak */ }
}

// Kuis yang sedang dikerjakan, supaya tidak hilang kalau halamannya dimuat ulang atau tertutup.
// { idKuis: { s: soal dan urutan pilihannya, j: jawaban, n: banyak soal yang sudah dilewati, w: 1 kalau latihan ulang yang salah } }
const JALAN = 'coba-bdh:jalan'
const bacaJalan = () => { try { return JSON.parse(localStorage.getItem(JALAN)) ?? {} } catch { return {} } }
function catatJalan(id, isi) {
  const semua = bacaJalan()
  if (isi) semua[id] = isi
  else delete semua[id]
  try { localStorage.setItem(JALAN, JSON.stringify(semua)) } catch { /* mode privat: kuisnya hanya ada di halaman ini */ }
}
function sahJalan(c) {
  return Array.isArray(c?.s) && Array.isArray(c.j) && c.s.every(x => Array.isArray(x) && Array.isArray(x[1])) && c.j.length > 0 && c.j.length <= c.s.length && c.j.every(x => x >= 0 && x < 4) && c.n >= 0 && c.n <= c.j.length && c.n < c.s.length
}

// Setelah soalnya berganti, letak tombol ikut bergeser. Klik kedua di tempat yang sama dari klik ganda diabaikan,
// supaya tidak menjawab soal berikutnya atau menekan tautan yang kebetulan ada di bawah kursor. Klik dari papan ketik (detail 0) tetap jalan.
let jeda = 0
let letak = [0, 0]
document.addEventListener('click', event => {
  if (!event.detail) return
  if (performance.now() < jeda && Math.hypot(event.clientX - letak[0], event.clientY - letak[1]) < 48) {
    event.preventDefault()
    event.stopImmediatePropagation()
  } else letak = [event.clientX, event.clientY]
}, true)

let active
function init(section) {
  const mount = section.querySelector('.quiz__mount')
  const mode = section.dataset.mode
  const data = section.querySelector('.quiz__data')
  let { id, questions } = data ? JSON.parse(data.textContent) : { id: section.dataset.quizId }
  // 'practice' = kuis modul, 'level' = ujian naik level, 'exam' = ujian akhir
  const level = mode === 'level'
  const exam = mode === 'exam' || level
  const intro = node('div', 'quiz__intro')
  const best = node('p', 'quiz__best')
  function update(state) {
    const score = level ? state.level[id] : exam ? state.exam : state.quiz[id]
    best.textContent = score == null ? 'Belum pernah dikerjakan.' : 'Nilai terbaikmu ' + (mode === 'exam' ? score + '%' : score + ' dari 10')
  }
  update(store.getState())
  const unsubscribe = store.subscribe(update)
  intro.append(node('p', '', mode === 'exam' ? 'Tiga puluh soal acak dari semua petak, paling banyak dua dari tiap modul. Pembahasannya muncul di akhir.'
    : level ? 'Sepuluh soal acak dari ' + modulLevel(...id.split('-l')).reduce((n, m) => n + QUIZZES.find(q => q.id === m).soal, 0) + ' soal di level ini. Pembahasannya muncul di akhir. Benar minimal ' + AMBANG.ujian + ' untuk lulus.'
      : 'Sepuluh soal dari ' + questions.length + '. Tiap diulang soalnya berganti, dan yang pernah salah muncul lagi. Benar minimal ' + AMBANG.kuis + ' supaya modul ini dihitung kamu kuasai.'), best)
  if (!exam) {
    const { keluar, salah } = ringkasKuis(questions, bacaKeluar()[id])
    if (keluar) intro.append(node('p', 'quiz__keluar', keluar + ' dari ' + questions.length + ' soal sudah pernah keluar' + (salah ? ', ' + salah + ' terakhir dijawab salah.' : '.')))
  }
  let lama = bacaJalan()[id]
  if (!sahJalan(lama) || (questions && !pulihkanSoal(questions, lama.s))) lama = null
  if (lama) intro.append(node('p', 'quiz__keluar', 'Masih ada yang belum selesai: ' + lama.j.length + ' dari ' + lama.s.length + ' soal sudah kamu jawab.'))
  // Soal ujian diunduh dulu, soal kuis modul sudah ada di halamannya.
  const siapkan = lanjut => async event => {
    const tombol = event.currentTarget
    if (!questions) {
      const label = tombol.textContent
      tombol.disabled = true
      tombol.textContent = 'Menyiapkan soal'
      try {
        const [jalur, l] = id.split('-l')
        const pakai = QUIZZES.filter(q => level ? modulLevel(jalur, Number(l)).includes(q.id) : JALUR[q.id.slice(0, 2)])
        const bank = await muatBank(pakai)
        questions = pakai.flatMap(q => (bank[q.id] ?? []).map(x => ({ ...x, quiz: q.id })))
      } catch {
        tombol.disabled = false
        tombol.textContent = label
        best.textContent = 'Soalnya gagal dimuat. Cek koneksi, lalu coba lagi.'
        return
      }
    }
    unsubscribe()
    start(null, lanjut && lama)
  }
  const mulai = button('start', lama ? 'Lanjutkan' : exam ? 'Mulai ujian' : 'Mulai kuis', siapkan(true))
  const aksi = node('div', 'quiz__mulai')
  aksi.append(mulai)
  if (lama) aksi.append(button('baru', 'Mulai dari awal', siapkan(false), 'ghost'))
  mount.replaceChildren(intro, aksi)

  // wrong = soal yang tadi salah, untuk latihan ulang. lama = catatan kuis yang belum selesai.
  function start(wrong, lama) {
    const pulih = lama && pulihkanSoal(questions, lama.s)
    if (pulih) wrong = lama.w ? pulih : null
    const round = pulih || (level ? sampleExam(questions, 10, Math.ceil(10 / new Set(questions.map(q => q.quiz)).size)) : exam ? sampleExam(questions, Number(section.dataset.count) || 30, 2) : wrong ?? pilihKuis(questions, bacaKeluar()[id]))
      .map(q => prepareQuestion(q))
    const jawaban = pulih ? lama.j.slice() : [] // termasuk soal yang sudah dipilih tapi belum dilewati
    const answers = pulih ? jawaban.slice(0, lama.n).map((choice, i) => ({ q: round[i], choice, correct: choice === round[i].answer })) : []
    const catat = () => catatJalan(id, { s: round.map(q => [q.id, q.urutan]), j: jawaban, n: answers.length, ...(wrong && { w: 1 }) })
    if (!pulih) catatJalan(id)
    const note = node('p', 'quiz__note', 'Latihan ulang: skor tidak disimpan.')
    const head = node('div', 'quiz__head')
    const count = node('span', 'quiz__count')
    const bar = node('div', 'quiz__bar')
    const fill = node('div', 'quiz__bar-fill')
    bar.append(fill)
    head.append(count, bar)
    mount.replaceChildren(head)
    if (wrong) mount.prepend(note)
    function show() {
      active = section
      jeda = performance.now() + 500
      const index = answers.length
      const q = round[index]
      count.textContent = 'Soal ' + (index + 1) + ' dari ' + round.length
      fill.style.width = percent(index + 1, round.length) + '%'
      const feedback = node('div', 'quiz__feedback')
      feedback.setAttribute('role', 'status')
      feedback.hidden = true
      const title = inline('p', 'quiz__question', q.q)
      const list = node('ol', 'quiz__options')
      let choice
      const last = index + 1 === round.length
      const next = button('next', last ? 'Lihat hasil' : 'Soal berikutnya', () => {
        answers.push({ q, choice, correct: choice === q.answer })
        if (last) return result()
        catat()
        show()
      })
      next.disabled = true
      const options = q.options.map((text, i) => {
        const li = node('li', '')
        const option = node('button', 'quiz__option')
        option.type = 'button'
        option.setAttribute('aria-pressed', 'false')
        option.append(node('span', 'quiz__letter', 'ABCD'[i]), inline('span', 'quiz__text', text))
        option.onclick = () => choose(i)
        li.append(option)
        list.append(li)
        return option
      })
      function choose(i) {
        choice = i
        jawaban[index] = i
        catat()
        next.disabled = false
        options.forEach((option, j) => {
          option.setAttribute('aria-pressed', String(i === j))
          if (exam) option.classList.toggle('is-selected', i === j)
          else {
            option.disabled = true
            if (j === q.answer) option.classList.add('is-correct')
            else if (i === j) option.classList.add('is-wrong')
          }
        })
        if (exam) return
        const correct = i === q.answer
        feedback.classList.add(correct ? 'is-correct' : 'is-wrong')
        feedback.append(node('strong', 'quiz__verdict', correct ? 'Benar' : 'Belum tepat'),
          inline('p', 'quiz__explain', q.explain))
        feedback.hidden = false
      }
      while (head.nextSibling) head.nextSibling.remove()
      mount.append(title, list, feedback, next)
      if (jawaban[index] != null) choose(jawaban[index])
      focus(title)
      reveal(section, head)
    }

    function result() {
      active = null
      jeda = performance.now() + 500
      catatJalan(id)
      const { correct, total } = scorePractice(answers)
      const pct = percent(correct, total)
      if (!exam) catatKeluar(id, answers)
      const record = wrong ? null : level ? store.setLevelBest(id, correct) : exam ? store.setExamBest(pct) : store.setQuizBest(id, correct)
      const box = node('div', 'quiz__result')
      const score = node('p', 'quiz__score', mode === 'exam' ? pct + '%' : correct + '/' + total)
      box.append(score)
      if (mode === 'exam') box.append(node('p', 'quiz__score-detail', correct + ' dari ' + total + ' soal benar'))
      box.append(node('p', 'quiz__message', messageFor(correct, total, mode)))
      if (record?.isNewBest) box.append(node('p', 'quiz__new-best', 'Rekor baru!'))
      if (level && correct >= AMBANG.ujian) box.append(node('p', 'quiz__kurang', yangKurang(store.getState(), id)))
      if (wrong) box.append(note)
      else if (!exam) {
        const { keluar } = ringkasKuis(questions, bacaKeluar()[id])
        if (keluar < questions.length) box.append(node('p', 'quiz__keluar', 'Masih ada ' + (questions.length - keluar) + ' soal yang belum pernah keluar. Ulangi kuis untuk mencobanya.'))
      }
      const review = node('ol', 'quiz__review')
      for (const { q, choice, correct } of answers) {
        const item = node('li', 'quiz__review-item ' + (correct ? 'is-correct' : 'is-wrong'))
        const module = QUIZZES.find(m => m.id === q.quiz)
        const label = ['Soal ' + (review.childElementCount + 1)]
        if (exam && module) label.push(module.title)
        label.push(correct ? 'Benar' : 'Belum tepat')
        item.append(node('p', 'quiz__review-head', label.join(', ')),
          inline('p', 'quiz__review-q', q.q),
          inline('p', 'quiz__review-ans', 'Jawabanmu: ' + q.options[choice]))
        if (!correct) item.append(inline('p', 'quiz__review-ans quiz__review-ans--correct',
          'Jawaban benar: ' + q.options[q.answer]))
        item.append(inline('p', 'quiz__explain', q.explain))
        review.append(item)
      }
      const actions = node('div', 'quiz__actions')
      actions.append(button('retry', exam ? 'Ulangi ujian' : 'Ulangi kuis', () => start()))
      if (!exam && correct < total) actions.append(button('retry-wrong', 'Ulangi yang salah',
        () => start(answers.filter(a => !a.correct).map(a => a.q)), 'ghost'))
      const link = node('a', 'btn btn--ghost', level ? 'Buka praktiknya' : 'Lihat progres')
      link.href = level ? PRAKTIK[id] : 'progres.html'
      actions.append(link)
      box.append(actions, node('h3', 'quiz__review-title', 'Pembahasan'), review)
      mount.replaceChildren(box)
      focus(score)
      reveal(section, box)
    }
    show()
  }
}

const modulLevel = (jalur, level) => PAGES.filter(p => p.jalur === jalur && p.level === Number(level)).map(p => QUIZZES.find(q => q.slug === p.slug).id)

// ujian.html?level=sq-l2 membuka ujian naik level, tanpa parameter membuka ujian akhir.
// Yang terbuka hanya ujian level dari batu yang dimiliki. Ujian akhir memakai semua petak, jadi butuh sepuluh batu.
const cocok = /^([a-z]{2})-l([1-4])$/.exec(new URLSearchParams(location.search).get('level') ?? '')
const pilihan = UJIAN.includes(cocok?.[0]) ? cocok : null
if (document.body.dataset.page === 'ujian' && (pilihan ? pilihan[2] > BUKA[pilihan[1]] : DEMO || !SEMUA)) {
  document.querySelector('section.quiz').parentElement.remove()
  if (pilihan) document.getElementById('uj-ket').textContent = 'Ujian ' + JALUR[pilihan[1]].nama + ' ' + JALUR[pilihan[1]].level[pilihan[2] - 1] + ' terbuka dengan batu ' + JALUR[pilihan[1]].nama + '. Yang bisa dikerjakan sekarang ada di bawah.'
  else if (!DEMO) document.getElementById('uj-ket').textContent = 'Ujian akhir mengambil soal dari semua petak, jadi baru terbuka setelah sepuluh batunya lengkap. Ujian level dari batumu ada di bawah.'
} else if (document.body.dataset.page === 'ujian' && pilihan) {
  const [id, jalur, l] = pilihan
  const { level } = JALUR[jalur]
  const nama = JALUR[jalur].nama + ' ' + level[l - 1]
  const section = document.querySelector('section.quiz')
  section.dataset.quizId = id
  section.dataset.mode = 'level'
  document.body.dataset.jalur = jalur
  document.title = 'Teori ' + nama + ' | Belajar Data & HR'
  document.getElementById('uj-judul').textContent = 'Teori ' + nama
  document.getElementById('uj-ket').textContent = l < level.length ? 'Bagian teori. Lulus ini, lulus praktiknya, dan kuasai semua modulnya, lalu kamu naik ke ' + level[l] + '.' : 'Bagian teori dari ujian terakhir ' + JALUR[jalur].nama + '. Setelah praktiknya juga lulus, batunya jadi cincin.'
  section.querySelector('.quiz__title').textContent = 'Sepuluh soal'
  document.getElementById('uj-pilih').remove()
}
document.querySelectorAll('section.quiz').forEach(init)
document.addEventListener('keydown', event => {
  const section = active
  const { body } = document
  if (!section || event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey ||
      event.shiftKey || event.repeat || body.classList.contains('is-drawer-open') ||
      document.querySelector('dialog[open]') ||
      (event.target !== body && !section.contains(event.target)) ||
      event.target.closest('input, textarea, select, [contenteditable]')) return
  if (event.key === 'Enter' && event.target.closest('a, button, summary, input, textarea, select')) return
  const i = event.key.length === 1 ? '1234ABCD'.indexOf(event.key.toUpperCase()) : -1
  const target = event.key === 'Enter' ? section.querySelector('.quiz__next:enabled') :
    i >= 0 ? section.querySelectorAll('.quiz__option')[i % 4] : null
  if (target && !target.disabled) {
    event.preventDefault()
    target.click()
  }
})
