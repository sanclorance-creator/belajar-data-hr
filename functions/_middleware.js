// Gerbang situs lengkap di Cloudflare Pages. Jalan sebelum file apa pun dikirim: tanpa kode, tidak ada materi yang keluar.
// Situs jualan (folder jualan/) dipasang sebagai proyek sendiri dengan "Root directory" jualan, jadi tidak melewati gerbang ini.
//
// Diisi di pengaturan Cloudflare, tidak pernah ditulis di sini:
//   RAHASIA   wajib. Kalimat sandi pemilik, minimal 20 huruf. Dipakai untuk masuk sebagai pemilik, dan untuk menandatangani kode pembeli.
//             Kalau diganti, semua kode lama ikut mati.
//   DICABUT   boleh kosong. Nama di kode yang tidak boleh masuk lagi, dipisah koma. Contoh: BUDI, ANI-2
//
//   JUALAN    boleh kosong. Alamat situs jualan, kalau bukan https://belajar.santosaacademy.online/
//
// Kode pembeli adalah NAMA-BB-XXXX-XXXX-XXXX-XXXX. BB menyimpan batu mana saja yang dibeli, dan enam belas huruf terakhir adalah tanda tangan
// dari nama dan batunya. Jadi tidak perlu daftar pembeli di server, dan BB yang diubah sendiri langsung ditolak.
const MIN = 20
const UMUR = 60 * 60 * 24 * 365
const ABJAD = '0123456789ABCDEFGHJKMNPQRSTVWXYZ' // tanpa I, L, O, U, supaya tidak tertukar dengan angka
const enc = new TextEncoder()

let simpan // kunci turunan disimpan selama prosesnya hidup, karena menghitungnya sengaja dibuat berat
async function kunciDari(rahasia) {
  if (simpan?.rahasia !== rahasia) {
    const bahan = await crypto.subtle.importKey('raw', enc.encode(rahasia), 'PBKDF2', false, ['deriveKey'])
    const kunci = await crypto.subtle.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt: enc.encode('belajar-data-hr'), iterations: 10000 },
      bahan, { name: 'HMAC', hash: 'SHA-256', length: 256 }, false, ['sign'])
    simpan = { rahasia, kunci }
  }
  return simpan.kunci
}
const tanda = async (kunci, teks) => new Uint8Array(await crypto.subtle.sign('HMAC', kunci, enc.encode(teks)))
const hex = b => [...b].map(x => x.toString(16).padStart(2, '0')).join('')
function sama(a, b) {
  if (a.length !== b.length) return false
  let beda = 0
  for (let i = 0; i < a.length; i++) beda |= a.charCodeAt(i) ^ b.charCodeAt(i)
  return beda === 0
}

const rapikanNama = teks => teks.normalize('NFKD').replace(/\p{M}/gu, '').toUpperCase().replace(/[^A-Z0-9]+/g, '-').slice(0, 24).replace(/^-+|-+$/g, '')

// Urutannya tidak boleh berubah, karena tertulis di kode pembeli. Petak baru hanya boleh ditambah di akhir.
const PETAK = ['da', 'sq', 'py', 'pb', 'st', 'ed', 'hr', 'mk', 'sl', 'ku']
const NAMA = { da: 'Excel', sq: 'SQL', py: 'Python', pb: 'Power BI', st: 'Statistik', ed: 'EDA', hr: 'HR', mk: 'Marketing', sl: 'Sales', ku: 'Keuangan' }
const RUMAH = { excel: 'da', sql: 'sq', python: 'py', 'power-bi': 'pb', statistik: 'st', eda: 'ed', hr: 'hr', marketing: 'mk', sales: 'sl', keuangan: 'ku' }
const PINDAHAN = { 'da-01': 'ed', 'da-08': 'st', 'da-09': 'ed', 'py-07': 'st' } // modul yang pindah petak tetap memakai alamat lamanya
const keBB = batu => { const n = PETAK.reduce((n, j, i) => batu.includes(j) ? n | 1 << i : n, 0); return ABJAD[n >> 5] + ABJAD[n & 31] }
const dariBB = bb => { const n = ABJAD.indexOf(bb[0]) << 5 | ABJAD.indexOf(bb[1]); return PETAK.filter((_, i) => n >> i & 1) }
const urai = L => L.length < 3 ? L.join(' dan ') : L.slice(0, -1).join(', ') + ', dan ' + L.at(-1)

