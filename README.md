# Belajar Data & HR

Situs belajar pribadi: sepuluh petak yang berdiri sendiri, 86 modul, sekitar 146 jam. Isinya 2.320 soal kuis, 30 ujian teori, 30 ujian praktik berisi 240 soal, dan 10 proyek tanpa panduan. Semua contoh memakai data fiktif: PT Kantor Maju Bersama dan Toko Maju Online.

**Situs:** https://kelas.santosaacademy.online, dan versi gratisnya di https://santosaacademy.online

Tiap petak adalah satu batu akik. Batunya mulai dari bongkahan dan terasah tiap kali satu level lulus, sampai jadi cincin. Ada animasi penutup yang tidak disebut dan tidak bisa dibuka sebelum empat batu jadi, dan sekali lagi saat kesepuluhnya jadi.

| Kelompok | Petak | Batu | Level | Modul |
|---|---|---|---|---:|
| Alat | Excel | Bacan | Beginner sampai Senior | 9 |
| | SQL | Spiritus | Beginner sampai Senior | 12 |
| | Python | Fire Opal | Beginner sampai Senior | 11 |
| | Power BI | Belimbing | Beginner sampai Senior | 12 |
| Dasar analisis | Statistik | Kecubung | Dasar, Lanjut | 6 |
| | EDA | Kalimaya | Dasar, Lanjut | 6 |
| Bidang bisnis | HR | Raflesia | Beginner sampai Senior | 12 |
| | Marketing | Pancawarna | Dasar, Lanjut | 6 |
| | Sales | Bio Solar | Dasar, Lanjut | 6 |
| | Keuangan | Kecubung Es | Dasar, Lanjut | 6 |

Urutan belajarnya tidak ditentukan petaknya, tapi `peta-belajar.html`: data analyst dari nol, HR analyst, dan analis bisnis. Data cleaning dan visualisasi tetap di petak alatnya masing-masing. Semuanya digabung di proyek.

## Dua situs dari satu sumber

`python sumber/bangun.py` membuat keduanya sekaligus, jadi perbaikan di materi selalu masuk ke dua-duanya.

| | Situs lengkap | Situs jualan |
|---|---|---|
| Isinya | semuanya | level Beginner di Excel, SQL, Python, dan HR, modul pertama di enam petak lain, dan halaman penawaran |
| Hasil bangun | folder utama | folder `jualan/` |
| Alamat | https://kelas.santosaacademy.online | https://santosaacademy.online |
| Dipasang di | Cloudflare Pages, dengan gerbang kode akses | GitHub Pages, halaman depan repo `SantosaAcademy` |
| Yang bisa membuka | pemilik dan pembeli, dengan kode | semua orang |

Halaman lain tidak pernah dibuat di `jualan/`, jadi tidak ada materi berbayar yang bisa ditemukan di sana. Yang tampil hanya judul dan kemampuannya, sebagai daftar isi. Petak yang levelnya terbuka penuh diatur `GRATIS` di `sumber/kurikulum.py`.

File dan API latihan untuk Python juga tinggal di situs jualan, di `latihan/`. Notebook dan modul API mengambilnya dari sana tanpa login, jadi situs jualan harus tetap hidup walaupun yang dipakai hanya situs lengkapnya.

Progres di browser disimpan dengan nama berbeda, `coba-bdh:` di situs jualan dan `bdh:` di situs lengkap. Pindah dari gratis ke lengkap selalu lewat kode di halaman Progres.

| Yang ingin diubah | File |
|---|---|
| Harga dan nomor WhatsApp | `sumber/penawaran/isi.toml`. Selama nomornya kosong, versi lengkapnya ditulis "Belum dibuka" |
| Tulisan halaman penawaran | `sumber/penawaran/index.html` |
| Tampilan khusus situs jualan | `sumber/penawaran/jual.css` |
| Gambar pratinjau tautan di WhatsApp | `sumber/penawaran/og.html`, hasilnya `og.jpg` |
| Alamat situs dan file latihan | `sumber/alamat.py` |
| Bagian yang hanya untuk salah satu situs | diapit `<!--lengkap-->`..`<!--/lengkap-->` atau `<!--demo-->`..`<!--/demo-->` di file sumbernya |

