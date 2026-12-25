// Lab SQL: menjalankan query di browser dengan sql.js (SQLite versi WebAssembly) memakai latihan/kantor.db.
// Mesinnya jalan di assets/sql/pekerja.js, dan baru diunduh saat tombol Jalankan pertama kali ditekan.
import { BERKAS } from './catalog.js'

const MAKS = 50
const BATAS = 20 // detik. Query terberat di materi selesai kurang dari satu detik.
// kantor = database kecil dari materi, toko = toko online (8 MB, diunduh sekali saat pertama dipakai)
const DATA = {
  kantor: { file: 'latihan/kantor.db', tabel: 'karyawan, departemen, rekrutmen, survei, data_kotor', contoh: 'karyawan', syarat: 'ON d.departemen = k.departemen' },
  toko: { file: 'latihan/toko-online.db', tabel: 'pelanggan, pesanan, item_pesanan, produk, kota, iklan_harian, sesi', contoh: 'pesanan', syarat: 'ON i.pesanan_id = p.pesanan_id' }
}
const PUTUS = 'Belum bisa jalan, karena bagian ini perlu diunduh dulu dan internetnya sedang putus. Sambungkan, lalu coba lagi.'
const isiData = {}
function unduh(db) {
  isiData[db] ??= fetch(BERKAS[DATA[db].file]).then(r => {
    if (!r.ok) throw new Error('Databasenya gagal dimuat. Muat ulang halaman ini, lalu coba lagi.')
    return r.arrayBuffer()
  }).then(b => new Uint8Array(b)).catch(e => { delete isiData[db]; throw e instanceof TypeError ? new Error(PUTUS) : e })
  return isiData[db]
}

let pekerja // { w, punya: database yang sudah dikirim ke sana, gagal: penolak query yang sedang jalan }
function matikan(alasan) {
  const { w, gagal } = pekerja ?? {}
  pekerja = undefined
  w?.terminate()
  gagal?.(new Error(alasan))
}
// Halaman yang disimpan browser untuk tombol kembali tidak boleh membawa mesin yang masih jalan.
addEventListener('pagehide', () => matikan('Dihentikan karena halamannya ditinggal. Jalankan lagi kalau masih perlu.'))

