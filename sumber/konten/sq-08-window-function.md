<!--
judul: Window function
ringkas: Peringkat, total berjalan, perbandingan dengan baris sebelumnya, dan rata-rata bergerak tanpa kehilangan satu baris pun.
-->
# Window function

**Tujuan modul:** menghitung sesuatu dari sekelompok baris tanpa meleburkan barisnya. Setelah ini, pertanyaan seperti "berapa naiknya dari bulan lalu" dan "siapa tiga terbaik di tiap departemen" selesai dalam satu query.

## Ide dasarnya

`GROUP BY` menjawab "berapa rata-rata gaji tiap departemen", tapi orang-orangnya hilang. Window function menempelkan jawaban itu di sebelah setiap orang.

```sql run
SELECT nama, departemen, gaji_pokok,
       ROUND(AVG(gaji_pokok) OVER (PARTITION BY departemen)) AS rata_dep,
       gaji_pokok - ROUND(AVG(gaji_pokok) OVER (PARTITION BY departemen)) AS selisih
FROM karyawan
WHERE status = 'Aktif' AND level = 'Manager'
ORDER BY departemen, gaji_pokok DESC;
```

`OVER` adalah tanda bahwa fungsi di depannya bekerja sebagai window function. Isi kurungnya menjelaskan jendelanya:

- `PARTITION BY` membagi baris jadi kelompok. Tanpa ini, seluruh hasil dianggap satu kelompok.
- `ORDER BY` memberi urutan di dalam kelompok. Wajib untuk peringkat, total berjalan, dan perbandingan antar baris.
- `ROWS BETWEEN ...` mempersempit jendela jadi beberapa baris di sekitar baris sekarang.

Ada satu aturan yang menjelaskan banyak kebingungan: window function dikerjakan setelah `WHERE`, `GROUP BY`, dan `HAVING`. Karena itu hasilnya tidak bisa disaring di `WHERE` query yang sama. Bungkus dengan `WITH`, lalu saring di luar.

## Tiga cara memberi peringkat

```sql run
SELECT nama, rating_kinerja,
       ROW_NUMBER() OVER (ORDER BY rating_kinerja DESC, nama) AS nomor,
       RANK()       OVER (ORDER BY rating_kinerja DESC) AS rank_,
       DENSE_RANK() OVER (ORDER BY rating_kinerja DESC) AS dense
FROM karyawan
WHERE status = 'Aktif' AND departemen = 'IT'
LIMIT 6;
```

Tiga orang IT punya rating 5. `ROW_NUMBER` tetap memberi nomor berbeda. `RANK` memberi mereka peringkat 1 semua, lalu melompat ke 4. `DENSE_RANK` juga memberi 1 semua, tapi lanjut ke 2.

Pilih menurut pertanyaannya. Butuh tepat satu baris per kelompok, pakai `ROW_NUMBER`. Butuh peringkat seperti lomba, pakai `RANK`. Butuh "nilai tertinggi kedua", pakai `DENSE_RANK`.

## Terbaik di tiap kelompok

Pola yang paling sering dipakai analis. Beri nomor di dalam kelompok, lalu ambil nomor kecil saja.

```sql run
WITH urut AS (
  SELECT departemen, nama, level, gaji_pokok,
         ROW_NUMBER() OVER (PARTITION BY departemen
                            ORDER BY gaji_pokok DESC) AS nomor
  FROM karyawan
  WHERE status = 'Aktif'
)
SELECT departemen, nama, level, gaji_pokok
FROM urut
WHERE nomor = 1;
```

Pola yang sama dipakai untuk mengambil catatan terbaru tiap orang: `PARTITION BY id ORDER BY tanggal DESC`, lalu `nomor = 1`. Ini juga cara membuang duplikat yang lebih rapi daripada `DISTINCT`, karena kamu menentukan baris mana yang dipertahankan.

```sql run
WITH urut AS (
  SELECT id, TRIM(nama) AS nama, kota,
         ROW_NUMBER() OVER (PARTITION BY id ORDER BY kota IS NULL) AS nomor
  FROM data_kotor
)
SELECT COUNT(*) AS baris_asli,
       SUM(nomor = 1) AS setelah_dibuang,
       SUM(nomor > 1) AS duplikat
FROM urut;
```

`ORDER BY kota IS NULL` menaruh baris yang kotanya terisi di depan, jadi kalau ada dua versi, yang lengkap yang dipilih.

## Persen dari total

`SUM(...) OVER ()` dengan kurung kosong berarti jendelanya seluruh hasil. Gabungkan dengan `GROUP BY`, dan persentase selesai tanpa subquery:

```sql run
SELECT departemen,
       COUNT(*) AS aktif,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS persen
FROM karyawan
WHERE status = 'Aktif'
GROUP BY departemen
ORDER BY aktif DESC;
```

`SUM(COUNT(*)) OVER ()` kelihatan aneh, tapi bacanya urut: hitung dulu per departemen, lalu jumlahkan hasil hitungan itu di seluruh baris.

## Total berjalan

Tambahkan `ORDER BY` di dalam `OVER`, dan penjumlahan jadi bertahap dari baris pertama sampai baris sekarang.

```sql run
WITH bulanan AS (
  SELECT strftime('%Y-%m', tanggal_masuk) AS bulan, COUNT(*) AS masuk
  FROM karyawan
  WHERE tanggal_masuk >= '2026-01-01'
  GROUP BY bulan
)
SELECT bulan, masuk,
       SUM(masuk) OVER (ORDER BY bulan) AS total_berjalan
FROM bulanan;
```

Sampai Oktober sudah 39 orang masuk. Dengan total berjalan, kamu bisa membandingkannya langsung dengan target tahunan di bulan mana pun.

## LAG dan LEAD: melihat baris tetangga

`LAG` mengambil nilai dari baris sebelumnya, `LEAD` dari baris berikutnya. Inilah cara menghitung kenaikan dari tahun ke tahun:

```sql run
WITH tahunan AS (
  SELECT strftime('%Y', tanggal_keluar) AS tahun, COUNT(*) AS keluar
  FROM karyawan
  WHERE tanggal_keluar IS NOT NULL
  GROUP BY tahun
)
SELECT tahun, keluar,
       LAG(keluar) OVER (ORDER BY tahun) AS tahun_lalu,
       ROUND(100.0 * (keluar - LAG(keluar) OVER (ORDER BY tahun))
             / LAG(keluar) OVER (ORDER BY tahun), 1) AS naik_persen
FROM tahunan
WHERE tahun >= '2021';
```

Dari 2025 ke 2026 naik 31,6 persen, dari 19 jadi 25 orang. Baris pertama kosong karena tidak ada tahun sebelumnya di hasil. Perhatikan juga: `WHERE tahun >= '2021'` dikerjakan lebih dulu, jadi `LAG` untuk 2021 tidak bisa melihat 2020. Kalau kamu butuh angka itu, saring di luar setelah `LAG` dihitung.

`LAG` juga bisa menghitung jarak waktu antar kejadian, misalnya berapa hari jeda antara satu rekrutmen dan berikutnya:

```sql run
SELECT nama, tanggal_masuk,
       CAST(julianday(tanggal_masuk)
            - julianday(LAG(tanggal_masuk) OVER (ORDER BY tanggal_masuk)) AS INTEGER) AS jeda_hari
FROM karyawan
WHERE departemen = 'IT' AND tanggal_masuk >= '2026-01-01';
```

## Rata-rata bergerak

Angka bulanan naik turun. Rata-rata tiga bulan terakhir membuat arahnya lebih mudah dibaca.

{{gambar:sql_frame}}

```sql run
WITH bulanan AS (
  SELECT strftime('%Y-%m', tanggal_masuk) AS bulan, COUNT(*) AS masuk
  FROM karyawan
  WHERE tanggal_masuk >= '2026-01-01'
  GROUP BY bulan
)
SELECT bulan, masuk,
       ROUND(AVG(masuk) OVER (ORDER BY bulan
             ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 1) AS rata_3_bulan
FROM bulanan;
```

Dua baris pertama belum punya tiga bulan, jadi rata-ratanya dihitung dari satu dan dua angka. Kalau itu menyesatkan pembaca, tampilkan `NULL` untuk baris yang jendelanya belum penuh, dengan `CASE WHEN ROW_NUMBER() OVER (ORDER BY bulan) >= 3 THEN ... END`.

## Jebakan LAST_VALUE

`FIRST_VALUE` dan `LAST_VALUE` mengambil nilai pertama dan terakhir di jendela. `LAST_VALUE` hampir selalu mengecewakan di percobaan pertama:

```sql run
SELECT nama, gaji_pokok,
       LAST_VALUE(nama) OVER (ORDER BY gaji_pokok DESC) AS tanpa_bingkai,
       LAST_VALUE(nama) OVER (ORDER BY gaji_pokok DESC
         ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS dengan_bingkai
FROM karyawan
WHERE status = 'Aktif' AND departemen = 'HR'
LIMIT 4;
```

