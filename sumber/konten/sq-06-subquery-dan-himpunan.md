<!--
judul: Subquery dan operasi himpunan
ringkas: Menyaring dengan IN dan EXISTS, menumpuk hasil dengan UNION, dan menghubungkan tabel dengan dirinya sendiri.
-->
# Subquery dan operasi himpunan

**Tujuan modul:** memakai hasil satu query di dalam query lain, menumpuk beberapa hasil jadi satu daftar, dan menghubungkan tabel dengan dirinya sendiri. Di akhir modul kamu juga akan mengerti kenapa `NOT IN` bisa mengembalikan nol baris tanpa peringatan.

## IN: daftar yang dihasilkan query lain

Kamu sudah kenal `WHERE departemen IN ('IT', 'HR')`. Isi kurungnya tidak harus diketik tangan. Ia boleh berupa query, selama query itu menghasilkan satu kolom.

Siapa saja karyawan aktif di departemen yang belum punya kepala?

```sql run
SELECT nama, departemen, level
FROM karyawan
WHERE status = 'Aktif'
  AND departemen IN (SELECT departemen
                     FROM departemen
                     WHERE kepala_id IS NULL)
ORDER BY level, nama
LIMIT 6;
```

Query di dalam kurung dikerjakan lebih dulu dan menghasilkan dua nama, HR dan Legal. Setelah itu query luar berjalan seolah-olah kamu mengetik `IN ('HR', 'Legal')`. Bedanya, minggu depan kalau HR sudah punya kepala, daftarnya berubah sendiri.

Hasil yang sama bisa didapat dengan `JOIN`. Patokan memilihnya: kalau kamu butuh kolom dari tabel kedua, pakai `JOIN`. Kalau tabel kedua hanya dipakai untuk menyaring, `IN` atau `EXISTS` lebih jujur maksudnya dan tidak pernah menggandakan baris.

## EXISTS: ada atau tidak ada

`EXISTS` memeriksa apakah query di dalamnya menghasilkan setidaknya satu baris. Ia tidak peduli isinya, jadi orang biasa menulis `SELECT 1`.

```sql run
SELECT d.departemen, d.target_headcount
FROM departemen AS d
WHERE NOT EXISTS (SELECT 1
                  FROM karyawan AS k
                  WHERE k.departemen = d.departemen
                    AND k.status = 'Aktif');
```

Perhatikan `k.departemen = d.departemen`. Query dalam menyebut `d`, tabel milik query luar. Ini disebut subquery berkorelasi: ia diperiksa ulang untuk setiap baris di luar. Baca kalimatnya apa adanya: tampilkan departemen yang tidak punya seorang pun karyawan aktif. Jawabannya Legal, yang memang baru dibentuk.

## Jebakan NOT IN

Sekarang pertanyaan yang kelihatan mudah. Ada berapa orang yang bukan kepala departemen?

```sql run
SELECT COUNT(*) AS bukan_kepala
FROM karyawan
WHERE id NOT IN (SELECT kepala_id FROM departemen);
```

Nol. Padahal ada 300 orang di tabel itu dan cuma 5 kepala.

Penyebabnya `kepala_id` milik HR dan Legal, yang kosong. `NOT IN` memeriksa `id <> 'KRY-0250' AND id <> 'KRY-0090' AND ... AND id <> NULL`. Perbandingan dengan `NULL` hasilnya tidak diketahui, dan satu bagian yang tidak diketahui membuat seluruh rangkaian `AND` tidak pernah bernilai benar. Semua baris gugur.

Ada dua cara memperbaikinya. Buang `NULL` dari daftar, atau pakai `NOT EXISTS` yang tidak terpengaruh:

```sql run
SELECT COUNT(*) AS bukan_kepala
FROM karyawan AS k
WHERE NOT EXISTS (SELECT 1 FROM departemen AS d WHERE d.kepala_id = k.id);
```

Sekarang benar, 295. Biasakan `NOT EXISTS` untuk pertanyaan yang mengandung kata "tidak punya" atau "belum pernah". Kesalahan `NOT IN` termasuk yang paling mahal di dunia kerja karena query-nya sah, tidak ada pesan error, dan hasil kosong sering dikira kabar baik.