### Memasang situs jualan

```
python sumber/bangun.py
python sumber/pasang_jualan.py ../SantosaAcademy
```

Lalu commit dan push repo `SantosaAcademy`. Skripnya hanya menyentuh file yang pernah ia pasang sendiri (daftarnya di `.situs-jualan.txt`), jadi porto di `/clorance/` dan folder lain di sana tidak ikut berubah.

### Memasang situs lengkap di Cloudflare Pages

| Pengaturan | Isi |
|---|---|
| Root directory | kosong |
| Build command | kosong |
| Build output directory | `/` |
| Variables and Secrets | `RAHASIA` (jenis Secret, minimal 20 huruf), `DICABUT` kalau perlu, `JUALAN` kalau alamat situs jualannya bukan santosaacademy.online |
| Runtime, Fail open / closed | Fail closed |
| Custom domain | `kelas.santosaacademy.online` |

Kalau `RAHASIA` belum diisi, situsnya terkunci, bukan bocor.

### Kode pembeli

Gerbangnya `functions/_middleware.js`. Pemilik masuk dengan isi `RAHASIA`, lalu membuka `/kelola`: tulis nama pembelinya, centang batu yang dibeli, dan salin pesannya. Batu yang tidak dicentang tetap terkunci, termasuk ujian, lembar kerja, bank soal, dan kunci jawabannya. Proyek dan ujian akhir terbuka kalau sepuluh batunya lengkap.

- Bentuk kodenya `NAMA-BB-XXXX-XXXX-XXXX-XXXX`. Dua huruf `BB` adalah daftar batunya, dan sisanya tanda tangan, jadi nama dan batunya tidak bisa diubah sendiri.
- Nama dan batu yang sama selalu menghasilkan kode yang sama. Tidak ada daftar pembeli di server, jadi catat sendiri siapa membeli apa. Kalau ada dua pembeli bernama sama, bedakan dengan nama belakang atau angka.
- Pembeli menambah batu: buat kode baru dengan nama yang sama, centang batu lama dan barunya.
- Mencabut akses seseorang: tulis namanya di `DICABUT` (pisahkan dengan koma), lalu jalankan ulang pemasangannya. Simpanan offline di perangkatnya terhapus saat ia membuka situsnya lagi.
- Mengganti `RAHASIA` mematikan semua kode lama sekaligus. `/keluar` untuk keluar dari satu perangkat.

## Mengubah isi

Semua sumber ada di folder `sumber/`. File `*.html` di folder utama adalah hasil, jadi jangan diedit langsung karena akan tertimpa.

| Yang ingin diubah | File |
|---|---|
| Petak, urutan modul, level, nama, kemampuan, peta belajar | `sumber/kurikulum.py` |
| Materi | `sumber/konten/*.md`, dan `*.html` untuk modul lama Excel dan HR |
| Tambahan untuk modul berformat HTML | `sumber/tambahan/<kode>.md` |
| Soal kuis 1-10 modul lama | bagian `===KUIS===` di akhir file `.md`, atau `sumber/kuis/*.json` untuk modul HTML |
| Soal kuis 11-30, dan semua soal petak baru | `sumber/bank/*.txt`, satu bagian `## da-01` per modul |
| Ujian praktik | `sumber/praktik/<petak>-l<level>.md`, formatnya dijelaskan di `sumber/ujian_praktik.py` |
| Hitungan yang dipakai materi dan ujian | `sumber/praktik/bantu.py` |
| Proyek tanpa panduan | `sumber/proyek/*.md`, formatnya dijelaskan di `sumber/proyek.py` |
| Arti tiap kolom di halaman Dataset | `sumber/kamus.py` |
| Diagram | `sumber/gambar.py` |
| Beranda, peta belajar, dataset, ujian, progres, lembar kerja, unduhan | `sumber/halaman/*.html` |
| Halaman tiap petak: `excel`, `statistik`, `marketing`, dan seterusnya | fungsi `kotak()` di `sumber/bangun.py` |
| Warna, huruf, tata letak | `assets/batu.css`, dijelaskan di `DESIGN.md` |
| Pindah halaman | `assets/pindah.js`, dan bagian 2b di `assets/batu.css` |
| Animasi penutup | `assets/tamat.js` |

