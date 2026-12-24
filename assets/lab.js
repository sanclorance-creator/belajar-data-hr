// Lab SQL: menjalankan query di browser dengan sql.js (SQLite versi WebAssembly) memakai latihan/kantor.db.
// Mesin baru diunduh saat tombol Jalankan pertama kali ditekan. Data asli tidak pernah berubah: tiap query memakai salinan baru.
import { BERKAS } from './catalog.js'

const MAKS = 50
// kantor = database kecil dari materi, toko = toko online (8 MB, diunduh sekali saat pertama dipakai)
const DATA = {
  kantor: { file: 'latihan/kantor.db', tabel: 'karyawan, departemen, rekrutmen, survei, data_kotor' },
  toko: { file: 'latihan/toko-online.db', tabel: 'pelanggan, pesanan, item_pesanan, produk, kota, iklan_harian, sesi' }
}
const mesin = {}
let skrip
function siapkan(db) {
  mesin[db] ??= (async () => {
    await (skrip ??= new Promise((ok, gagal) => {
      const s = document.createElement('script')
      s.src = 'assets/sql/sql-wasm.js'
      s.onload = ok
      s.onerror = () => gagal(new Error('Mesin SQL gagal dimuat. Cek koneksi, lalu coba lagi.'))
      document.head.append(s)
    }).catch(e => { skrip = undefined; throw e }))
    const [SQL, data] = await Promise.all([
      window.initSqlJs({ locateFile: f => 'assets/sql/' + f }),
      fetch(BERKAS[DATA[db].file]).then(r => {
        if (!r.ok) throw new Error('Databasenya gagal dimuat. Cek koneksi, lalu coba lagi.')
        return r.arrayBuffer()
      })
    ])
    return { SQL, data: new Uint8Array(data) }
  })().catch(e => { delete mesin[db]; throw e })
  return mesin[db]
}

const KATA = /(--[^\n]*)|('(?:[^']|'')*'?)|\b(\d+(?:\.\d+)?)\b|\b(SELECT|FROM|WHERE|AND|OR|NOT|IN|BETWEEN|LIKE|IS|NULL|ORDER|GROUP|BY|HAVING|LIMIT|DISTINCT|AS|ASC|DESC|JOIN|LEFT|INNER|ON|USING|CASE|WHEN|THEN|ELSE|END|WITH|OVER|PARTITION|UNION|INTERSECT|EXCEPT|ALL|EXISTS|OFFSET|RECURSIVE|ROWS|RANGE|PRECEDING|FOLLOWING|CURRENT|ROW|UNBOUNDED|CREATE|TABLE|VIEW|INDEX|DROP|INSERT|INTO|VALUES|UPDATE|SET|DELETE|PRIMARY|FOREIGN|KEY|REFERENCES|UNIQUE|CHECK|DEFAULT|TEXT|INTEGER|REAL|CROSS|EXPLAIN|QUERY|PLAN|BEGIN|COMMIT|ROLLBACK|TRANSACTION|ALTER|ADD|COLUMN)\b|\b(COUNT|SUM|AVG|MIN|MAX|ROUND|RANK|ROW_NUMBER|DENSE_RANK|LAG|LEAD|STRFTIME|JULIANDAY|COALESCE|NULLIF|IFNULL|UPPER|LOWER|LENGTH|CAST|TRIM|REPLACE|SUBSTR|INSTR|DATE|NTILE|FIRST_VALUE|LAST_VALUE|PERCENT_RANK|GROUP_CONCAT|ABS|PRINTF)\b(?=\s*\()/gi
function warnai(kode, target) {
  const kelas = ['k-c1', 'k-s1', 'k-mi', 'k-k', 'k-nb']
  let pos = 0
  target.replaceChildren()
  for (const m of kode.matchAll(KATA)) {
    target.append(kode.slice(pos, m.index))
    const s = document.createElement('span')
    s.className = kelas[m.slice(1).findIndex(x => x !== undefined)]
    s.textContent = m[0]
    target.append(s)
    pos = m.index + m[0].length
  }
  target.append(kode.slice(pos) + '\n')
}