Kalau ada `ORDER BY` dan bingkainya tidak ditulis, jendela bawaannya berhenti di baris sekarang. Jadi "nilai terakhir" adalah baris itu sendiri. Tulis bingkainya sampai `UNBOUNDED FOLLOWING`, atau lebih mudah lagi, balik urutannya dan pakai `FIRST_VALUE`.

## Membagi jadi kelompok sama besar

`NTILE(4)` membagi baris jadi empat kelompok yang jumlahnya setara. Untuk gaji, itulah kuartil:

```sql run
WITH kuartil AS (
  SELECT gaji_pokok, NTILE(4) OVER (ORDER BY gaji_pokok) AS q
  FROM karyawan
  WHERE status = 'Aktif'
)
SELECT q, COUNT(*) AS orang, MIN(gaji_pokok) AS terendah, MAX(gaji_pokok) AS tertinggi
FROM kuartil
GROUP BY q;
```

Tiga perempat karyawan bergaji di bawah Rp 11,75 juta, sedangkan seperempat teratas merentang sampai Rp 42,75 juta. Sebaran yang ekornya panjang seperti ini alasan median lebih jujur daripada rata-rata untuk gaji.

## Memberi nama jendela

Kalau satu jendela dipakai berkali-kali, beri nama dengan `WINDOW` di akhir query:

```sql
SELECT bulan, masuk,
       LAG(masuk) OVER w AS lalu,
       SUM(masuk) OVER w AS berjalan
FROM bulanan
WINDOW w AS (ORDER BY bulan);
```

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Error saat menulis `WHERE nomor = 1` | window dihitung setelah `WHERE` | bungkus dengan `WITH` |
| Urutan peringkat berubah tiap dijalankan | nilai kembar tanpa penentu | tambahkan kolom kedua di `ORDER BY` |
| Total berjalan sama di semua baris | lupa `ORDER BY` di dalam `OVER` | tambahkan urutannya |
| `LAG` membandingkan orang berbeda | lupa `PARTITION BY` | bagi menurut orangnya |
| Bulan yang kosong terlewat oleh `LAG` | baris bulannya memang tidak ada | isi kalendernya dulu, lihat modul berikutnya |

## Latihan SQL-08

:::soal 8.1 sql
Tampilkan tiga karyawan aktif dengan `skor_engagement` tertinggi di tiap departemen. Kolomnya `departemen`, `nama`, `skor_engagement`, `nomor`. Untuk skor yang sama, urutkan menurut nama. Urutkan hasil menurut departemen lalu nomor.
---
WITH urut AS (
  SELECT departemen, nama, skor_engagement,
         ROW_NUMBER() OVER (PARTITION BY departemen
                            ORDER BY skor_engagement DESC, nama) AS nomor
  FROM karyawan
  WHERE status = 'Aktif'
)
SELECT departemen, nama, skor_engagement, nomor
FROM urut
WHERE nomor <= 3
ORDER BY departemen, nomor;
:::

:::soal 8.2 sql
Hitung jumlah pelamar tiap bulan di 2026 beserta total berjalannya. Kolomnya `bulan` (bentuk `2026-01`), `pelamar`, `berjalan`.
---
WITH b AS (
  SELECT strftime('%Y-%m', tgl_melamar) AS bulan, COUNT(*) AS pelamar
  FROM rekrutmen
  GROUP BY bulan
)
SELECT bulan, pelamar, SUM(pelamar) OVER (ORDER BY bulan) AS berjalan
FROM b
ORDER BY bulan;
:::

:::soal 8.3 sql
Dari tabel pelamar per bulan tadi, tampilkan `bulan`, `pelamar`, dan `beda` (selisih dengan bulan sebelumnya).
---
WITH b AS (
  SELECT strftime('%Y-%m', tgl_melamar) AS bulan, COUNT(*) AS pelamar
  FROM rekrutmen
  GROUP BY bulan
)
SELECT bulan, pelamar, pelamar - LAG(pelamar) OVER (ORDER BY bulan) AS beda
FROM b
ORDER BY bulan;
:::

:::soal 8.4 sql
Siapa yang gajinya paling jauh di atas rata-rata level dan departemennya sendiri? Tampilkan lima teratas dari karyawan aktif: `nama`, `departemen`, `level`, dan `rasio` (gaji dibagi rata-rata kelompoknya, dua desimal).
---
SELECT nama, departemen, level,
       ROUND(gaji_pokok / AVG(gaji_pokok) OVER (PARTITION BY departemen, level), 2) AS rasio
