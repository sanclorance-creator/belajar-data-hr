Semua soal memakai database **toko online**. Nilai penjualan selalu `jumlah * harga_satuan * (1 - diskon_persen / 100.0)`, dan hanya pesanan **Selesai** yang dihitung kecuali disebut lain. Kerjakan dengan WITH, langkah demi langkah.

@@ Juara tiap kategori
Untuk tiap kategori, tampilkan **satu** produk dengan nilai penjualan Selesai terbesar sepanjang 2026. Kolomnya `kategori`, `nama`, `penjualan` (dibulatkan). Urutkan dari penjualan terbesar.
```sql toko
WITH jual AS (
  SELECT r.kategori, r.nama, ROUND(SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0))) AS penjualan
  FROM pesanan p JOIN item_pesanan i USING (pesanan_id) JOIN produk r USING (produk_id)
  WHERE p.status = 'Selesai' AND p.waktu >= '2026-01-01'
  GROUP BY r.kategori, r.nama
), urut AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY kategori ORDER BY penjualan DESC) AS ke FROM jual
)
SELECT kategori, nama, penjualan FROM urut WHERE ke = 1 ORDER BY penjualan DESC;
```
! Hitung penjualan per produk dulu. Baru beri nomor urut di dalam tiap kategori.
> Hasil window function tidak bisa langsung disaring di WHERE pada tingkat yang sama, jadi butuh satu langkah lagi. Pola ringkas, urutkan, saring ini akan kamu pakai terus.

@@ Naik turun tiap bulan
Tampilkan penjualan Selesai tiap bulan sepanjang **2026**: `bulan` (2026-01), `penjualan` dibulatkan, dan `ubah_persen` satu desimal terhadap bulan sebelumnya. Untuk Januari, bandingkan dengan **Desember 2025**. Urutkan menurut bulan.
```sql toko
WITH b AS (
  SELECT SUBSTR(p.waktu, 1, 7) AS bulan, SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) AS nilai
  FROM pesanan p JOIN item_pesanan i USING (pesanan_id)
  WHERE p.status = 'Selesai' AND p.waktu >= '2025-12-01'
  GROUP BY 1
), l AS (
  SELECT bulan, nilai, LAG(nilai) OVER (ORDER BY bulan) AS lalu FROM b
)
SELECT bulan, ROUND(nilai) AS penjualan, ROUND(100.0 * (nilai - lalu) / lalu, 1) AS ubah_persen
FROM l WHERE bulan >= '2026-01' ORDER BY bulan;
```
! Kalau Desember disaring terlalu awal, LAG untuk Januari jadi kosong. Saring 2026 di langkah terakhir.
> Penyaringan bekerja sebelum window function. Karena itu Desember harus ikut dihitung dulu dan baru dibuang setelah LAG selesai.

@@ Menuju target November
Toko menargetkan penjualan Selesai **Rp500 juta** di **November 2026**. Tampilkan `tanggal`, `penjualan` hari itu, dan `berjalan`, yaitu total sejak 1 November, semuanya dibulatkan. Tampilkan hanya **hari pertama** total berjalannya mencapai target.
```sql toko
WITH h AS (
  SELECT SUBSTR(p.waktu, 1, 10) AS tanggal, SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) AS nilai
  FROM pesanan p JOIN item_pesanan i USING (pesanan_id)
  WHERE p.status = 'Selesai' AND p.waktu >= '2026-11-01' AND p.waktu < '2026-12-01'
  GROUP BY 1
), j AS (
  SELECT tanggal, nilai, SUM(nilai) OVER (ORDER BY tanggal) AS berjalan FROM h
)
SELECT tanggal, ROUND(nilai) AS penjualan, ROUND(berjalan) AS berjalan
FROM j WHERE berjalan >= 500000000 ORDER BY tanggal LIMIT 1;
```
! SUM dengan OVER (ORDER BY tanggal) menghasilkan total berjalan.
> Tanpa ORDER BY di dalam OVER, SUM menghasilkan total sebulan di semua baris. Satu kata itu yang mengubahnya jadi total berjalan.

@@ Jarak ke pesanan kedua
Untuk pelanggan yang punya minimal dua pesanan (semua status), hitung berapa hari dari pesanan pertama ke pesanan kedua. Tampilkan satu baris: jumlah pelanggan sebagai `pelanggan`, dan rata-rata harinya satu desimal sebagai `rata_hari`. Pakai tanggalnya saja, tanpa jam.
```sql toko
WITH n AS (
  SELECT pelanggan_id, DATE(waktu) AS tgl, ROW_NUMBER() OVER (PARTITION BY pelanggan_id ORDER BY waktu, pesanan_id) AS ke
  FROM pesanan
)
SELECT COUNT(*) AS pelanggan, ROUND(AVG(JULIANDAY(b.tgl) - JULIANDAY(a.tgl)), 1) AS rata_hari
FROM n a JOIN n b ON b.pelanggan_id = a.pelanggan_id AND b.ke = 2
WHERE a.ke = 1;
```
! Beri nomor urut pesanan tiap pelanggan, lalu gabungkan nomor 1 dengan nomor 2.
> Bisa juga dengan LAG, lalu ambil baris yang urutannya 2. Angka ini dipakai untuk menentukan kapan pesan pengingat dikirim: sebelum orangnya lupa, bukan setelahnya.

