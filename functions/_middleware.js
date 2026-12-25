// Gerbang situs lengkap di Cloudflare Pages. Jalan sebelum file apa pun dikirim: tanpa kode, tidak ada materi yang keluar.
// Situs jualan (folder jualan/) dipasang sebagai proyek sendiri dengan "Root directory" jualan, jadi tidak melewati gerbang ini.
//
// Diisi di pengaturan Cloudflare, tidak pernah ditulis di sini:
//   RAHASIA   wajib. Kalimat sandi pemilik, minimal 20 huruf. Dipakai untuk masuk sebagai pemilik, dan untuk menandatangani kode pembeli.
//             Kalau diganti, semua kode lama ikut mati.
//   DICABUT   boleh kosong. Nama di kode yang tidak boleh masuk lagi, dipisah koma. Contoh: BUDI, ANI-2
//
// Kode pembeli adalah NAMA-XXXX-XXXX-XXXX-XXXX. Enam belas huruf terakhir adalah tanda tangan dari namanya, jadi tidak perlu daftar pembeli di server.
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
async function buatKode(kunci, nama) {
  const b = (await tanda(kunci, 'kode:' + nama)).slice(0, 10)
  let angka = 0n
  for (const x of b) angka = angka << 8n | BigInt(x)
  let huruf = ''
  for (let i = 0; i < 16; i++) { huruf = ABJAD[Number(angka & 31n)] + huruf; angka >>= 5n }
  return nama + '-' + huruf.match(/.{4}/g).join('-')
}
// Kode yang diketik ulang dari WhatsApp boleh memakai huruf kecil, spasi, tanda pisah lain, atau O dan I untuk 0 dan 1.
async function bacaKode(kunci, teks) {
  const m = /^(.+?)-([0-9A-Z]{4}(?:-[0-9A-Z]{4}){3})$/.exec(teks.trim().toUpperCase().replace(/[\s\u2010-\u2015\u2212_-]+/g, '-'))
  if (!m || rapikanNama(m[1]) !== m[1]) return null
  const [, nama, cap] = m
  return sama(await buatKode(kunci, nama), nama + '-' + cap.replace(/O/g, '0').replace(/[IL]/g, '1')) ? nama : null
}

const dicabut = (env, nama) => (env.DICABUT ?? '').split(',').some(x => rapikanNama(x) === nama)
const KUKI = 'bdh_akses'
const isiKuki = async (kunci, nama) => nama + '.' + hex(await tanda(kunci, 'kuki:' + nama))
const PEMILIK = '*' // tidak mungkin jadi nama pembeli, karena nama hanya berisi A-Z, 0-9, dan tanda hubung
async function siapa(request, env, kunci) {
  const isi = new RegExp('(?:^|;\\s*)' + KUKI + '=([^;]+)').exec(request.headers.get('Cookie') ?? '')?.[1]
  const nama = isi?.slice(0, isi.lastIndexOf('.'))
  if (!nama || !sama(isi, await isiKuki(kunci, nama)) || dicabut(env, nama)) return null
  return nama
}
const kuki = (nama, isi, umur, lain = '') => `${nama}=${isi}; Path=/; Max-Age=${umur}; Secure; SameSite=Lax${lain}`

