# Desain: buku pelajaran

Setiap jalur diperlakukan seperti satu buku dengan warna sampul sendiri. Warna itu dipakai di kepala bab, sorotan navigasi, garis judul, dan blok kode, sehingga kamu selalu tahu sedang di jalur mana.

## Warna

| Token | Data Analyst | SQL | Python | HR | Umum |
|---|---|---|---|---|---|
| `--sampul` (bidang besar) | `#0F7A4F` | `#2F4FD0` | `#F6BC1E` | `#D23B62` | `#24243E` |
| `--sorot` (aksen gambar) | `#F9C846` | `#FF9B7A` | `#2F4FD0` | `#F9C846` | `#F6BC1E` |
| `--aksen` (tautan, tombol) | `#0B6B44` | `#2743BA` | `#7A5200` | `#AD2348` | `#2F4FD0` |

Teks `#1C1B29` di atas kertas putih. Mode gelap memakai kertas `#191824`. Warna permukaan dan garis diturunkan dari `--sampul` dengan `color-mix`. Kontras teks minimal 4.5:1 di kedua mode.

## Huruf

- **Besley** untuk judul: slab bergaya buku teks lama.
- **Atkinson Hyperlegible Next** untuk isi: huruf l, I, 1 dan O, 0 mudah dibedakan.
- **Atkinson Hyperlegible Mono** untuk kode dan data.

## Gradasi

Setiap jalur bergerak antara tiga warna (`--g1`, `--g2`, `--g3` di `assets/halus.css`):

| Jalur | Gelap | Tengah | Terang |
|---|---|---|---|
| Data Analyst | `#07604A` | `#117A52` | `#8CCB62` |
| SQL | `#2B3CC0` | `#3F66E6` | `#63BDF0` |
| Python | `#F59B2D` | `#F9BD35` | `#FDE486` |
| HR | `#A91F5C` | `#C63556` | `#FFA076` |

Warna terang selalu ditaruh di sudut yang tidak ada tulisannya, supaya teks tetap terbaca.

## Bentuk

Sudut 9-32px mengikuti ukuran bidang, tombol berbentuk pil. Garis tipis dan pudar, bayangan lembut hanya untuk benda yang bisa diklik atau panel utama. Transisi 0,2-0,35 detik, dan mati kalau perangkat meminta gerakan dikurangi.

## Gambar

- **Gambar modul** (`sampul.py`): bidang datar 120x120 yang menggambarkan isi modulnya, bukan ikon umum.
- **Diagram** (`gambar.py`): kuning berarti "yang sedang dibahas". Biru, jingga, dan hijau muda membedakan kelompok.

## Dihindari

Gradasi ungu serbaguna di semua tempat, label kapital kecil di atas judul, emoji sebagai ikon, dan meta yang disambung titik tengah.
