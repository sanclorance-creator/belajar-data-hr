<!--
judul: Model data dan kualitas data
ringkas: Merancang tabel fakta dan dimensi, menulis definisi metrik di satu tempat, menyimpan riwayat, dan menguji data sebelum dipakai.
-->
# Model data dan kualitas data

**Tujuan modul:** membangun data yang dipercaya satu perusahaan. Analis junior menulis query yang benar. Analis senior membuat orang lain sulit menulis query yang salah.

## Dua jenis database

Aplikasi absensi, kasir, dan rekrutmen menyimpan data untuk mencatat kejadian secepat mungkin. Tabelnya banyak dan kecil-kecil, sesuai aturan normalisasi di modul Merancang tabel. Laporan butuh kebalikannya: sedikit tabel, mudah digabung, cepat dihitung untuk jutaan baris.

| | Database aplikasi | Database analitik |
|---|---|---|
| Dipakai untuk | mencatat satu transaksi | meringkas banyak transaksi |
| Query khas | cari pesanan nomor 1042 | total penjualan per kota per bulan |
| Bentuk | banyak tabel ternormalisasi | fakta dan dimensi |
| Contoh | PostgreSQL, MySQL | BigQuery, Snowflake, DuckDB |

Memindahkan data dari yang pertama ke yang kedua, sambil dirapikan, adalah pekerjaan yang disebut ELT: *extract*, *load*, *transform*.

## Fakta dan dimensi

{{gambar:sql_bintang}}

**Tabel fakta** berisi kejadian atau pengukuran, dan angka yang bisa dijumlahkan. **Tabel dimensi** berisi keterangan: siapa, di mana, kapan, jenis apa. Bentuknya mirip bintang, jadi namanya *star schema*.

Sebelum membuat tabel fakta, selesaikan satu kalimat ini: *satu baris mewakili ...* . Istilahnya *grain*. Kalau jawabanmu "satu baris mewakili satu karyawan di satu akhir bulan", semua orang tahu cara memakainya. Kalau kamu tidak bisa menyelesaikan kalimatnya, tabelnya belum siap dibuat.

Kita bangun yang kecil: posisi karyawan di setiap akhir bulan sepanjang 2026.

```sql run
CREATE TABLE dim_bulan AS
WITH RECURSIVE k (akhir) AS (
  VALUES ('2026-01-31')
  UNION ALL
  SELECT date(akhir, 'start of month', '+2 months', '-1 day') FROM k WHERE akhir < '2026-10-31'
)
SELECT akhir AS bulan_id,
       strftime('%Y-%m', akhir) AS bulan,
       'K' || ((CAST(strftime('%m', akhir) AS INTEGER) + 2) / 3) AS kuartal
FROM k;

CREATE TABLE fakta_headcount AS
SELECT b.bulan_id, k.id AS karyawan_id, k.departemen, k.level, k.gaji_pokok
FROM dim_bulan AS b
JOIN karyawan AS k
  ON k.tanggal_masuk <= b.bulan_id
 AND (k.tanggal_keluar IS NULL OR k.tanggal_keluar > b.bulan_id);

SELECT b.kuartal, f.departemen,
       COUNT(DISTINCT b.bulan_id) AS bulan,
       ROUND(1.0 * COUNT(*) / COUNT(DISTINCT b.bulan_id), 1) AS rata_karyawan
FROM fakta_headcount AS f
JOIN dim_bulan AS b ON b.bulan_id = f.bulan_id
WHERE f.departemen IN ('IT', 'Sales')
GROUP BY b.kuartal, f.departemen;
```

Setelah tabel ini ada, pertanyaan "rata-rata karyawan Sales per kuartal" cukup satu `GROUP BY`. Orang yang tidak paham logika tanggal masuk dan keluar pun tidak bisa salah, karena logikanya sudah dikerjakan sekali di tempat yang benar.