let antrean = Promise.resolve()
function jalankan(sql, nama, simpan, saatMulai) {
  const kerja = async () => {
    const isi = await unduh(nama)
    pekerja ??= { w: new Worker(BERKAS['assets/sql/pekerja.js']), punya: new Set() }
    const ini = pekerja
    if (!ini.punya.has(nama)) { ini.w.postMessage({ nama, isi }); ini.punya.add(nama) }
    let batas
    try {
      return await new Promise((ok, gagal) => {
        ini.gagal = gagal
        ini.w.onerror = () => matikan(PUTUS)
        ini.w.onmessage = ({ data: d }) => {
          if (d.mulai) { batas = setTimeout(() => matikan(terlaluLama(sql, nama)), BATAS * 1000); saatMulai?.() }
          else if (d.putus) matikan(PUTUS)
          else if (d.galat) gagal(Object.assign(new Error(d.galat), { sqlite: true }))
          else ok(d.hasil)
        }
        ini.w.postMessage({ nama, sql, simpan })
      })
    } finally { clearTimeout(batas); ini.gagal = undefined }
  }
  const hasil = antrean.then(kerja)
  antrean = hasil.catch(() => {})
  return hasil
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

// Penyebab paling umum query yang tidak selesai-selesai atau angkanya berlipat: dua tabel digabung tanpa syarat.
const polos = sql => sql.replace(/--[^\n]*|\/\*[\s\S]*?\*\//g, ' ').replace(/'(?:[^']|'')*'/g, "''")
function tanpaSyarat(sql, db) {
  const q = polos(sql)
  const { tabel, syarat } = DATA[db]
  const nama = tabel.split(', ')
  const kata = pola => (q.match(pola) ?? []).length
  if (kata(/\bJOIN\b/gi) - kata(/\b(?:CROSS|NATURAL)\s+(?:\w+\s+){0,2}?JOIN\b/gi) > kata(/\b(?:ON|USING)\b/gi))
    for (const [, x, sisa] of q.matchAll(/\bJOIN\s+["`]?(\w+)["`]?([\s\S]*?)(?=\bJOIN\b|\bWHERE\b|\bGROUP\b|\bORDER\b|\bLIMIT\b|\bHAVING\b|\bUNION\b|[;)]|$)/gi))
      if (nama.includes(x.toLowerCase()) && !/\b(?:ON|USING)\b/i.test(sisa))
        return `JOIN ${x} belum punya ON, jadi tiap baris dipasangkan dengan semua baris di tabel ${x}. Tambahkan syaratnya, misalnya ${syarat}.`
  const dari = /\bFROM\s+([^()]*?)(?=\bWHERE\b|\bGROUP\b|\bORDER\b|\bLIMIT\b|\bJOIN\b|\bUNION\b|[;)]|$)/i.exec(q)?.[1].split(',').map(x => x.trim().split(/\s+/)[0].toLowerCase()) ?? []
  if (dari.length > 1 && dari.every(x => nama.includes(x)) && !/\w+\.\w+\s*=\s*\w+\.\w+/.test(q))
    return `Tabel ${dari.join(' dan ')} dipisah koma tanpa syarat, jadi semua barisnya saling dipasangkan. Ganti dengan JOIN, lalu tulis syaratnya, misalnya ${syarat}.`
  return ''
}
const terlaluLama = (sql, db) => `Dihentikan setelah ${BATAS} detik. ` + (tanpaSyarat(sql, db) || (/\bRECURSIVE\b/i.test(sql)
  ? 'Bagian RECURSIVE-nya tidak pernah berhenti. Beri batas di SELECT yang kedua, misalnya WHERE n < 12.'
  : 'Query-nya terlalu berat untuk dijalankan di browser. Saring dulu datanya dengan WHERE, lalu coba lagi.'))

// Kebiasaan dari MySQL, SQL Server, dan PostgreSQL yang namanya lain di SQLite.
const waktu = pola => `strftime('${pola}', kolom)`
const GANTI = {
  YEAR: waktu('%Y') + ". Hasilnya teks, jadi bandingkan dengan '2026', bukan 2026", MONTH: waktu('%m') + ", hasilnya '01' sampai '12'", DAY: waktu('%d'), HOUR: waktu('%H'), MINUTE: waktu('%M'),
  WEEKDAY: waktu('%w') + ', 0 berarti Minggu', DAYOFWEEK: waktu('%w') + ', 0 berarti Minggu', DAYNAME: waktu('%w') + ', 0 berarti Minggu', MONTHNAME: waktu('%m'),
  DATE_FORMAT: waktu('%Y-%m'), TO_CHAR: waktu('%Y-%m'), DATE_TRUNC: "strftime('%Y-%m-01', kolom)", TO_DATE: 'date(kolom)', STR_TO_DATE: 'date(kolom)',
  NOW: "datetime('now')", GETDATE: "datetime('now')", SYSDATE: "datetime('now')", CURDATE: "date('now')",
  DATEDIFF: 'julianday(tanggal_akhir) - julianday(tanggal_awal)', DATE_ADD: "date(kolom, '+7 days')", DATE_SUB: "date(kolom, '-7 days')", DATEADD: "date(kolom, '+7 days')",
  NVL: 'COALESCE(kolom, 0)', LEN: 'LENGTH(kolom)', CHAR_LENGTH: 'LENGTH(kolom)', LEFT: 'substr(kolom, 1, 3)', RIGHT: 'substr(kolom, -3)', CONVERT: 'CAST(kolom AS INTEGER)',
  GREATEST: 'MAX(a, b)', LEAST: 'MIN(a, b)', RAND: 'RANDOM()', REGEXP: "LIKE '%kata%'"
}
function kebiasaan(sql, db) {
  const q = polos(sql)
  const { tabel, contoh } = DATA[db]
  if (/^\s*SHOW\b/i.test(q)) return `Perintah SHOW tidak ada di SQLite. Tabel di sini: ${tabel}.`
  if (/^\s*DESC(?:RIBE)?\b/i.test(q)) return `Perintah DESCRIBE tidak ada di SQLite. Untuk melihat isi dan kolomnya, jalankan SELECT * FROM ${contoh} LIMIT 5.`
  if (/^\s*SELECT\s+(?:DISTINCT\s+)?TOP\b/i.test(q)) return 'TOP hanya ada di SQL Server. Di SQLite, tulis LIMIT 5 di baris paling akhir.'
  if (/\bISNULL\s*\(/i.test(q)) return 'SQLite tidak punya fungsi ISNULL. Gantinya COALESCE(kolom, 0).'
  if (/\bEXTRACT\s*\(/i.test(q)) return `SQLite tidak punya EXTRACT. Gantinya ${waktu('%Y')} untuk tahun, atau ${waktu('%m')} untuk bulan.`
  if (/\bTIMESTAMPDIFF\s*\(/i.test(q)) return `SQLite tidak punya TIMESTAMPDIFF. Gantinya ${GANTI.DATEDIFF}, hasilnya dalam hari.`
  if (/\bINTERVAL\b/i.test(q)) return "INTERVAL tidak ada di SQLite. Untuk menambah hari, tulis date(kolom, '+7 days')."
  if (/\bILIKE\b/i.test(q)) return 'ILIKE tidak ada di SQLite. Pakai LIKE saja, karena di sini LIKE sudah mengabaikan huruf besar dan kecil.'
  if (/\w::\s*\w/.test(q)) return 'Tanda :: hanya ada di PostgreSQL. Gantinya CAST(kolom AS INTEGER).'
  if (/,\s*FROM\b/i.test(q)) return 'Ada koma tepat sebelum FROM. Hapus komanya.'
  return ''
}

function petunjuk(pesan, db, sql) {
  let m
  if (/[‘’“”]/.test(sql)) return "Tanda kutipnya miring, biasanya karena disalin dari Word atau WhatsApp. Ketik ulang jadi kutip lurus: 'Selesai'."
  if ((m = /no such function: (.+)/.exec(pesan))) {
    const ganti = GANTI[m[1].toUpperCase()]
    return `SQLite tidak punya fungsi ${m[1]}.` + (ganti ? ` Gantinya ${ganti}.` : '')
  }
  if ((m = /near "(.+?)": syntax error/.exec(pesan))) return kebiasaan(sql, db) || `Ada yang salah tulis di sekitar "${m[1]}". Biasanya koma yang kurang atau berlebih, kata kunci salah eja, atau urutan klausa tertukar.`
  if ((m = /no such column: (.+)/.exec(pesan))) return kebiasaan(sql, db) || `Kolom "${m[1]}" tidak ditemukan. Cek ejaannya, dan ingat: teks harus diapit kutip satu, misalnya 'Aktif'.`
  if ((m = /no such table: (.+)/.exec(pesan))) return `Tabel "${m[1]}" tidak ada. Pilihannya: ${DATA[db].tabel}.`
  if (/incomplete input/.test(pesan)) return 'Query-nya belum selesai. Cek kurung atau kutip yang belum ditutup.'
  if ((m = /ambiguous column name: (.+)/.exec(pesan))) return `Kolom "${m[1]}" ada di dua tabel. Tulis nama tabelnya juga, misalnya k.${m[1]}.`
  if (/misuse of aggregate/.test(pesan)) return 'Fungsi seperti COUNT atau AVG tidak boleh dipakai di WHERE. Untuk menyaring hasil ringkasan, pakai HAVING.'
  if ((m = /UNIQUE constraint failed: (.+)/.exec(pesan))) return `Ditolak: nilai di ${m[1]} sudah dipakai baris lain. Kunci harus unik.`
  if ((m = /CHECK constraint failed: ?(.*)/.exec(pesan))) return `Ditolak oleh aturan CHECK (${m[1]}).`
  if ((m = /NOT NULL constraint failed: (.+)/.exec(pesan))) return `Ditolak: kolom ${m[1]} wajib diisi.`
  if (/FOREIGN KEY constraint failed/.test(pesan)) return 'Ditolak oleh foreign key: baris yang dirujuk tidak ada, atau masih dirujuk tabel lain.'
  if (/unrecognized token/.test(pesan)) return kebiasaan(sql, db) || 'Ada karakter yang tidak dikenali. Cek tanda kutip yang belum ditutup.'
  return pesan
}

function buat(tag, kelas, teks) {
  const el = document.createElement(tag)
  if (kelas) el.className = kelas
  if (teks != null) el.textContent = teks
  return el
}

// Hasil EXPLAIN QUERY PLAN: cukup kolom terakhir, sisanya nomor internal yang beda tiap versi SQLite.
const ringkas = h => h.kolom.join() === 'id,parent,notused,detail' ? { ...h, kolom: ['rencana kerja'], baris: h.baris.map(b => [b[3]]) } : h

function gambar({ kolom, baris, jumlah, waktu }) {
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
  return [bungkus, buat('p', 'lab__jumlah', jumlah.toLocaleString('id-ID') + ' baris' + (jumlah > MAKS ? ', ditampilkan ' + MAKS + ' teratas' : '') + ', ' + (waktu < 1 ? 'kurang dari 1' : Math.round(waktu)) + ' milidetik')]
}

const sama = v => typeof v === 'number' ? String(Math.round(v * 100) / 100) : String(v)
export function periksa(hasil, kunci) {
  if (hasil.kolom.length !== kunci.kolom.length) return `Belum. Jawabannya berisi ${kunci.kolom.length} kolom, punyamu ${hasil.kolom.length}.`
  if (hasil.jumlah !== kunci.baris.length) return `Belum. Jawabannya ${kunci.baris.length} baris, punyamu ${hasil.jumlah.toLocaleString('id-ID')}. Cek lagi saringannya.`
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
  const simpanan = 'coba-bdh:lab:' + document.body.dataset.page + ':' + (soal || bebas || no)
  const kotak = buat('textarea', 'lab__ketik')
  kotak.spellcheck = false
  kotak.autocapitalize = 'off'
  kotak.setAttribute('autocorrect', 'off')
  kotak.setAttribute('aria-label', soal ? 'Tulis query untuk soal ' + soal : 'Query SQL, bisa diubah')
  if (soal) kotak.placeholder = 'SELECT ...'
  kotak.value = awal
  if (bebas) try { kotak.value = localStorage.getItem(simpanan) || awal } catch { /* mode privat */ }
  if (soal) try { kotak.value = localStorage.getItem(simpanan) ?? awal } catch { /* mode privat */ }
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
  const ulang = buat('button', 'lab__ulang', soal && !awal ? 'Kosongkan' : 'Kembalikan contoh')
  ulang.type = 'button'
  const info = buat('span', 'lab__info', matchMedia('(pointer: fine)').matches ? 'atau Ctrl + Enter' : '')
  info.setAttribute('role', 'status')
  const henti = buat('button', 'btn btn--ghost btn--sm', 'Hentikan')
  henti.type = 'button'
  henti.hidden = true
  henti.onclick = () => matikan('Dihentikan. Ubah query-nya, lalu jalankan lagi.')
  bar.append(tombol, henti, info, ulang)
  wadah.after(bar)
  hasil.setAttribute('aria-live', 'polite')
  const contoh = [...hasil.childNodes]
  // Query yang tersimpan sudah diubah dari contohnya, jadi hasil contohnya tidak cocok lagi.
  if (soal && kotak.value !== awal) hasil.replaceChildren()
  ulang.onclick = () => {
    kotak.value = awal
    if (soal || bebas) try { localStorage.removeItem(simpanan) } catch { /* mode privat */ }
    hasil.replaceChildren(...contoh)
    segarkan()
    kotak.focus()
  }
  async function kerja() {
    if (tombol.disabled) return
    const sql = kotak.value
    if (!sql.trim()) { kotak.focus(); return hasil.replaceChildren(buat('p', 'lab__pesan', 'Tulis query-nya dulu.')) }
    tombol.disabled = true
    info.textContent = isiData[db] ? '' : db === 'toko' ? 'Mengunduh database toko, 8 MB, sekali saja...' : 'Menyiapkan database...'
    let lama
    const saatMulai = () => {
      info.textContent = ''
      lama = setTimeout(() => {
        henti.hidden = false
        info.classList.add('is-panjang')
        hasil.classList.add('is-usang')
        info.textContent = 'Masih menghitung, berhenti sendiri di detik ke-' + BATAS + '. ' + tanpaSyarat(sql, db)
      }, 2500)
    }
    try {
      const h = ringkas(await jalankan(sql, db, Math.max(MAKS, kunci?.baris.length ?? 0), saatMulai))
      const isi = gambar(h)
      if (kunci) {
        const salah = periksa(h, ringkas(kunci))
        isi.unshift(buat('p', 'lab__pesan ' + (salah ? 'is-belum' : 'is-benar'), salah ? salah + ' ' + tanpaSyarat(sql, db) : 'Benar. Hasilnya sama dengan kunci.'))
        lab.dispatchEvent(new CustomEvent('coba-bdh:cek', { bubbles: true, detail: { benar: !salah } }))
      }
      hasil.replaceChildren(...isi)
    } catch (e) { hasil.replaceChildren(buat('p', 'lab__pesan is-galat', e.sqlite ? petunjuk(e.message, db, sql) : e.message)) }
    finally {
      clearTimeout(lama)
      henti.hidden = true
      tombol.disabled = false
      info.textContent = ''
      info.classList.remove('is-panjang')
      hasil.classList.remove('is-usang')
    }
  }
  tombol.onclick = kerja
  kotak.addEventListener('keydown', e => {
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); kerja() }
  })
  segarkan()
  document.fonts?.ready.then(segarkan)
  addEventListener('resize', segarkan, { passive: true })
})
