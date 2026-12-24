<!--
judul: Kasus senior dan soal wawancara SQL
ringkas: Pola soal yang sering keluar di wawancara, cara menjelaskan jawaban, dan proyek penutup jalur SQL.
-->
# Kasus senior dan soal wawancara

**Tujuan modul:** menghadapi soal yang bentuknya belum pernah kamu lihat. Kamu akan belajar enam pola yang terus berulang di wawancara dan di kantor, cara menjelaskan jawaban sambil berpikir, lalu menutup jalur ini dengan satu proyek.

## Cara menjawab, sebelum menulis query

Pewawancara jarang mencari orang yang hafal sintaks. Mereka memperhatikan urutan berpikirmu. Biasakan lima langkah ini dengan suara keras:

1. **Ulangi pertanyaannya** dengan kata-katamu, lalu tanyakan yang kabur. "Gaji tertinggi kedua, kalau ada dua orang di posisi pertama, siapa yang kedua?"
2. **Sebutkan *grain*-nya.** Satu baris di tabel ini mewakili apa? Hasil akhirnya satu baris per apa?
3. **Ceritakan langkahnya** sebelum mengetik. "Pertama saya beri peringkat per departemen, lalu saya ambil yang peringkat dua."
4. **Tulis bertahap** dengan `WITH`, satu nama untuk satu langkah.
5. **Uji sendiri.** Jumlah barisnya masuk akal? Bagaimana kalau ada `NULL`, nilai kembar, atau kelompok kosong?

Langkah kelima yang paling membedakan. Orang yang menemukan kelemahan jawabannya sendiri terlihat jauh lebih senior.

## Pola 1: tertinggi kedua

```sql run
WITH urut AS (
  SELECT departemen, nama, gaji_pokok,
         DENSE_RANK() OVER (PARTITION BY departemen ORDER BY gaji_pokok DESC) AS posisi
  FROM karyawan
  WHERE status = 'Aktif'
)
SELECT departemen, nama, gaji_pokok
FROM urut
WHERE posisi = 2
ORDER BY departemen;
```

Yang dinilai adalah alasanmu memilih `DENSE_RANK`. Kalau dua orang sama-sama tertinggi, `RANK` akan melompati posisi dua dan departemen itu hilang dari hasil. `ROW_NUMBER` akan menyebut salah satu dari dua orang tertinggi itu sebagai yang kedua, dan itu salah.

## Pola 2: median

SQLite tidak punya fungsi median. PostgreSQL punya `PERCENTILE_CONT(0.5)`. Soal ini sering muncul justru untuk melihat apakah kamu paham artinya: nilai di tengah setelah diurutkan, atau rata-rata dua nilai tengah kalau jumlahnya genap.

```sql run
WITH urut AS (
  SELECT departemen, gaji_pokok,
         ROW_NUMBER() OVER (PARTITION BY departemen ORDER BY gaji_pokok) AS n,
         COUNT(*)     OVER (PARTITION BY departemen) AS total
  FROM karyawan
  WHERE status = 'Aktif'
)
SELECT departemen,
       ROUND(AVG(gaji_pokok)) AS median
FROM urut
WHERE n IN ((total + 1) / 2, (total + 2) / 2)
GROUP BY departemen
ORDER BY median DESC;
```

Pembagian bulat bekerja untukmu di sini. Kalau totalnya 21, kedua rumus menunjuk posisi 11. Kalau totalnya 20, yang satu menunjuk 10 dan yang lain 11, lalu `AVG` merata-ratakannya.

## Pola 3: berturut-turut

"Berapa bulan berturut-turut perusahaan kehilangan karyawan?" Pola ini dikenal sebagai *gaps and islands*, dan triknya indah: nomor urut naik satu setiap baris. Bulan yang berurutan juga naik satu setiap baris. Jadi selisih keduanya tetap, sampai ada bulan yang terlewat.

{{gambar:sql_pulau}}

```sql run
WITH bulan AS (
  SELECT DISTINCT date(tanggal_keluar, 'start of month') AS b
  FROM karyawan
  WHERE tanggal_keluar IS NOT NULL
),
pulau AS (
  SELECT b, date(b, '-' || ROW_NUMBER() OVER (ORDER BY b) || ' months') AS kelompok
  FROM bulan
)
SELECT MIN(b) AS dari, MAX(b) AS sampai, COUNT(*) AS bulan_berturut
FROM pulau
GROUP BY kelompok
ORDER BY bulan_berturut DESC, dari
LIMIT 4;
```

