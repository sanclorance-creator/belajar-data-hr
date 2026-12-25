// Halaman penawaran: hasil query diberi batang, dan kesimpulannya muncul setelah soal percobaannya benar.
const hasil = document.querySelector('.coba__lab .lab__hasil')
const benar = document.getElementById('coba-benar')

// Satu batang untuk tiap baris, panjangnya mengikuti kolom angka pertama. Hanya yang terbesar yang berwarna.
function batang() {
  const tabel = hasil.querySelector('table')
  if (!tabel?.tBodies[0] || tabel.dataset.batang) return
  const baris = [...tabel.tBodies[0].rows]
  const kolom = [...tabel.tHead.rows[0].cells].findIndex(s => s.classList.contains('num'))
  const angka = baris.map(b => Number(b.cells[kolom]?.textContent))
  const maks = Math.max(...angka)
  if (kolom < 0 || baris.length < 2 || baris.length > 12 || !(maks > 0) || angka.some(n => !(n >= 0))) return
  tabel.dataset.batang = ''
  const sel = tempat => {
    const s = tempat.insertCell()
    s.className = 'batang'
    s.setAttribute('aria-hidden', 'true')
    return s
  }
  sel(tabel.tHead.rows[0])
  baris.forEach((b, i) => {
    const garis = document.createElement('i')
    garis.style.setProperty('--n', angka[i] / maks)
    garis.style.setProperty('--i', i)
    garis.classList.toggle('is-maks', angka[i] === maks)
    sel(b).append(garis)
  })
}
new MutationObserver(batang).observe(hasil, { childList: true })
batang()

document.addEventListener('coba-bdh:cek', e => { if (e.detail.benar) benar.hidden = false })

// Pemilih batu: totalnya mengikuti daftar harga, dan pesan WhatsApp-nya sudah tertulis.
const pilih = document.getElementById('pilih-batu')
const harga = JSON.parse(pilih.dataset.harga)
const kotak = [...pilih.querySelectorAll('[name=batu]')]
const bagian = n => pilih.querySelector('[data-' + n + ']')
const semua = bagian('semua')
const kirim = bagian('kirim')
const awal = { judul: bagian('judul').textContent, lagi: bagian('lagi').textContent, href: kirim?.href, tombol: kirim?.textContent }
const rp = n => 'Rp' + n.toLocaleString('id-ID')
const urai = L => L.length < 3 ? L.join(' dan ') : L.slice(0, -1).join(', ') + ', dan ' + L.at(-1)

function hitung() {
  const nama = kotak.filter(k => k.checked).map(k => k.closest('label').querySelector('b').textContent)
  const n = nama.length
  const penuh = n === kotak.length
  bagian('total').textContent = rp(harga[n || 1])
  bagian('judul').textContent = !n ? awal.judul : penuh ? 'Semua batu, ditambah proyek dan ujian akhir' : n + ' batu: ' + urai(nama)
  bagian('lagi').textContent = !n ? awal.lagi : penuh ? 'Sepuluh petak terbuka sampai level terakhir.' : 'Tambah satu batu lagi, totalnya jadi ' + rp(harga[n + 1]) + '.'
  semua.textContent = penuh ? 'Kosongkan' : 'Pilih semua'
  if (!kirim) return
  const pesan = 'Halo, aku mau beli ' + (penuh ? 'semua batu (' + n + ')' : n + ' batu') + ' di Belajar Data & HR' + (penuh ? '' : ': ' + urai(nama)) + '. Totalnya ' + rp(harga[n]) + '.'
  kirim.href = n ? 'https://wa.me/' + pilih.dataset.wa + '?text=' + encodeURIComponent(pesan) : awal.href
  kirim.textContent = n ? 'Pesan lewat WhatsApp' : awal.tombol
}
semua.hidden = false
semua.onclick = () => {
  const isi = !kotak.every(k => k.checked)
  for (const k of kotak) k.checked = isi
  hitung()
}
pilih.addEventListener('change', hitung)
pilih.addEventListener('submit', e => e.preventDefault())
// Tautan dari halaman petak: index.html?batu=sq#lengkap
const diminta = new URLSearchParams(location.search).getAll('batu')
for (const k of kotak) if (diminta.includes(k.value)) k.checked = true
hitung()
