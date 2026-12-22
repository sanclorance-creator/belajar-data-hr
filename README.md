# Belajar Data & HR

Situs belajar pribadi: Excel, SQL, Python, statistik, dan HR dengan satu data fiktif, PT Kantor Maju Bersama. Isinya 27 halaman, 250 soal kuis, dan lab SQL yang berjalan di browser.

**Situs:** https://sanclorance-creator.github.io/belajar-data-hr/

## Mengubah isi

Semua sumber ada di folder `sumber/`. File `*.html` di folder utama adalah hasil, jadi jangan diedit langsung karena akan tertimpa.

| Yang ingin diubah | File |
|---|---|
| Materi | `sumber/konten/*.md` (SQL, Python) dan `*.html` (Excel, HR) |
| Soal kuis | `sumber/kuis/*.json` |
| Diagram | `sumber/gambar.py` |
| Gambar tiap modul | `sumber/sampul.py` |
| Beranda, ujian, progres, lembar kerja | `sumber/halaman/*.html` |
| Warna, huruf, tata letak | `assets/buku.css`, dijelaskan di `DESIGN.md` |
| Gradasi, sudut, bayangan, transisi | `assets/halus.css` |

Setelah mengubah, bangun ulang:

```bash
pip install pandas openpyxl scipy matplotlib markdown pygments
python sumber/bangun.py
python -m http.server 8000   # lalu buka http://localhost:8000
```

`bangun.py` menjalankan setiap query dan kode Python di materi, jadi hasil yang tampil di halaman selalu berasal dari data. Kalau ada kode yang salah, proses berhenti dan menunjukkan letaknya.

## Format khusus di file .md

- ` ```sql run ` menjalankan query dan menampilkan kotak yang bisa diubah pembaca. ` ```sql ` hanya menampilkan.
- ` ```python run ` menjalankan kode dan menampilkan hasilnya. Tambahkan `galat` kalau kodenya memang sengaja error.
- `:::soal S1.1 sql` ... `---` ... `:::` membuat soal. Bagian setelah `---` adalah jawabannya, dan otomatis masuk ke Kunci jawaban.
- `{{gambar:nama}}` memasukkan diagram dari `gambar.py`.

## Menambah modul

Tambahkan barisnya di **akhir** daftar `HALAMAN` di `bangun.py`. Urutan lama tidak boleh berubah karena Kunci Progres menyimpan progres berdasarkan posisi. Setelah itu, buat versi format kode baru di `assets/progress-core.js`.

## Lisensi pihak ketiga

[sql.js](https://github.com/sql-js/sql.js) (MIT). Huruf Besley, Atkinson Hyperlegible Next, dan Atkinson Hyperlegible Mono (SIL Open Font License).