FROM karyawan
WHERE status = 'Aktif'
ORDER BY rasio DESC, nama
LIMIT 5;
:::
===KUIS===
?? Apa beda utama `GROUP BY` dan `OVER (PARTITION BY ...)`?
= `GROUP BY` melebur baris, `PARTITION BY` mempertahankan semuanya
- `GROUP BY` untuk angka, `PARTITION BY` hanya untuk teks dan tanggal
- `PARTITION BY` hanya bisa dipakai bersama `COUNT`
- `GROUP BY` lebih baru daripada `PARTITION BY`
> Window function menempelkan hasil hitungan ke setiap baris, jadi jumlah barisnya tidak berubah.
?? Nilai 90, 90, 80. Apa hasil `RANK()` dan `DENSE_RANK()` untuk nilai 80?
= 3 dan 2
- 2 dan 3
- 2 dan 2
- 3 dan 3
> `RANK` melompat sebanyak nilai yang kembar, `DENSE_RANK` tidak.
?? Kenapa `WHERE ROW_NUMBER() OVER (...) = 1` menghasilkan error?
= Window function dihitung setelah `WHERE` selesai
- `ROW_NUMBER` hanya boleh dipakai di `ORDER BY`
- Angka 1 harus ditulis sebagai teks
- `WHERE` tidak mengenal tanda kurung bertingkat
> Hitung nomornya di dalam `WITH`, lalu saring di query luar.
?? Kamu ingin satu baris terbaru untuk tiap `kandidat_id`. Jendela mana yang benar?
= `ROW_NUMBER() OVER (PARTITION BY kandidat_id ORDER BY tanggal DESC)`
- `ROW_NUMBER() OVER (ORDER BY kandidat_id, tanggal)`
- `RANK() OVER (PARTITION BY tanggal ORDER BY kandidat_id)`
- `MAX(tanggal) OVER (ORDER BY kandidat_id)`
> Bagi menurut orangnya, urutkan dari yang terbaru, lalu ambil nomor 1.
?? `SUM(masuk) OVER (ORDER BY bulan)` menghasilkan apa?
= Jumlah dari bulan pertama sampai bulan di baris itu
- Jumlah semua bulan sekaligus, sama di setiap barisnya
- Jumlah bulan itu dan bulan berikutnya
- Jumlah masuk per bulan yang diurutkan
> Begitu ada `ORDER BY`, penjumlahannya bertahap. Tanpa `ORDER BY`, hasilnya total keseluruhan.
?? Bingkai untuk rata-rata tiga bulan terakhir termasuk bulan ini?
= `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`
- `ROWS BETWEEN 3 PRECEDING AND CURRENT ROW`
- `ROWS BETWEEN CURRENT ROW AND 2 FOLLOWING`
- `ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING`
> Dua baris sebelumnya ditambah baris sekarang, jadi tiga baris.
?? `LAST_VALUE(nama) OVER (ORDER BY gaji DESC)` selalu mengembalikan nama di baris itu sendiri. Kenapa?
= Jendela bawaannya berhenti di baris sekarang
- `LAST_VALUE` hanya bekerja untuk angka
- Urutannya harus naik supaya benar
- Kolom `nama` tidak ikut di dalam `ORDER BY`
> Tulis bingkainya sampai `UNBOUNDED FOLLOWING`, atau balik urutannya dan pakai `FIRST_VALUE`.
?? Menghitung persen tiap departemen dari total, mana yang benar?
= `100.0 * COUNT(*) / SUM(COUNT(*)) OVER ()`
- `100.0 * COUNT(*) / COUNT(*) OVER (PARTITION BY departemen)`
- `100.0 * SUM(*) OVER (ORDER BY departemen)`
- `COUNT(*) OVER () / 100.0`
> Kurung `OVER` yang kosong berarti jendelanya seluruh hasil, jadi penyebutnya total semua departemen.
?? Peringkat dua orang yang gajinya sama tertukar-tukar setiap query dijalankan. Perbaikannya?
= Menambah kolom kedua di `ORDER BY`, misalnya `id`
- Mengganti `ROW_NUMBER` dengan `COUNT`
- Menambah `LIMIT` di akhir query
- Menghapus `PARTITION BY` dari jendelanya
> Kalau nilai pertama sama, database bebas memilih urutan. Kolom kedua membuat urutannya pasti.
?? `NTILE(4)` pada 179 karyawan menghasilkan apa?
= Empat kelompok dengan isi 45, 45, 45, dan 44
- Empat kelompok dengan rentang gaji yang sama lebar
- Empat karyawan dengan gaji tertinggi
- Kelompok yang berisi empat orang semua
> `NTILE` menyamakan jumlah barisnya, bukan lebar rentang nilainya.
