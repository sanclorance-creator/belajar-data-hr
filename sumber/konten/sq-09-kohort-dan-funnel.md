<!--
judul: Kohort, funnel, dan tren
ringkas: Menghitung konversi tiap tahap, retensi per angkatan, dan tren bulanan yang tidak menyembunyikan bulan kosong.
-->
# Kohort, funnel, dan tren

**Tujuan modul:** menguasai tiga analisis yang paling sering diminta di kantor. Funnel menjawab di tahap mana orang gugur. Kohort menjawab berapa lama orang bertahan. Tren menjawab apakah keadaannya membaik atau memburuk.

## Funnel: di mana orang gugur

Tabel `rekrutmen` mencatat tahap terakhir yang dicapai tiap pelamar. Kalau langsung dihitung, hasilnya menipu:

```sql run
SELECT tahap_terakhir, COUNT(*) AS n
FROM rekrutmen
GROUP BY tahap_terakhir
ORDER BY n DESC;
```

Angka 56 di Psikotes bukan berarti 56 orang ikut psikotes. Itu orang yang berhenti di psikotes. Yang ikut psikotes adalah 56 orang ini ditambah semua orang yang lolos ke tahap sesudahnya.

{{gambar:sql_funnel}}

Jadi tiap tahap perlu diberi nomor urut, lalu untuk setiap tahap kita hitung pelamar yang sampai di nomor itu atau lebih jauh:

```sql run
WITH tahap (no, nama) AS (
  VALUES (1, 'Screening CV'), (2, 'Psikotes'), (3, 'Interview HR'),
         (4, 'Interview User'), (5, 'Offering')
),
pelamar AS (
  SELECT r.kandidat_id, t.no AS sampai
  FROM rekrutmen AS r
  JOIN tahap AS t ON t.nama = r.tahap_terakhir
),
corong AS (
  SELECT t.no, t.nama, COUNT(p.kandidat_id) AS masuk
  FROM tahap AS t
  LEFT JOIN pelamar AS p ON p.sampai >= t.no
  GROUP BY t.no, t.nama
)
SELECT nama, masuk,
       ROUND(100.0 * masuk / LAG(masuk) OVER (ORDER BY no), 1)         AS persen_dari_tahap_lalu,
       ROUND(100.0 * masuk / FIRST_VALUE(masuk) OVER (ORDER BY no), 1) AS persen_dari_awal
FROM corong
ORDER BY no;
```

`VALUES` membuat tabel kecil langsung di dalam query. Kuncinya di `p.sampai >= t.no`: satu pelamar yang mencapai Offering terhitung di kelima tahap.

Tahap demi tahap, sekitar 59 sampai 64 persen lolos. Tidak ada satu tahap yang bocor parah. Artinya kalau perusahaan ingin lebih banyak orang diterima, memperbaiki satu tahap saja tidak akan mengubah banyak. Yang lebih terasa adalah memperbaiki siapa yang masuk ke corong.

## Funnel per kelompok

Pertanyaan berikutnya selalu sama: siapa yang masuk itu datang dari mana?

```sql run
SELECT sumber,
       COUNT(*) AS pelamar,
       SUM(tahap_terakhir IN ('Interview User', 'Offering')) AS sampai_user,
       SUM(status_akhir = 'Diterima') AS diterima,
       ROUND(100.0 * SUM(status_akhir = 'Diterima') / COUNT(*), 1) AS persen_diterima
FROM rekrutmen
GROUP BY sumber
ORDER BY persen_diterima DESC;
```

Referral hanya mengirim 29 pelamar, tapi 27,6 persen di antaranya diterima. Jobstreet mengirim 73 dan persentasenya 11. Jumlah orang yang diterima dari keduanya sama, 8 orang, dengan beban penyaringan yang jauh berbeda.

Sebelum menyimpulkan, lihat ukurannya. Delapan orang dari 29 itu sedikit. Kalau dua orang saja nasibnya lain, persentasenya bergeser 7 poin. Tulis kesimpulannya sebagai dugaan yang kuat, bukan kepastian.

