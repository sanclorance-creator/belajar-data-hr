<!--
judul: SQL-04 Query bertingkat dan studi kasus
ringkas: Subquery, CTE, tanggal, dan window function, lalu menjawab kenapa banyak karyawan resign.
-->
# Query bertingkat dan studi kasus

**Tujuan modul:** memecah pertanyaan rumit jadi beberapa langkah dengan subquery dan `WITH`, menghitung selisih tanggal, membuat peringkat, lalu memakai semuanya untuk satu studi kasus turnover.

## 1. Subquery: query di dalam query

Siapa saja yang gajinya di atas rata-rata? Kamu butuh rata-ratanya dulu, baru bisa membandingkan. SQL mengizinkan keduanya ditulis sekaligus:

```sql run
SELECT nama, departemen, gaji_pokok
FROM karyawan
WHERE status = 'Aktif'
  AND gaji_pokok > (SELECT AVG(gaji_pokok)
                    FROM karyawan
                    WHERE status = 'Aktif')
ORDER BY gaji_pokok DESC;
```

Query di dalam kurung dikerjakan dulu dan menghasilkan satu angka, Rp 10.586.313. Hanya 54 dari 179 orang yang di atasnya. Itu bukan keanehan: gaji yang sangat tinggi di beberapa orang menarik rata-rata ke atas, seperti dibahas di DA-08.

## 2. WITH: memberi nama pada tiap langkah

Subquery yang bertumpuk cepat jadi sulit dibaca. `WITH` (disebut juga CTE, *common table expression*) membuat tabel sementara yang punya nama.

{{gambar:sql_cte}}

Ini obat untuk jebakan baris berlipat di SQL-03. Masing-masing tabel diringkas dulu, lalu digabungkan:

```sql run
WITH orang AS (
  SELECT departemen, COUNT(*) AS aktif
  FROM karyawan
  WHERE status = 'Aktif'
  GROUP BY departemen
),
lamaran AS (
  SELECT departemen, COUNT(*) AS pelamar
  FROM rekrutmen
  GROUP BY departemen
)
SELECT o.departemen, o.aktif, l.pelamar
FROM orang AS o
JOIN lamaran AS l ON l.departemen = o.departemen
ORDER BY l.pelamar DESC;
```

HR sekarang benar: 20 karyawan dan 23 pelamar. Tiap CTE bisa kamu jalankan sendiri dulu untuk dicek, dan itu alasan utama analis menyukainya.

## Satu langkah dipakai dua kali

Kelebihan `WITH` yang jarang disebut: tabel sementaranya boleh dipanggil lebih dari sekali. Contoh, membandingkan tahun ini dengan tahun lalu tanpa menulis ulang hitungannya:

```sql run
WITH keluar AS (
  SELECT departemen, strftime('%Y', tanggal_keluar) AS tahun, COUNT(*) AS n
  FROM karyawan
  WHERE tanggal_keluar IS NOT NULL
  GROUP BY departemen, tahun
)
SELECT d.departemen,
       COALESCE(lalu.n, 0) AS keluar_2025,
       COALESCE(kini.n, 0) AS keluar_2026,
       COALESCE(kini.n, 0) - COALESCE(lalu.n, 0) AS selisih
FROM departemen AS d
LEFT JOIN keluar AS lalu ON lalu.departemen = d.departemen AND lalu.tahun = '2025'
LEFT JOIN keluar AS kini ON kini.departemen = d.departemen AND kini.tahun = '2026'
ORDER BY selisih DESC;
```

Kalau definisi "keluar" berubah, misalnya yang habis kontrak tidak dihitung, kamu mengubah satu tempat dan kedua tahun ikut berubah.

## Mencari kesalahan di query yang panjang

Query lima puluh baris menghasilkan angka yang aneh. Jangan menatap semuanya sekaligus. Buka satu per satu:

1. Ganti `SELECT` terakhir dengan `SELECT * FROM nama_langkah_pertama`. Jalankan. Jumlah barisnya sesuai harapan?
2. Lanjut ke langkah kedua, ketiga, dan seterusnya.
3. Langkah pertama yang hasilnya janggal adalah tempat kesalahannya.

Karena setiap langkah punya nama, pencarian ini hanya butuh beberapa menit. Itu alasan terbesar untuk memecah query, lebih besar daripada kerapian.