Rekornya sembilan bulan, Januari sampai September 2023. Pola yang sama dipakai untuk menghitung hari masuk kerja berturut-turut, pengguna yang aktif tiga hari beruntun, atau mesin yang mati berjam-jam.

## Pola 4: struktur bertingkat

Siapa saja yang berada di bawah seorang manajer, langsung maupun tidak langsung? Jumlah tingkatnya tidak diketahui, jadi `JOIN` berkali-kali tidak cukup. Pakai rekursi.

```sql run
CREATE TABLE struktur (id INTEGER PRIMARY KEY, nama TEXT, atasan_id INTEGER);
INSERT INTO struktur VALUES
  (1, 'Rina', NULL), (2, 'Bagas', 1), (3, 'Putri', 1),
  (4, 'Yusuf', 2), (5, 'Wahyu', 2), (6, 'Rizky', 3), (7, 'Maya', 4);

WITH RECURSIVE tim (id, nama, tingkat, jalur) AS (
  SELECT id, nama, 0, nama FROM struktur WHERE atasan_id IS NULL
  UNION ALL
  SELECT s.id, s.nama, t.tingkat + 1, t.jalur || ' > ' || s.nama
  FROM struktur AS s
  JOIN tim AS t ON s.atasan_id = t.id
)
SELECT nama, tingkat, jalur
FROM tim
ORDER BY jalur;
```

Bagian pertama mengambil puncaknya. Bagian kedua mencari bawahan dari semua orang yang baru saja ditemukan, dan berulang sampai tidak ada lagi. Sebutkan juga risikonya saat wawancara: kalau datanya salah dan A atasan B sekaligus B atasan A, rekursinya tidak pernah selesai. Batasi dengan `WHERE t.tingkat < 20`.

## Pola 5: rentang yang bertabrakan

Dua kontrak, dua pemesanan ruang, dua promo. Mana yang waktunya tumpang tindih?

```sql run
CREATE TABLE pesan_ruang (id INTEGER PRIMARY KEY, ruang TEXT, mulai TEXT, selesai TEXT);
INSERT INTO pesan_ruang (ruang, mulai, selesai) VALUES
  ('Bromo', '09:00', '10:30'), ('Bromo', '10:00', '11:00'), ('Bromo', '11:00', '12:00'),
  ('Merapi', '09:00', '10:00'), ('Merapi', '09:30', '09:45');

SELECT a.ruang, a.id AS pesanan_1, b.id AS pesanan_2,
       a.mulai || '-' || a.selesai AS waktu_1, b.mulai || '-' || b.selesai AS waktu_2
FROM pesan_ruang AS a
JOIN pesan_ruang AS b
  ON a.ruang = b.ruang AND a.id < b.id
 AND a.mulai < b.selesai AND b.mulai < a.selesai;
```

Hafalkan satu kalimat: dua rentang bertabrakan kalau masing-masing mulai sebelum yang lain selesai. Pesanan 2 dan 3 tidak ikut karena yang satu selesai tepat saat yang lain mulai, dan tanda `<` tanpa sama dengan membuatnya aman.

## Pola 6: baris jadi kolom

```sql run
SELECT departemen,
       SUM(level = 'Staff')      AS staff,
       SUM(level = 'Supervisor') AS supervisor,
       SUM(level = 'Manager')    AS manager,
       ROUND(1.0 * SUM(level = 'Staff') / NULLIF(SUM(level <> 'Staff'), 0), 1) AS staff_per_atasan
FROM karyawan
WHERE status = 'Aktif'
GROUP BY departemen
ORDER BY staff_per_atasan DESC;
```

`SUM(syarat)` bekerja karena SQLite dan MySQL menganggap benar sebagai 1. Di PostgreSQL tulis `COUNT(*) FILTER (WHERE level = 'Staff')`, dan di mana pun `SUM(CASE WHEN ... THEN 1 ELSE 0 END)` selalu aman.

## Pertanyaan lisan yang sering muncul

:::soal 12.A teks
Apa bedanya `WHERE` dan `HAVING`?
---
`WHERE` menyaring baris sebelum dikelompokkan, `HAVING` menyaring kelompok setelah dihitung. Kalau sebuah syarat bisa ditulis di `WHERE`, taruh di sana, karena lebih sedikit baris yang harus dikelompokkan.
:::

:::soal 12.B teks
Hasil `LEFT JOIN`-mu punya lebih banyak baris daripada tabel kiri. Kenapa?
---
Satu baris di kiri punya lebih dari satu pasangan di kanan. Periksa apakah kunci di tabel kanan benar-benar unik, lalu ringkas tabel kanan dulu kalau memang seharusnya satu baris.
:::

