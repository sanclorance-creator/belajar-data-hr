// Mesin SQL di proses terpisah. Halamannya tetap bisa dipakai walaupun query-nya berat, dan query yang tidak selesai-selesai bisa dihentikan.
importScripts('sql-wasm.js')
const mesin = initSqlJs({ locateFile: f => f })
mesin.catch(() => {}) // gagalnya dilaporkan saat ada query
const data = {}

async function jalankan({ nama, sql, simpan }) {
  const SQL = await mesin.catch(() => { throw Object.assign(new Error('mesin gagal dimuat'), { putus: true }) })
  // Data asli tidak pernah berubah: tiap query memakai salinan baru.
  const db = new SQL.Database(data[nama])
  try {
    db.run('PRAGMA foreign_keys = ON')
    postMessage({ mulai: true })
    // Jalankan satu per satu supaya hasil SELECT terakhir tetap terbaca walaupun barisnya nol.
    let hasil = { kolom: [], baris: [], jumlah: 0 }
    const mulai = performance.now()
    for (const st of db.iterateStatements(sql)) {
      const kolom = st.getColumnNames()
      const baris = []
      let jumlah = 0
      // Semua baris dihitung, tapi yang dibawa ke halaman hanya secukupnya. Jutaan baris bisa menghabiskan memori.
      while (st.step()) if (++jumlah <= simpan) baris.push(st.get())
      if (kolom.length) hasil = { kolom, baris, jumlah }
    }
    hasil.waktu = performance.now() - mulai
    return hasil
  } finally { db.close() }
}

onmessage = async ({ data: pesan }) => {
  if (pesan.isi) { data[pesan.nama] = pesan.isi; return }
  try { postMessage({ hasil: await jalankan(pesan) }) }
  catch (e) { postMessage(e.putus ? { putus: true } : { galat: e.message || String(e) }) }
}