Supaya mudah dibaca orang lain, sepakati gaya penulisan: satu kolom satu baris, kata kunci di awal baris, nama langkah berupa kata benda (`pelamar_per_bulan`, bukan `t1`), dan komentar `--` untuk alasan yang tidak terlihat dari kodenya.

## 3. Menghitung dengan tanggal

Cara menghitung tanggal berbeda di tiap database. Yang di bawah ini untuk SQLite.

| Keperluan | SQLite | Database lain |
|---|---|---|
| Ambil tahun | `strftime('%Y', tanggal)` | `YEAR(tanggal)` di MySQL dan SQL Server, `EXTRACT(YEAR FROM tanggal)` di PostgreSQL |
| Selisih hari | `julianday(b) - julianday(a)` | `DATEDIFF` di MySQL dan SQL Server, `b - a` di PostgreSQL |

```sql run
SELECT sumber,
       COUNT(*) AS diterima,
       ROUND(AVG(julianday(tgl_offer) - julianday(tgl_melamar)), 1) AS hari_sampai_offer
FROM rekrutmen
WHERE status_akhir = 'Diterima'
GROUP BY sumber
ORDER BY hari_sampai_offer;
```

Website terlihat paling cepat, tapi itu cuma dari satu orang. Kolom `diterima` ada di sana supaya pembaca bisa menilai sendiri seberapa kuat angkanya.

## 4. Window function: peringkat tanpa meleburkan baris

`GROUP BY` melebur baris. Kadang kamu ingin tiap orang tetap tampil, tapi dibandingkan dengan kelompoknya.

{{gambar:sql_window}}

```sql run
WITH urut AS (
  SELECT departemen, nama, gaji_pokok,
         RANK() OVER (PARTITION BY departemen
                      ORDER BY gaji_pokok DESC) AS peringkat
  FROM karyawan
  WHERE status = 'Aktif'
)
SELECT *
FROM urut
WHERE peringkat <= 2
ORDER BY departemen, peringkat;
```

- `OVER` menandai bahwa ini window function.
- `PARTITION BY departemen` berarti hitungannya dimulai ulang di setiap departemen.
- `ORDER BY` di dalam `OVER` menentukan urutan peringkatnya.

Kenapa harus lewat `WITH`? `WHERE` bekerja sebelum window function dihitung, jadi `peringkat` belum ada saat `WHERE` berjalan. Pola "N teratas di setiap kelompok" ini sering muncul di tes wawancara.

Fungsi agregat biasa juga bisa dipakai dengan `OVER`:

```sql run
SELECT nama, gaji_pokok,
       ROUND(AVG(gaji_pokok) OVER ())              AS rata_dept,
       ROUND(gaji_pokok - AVG(gaji_pokok) OVER ()) AS selisih
FROM karyawan
WHERE status = 'Aktif' AND departemen = 'HR'
ORDER BY gaji_pokok DESC;
```

## 5. Studi kasus: kenapa tahun ini banyak yang resign?

Ini pertanyaan yang sama dengan HR-07, dijawab dengan SQL.

### Langkah 1: benarkah tahun ini banyak?

```sql run
SELECT strftime('%Y', tanggal_keluar) AS tahun,
       COUNT(*) AS keluar
FROM karyawan
WHERE tanggal_keluar IS NOT NULL
GROUP BY tahun
ORDER BY tahun;
```

Ya, 25 orang sampai akhir November, paling banyak sejak 2017. Tapi perusahaannya juga membesar, jadi jumlah saja belum adil. Kita butuh **rasio**.

### Langkah 2: di departemen mana?

Turnover = yang keluar ÷ rata-rata headcount awal dan akhir. Tiga angka itu masing-masing jadi satu CTE:

```sql run
WITH awal AS (
  SELECT departemen, COUNT(*) AS hc_awal
  FROM karyawan
  WHERE tanggal_masuk < '2026-01-01'
    AND (tanggal_keluar IS NULL OR tanggal_keluar >= '2026-01-01')
  GROUP BY departemen
),
akhir AS (
  SELECT departemen, COUNT(*) AS hc_akhir
  FROM karyawan
  WHERE status = 'Aktif'
  GROUP BY departemen
),
keluar AS (
  SELECT departemen, COUNT(*) AS keluar
  FROM karyawan
  WHERE tanggal_keluar >= '2026-01-01'
  GROUP BY departemen
)
SELECT a.departemen, hc_awal, hc_akhir, keluar,
       ROUND(100.0 * keluar / ((hc_awal + hc_akhir) / 2.0), 1) AS turnover
FROM awal AS a
JOIN akhir  AS b ON b.departemen = a.departemen
JOIN keluar AS c ON c.departemen = a.departemen
ORDER BY turnover DESC;
```

