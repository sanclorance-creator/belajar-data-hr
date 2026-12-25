import { STORAGE_KEY, PAGES, QUIZZES, UJIAN } from './catalog.js'
import { normalizeState, encodeProgress, decodeProgress, mergeStates, diffCount } from './progress-core.js'

export function createStore(storage, { now = () => new Date() } = {}) {
  const listeners = new Set()
  function parse(raw) {
    try { return normalizeState(JSON.parse(raw)) }
    catch { return normalizeState(null) }
  }
  function load() {
    try { return parse(storage?.getItem(STORAGE_KEY)) }
    catch { return normalizeState(null) }
  }
  let state = load()
  const getState = () => normalizeState(state)
  const notify = () => listeners.forEach(fn => fn(getState()))
  if (typeof window !== 'undefined' && storage) {
    window.addEventListener('storage', event => {
      if (event.storageArea && event.storageArea !== storage) return
      if (event.key !== STORAGE_KEY && event.key !== null) return
      state = load()
      notify()
    })
  }
  function save(next) {
    state = normalizeState(next)
    state.updated = now().toISOString()
    try { storage?.setItem(STORAGE_KEY, JSON.stringify(state)) }
    catch { /* State tetap tersedia di memori. */ }
    notify()
  }
  // jenis: 'quiz' (0-10), 'level' (0-10), 'praktik' (0-8), atau 'exam' (0-100). Hanya nilai terbaik yang disimpan.
  function best(jenis, id, score) {
    const exam = jenis === 'exam'
    const previous = exam ? state.exam : state[jenis][id] ?? null
    const dikenal = exam || (jenis === 'quiz' ? QUIZZES.some(q => q.id === id) : UJIAN.includes(id))
    const saved = dikenal && Number.isInteger(score) && score >= 0 && score <= (exam ? 100 : 10) && score > (previous ?? -1)
    if (saved) {
      const next = getState()
      if (exam) next.exam = score
      else next[jenis][id] = score
      save(next)
    }
    return { saved, previous, isNewBest: saved && previous !== null }
  }
  return {
    getState,
    // Baca ulang tanpa memberi kabar: dipakai halaman yang disiapkan lebih dulu atau dibuka lagi lewat tombol kembali.
    segarkan() { state = load(); return getState() },
    setDone(slug, done) {
      if (!PAGES.some(p => p.slug === slug) || Boolean(state.done[slug]) === done) return
      save({ ...state, done: { ...state.done, [slug]: done } })
    },
    setLast(slug) {
      if (slug !== state.last && PAGES.some(p => p.slug === slug)) save({ ...state, last: slug })
    },
    setQuizBest: (id, score) => best('quiz', id, score),
    setLevelBest: (id, score) => best('level', id, score),
    setPraktikBest: (id, score) => best('praktik', id, score),
    setProyek(id) { if (!state.proyek[id]) save({ ...getState(), proyek: { ...state.proyek, [id]: true } }) },
    setExamBest: score => best('exam', null, score),
    exportCode: () => encodeProgress(state),
    importCode(code, mode = 'merge') {
      const result = decodeProgress(code)
      if (!result.ok) return result
      const next = mode === 'replace' ? { ...result.state, last: state.last } : mergeStates(state, result.state)
      const diff = diffCount(state, next)
      save(next)
      return { ok: true, diff }
    },
    reset: () => save(null),
    // false kalau browser menolak menyimpan, misalnya karena data situs diblokir. Progresnya lalu hanya ada di memori halaman ini.
    bisaSimpan() {
      try { storage.setItem(STORAGE_KEY + ':uji', '1'); storage.removeItem(STORAGE_KEY + ':uji'); return true }
      catch { return false }
    },
    subscribe(fn) {
      listeners.add(fn)
      return () => listeners.delete(fn)
    }
  }
}

let storage
try { storage = globalThis.window?.localStorage } catch { /* mode privat */ }
export const store = createStore(storage)