Perhatikan jebakan jumlah. Karyawan yang sama muncul di sepuluh bulan. Menjumlahkan semua baris untuk mendapat "total karyawan 2026" akan menghitung orang yang sama sepuluh kali. Fakta seperti ini disebut *semi-additive*: boleh dijumlahkan antar departemen, tidak boleh dijumlahkan antar bulan.

## Satu definisi, satu tempat

Tanya tiga orang berapa turnover perusahaan, dan kamu bisa mendapat tiga angka. Yang satu menghitung karyawan yang diberhentikan, yang lain tidak. Yang satu memakai jumlah karyawan awal tahun, yang lain rata-rata. Semuanya merasa benar.

Tulis definisinya sebagai `VIEW`. View adalah query yang diberi nama dan dipakai seperti tabel.

```sql run
CREATE VIEW v_turnover_2026 AS
WITH dasar AS (
  SELECT departemen,
         SUM(tanggal_masuk < '2026-01-01' AND (tanggal_keluar IS NULL OR tanggal_keluar >= '2026-01-01')) AS awal,
         SUM(tanggal_keluar IS NULL) AS akhir,
         SUM(tanggal_keluar >= '2026-01-01') AS keluar,
         SUM(tanggal_keluar >= '2026-01-01' AND alasan_keluar <> 'Diberhentikan') AS keluar_sukarela
  FROM karyawan
  GROUP BY departemen
)
SELECT departemen, awal, akhir, keluar, keluar_sukarela,
       ROUND(100.0 * keluar / ((awal + akhir) / 2.0), 1)          AS turnover,
       ROUND(100.0 * keluar_sukarela / ((awal + akhir) / 2.0), 1) AS turnover_sukarela
FROM dasar;

SELECT departemen, keluar, keluar_sukarela, turnover, turnover_sukarela
FROM v_turnover_2026
ORDER BY turnover DESC;
```

Sekarang dashboard, laporan bulanan, dan Excel atasanmu mengambil dari view yang sama. Kalau definisinya disepakati berubah, kamu mengubahnya di satu tempat.

Perlu dicatat, view tidak menyimpan hasil. Setiap dipanggil, query di dalamnya berjalan lagi. Kalau berat, simpan hasilnya jadi tabel yang diperbarui terjadwal. Di PostgreSQL ada `MATERIALIZED VIEW` untuk itu.

## Menyimpan riwayat

Bulan ini Ayu pindah dari Marketing ke Sales. Kamu mengubah barisnya. Besok, laporan tahun lalu ikut berubah: semua pencapaian Ayu di Marketing tiba-tiba tercatat di Sales.

Caranya jangan menimpa. Beri setiap versi masa berlaku.

```sql run
CREATE TABLE riwayat_jabatan (
  karyawan_id    TEXT NOT NULL,
  departemen     TEXT NOT NULL,
  level          TEXT NOT NULL,
  berlaku_dari   TEXT NOT NULL,
  berlaku_sampai TEXT NOT NULL DEFAULT '9999-12-31',
  PRIMARY KEY (karyawan_id, berlaku_dari)
);
INSERT INTO riwayat_jabatan VALUES
  ('KRY-0226', 'Marketing', 'Staff',      '2024-03-01', '2025-12-31'),
  ('KRY-0226', 'Sales',     'Staff',      '2026-01-01', '2026-08-31'),
  ('KRY-0226', 'Sales',     'Supervisor', '2026-09-01', '9999-12-31');

SELECT departemen, level
FROM riwayat_jabatan
WHERE karyawan_id = 'KRY-0226'
  AND '2026-05-15' BETWEEN berlaku_dari AND berlaku_sampai;
```

Pertanyaan "apa jabatannya pada 15 Mei 2026" sekarang punya jawaban yang tidak akan berubah. Teknik ini dikenal sebagai *slowly changing dimension* tipe 2. Tanggal `9999-12-31` hanya penanda bahwa versi itu masih berlaku, supaya `BETWEEN` tetap bekerja tanpa menangani `NULL`.

## Menguji data seperti menguji kode

