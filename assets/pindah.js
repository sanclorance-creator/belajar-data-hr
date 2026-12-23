// Pindah halaman. Halaman lama padam dulu, baru yang baru muncul, jadi tulisannya tidak pernah bertumpuk.
// Yang ikut berpindah hanya satu batu: batu yang sama di kedua halaman, dan hanya kalau memang terlihat di layar.
// Skrip biasa di <head>, karena harus siap sebelum halaman pertama kali digambar.
(() => {
  const akar = document.documentElement
  const berkas = url => new URL(url).pathname.split('/').pop() || 'index.html'
  const jalur = f => ({ 'excel.html': 'da', 'sql.html': 'sq', 'python.html': 'py', 'hr.html': 'hr' })[f] || (/^(da|sq|py|hr)-\d/.exec(f) || [])[1]
  const tanpaPagar = url => url.split('#')[0].replace(/\/index\.html$/, '/')
  const bersihkan = () => { for (const b of document.querySelectorAll('.batu[style*="view-transition-name"]')) b.style.removeProperty('view-transition-name') }

  function tandai(dari, ke) {
    bersihkan()
    const a = jalur(berkas(dari))
    const b = jalur(berkas(ke))
    // Hanya di antara beranda, halaman batu, dan materinya. Halaman lain cukup padam lalu muncul.
    // Dari materi ke beranda juga begitu, karena batunya harus melintasi tiga batu lain.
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
  const jalan = (vt, dari, ke) => {
    if (tanpaPagar(dari) === tanpaPagar(ke)) return vt.skipTransition()
    tandai(dari, ke)
    window.bdhSampai = vt.finished.catch(() => {})
    vt.finished.finally(bersihkan)
  }
  addEventListener('pageswap', e => { if (e.viewTransition && e.activation?.entry?.url) jalan(e.viewTransition, location.href, e.activation.entry.url) })
  addEventListener('pagereveal', e => {
    const dari = window.navigation?.activation?.from?.url
    if (e.viewTransition && dari) jalan(e.viewTransition, dari, location.href)
  })
  akar.classList.add('siap')
})()
