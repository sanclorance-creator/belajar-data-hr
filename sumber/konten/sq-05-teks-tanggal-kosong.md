<!--
judul: Teks, tanggal, dan nilai kosong
ringkas: Merapikan teks, menghitung tanggal, dan menangani nilai kosong langsung di query.
-->
# Teks, tanggal, dan nilai kosong

**Tujuan modul:** membereskan isi kolom langsung di query. Nama yang spasinya berantakan, gaji yang ditulis "Rp 13.450.000", tanggal yang harus jadi umur, dan sel kosong yang diam-diam mengacaukan rata-rata.

## Fungsi yang bekerja per baris

Di modul sebelumnya kamu memakai `COUNT` dan `AVG`. Keduanya menelan banyak baris dan memuntahkan satu angka. Fungsi di modul ini kebalikannya: tiap baris masuk, tiap baris keluar, dan jumlah barisnya tidak berubah.

```sql run
SELECT nama,
       UPPER(nama)  AS huruf_besar,
       LENGTH(nama) AS panjang,
       departemen || ', ' || kota AS lokasi
FROM karyawan
LIMIT 4;
```

Tanda `||` menyambung teks. Kalau salah satu yang disambung ternyata `NULL`, hasilnya ikut `NULL`, dan itu jebakan yang akan muncul lagi di bagian nilai kosong.

| Fungsi | Hasil | Contoh |
|---|---|---|
| `UPPER(x)`, `LOWER(x)` | huruf besar atau kecil semua | `LOWER('SALES')` jadi `sales` |
| `LENGTH(x)` | jumlah karakter | `LENGTH('Sales')` jadi 5 |
| `TRIM(x)` | membuang spasi di ujung kiri dan kanan | `TRIM(' Sales ')` jadi `Sales` |
| `REPLACE(x, a, b)` | mengganti semua a dengan b | `REPLACE('1.000', '.', '')` jadi `1000` |
| `SUBSTR(x, mulai, panjang)` | mengambil sepotong | `SUBSTR('KRY-0100', 5, 4)` jadi `0100` |
| `INSTR(x, cari)` | posisi pertama, 0 kalau tidak ada | `INSTR('Ayu Santoso', ' ')` jadi 4 |

## Memotong teks

Mau menyapa karyawan dengan nama depannya? Cari dulu posisi spasi pertama, lalu ambil semua huruf sebelum spasi itu.

```sql run
SELECT nama,
       INSTR(nama, ' ') AS posisi_spasi,
       SUBSTR(nama, 1, INSTR(nama, ' ') - 1) AS nama_depan,
       SUBSTR(nama, INSTR(nama, ' ') + 1)    AS nama_belakang
FROM karyawan
WHERE departemen = 'IT' AND level = 'Manager';
```

Baca dari dalam ke luar. `INSTR` menemukan spasi di posisi sekian, dikurangi satu supaya spasinya tidak ikut, lalu `SUBSTR` mengambil dari huruf pertama. Kalau `SUBSTR` tidak diberi panjang, ia mengambil sampai habis.

Orang yang namanya cuma satu kata akan membuat `INSTR` bernilai 0, dan nama depannya jadi kosong. Di data nyata itu sering terjadi, jadi lindungi dengan `CASE`:

```sql
CASE WHEN INSTR(nama, ' ') = 0 THEN nama
     ELSE SUBSTR(nama, 1, INSTR(nama, ' ') - 1) END
```

## Merapikan tabel yang kotor

Database latihan ini punya satu tabel yang sengaja berantakan, namanya `data_kotor`. Isinya 45 baris, tapi hanya 40 karyawan yang berbeda. Lihat dulu wujudnya:

```sql run
SELECT id, '[' || nama || ']' AS nama, departemen, kota, gaji
FROM data_kotor
LIMIT 6;
```

Kurung siku sengaja ditambahkan supaya spasi di ujung nama kelihatan. Tanpa itu, `Agus Purnomo` dan `  Agus Purnomo` tampak sama di layar, padahal bagi database keduanya orang yang berbeda.

Sekarang hitung akibatnya. Berapa macam departemen yang ada?

```sql run
SELECT departemen, COUNT(*) AS n
FROM data_kotor
GROUP BY departemen
ORDER BY n DESC;
```

Enam belas macam, padahal perusahaan ini cuma punya enam departemen yang terisi. Ada `sales`, `SALES`, `Sales`, dan ` Sales ` dengan spasi. Ada juga singkatan `Mkt` dan nama lain `Finance`.

Perbaikannya dua langkah. Samakan bentuknya dulu dengan `UPPER(TRIM(...))`, lalu terjemahkan sinonimnya dengan `CASE`:

```sql run
SELECT CASE UPPER(TRIM(departemen))
         WHEN 'MKT'             THEN 'Marketing'
         WHEN 'MARKETING'       THEN 'Marketing'
         WHEN 'FINANCE'         THEN 'Keuangan'
         WHEN 'KEUANGAN'        THEN 'Keuangan'
         WHEN 'HUMAN RESOURCES' THEN 'HR'
         WHEN 'HR'              THEN 'HR'
         WHEN 'IT'              THEN 'IT'
         WHEN 'SALES'           THEN 'Sales'
         WHEN 'OPERASIONAL'     THEN 'Operasional'
         ELSE 'CEK: ' || departemen
       END AS departemen_rapi,
       COUNT(*) AS n
FROM data_kotor
GROUP BY departemen_rapi
ORDER BY n DESC;
```

Baris `ELSE 'CEK: '` itu penjaga. Kalau bulan depan ada yang menulis `Mktg`, ia muncul sebagai `CEK: Mktg` dan kamu langsung tahu. Tanpa penjaga itu, nilainya jadi `NULL` dan hilang diam-diam dari laporan.

## Teks yang seharusnya angka

Kolom gaji di `data_kotor` berisi campuran `8250000` dan `Rp 13.450.000`. Kalau langsung diubah jadi angka, hasilnya menipu:

```sql run
SELECT gaji,
       CAST(gaji AS INTEGER) AS langsung,
       CAST(REPLACE(REPLACE(REPLACE(gaji, 'Rp', ''), '.', ''), ' ', '') AS INTEGER) AS dibersihkan
FROM data_kotor
LIMIT 5;
```

`CAST` di SQLite tidak protes saat menemui huruf. Ia membaca dari kiri, berhenti di karakter pertama yang bukan angka, dan `Rp 13.450.000` jadi 0. Di PostgreSQL kamu akan mendapat error, dan itu sebenarnya lebih baik karena salahnya ketahuan. Biasakan memeriksa: setelah `CAST`, cari baris yang hasilnya 0 tapi teks asalnya tidak kosong.

## Menghitung dengan tanggal

SQLite menyimpan tanggal sebagai teks `2026-10-23`. Bentuk ini dipilih karena kalau diurutkan sebagai teks, urutannya otomatis benar secara waktu. Itu juga alasan format `23/10/2026` buruk untuk disimpan.

```sql run
SELECT nama, tanggal_masuk,
       strftime('%Y', tanggal_masuk)      AS tahun,
       strftime('%m', tanggal_masuk)      AS bulan,
       date(tanggal_masuk, '+3 months')   AS akhir_percobaan,
       date(tanggal_masuk, 'start of month', '+1 month', '-1 day') AS akhir_bulan
FROM karyawan
WHERE tanggal_masuk >= '2026-10-01'
ORDER BY tanggal_masuk;
```

Resep akhir bulan di kolom terakhir layak dihafal: mundur ke tanggal 1, maju sebulan, mundur sehari. Cara ini tidak peduli bulannya 28, 30, atau 31 hari.

Untuk selisih, ubah tanggal jadi nomor hari dengan `julianday`, lalu kurangkan:

```sql run
SELECT nama, tanggal_lahir,
       CAST((julianday('2026-12-31') - julianday(tanggal_lahir)) / 365.25 AS INTEGER) AS usia,
       CAST((julianday('2026-12-31') - julianday(tanggal_masuk)) / 365.25 AS INTEGER) AS masa_kerja
FROM karyawan
WHERE status = 'Aktif'
ORDER BY tanggal_lahir
LIMIT 5;
```

Tanggal acuan ditulis tetap, `2026-12-31`, bukan `'now'`. Dengan begitu laporan yang sama dijalankan minggu depan tetap memberi angka yang sama. Pakai `date('now')` hanya untuk laporan yang memang harus bergerak setiap hari.

## Nilai kosong

`NULL` artinya tidak diketahui. Bukan nol, bukan teks kosong. Karena tidak diketahui, semua hitungan dan perbandingan dengannya ikut jadi tidak diketahui.

`COALESCE` mengambil nilai pertama yang tidak kosong. Ia berguna untuk tampilan:

```sql run
SELECT id, TRIM(nama) AS nama, COALESCE(kota, 'Belum diisi') AS kota
FROM data_kotor
WHERE kota IS NULL OR kota = 'Medan'
LIMIT 5;
```

Hati-hati memakainya sebelum menghitung rata-rata. Banyak pelamar belum mengikuti psikotes, jadi skornya kosong. Bandingkan dua cara ini:

```sql run
SELECT departemen,
       COUNT(*)              AS pelamar,
       COUNT(skor_psikotes)  AS ikut_tes,
       ROUND(AVG(skor_psikotes), 1)              AS rata_benar,
       ROUND(AVG(COALESCE(skor_psikotes, 0)), 1) AS rata_salah
FROM rekrutmen
GROUP BY departemen;
```

Di HR, rata-rata yang benar 66,3. Kalau yang belum tes dianggap nol, angkanya anjlok ke 26,0 dan kamu bisa salah menyimpulkan pelamar HR lemah. `AVG` sudah pintar melewati `NULL`, jadi biarkan kosong tetap kosong.

Pasangan `COALESCE` adalah `NULLIF(a, b)`: kalau a sama dengan b, hasilnya `NULL`. Gunanya mencegah pembagian dengan nol.

```sql run
SELECT departemen,
       SUM(tahap_terakhir = 'Offering')  AS ditawari,
       SUM(status_akhir = 'Diterima')    AS menerima,
       ROUND(100.0 * SUM(status_akhir = 'Diterima')
             / NULLIF(SUM(tahap_terakhir = 'Offering'), 0), 1) AS persen_menerima
FROM rekrutmen
GROUP BY departemen
ORDER BY persen_menerima DESC;
```

Di sini kebetulan semua departemen pernah memberi penawaran. Begitu ada satu yang nol, SQLite diam-diam memberi `NULL`, sedangkan PostgreSQL menghentikan query dengan pesan *division by zero*. Dengan `NULLIF`, keduanya aman.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| `WHERE kota = NULL` selalu kosong | `NULL` tidak bisa disamakan dengan apa pun | `WHERE kota IS NULL` |
| Persentase selalu 0 | bilangan bulat dibagi bilangan bulat | kalikan `100.0` dulu, bukan `100` |
| Kategori sama terhitung terpisah | spasi atau huruf besar | `UPPER(TRIM(kolom))` sebelum `GROUP BY` |
| Teks gabungan hilang | salah satu bagiannya `NULL` | bungkus tiap bagian dengan `COALESCE(x, '')` |
| Umur meleset satu tahun | dibagi 365, bukan 365,25 | pakai 365.25 lalu `CAST` ke `INTEGER` |

## Latihan SQL-05

:::soal 5.1 sql
Tampilkan `id` dan nama yang sudah dirapikan dari `data_kotor` (spasi ujung dibuang, huruf besar semua). Beri nama kolomnya `nama_rapi`. Urutkan menurut `id`.
---
SELECT id, UPPER(TRIM(nama)) AS nama_rapi
FROM data_kotor
ORDER BY id;
:::

:::soal 5.2 sql
Ada berapa karyawan aktif yang berulang tahun di tiap bulan? Tampilkan `bulan` (dua digit) dan `n`, urutkan menurut bulan.
---
SELECT strftime('%m', tanggal_lahir) AS bulan, COUNT(*) AS n
FROM karyawan
WHERE status = 'Aktif'
GROUP BY bulan
ORDER BY bulan;
:::

:::soal 5.3 sql
Hitung rata-rata gaji di `data_kotor` setelah gajinya dibersihkan jadi angka. Bulatkan ke rupiah penuh, beri nama `rata`.
---
SELECT ROUND(AVG(CAST(REPLACE(REPLACE(REPLACE(gaji, 'Rp', ''), '.', ''), ' ', '') AS INTEGER))) AS rata
FROM data_kotor;
:::

:::soal 5.4 sql
Tampilkan nama depan semua Manager yang masih aktif, tanpa kembar, urut abjad. Beri nama kolomnya `depan`.
---
SELECT DISTINCT SUBSTR(nama, 1, INSTR(nama, ' ') - 1) AS depan
FROM karyawan
WHERE status = 'Aktif' AND level = 'Manager'
ORDER BY depan;
:::

:::soal 5.5 sql
Siapa saja karyawan yang keluar sebelum genap 90 hari bekerja? Tampilkan `nama`, `departemen`, dan `hari` (selisih hari, bilangan bulat), urutkan dari yang paling singkat.
---
SELECT nama, departemen,
       CAST(julianday(tanggal_keluar) - julianday(tanggal_masuk) AS INTEGER) AS hari
FROM karyawan
WHERE tanggal_keluar IS NOT NULL
  AND julianday(tanggal_keluar) - julianday(tanggal_masuk) < 90
