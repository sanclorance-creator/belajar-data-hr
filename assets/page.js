import { decodeProgress } from './progress-core.js'
import { store } from './store.js'
import { PAGES, QUIZZES, TRACKS, DISPLAY_ORDER } from './catalog.js'

const byId = id => document.getElementById(id)
const slug = document.body.dataset.page
const mark = byId('mark-done')
const home = byId('home-progress')
const copyButton = byId('sync-copy')
const copyLabel = copyButton?.textContent
let copyTimer

function element(tag, text = '', cls = '') {
  const el = document.createElement(tag)
  el.textContent = text
  el.className = cls
  return el
}

function renderProgress(state, stats) {
  const dl = element('dl', '', 'stats')
  for (const [label, value] of Object.entries(stats)) {
    const item = element('div', '', 'stats__item')
    item.append(element('dt', label), element('dd', value))
    dl.append(item)
  }
  byId('progress-summary').replaceChildren(dl)
  const wrap = element('div', '', 'table-wrap')
  const table = element('table', '', 'progress-table')
  const header = table.createTHead().insertRow()
  const labels = ['Kode', 'Modul', 'Status baca', 'Skor kuis terbaik']
  for (const label of labels) {
    const th = element('th', label)
    th.scope = 'col'
    header.append(th)
  }
  const body = table.createTBody()
  for (const { slug, title, code, track } of DISPLAY_ORDER.map(s => PAGES.find(p => p.slug === s))) {
    const row = body.insertRow()
    const done = !!state.done[slug]
    row.classList.toggle('is-done', done)
    row.dataset.jalur = track
    const link = element('a', title)
    link.href = slug + '.html'
    const quiz = QUIZZES.find(q => q.slug === slug)
    const score = quiz && state.quiz[quiz.id]
    const cells = labels.map(label => {
      const cell = row.insertCell()
      cell.dataset.label = label
      return cell
    })
    cells[0].textContent = code
    cells[1].append(link)
    cells[2].textContent = done ? 'Selesai' : 'Belum'
    cells[2].className = done ? 'is-done' : 'is-empty'
    cells[3].textContent = !quiz ? 'Tidak ada kuis' : score == null ? '–' : score + '/10'
    if (quiz && score == null) cells[3].className = 'is-empty'
  }
  wrap.append(table)
  byId('progress-list').replaceChildren(wrap)
  const output = byId('sync-code')
  output.replaceChildren()
  for (const [i, group] of store.exportCode().split('-').entries()) {
    if (i) output.append('-', element('wbr'))
    output.append(group)
  }
}

function update(state) {
  const pages = Object.keys(state.done).length
  const summary = pages + ' dari ' + PAGES.length + ' halaman selesai'
  const scores = Object.values(state.quiz)
  const count = scores.length
  const average = count ? (scores.reduce((a, b) => a + b, 0) / count).toFixed(1) + '/10' : '–'
  const exam = state.exam == null ? '–' : state.exam + '%'
  if (byId('nav-progress')) byId('nav-progress').textContent = summary
  const trackNames = new Map([...Object.entries(TRACKS).map(([k, v]) => [k, 'Jalur ' + v]), ['all', 'Semua halaman']])
  for (const el of document.querySelectorAll('[data-count-for]')) {
    const track = el.dataset.countFor
    const modules = track === 'all' ? PAGES : PAGES.filter(p => p.track === track)
    const total = modules.length
    const done = modules.filter(p => state.done[p.slug]).length
    el.textContent = done + '/' + total
    el.style.setProperty('--done', total ? String(done / total) : '0')
    el.dataset.done = String(done)
    const name = trackNames.get(track) ?? track
    el.setAttribute('role', 'img')
    el.setAttribute('aria-label', name + ': ' + done + ' dari ' + total + ' modul selesai')
    el.classList.toggle('is-complete', total > 0 && done === total)
  }
  for (const el of document.querySelectorAll('.side-nav__link[data-slug], .module-card[data-slug]'))
    el.classList.toggle('is-done', !!state.done[el.dataset.slug])
  for (const el of document.querySelectorAll('.module-card__status[data-status-for]')) {
    const key = el.dataset.statusFor
    const score = state.quiz[QUIZZES.find(q => q.slug === key)?.id]
    el.textContent = [state.done[key] && 'Selesai', score != null && 'kuis ' + score + '/10'].filter(Boolean).join(', ')
  }
  if (mark) {
    mark.setAttribute('aria-pressed', String(!!state.done[slug]))
    mark.textContent = state.done[slug] ? 'Sudah selesai' : 'Tandai selesai'
    if (state.done[slug]) {
      const check = element('span', ' ✓')
      check.setAttribute('aria-hidden', 'true')
      mark.append(check)
    }
  }
  if (slug === 'home') {
    const last = PAGES.find(p => p.slug === state.last)
    const link = byId('continue-link')
    link.hidden = !last
    if (last) {
      link.href = last.slug + '.html'
      byId('continue-label').textContent = 'ke ' + last.title
      const gambar = document.querySelector('.module-card[data-slug="' + last.slug + '"] svg')
      const bingkai = byId('gbr-lanjut')
      if (gambar && bingkai && bingkai.dataset.slug !== last.slug) {
        bingkai.dataset.slug = last.slug
        bingkai.dataset.jalur = last.track
        bingkai.replaceChildren(gambar.cloneNode(true))
      }
    }
    const parts = [summary]
    if (count) parts.push(count + ' kuis dikerjakan', 'rata-rata ' + average)
    if (state.exam != null) parts.push('ujian terbaik ' + exam)
    home.textContent = pages || count || state.exam != null ? parts.join(', ') : 'Belum ada halaman yang ditandai selesai di perangkat ini.'
  }
  if (slug === 'progres') renderProgress(state, {
    'Halaman selesai': pages + '/' + PAGES.length,
    'Kuis dikerjakan': count + '/' + QUIZZES.length,
    'Rata-rata kuis': average,
    'Ujian terbaik': exam
  })
}

