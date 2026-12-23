# Desain: empat batu

Panggungnya gelap supaya cahaya dari batunya terlihat. Isinya dibaca di lembar terang supaya mata tidak lelah. Warna selalu datang dari batu, tidak pernah dari hiasan.

## Warna

| Token | Bacan, Excel | Spiritus, SQL | Fire Opal, Python | Raflesia, HR | Dipakai untuk |
|---|---|---|---|---|---|
| `--c` | `#19c98b` | `#4a82ff` | `#ff9c1a` | `#ff5238` | cahaya, tombol di panggung |
| `--c-terang` | `#86f3c9` | `#a9c5ff` | `#ffcf87` | `#ffa899` | teks berwarna di atas gelap |
| `--c-tua` | `#075c3f` | `#1b3fae` | `#7f4300` | `#9c1c0b` | tautan dan tombol di lembar terang |
| `--c-lembar` | `#e4f3ec` | `#e6edfc` | `#fbefdd` | `#fbe9e4` | rona lembar baca |
| `--c-malam` | `#04130e` | `#050b1c` | `#160c02` | `#180604` | latar panggung |

Panggung `#070808`, teks di atasnya `#f3f6f4`. Pasang `data-jalur="da|sq|py|hr"` di elemen mana pun, dan semua yang di dalamnya ikut berwarna batu itu. Kontras teks minimal 4,5:1 di kedua tema.

Di dalam `.lembar`, pakai token isi: `--bg`, `--surface`, `--raised`, `--text`, `--muted`, `--line`, `--aksen`. Jangan menulis warna langsung.

## Huruf

- **Gantari** untuk judul dan antarmuka, tipis dan besar. Huruf ini dirancang di Indonesia.
- **Hanken Grotesk** untuk isi materi, 18px, baris paling panjang 47rem.
- **Atkinson Hyperlegible Mono** untuk kode dan data.

## Batu

Lima tahap: Bongkahan, Dipotong, Dibentuk, Digosok, Jadi cincin. Tiap tahap punya dua gambar, cahaya biasa dan disenter dari belakang. Senternya mengikuti kursor, seperti orang memeriksa akik. Di HP, senternya menyala saat batunya disentuh.

Batu adalah satu-satunya tempat efek berlebih. Bagian lain sengaja polos: garis tipis, sudut 4 sampai 12px, tanpa bayangan kartu.

## Susunan

Beranda hanya empat menu, satu untuk tiap batu. Kurva, posisi, level, dan modul ada di dalam halaman batunya.

## Gerak

- Pindah halaman memakai view transition: batunya bergerak ke tempatnya di halaman tujuan, sisanya melebur 0,22 detik. Halaman di dalam situs diambil dari simpanan offline, jadi tidak ada jeda.
- Bergerak hanya sebagai jawaban atas tindakan: senter, membuka laci, naik level.
- Teks tidak pernah mengikuti guliran. Yang tetap di tempat hanya bilah atas dan daftar isi di samping materi.
- Animasi penutup tampil saat empat batu lengkap, lalu bisa diputar ulang dari beranda. Sebelum itu tidak disebut dan tidak bisa dibuka.
- Kalau perangkat meminta gerakan dikurangi, semuanya langsung tampil di posisi akhir.

## Di HP

Belajar utamanya di laptop, dan itu ditulis di pita kecil yang bisa ditutup. Di layar sampai 720px, tabel berisi teks tampil sebagai kartu, diagram dipaskan ke lebar layar dan bisa diperbesar, dan yang masih bisa digeser diberi bayangan di tepinya. Pembangun yang menentukan tabel mana jadi kartu, lewat `tabel_hp()`.

## Dihindari

Kartu kembar bersudut bulat, gradasi ungu, label kapital kecil di atas judul, satu kata berwarna di judul, emoji sebagai ikon, tanda panah di ujung tombol, dan meta yang disambung titik tengah.