@@ Apakah promo membuat orang kembali
Bandingkan pelanggan dengan `kode_promo` **BARU50** dan yang tanpa kode. Ambil pelanggan yang pesanan pertamanya antara **1 Januari dan 31 Agustus 2026**. Berapa persen yang memesan lagi **dalam 90 hari** setelah pesanan pertama? Kolomnya `kelompok` (`BARU50` atau `Tanpa kode`), `pelanggan`, `kembali_persen` satu desimal. Urutkan menurut `kelompok`.
```sql toko
WITH n AS (
  SELECT pelanggan_id, DATE(waktu) AS tgl, ROW_NUMBER() OVER (PARTITION BY pelanggan_id ORDER BY waktu, pesanan_id) AS ke
  FROM pesanan
), a AS (
  SELECT x.pelanggan_id, x.tgl AS pertama, y.tgl AS kedua
  FROM n x LEFT JOIN n y ON y.pelanggan_id = x.pelanggan_id AND y.ke = 2
  WHERE x.ke = 1 AND x.tgl BETWEEN '2026-01-01' AND '2026-08-31'
)
SELECT COALESCE(l.kode_promo, 'Tanpa kode') AS kelompok, COUNT(*) AS pelanggan,
       ROUND(100.0 * SUM(a.kedua IS NOT NULL AND JULIANDAY(a.kedua) - JULIANDAY(a.pertama) <= 90) / COUNT(*), 1) AS kembali_persen
FROM a JOIN pelanggan l USING (pelanggan_id)
GROUP BY kelompok ORDER BY kelompok;
```
! Batas 31 Agustus dipilih supaya semua orang punya waktu 90 hari penuh sebelum data berakhir. Yang tidak punya pesanan kedua tetap harus dihitung.
> Pelanggan promo kembali jauh lebih jarang. Diskon besar mendatangkan orang yang mencari diskon. Perhatikan juga LEFT JOIN: dengan JOIN biasa, yang tidak kembali hilang dan persentasenya jadi terlalu indah.

@@ Corong per perangkat
Dari tabel `sesi`, tampilkan untuk tiap `perangkat`: jumlah `kunjungan`, lalu persen dari langkah sebelumnya satu desimal: `ke_produk` (lihat_produk dari kunjungan), `ke_keranjang` (dari lihat_produk), `ke_checkout` (dari keranjang), dan `ke_bayar` (dari checkout). Urutkan menurut perangkat.
```sql toko
SELECT perangkat, COUNT(*) AS kunjungan,
       ROUND(100.0 * SUM(lihat_produk) / COUNT(*), 1) AS ke_produk,
       ROUND(100.0 * SUM(keranjang) / SUM(lihat_produk), 1) AS ke_keranjang,
       ROUND(100.0 * SUM(checkout) / SUM(keranjang), 1) AS ke_checkout,
       ROUND(100.0 * SUM(bayar) / SUM(checkout), 1) AS ke_bayar
FROM sesi
GROUP BY perangkat
ORDER BY perangkat;
```
! Tiap kolom berisi 0 atau 1, jadi SUM-nya adalah jumlah kunjungan yang sampai ke langkah itu.
> Persen terhadap langkah sebelumnya menunjukkan di mana orang gugur. Bandingkan dua perangkat per langkah: selisih terbesarnya ada di langkah membayar, dan di situlah perbaikan paling berguna.

@@ Hari tanpa penjualan
Produk **Panci serbaguna 24 cm** sempat kosong. Tampilkan `tanggal` dan `terjual` (jumlah buah, semua status) untuk **16 sampai 25 Agustus 2026**. Hari tanpa penjualan harus tetap muncul dengan angka 0.
```sql toko
WITH RECURSIVE hari(tanggal) AS (
  SELECT '2026-08-16'
  UNION ALL
  SELECT DATE(tanggal, '+1 day') FROM hari WHERE tanggal < '2026-08-25'
), jual AS (
  SELECT SUBSTR(p.waktu, 1, 10) AS tanggal, SUM(i.jumlah) AS terjual
  FROM pesanan p JOIN item_pesanan i USING (pesanan_id) JOIN produk r USING (produk_id)
  WHERE r.nama = 'Panci serbaguna 24 cm' AND p.waktu >= '2026-08-16' AND p.waktu < '2026-08-26'
  GROUP BY 1
)
SELECT h.tanggal, COALESCE(j.terjual, 0) AS terjual
FROM hari h LEFT JOIN jual j USING (tanggal)
ORDER BY h.tanggal;
```
! Tabel penjualan tidak tahu ada hari yang kosong. Buat dulu daftar tanggalnya dengan WITH RECURSIVE.
> Sejak 20 Agustus angkanya nol terus. Tanpa daftar tanggal, hasil query hanya empat baris dan kosongnya barang tidak kelihatan. Data yang tidak ada sering lebih penting daripada data yang ada.

@@ Rata-rata tiga bulan
Haluskan penjualan bulanan supaya arahnya kelihatan. Untuk **Juni sampai November 2026**, tampilkan `bulan`, `penjualan` Selesai dibulatkan, dan `rata3`, yaitu rata-rata bulan itu dan dua bulan sebelumnya, dibulatkan. Urutkan menurut bulan.
```sql toko
WITH b AS (
  SELECT SUBSTR(p.waktu, 1, 7) AS bulan, SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) AS nilai
  FROM pesanan p JOIN item_pesanan i USING (pesanan_id)
  WHERE p.status = 'Selesai' AND p.waktu >= '2026-04-01'
  GROUP BY 1
), r AS (
  SELECT bulan, nilai, AVG(nilai) OVER (ORDER BY bulan ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS rata FROM b
)
SELECT bulan, ROUND(nilai) AS penjualan, ROUND(rata) AS rata3
FROM r WHERE bulan >= '2026-06' ORDER BY bulan;
```
! Bingkainya ROWS BETWEEN 2 PRECEDING AND CURRENT ROW. Ambil data mulai April supaya Juni punya dua bulan sebelumnya.
> Rata-rata bergerak meredam lonjakan tanggal kembar. Kekurangannya, ia terlambat: penurunan yang mulai di bulan ini baru terlihat jelas satu atau dua bulan kemudian.
