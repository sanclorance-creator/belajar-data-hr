<!--
judul: SQL-02 Meringkas data
ringkas: COUNT, AVG, GROUP BY, HAVING, dan CASE WHEN: PivotTable versi SQL.
-->
# Meringkas data dengan GROUP BY

**Tujuan modul:** mengubah ratusan baris jadi tabel ringkasan, menyaring hasil ringkasan, dan membuat kategori sendiri. Setelah ini kamu bisa mengerjakan hampir semua yang dilakukan PivotTable di Excel.

## 1. Fungsi agregat

Fungsi agregat menerima banyak baris dan mengembalikan satu angka.

| Fungsi | Menghitung | Padanan Excel |
|---|---|---|
| `COUNT(*)` | jumlah baris | `COUNTA` |
| `COUNT(kolom)` | jumlah baris yang kolomnya tidak NULL | `COUNTA` pada kolom itu |
| `COUNT(DISTINCT kolom)` | jumlah nilai berbeda | tidak ada yang langsung |
| `SUM(kolom)` | total | `SUM` |
| `AVG(kolom)` | rata-rata | `AVERAGE` |
| `MIN(kolom)`, `MAX(kolom)` | terkecil, terbesar | `MIN`, `MAX` |

```sql run
SELECT COUNT(*)                   AS semua_baris,
       COUNT(tanggal_keluar)      AS yang_keluar,
       COUNT(DISTINCT departemen) AS jumlah_departemen
FROM karyawan;
```

`AS` memberi nama pada kolom hasil. Tanpa itu, judul kolomnya jadi `COUNT(*)` dan sulit dibaca.

Perhatikan bedanya 300 dan 121. `COUNT(tanggal_keluar)` melewati baris yang kosong, jadi yang terhitung hanya orang yang sudah keluar.

## 2. GROUP BY: satu baris per kelompok

{{gambar:sql_groupby}}

Pertanyaannya: berapa karyawan aktif dan rata-rata gaji tiap departemen?

```sql run
SELECT departemen,
       COUNT(*)               AS headcount,
       ROUND(AVG(gaji_pokok)) AS rata_gaji
FROM karyawan
WHERE status = 'Aktif'
GROUP BY departemen
ORDER BY headcount DESC;
```

Angkanya sama dengan tabel 6.A di kunci jawaban Excel. `ROUND(angka, 2)` membulatkan ke dua desimal, dan `ROUND(angka)` ke bilangan bulat.

**Aturan penting:** setiap kolom di `SELECT` harus ada di `GROUP BY` atau dibungkus fungsi agregat. Kalau kamu menulis `SELECT departemen, nama, COUNT(*)` lalu `GROUP BY departemen`, nama siapa yang harus ditampilkan untuk 53 orang Operasional? Sebagian besar database menolak query itu. SQLite, yang dipakai di halaman ini, tidak menolak dan menampilkan satu nama sembarang, jadi kamu yang harus waspada.

Kelompoknya boleh lebih dari satu kolom:

```sql run
SELECT departemen, level, COUNT(*) AS jumlah
FROM karyawan
WHERE status = 'Aktif'
GROUP BY departemen, level
ORDER BY departemen, jumlah DESC;
```

Kalau di PivotTable, ini sama dengan menaruh Departemen dan Level di Rows.

## 3. HAVING: menyaring hasil ringkasan

`WHERE` menyaring baris **sebelum** dikelompokkan. Untuk menyaring **kelompok** yang sudah dihitung, pakai `HAVING`.

```sql run
SELECT departemen, COUNT(*) AS headcount
FROM karyawan
WHERE status = 'Aktif'
GROUP BY departemen
HAVING COUNT(*) >= 25
ORDER BY headcount DESC;
```

Kenapa tidak `WHERE COUNT(*) >= 25`? Karena saat `WHERE` bekerja, kelompoknya belum ada, jadi belum ada yang bisa dihitung.

{{gambar:sql_urutan}}

Gambar ini juga menjawab banyak kebingungan lain. `WHERE` tidak mengenal nama yang kamu buat dengan `AS`, sebab `SELECT` baru dikerjakan belakangan. `ORDER BY` mengenalnya, karena bekerja paling akhir.

## 4. CASE WHEN: IF versi SQL

Di Excel, kategori gaji dibuat dengan `IF` bertingkat. Versi SQL-nya:

```sql run
SELECT CASE
         WHEN gaji_pokok >= 15000000 THEN 'Tinggi'
         WHEN gaji_pokok >= 8000000  THEN 'Menengah'
         ELSE 'Standar'
       END AS kategori,
       COUNT(*) AS jumlah
FROM karyawan
WHERE status = 'Aktif'
GROUP BY kategori
ORDER BY jumlah DESC;
```

Syarat dibaca dari atas, dan yang pertama cocok langsung dipakai. Jadi urutkan dari yang paling ketat. "Menengah" berisi 88 orang, sama dengan hasil versi Excel-nya di DA-03.

### Menghitung persentase dengan CASE

Trik ini akan sering kamu pakai: ubah syarat jadi 1 dan 0, lalu jumlahkan. Hasilnya jumlah baris yang memenuhi syarat.

```sql run
SELECT sumber,
       COUNT(*) AS pelamar,
       SUM(CASE WHEN status_akhir = 'Diterima' THEN 1 ELSE 0 END) AS diterima,
       ROUND(100.0 * SUM(CASE WHEN status_akhir = 'Diterima' THEN 1 ELSE 0 END)
             / COUNT(*), 1) AS persen_diterima
FROM rekrutmen
GROUP BY sumber
ORDER BY persen_diterima DESC;
```

Referral paling sering berujung diterima: 27.6%, dari hanya 29 pelamar. Website cuma 3.1%. Versi Excel-nya ada di HR-02.

Kenapa `100.0`, bukan `100`? Di SQLite dan beberapa database lain, bilangan bulat dibagi bilangan bulat hasilnya dipotong jadi bulat, sehingga `8 / 29` menjadi 0. Satu angka berdesimal cukup untuk mencegahnya.

## 5. NULL di dalam rata-rata

`AVG` melewati NULL, sama seperti `AVERAGE` di Excel. Biasanya itu yang kamu mau, tapi cek dulu berapa baris yang benar-benar dihitung:

```sql run
SELECT COUNT(*)                         AS semua_baris,
       COUNT(hari_absen_2026)           AS ada_datanya,
       ROUND(AVG(hari_absen_2026), 2)   AS rata_absen
FROM karyawan;
```

Rata-rata 2.48 itu dari 204 orang, bukan 300. Sisanya keluar sebelum 2026 sehingga tidak punya catatan absen. Tulis n-nya saat melaporkan rata-rata.

## Mengelompokkan menurut hasil hitungan

Yang dikelompokkan tidak harus kolom asli. Berapa orang yang masuk tiap tahun? Kolom tahunnya tidak ada, jadi kita hitung dari tanggal:

```sql run
SELECT strftime('%Y', tanggal_masuk) AS tahun,
       COUNT(*)                      AS masuk,
       SUM(status = 'Aktif')         AS masih_ada,
       ROUND(100.0 * SUM(status = 'Aktif') / COUNT(*)) AS persen
FROM karyawan
GROUP BY tahun
HAVING tahun >= '2020'
ORDER BY tahun;
```

`SUM(status = 'Aktif')` jalan pintas SQLite dan MySQL untuk `SUM(CASE WHEN status = 'Aktif' THEN 1 ELSE 0 END)`. Syarat yang benar bernilai 1, yang salah bernilai 0, jadi menjumlahkannya sama dengan menghitung.

Angkatan 2023 mencolok: yang masuk paling banyak, 46 orang, dan hampir separuhnya sudah pergi padahal baru tiga tahun. Satu baris hasil bisa membuka satu pertanyaan baru, dan memang begitu cara kerja analisis.

## Rata-rata dari rata-rata

Atasan meminta rata-rata gaji perusahaan. Kamu sudah punya rata-rata per departemen, jadi tinggal dirata-ratakan lagi? Lihat bedanya:

```sql run
SELECT ROUND(AVG(rata)) AS rata_dari_rata,
       (SELECT ROUND(AVG(gaji_pokok)) FROM karyawan WHERE status = 'Aktif') AS yang_benar
FROM (SELECT departemen, AVG(gaji_pokok) AS rata
      FROM karyawan
      WHERE status = 'Aktif'
      GROUP BY departemen);
```

Selisihnya sekitar Rp 200 ribu. Cara pertama menganggap HR yang berisi 20 orang sama berat dengan Operasional yang berisi 53. Selalu hitung rata-rata dari data dasarnya, atau simpan jumlah dan totalnya supaya bisa digabungkan dengan benar.