function petunjuk(pesan, db) {
  let m
  if ((m = /no such column: (.+)/.exec(pesan))) return `Kolom "${m[1]}" tidak ditemukan. Cek ejaannya, dan ingat: teks harus diapit kutip satu, misalnya 'Aktif'.`
  if ((m = /no such table: (.+)/.exec(pesan))) return `Tabel "${m[1]}" tidak ada. Pilihannya: ${DATA[db].tabel}.`
  if ((m = /near "(.+?)": syntax error/.exec(pesan))) return `Ada yang salah tulis di sekitar "${m[1]}". Biasanya koma yang kurang atau berlebih, kata kunci salah eja, atau urutan klausa tertukar.`
  if (/incomplete input/.test(pesan)) return 'Query-nya belum selesai. Cek kurung atau kutip yang belum ditutup.'
  if ((m = /ambiguous column name: (.+)/.exec(pesan))) return `Kolom "${m[1]}" ada di dua tabel. Tulis nama tabelnya juga, misalnya k.${m[1]}.`
  if (/misuse of aggregate/.test(pesan)) return 'Fungsi seperti COUNT atau AVG tidak boleh dipakai di WHERE. Untuk menyaring hasil ringkasan, pakai HAVING.'
  if ((m = /no such function: (.+)/.exec(pesan))) return `Fungsi ${m[1]} tidak dikenal oleh SQLite.`
  if ((m = /UNIQUE constraint failed: (.+)/.exec(pesan))) return `Ditolak: nilai di ${m[1]} sudah dipakai baris lain. Kunci harus unik.`
  if ((m = /CHECK constraint failed: ?(.*)/.exec(pesan))) return `Ditolak oleh aturan CHECK (${m[1]}).`
  if ((m = /NOT NULL constraint failed: (.+)/.exec(pesan))) return `Ditolak: kolom ${m[1]} wajib diisi.`
  if (/FOREIGN KEY constraint failed/.test(pesan)) return 'Ditolak oleh foreign key: baris yang dirujuk tidak ada, atau masih dirujuk tabel lain.'
  if (/unrecognized token/.test(pesan)) return 'Ada karakter yang tidak dikenali. Cek tanda kutip yang belum ditutup.'
  return pesan
}

async function jalankan(sql, nama) {
  const { SQL, data } = await siapkan(nama)
  const db = new SQL.Database(data)
  try {
    db.run('PRAGMA foreign_keys = ON')
    // Jalankan satu per satu supaya hasil SELECT terakhir tetap terbaca walaupun barisnya nol.
    let hasil = { kolom: [], baris: [] }
    const mulai = performance.now()
    for (const st of db.iterateStatements(sql)) {
      const kolom = st.getColumnNames()
      const baris = []
      while (st.step()) baris.push(st.get())
      if (kolom.length) hasil = { kolom, baris }
    }
    hasil.waktu = performance.now() - mulai
    return hasil
  } finally { db.close() }
}

function buat(tag, kelas, teks) {
  const el = document.createElement(tag)
  if (kelas) el.className = kelas
  if (teks != null) el.textContent = teks
  return el
}

// Hasil EXPLAIN QUERY PLAN: cukup kolom terakhir, sisanya nomor internal yang beda tiap versi SQLite.
const ringkas = h => h.kolom.join() === 'id,parent,notused,detail' ? { ...h, kolom: ['rencana kerja'], baris: h.baris.map(b => [b[3]]) } : h

function gambar({ kolom, baris, waktu }) {
  if (!kolom.length) return [buat('p', 'lab__jumlah', 'Perintah berjalan, tapi tidak menampilkan tabel. Tambahkan SELECT di akhir untuk melihat isinya.')]
  const bungkus = buat('div', 'lab__tabel')
  const t = buat('table')
  const kepala = t.createTHead().insertRow()
  kolom.forEach((k, i) => {
    const angka = baris.length && baris.some(b => typeof b[i] === 'number') && baris.every(b => b[i] == null || typeof b[i] === 'number')
    kepala.append(buat('th', angka ? 'num' : '', k))
  })
  const badan = t.createTBody()
  for (const b of baris.slice(0, MAKS)) {
    const tr = badan.insertRow()
    for (const v of b) {
      const td = tr.insertCell()
      if (v == null) td.append(buat('i', 'kosong', 'NULL'))
      else td.textContent = v
      if (typeof v === 'number') td.className = 'num'
    }
  }
  bungkus.append(t)
  return [bungkus, buat('p', 'lab__jumlah', baris.length + ' baris' + (baris.length > MAKS ? ', ditampilkan ' + MAKS + ' teratas' : '') + ', ' + (waktu < 1 ? 'kurang dari 1' : Math.round(waktu)) + ' milidetik')]
}