// Batu yang dibutuhkan satu alamat: '' untuk semua pembeli, 'semua' untuk yang sepuluh batunya lengkap, '*' untuk pemilik saja.
// Yang tidak dikenali jatuh ke '*', jadi sumber materi di repo dan file baru tidak pernah terbuka tanpa sengaja.
function butuh(jalan) {
  const f = jalan.slice(1)
  const modul = m => PINDAHAN[m] ?? (PETAK.includes(m.slice(0, 2)) ? m.slice(0, 2) : '*')
  let x
  if ((x = /^([a-z]{2}-\d\d)-[\w-]+(?:\.html)?$/i.exec(f))) return modul(x[1].toLowerCase())
  if ((x = /^praktik-([a-z-]+)-\d(?:\.html)?$/i.exec(f))) return RUMAH[x[1].toLowerCase()] ?? '*'
  if (/^proyek-[\w-]+(?:\.html)?$/i.test(f)) return 'semua'
  if ((x = /^lembar-kerja\/lk-([a-z]{2}-\d\d)-[\w-]+\.xlsx$/.exec(f))) return modul(x[1])
  if ((x = /^assets\/bank-([a-z]{2})\.json$/.exec(f))) return PETAK.includes(x[1]) ? x[1] : '*'
  if ((x = /^latihan\/python-([a-z]+|\d)/.exec(f))) return x[1] === 'statistik' ? 'st' : 'py'
  if (f === 'latihan/proyek-sdm.zip') return 'py'
  // Bagian alamat yang kosong atau diawali titik ditolak: /assets//bank-sq.json membuka file yang sama dengan satu garis miring.
  // Yang mirip file berbayar tapi tidak dikenali di atas juga ditolak.
  if (/^(?:assets\/bank|latihan\/(?:python|proyek))/i.test(f)) return '*'
  if (f === '' || f === 'sw.js' || /^[\w-]+(?:\.html)?$/.test(f) || /^(?:assets|latihan)(?:\/[\w-][\w.-]*)+$/.test(f)) return ''
  return '*'
}
const boleh = (orang, b) => orang.nama === PEMILIK || b === '' || (b === 'semua' ? orang.batu.length === PETAK.length : orang.batu.includes(b))

async function buatKode(kunci, nama, batu) {
  const depan = nama + '-' + keBB(batu)
  const b = (await tanda(kunci, 'kode:' + depan)).slice(0, 10)
  let angka = 0n
  for (const x of b) angka = angka << 8n | BigInt(x)
  let huruf = ''
  for (let i = 0; i < 16; i++) { huruf = ABJAD[Number(angka & 31n)] + huruf; angka >>= 5n }
  return depan + '-' + huruf.match(/.{4}/g).join('-')
}
// Kode yang diketik ulang dari WhatsApp boleh memakai huruf kecil, spasi, tanda pisah lain, atau O dan I untuk 0 dan 1.
async function bacaKode(kunci, teks) {
  const m = /^(.+?)-([0-9A-Z]{2})-([0-9A-Z]{4}(?:-[0-9A-Z]{4}){3})$/.exec(teks.trim().toUpperCase().replace(/[\s\u2010-\u2015\u2212_-]+/g, '-'))
  if (!m || rapikanNama(m[1]) !== m[1]) return null
  const [nama, bb, cap] = [m[1], ...m.slice(2).map(t => t.replace(/O/g, '0').replace(/[IL]/g, '1'))]
  const batu = [...bb].every(h => ABJAD.includes(h)) ? dariBB(bb) : []
  return batu.length && sama(await buatKode(kunci, nama, batu), nama + '-' + bb + '-' + cap) ? { nama, batu } : null
}

const dicabut = (env, nama) => (env.DICABUT ?? '').split(',').some(x => rapikanNama(x) === nama)
const KUKI = 'bdh_akses'
const PEMILIK = '*' // tidak mungkin jadi nama pembeli, karena nama hanya berisi A-Z, 0-9, dan tanda hubung
const isiKuki = async (kunci, nama, batu) => { const i = nama + '.' + keBB(batu); return i + '.' + hex(await tanda(kunci, 'kuki:' + i)) }
async function siapa(request, env, kunci) {
  const isi = new RegExp('(?:^|;\\s*)' + KUKI + '=([^;]+)').exec(request.headers.get('Cookie') ?? '')?.[1]
  const [nama, bb] = isi?.split('.') ?? []
  if (!nama || bb?.length !== 2 || ![...bb].every(h => ABJAD.includes(h))) return null
  const batu = dariBB(bb)
  return sama(isi, await isiKuki(kunci, nama, batu)) && !dicabut(env, nama) ? { nama, batu } : null
}
const kuki = (nama, isi, umur, lain = '') => `${nama}=${isi}; Path=/; Max-Age=${umur}; Secure; SameSite=Lax${lain}`

