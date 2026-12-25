// Pindah halaman. Halaman lama padam dulu, baru yang baru muncul, jadi tulisannya tidak pernah bertumpuk.
// Yang ikut berpindah hanya satu batu: batu yang sama di kedua halaman, dan hanya kalau memang terlihat di layar.
// Skrip biasa di <head>, karena harus siap sebelum halaman pertama kali digambar.
(() => {
  const akar = document.documentElement
  const berkas = url => new URL(url).pathname.split('/').pop() || 'index.html'
  const RUMAH = { excel: 'da', sql: 'sq', python: 'py', 'power-bi': 'pb', statistik: 'st', eda: 'ed', hr: 'hr', marketing: 'mk', sales: 'sl', keuangan: 'ku' }
  // Modul yang pindah petak tetap memakai alamat lamanya. sumber/bangun.py memastikan daftar ini cocok dengan kurikulum.
  const PINDAHAN = { 'da-01': 'ed', 'da-08': 'st', 'da-09': 'ed', 'py-07': 'st' }
  const jalur = f => RUMAH[f.replace('.html', '')] || PINDAHAN[f.slice(0, 5)] || (/^(da|sq|py|pb|st|ed|hr|mk|sl|ku)-\d/.exec(f) || [])[1]
  const tanpaPagar = url => url.split('#')[0].replace(/\/index\.html$/, '/')
  const bersihkan = () => { for (const b of document.querySelectorAll('.batu[style*="view-transition-name"]')) b.style.removeProperty('view-transition-name') }

  function tandai(dari, ke) {
    bersihkan()
    const a = jalur(berkas(dari))
    const b = jalur(berkas(ke))
    // Hanya di antara beranda, halaman batu, dan materinya. Halaman lain cukup padam lalu muncul.
    // Dari materi ke beranda juga begitu, karena batunya harus melintasi batu-batu lain.
    const rumah = f => f === 'index.html'
    if (!(a || rumah(berkas(dari))) || !(b || rumah(berkas(ke)))) return
    if (rumah(berkas(ke)) && /-\d/.test(berkas(dari))) return
    for (const x of document.querySelectorAll('.batu[data-batu-untuk="' + (b || a) + '"]')) {
      const k = x.getBoundingClientRect()
      if (k.width && k.top > 0 && k.bottom < innerHeight + k.height * 0.35) { x.style.setProperty('view-transition-name', 'batu'); return }
    }
  }
  // Animasi lain di halaman menunggu janji ini, supaya tidak berebut dengan perpindahannya.
  window.bdhSampai = Promise.resolve()
  const jalan = (vt, dari, ke, cara) => {
    if (tanpaPagar(dari) === tanpaPagar(ke)) return vt.skipTransition()
    // Tombol kembali dan maju: tidak ada yang terbang. Posisi gulirnya baru dipulihkan belakangan, jadi tujuannya belum pasti.
    if (cara === 'traverse') bersihkan()
    else tandai(dari, ke)
    window.bdhSampai = vt.finished.catch(() => {})
    vt.finished.finally(bersihkan)
  }
  // Animasi pembuka hanya untuk kedatangan pertama. Halaman yang disiapkan browser sebelum dibuka memegang salinan sessionStorage
  // yang dibuang saat halamannya dibuka, jadi catatannya baru boleh dibaca dan ditulis setelah halaman benar-benar tampil.
  const catatan = kunci => { try { return sessionStorage.getItem(kunci) || '' } catch { return '' } }
  const catat = (kunci, isi) => { try { sessionStorage.setItem(kunci, isi) } catch { /* mode privat */ } }
  const jenis = performance.getEntriesByType('navigation')[0]?.type
  const dibuka = document.prerendering ? new Promise(r => document.addEventListener('prerenderingchange', r, { once: true })) : Promise.resolve()
  // true kalau orangnya baru datang dari luar situs: bukan tombol kembali, bukan muat ulang, bukan pindah dari halaman lain di sini
  window.bdhPertama = dibuka.then(() => {
    const baru = jenis === 'navigate' && !document.referrer.startsWith(location.origin) && !catatan('coba-bdh:masuk')
    catat('coba-bdh:masuk', '1')
    return baru
  })
  // true sekali saja untuk tiap nama, dan tidak pernah saat kembali lewat tombol browser
  window.bdhSekali = nama => {
    const sudah = catatan('coba-bdh:sudah').split(' ')
    if (jenis === 'back_forward' || jenis === 'reload' || sudah.includes(nama)) return false
    return { tandai: () => catat('coba-bdh:sudah', [...new Set([...catatan('coba-bdh:sudah').split(' '), nama])].join(' ').trim()) }
  }
  // Gulir halus hanya untuk tautan di dalam halaman. Dipasang belakangan, supaya posisi gulir lama dipulihkan seketika, bukan digulirkan dari atas.
  const luwes = () => setTimeout(() => akar.classList.add('luwes'), 400)
  addEventListener('load', luwes, { once: true })
  addEventListener('pagehide', () => akar.classList.remove('luwes'))
  addEventListener('pageshow', e => { if (e.persisted) luwes() })
  // Dipulihkan lewat tombol kembali: keadaan kursor yang lama jangan dianimasikan balik
  addEventListener('pageshow', e => {
    if (!e.persisted) return
    akar.classList.add('pulih')
    setTimeout(() => akar.classList.remove('pulih'), 450)
  })
  addEventListener('pageswap', e => { if (e.viewTransition && e.activation?.entry?.url) jalan(e.viewTransition, location.href, e.activation.entry.url, e.activation.navigationType) })
  addEventListener('pagereveal', e => {
    const dari = window.navigation?.activation?.from?.url
    if (e.viewTransition && dari) jalan(e.viewTransition, dari, location.href, window.navigation.activation.navigationType)
  })
  akar.classList.add('siap')
})()
