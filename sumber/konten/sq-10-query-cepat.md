<!--
judul: Query cepat: indeks dan rencana kerja
ringkas: Membaca EXPLAIN QUERY PLAN, memasang indeks di kolom yang tepat, dan menulis ulang query yang lambat.
-->
# Query cepat: indeks dan rencana kerja

**Tujuan modul:** tahu kenapa sebuah query lambat dan memperbaikinya dengan alasan, bukan dengan menebak. Kamu akan membaca rencana kerja database, memasang indeks, dan mengenali cara menulis yang diam-diam mematikan indeks.

## Apa yang sebenarnya dikerjakan database

SQL hanya menyebut apa yang kamu mau. Cara mencarinya diputuskan database lewat rencana kerja, dan kamu bisa mengintipnya dengan menaruh `EXPLAIN QUERY PLAN` di depan query.

```sql run
EXPLAIN QUERY PLAN
SELECT * FROM karyawan WHERE departemen = 'IT';
```

```sql run
EXPLAIN QUERY PLAN
SELECT * FROM karyawan WHERE id = 'KRY-0100';
```

Lihat kolom `detail`. Yang pertama `SCAN`: semua baris dibaca satu per satu. Yang kedua `SEARCH ... USING INDEX`: database langsung melompat ke barisnya, karena `PRIMARY KEY` otomatis punya indeks.

{{gambar:sql_indeks}}

Di tabel 300 baris, bedanya tidak terasa. Supaya terasa, kita butuh tabel yang besar. Kotak di bawah membuat 200.000 baris absensi, lalu mencari satu orang. Perhatikan waktu yang muncul di bawah hasilnya setelah kamu menekan Jalankan.

```sql run
CREATE TABLE absensi AS
WITH RECURSIVE n (i) AS (VALUES (1) UNION ALL SELECT i + 1 FROM n WHERE i < 200000)
SELECT i AS absen_id,
       printf('KRY-%04d', 1 + (i * 7919) % 300)      AS karyawan_id,
       date('2024-01-01', '+' || (i % 1000) || ' days') AS tanggal
FROM n;

EXPLAIN QUERY PLAN
SELECT COUNT(*) FROM absensi WHERE karyawan_id = 'KRY-0100';
```

Rencananya `SCAN absensi`. Untuk menemukan 667 baris milik satu orang, database membuka 200.000 baris.

## Memasang indeks

Indeks adalah salinan kecil berisi kolom yang kamu pilih, disimpan terurut, dengan penunjuk ke baris aslinya. Persis seperti indeks di belakang buku.

```sql run
CREATE TABLE absensi AS
WITH RECURSIVE n (i) AS (VALUES (1) UNION ALL SELECT i + 1 FROM n WHERE i < 200000)
SELECT i AS absen_id, printf('KRY-%04d', 1 + (i * 7919) % 300) AS karyawan_id,
       date('2024-01-01', '+' || (i % 1000) || ' days') AS tanggal
FROM n;

CREATE INDEX idx_absensi_orang_tanggal ON absensi (karyawan_id, tanggal);

EXPLAIN QUERY PLAN
SELECT COUNT(*) FROM absensi
WHERE karyawan_id = 'KRY-0100' AND tanggal >= '2025-01-01' AND tanggal < '2025-02-01';
```

Sekarang `SEARCH ... USING COVERING INDEX`. Kata *covering* artinya semua kolom yang dibutuhkan query sudah ada di indeks, jadi tabel aslinya tidak perlu dibuka sama sekali. Di laptop biasa, pencarian seperti ini turun dari sekitar sepuluh milidetik jadi kurang dari satu. Pada tabel ratusan juta baris, bedanya menit dan milidetik.

## Urutan kolom di indeks menentukan

Indeks `(karyawan_id, tanggal)` terurut seperti buku telepon: menurut nama belakang dulu, baru nama depan. Mencari semua orang bermarga Santoso mudah. Mencari semua orang bernama depan Ayu berarti membaca seluruh buku.