ORDER BY hari;
:::
===KUIS===
?? Apa hasil `TRIM('  Budi  Santoso ')`?
= `Budi  Santoso`, spasi ganda di tengah tetap ada
- `Budi Santoso`, semua spasi berlebih dibuang
- `BudiSantoso`, semua spasi dibuang
- `Budi  Santoso `, hanya spasi kiri yang dibuang
> `TRIM` hanya membuang spasi di kedua ujung. Spasi ganda di tengah harus diganti sendiri dengan `REPLACE(x, '  ', ' ')`.
?? Kenapa `CAST('Rp 13.450.000' AS INTEGER)` berbahaya di SQLite?
= Hasilnya 0 tanpa pesan error, jadi salahnya tidak ketahuan
- Query berhenti dan semua hasilnya hilang
- Titiknya dibaca sebagai desimal sehingga jadi 13
- Hasilnya selalu negatif untuk teks yang diawali huruf
> SQLite membaca angka dari kiri dan berhenti di huruf pertama. Karena diawali `Rp`, hasilnya 0, dan tidak ada peringatan apa pun.
?? Query mana yang menemukan baris dengan kota kosong?
= `WHERE kota IS NULL`
- `WHERE kota = NULL`
- `WHERE kota == ''`
- `WHERE kota IN (NULL)`
> `NULL` berarti tidak diketahui, jadi tidak pernah sama dengan apa pun. Hanya `IS NULL` yang bisa memeriksanya.
?? Banyak pelamar belum ikut tes sehingga skornya `NULL`. Rata-rata skor yang benar didapat dari mana?
= `AVG(skor)`, karena baris kosong dilewati
- `AVG(COALESCE(skor, 0))`, supaya semua pelamar ikut
- `SUM(skor) / COUNT(*)`, karena membagi dengan semua pelamar
- `AVG(skor, 0)`, dengan nol sebagai cadangan
> Yang belum tes tidak punya skor, bukan berskor nol. `AVG` melewati `NULL` dengan sendirinya.
?? Apa guna `ELSE 'CEK: ' || departemen` di dalam `CASE` yang menyeragamkan kategori?
= Menandai tulisan baru yang belum ada di daftar supaya tidak hilang
- Mempercepat query karena baris lain dilewati
- Menghapus baris yang departemennya salah tulis
- Mengubah semua sisa kategori jadi satu kelompok kosong
> Tanpa `ELSE`, nilai yang tidak dikenal jadi `NULL` dan lenyap dari laporan. Dengan penanda, kamu tahu ada yang perlu diterjemahkan.
?? Kenapa tanggal sebaiknya disimpan sebagai `2026-10-23`, bukan `23/10/2026`?
= Urutan abjadnya sama dengan urutan waktunya
- Ukuran penyimpanannya jauh lebih kecil
- Hanya bentuk itu yang bisa ditampilkan di Excel
- Bentuk lainnya otomatis dianggap `NULL`
> Tahun di depan, lalu bulan, lalu hari. Diurutkan sebagai teks pun hasilnya tetap urut waktu, dan fungsi tanggal SQLite hanya mengenali bentuk ini.
?? Rumus mana yang memberi tanggal terakhir di bulan yang sama dengan `t`?
= `date(t, 'start of month', '+1 month', '-1 day')`
- `date(t, '+1 month', '-1 day')`
- `date(t, 'start of month', '+31 days', '-1 month')`
- `date(t, '+30 days', 'start of month')`
> Mundur ke tanggal 1, maju sebulan, lalu mundur sehari. Cara ini benar untuk bulan berapa pun panjangnya.
?? `NULLIF(jumlah_tawaran, 0)` dipakai untuk apa?
= Mengubah nol jadi `NULL` supaya pembagian tidak error
- Mengubah `NULL` jadi nol supaya bisa dijumlahkan
- Menghapus baris yang nilainya nol dari hasil
- Mengganti pembagian dengan nol jadi angka satu
> Kalau penyebutnya nol, `NULLIF` membuatnya `NULL`, dan hasil baginya ikut `NULL` alih-alih menghentikan query.
?? Hasil `100 * 7 / 8` di SQLite adalah 87, bukan 87,5. Kenapa?
= Semua bilangannya bulat, jadi hasil baginya ikut bulat
- SQLite selalu membulatkan ke bawah sampai satuan
- Perkalian dikerjakan setelah pembagian
- Operator `/` hanya mengenal persentase bulat
> Bulat dibagi bulat menghasilkan bulat. Tulis `100.0 * 7 / 8` supaya hitungannya memakai desimal.
?? Kenapa laporan memakai tanggal acuan tetap seperti `'2026-12-31'`, bukan `date('now')`?
= Supaya angkanya sama kapan pun laporan dijalankan ulang
- Supaya query berjalan lebih cepat di tabel besar
- Karena `date('now')` tidak dikenal SQLite
- Karena umur hanya bisa dihitung per akhir tahun
> Dengan `date('now')`, umur dan masa kerja berubah setiap hari sehingga laporan lama tidak bisa dicocokkan lagi.