## Subquery di dalam SELECT

Subquery boleh juga berdiri sebagai kolom, asal hasilnya satu angka. Kita bandingkan gaji tiap Supervisor dengan rata-rata Supervisor lain di departemennya:

```sql run
SELECT a.nama, a.departemen, a.gaji_pokok,
       (SELECT ROUND(AVG(b.gaji_pokok))
        FROM karyawan AS b
        WHERE b.departemen = a.departemen
          AND b.level = a.level
          AND b.status = 'Aktif') AS rata_selevel
FROM karyawan AS a
WHERE a.status = 'Aktif' AND a.level = 'Supervisor'
ORDER BY a.gaji_pokok DESC
LIMIT 5;
```

Mudah dibaca, tapi query dalamnya bekerja ulang untuk setiap baris. Pada ratusan baris tidak terasa. Pada jutaan baris, tulis dengan `WITH` atau window function, yang akan kamu temui di level Intermediate.

## Menumpuk hasil dengan UNION ALL

`JOIN` menambah kolom ke samping. `UNION ALL` menambah baris ke bawah. Syaratnya, jumlah kolom kedua query harus sama dan urutannya sejajar.

{{gambar:sql_himpunan}}

Kita buat satu garis waktu yang mencampur orang masuk dan orang keluar:

```sql run
SELECT tanggal_masuk AS tanggal, 'Masuk' AS kejadian, nama, departemen
FROM karyawan
WHERE tanggal_masuk BETWEEN '2026-10-01' AND '2026-10-31'
UNION ALL
SELECT tanggal_keluar, 'Keluar', nama, departemen
FROM karyawan
WHERE tanggal_keluar BETWEEN '2026-10-01' AND '2026-10-31'
ORDER BY tanggal;
```

Nama kolom diambil dari query pertama. `ORDER BY` cukup ditulis sekali di paling akhir dan berlaku untuk gabungannya.

Ada juga `UNION` tanpa `ALL`. Ia membuang baris kembar, dan untuk itu ia harus membandingkan semuanya. Pakai `UNION ALL` sebagai pilihan pertama. Pakai `UNION` hanya kalau kamu memang ingin yang kembar dibuang, dan sadar bahwa dua kejadian yang kebetulan identik ikut melebur jadi satu.

## INTERSECT dan EXCEPT

`INTERSECT` mengambil yang ada di kedua hasil. `EXCEPT` mengambil yang ada di hasil pertama tapi tidak ada di hasil kedua. Keduanya enak dipakai untuk mencocokkan dua daftar.

```sql run
SELECT id FROM data_kotor
EXCEPT
SELECT id FROM karyawan;
```

Nol baris, dan kali ini memang kabar baik: semua `id` di data kotor dikenal di tabel karyawan. Balik urutannya, dan kamu mendapat karyawan yang belum ada di data kotor.

## Tabel yang dihubungkan dengan dirinya sendiri

Kadang pasangan sebuah baris ada di tabel yang sama. Contohnya mencari nama kembar. Pakai tabel `karyawan` dua kali dengan dua alias:

```sql run
SELECT a.nama, a.id AS id_1, a.departemen AS dep_1, b.id AS id_2, b.departemen AS dep_2
FROM karyawan AS a
JOIN karyawan AS b ON a.nama = b.nama AND a.id < b.id
WHERE a.departemen = b.departemen
ORDER BY a.nama;
```

Syarat `a.id < b.id` mengerjakan dua hal sekaligus. Ia mencegah orang dipasangkan dengan dirinya sendiri, dan mencegah pasangan yang sama muncul dua kali dalam urutan terbalik.

Hasil ini alasan kenapa nama tidak boleh dipakai sebagai kunci. Kalau kamu menggabungkan data absensi berdasarkan nama, orang-orang ini akan saling tertukar.

Self join yang paling terkenal adalah mencari atasan. Di sini kepala departemen dicatat di tabel `departemen`, jadi jalurnya lewat sana:

```sql run
SELECT k.nama, k.level, b.nama AS kepala
FROM karyawan AS k
JOIN departemen AS d ON d.departemen = k.departemen
JOIN karyawan AS b ON b.id = d.kepala_id
WHERE k.status = 'Aktif' AND k.level = 'Supervisor' AND k.departemen = 'Sales'
ORDER BY k.nama;
```

Tabel `karyawan` muncul dua kali dengan peran yang berbeda: `k` untuk anggota tim, `b` untuk kepalanya. Kalau alias membingungkan, beri nama yang bercerita, misalnya `anggota` dan `kepala`.

## Memilih alat

| Pertanyaannya | Pakai |
|---|---|
| Butuh kolom dari tabel lain | `JOIN` |
| Hanya menyaring berdasarkan tabel lain | `IN` atau `EXISTS` |
| "Tidak punya", "belum pernah" | `NOT EXISTS` |
| Menyambung dua daftar ke bawah | `UNION ALL` |
| Mencari yang sama atau yang beda dari dua daftar | `INTERSECT`, `EXCEPT` |
| Membandingkan baris dengan baris lain di tabel yang sama | self join atau window function |

## Latihan SQL-06

:::soal 6.1 sql
Hitung karyawan aktif yang bekerja di departemen dengan `target_headcount` di atas 30. Pakai `IN`. Beri nama kolomnya `n`.
---
SELECT COUNT(*) AS n
FROM karyawan
WHERE status = 'Aktif'
  AND departemen IN (SELECT departemen FROM departemen WHERE target_headcount > 30);
:::

:::soal 6.2 sql
Departemen mana yang tidak pernah menerima pelamar? Tampilkan `departemen`. Pakai `NOT EXISTS` ke tabel `rekrutmen`.
---
SELECT d.departemen
FROM departemen AS d
WHERE NOT EXISTS (SELECT 1 FROM rekrutmen AS r WHERE r.departemen = d.departemen);
:::

:::soal 6.3 sql
Buat satu daftar berisi `departemen`, `jenis`, dan `n`: jumlah karyawan aktif (jenis `Aktif`) dan jumlah pelamar (jenis `Pelamar`) per departemen. Pakai `UNION ALL`, urutkan menurut departemen lalu jenis.
---
SELECT departemen, 'Aktif' AS jenis, COUNT(*) AS n
FROM karyawan
WHERE status = 'Aktif'
GROUP BY departemen
UNION ALL
SELECT departemen, 'Pelamar', COUNT(*)
FROM rekrutmen
GROUP BY departemen
ORDER BY departemen, jenis;
:::

:::soal 6.4 sql
Cari nama yang dipakai oleh karyawan aktif dan juga oleh karyawan yang sudah keluar. Tampilkan `nama`, urut abjad. Pakai `INTERSECT`.
---
SELECT nama FROM karyawan WHERE status = 'Aktif'
INTERSECT
SELECT nama FROM karyawan WHERE status = 'Keluar'
ORDER BY nama;
:::

:::soal 6.5 sql
Cari pasangan karyawan aktif satu departemen yang tanggal dan bulan lahirnya sama (tahunnya boleh beda). Tampilkan `departemen`, nama pertama sebagai `nama_1`, dan nama kedua sebagai `nama_2`. Urutkan menurut `nama_1`.
---
SELECT a.departemen, a.nama AS nama_1, b.nama AS nama_2
FROM karyawan AS a
JOIN karyawan AS b
  ON b.departemen = a.departemen
 AND SUBSTR(b.tanggal_lahir, 6) = SUBSTR(a.tanggal_lahir, 6)
 AND a.id < b.id