## Kohort: berapa yang masih bertahan

Kohort adalah kelompok orang yang memulai di waktu yang sama. Untuk karyawan, tahun masuknya. Pertanyaannya: dari yang masuk tahun 2022, berapa persen yang masih ada setelah satu tahun, dua tahun, tiga tahun?

```sql run
WITH masa AS (
  SELECT strftime('%Y', tanggal_masuk) AS angkatan,
         (julianday(COALESCE(tanggal_keluar, '2026-11-30')) - julianday(tanggal_masuk)) / 30.4375 AS bulan
  FROM karyawan
)
SELECT angkatan,
       COUNT(*) AS masuk,
       ROUND(100.0 * SUM(bulan >= 12) / COUNT(*)) AS tahun_1,
       ROUND(100.0 * SUM(bulan >= 24) / COUNT(*)) AS tahun_2,
       ROUND(100.0 * SUM(bulan >= 36) / COUNT(*)) AS tahun_3
FROM masa
WHERE angkatan >= '2019'
GROUP BY angkatan;
```

Kelihatannya angkatan 2024 hancur di tahun ketiga: nol persen. Itu bukan kabar buruk, itu kesalahan baca. Orang yang masuk 2024 belum mungkin bekerja tiga tahun karena sekarang masih 2026.

Angka yang belum waktunya diukur harus dikosongkan. Sebuah kolom baru boleh diisi kalau orang terakhir di angkatan itu sudah punya cukup waktu:

```sql run
WITH masa AS (
  SELECT strftime('%Y', tanggal_masuk) AS angkatan,
         (julianday(COALESCE(tanggal_keluar, '2026-11-30')) - julianday(tanggal_masuk)) / 30.4375 AS bulan
  FROM karyawan
)
SELECT angkatan,
       COUNT(*) AS masuk,
       CASE WHEN date(angkatan || '-12-31', '+1 year')  <= '2026-11-30' THEN ROUND(100.0 * SUM(bulan >= 12) / COUNT(*)) END AS tahun_1,
       CASE WHEN date(angkatan || '-12-31', '+2 years') <= '2026-11-30' THEN ROUND(100.0 * SUM(bulan >= 24) / COUNT(*)) END AS tahun_2,
       CASE WHEN date(angkatan || '-12-31', '+3 years') <= '2026-11-30' THEN ROUND(100.0 * SUM(bulan >= 36) / COUNT(*)) END AS tahun_3
FROM masa
WHERE angkatan >= '2019'
GROUP BY angkatan;
```

Sekarang bentuknya segitiga, dan memang begitulah tabel kohort yang jujur. Cara membacanya ada dua arah.

- **Mendatar**, satu angkatan dari tahun ke tahun. Angkatan 2020: 84 persen melewati tahun pertama, 72 persen melewati tahun kedua.
- **Menurun**, tahun yang sama antar angkatan. Tahun pertama angkatan 2021 bertahan 90 persen, angkatan 2023 hanya 78 persen. Ada sesuatu yang berubah pada orang-orang yang masuk di 2023, dan itu pertanyaan bagus untuk dibawa ke tim rekrutmen.

## Tren dan bulan yang hilang

Hitung karyawan yang keluar per bulan sejak November 2025:

```sql run
SELECT strftime('%Y-%m', tanggal_keluar) AS bulan, COUNT(*) AS keluar
FROM karyawan
WHERE tanggal_keluar >= '2025-11-01' AND tanggal_keluar < '2026-11-01'
GROUP BY bulan;
```

Coba hitung barisnya. Sembilan, padahal rentangnya dua belas bulan. November 2025, Februari, dan Juni 2026 tidak muncul karena tidak ada yang keluar. Database tidak bisa menampilkan sesuatu yang tidak ada barisnya. Kalau hasil ini dijadikan grafik garis, Januari langsung tersambung ke Maret, dan bulan terbaikmu lenyap dari cerita.