const E = t => String(t).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c])
const GAYA = `@font-face{font-family:Gantari;src:url(/assets/fonts/gantari-latin-wght-normal.woff2) format('woff2');font-weight:100 900;font-display:swap}
*{box-sizing:border-box;margin:0}html{color-scheme:dark}body{min-height:100vh;min-height:100svh;display:grid;align-content:center;padding:2rem clamp(1.25rem,8vw,8rem);background:radial-gradient(34% 60% at 4% 100%,rgb(25 201 139/.17),transparent),radial-gradient(34% 60% at 35% 100%,rgb(74 130 255/.17),transparent),radial-gradient(34% 60% at 66% 100%,rgb(255 156 26/.14),transparent),radial-gradient(34% 60% at 97% 100%,rgb(255 82 56/.17),transparent),#070808;color:#dfe5e2;font:400 1.0625rem/1.55 Gantari,'Segoe UI',sans-serif;-webkit-font-smoothing:antialiased}
main{width:100%;max-width:38rem}h1{font-size:clamp(2.4rem,6vw,4rem);font-weight:320;line-height:1.02;letter-spacing:-.042em}p{margin-top:1rem;color:#b9c3be;text-wrap:pretty}a{color:inherit;text-underline-offset:.2em}
.merek{display:flex;align-items:center;gap:.7rem;margin:0 0 2.2rem;color:#dfe5e2;font-weight:500}.merek span{display:grid;grid-template-columns:repeat(2,.72rem);gap:.16rem}.merek i{height:.72rem;border-radius:50% 50% 46% 46%/56% 56% 44% 44%}
label{display:block;margin-top:1.8rem;color:#9ba6a1}.pilih{display:grid;grid-template-columns:repeat(auto-fill,minmax(9.5rem,1fr));gap:.5rem;margin-top:.5rem;border:0;padding:0}.pilih legend{margin-top:1.6rem;margin-bottom:.5rem;padding:0;color:#9ba6a1}.pilih label{display:flex;align-items:center;gap:.65rem;margin:0;padding:.65rem .85rem;border:1px solid rgb(255 255 255/.16);border-radius:8px;color:#dfe5e2;cursor:pointer}.pilih label:has(:checked){border-color:#19c98b;background:rgb(25 201 139/.12)}.baris{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:.5rem}input,textarea{flex:1 1 17rem;min-width:0;width:100%;min-height:3.3rem;padding:.7rem 1rem;border:1px solid rgb(255 255 255/.22);border-radius:8px;background:#121515;color:#eef2f0;font:inherit}textarea{min-height:18rem;line-height:1.5;resize:vertical}.pilih input{flex:none;width:1.2rem;height:1.2rem;min-height:0;margin:0;accent-color:#19c98b}
button{min-height:3.3rem;padding:.7rem 1.5rem;border:1px solid #128a62;border-radius:8px;background:#075c3f;color:#eaf1ee;font:500 1.05rem/1.2 Gantari,'Segoe UI',sans-serif;cursor:pointer}button:hover{background:#0a7350}button.polos{border-color:rgb(255 255 255/.22);background:none;color:#dfe5e2}button.polos:hover{background:rgb(255 255 255/.07)}
:focus-visible{outline:2px solid #86f3c9;outline-offset:2px}.salah{color:#f2a493}.kode{margin-top:.5rem;font:400 1.5rem/1.35 ui-monospace,Consolas,monospace;color:#eef2f0;overflow-wrap:anywhere}`
function halaman(judul, isi, status, kepala = {}) {
  const warna = ['#19c98b', '#4a82ff', '#ff9c1a', '#ff5238'].map(c => `<i style="background:${c}"></i>`).join('')
  return new Response(`<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>${E(judul)} | Belajar Data &amp; HR</title><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><style>${GAYA}</style></head><body><main><p class="merek"><span aria-hidden="true">${warna}</span>Belajar Data &amp; HR</p><h1>${E(judul)}</h1>${isi}</main></body></html>`, {
    status, headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'Referrer-Policy': 'same-origin', 'X-Robots-Tag': 'noindex', 'X-Frame-Options': 'DENY', 'X-Content-Type-Options': 'nosniff', ...kepala }
  })
}
// Statusnya selalu 401, supaya simpanan offline di browser tidak pernah menyimpan halaman ini sebagai materi.
// Link pembeli berbentuk /masuk#KODE. Kodenya dibaca lagi saat hash berubah, karena menempel link itu di tab yang sudah ada di /masuk tidak memuat ulang halamannya.
const halamanMasuk = (ke, salah = '', sudah = false) => halaman('Masukkan kode akses', `<p>Situs ini untuk yang sudah punya kode. Cukup sekali di tiap perangkat.</p>${salah && `<p class="salah" role="alert">${E(salah)}</p>`}
<form method="post" action="/masuk"><input type="hidden" name="ke" value="${E(ke)}"><label for="kode">Kode akses</label><div class="baris"><input id="kode" name="kode" type="password" autocomplete="current-password" autocapitalize="off" spellcheck="false" required autofocus><button>Buka</button><button type="button" class="polos" id="lihat">Tampilkan</button></div></form>
<script>{const k=document.getElementById('kode'),l=document.getElementById('lihat');l.onclick=()=>{const t=k.type==='text';k.type=t?'password':'text';l.textContent=t?'Tampilkan':'Sembunyikan';k.focus()};const baca=()=>{const isi=location.pathname==='/masuk'&&decodeURIComponent(location.hash.slice(1));if(isi){history.replaceState(null,'','/masuk');k.value=isi;k.form.submit()}${sudah ? "else location.replace('/')" : ''}};baca();addEventListener('hashchange',baca)}</script>`, 401)

