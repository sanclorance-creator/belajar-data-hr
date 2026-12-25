# Belajar Data & HR

Situs belajar pribadi: Excel, SQL, Python, dan HR, dari Beginner sampai Senior. Isinya 48 modul (sekitar 82 jam), 16 ujian teori, 16 ujian praktik berisi 128 soal, dan 10 proyek tanpa panduan. Ada juga jalur tambahan Power BI, 12 modul sekitar 28 jam. Kuisnya 1.800 soal, 30 untuk tiap modul. Semua contoh memakai data fiktif: PT Kantor Maju Bersama dan Toko Maju Online.

**Situs:** https://kelas.santosaacademy.online, dan versi gratisnya di https://belajar.santosaacademy.online

Setiap jalur adalah satu batu akik. Batunya mulai dari bongkahan dan terasah tiap kali satu level lulus, sampai jadi cincin. Kalau keempatnya jadi, ada animasi penutup yang tidak bisa dibuka sebelum itu.

| Batu | Jalur | Kekuatan |
|---|---|---|
| Bacan | Excel | Membuat angka berantakan jadi jawaban |
| Spiritus | SQL | Bertanya langsung ke database |
| Fire Opal | Python | Kerja sekali, jalan berkali-kali |
| Raflesia | HR | Paham orang di balik datanya |

Power BI sengaja tidak punya batu dan tidak ikut syarat animasi penutup.

## Dua situs dari satu sumber

`python sumber/bangun.py` membuat keduanya sekaligus, jadi perbaikan di materi selalu masuk ke dua-duanya.

| | Situs lengkap | Situs jualan |
|---|---|---|
| Isinya | semuanya | level Beginner dan halaman penawaran |
| Hasil bangun | folder utama | folder `jualan/` |
| Alamat | https://kelas.santosaacademy.online | https://belajar.santosaacademy.online |
| Yang bisa membuka | pemilik dan pembeli, dengan kode | semua orang |

Halaman di atas level Beginner tidak pernah dibuat di `jualan/`, jadi tidak ada materi berbayar yang bisa ditemukan di sana. Yang tampil hanya judul dan kemampuannya, sebagai daftar isi.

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

### Memasang di Cloudflare Pages

Dua proyek dari repo yang sama:

| Pengaturan | Situs lengkap | Situs jualan |
|---|---|---|
| Root directory | kosong | `jualan` |
| Build command | kosong | kosong |
| Build output directory | `/` | `/` |
| Variables and Secrets | `RAHASIA` (jenis Secret, minimal 20 huruf), `DICABUT` kalau perlu | tidak ada |
| Runtime, Fail open / closed | Fail closed | biarkan |
| Custom domain | `kelas.santosaacademy.online` | `belajar.santosaacademy.online` |

Kalau `RAHASIA` belum diisi, atau Root directory situs jualan lupa diisi, yang terjadi adalah situsnya terkunci, bukan bocor.

### Kode pembeli

Gerbangnya `functions/_middleware.js`. Pemilik masuk dengan isi `RAHASIA`, lalu membuka `/kelola` untuk membuat kode. Satu nama selalu menghasilkan kode yang sama, jadi tidak ada daftar yang disimpan di server. Untuk mencabut akses seseorang, tulis nama di kodenya ke `DICABUT`, lalu jalankan ulang pemasangannya. Mengganti `RAHASIA` mematikan semua kode lama sekaligus. `/keluar` untuk keluar dari satu perangkat.

## Mengubah isi

Semua sumber ada di folder `sumber/`. File `*.html` di folder utama adalah hasil, jadi jangan diedit langsung karena akan tertimpa.

| Yang ingin diubah | File |
|---|---|
| Urutan modul, level, nama, kemampuan | `sumber/kurikulum.py` |
| Materi | `sumber/konten/*.md`, dan `*.html` untuk modul lama Excel dan HR |
| Tambahan untuk modul berformat HTML | `sumber/tambahan/<kode>.md` |
| Soal kuis 1-10 | bagian `===KUIS===` di akhir file `.md`, atau `sumber/kuis/*.json` untuk modul HTML |
| Soal kuis 11-30 | `sumber/bank/*.txt`, satu bagian `## da-01` per modul |
| Ujian praktik | `sumber/praktik/<jalur>-l<level>.md`, formatnya dijelaskan di `sumber/ujian_praktik.py` |
| Proyek tanpa panduan | `sumber/proyek/*.md`, formatnya dijelaskan di `sumber/proyek.py` |
| Jalur Power BI | `sumber/konten/pb-*.md`, kuisnya `sumber/bank/pb-*.txt`, daftar modulnya `BONUS` dan `MODUL_BONUS` di `sumber/kurikulum.py` |
| Diagram | `sumber/gambar.py` |
| Beranda, ujian, progres, lembar kerja, unduhan | `sumber/halaman/*.html` |
| Halaman tiap batu: `excel`, `sql`, `python`, `hr` | fungsi `kotak()` di `sumber/bangun.py` |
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
- `:::soal S1.1 sql` ... `---` ... `:::` membuat soal. Bagian setelah `---` adalah jawabannya, dan otomatis masuk ke Kunci jawaban. Jenisnya `sql`, `python`, `teks`, atau `angka` (khusus Power BI, isian yang diperiksa di tempat).
- `{{=ekspresi|desimal}}` dan `[[batang ...]]`, `[[garis ...]]`, `[[tabel ...]]` di materi Power BI dihitung dari data toko online saat dibangun.
- `{{gambar:nama}}` memasukkan diagram dari `gambar.py`.
- Di `sumber/tambahan/`, `@@ sesudah: Judul`, `@@ sebelum: Judul`, dan `@@ ganti: Judul` menentukan letak potongannya.

## Data latihan

`bangun.py` membuat `kantor.db`, file JSON, dan file bulanan. Dua file Excel lanjutan dibuat terpisah karena butuh LibreOffice untuk menghitung rumusnya: `sumber/buat_penjualan.py` dan `sumber/buat_hr_lanjutan.py`.

`sumber/buat_toko.py` membuat data toko online: `toko-online.db` yang rapi dan `toko-online-mentah.zip` yang berantakan. `python sumber/buat_toko.py powerbi` membuat `toko-powerbi.zip`, tujuh CSV rapi untuk jalur Power BI. Pola yang ditanam di dalamnya dijelaskan di awal file itu, jadi jangan dibaca sebelum mengerjakan soalnya.

Kunci ujian praktik tidak ditulis tangan. `python sumber/ujian_praktik.py` menghitung dan menampilkan semuanya dari file latihan.

## Menambah modul

Kode progres menyimpan progres berdasarkan posisi. Jadi modul baru harus ditambahkan di **akhir** `URUTAN_KODE` di `kurikulum.py`, dan urutan lamanya tidak boleh berubah. Setelah itu buat versi tata letak baru di `assets/progress-core.js`.

## Gambar batu

Batunya dirender sendiri dengan Blender. Skripnya ada di `sumber/batu/`: `batu.py` merender, `olah.py` mengubah hasilnya jadi WebP.

## Lisensi pihak ketiga

[sql.js](https://github.com/sql-js/sql.js) (MIT). Huruf Gantari, Hanken Grotesk, dan Atkinson Hyperlegible Mono (SIL Open Font License).