function message(text, ok = true, el = byId('sync-msg')) {
  el.classList.toggle('is-ok', ok)
  el.classList.toggle('is-error', !ok)
  el.textContent = text
}

async function copy() {
  const code = store.exportCode()
  try {
    await navigator.clipboard.writeText(code)
  } catch {
    const field = element('textarea', code)
    field.readOnly = true
    field.style.cssText = 'position:fixed; top:-9999px; left:-9999px'
    document.body.append(field)
    field.select()
    field.setSelectionRange(0, code.length)
    let copied = false
    try { copied = document.execCommand('copy') } catch {}
    field.remove()
    copyButton.focus({ preventScroll: true })
    if (!copied) return message('Gagal menyalin. Salin kode secara manual.', false)
  }
  clearTimeout(copyTimer)
  copyButton.textContent = 'Tersalin'
  copyTimer = setTimeout(() => { copyButton.textContent = copyLabel }, 1800)
  message('Kode disalin.')
}

if (PAGES.some(p => p.slug === slug)) {
  store.setLast(slug)
  if (mark) mark.onclick = () => store.setDone(slug, !store.getState().done[slug])
}
if (slug === 'progres') {
  byId('sync-copy').onclick = copy
  for (const mode of ['merge', 'replace']) {
    byId('sync-' + mode).onclick = () => {
      const input = byId('sync-input')
      if (mode === 'replace') {
        const decoded = decodeProgress(input.value)
        if (!decoded.ok) return message(decoded.error, false)
      }
      if (mode === 'replace' && !confirm('Ganti progres di perangkat ini dengan isi kode? Progres lama di perangkat ini akan hilang.')) return
      const { ok, diff, error } = store.importCode(input.value, mode)
      if (!ok) return message(error, false)
      input.value = ''
      if (mode === 'replace') return message('Progres di perangkat ini sudah diganti dengan isi kode.')
      if (!diff.pages && !diff.quizzes && !diff.exam)
        return message('Kode valid. Tidak ada progres baru: perangkat ini sudah sama atau lebih lengkap.')
      message('Berhasil digabung: ' + diff.pages + ' halaman dan ' + diff.quizzes + ' skor kuis bertambah.' +
        (diff.exam ? ' Skor ujian meningkat.' : ''))
    }
  }
  byId('progress-reset').onclick = () => {
    if (!confirm('Hapus semua progres di perangkat ini?')) return
    store.reset()
    message('Progres di perangkat ini sudah dihapus.', true, byId('reset-msg') ?? byId('sync-msg'))
  }
}
update(store.getState())
store.subscribe(update)
if (/^https?:$/.test(location.protocol) && 'serviceWorker' in navigator)
  Promise.resolve().then(() => navigator.serviceWorker.register('sw.js')).catch(() => {})