| Query menyaring | Indeks `(karyawan_id, tanggal)` terpakai? |
|---|---|
| `karyawan_id = ...` | ya |
| `karyawan_id = ... AND tanggal >= ...` | ya, dan paling cocok |
| `tanggal >= ...` saja | tidak bisa untuk melompat |

Patokannya: kolom yang disaring dengan `=` di depan, kolom rentang (`>=`, `BETWEEN`) di belakang.

## Tulisan yang mematikan indeks

Indeks menyimpan nilai kolom apa adanya. Begitu kolomnya dibungkus fungsi, database tidak bisa mencocokkannya lagi.

```sql run
CREATE TABLE absensi AS
WITH RECURSIVE n (i) AS (VALUES (1) UNION ALL SELECT i + 1 FROM n WHERE i < 200000)
SELECT i AS absen_id, printf('KRY-%04d', 1 + (i * 7919) % 300) AS karyawan_id,
       date('2024-01-01', '+' || (i % 1000) || ' days') AS tanggal
FROM n;
CREATE INDEX idx_tanggal ON absensi (tanggal);

EXPLAIN QUERY PLAN
SELECT COUNT(*) FROM absensi WHERE strftime('%Y', tanggal) = '2025';
```

`SCAN`. Walaupun indeksnya ada, setiap tanggal harus diubah dulu jadi tahun. Tulis ulang jadi rentang, dan kolomnya kembali polos:

```sql
WHERE tanggal >= '2025-01-01' AND tanggal < '2026-01-01'
```

Coba ganti baris `WHERE` di kotak atas dengan ini, lalu jalankan. Rencananya berubah jadi `SEARCH`.

| Lambat | Cepat | Alasannya |
|---|---|---|
| `strftime('%Y', tgl) = '2025'` | `tgl >= '2025-01-01' AND tgl < '2026-01-01'` | kolom tidak dibungkus fungsi |
| `gaji * 12 > 100000000` | `gaji > 100000000 / 12` | hitungannya dipindah ke sisi angka |
| `UPPER(email) = 'A@B.ID'` | simpan email huruf kecil, atau buat indeks pada `UPPER(email)` | indeks harus sama dengan yang dicari |
| `nama LIKE '%santoso'` | `nama LIKE 'santoso%'` | awalan bisa dilompati, akhiran tidak |
| `WHERE a = 1 OR b = 2` | dua query dengan `UNION ALL` | tiap bagian bisa memakai indeksnya sendiri |

## Subquery berkorelasi di tabel besar

```sql run
EXPLAIN QUERY PLAN
SELECT nama,
       (SELECT AVG(b.gaji_pokok) FROM karyawan AS b WHERE b.departemen = a.departemen) AS rata
FROM karyawan AS a;
```

`CORRELATED SCALAR SUBQUERY` di atas `SCAN` berarti: untuk setiap baris luar, seluruh tabel dibaca lagi. Tiga ratus kali tiga ratus masih 90 ribu. Seratus ribu kali seratus ribu adalah sepuluh miliar. Hitung sekali saja, lalu tempelkan:

```sql run
EXPLAIN QUERY PLAN
SELECT nama, AVG(gaji_pokok) OVER (PARTITION BY departemen) AS rata
FROM karyawan;
```

Tabelnya cukup dibaca sekali. `USE TEMP B-TREE` artinya database mengurutkan dulu menurut departemen, dan itu pun bisa dihindari kalau ada indeks di sana.

## Indeks tidak gratis

Setiap `INSERT`, `UPDATE`, dan `DELETE` juga harus memperbarui semua indeks yang terkait. Tabel dengan sepuluh indeks bisa beberapa kali lebih lambat saat diisi. Indeks juga memakan ruang.

Jadi pasang indeks kalau tiga hal ini terpenuhi:

- Tabelnya besar, puluhan ribu baris ke atas.
- Kolomnya sering muncul di `WHERE`, `JOIN`, atau `ORDER BY`.
- Kolomnya memilah banyak. Indeks pada `status` yang isinya cuma dua macam jarang membantu, karena separuh tabel tetap harus dibaca.