Data rusak jarang berteriak. Ia menyelinap lewat file yang kolomnya bergeser, id yang kembar, atau tanggal keluar yang lebih awal daripada tanggal masuk. Tulis tesnya sebagai query, dan jalankan setiap kali data baru datang.

Polanya: setiap tes menghitung baris yang melanggar. Hasil yang diharapkan selalu nol.

```sql run
SELECT 'id karyawan kembar' AS tes,
       COUNT(*) - COUNT(DISTINCT id) AS pelanggaran FROM karyawan
UNION ALL
SELECT 'keluar sebelum masuk', COUNT(*) FROM karyawan WHERE tanggal_keluar < tanggal_masuk
UNION ALL
SELECT 'status dan tanggal tidak cocok', COUNT(*) FROM karyawan
 WHERE (status = 'Aktif') <> (tanggal_keluar IS NULL)
UNION ALL
SELECT 'departemen tidak dikenal', COUNT(*) FROM karyawan
 WHERE departemen NOT IN (SELECT departemen FROM departemen)
UNION ALL
SELECT 'gaji di luar kewajaran', COUNT(*) FROM karyawan WHERE gaji_pokok NOT BETWEEN 1000000 AND 200000000
UNION ALL
SELECT 'tahap Offering tanpa tanggal', COUNT(*) FROM rekrutmen
 WHERE tahap_terakhir = 'Offering' AND tgl_offer IS NULL
UNION ALL
SELECT 'id kembar di data_kotor', COUNT(*) - COUNT(DISTINCT id) FROM data_kotor;
```

Enam tes pertama lulus. Yang terakhir menemukan 5 baris kembar di `data_kotor`, persis tugas tes itu.

Enam jenis pemeriksaan yang layak dimiliki setiap tabel penting:

| Jenis | Pertanyaannya |
|---|---|
| Keunikan | Apakah kuncinya benar-benar unik? |
| Kelengkapan | Apakah kolom wajib terisi semua? |
| Rentang | Apakah nilainya masuk akal? |
| Hubungan | Apakah semua id punya induk? |
| Konsistensi | Apakah dua kolom yang berkaitan saling cocok? |
| Kesegaran | Kapan data terakhir masuk? |

Alat seperti dbt menjalankan tes semacam ini otomatis setiap kali tabel dibangun ulang. Idenya sama dengan yang baru saja kamu tulis.

## Pipa data yang boleh dijalankan dua kali

Skrip pengisian data pasti suatu hari gagal di tengah jalan dan harus diulang. Kalau dijalankan dua kali membuat datanya dobel, kamu punya masalah. Sifat "hasilnya sama walaupun diulang" disebut *idempotent*.

Cara pertama, hapus dulu periode yang akan diisi, lalu isi lagi. Cara kedua, *upsert*: kalau kuncinya sudah ada, perbarui.

```sql run
CREATE TABLE ringkasan (
  bulan      TEXT NOT NULL,
  departemen TEXT NOT NULL,
  pelamar    INTEGER NOT NULL,
  PRIMARY KEY (bulan, departemen)
);

INSERT INTO ringkasan
SELECT strftime('%Y-%m', tgl_melamar), departemen, COUNT(*) FROM rekrutmen GROUP BY 1, 2;

-- dijalankan lagi, seolah-olah skripnya diulang
INSERT INTO ringkasan
SELECT strftime('%Y-%m', tgl_melamar), departemen, COUNT(*) FROM rekrutmen WHERE true GROUP BY 1, 2
ON CONFLICT (bulan, departemen) DO UPDATE SET pelamar = excluded.pelamar;

SELECT COUNT(*) AS baris, SUM(pelamar) AS total_pelamar FROM ringkasan;
```

Totalnya tetap 240, sama dengan jumlah baris di `rekrutmen`. `excluded` adalah nama untuk baris yang baru saja ditolak karena kuncinya sudah ada. Sintaks yang sama berlaku di PostgreSQL. MySQL memakai `ON DUPLICATE KEY UPDATE`.

