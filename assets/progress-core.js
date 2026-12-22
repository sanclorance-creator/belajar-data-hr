import { PAGES, QUIZZES, V1 } from './catalog.js'

const alphabet = '0123456789ABCDEFGHJKMNPQRSTVWXYZ'
const valid = (n, max) => Number.isInteger(n) && n >= 0 && n <= max

export function emptyState() {
  return { v: 1, done: {}, quiz: {}, exam: null, last: null, updated: new Date().toISOString() }
}

export function normalizeState(x) {
  const s = emptyState()
  for (const { slug } of PAGES) {
    if (x?.done?.[slug] === true) s.done[slug] = true
    if (x?.last === slug) s.last = slug
  }
  for (const { id } of QUIZZES) {
    const score = x?.quiz?.[id]
    if (valid(score, 10)) s.quiz[id] = score
  }
  if (valid(x?.exam, 100)) s.exam = x.exam
  if (typeof x?.updated === 'string' && Number.isFinite(Date.parse(x.updated)))
    s.updated = new Date(x.updated).toISOString()
  return s
}

export function mergeStates(a, b) {
  const s = normalizeState(a)
  const other = normalizeState(b)
  Object.assign(s.done, other.done)
  for (const [id, score] of Object.entries(other.quiz))
    s.quiz[id] = Math.max(s.quiz[id] ?? -1, score)
  if (other.exam !== null) s.exam = Math.max(s.exam ?? -1, other.exam)
  s.last ??= other.last
  return s
}

export function diffCount(before, after) {
  const a = normalizeState(before)
  const b = normalizeState(after)
  return {
    pages: Object.keys(b.done).filter(k => !a.done[k]).length,
    quizzes: Object.keys(b.quiz).filter(k => b.quiz[k] > (a.quiz[k] ?? -1)).length,
    exam: b.exam !== null && b.exam > (a.exam ?? -1)
  }
}

const bits = (n, width) => n.toString(2).padStart(width, '0')
function checksum(payload) {
  let crc = 0
  for (const bit of payload) {
    const feedback = (crc >> 13) ^ Number(bit)
    crc = ((crc << 1) & 0x3fff) ^ (feedback ? 0x2805 : 0)
  }
  return bits(crc, 14)
}

// Tata letak kode: versi (4 bit), 1 bit per halaman, 4 bit per kuis, ujian (7 bit), cadangan, checksum (14 bit).
// v1 = 24 karakter (sebelum ada jalur SQL & Python), v2 = 32 karakter.
const LAYOUT = {
  1: { chars: 24, pages: PAGES.slice(0, V1.pages), quizzes: QUIZZES.slice(0, V1.quizzes) },
  2: { chars: 32, pages: PAGES, quizzes: QUIZZES }
}
const spare = ({ chars, pages, quizzes }) => chars * 5 - 14 - (4 + pages.length + quizzes.length * 4 + 7)

export function encodeProgress(state) {
  const s = normalizeState(state)
  const layout = LAYOUT[2]
  let payload = '0010'
  for (const { slug } of layout.pages) payload += s.done[slug] ? '1' : '0'
  for (const { id } of layout.quizzes) payload += bits((s.quiz[id] ?? -1) + 1, 4)
  payload += bits((s.exam ?? -1) + 1, 7) + '0'.repeat(spare(layout))
  const code = (payload + checksum(payload)).match(/.{5}/g).map(b => alphabet[parseInt(b, 2)]).join('')
  return code.match(/.{4}/g).join('-')
}

export function normalizeCode(input) {
  return String(input ?? '').toUpperCase().replace(/[\s._\u2010-\u2015\u2212-]/g, '').replace(/O/g, '0').replace(/[IL]/g, '1')
}

export function decodeProgress(input) {
  const code = [...normalizeCode(input)]
  const fail = error => ({ ok: false, error })
  const invalid = fail('Kode tidak valid. Cek lagi, mungkin ada huruf yang salah ketik.')
  if (!code.length) return fail('Kode masih kosong.')
  const layout = Object.values(LAYOUT).find(l => l.chars === code.length)
  if (!layout) return fail('Kode harus 32 huruf/angka tanpa tanda hubung (kode lama: 24). Yang kamu masukkan: ' + code.length + '.')
  let data = ''
  for (const c of code) {
    if (c === 'U') return fail('Huruf "U" tidak dipakai di Kunci Progres. Mungkin maksudnya "V"?')
    if (!alphabet.includes(c)) return fail('Ada karakter yang tidak dikenal: "' + c + '". Kode hanya berisi huruf dan angka.')
    data += bits(alphabet.indexOf(c), 5)
  }
  if (checksum(data.slice(0, -14)) !== data.slice(-14)) return invalid
  let pos = 0
  function read(width) {
    const value = parseInt(data.slice(pos, pos + width), 2)
    pos += width
    return value
  }
  const version = read(4)
  if (LAYOUT[version] !== layout) return fail('Kode ini dibuat versi website yang berbeda (versi ' + version + ') dan belum bisa dibaca.')
  const state = emptyState()
  for (const { slug } of layout.pages) if (read(1)) state.done[slug] = true
  for (const { id } of layout.quizzes) {
    const score = read(4) - 1
    if (score > 10) return invalid
    if (score >= 0) state.quiz[id] = score
  }
  const exam = read(7) - 1
  if (exam > 100 || read(spare(layout))) return invalid
  if (exam >= 0) state.exam = exam
  return { ok: true, state }
}