:::soal 12.C teks
Angka di laporanmu berbeda dengan angka tim keuangan. Apa yang kamu lakukan?
---
Samakan dulu definisi, periode, dan saringannya. Setelah itu bandingkan per bagian: per bulan, lalu per departemen, sampai ketemu bagian yang mulai berbeda. Biasanya penyebabnya satu kelompok yang ikut di sini dan tidak ikut di sana. Catat hasilnya supaya pertanyaan yang sama tidak muncul lagi bulan depan.
:::

:::soal 12.D teks
Query-mu benar, tapi butuh dua puluh menit. Dari mana mulai?
---
Lihat rencana kerjanya, cari tabel besar yang dibaca seluruhnya. Kurangi kolom dan baris sejak awal, hilangkan subquery berkorelasi, ringkas sebelum menggabungkan, baru pertimbangkan indeks atau tabel ringkasan.
:::

## Latihan SQL-12

:::soal 12.1 sql
Siapa karyawan aktif dengan masa kerja terlama di tiap departemen? Kalau ada yang tanggal masuknya sama, tampilkan semuanya. Kolomnya `departemen`, `nama`, `tanggal_masuk`, urut menurut departemen.
---
WITH urut AS (
  SELECT departemen, nama, tanggal_masuk,
         RANK() OVER (PARTITION BY departemen ORDER BY tanggal_masuk) AS p
  FROM karyawan
  WHERE status = 'Aktif'
)
SELECT departemen, nama, tanggal_masuk
FROM urut
WHERE p = 1
ORDER BY departemen;
:::

:::soal 12.2 sql
Cari deret bulan berturut-turut terpanjang ketika departemen Sales kehilangan karyawan. Tampilkan `dari`, `sampai`, dan `lama`, satu baris saja.
---
WITH bulan AS (
  SELECT DISTINCT date(tanggal_keluar, 'start of month') AS b
  FROM karyawan
  WHERE tanggal_keluar IS NOT NULL AND departemen = 'Sales'
),
pulau AS (
  SELECT b, date(b, '-' || ROW_NUMBER() OVER (ORDER BY b) || ' months') AS k
  FROM bulan
)
SELECT MIN(b) AS dari, MAX(b) AS sampai, COUNT(*) AS lama
FROM pulau
GROUP BY k
ORDER BY lama DESC, dari
LIMIT 1;
:::

:::soal 12.3 sql
Untuk tiap sumber rekrutmen, hitung median lama hari dari melamar sampai offer bagi yang mendapat offer. Kolomnya `sumber`, `n`, `median_hari`, urut menurut median lalu sumber.
---
WITH d AS (
  SELECT sumber, julianday(tgl_offer) - julianday(tgl_melamar) AS hari
  FROM rekrutmen
  WHERE tgl_offer IS NOT NULL
),
urut AS (
  SELECT sumber, hari,
         ROW_NUMBER() OVER (PARTITION BY sumber ORDER BY hari) AS n,
         COUNT(*) OVER (PARTITION BY sumber) AS total
  FROM d
)
SELECT sumber, MAX(total) AS n, AVG(hari) AS median_hari
FROM urut
WHERE n IN ((total + 1) / 2, (total + 2) / 2)
GROUP BY sumber
ORDER BY median_hari, sumber;
:::

## Proyek penutup: laporan kesehatan SDM

Direktur meminta satu halaman tentang keadaan karyawan PT Kantor Maju Bersama. Waktumu dua hari. Tulis semua query-nya, lalu satu halaman kesimpulan.

1. Berapa jumlah karyawan tiap akhir kuartal sejak 2024, dan arahnya ke mana?
2. Berapa turnover 2024, 2025, dan 2026, total dan sukarela?
3. Departemen mana yang paling mengkhawatirkan? Buktikan dengan dua ukuran yang berbeda.
4. Angkatan mana yang paling cepat keluar?
5. Sumber rekrutmen mana yang layak ditambah anggarannya?

Nilai pekerjaanmu sendiri dengan daftar ini:

- Setiap angka di halaman kesimpulan bisa ditelusuri ke satu query.
- Ada tes data sebelum analisis dimulai, dan hasilnya kamu tulis.
- Persentase selalu ditemani jumlah orangnya.
- Kesimpulan membedakan fakta dari dugaan.
- Halamannya diakhiri dengan satu atau dua usulan yang bisa dikerjakan bulan depan.