// Halaman milik batu yang belum dibeli. Statusnya 403, jadi tidak pernah tersimpan sebagai materi.
function halamanKunci(env, b, ke, orang) {
  const jualan = env.JUALAN || 'https://belajar.santosaacademy.online/'
  const isi = b === 'semua' ? 'Proyek memakai beberapa petak sekaligus, jadi baru terbuka setelah sepuluh batunya lengkap.' : `Halaman ini bagian dari petak ${NAMA[b]}.`
  return halaman(b === 'semua' ? 'Terbuka kalau batunya lengkap' : `Batu ${NAMA[b]} belum kamu punya`, `<p>${isi} Batumu sekarang: ${urai(orang.batu.map(j => NAMA[j]))}.</p>
<p><a href="${E(jualan)}index.html?batu=${b === 'semua' ? PETAK.join('&amp;batu=') : b}#lengkap">Lihat harganya</a></p>
<form method="post" action="/masuk"><input type="hidden" name="ke" value="${E(ke)}"><label for="kode">Sudah menambah batu? Masukkan kode barumu</label><div class="baris"><input id="kode" name="kode" autocomplete="off" autocapitalize="characters" spellcheck="false" required><button>Buka</button></div></form>
<p><a href="/">Kembali ke beranda</a></p>`, 403)
}

