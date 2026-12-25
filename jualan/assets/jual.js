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