## Membaca hasil ringkasan

Setiap tabel ringkasan sebaiknya dibaca dengan tiga pertanyaan:

- **Berapa orang di balik angka ini?** Rata-rata dari 3 orang tidak sekuat rata-rata dari 53 orang. Karena itu selalu sertakan `COUNT(*)`.
- **Apa yang tidak muncul?** Kelompok tanpa data tidak punya baris. Departemen Legal yang belum berisi siapa pun tidak akan terlihat.
- **Jumlahnya cocok?** Jumlahkan kolom hitungannya. Kalau tidak sama dengan total di awal, ada kelompok yang hilang atau terhitung dua kali.

## 6. Kesalahan yang paling sering

| Gejala | Penyebab |
|---|---|
| `misuse of aggregate` | `COUNT` atau `AVG` dipakai di `WHERE`. Pindahkan ke `HAVING` |
| Hasil cuma satu baris | Lupa `GROUP BY` |
| Persentase semuanya 0 | Pembagian bilangan bulat. Kalikan `100.0` |
| Angka per kelompok tidak cocok dengan total | Ada NULL, atau saringan `WHERE` terlewat |

## 7. Latihan SQL-02

:::soal S2.1 sql
Berapa orang yang keluar untuk setiap `alasan_keluar`? Tampilkan alasan dan jumlahnya. Baris yang alasannya kosong jangan ikut.
---
SELECT alasan_keluar, COUNT(*) AS jumlah
FROM karyawan
WHERE alasan_keluar IS NOT NULL
GROUP BY alasan_keluar;
:::

:::soal S2.2 sql
Untuk karyawan aktif, tampilkan tiap `kota`, jumlah orangnya, dan rata-rata `skor_engagement` dibulatkan dua desimal. Urutkan dari kota dengan orang terbanyak.
---
SELECT kota, COUNT(*) AS jumlah, ROUND(AVG(skor_engagement), 2) AS engagement
FROM karyawan
WHERE status = 'Aktif'
GROUP BY kota
ORDER BY jumlah DESC;
:::

:::soal S2.3 sql
Tampilkan total `gaji_pokok` per bulan tiap departemen untuk karyawan aktif, tapi hanya departemen yang totalnya di atas Rp 270 juta.
---
SELECT departemen, SUM(gaji_pokok) AS total_gaji
FROM karyawan
WHERE status = 'Aktif'
GROUP BY departemen
HAVING SUM(gaji_pokok) > 270000000;
:::

:::soal S2.4 sql
Dari tabel `rekrutmen`, tampilkan posisi yang dilamar minimal 20 orang, beserta jumlah pelamar dan rata-rata `skor_psikotes` (satu desimal).
---
SELECT posisi, COUNT(*) AS pelamar, ROUND(AVG(skor_psikotes), 1) AS rata_psikotes
FROM rekrutmen
GROUP BY posisi
HAVING COUNT(*) >= 20;
:::

:::soal S2.5 sql
Hitung eNPS per departemen dari tabel `survei`. Tampilkan `departemen` dan eNPS dibulatkan satu desimal. Rumusnya: persentase yang menjawab 9 atau 10, dikurangi persentase yang menjawab 0 sampai 6. Kolomnya bernama `enps`.
---
SELECT departemen,
       ROUND(100.0 * (SUM(CASE WHEN enps >= 9 THEN 1 ELSE 0 END)
                    - SUM(CASE WHEN enps <= 6 THEN 1 ELSE 0 END)) / COUNT(enps), 1) AS skor_enps
FROM survei
GROUP BY departemen;
:::

:::soal S2.6 sql
Untuk tiap kuartal di 2026, berapa pelamar dan berapa yang diterima? Kolomnya `kuartal` (`K1` sampai `K3`), `pelamar`, `diterima`. Petunjuk: `CASE` pada bulan dari `strftime('%m', tgl_melamar)`.
---
SELECT CASE WHEN strftime('%m', tgl_melamar) <= '03' THEN 'K1'
            WHEN strftime('%m', tgl_melamar) <= '06' THEN 'K2'
            ELSE 'K3' END AS kuartal,
       COUNT(*) AS pelamar,
       SUM(status_akhir = 'Diterima') AS diterima
FROM rekrutmen
GROUP BY kuartal
ORDER BY kuartal;
:::

Lanjut ke **[SQL-03 Menggabungkan tabel](sq-03-menggabungkan-tabel.html)**.