WHERE a.status = 'Aktif' AND b.status = 'Aktif'
ORDER BY nama_1;
:::
===KUIS===
?? `WHERE id NOT IN (SELECT kepala_id FROM departemen)` mengembalikan nol baris. Penyebab yang paling mungkin?
= Ada `kepala_id` yang `NULL` di dalam daftarnya
- Semua karyawan kebetulan kepala departemen
- `NOT IN` hanya bisa dipakai untuk angka
- Subquery-nya menghasilkan terlalu banyak baris
> Satu `NULL` di daftar membuat semua perbandingan `NOT IN` tidak pernah benar. Pakai `NOT EXISTS` atau buang `NULL`-nya.
?? Kapan `IN` atau `EXISTS` lebih cocok daripada `JOIN`?
= Saat tabel kedua hanya dipakai untuk menyaring
- Saat kamu butuh kolom dari kedua tabel
- Saat tabel kedua lebih kecil dari seratus baris
- Saat kedua tabel punya nama kolom yang sama
> `JOIN` bisa menggandakan baris kalau pasangannya lebih dari satu. Untuk sekadar menyaring, `IN` dan `EXISTS` aman.
?? Apa beda `UNION` dan `UNION ALL`?
= `UNION` membuang baris kembar, `UNION ALL` tidak
- `UNION ALL` menggabungkan kolom ke samping
- `UNION` hanya bisa untuk dua tabel yang sama
- `UNION ALL` mengurutkan hasilnya secara otomatis
> Membuang yang kembar butuh pembandingan, jadi `UNION` lebih berat. Pakai `UNION ALL` kecuali memang ingin yang kembar hilang.
?? Dalam self join, untuk apa syarat `a.id < b.id`?
= Mencegah pasangan dengan diri sendiri dan pasangan terbalik
- Mengurutkan hasilnya dari id terkecil
- Mempercepat pencarian dengan memakai indeks di kolom id tabelnya
- Memastikan hanya karyawan lama yang muncul
> Tanpa syarat itu, setiap orang berpasangan dengan dirinya sendiri, dan pasangan A-B muncul lagi sebagai B-A.
?? Query mana yang menjawab "departemen yang belum pernah punya karyawan"?
= `... WHERE NOT EXISTS (SELECT 1 FROM karyawan k WHERE k.departemen = d.departemen)`
- `... WHERE EXISTS (SELECT 0 FROM karyawan k WHERE k.departemen = d.departemen)`
- `... JOIN karyawan k ON k.departemen <> d.departemen`
- `... WHERE d.departemen = (SELECT departemen FROM karyawan)`
> `NOT EXISTS` bernilai benar kalau tidak ditemukan satu baris pun. `SELECT 0` tetap menghasilkan baris, jadi `EXISTS`-nya tetap benar.
?? Dua query digabung dengan `UNION ALL`. Syarat apa yang wajib dipenuhi?
= Jumlah kolomnya sama dan urutannya sejajar
- Nama kolomnya harus persis sama di kedua query
- Tabel asalnya harus sama
- Jumlah barisnya harus sama
> Yang dicocokkan adalah posisi kolom. Nama kolom hasilnya mengikuti query pertama.
?? Apa yang dimaksud subquery berkorelasi?
= Subquery yang menyebut kolom dari query luar
- Subquery yang menghitung korelasi dua kolom
- Subquery yang hasilnya disimpan ke tabel sementara
- Subquery yang ditulis setelah kata `WITH`
> Karena bergantung pada baris di luar, ia diperiksa ulang untuk setiap baris. Mudah dibaca, tapi bisa lambat di tabel besar.
?? Kamu punya daftar peserta undangan dan daftar yang hadir. Siapa yang diundang tapi tidak hadir?
= `undangan EXCEPT hadir`
- `hadir EXCEPT undangan`
- `undangan INTERSECT hadir`
- `undangan UNION hadir`
> `EXCEPT` mengambil yang ada di query pertama tapi tidak ada di query kedua. Urutannya menentukan.
?? Di mana `ORDER BY` ditulis saat memakai `UNION ALL`?
= Sekali saja, di akhir gabungannya
- Di setiap query sebelum `UNION ALL`
- Di query pertama saja
- Tidak boleh dipakai bersama `UNION ALL`
> `ORDER BY` di akhir berlaku untuk seluruh hasil gabungan.
?? Kenapa nama karyawan tidak boleh dijadikan kunci untuk menggabungkan tabel?
= Dua orang berbeda bisa punya nama yang sama
- Teks tidak bisa dipakai di dalam `ON`
- Nama selalu lebih lambat daripada angka
- Nama tidak bisa diurutkan dengan benar
> Di data latihan saja ada beberapa pasang nama kembar dalam satu departemen. Gabungkan lewat `id`.