function halamanKelola(asal, nama, batu, kode, dicoba) {
  const isinya = batu.length === PETAK.length ? 'semua batu' : 'batu ' + urai(batu.map(j => NAMA[j]))
  const pesan = kode && `Halo ${nama}, ini aksesmu untuk Belajar Data & HR, ${isinya}:\n${asal}/masuk#${kode}\n\nBuka sekali di laptop dan di HP yang mau dipakai belajar. Kalau diminta kode, isi ini:\n${kode}\n\nKodenya atas namamu, jadi jangan dibagikan ya. Progres dari versi gratis bisa dibawa: salin kodenya di halaman Progres, lalu tempel di halaman Progres yang baru.`
  return halaman('Buat kode pembeli', `<p>Satu kode untuk satu orang, dan hanya membuka batu yang dicentang. Halaman ini tidak menyimpan daftar pembeli, jadi catat sendiri siapa membeli apa. Kalau ada dua pembeli bernama sama, tambahkan nama belakangnya.</p>
${dicoba && !kode ? '<p class="salah" role="alert">Isi namanya, lalu centang minimal satu batu.</p>' : ''}<form method="post" action="/kelola"><label for="nama">Nama pembeli</label><div class="baris"><input id="nama" name="nama" value="${E(nama)}" maxlength="40" autocomplete="off" required autofocus></div>
<fieldset class="pilih"><legend>Batu yang dibeli. Kalau menambah, centang juga batu lamanya.</legend>${PETAK.map(j => `<label><input type="checkbox" name="batu" value="${j}"${batu.includes(j) ? ' checked' : ''}>${NAMA[j]}</label>`).join('')}</fieldset><div class="baris" style="margin-top:1rem"><button>Buat kode</button><button type="button" class="polos" id="semua">Centang semua</button></div></form>
<script>document.getElementById('semua').onclick=()=>{const k=[...document.querySelectorAll('[name=batu]')],s=!k.every(x=>x.checked);for(const x of k)x.checked=s}</script>
${kode && `<label for="pesan">Kode untuk ${E(nama)}, ${isinya}</label><p class="kode">${E(kode)}</p><label for="pesan">Pesan siap kirim</label><div class="baris"><textarea id="pesan" readonly>${E(pesan)}</textarea></div><div class="baris"><button type="button" id="salin">Salin pesannya</button></div>
<script>document.getElementById('salin').onclick=async e=>{const p=document.getElementById('pesan');try{await navigator.clipboard.writeText(p.value);e.target.textContent='Tersalin'}catch{p.select();e.target.textContent='Tekan Ctrl + C'}}</script>`}
<p><a href="/">Ke situsnya</a></p>`, 200)
}