Solusinya membuat kalender sendiri, lalu menempelkan data ke kalender itu:

```sql run
WITH RECURSIVE kalender (awal) AS (
  VALUES ('2025-11-01')
  UNION ALL
  SELECT date(awal, '+1 month') FROM kalender WHERE awal < '2026-10-01'
),
keluar AS (
  SELECT strftime('%Y-%m', tanggal_keluar) AS bulan, COUNT(*) AS n
  FROM karyawan
  WHERE tanggal_keluar IS NOT NULL
  GROUP BY bulan
)
SELECT strftime('%Y-%m', k.awal) AS bulan, COALESCE(x.n, 0) AS keluar
FROM kalender AS k
LEFT JOIN keluar AS x ON x.bulan = strftime('%Y-%m', k.awal)
ORDER BY bulan;
```

`WITH RECURSIVE` adalah query yang memanggil dirinya sendiri. Baris pertama jadi titik awal, lalu bagian kedua terus menambah satu bulan sampai syaratnya tidak terpenuhi. Setelah itu `LEFT JOIN` menjaga semua bulan tetap ada, dan `COALESCE` mengisi yang kosong dengan nol. Di sini nol memang jawaban yang benar: tidak ada yang keluar.

## Jumlah karyawan di akhir bulan

Untuk menghitung turnover, kamu butuh jumlah karyawan di waktu tertentu di masa lalu. Seseorang dihitung aktif pada suatu tanggal kalau ia sudah masuk, dan belum keluar.

```sql run
WITH RECURSIVE kalender (akhir) AS (
  VALUES ('2025-12-31')
  UNION ALL
  SELECT date(akhir, 'start of month', '+2 months', '-1 day') FROM kalender WHERE akhir < '2026-10-31'
)
SELECT c.akhir, COUNT(k.id) AS karyawan
FROM kalender AS c
LEFT JOIN karyawan AS k
  ON k.tanggal_masuk <= c.akhir
 AND (k.tanggal_keluar IS NULL OR k.tanggal_keluar > c.akhir)
GROUP BY c.akhir;
```

Syarat gabungnya bukan kesamaan, melainkan rentang. Pola ini berlaku untuk apa pun yang punya tanggal mulai dan tanggal selesai: langganan, kontrak, pinjaman, kamar hotel.

## Turnover rate per tahun

Gabungkan semuanya. Turnover rate adalah jumlah yang keluar dibagi rata-rata jumlah karyawan di awal dan akhir periode.

```sql run
WITH tahun (t) AS (VALUES (2022), (2023), (2024), (2025)),
angka AS (
  SELECT t,
         (SELECT COUNT(*) FROM karyawan WHERE strftime('%Y', tanggal_keluar) = CAST(t AS TEXT)) AS keluar,
         (SELECT COUNT(*) FROM karyawan WHERE tanggal_masuk < t || '-01-01'
            AND (tanggal_keluar IS NULL OR tanggal_keluar >= t || '-01-01')) AS awal,
         (SELECT COUNT(*) FROM karyawan WHERE tanggal_masuk <= t || '-12-31'
            AND (tanggal_keluar IS NULL OR tanggal_keluar > t || '-12-31')) AS akhir
  FROM tahun
)
SELECT t AS tahun, keluar, awal, akhir,
       ROUND(100.0 * keluar / ((awal + akhir) / 2.0), 1) AS turnover_persen
FROM angka;
```

Jumlah orang yang keluar di 2025 lebih banyak daripada 2024, tapi perusahaannya juga lebih besar. Rate-nya yang bisa dibandingkan antar tahun, bukan jumlahnya.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Konversi tahap akhir di atas 100 persen | menghitung yang berhenti, bukan yang sampai | pakai `sampai >= no` |
| Angkatan terbaru terlihat paling buruk | waktunya belum cukup | kosongkan sel yang belum bisa diukur |
| Grafik melompati bulan | bulan kosong tidak punya baris | kalender dengan `WITH RECURSIVE`, lalu `LEFT JOIN` |
| Persentase kelompok kecil naik turun liar | pembaginya sedikit | tampilkan jumlahnya di sebelah persentase |