const E = t => String(t).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c])
const GAYA = `@font-face{font-family:Gantari;src:url(/assets/fonts/gantari-latin-wght-normal.woff2) format('woff2');font-weight:100 900;font-display:swap}
*{box-sizing:border-box;margin:0}html{color-scheme:dark}body{min-height:100vh;min-height:100svh;display:grid;align-content:center;padding:2rem clamp(1.25rem,8vw,8rem);background:radial-gradient(34% 60% at 4% 100%,rgb(25 201 139/.17),transparent),radial-gradient(34% 60% at 35% 100%,rgb(74 130 255/.17),transparent),radial-gradient(34% 60% at 66% 100%,rgb(255 156 26/.14),transparent),radial-gradient(34% 60% at 97% 100%,rgb(255 82 56/.17),transparent),#070808;color:#dfe5e2;font:400 1.0625rem/1.55 Gantari,'Segoe UI',sans-serif;-webkit-font-smoothing:antialiased}
main{width:100%;max-width:38rem}h1{font-size:clamp(2.4rem,6vw,4rem);font-weight:320;line-height:1.02;letter-spacing:-.042em}p{margin-top:1rem;color:#b9c3be;text-wrap:pretty}a{color:inherit;text-underline-offset:.2em}
.merek{display:flex;align-items:center;gap:.7rem;margin:0 0 2.2rem;color:#dfe5e2;font-weight:500}.merek span{display:grid;grid-template-columns:repeat(2,.72rem);gap:.16rem}.merek i{height:.72rem;border-radius:50% 50% 46% 46%/56% 56% 44% 44%}
label{display:block;margin-top:1.8rem;color:#9ba6a1}.baris{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:.5rem}input,textarea{flex:1 1 17rem;min-width:0;width:100%;min-height:3.3rem;padding:.7rem 1rem;border:1px solid rgb(255 255 255/.22);border-radius:8px;background:#121515;color:#eef2f0;font:inherit}textarea{min-height:18rem;line-height:1.5;resize:vertical}
button{min-height:3.3rem;padding:.7rem 1.5rem;border:1px solid #128a62;border-radius:8px;background:#075c3f;color:#eaf1ee;font:500 1.05rem/1.2 Gantari,'Segoe UI',sans-serif;cursor:pointer}button:hover{background:#0a7350}button.polos{border-color:rgb(255 255 255/.22);background:none;color:#dfe5e2}button.polos:hover{background:rgb(255 255 255/.07)}
:focus-visible{outline:2px solid #86f3c9;outline-offset:2px}.salah{color:#f2a493}.kode{margin-top:.5rem;font:400 1.5rem/1.35 ui-monospace,Consolas,monospace;color:#eef2f0;overflow-wrap:anywhere}`
function halaman(judul, isi, status, kepala = {}) {
  const warna = ['#19c98b', '#4a82ff', '#ff9c1a', '#ff5238'].map(c => `<i style="background:${c}"></i>`).join('')
  return new Response(`<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>${E(judul)} | Belajar Data &amp; HR</title><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><style>${GAYA}</style></head><body><main><p class="merek"><span aria-hidden="true">${warna}</span>Belajar Data &amp; HR</p><h1>${E(judul)}</h1>${isi}</main></body></html>`, {
    status, headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'Referrer-Policy': 'same-origin', 'X-Robots-Tag': 'noindex', 'X-Frame-Options': 'DENY', 'X-Content-Type-Options': 'nosniff', ...kepala }
  })
}
// Statusnya selalu 401, supaya simpanan offline di browser tidak pernah menyimpan halaman ini sebagai materi.
const halamanMasuk = (ke, salah = '') => halaman('Masukkan kode akses', `<p>Situs ini untuk yang sudah punya kode. Cukup sekali di tiap perangkat.</p>${salah && `<p class="salah" role="alert">${E(salah)}</p>`}
<form method="post" action="/masuk"><input type="hidden" name="ke" value="${E(ke)}"><label for="kode">Kode akses</label><div class="baris"><input id="kode" name="kode" type="password" autocomplete="current-password" autocapitalize="off" spellcheck="false" required autofocus><button>Buka</button><button type="button" class="polos" id="lihat">Tampilkan</button></div></form>
<script>{const k=document.getElementById('kode'),l=document.getElementById('lihat');l.onclick=()=>{const t=k.type==='text';k.type=t?'password':'text';l.textContent=t?'Tampilkan':'Sembunyikan';k.focus()};const isi=location.pathname==='/masuk'&&decodeURIComponent(location.hash.slice(1));if(isi){history.replaceState(null,'','/masuk');k.value=isi;k.form.submit()}}</script>`, 401)

function halamanKelola(asal, nama = '', kode = '') {
  const pesan = kode && `Halo ${nama}, ini aksesmu untuk Belajar Data & HR versi lengkap:\n${asal}/masuk#${kode}\n\nBuka sekali di laptop dan di HP yang mau dipakai belajar. Kalau diminta kode, isi ini:\n${kode}\n\nKodenya atas namamu, jadi jangan dibagikan ya. Progres dari versi gratis bisa dibawa: salin kodenya di halaman Progres, lalu tempel di halaman Progres yang baru.`
  return halaman('Buat kode pembeli', `<p>Satu kode untuk satu orang. Halaman ini tidak menyimpan daftar pembeli, jadi catat sendiri siapa saja yang sudah kamu beri.</p>
<form method="post" action="/kelola"><label for="nama">Nama pembeli</label><div class="baris"><input id="nama" name="nama" value="${E(nama)}" maxlength="40" autocomplete="off" required autofocus><button>Buat kode</button></div></form>
${kode && `<label for="pesan">Kode untuk ${E(nama)}</label><p class="kode">${E(kode)}</p><label for="pesan">Pesan siap kirim</label><div class="baris"><textarea id="pesan" readonly>${E(pesan)}</textarea></div><div class="baris"><button type="button" id="salin">Salin pesannya</button></div>
<script>document.getElementById('salin').onclick=async e=>{const p=document.getElementById('pesan');try{await navigator.clipboard.writeText(p.value);e.target.textContent='Tersalin'}catch{p.select();e.target.textContent='Tekan Ctrl + C'}}</script>`}
<p><a href="/">Ke situsnya</a></p>`, 200)
}