export async function onRequest({ request, env, next }) {
  const url = new URL(request.url)
  const rahasia = env.RAHASIA ?? ''
  if (rahasia.length < MIN) return halaman('Situs ini belum dibuka', `<p>${rahasia ? `RAHASIA di pengaturan Cloudflare terlalu pendek. Minimal ${MIN} huruf.` : 'RAHASIA di pengaturan Cloudflare belum diisi.'} Setelah diisi, jalankan ulang pemasangannya.</p>`, 503)
  // Yang dipakai halaman masuk boleh dibuka siapa saja. Dicocokkan di sini, bukan lewat "exclude" di _routes.json: alamat yang
  // dikecualikan di sana tidak lewat gerbang sama sekali, padahal /assets/fonts/..%2f..%2f<file> bisa berujung di file lain.
  if (/^\/assets\/(?:(?:fonts|batu)\/[\w-][\w.-]*|batu\.css|diagrams\.css|favicon\.svg)$/.test(url.pathname)) return next()
  const kunci = await kunciDari(rahasia)
  const orang = await siapa(request, env, kunci)
  const post = request.method === 'POST'
  // Formulir hanya diterima dari halaman situs ini sendiri.
  const asal = request.headers.get('Origin')
  if (post && asal && asal !== url.origin) return new Response('Ditolak.', { status: 403 })

  if (url.pathname === '/masuk') {
    if (!post) return halamanMasuk('/', '', !!orang) // yang sudah masuk diteruskan ke beranda, kecuali tautannya membawa kode baru
    const isian = await request.formData().catch(() => null)
    const kode = String(isian?.get('kode') ?? '')
    let ke = '/'
    try { const t = new URL(String(isian?.get('ke') ?? '/'), url.origin); if (t.origin === url.origin && t.pathname !== '/masuk') ke = t.pathname + t.search } catch { /* alamat rusak: ke beranda */ }
    const masuk = sama(hex(await tanda(kunci, 'sandi:' + kode)), hex(await tanda(kunci, 'sandi:' + rahasia))) ? { nama: PEMILIK, batu: PETAK } : await bacaKode(kunci, kode)
    if (!masuk) return halamanMasuk(ke, 'Kodenya tidak cocok. Periksa lagi, atau salin langsung dari pesan yang kamu terima.')
    if (dicabut(env, masuk.nama)) return halamanMasuk(ke, 'Kode ini sudah tidak berlaku.')
    const kepala = new Headers({ Location: ke, 'Cache-Control': 'no-store' })
    // Pembeli yang menambah batu: batu lamanya di perangkat ini tetap terbuka.
    const batu = orang?.nama === masuk.nama ? PETAK.filter(j => masuk.batu.includes(j) || orang.batu.includes(j)) : masuk.batu
    kepala.append('Set-Cookie', kuki(KUKI, await isiKuki(kunci, masuk.nama, batu), UMUR, '; HttpOnly'))
    // Dua kuki ini hanya untuk tampilan, tidak pernah dipercaya.
    kepala.append('Set-Cookie', kuki('bdh_nama', masuk.nama, UMUR))
    kepala.append('Set-Cookie', kuki('bdh_batu', batu.join('.'), UMUR))
    return new Response(null, { status: 303, headers: kepala })
  }
  if (url.pathname === '/keluar') {
    const kepala = new Headers({ Location: '/masuk', 'Cache-Control': 'no-store' })
    for (const k of [KUKI, 'bdh_nama', 'bdh_batu']) kepala.append('Set-Cookie', kuki(k, '', 0))
    return new Response(null, { status: 303, headers: kepala })
  }
  if (!orang) {
    const web = request.headers.get('Sec-Fetch-Dest') === 'document' || (request.headers.get('Accept') ?? '').includes('text/html')
    return web ? halamanMasuk(url.pathname + url.search) : new Response('Butuh kode akses.', { status: 401, headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' } })
  }
  if (url.pathname === '/kelola') {
    if (orang.nama !== PEMILIK) return halaman('Hanya untuk pemilik', '<p><a href="/">Ke situsnya</a></p>', 403)
    const isian = post ? await request.formData().catch(() => null) : null
    const pembeli = String(isian?.get('nama') ?? '').trim().slice(0, 40)
    const batu = PETAK.filter(j => isian?.getAll('batu').includes(j))
    const rapi = rapikanNama(pembeli)
    return halamanKelola(url.origin, pembeli, batu, rapi && batu.length ? await buatKode(kunci, rapi, batu) : '', post)
  }
  // Dipakai service worker: dari daftar berkasnya, mana yang boleh disimpan pembeli ini.
  if (url.pathname === '/akses.json') {
    const daftar = post ? await request.json().catch(() => null) : null
    const jalan = p => { try { return new URL(p, url.origin + '/').pathname } catch { return '/?' } }
    return Response.json((Array.isArray(daftar) ? daftar.slice(0, 2000) : []).filter(p => typeof p === 'string' && boleh(orang, butuh(jalan(p)))), { headers: { 'Cache-Control': 'no-store' } })
  }
  const b = butuh(url.pathname)
  if (!boleh(orang, b)) {
    if (b === '*') return new Response('Tidak ada.', { status: 404, headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' } })
    const web = request.headers.get('Sec-Fetch-Dest') === 'document' || (request.headers.get('Accept') ?? '').includes('text/html')
    return web ? halamanKunci(env, b, url.pathname + url.search, orang) : new Response('Batu ini belum dibeli.', { status: 403, headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' } })
  }
  // Kunci jawaban semua petak ada di satu halaman. Yang dikirim hanya bagian dari batu yang dimiliki, dan tanpa ETag supaya
  // salinan lama di browser tidak dianggap masih sama setelah pembeli menambah batu.
  if (orang.nama !== PEMILIK && /^\/kunci-jawaban(?:\.html)?$/i.test(url.pathname)) {
    const utuh = await next(new Request(url, { headers: { Accept: 'text/html' } }))
    if (!utuh.ok) return utuh
    const punya = j => orang.batu.includes(j)
    const isi = (await utuh.text())
      .replace(/<!--batu:([a-z]{2})-->([\s\S]*?)<!--\/batu-->/g, (_, j, bagian) => punya(j) ? bagian : '')
      .replace(/<li><a class="toc__link" href="#kunci-([a-z]{2})">[^<]*<\/a><\/li>/g, (s, j) => punya(j) ? s : '')
    const kepala = new Headers(utuh.headers)
    for (const k of ['ETag', 'Last-Modified', 'Content-Length', 'Content-Encoding']) kepala.delete(k)
    kepala.set('Cache-Control', 'private, no-cache')
    return new Response(isi, { status: 200, headers: kepala })
  }
  // Sudah punya akses. "private" supaya tidak ada perantara yang menyimpan salinannya. Alamat berakhiran ?v= isinya tidak pernah berubah.
  const asli = await next()
  const jawaban = new Response(asli.body, asli)
  jawaban.headers.set('Cache-Control', asli.ok && url.searchParams.has('v') ? 'private, max-age=31536000, immutable' : 'private, no-cache')
  return jawaban
}
