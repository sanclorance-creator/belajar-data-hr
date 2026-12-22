<!--
judul: SQL-01 Mengambil data
ringkas: Menulis query SQL pertama: memilih kolom, menyaring baris, mengurutkan, dan menangani sel kosong.
-->
# Mengambil data dengan SELECT

**Tujuan modul:** menulis query SQL pertamamu, memilih kolom dan baris yang kamu butuhkan, dan paham kenapa sel kosong diperlakukan khusus.

Di kantor, data karyawan jarang datang sebagai file Excel yang rapi. Biasanya data itu tersimpan di **database**, dan orang yang butuh harus memintanya. SQL (*Structured Query Language*) adalah bahasa untuk meminta. Satu permintaan disebut **query**.

Kamu tidak perlu memasang apa pun. Setiap kotak query di modul ini bisa diubah dan dijalankan langsung di halaman. Isinya data PT Kantor Maju Bersama, sama dengan file Excel yang sudah kamu kenal, dan data aslinya tidak akan rusak apa pun yang kamu ketik.

## 1. Empat tabel yang akan kamu pakai

Database adalah kumpulan **tabel**. Satu tabel mirip satu sheet: tiap baris satu orang atau kejadian, tiap kolom satu keterangan.

| Tabel | Isi | Baris |
|---|---|---|
| `karyawan` | Semua orang yang pernah atau masih bekerja | 300 |
| `departemen` | Nama departemen, ID kepalanya, dan target jumlah orang | 7 |
| `rekrutmen` | Pelamar sepanjang 2026 | 240 |
| `survei` | Jawaban survei engagement anonim | 250 |

Nama kolomnya sama dengan di Excel, hanya ditulis huruf kecil: `nama`, `departemen`, `gaji_pokok`, `status`, dan seterusnya. Tabel `departemen` baru ada di jalur ini, dan akan dipakai di SQL-03.

## 2. Query pertama

```sql run
SELECT nama, departemen, kota
FROM karyawan
LIMIT 5;
```

Bacanya: *ambil kolom nama, departemen, dan kota, dari tabel karyawan, cukup 5 baris.*

- `SELECT` diikuti nama kolom, dipisah koma. Tidak ada koma setelah kolom terakhir.
- `FROM` diikuti nama tabel.
- `LIMIT` membatasi jumlah baris. Biasakan memakainya saat baru kenalan dengan sebuah tabel, karena tabel di kantor bisa berisi jutaan baris.
- Titik koma menandai akhir query.

Coba ganti `kota` jadi `level`, lalu jalankan lagi. Setelah itu coba `SELECT *`. Tanda bintang berarti semua kolom.

> Huruf besar pada `SELECT` dan `FROM` hanya kebiasaan supaya mudah dibaca. `select nama from karyawan` juga jalan.

## 3. Menyaring baris dengan WHERE

{{gambar:sql_select}}

`WHERE` bekerja seperti Filter di Excel. Hanya baris yang memenuhi syarat yang ikut keluar.

```sql run
SELECT nama, departemen, gaji_pokok
FROM karyawan
WHERE status = 'Aktif'
  AND gaji_pokok >= 20000000
ORDER BY gaji_pokok DESC;
```

Dua hal yang paling sering bikin error:

- **Teks diapit kutip satu**, seperti `'Aktif'`. Angka tidak perlu kutip dan tidak boleh memakai titik atau koma ribuan: `20000000`, bukan `20.000.000`.
- **Teks harus persis sama**, termasuk huruf besar-kecilnya. `'aktif'` tidak akan menemukan `'Aktif'`.

### Operator yang sering dipakai

| Tulis | Artinya | Contoh |
|---|---|---|
| `=` dan `<>` | sama dengan, tidak sama dengan | `level <> 'Staff'` |
| `>` `>=` `<` `<=` | perbandingan | `rating_kinerja >= 4` |
| `BETWEEN a AND b` | di antara a dan b, keduanya ikut | `gaji_pokok BETWEEN 8000000 AND 10000000` |
| `IN (...)` | salah satu dari daftar | `kota IN ('Bandung', 'Medan')` |
| `LIKE` | cocok dengan pola, `%` berarti teks apa saja | `nama LIKE 'Ayu%'` |

Tanggal di database ini ditulis `'YYYY-MM-DD'`. Karena urutannya tahun, bulan, hari, tanggal bisa dibandingkan seperti biasa:

```sql run
SELECT nama, departemen, tanggal_masuk
FROM karyawan
WHERE tanggal_masuk BETWEEN '2026-01-01' AND '2026-03-31'
  AND status = 'Aktif'
ORDER BY tanggal_masuk;
```

## 4. AND, OR, dan pentingnya kurung

Misalnya kamu diminta menghitung karyawan **aktif** di Sales dan IT. Versi pertama yang biasanya terpikir:

```sql run
SELECT COUNT(*) AS jumlah
FROM karyawan
WHERE departemen = 'Sales' OR departemen = 'IT'
  AND status = 'Aktif';
```

Hasilnya 96, padahal menurut DA-03 dan DA-06 karyawan aktif Sales ada 28 dan IT ada 23. Totalnya harusnya 51. (`COUNT(*)` menghitung jumlah baris. Pembahasannya ada di SQL-02.)