export async function onRequest({ request, env, next }) {
  const url = new URL(request.url)
  const rahasia = env.RAHASIA ?? ''
  if (rahasia.length < MIN) return halaman('Situs ini belum dibuka', `<p>${rahasia ? `RAHASIA di pengaturan Cloudflare terlalu pendek. Minimal ${MIN} huruf.` : 'RAHASIA di pengaturan Cloudflare belum diisi.'} Setelah diisi, jalankan ulang pemasangannya.</p>`, 503)
  const kunci = await kunciDari(rahasia)
  const nama = await siapa(request, env, kunci)
  const post = request.method === 'POST'
  // Formulir hanya diterima dari halaman situs ini sendiri.
  const asal = request.headers.get('Origin')
  if (post && asal && asal !== url.origin) return new Response('Ditolak.', { status: 403 })

  if (url.pathname === '/masuk') {
    if (!post) return nama ? new Response(null, { status: 302, headers: { Location: '/#', 'Cache-Control': 'no-store' } }) : halamanMasuk('/')
    const isian = await request.formData().catch(() => null)
    const kode = String(isian?.get('kode') ?? '')
    let ke = '/'
    try { const t = new URL(String(isian?.get('ke') ?? '/'), url.origin); if (t.origin === url.origin && t.pathname !== '/masuk') ke = t.pathname + t.search } catch { /* alamat rusak: ke beranda */ }
    const masuk = sama(hex(await tanda(kunci, 'sandi:' + kode)), hex(await tanda(kunci, 'sandi:' + rahasia))) ? PEMILIK : await bacaKode(kunci, kode)
    if (!masuk) return halamanMasuk(ke, 'Kodenya tidak cocok. Periksa lagi, atau salin langsung dari pesan yang kamu terima.')
    if (dicabut(env, masuk)) return halamanMasuk(ke, 'Kode ini sudah tidak berlaku.')
    const kepala = new Headers({ Location: ke, 'Cache-Control': 'no-store' })
    kepala.append('Set-Cookie', kuki(KUKI, await isiKuki(kunci, masuk), UMUR, '; HttpOnly'))
    kepala.append('Set-Cookie', kuki('bdh_nama', masuk, UMUR)) // hanya untuk ditampilkan di kaki halaman, tidak pernah dipercaya
    return new Response(null, { status: 303, headers: kepala })
  }
  if (url.pathname === '/keluar') {
    const kepala = new Headers({ Location: '/masuk', 'Cache-Control': 'no-store' })
    for (const k of [KUKI, 'bdh_nama']) kepala.append('Set-Cookie', kuki(k, '', 0))
    return new Response(null, { status: 303, headers: kepala })
  }
  if (!nama) {
    const web = request.headers.get('Sec-Fetch-Dest') === 'document' || (request.headers.get('Accept') ?? '').includes('text/html')
    return web ? halamanMasuk(url.pathname + url.search) : new Response('Butuh kode akses.', { status: 401, headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' } })
  }
  if (url.pathname === '/kelola') {
    if (nama !== PEMILIK) return halaman('Hanya untuk pemilik', '<p><a href="/">Ke situsnya</a></p>', 403)
    const pembeli = post ? String((await request.formData().catch(() => null))?.get('nama') ?? '').trim().slice(0, 40) : ''
    const rapi = rapikanNama(pembeli)
    return rapi ? halamanKelola(url.origin, pembeli, await buatKode(kunci, rapi)) : halamanKelola(url.origin, pembeli)
  }
  // Sudah punya akses. "private" supaya tidak ada perantara yang menyimpan salinannya. Alamat berakhiran ?v= isinya tidak pernah berubah.
  const asli = await next()
  const jawaban = new Response(asli.body, asli)
  jawaban.headers.set('Cache-Control', asli.ok && url.searchParams.has('v') ? 'private, max-age=31536000, immutable' : 'private, no-cache')
  return jawaban
}