Simpan query dan halamannya di repositori GitHub-mu. Ini bahan portofolio yang jauh lebih kuat daripada sertifikat, karena perekrut bisa membacanya sendiri.
===KUIS===
?? Dua orang sama-sama bergaji tertinggi di sebuah departemen. Fungsi mana yang tetap menemukan gaji tertinggi kedua?
= `DENSE_RANK()`
- `RANK()`
- `ROW_NUMBER()`
- `NTILE(2)`
> `RANK` melompat dari 1 ke 3, sehingga posisi 2 tidak ada. `DENSE_RANK` tidak melompat.
?? Trik *gaps and islands* bekerja karena apa?
= Selisih tanggal dan nomor urut tetap selama barisnya berurutan
- Nomor urut selalu sama dengan nomor bulannya di kalender biasa
- Baris yang berurutan punya nilai yang sama
- Database otomatis mengisi bulan yang kosong
> Begitu ada yang terlewat, selisihnya berubah dan kelompok baru dimulai.
?? Kapan dua rentang waktu A dan B bertabrakan?
= A mulai sebelum B selesai, dan B mulai sebelum A selesai
- A dan B mulai di waktu yang sama
- A selesai tepat saat B mulai
- Lama A lebih panjang daripada lama B
> Satu kalimat ini mencakup semua bentuk tumpang tindih, termasuk yang satu berada di dalam yang lain.
?? Risiko utama `WITH RECURSIVE` pada struktur atasan adalah apa?
= Berputar tanpa henti kalau datanya melingkar
- Hanya bisa membaca dua tingkat
- Menghapus semua baris yang tidak punya atasan
- Hasilnya tidak bisa diurutkan
> A atasan B dan B atasan A membuat rekursi tidak pernah selesai. Batasi jumlah tingkatnya.
?? Pewawancara bertanya "siapa pelanggan terbaik kita?". Langkah pertama yang paling tepat?
= Menanyakan ukuran "terbaik" dan periode waktunya
- Langsung menulis `ORDER BY total DESC LIMIT 1`
- Menjelaskan perbedaan `RANK` dan `DENSE_RANK`
- Meminta izin memakai Excel
> Pertanyaan bisnis hampir selalu kabur. Menjernihkannya lebih dulu adalah bagian dari pekerjaan.
?? Jumlah baris 21. Posisi mana yang dipilih oleh `n IN ((21 + 1) / 2, (21 + 2) / 2)` dengan pembagian bulat?
= Hanya posisi 11
- Posisi 10 dan 11
- Posisi 11 dan 12
- Hanya posisi 10
> 22 / 2 = 11 dan 23 / 2 = 11 dalam pembagian bulat. Untuk jumlah ganjil keduanya menunjuk nilai tengah yang sama.
?? Angkamu berbeda dari laporan tim lain. Cara menelusuri yang paling cepat?
= Samakan definisi dan periodenya, lalu bandingkan per bagian
- Menjalankan ulang query berkali-kali sampai angkanya jadi sama
- Memakai rata-rata dari kedua angka
- Meminta atasan memilih salah satu
> Mempersempit per bulan lalu per kelompok akan menunjukkan titik mulai bedanya.
?? `LEFT JOIN` menghasilkan lebih banyak baris daripada tabel kiri. Apa artinya?
= Ada baris kiri yang punya lebih dari satu pasangan di kanan
- Ada baris kiri yang tidak punya pasangan
- `LEFT JOIN` berubah jadi `CROSS JOIN` otomatis
- Tabel kanan berisi nilai `NULL`
> Kunci di tabel kanan tidak unik. Ringkas dulu atau periksa duplikatnya.
?? Kenapa menguji jawaban sendiri dengan `NULL` dan nilai kembar dianggap tanda senior?
= Karena di situlah query yang tampak benar paling sering salah
- Karena pewawancara selalu memakai data yang separuhnya kosong
- Karena `NULL` membuat query lebih lambat
- Karena nilai kembar dilarang di database
> Orang yang mencari kelemahan jawabannya sendiri menghemat banyak masalah di kemudian hari.
?? `SUM(level = 'Staff')` tidak berjalan di PostgreSQL. Penggantinya?
= `COUNT(*) FILTER (WHERE level = 'Staff')`
- `COUNT(level = 'Staff') OVER (ALL)`
- `SUM('Staff' IN level)`
- `COUNT(DISTINCT level)`
> PostgreSQL tidak menganggap benar sebagai angka 1. `COUNT(level = 'Staff')` pun salah, karena ia menghitung semua yang tidak `NULL`.
