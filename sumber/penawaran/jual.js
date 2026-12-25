// Halaman penawaran: kesimpulan dan ajakan lanjut muncul setelah soal percobaannya benar.
const benar = document.getElementById('coba-benar')
document.addEventListener('bdh:cek', e => { if (e.detail.benar) benar.hidden = false })