## Latihan SQL-09

:::soal 9.1 sql
Buat funnel khusus departemen Sales: `nama` tahap dan `masuk`, urut dari tahap pertama.
---
WITH tahap (no, nama) AS (
  VALUES (1, 'Screening CV'), (2, 'Psikotes'), (3, 'Interview HR'), (4, 'Interview User'), (5, 'Offering')
)
SELECT t.nama, COUNT(r.kandidat_id) AS masuk
FROM tahap AS t
LEFT JOIN (SELECT x.kandidat_id, y.no
           FROM rekrutmen AS x JOIN tahap AS y ON y.nama = x.tahap_terakhir
           WHERE x.departemen = 'Sales') AS r ON r.no >= t.no
GROUP BY t.no, t.nama
ORDER BY t.no;
:::

:::soal 9.2 sql
Berapa persen karyawan yang masuk di 2022 dan 2023 melewati bulan keenam? Tampilkan `angkatan`, `masuk`, dan `bulan_6` (bulat). Pakai tanggal acuan `2026-11-30`.
---
WITH masa AS (
  SELECT strftime('%Y', tanggal_masuk) AS angkatan,
         (julianday(COALESCE(tanggal_keluar, '2026-11-30')) - julianday(tanggal_masuk)) / 30.4375 AS bulan
  FROM karyawan
)
SELECT angkatan, COUNT(*) AS masuk, ROUND(100.0 * SUM(bulan >= 6) / COUNT(*)) AS bulan_6
FROM masa
WHERE angkatan IN ('2022', '2023')
GROUP BY angkatan;
:::

:::soal 9.3 sql
Berapa pelamar IT per bulan dari Januari sampai September 2026? Bulan tanpa pelamar harus tetap muncul dengan nilai 0. Kolomnya `bulan` dan `pelamar`.
---
WITH RECURSIVE kalender (awal) AS (
  VALUES ('2026-01-01')
  UNION ALL
  SELECT date(awal, '+1 month') FROM kalender WHERE awal < '2026-09-01'
)
SELECT strftime('%Y-%m', k.awal) AS bulan, COUNT(r.kandidat_id) AS pelamar
FROM kalender AS k
LEFT JOIN rekrutmen AS r
  ON strftime('%Y-%m', r.tgl_melamar) = strftime('%Y-%m', k.awal) AND r.departemen = 'IT'
GROUP BY bulan
ORDER BY bulan;
:::

:::soal 9.4 sql
Hitung jumlah karyawan aktif per departemen pada 30 Juni 2025. Kolomnya `departemen` dan `n`, urut dari yang terbanyak.
---
SELECT departemen, COUNT(*) AS n
FROM karyawan
WHERE tanggal_masuk <= '2025-06-30'
  AND (tanggal_keluar IS NULL OR tanggal_keluar > '2025-06-30')
