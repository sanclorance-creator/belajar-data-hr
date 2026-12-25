# Desain: empat batu

Seluruh situs gelap, dan itu satu-satunya tema. Cahaya dan warna hanya datang dari batunya, tidak pernah dari hiasan. Tidak ada bidang putih: yang paling terang di layar selalu permatanya.

## Warna

| Token | Bacan, Excel | Spiritus, SQL | Fire Opal, Python | Raflesia, HR | Dipakai untuk |
|---|---|---|---|---|---|
| `--c` | `#19c98b` | `#4a82ff` | `#ff9c1a` | `#ff5238` | cahaya, garis, tepi tombol |
| `--c-terang` | `#86f3c9` | `#a9c5ff` | `#ffcf87` | `#ffa899` | teks berwarna di atas gelap |
| `--c-tua` | `#075c3f` | `#1b3fae` | `#7f4300` | `#8c1b0c` | isi tombol utama dan kotak yang ditonjolkan |
| `--c-malam` | `#04130e` | `#050b1c` | `#160c02` | `#180604` | latar panggung, rona lembar baca |

Power BI tidak punya batu, jadi warnanya diambil dari sitrin: `--c: #dcb62e`, dipasang lewat `data-jalur="pb"`. Halaman Proyek memakai pasir `#c9a468`. Di grafik, hanya satu batang yang berwarna (`g-sor`), sisanya abu-abu (`g-w3`).

Panggung `#070808`, lembar baca sekitar `#0d1312`, teks `#d6ddda` sampai `#eef2f0`. Tidak ada teks putih penuh. Pasang `data-jalur="da|sq|py|hr"` di elemen mana pun, dan semua yang di dalamnya ikut berwarna batu itu. Kontras teks minimal 4,5:1.

Di dalam `.lembar`, pakai token isi: `--bg`, `--surface`, `--raised`, `--text`, `--muted`, `--line`, `--aksen`. Jangan menulis warna langsung. Permukaannya membawa 5 sampai 8 persen warna batunya, jadi kotak kode di halaman SQL sedikit biru dan di halaman Python sedikit cokelat. Grafik matplotlib digelapkan saat membangun oleh `gelapkan()` di `sumber/jalan_py.py`; kode yang dibaca pembelajar tidak diubah. Versi terang hanya dipakai saat dicetak.

## Huruf

- **Gantari** untuk judul dan antarmuka, tipis dan besar. Huruf ini dirancang di Indonesia.
- **Hanken Grotesk** untuk isi materi, 18px, baris paling panjang 47rem.
- **Atkinson Hyperlegible Mono** untuk kode dan data.

## Batu

Lima tahap: Bongkahan, Dipotong, Dibentuk, Digosok, Jadi cincin. Tiap tahap punya dua gambar, cahaya biasa dan disenter dari belakang. Senternya mengikuti kursor, seperti orang memeriksa akik. Di HP, senternya menyala saat batunya disentuh.

Batu adalah satu-satunya tempat efek berlebih. Bagian lain sengaja polos: garis tipis, sudut 4 sampai 12px, tanpa bayangan kartu.

## Susunan

Beranda hanya empat menu, satu untuk tiap batu. Kurva, posisi, level, dan modul ada di dalam halaman batunya.

Di situs jualan, beranda memakai panggung yang sama, lalu di bawahnya: satu soal SQL yang bisa langsung dikerjakan, peta 48 modul dengan batu yang makin jadi tiap level, contoh pesan proyek, tabel gratis dan lengkap, lalu tanya jawab. Bagian yang hanya ada di versi lengkap ditandai gembok kecil, tanpa warna mencolok. Halamannya satu kanvas gelap: antarbagian tidak ada garis atau kotak, hanya jarak dan cahaya lembut (`--cahaya`) yang memudar di atas dan bawah.

## Gerak

- Pindah halaman: halaman lama padam 0,1 detik, baru yang baru muncul. Tidak dilebur bersamaan, supaya dua judul tidak terbaca bertumpuk.
- Yang ikut berpindah hanya satu batu, yaitu batu yang ada di kedua halaman dan terlihat di layar. Aturannya di `assets/pindah.js`.
- Halaman tujuan disiapkan browser begitu kursor berhenti di tautannya (speculation rules), lalu diambil dari simpanan offline. Karena itu `page.js` membaca ulang progres saat halamannya benar-benar dibuka.
- Animasi pembuka hanya sekali: sapuan cahaya saat baru datang ke situs, kurva saat satu batu pertama kali dibuka. Tombol kembali tidak pernah mengulang apa pun dan tidak menerbangkan batu.
- Yang boleh dianimasikan hanya `transform` dan `opacity`. Senter dan kurva digerakkan dengan menggeser lapisan, tidak dengan `mask-position`, `filter`, atau `left`, karena itu memaksa seluruh panggung dilukis ulang tiap kursor bergerak.
- Animasi lain menunggu `window.bdhSampai`, supaya tidak berebut dengan pindah halaman.
- Tinggi kotak level tetap saat berganti tab, dan tempat bilah gulir selalu disediakan, jadi isinya tidak bergeser.
- Bergerak hanya sebagai jawaban atas tindakan: senter, membuka laci, naik level.
- Teks tidak pernah mengikuti guliran. Yang tetap di tempat hanya bilah atas dan daftar isi di samping materi.
- Animasi penutup tidak punya kilatan putih. Tampil saat empat batu lengkap, lalu bisa diputar ulang dari beranda. Sebelum itu tidak disebut dan tidak bisa dibuka.
- Kalau perangkat meminta gerakan dikurangi, semuanya langsung tampil di posisi akhir.

## Di HP

Belajar utamanya di laptop, dan itu ditulis di pita kecil yang bisa ditutup. Di layar sampai 720px, tabel berisi teks tampil sebagai kartu, diagram dipaskan ke lebar layar dan bisa diperbesar, dan yang masih bisa digeser memudar di tepinya. Tabel yang lebihnya di bawah 16 persen dikecilkan supaya muat, karena angka yang terpotong satu digit terbaca sebagai angka lain (`initGeser()` di `assets/ui.js`). Pembangun yang menentukan tabel mana jadi kartu, lewat `tabel_hp()`.

## Dihindari

Kartu kembar bersudut bulat, gradasi ungu, label kapital kecil di atas judul, satu kata berwarna di judul, emoji sebagai ikon, tanda panah di ujung tombol, dan meta yang disambung titik tengah.
