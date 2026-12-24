# Belajar Data & HR

Situs belajar pribadi: Excel, SQL, Python, dan HR, dari Beginner sampai Senior. Isinya 48 modul, 1.440 soal kuis, 16 ujian teori, 16 ujian praktik (128 soal dengan data sungguhan), 10 proyek tanpa panduan, dan sekitar 82 jam materi. Semua contoh memakai data fiktif, PT Kantor Maju Bersama.

**Situs:** https://sanclorance-creator.github.io/belajar-data-hr/

Setiap jalur adalah satu batu akik. Batunya mulai dari bongkahan dan terasah tiap kali satu level lulus, sampai jadi cincin. Kalau keempatnya jadi, ada animasi penutup yang tidak bisa dibuka sebelum itu.

| Batu | Jalur | Kekuatan |
|---|---|---|
| Bacan | Excel | Membuat angka berantakan jadi jawaban |
| Spiritus | SQL | Bertanya langsung ke database |
| Fire Opal | Python | Kerja sekali, jalan berkali-kali |
| Raflesia | HR | Paham orang di balik datanya |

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
python -m http.server 8000   # lalu buka http://localhost:8000
```

`bangun.py` menjalankan setiap query dan kode Python di materi, jadi hasil yang tampil di halaman selalu berasal dari data. Kalau ada kode yang salah, proses berhenti dan menunjukkan letaknya. `python sumber/bangun.py sq-05` hanya membangun satu modul untuk melihat hasilnya cepat. Jalankan yang lengkap sebelum menyimpan ke GitHub.

## Format khusus di file .md

- ` ```sql run ` menjalankan query dan menampilkan kotak yang bisa diubah pembaca. ` ```sql ` hanya menampilkan.
- ` ```python run ` menjalankan kode dan menampilkan hasilnya. Tambahkan `galat` kalau kodenya memang sengaja error.
- `:::soal S1.1 sql` ... `---` ... `:::` membuat soal. Bagian setelah `---` adalah jawabannya, dan otomatis masuk ke Kunci jawaban. Jenisnya `sql`, `python`, atau `teks`.
- `{{gambar:nama}}` memasukkan diagram dari `gambar.py`.
- Di `sumber/tambahan/`, `@@ sesudah: Judul`, `@@ sebelum: Judul`, dan `@@ ganti: Judul` menentukan letak potongannya.

## Data latihan

`bangun.py` membuat `kantor.db`, file JSON, dan file bulanan. Dua file Excel lanjutan dibuat terpisah karena butuh LibreOffice untuk menghitung rumusnya: `sumber/buat_penjualan.py` dan `sumber/buat_hr_lanjutan.py`.

`sumber/buat_toko.py` membuat data toko online: `toko-online.db` yang rapi dan `toko-online-mentah.zip` yang berantakan. Pola yang ditanam di dalamnya dijelaskan di awal file itu, jadi jangan dibaca sebelum mengerjakan soalnya.

Kunci ujian praktik tidak ditulis tangan. `python sumber/ujian_praktik.py` menghitung dan menampilkan semuanya dari file latihan.

## Menambah modul

Kode progres menyimpan progres berdasarkan posisi. Jadi modul baru harus ditambahkan di **akhir** `URUTAN_KODE` di `kurikulum.py`, dan urutan lamanya tidak boleh berubah. Setelah itu buat versi tata letak baru di `assets/progress-core.js`.

## Gambar batu

Batunya dirender sendiri dengan Blender. Skripnya ada di `sumber/batu/`: `batu.py` merender, `olah.py` mengubah hasilnya jadi WebP.

## Lisensi pihak ketiga

[sql.js](https://github.com/sql-js/sql.js) (MIT). Huruf Gantari, Hanken Grotesk, dan Atkinson Hyperlegible Mono (SIL Open Font License).