Sales 40.0%, jauh di atas yang lain. Angkanya sama persis dengan tabel 6.D di Excel. Kalau ada departemen yang tidak kehilangan siapa pun, `JOIN` terakhir akan menghilangkannya, dan kamu perlu `LEFT JOIN`. Di sini keenamnya punya minimal satu.

### Langkah 3: ada petunjuk kenapa?

```sql run
SELECT departemen,
       COUNT(*)          AS responden,
       ROUND(AVG(q4), 2) AS umpan_balik_atasan,
       ROUND(AVG(q7), 2) AS beban_kerja_wajar
FROM survei
GROUP BY departemen
ORDER BY umpan_balik_atasan;
```

Sales juga paling rendah untuk pertanyaan Q4 tentang umpan balik atasan: 2.31 dari 5.

### Langkah 4: tulis kesimpulan yang jujur

> Turnover 2026 terkonsentrasi di Sales (40.0%, 12 dari 25 orang). Survei menunjukkan skor umpan balik atasan di Sales juga paling rendah (2.31). Dua hal ini terjadi bersamaan, tapi data ini belum membuktikan yang satu menyebabkan yang lain. Dalam exit interview, alasan yang paling banyak disebut di Sales adalah karier dan gaji, masing-masing 4 orang, sedangkan atasan disebut 2 orang. Jawaban exit interview bisa saja jawaban "aman" (lihat HR-07). Langkah berikutnya: wawancara dengan tim Sales sebelum menentukan program.

Perhatikan bagian tengahnya. Data yang tidak sejalan dengan dugaan tetap harus ditulis.

## 6. Latihan SQL-04

:::soal S4.1 sql
Tampilkan `nama` dan `skor_engagement` karyawan aktif Sales yang skornya di bawah rata-rata skor karyawan aktif Sales.
---
SELECT nama, skor_engagement
FROM karyawan
WHERE status = 'Aktif' AND departemen = 'Sales'
  AND skor_engagement < (SELECT AVG(skor_engagement)
                         FROM karyawan
                         WHERE status = 'Aktif' AND departemen = 'Sales');
:::

:::soal S4.2 sql
Berapa orang yang direkrut setiap tahun? Tampilkan tahun dan jumlahnya, urut dari tahun terlama. Pakai `tanggal_masuk`.
---
SELECT strftime('%Y', tanggal_masuk) AS tahun, COUNT(*) AS direkrut
FROM karyawan
GROUP BY tahun
ORDER BY tahun;
:::

:::soal S4.3 sql
Siapa karyawan aktif dengan jam pelatihan terbanyak di setiap departemen? Tampilkan `departemen`, `nama`, dan `jam_pelatihan_2026`. Kalau ada yang seri, tampilkan semuanya.
---
WITH urut AS (
  SELECT departemen, nama, jam_pelatihan_2026,
         RANK() OVER (PARTITION BY departemen ORDER BY jam_pelatihan_2026 DESC) AS peringkat
  FROM karyawan
  WHERE status = 'Aktif'
)
SELECT departemen, nama, jam_pelatihan_2026
FROM urut
WHERE peringkat = 1;
:::

:::soal S4.4 sql
Dari yang keluar di 2026, berapa orang yang masa kerjanya kurang dari 365 hari? Tampilkan satu angka. Cocokkan dengan kalimat di HR-03.
---
SELECT COUNT(*) AS keluar_sebelum_setahun
FROM karyawan
WHERE tanggal_keluar >= '2026-01-01'
  AND julianday(tanggal_keluar) - julianday(tanggal_masuk) < 365;
:::

## 7. Setelah ini

Untuk latihan di komputer sendiri, unduh [kantor.db](latihan/kantor.db) dan buka dengan **DB Browser for SQLite** (gratis). Untuk soal tambahan, coba SQLBolt, lalu HackerRank SQL dan LeetCode Database mulai dari tingkat Easy.

Di pekerjaan, pembagiannya sering begini: SQL mengambil dan meringkas data, lalu hasilnya diolah lebih lanjut di Excel, Power BI, atau Python. Jalur berikutnya membahas yang terakhir: **[PY-01 Dasar Python](py-01-dasar-python.html)**.
