// Pemeriksa isian angka, teks, dan pilihan. Dipakai ujian praktik dan proyek.
// "1.234.567,89", "1234567.89", "Rp 1,2 juta" tidak: hanya angka biasa. "1.234" bisa berarti dua hal, jadi dua-duanya dicoba.
export function bacaAngka(teks) {
  const t = teks.toLowerCase().replace(/rp\.?/g, '').replace(/[−–]/g, '-').replace(/[\s%]/g, '').replace(/[a-z]+$/, '')
  if (!/^-?[\d.,]*\d[\d.,]*$/.test(t)) return []
  const titik = t.split('.').length - 1
  const koma = t.split(',').length - 1
  const angka = desimal => Number(desimal ? t.split(desimal === ',' ? '.' : ',').join('').replace(desimal, '.') : t.replace(/[.,]/g, ''))
  if (titik && koma) return [angka(t.lastIndexOf(',') > t.lastIndexOf('.') ? ',' : '.')]
  if (titik + koma === 0) return [Number(t)]
  if (titik + koma > 1) return [angka('')]
  const tanda = titik ? '.' : ','
  return /[.,]\d{3}$/.test(t) ? [angka(''), angka(tanda)] : [angka(tanda)]
}
const rapikan = t => String(t).toLowerCase().replace(/[.!]+$/, '').replace(/\s+/g, ' ').trim()

export function nilai(kunci, isi) {
  if (!isi.trim()) return { ok: false, kosong: true }
  if (kunci.t === 'pilih') return { ok: isi === kunci.k }
  if (kunci.t === 'teks') return { ok: kunci.k.some(k => rapikan(k) === rapikan(isi)) }
  const calon = bacaAngka(isi)
  if (!calon.length) return { ok: false, pesan: 'Tulis angkanya saja, misalnya 1.234,5.' }
  const cocok = f => calon.some(x => Math.abs(f(x) - kunci.k) <= kunci.tol + 1e-9)
  if (cocok(x => x)) return { ok: true }
  if (kunci.persen && cocok(x => x * 100)) return { ok: false, pesan: 'Hitunganmu benar, tapi tulis dalam persen: 12,5, bukan 0,125.' }
  if (cocok(x => -x)) return { ok: false, pesan: 'Angkanya sudah benar, tanda plus dan minusnya terbalik.' }
  if (kunci.k && calon.some(x => Math.abs(x / kunci.k - 1) < 0.004)) return { ok: false, pesan: 'Sudah sangat dekat. Bulatkan di langkah terakhir saja, dan jangan memotong desimal di tengah.' }
  return { ok: false }
}