GROUP BY departemen
ORDER BY n DESC;
:::
===KUIS===
?? Tabel mencatat tahap terakhir tiap pelamar. Berapa yang mengikuti psikotes?
= Semua yang tahap terakhirnya psikotes atau sesudahnya
- Hanya yang tahap terakhirnya psikotes
- Semua yang tahap terakhirnya sebelum psikotes
- Yang diterima dikurangi yang gugur di psikotes
> Orang yang sampai di Offering pasti melewati psikotes juga. Itu sebabnya syaratnya `sampai >= nomor_tahap`.
?? Angkatan 2025 tampak punya retensi tiga tahun sebesar 0 persen. Apa yang salah?
= Waktunya belum cukup, jadi selnya harus kosong
- Semua karyawan 2025 benar-benar sudah keluar
- Pembaginya harus diganti dengan karyawan aktif
- Retensi hanya boleh dihitung per bulan
> Belum ada yang mungkin bekerja tiga tahun. Nol dan "belum bisa diukur" adalah dua hal yang berbeda.
?? Grafik karyawan keluar per bulan melompat dari Januari ke Maret. Penyebabnya?
= Tidak ada yang keluar di Februari, jadi barisnya tidak ada
- Data Februari terhapus dari database
- `GROUP BY` mengurutkan nama bulannya menurut abjad
- Februari hanya punya 28 hari
> Buat kalender lebih dulu, lalu `LEFT JOIN` datanya supaya bulan kosong muncul sebagai nol.
?? Membaca tabel kohort ke arah menurun (satu kolom, beda angkatan) menjawab apa?
= Apakah angkatan baru bertahan lebih baik atau lebih buruk
- Berapa orang yang keluar di satu angkatan sejak bulan pertama
- Berapa lama satu orang bekerja
- Berapa karyawan aktif saat ini
> Kolom yang sama berarti lama bekerja yang sama, jadi yang dibandingkan adalah kualitas angkatannya.
?? Syarat untuk menghitung karyawan aktif pada tanggal T?
= Masuk sebelum atau pada T, dan belum keluar sampai T
- Masuk pada T dan status sekarang Aktif
- Status sekarang Aktif, tanpa melihat tanggal
- Keluar setelah T, tanpa melihat tanggal masuk
> Kolom status menggambarkan hari ini, bukan masa lalu. Untuk tanggal lampau, bandingkan kedua tanggalnya.
?? Referral mengonversi 27,6 persen dari 29 pelamar, Jobstreet 11 persen dari 73. Pernyataan mana yang paling jujur?
= Referral tampak lebih efisien, tapi jumlahnya masih kecil
- Referral terbukti selalu lebih baik, hentikan Jobstreet
- Jobstreet lebih baik karena pelamarnya lebih banyak
- Keduanya sama karena sama-sama menghasilkan 8 orang
> Sampaikan arah temuannya beserta ukurannya. Dua orang saja berbeda, persentasenya bergeser tujuh poin.
?? Apa kerja bagian kedua di dalam `WITH RECURSIVE`, setelah `UNION ALL`?
= Membuat baris baru dari baris terakhir sampai syaratnya gagal
- Menggabungkan dua tabel yang kolomnya sama
- Mengulang seluruh query sebanyak jumlah baris tabel
- Menghapus baris kembar dari hasil pertama
> Bagian pertama adalah titik awal. Bagian kedua terus melanjutkan dari baris yang baru saja dihasilkan.
?? Kenapa turnover memakai rata-rata karyawan awal dan akhir periode sebagai pembagi?
= Karena jumlah karyawan berubah sepanjang periode
- Karena jumlah awal selalu nol di tahun pertama
- Karena pembaginya harus bilangan pecahan
- Karena karyawan yang keluar dihitung dua kali
> Memakai jumlah awal saja atau akhir saja membuat angkanya bias kalau perusahaan sedang tumbuh atau menyusut.
?? Kolom persentase sebaiknya selalu ditemani apa?
= Jumlah orang yang jadi dasarnya
- Tanggal laporan dibuat
- Nama analis yang menghitungnya
- Persentase tahun sebelumnya
> Lima puluh persen dari dua orang dan dari dua ratus orang adalah cerita yang sangat berbeda.
?? Di query funnel, kenapa tabel `tahap` di-`LEFT JOIN` ke pelamar, bukan sebaliknya?
= Supaya tahap yang belum ada pelamarnya tetap muncul
- Supaya pelamar yang gugur tidak ikut terhitung
- Supaya hasilnya otomatis terurut
- Supaya query berjalan lebih cepat
> Tabel di kiri `LEFT JOIN` selalu utuh. Tahap tanpa pelamar akan tampil dengan nilai nol.