## Urutan memeriksa query lambat

1. **Ukur dulu.** Catat waktunya. Tanpa angka awal, kamu tidak tahu apakah perbaikanmu berguna.
2. **Lihat rencananya.** Cari `SCAN` pada tabel besar.
3. **Kurangi yang diambil.** `SELECT *` memaksa database membuka semua kolom. Sebut kolom yang dibutuhkan saja.
4. **Saring secepat mungkin.** Pindahkan `WHERE` ke dalam `WITH`, sebelum `JOIN`, supaya yang digabung sedikit.
5. **Ringkas sebelum menggabungkan.** Hitung per departemen dulu, baru gabungkan enam baris itu.
6. **Baru pasang indeks.** Lalu ukur lagi.

Di PostgreSQL, perintahnya `EXPLAIN ANALYZE`, dan ia benar-benar menjalankan query lalu menampilkan waktu tiap langkah. Di MySQL 8 juga `EXPLAIN ANALYZE`. Kata yang dicari sedikit berbeda, `Seq Scan` untuk membaca semua dan `Index Scan` untuk melompat, tapi cara berpikirnya sama.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Sudah ada indeks tapi tetap `SCAN` | kolom dibungkus fungsi, atau urutan kolom indeksnya salah | tulis ulang jadi rentang, susun ulang indeks |
| Cepat di laptop, lambat di server | datanya beda ukuran | uji dengan data sebesar aslinya |
| Mengisi data jadi lambat | terlalu banyak indeks | hapus indeks yang tidak pernah dipakai |
| Laporan tiap pagi membebani server | menghitung ulang dari baris mentah | simpan ringkasan harian ke tabel sendiri |

## Latihan SQL-10

:::soal 10.1 sql
Tampilkan rencana kerja untuk query yang mencari semua kandidat dari sumber `Referral` di tabel `rekrutmen`. Pilih semua kolomnya.
---
EXPLAIN QUERY PLAN
SELECT * FROM rekrutmen WHERE sumber = 'Referral';
:::

:::soal 10.2 sql
Buat indeks bernama `idx_sumber` pada kolom `sumber` di `rekrutmen`, lalu tampilkan lagi rencana kerja query yang sama. Rencananya harus berubah jadi `SEARCH`.
---
CREATE INDEX idx_sumber ON rekrutmen (sumber);
EXPLAIN QUERY PLAN
SELECT * FROM rekrutmen WHERE sumber = 'Referral';
:::

:::soal 10.3 sql
Query ini tidak bisa memakai indeks: `SELECT COUNT(*) AS n FROM karyawan WHERE strftime('%Y', tanggal_masuk) = '2025'`. Tulis ulang supaya kolomnya tidak dibungkus fungsi. Hasilnya harus sama.
---
SELECT COUNT(*) AS n
FROM karyawan
WHERE tanggal_masuk >= '2025-01-01' AND tanggal_masuk < '2026-01-01';
:::