{{gambar:sql_andor}}

Database mengerjakan `AND` lebih dulu daripada `OR`, seperti perkalian yang didahulukan dari penjumlahan. Tambahkan kurung:

```sql run
SELECT COUNT(*) AS jumlah
FROM karyawan
WHERE (departemen = 'Sales' OR departemen = 'IT')
  AND status = 'Aktif';
```

Query yang salah tadi tidak menampilkan error sama sekali, hanya angka yang keliru. Karena itu, selalu cocokkan hasil query dengan angka yang sudah kamu tahu. Untuk kasus ini, `departemen IN ('Sales', 'IT')` lebih pendek dan tidak butuh kurung.

## 5. NULL: sel yang kosong

`NULL` artinya **tidak ada isinya**. Kolom `tanggal_keluar` bernilai NULL untuk orang yang masih bekerja. NULL bukan nol dan bukan teks kosong, jadi tidak bisa dicari dengan `=`:

```sql run
SELECT COUNT(*) AS jumlah
FROM karyawan
WHERE tanggal_keluar = NULL;
```

Hasilnya 0. Bagi SQL, membandingkan sesuatu dengan "tidak diketahui" jawabannya juga tidak diketahui, jadi tidak ada baris yang lolos. Gunakan `IS NULL` atau `IS NOT NULL`:

```sql run
SELECT COUNT(*) AS jumlah
FROM karyawan
WHERE tanggal_keluar IS NULL;
```

Sekarang 179, sama dengan jumlah karyawan aktif.

Efek yang lebih halus: `WHERE alasan_keluar <> 'Gaji'` tidak ikut mengambil karyawan aktif, karena alasan keluar mereka NULL. Kalau hasil saringanmu lebih sedikit dari dugaan, cek dulu apakah kolomnya punya NULL.

## 6. Mengurutkan dan membuang yang kembar

`ORDER BY` mengurutkan. Tambahkan `DESC` untuk urutan dari besar ke kecil. Kamu bisa mengurutkan berdasarkan beberapa kolom:

```sql run
SELECT nama, kota, rating_kinerja
FROM karyawan
WHERE status = 'Aktif' AND departemen = 'IT'
ORDER BY rating_kinerja DESC, nama;
```

`DISTINCT` membuang nilai kembar. Ini cara tercepat melihat isi sebuah kolom, seperti membuka daftar centang di Filter Excel:

```sql run
SELECT DISTINCT kota
FROM karyawan
ORDER BY kota;
```

## 7. Kesalahan yang paling sering

| Pesan atau gejala | Penyebab yang biasanya benar |
|---|---|
| `syntax error` di dekat `FROM` | Ada koma sesudah kolom terakhir |
| `no such column: Aktif` | Lupa kutip satu, jadi dikira nama kolom |
| Hasil 0 baris | Huruf besar-kecil tidak sama, atau memakai `= NULL` |
| Hasil terlalu banyak | `AND` dan `OR` dicampur tanpa kurung |

Urutan menulisnya selalu tetap: `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`. Kalau `WHERE` ditaruh sesudah `ORDER BY`, query gagal.

## 8. Latihan SQL-01

Tulis query-mu, lalu tekan tombol. Jawabanmu dibandingkan dengan hasil yang benar, dan kalau belum tepat kamu dapat petunjuk. Yang dicek adalah hasilnya, jadi cara menulis yang berbeda tetap diterima.

:::soal S1.1 sql
Tampilkan `nama` dan `level` semua karyawan aktif di departemen HR.
---
SELECT nama, level
FROM karyawan
WHERE status = 'Aktif' AND departemen = 'HR';
:::

:::soal S1.2 sql
Siapa lima karyawan aktif yang paling lama bekerja? Tampilkan `nama` dan `tanggal_masuk`, mulai dari yang paling lama.
---
SELECT nama, tanggal_masuk
FROM karyawan
WHERE status = 'Aktif'
ORDER BY tanggal_masuk
LIMIT 5;
:::

:::soal S1.3 sql
Tampilkan `nama`, `departemen`, dan `skor_engagement` karyawan aktif yang skor engagement-nya 2.5 atau kurang.
---
SELECT nama, departemen, skor_engagement
FROM karyawan
WHERE status = 'Aktif' AND skor_engagement <= 2.5;
:::

:::soal S1.4 sql
Tampilkan `nama` dan `rating_kinerja` karyawan aktif Marketing di Jakarta dengan rating 4 atau 5. Urutkan dari rating tertinggi, lalu nama sesuai abjad.
---
SELECT nama, rating_kinerja
FROM karyawan
WHERE status = 'Aktif' AND departemen = 'Marketing'
  AND kota = 'Jakarta' AND rating_kinerja >= 4
ORDER BY rating_kinerja DESC, nama;
:::

:::soal S1.5 sql
Dari tabel `rekrutmen`, tampilkan `kandidat_id`, `posisi`, dan `sumber` pelamar yang menolak penawaran. Petunjuk: lihat dulu isi kolom `status_akhir` dengan `DISTINCT`.
---
SELECT kandidat_id, posisi, sumber
FROM rekrutmen
WHERE status_akhir = 'Offer ditolak';
:::

Lanjut ke **[SQL-02 Meringkas data](sq-02-meringkas-data.html)**.