Setelah mengubah, bangun ulang:

```bash
pip install pandas openpyxl xlsxwriter scipy statsmodels scikit-learn matplotlib requests markdown pygments
python sumber/bangun.py
python -m http.server 8000                      # situs lengkap di http://localhost:8000
python -m http.server 8001 --directory jualan   # situs jualan di http://localhost:8001
```

`bangun.py` menjalankan setiap query dan kode Python di materi, jadi hasil yang tampil di halaman selalu berasal dari data. Kalau ada kode yang salah, proses berhenti dan menunjukkan letaknya. `python sumber/bangun.py sq-05` hanya membangun satu modul untuk melihat hasilnya cepat. Jalankan yang lengkap sebelum menyimpan ke GitHub.

## Format khusus di file .md

- ` ```sql run ` menjalankan query dan menampilkan kotak yang bisa diubah pembaca. ` ```sql ` hanya menampilkan.
- ` ```python run ` menjalankan kode dan menampilkan hasilnya. Tambahkan `galat` kalau kodenya memang sengaja error.
- `:::soal S1.1 sql` ... `---` ... `:::` membuat soal. Bagian setelah `---` adalah jawabannya, dan otomatis masuk ke Kunci jawaban. Jenisnya `sql` (kantor.db), `toko` (toko-online.db), `python`, `teks`, atau `angka` (isian yang diperiksa di tempat).
- `{{=ekspresi|desimal}}` dan `[[batang ...]]`, `[[garis ...]]`, `[[histo ...]]`, `[[tabel ...]]` dihitung dari data latihan saat dibangun. Berlaku untuk petak Power BI, Statistik, EDA, Marketing, Sales, dan Keuangan.
- `{{gambar:nama}}` memasukkan diagram dari `gambar.py`.
- Di `sumber/tambahan/`, `@@ sesudah: Judul`, `@@ sebelum: Judul`, dan `@@ ganti: Judul` menentukan letak potongannya.

## Data latihan

`bangun.py` membuat `kantor.db`, file JSON, dan file bulanan. Dua file Excel lanjutan dibuat terpisah karena butuh LibreOffice untuk menghitung rumusnya: `sumber/buat_penjualan.py` dan `sumber/buat_hr_lanjutan.py`.

`sumber/buat_toko.py` membuat data toko online: `toko-online.db` yang rapi dan `toko-online-mentah.zip` yang berantakan. `python sumber/buat_toko.py powerbi` membuat `toko-powerbi.zip`, tujuh CSV rapi untuk petak Power BI. `sumber/buat_bisnis.py` membuat `latihan-bisnis.xlsx`, tiga belas sheet untuk Marketing, Sales, dan Keuangan yang angkanya cocok dengan toko yang sama. Pola yang ditanam di dalamnya dijelaskan di awal file itu, jadi jangan dibaca sebelum mengerjakan soalnya.

Kunci ujian praktik tidak ditulis tangan. `python sumber/ujian_praktik.py` menghitung dan menampilkan semuanya dari file latihan.

## Menambah modul

Kode progres menyimpan progres berdasarkan posisi. Jadi modul baru harus ditambahkan di **akhir** `URUTAN_KODE` di `kurikulum.py`, dan urutan lamanya tidak boleh berubah. Setelah itu buat versi tata letak baru di `assets/progress-core.js`.

## Gambar batu

Batunya dirender sendiri dengan Blender. Skripnya ada di `sumber/batu/`: `batu.py` merender, `olah.py` mengubah hasilnya jadi WebP.

## Lisensi pihak ketiga

[sql.js](https://github.com/sql-js/sql.js) (MIT). Huruf Gantari, Hanken Grotesk, dan Atkinson Hyperlegible Mono (SIL Open Font License).
