import { STORAGE_KEY, PAGES, QUIZZES } from './catalog.js'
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
  function best(id, score) {
    const exam = id === null
    const previous = exam ? state.exam : state.quiz[id] ?? null
    const saved = Number.isInteger(score) && score >= 0 && score <= (exam ? 100 : 10)
      && score > (previous ?? -1) && (exam || QUIZZES.some(q => q.id === id))
    if (saved) {
      const next = getState()
      if (exam) next.exam = score
      else next.quiz[id] = score
      save(next)
    }
    return { saved, previous, isNewBest: saved && previous !== null }
  }
  return {
    getState,
    setDone(slug, done) {
      if (!PAGES.some(p => p.slug === slug) || Boolean(state.done[slug]) === done) return
      save({ ...state, done: { ...state.done, [slug]: done } })
    },
    setLast(slug) {
      if (slug !== state.last && PAGES.some(p => p.slug === slug)) save({ ...state, last: slug })
    },
    setQuizBest: (id, score) => best(id ?? '', score),
    setExamBest: score => best(null, score),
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
    subscribe(fn) {
      listeners.add(fn)
      return () => listeners.delete(fn)
    }
  }
}

let storage
try { storage = globalThis.window?.localStorage } catch { /* mode privat */ }
export const store = createStore(storage)
