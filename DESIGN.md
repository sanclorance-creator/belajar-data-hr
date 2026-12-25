# Desain: sepuluh batu

Seluruh situs gelap, dan itu satu-satunya tema. Cahaya dan warna hanya datang dari batunya, tidak pernah dari hiasan. Tidak ada bidang putih: yang paling terang di layar selalu permatanya.

## Warna

| `data-jalur` | Petak | Batu | `--c` | `--c-terang` | `--c-tua` | `--c-malam` |
|---|---|---|---|---|---|---|
| `da` | Excel | Bacan | `#19c98b` | `#86f3c9` | `#075c3f` | `#04130e` |
| `sq` | SQL | Spiritus | `#4a82ff` | `#a9c5ff` | `#1b3fae` | `#050b1c` |
| `py` | Python | Fire Opal | `#ff9c1a` | `#ffcf87` | `#7f4300` | `#160c02` |
| `pb` | Power BI | Belimbing | `#e6c02c` | `#f6df88` | `#6a5410` | `#141003` |
| `st` | Statistik | Kecubung | `#a06bff` | `#d3bcff` | `#4d2799` | `#0d0719` |
| `ed` | EDA | Kalimaya | `#2cc6de` | `#98e8f4` | `#0b5a68` | `#031316` |
| `hr` | HR | Raflesia | `#ff5238` | `#ffa899` | `#8c1b0c` | `#180604` |
| `mk` | Marketing | Pancawarna | `#ff5a96` | `#ffb0cc` | `#8e1c49` | `#17050c` |
| `sl` | Sales | Bio Solar | `#a6d32f` | `#d6ef92` | `#475f0c` | `#0c1203` |
| `ku` | Keuangan | Kecubung Es | `#9db8e8` | `#cfdef9` | `#37507f` | `#080c14` |

`--c` untuk cahaya, garis, dan tepi tombol. `--c-terang` untuk teks berwarna di atas gelap. `--c-tua` untuk isi tombol utama. `--c-malam` untuk latar panggung dan rona lembar baca.

Halaman Proyek memakai pasir `#c9a468`. Di grafik, hanya satu batang yang berwarna (`g-sor`), sisanya abu-abu (`g-w3`).

Panggung `#070808`, lembar baca sekitar `#0d1312`, teks `#d6ddda` sampai `#eef2f0`. Tidak ada teks putih penuh. Pasang `data-jalur` di elemen mana pun, dan semua yang di dalamnya ikut berwarna batu itu. Kontras teks minimal 4,5:1.

Di dalam `.lembar`, pakai token isi: `--bg`, `--surface`, `--raised`, `--text`, `--muted`, `--line`, `--aksen`. Jangan menulis warna langsung. Permukaannya membawa 5 sampai 8 persen warna batunya, jadi kotak kode di halaman SQL sedikit biru dan di halaman Python sedikit cokelat. Grafik matplotlib digelapkan saat membangun oleh `gelapkan()` di `sumber/jalan_py.py`; kode yang dibaca pembelajar tidak diubah. Versi terang hanya dipakai saat dicetak.

## Huruf

- **Gantari** untuk judul dan antarmuka, tipis dan besar. Huruf ini dirancang di Indonesia.
- **Hanken Grotesk** untuk isi materi, 18px, baris paling panjang 47rem.
- **Atkinson Hyperlegible Mono** untuk kode dan data.

## Batu

Lima tahap: Bongkahan, Dipotong, Dibentuk, Digosok, Jadi cincin. Tiap tahap punya dua gambar, cahaya biasa dan disenter dari belakang. Senternya mengikuti kursor, seperti orang memeriksa akik. Di HP, senternya menyala saat batunya disentuh.

Batu adalah satu-satunya tempat efek berlebih. Bagian lain sengaja polos: garis tipis, sudut 4 sampai 12px, tanpa bayangan kartu.

## Susunan

Beranda berisi sepuluh menu dalam tiga nampan: Alat, Dasar analisis, Bidang bisnis. Tidak ada level di beranda. Kurva, posisi, level, dan modul ada di dalam halaman batunya. Petak empat level naik satu tahap tiap level lulus. Petak dua level naik dua kali per level: saat semua modulnya dikuasai, lalu saat ujiannya lulus.

Di situs jualan, beranda memakai panggung yang sama, lalu di bawahnya: satu soal SQL yang bisa langsung dikerjakan, isi kesepuluh petak dengan modul gratisnya sebagai tautan, contoh pesan proyek, tabel gratis dan lengkap, lalu tanya jawab. Bagian yang hanya ada di versi lengkap ditandai gembok kecil, tanpa warna mencolok. Halamannya satu kanvas gelap: antarbagian tidak ada garis atau kotak, hanya jarak dan cahaya lembut (`--cahaya`) yang memudar di atas dan bawah.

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
- Animasi penutup tidak punya kilatan putih. Tampil saat batu keempat jadi cincin dan sekali lagi saat kesepuluhnya jadi, lalu bisa diputar ulang dari beranda. Sebelum itu tidak disebut dan tidak bisa dibuka.
- Kalau perangkat meminta gerakan dikurangi, semuanya langsung tampil di posisi akhir.

## Di HP

Belajar utamanya di laptop, dan itu ditulis di pita kecil yang bisa ditutup. Di layar sampai 720px, tabel berisi teks tampil sebagai kartu, diagram dipaskan ke lebar layar dan bisa diperbesar, dan yang masih bisa digeser memudar di tepinya. Tabel yang lebihnya di bawah 16 persen dikecilkan supaya muat, karena angka yang terpotong satu digit terbaca sebagai angka lain (`initGeser()` di `assets/ui.js`). Pembangun yang menentukan tabel mana jadi kartu, lewat `tabel_hp()`.

## Dihindari

Kartu kembar bersudut bulat, gradasi hiasan, label kapital kecil di atas judul, satu kata berwarna di judul, emoji sebagai ikon, tanda panah di ujung tombol, dan meta yang disambung titik tengah.
