// Pemeriksa isian angka, teks, dan pilihan. Dipakai ujian praktik dan proyek.
// Menerima "1.234.567,89", "1234567.89", "Rp 1.200", "+12", dan gaya akuntansi "(11,02)" untuk minus. Titik di akhir diabaikan.
// "1.234" bisa berarti dua hal, jadi dua-duanya dicoba.
export function bacaAngka(teks) {
  const t = teks.toLowerCase().replace(/rp\.?/g, '').replace(/[−–]/g, '-').replace(/[\s%]/g, '').replace(/[.,;]+$/, '')
    .replace(/^\(-?(.+)\)([a-z]*)$/, '-$1').replace(/^\+/, '').replace(/[a-z]+$/, '')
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
// Uang boleh ditulis dengan satuannya sendiri ("91,4 juta"). Kalau satuannya lain dari yang diminta kotaknya, disebut apa bedanya.
const UANG = { rupiah: 1, 'ribu rupiah': 1e3, 'juta rupiah': 1e6, 'miliar rupiah': 1e9 }
const AKHIRAN = { ribu: 1e3, rb: 1e3, juta: 1e6, jt: 1e6, miliar: 1e9, milyar: 1e9, m: 1e9 }
const namaUang = n => Object.keys(UANG).find(k => UANG[k] === n)
const rapikan = t => String(t).toLowerCase().replace(/[.!]+$/, '').replace(/\s+/g, ' ').trim()

export function nilai(kunci, isi) {
  if (!isi.trim()) return { ok: false, kosong: true }
  if (kunci.t === 'pilih') return { ok: isi === kunci.k }
  if (kunci.t === 'teks') return { ok: kunci.k.some(k => rapikan(k) === rapikan(isi)) }
  const calon = bacaAngka(isi)
  if (!calon.length) return { ok: false, pesan: 'Tulis angkanya saja, misalnya 1.234,5.' }
  const cocok = f => calon.some(x => Math.abs(f(x) - kunci.k) <= kunci.tol + 1e-9)
  const satuan = UANG[kunci.u]
  const kata = satuan && /([a-z]+)\s*(?:rupiah)?$/.exec(isi.toLowerCase().replace(/[\s.,;)]+$/, ''))?.[1]
  const tertulis = AKHIRAN[kata]
  if (tertulis && cocok(x => x * tertulis / satuan)) return { ok: true }
  // "M" bisa berarti miliar atau million, jadi tidak dipersoalkan.
  if (cocok(x => x)) return tertulis && tertulis !== satuan && kata !== 'm' ? { ok: false, pesan: 'Angkanya cocok, tapi kotak ini dalam ' + kunci.u + ', bukan ' + namaUang(tertulis) + '.' } : { ok: true }
  if (satuan) {
    for (const n of [1e3, 1e6, 1e9]) {
      if (namaUang(satuan / n) && cocok(x => x / n)) return { ok: false, pesan: 'Isianmu dalam ' + namaUang(satuan / n) + ', sedangkan kotak ini dalam ' + kunci.u + '. Bagi dulu ' + n.toLocaleString('id-ID') + '.' }
      if (namaUang(satuan * n) && kunci.k && calon.some(x => Math.abs(x * n / kunci.k - 1) < 0.006)) return { ok: false, pesan: 'Isianmu dalam ' + namaUang(satuan * n) + ', sedangkan kotak ini dalam ' + kunci.u + '. Tulis angka lengkapnya.' }
    }
  }
  if (kunci.persen && cocok(x => x * 100)) return { ok: false, pesan: 'Hitunganmu benar, tapi tulis dalam persen: 12,5, bukan 0,125.' }
  if (cocok(x => -x)) return { ok: false, pesan: 'Angkanya sudah benar, tanda plus dan minusnya terbalik.' }
  if (kunci.k && calon.some(x => Math.abs(x / kunci.k - 1) < 0.004)) return { ok: false, pesan: 'Sudah sangat dekat. Bulatkan di langkah terakhir saja, dan jangan memotong desimal di tengah.' }
  return { ok: false }
}

// Petunjuk pertama dari beberapa kotak, dengan nomor kotaknya
export function saran(hasil) {
  const i = hasil.findIndex(h => h.pesan)
  return i < 0 ? '' : (hasil.length > 1 ? 'Kotak ke-' + (i + 1) + ': ' : '') + hasil[i].pesan
}