## Yang ditulis di dokumentasi

Tabel tanpa keterangan akan ditafsirkan sesuka pembacanya. Cukup lima hal per tabel:

1. Satu baris mewakili apa.
2. Kolom kuncinya apa.
3. Diperbarui kapan, dari mana.
4. Arti kolom yang tidak jelas dari namanya, termasuk satuannya.
5. Siapa yang bisa ditanya.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Total membengkak setelah digabung | *grain* kedua tabel berbeda | ringkas sampai *grain*-nya sama, baru gabungkan |
| Angka yang sama berbeda di dua laporan | definisi ditulis ulang di tiap laporan | satu view untuk satu metrik |
| Laporan lama berubah sendiri | riwayat ditimpa | simpan versi dengan masa berlaku |
| Data dobel setelah skrip diulang | hanya `INSERT` | hapus per periode, atau *upsert* |

## Latihan SQL-11

:::soal 11.1 sql
Buat view `v_funnel_sumber` berisi `sumber`, `pelamar`, dan `diterima` dari tabel `rekrutmen`, lalu tampilkan isinya urut dari `diterima` terbanyak, kemudian `sumber`.
---
CREATE VIEW v_funnel_sumber AS
SELECT sumber, COUNT(*) AS pelamar, SUM(status_akhir = 'Diterima') AS diterima
FROM rekrutmen
GROUP BY sumber;
SELECT sumber, pelamar, diterima FROM v_funnel_sumber ORDER BY diterima DESC, sumber;
:::

:::soal 11.2 sql
Tulis dua tes untuk `rekrutmen`, digabung dengan `UNION ALL`, kolomnya `tes` dan `pelanggaran`: (1) `offer sebelum melamar`, tanggal offer lebih awal daripada tanggal melamar; (2) `diterima tanpa tanggal mulai`, status Diterima tapi `tgl_mulai_kerja` kosong.
---
SELECT 'offer sebelum melamar' AS tes, COUNT(*) AS pelanggaran
FROM rekrutmen WHERE tgl_offer < tgl_melamar
UNION ALL
SELECT 'diterima tanpa tanggal mulai', COUNT(*)
FROM rekrutmen WHERE status_akhir = 'Diterima' AND tgl_mulai_kerja IS NULL;
:::

:::soal 11.3 sql
Buat `fakta_keluar` dari `karyawan` dengan *grain* satu baris per orang yang keluar: `karyawan_id`, `departemen`, `bulan` (bentuk `2026-01`), dan `masa_kerja_hari` (bilangan bulat). Lalu tampilkan rata-rata `masa_kerja_hari` per departemen sebagai `rata_hari` (dibulatkan), urut dari yang terpendek.
---
CREATE TABLE fakta_keluar AS
SELECT id AS karyawan_id, departemen,
       strftime('%Y-%m', tanggal_keluar) AS bulan,
       CAST(julianday(tanggal_keluar) - julianday(tanggal_masuk) AS INTEGER) AS masa_kerja_hari
FROM karyawan
WHERE tanggal_keluar IS NOT NULL;
SELECT departemen, ROUND(AVG(masa_kerja_hari)) AS rata_hari
FROM fakta_keluar
GROUP BY departemen
ORDER BY rata_hari;
:::