const sama = v => typeof v === 'number' ? String(Math.round(v * 100) / 100) : String(v)
export function periksa(hasil, kunci) {
  if (hasil.kolom.length !== kunci.kolom.length) return `Belum. Jawabannya berisi ${kunci.kolom.length} kolom, punyamu ${hasil.kolom.length}.`
  if (hasil.baris.length !== kunci.baris.length) return `Belum. Jawabannya ${kunci.baris.length} baris, punyamu ${hasil.baris.length}. Cek lagi saringannya.`
  const a = hasil.baris.map(b => b.map(sama).join('\u0001'))
  const k = kunci.baris.map(b => b.map(sama).join('\u0001'))
  if (a.every((x, i) => x === k[i])) return ''
  const urut = [...a].sort().every((x, i) => x === [...k].sort()[i])
  if (urut) return kunci.urut ? 'Isinya sudah benar, tinggal urutannya. Cek ORDER BY.' : ''
  return 'Belum. Jumlah baris dan kolomnya sudah pas, tapi ada isinya yang beda. Cek kolom yang dipilih, urutan kolom, dan hitungannya.'
}

document.querySelectorAll('.lab').forEach((lab, no) => {
  const soal = lab.dataset.soal
  const db = lab.dataset.db ?? 'kantor'
  const bebas = lab.dataset.bebas // kotak kosong yang isinya diingat
  const kunci = soal && JSON.parse(lab.querySelector('.lab__kunci').textContent)
  const wadah = lab.querySelector('.lab__kode')
  const cermin = wadah.querySelector('code')
  const hasil = lab.querySelector('.lab__hasil')
  const awal = cermin.textContent.replace(/\n$/, '')
  const simpanan = 'bdh:lab:' + document.body.dataset.page + ':' + (soal || bebas || no)
  const kotak = buat('textarea', 'lab__ketik')
  kotak.spellcheck = false
  kotak.autocapitalize = 'off'
  kotak.setAttribute('autocorrect', 'off')
  kotak.setAttribute('aria-label', soal ? 'Tulis query untuk soal ' + soal : 'Query SQL, bisa diubah')
  if (soal) kotak.placeholder = 'SELECT ...'
  kotak.value = awal
  if (bebas) try { kotak.value = localStorage.getItem(simpanan) || awal } catch { /* mode privat */ }
  if (soal) try { kotak.value = localStorage.getItem(simpanan) || '' } catch { /* mode privat */ }
  const segarkan = () => { warnai(kotak.value, cermin); kotak.style.height = 'auto'; kotak.style.height = kotak.scrollHeight + 'px' }
  wadah.append(kotak)
  wadah.classList.add('is-hidup')
  kotak.addEventListener('input', () => {
    segarkan()
    if (soal || bebas) try { localStorage.setItem(simpanan, kotak.value) } catch { /* mode privat */ }
  })
  const bar = buat('div', 'lab__bar')
  const tombol = buat('button', 'btn btn--primary btn--sm', soal ? 'Jalankan dan cek' : 'Jalankan')
  tombol.type = 'button'
  const ulang = buat('button', 'lab__ulang', soal ? 'Kosongkan' : 'Kembalikan contoh')
  ulang.type = 'button'
  const info = buat('span', 'lab__info', matchMedia('(pointer: fine)').matches ? 'atau Ctrl + Enter' : '')
  bar.append(tombol, info, ulang)
  wadah.after(bar)
  hasil.setAttribute('aria-live', 'polite')
  const contoh = [...hasil.childNodes]
  ulang.onclick = () => {
    kotak.value = awal
    if (soal || bebas) try { localStorage.removeItem(simpanan) } catch { /* mode privat */ }
    hasil.replaceChildren(...contoh)
    segarkan()
    kotak.focus()
  }
  async function kerja() {
    if (!kotak.value.trim()) { kotak.focus(); return hasil.replaceChildren(buat('p', 'lab__pesan', 'Tulis query-nya dulu.')) }
    tombol.disabled = true
    if (!mesin[db]) info.textContent = db === 'toko' ? 'Mengunduh database toko, 8 MB, sekali saja...' : 'Menyiapkan database...'
    try {
      const h = ringkas(await jalankan(kotak.value, db))
      const isi = gambar(h)
      if (kunci) {
        const p = periksa(h, ringkas(kunci))
        isi.unshift(buat('p', 'lab__pesan ' + (p ? 'is-belum' : 'is-benar'), p || 'Benar. Hasilnya sama dengan kunci.'))
        lab.dispatchEvent(new CustomEvent('bdh:cek', { bubbles: true, detail: { benar: !p } }))
      }
      hasil.replaceChildren(...isi)
    } catch (e) { hasil.replaceChildren(buat('p', 'lab__pesan is-galat', petunjuk(e.message || String(e), db))) }
    finally { tombol.disabled = false; info.textContent = '' }
  }
  tombol.onclick = kerja
  kotak.addEventListener('keydown', e => {
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); kerja() }
  })
  segarkan()
  document.fonts?.ready.then(segarkan)
  addEventListener('resize', segarkan, { passive: true })
})
