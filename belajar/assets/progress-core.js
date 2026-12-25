import { PAGES, QUIZZES, UJIAN, PROYEK, V1, V2, V3 } from './catalog.js'

const alphabet = '0123456789ABCDEFGHJKMNPQRSTVWXYZ'
const valid = (n, max) => Number.isInteger(n) && n >= 0 && n <= max

export function emptyState() {
  return { v: 1, done: {}, quiz: {}, level: {}, praktik: {}, proyek: {}, exam: null, last: null, updated: new Date().toISOString() }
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
  for (const id of UJIAN) {
    const score = x?.level?.[id]
    if (valid(score, 10)) s.level[id] = score
    const p = x?.praktik?.[id]
    if (valid(p, 8)) s.praktik[id] = p
  }
  for (const { id } of PROYEK) if (x?.proyek?.[id] === true) s.proyek[id] = true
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
  for (const [id, score] of Object.entries(other.level))
    s.level[id] = Math.max(s.level[id] ?? -1, score)
  for (const [id, score] of Object.entries(other.praktik))
    s.praktik[id] = Math.max(s.praktik[id] ?? -1, score)
  Object.assign(s.proyek, other.proyek)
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
    levels: ['level', 'praktik'].reduce((n, j) => n + Object.keys(b[j]).filter(k => b[j][k] > (a[j][k] ?? -1)).length, 0),
    proyek: Object.keys(b.proyek).filter(k => !a.proyek[k]).length,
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

// Tata letak kode: versi (4 bit), 1 bit per halaman, 4 bit per kuis, ujian akhir (7 bit), 4 bit per ujian teori, 4 bit per ujian praktik, 1 bit per proyek, cadangan, checksum (14 bit).
// Versi 4 dan 5 menyediakan tempat tetap (TEMPAT). Yang belum terpakai berisi nol, jadi modul baru bisa ditambah di akhir tanpa mengubah panjang kodenya.
// v1 = 24 karakter, v2 = 32 karakter (ada SQL & Python), v3 = 68 karakter (48 modul dan 16 ujian naik level), v4 = 100 karakter (praktik, proyek, Power BI), v5 = 188 karakter (sepuluh petak).
const isi = (daftar, tempat) => Array.from({ length: tempat }, (_, i) => daftar[i] ?? null)
const LAYOUT = {
  1: { chars: 24, pages: PAGES.slice(0, V1.pages), quizzes: QUIZZES.slice(0, V1.quizzes), levels: [] },
  2: { chars: 32, pages: PAGES.slice(0, V2.pages), quizzes: QUIZZES.slice(0, V2.quizzes), levels: [] },
  3: { chars: 68, pages: PAGES.slice(0, V3.pages), quizzes: QUIZZES.slice(0, V3.quizzes), levels: UJIAN.slice(0, V3.levels) },
  4: { chars: 100, pages: isi(PAGES, 62), quizzes: isi(QUIZZES, 60), levels: isi(UJIAN, 20), praktik: isi(UJIAN, 20), proyek: isi(PROYEK, 13) },
  5: { chars: 188, pages: isi(PAGES, 110), quizzes: isi(QUIZZES, 108), levels: isi(UJIAN, 44), praktik: isi(UJIAN, 44), proyek: isi(PROYEK, 20) }
}
const spare = ({ chars, pages, quizzes, levels, praktik = [], proyek = [] }) => chars * 5 - 14 - (4 + pages.length + (quizzes.length + levels.length + praktik.length) * 4 + proyek.length + 7)

export function encodeProgress(state) {
  const s = normalizeState(state)
  const layout = LAYOUT[5]
  let payload = '0101'
  for (const p of layout.pages) payload += s.done[p?.slug] ? '1' : '0'
  for (const q of layout.quizzes) payload += bits((s.quiz[q?.id] ?? -1) + 1, 4)
  payload += bits((s.exam ?? -1) + 1, 7)
  for (const id of layout.levels) payload += bits((s.level[id] ?? -1) + 1, 4)
  for (const id of layout.praktik) payload += bits((s.praktik[id] ?? -1) + 1, 4)
  for (const x of layout.proyek) payload += s.proyek[x?.id] ? '1' : '0'
  payload += '0'.repeat(spare(layout))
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
  if (!layout) return fail('Kode harus 188 huruf dan angka tanpa tanda hubung (kode lama: 100, 68, 32, atau 24). Yang kamu masukkan: ' + code.length + '.')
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
  // Tempat yang belum dikenal versi situs ini (null) dilewati, bukan ditolak.
  for (const p of layout.pages) if (read(1) && p) state.done[p.slug] = true
  for (const q of layout.quizzes) {
    const score = read(4) - 1
    if (score > 10) return invalid
    if (score >= 0 && q) state.quiz[q.id] = score
  }
  const exam = read(7) - 1
  if (exam > 100) return invalid
  for (const id of layout.levels) {
    const score = read(4) - 1
    if (score > 10) return invalid
    if (score >= 0 && id) state.level[id] = score
  }
  for (const id of layout.praktik ?? []) {
    const score = read(4) - 1
    if (score > 8) return invalid
    if (score >= 0 && id) state.praktik[id] = score
  }
  for (const x of layout.proyek ?? []) if (read(1) && x) state.proyek[x.id] = true
  if (spare(layout) && read(spare(layout))) return invalid
  if (exam >= 0) state.exam = exam
  return { ok: true, state }
}