**11.4 (rancangan)** Pilih satu proses di kampus atau kantormu, misalnya peminjaman buku atau cuti. Tulis *grain* tabel faktanya dalam satu kalimat, sebutkan tiga dimensinya, dan tiga tes kualitas data yang akan kamu pasang. Bandingkan dengan daftar enam pemeriksaan di atas.
===KUIS===
?? Apa yang dimaksud *grain* sebuah tabel fakta?
= Apa yang diwakili oleh satu baris
- Jumlah baris di dalam tabelnya
- Kolom yang dipakai sebagai kunci utama
- Tingkat kecepatan query di tabel itu
> Kalimat "satu baris mewakili ..." harus bisa diselesaikan sebelum tabelnya dibuat.
?? Mana yang termasuk dimensi, bukan fakta?
= Nama dan level karyawan
- Jumlah jam lembur per hari
- Nilai penjualan per transaksi
- Lama proses rekrutmen dalam hari
> Dimensi berisi keterangan untuk menyaring dan mengelompokkan. Fakta berisi angka yang diukur.
?? Kenapa definisi turnover sebaiknya ditulis sebagai view?
= Supaya semua laporan memakai rumus yang sama
- Supaya hasilnya tersimpan dan tidak dihitung lagi
- Supaya datanya tidak bisa dibaca orang lain
- Supaya tabel aslinya boleh dihapus
> Kalau rumusnya berubah, cukup diubah di satu tempat dan semua laporan ikut.
?? Tabel `fakta_headcount` berisi satu baris per karyawan per akhir bulan. Hitungan mana yang salah?
= Menjumlahkan semua baris untuk mendapat jumlah karyawan setahun
- Menghitung baris satu bulan untuk mendapat jumlah karyawan bulan itu
- Merata-ratakan jumlah per bulan untuk mendapat rata-rata setahun
- Menghitung baris per departemen di satu bulan
> Orang yang sama muncul di banyak bulan. Fakta ini tidak boleh dijumlahkan antar waktu.
?? Karyawan pindah departemen. Cara mencatat supaya laporan tahun lalu tidak berubah?
= Menambah baris baru dengan masa berlaku, baris lama ditutup
- Mengubah kolom departemen di baris yang ada
- Menghapus baris lama lalu menambah baris baru
- Menulis departemen lama di kolom catatan
> Itu inti *slowly changing dimension* tipe 2: setiap versi punya tanggal mulai dan tanggal selesai.
?? Tes kualitas data yang baik menghasilkan apa kalau datanya sehat?
= Nol baris pelanggaran
- Jumlah seluruh baris tabel
- Satu baris berisi kata lulus
- Daftar kolom yang terisi
> Tes menghitung pelanggaran. Nol berarti aman, dan angka selain nol langsung menunjukkan seberapa besar masalahnya.
?? Skrip harian gagal di tengah dan dijalankan ulang. Sifat apa yang mencegah data jadi dobel?
= *Idempotent*, hasilnya sama walaupun diulang
- *Covering*, semua kolomnya ada di indeks
- *Normalized*, tiap fakta di satu tempat
- *Correlated*, bergantung pada baris luar
> Caranya hapus per periode sebelum mengisi, atau pakai `ON CONFLICT DO UPDATE`.
?? Menggabungkan tabel bulanan dengan tabel harian membuat totalnya membengkak. Penyebabnya?
= *Grain* keduanya berbeda sehingga baris bulanan terulang
- Tabel harian selalu berisi data yang salah
- `JOIN` tidak boleh dipakai pada kolom yang berisi tanggal
- Tabel bulanan tidak punya indeks
> Ringkas tabel harian ke tingkat bulan dulu, baru gabungkan.
?? Tes `(status = 'Aktif') <> (tanggal_keluar IS NULL)` memeriksa jenis kualitas yang mana?
= Konsistensi antara dua kolom yang berkaitan
- Keunikan kunci utamanya
- Kesegaran data terakhir
- Rentang nilai yang wajar untuk tiap kolomnya
> Karyawan aktif seharusnya tidak punya tanggal keluar. Kalau tidak cocok, salah satu kolomnya salah.
?? Apa beda utama database aplikasi dan database analitik?
= Yang satu dioptimalkan untuk mencatat, yang lain untuk meringkas
- Yang satu memakai SQL, yang lain tidak
- Yang satu gratis, yang lain selalu berbayar
- Yang satu menyimpan teks, yang lain hanya angka
> Bentuk tabelnya mengikuti pekerjaannya: banyak tabel kecil untuk mencatat, fakta dan dimensi untuk laporan.
