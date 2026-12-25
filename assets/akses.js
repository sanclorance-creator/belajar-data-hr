// Batu yang dimiliki pembaca. Di situs lengkap, gerbang menuliskannya di kuki bdh_batu. Ini hanya untuk tampilan: yang menjaga halamannya tetap gerbang.
import { PAGES, JALUR, BUKA as BUKA_SITUS, TERKUNCI as TERKUNCI_SITUS, DEMO } from './catalog.js'

const kuki = DEMO ? null : /(?:^|; )bdh_batu=([a-z.]+)/.exec(globalThis.document?.cookie ?? '')?.[1]
const milik = kuki ? new Set(kuki.split('.')) : null
export const punya = j => !milik || milik.has(j)
export const BATUKU = Object.keys(JALUR).filter(punya)
// true kalau sepuluh batunya lengkap: proyek dan ujian akhir ikut terbuka
export const SEMUA = BATUKU.length === Object.keys(JALUR).length
export const BUKA = SEMUA ? BUKA_SITUS : Object.fromEntries(Object.entries(BUKA_SITUS).map(([j, n]) => [j, punya(j) ? n : 0]))
export const TERKUNCI = SEMUA ? TERKUNCI_SITUS : PAGES.filter(p => p.jalur && !punya(p.jalur)).map(p => p.slug)
// Batu yang dibutuhkan satu alamat, sejalan dengan butuh() di functions/_middleware.js. '' berarti terbuka untuk semua pembeli.
const RUMAH = Object.fromEntries(Object.entries(JALUR).map(([j, v]) => [v.rumah, j]))
export function batuUntuk(alamat) {
  const [f, ekor = ''] = alamat.replace(/^\.?\//, '').split(/[?#](.*)/s)
  const x = /^praktik-([a-z-]+)-\d\.html$/.exec(f) ?? /^lembar-kerja\/lk-([a-z]{2}-\d\d)-/.exec(f) ?? /^latihan\/(python|proyek-sdm)/.exec(f)
  if (f.startsWith('proyek-')) return 'semua'
  if (f.startsWith('praktik-')) return RUMAH[x?.[1]] ?? ''
  if (f.startsWith('lembar-kerja/')) return PAGES.find(p => x && p.slug.startsWith(x[1] + '-'))?.jalur ?? ''
  if (x) return f.includes('statistik') ? 'st' : 'py'
  if (f === 'ujian.html') return JALUR[/^level=([a-z]{2})-l\d/.exec(ekor)?.[1]] ? ekor.slice(6, 8) : ''
  return PAGES.find(p => p.slug + '.html' === f)?.jalur ?? ''
}
export const tertutup = alamat => { const b = batuUntuk(alamat); return b === 'semua' ? !SEMUA : !!b && !punya(b) }
