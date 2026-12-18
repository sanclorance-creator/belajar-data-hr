import { store } from './store.js'
import { QUIZZES } from './catalog.js'
import { prepareQuestion, sampleExam, scorePractice, percent, messageFor, parseInline } from './quiz-core.js'

function node(tag, cls, text = '') {
  const el = document.createElement(tag)
  el.className = cls
  el.textContent = text
  return el
}

function inline(tag, cls, text) {
  const el = node(tag, cls)
  for (const { type, value } of parseInline(text))
    el.append(type === 'code' ? node('code', '', value) : value)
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

let active
function init(section) {
  const mount = section.querySelector('.quiz__mount')
  const { id, questions } = JSON.parse(section.querySelector('.quiz__data').textContent)
  const exam = section.dataset.mode === 'exam'
  const intro = node('div', 'quiz__intro')
  const best = node('p', 'quiz__best')
  function update(state) {
    const score = exam ? state.exam : state.quiz[id]
    best.textContent = score == null ? 'Belum pernah dikerjakan.' : 'Skor terbaikmu: ' + score + (exam ? '%' : '/10')
  }
  update(store.getState())
  const unsubscribe = store.subscribe(update)
  intro.append(node('p', '', exam ? 'Pilih satu jawaban. Pembahasan muncul setelah ujian selesai.' :
    'Pilih satu jawaban untuk melihat pembahasan tiap soal.'), best)
  mount.replaceChildren(intro, button('start', exam ? 'Mulai ujian' : 'Mulai kuis', () => {
    unsubscribe()
    start()
  }))

  function start(wrong) {
    const bank = exam ? sampleExam(questions, Number(section.dataset.count) || 30, 2) : wrong ?? questions
    const round = bank.map(q => prepareQuestion(q))
    const answers = []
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
        if (last) result()
        else show()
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
      focus(title)
      reveal(section, head)
    }

    function result() {
      active = null
      const { correct, total } = scorePractice(answers)
      const pct = percent(correct, total)
      const record = wrong ? null : exam ? store.setExamBest(pct) : store.setQuizBest(id, correct)
      const box = node('div', 'quiz__result')
      const score = node('p', 'quiz__score', exam ? pct + '%' : correct + '/' + total)
      box.append(score)
      if (exam) box.append(node('p', 'quiz__score-detail', correct + ' dari ' + total + ' soal benar'))
      box.append(node('p', 'quiz__message', messageFor(correct, total, exam ? 'exam' : 'practice')))
      if (record?.isNewBest) box.append(node('p', 'quiz__new-best', 'Rekor baru!'))
      if (wrong) box.append(note)
      const review = node('ol', 'quiz__review')
      for (const { q, choice, correct } of answers) {
        const item = node('li', 'quiz__review-item ' + (correct ? 'is-correct' : 'is-wrong'))
        const module = QUIZZES.find(m => m.id === q.quiz)
        const label = ['Soal ' + (review.childElementCount + 1)]
        if (exam && module) label.push(module.code)
        label.push(correct ? 'Benar' : 'Belum tepat')
        item.append(node('p', 'quiz__review-head', label.join(' · ')),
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
      const link = node('a', 'btn btn--ghost', 'Lihat progres')
      link.href = 'progres.html'
      actions.append(link)
      box.append(actions, node('h3', 'quiz__review-title', 'Pembahasan'), review)
      mount.replaceChildren(box)
      focus(score)
      reveal(section, box)
    }
    show()
  }
}

document.querySelectorAll('section.quiz').forEach(init)
document.addEventListener('keydown', event => {
  const section = active
  const { body } = document
  if (!section || event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey ||
      event.shiftKey || event.repeat || body.classList.contains('is-drawer-open') ||
      body.classList.contains('is-menu-open') ||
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