:::soal 10.4 sql
Tulis ulang tanpa subquery berkorelasi: tampilkan `nama` dan `rata` (rata-rata gaji departemennya, dibulatkan) untuk semua Manager aktif, dengan rata-rata dihitung dari seluruh karyawan aktif di departemen itu. Urut menurut nama.
---
WITH rata_dep AS (
  SELECT departemen, ROUND(AVG(gaji_pokok)) AS rata
  FROM karyawan
  WHERE status = 'Aktif'
  GROUP BY departemen
)
SELECT k.nama, r.rata
FROM karyawan AS k
JOIN rata_dep AS r ON r.departemen = k.departemen
WHERE k.status = 'Aktif' AND k.level = 'Manager'
ORDER BY k.nama;
:::
===KUIS===
?? Di `EXPLAIN QUERY PLAN`, apa arti `SCAN` pada tabel satu juta baris?
= Semua baris dibaca untuk menemukan yang dicari
- Database memakai indeks yang sudah ada
- Hasilnya sudah tersimpan di memori
- Tabelnya sedang dikunci oleh pengguna lain
> `SCAN` membaca semuanya, `SEARCH` melompat lewat indeks.
?? Indeks `(departemen, tanggal)` paling membantu untuk query yang mana?
= `WHERE departemen = 'IT' AND tanggal >= '2026-01-01'`
- `WHERE tanggal >= '2026-01-01'`
- `WHERE strftime('%Y', tanggal) = '2026'`
- `WHERE UPPER(departemen) = 'IT'`
> Kolom pertama disaring dengan `=`, kolom kedua dengan rentang. Itu urutan yang paling cocok.
?? Kenapa `WHERE strftime('%Y', tanggal) = '2025'` tidak memakai indeks pada `tanggal`?
= Kolomnya dibungkus fungsi, sedangkan indeks menyimpan nilai aslinya
- Tahun harus ditulis sebagai angka, sedangkan indeks menyimpan teks
- Indeks tidak bisa dipasang pada kolom tanggal
- `strftime` hanya bekerja di `SELECT`
> Tulis sebagai rentang: `tanggal >= '2025-01-01' AND tanggal < '2026-01-01'`.
?? Apa kerugian memasang banyak indeks?
= Menambah dan mengubah data jadi lebih lambat
- Hasil query jadi tidak urut
- `SELECT` tidak bisa lagi membaca semua kolom
- Kunci utama tabelnya ikut berubah
> Setiap perubahan data harus dicatat juga di semua indeksnya.
?? Kolom `status` hanya berisi Aktif dan Keluar, masing-masing separuh tabel. Indeks di kolom itu?
= Jarang membantu, karena separuh tabel tetap harus dibaca
- Wajib, karena sering dipakai di `WHERE`
- Tidak bisa dibuat untuk kolom teks
- Selalu membantu, bahkan lebih cepat daripada indeks pada `id`
> Indeks berguna kalau saringannya menyisakan sedikit baris.
?? Apa langkah pertama saat sebuah query dilaporkan lambat?
= Mengukur waktunya dan melihat rencana kerjanya
- Memasang indeks di semua kolom `WHERE`
- Mengganti `JOIN` dengan subquery
- Meminta server yang lebih besar
> Tanpa angka awal dan rencana kerja, perbaikan apa pun hanya tebakan.
?? `USING COVERING INDEX` berarti apa?
= Semua kolom yang dibutuhkan ada di indeks, tabelnya tidak dibuka
- Indeksnya menutupi seluruh baris di tabel, termasuk yang sudah dihapus
- Indeksnya dibuat otomatis oleh database
- Dua indeks dipakai sekaligus
> Itu bentuk pencarian tercepat, karena satu langkah membuka tabel dilewati.
?? Mana yang bisa memakai indeks pada `nama`?
= `nama LIKE 'Santo%'`
- `nama LIKE '%santo'`
- `LENGTH(nama) = 10`
- `SUBSTR(nama, 1, 5) = 'Santo'`
> Awalan yang diketahui bisa dilompati, seperti mencari di kamus. Akhiran memaksa membaca semuanya.
?? Subquery berkorelasi lambat di tabel besar karena apa?
= Ia dijalankan ulang untuk setiap baris di luar
- Ia selalu menghapus indeks sementara
- Ia hanya boleh menghasilkan satu kolom
- Ia tidak bisa memakai fungsi agregat
> Hitung sekali dengan `WITH` atau window function, lalu tempelkan hasilnya.
?? Kenapa `SELECT *` sebaiknya dihindari di laporan?
= Database membuka semua kolom walaupun hanya sedikit yang dipakai
- Urutan kolom dan barisnya selalu acak setiap kali query dijalankan
- Tanda bintang hanya dikenal SQLite
- Baris kembar ikut terbawa ke hasil
> Selain lebih berat, hasilnya juga berubah diam-diam kalau ada kolom baru di tabelnya.
