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

## Bentuk

Sudut 2-3px, tanpa bayangan, tanpa gradasi. Pemisah berupa bidang warna atau garis tegas. Tabel hanya bergaris mendatar.

## Gambar

- **Gambar modul** (`sampul.py`): bidang datar 120x120 yang menggambarkan isi modulnya, bukan ikon umum.
- **Diagram** (`gambar.py`): kuning berarti "yang sedang dibahas". Biru, jingga, dan hijau muda membedakan kelompok.

## Dihindari

Label kapital kecil di atas judul, kartu membulat berbayang, gradasi, emoji sebagai ikon, dan meta yang disambung titik tengah.
