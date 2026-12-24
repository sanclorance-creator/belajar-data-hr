Level Senior, setara soal tes kerja. Tujuh soal memakai database **toko online**, satu memakai database **kantor**. Tidak ada petunjuk rumus di soalnya. Kalau query-mu terasa panjang, itu wajar.

@@ Sedikit produk, sebagian besar uang
Berapa produk yang bersama-sama menyumbang **80%** penjualan Selesai sepanjang 2026? Urutkan produk dari penjualan terbesar, lalu hitung sampai totalnya **pertama kali mencapai atau melewati** 80%. Tampilkan satu baris: `produk_inti`, `semua_produk`.
```sql toko
WITH j AS (
  SELECT i.produk_id, SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) AS nilai
  FROM pesanan p JOIN item_pesanan i USING (pesanan_id)
  WHERE p.status = 'Selesai' AND p.waktu >= '2026-01-01'
  GROUP BY i.produk_id
), k AS (
  SELECT nilai, SUM(nilai) OVER (ORDER BY nilai DESC) - nilai AS sebelum, SUM(nilai) OVER () AS semua FROM j
)
SELECT SUM(sebelum < 0.8 * semua) AS produk_inti, COUNT(*) AS semua_produk FROM k;
```
! Produk yang melewati garis 80% ikut dihitung. Cara paling aman: hitung total sebelum produk itu, lalu lihat apakah masih di bawah 80%.
> Menyaring `berjalan <= 0.8` akan kurang satu, karena produk yang melewati garisnya ikut terbuang. Kesalahan satu baris seperti ini sering dipakai pewawancara untuk melihat siapa yang memeriksa ulang.

@@ Sering dibeli bersama
Tampilkan **lima** pasangan produk yang paling sering ada di pesanan yang sama (semua status). Kolomnya `produk_a`, `produk_b` (A dengan `produk_id` lebih kecil), dan `pesanan`. Urutkan dari yang terbanyak.
```sql toko
SELECT ra.nama AS produk_a, rb.nama AS produk_b, x.pesanan
FROM (
  SELECT a.produk_id AS pa, b.produk_id AS pb, COUNT(*) AS pesanan
  FROM item_pesanan a JOIN item_pesanan b ON b.pesanan_id = a.pesanan_id AND b.produk_id > a.produk_id
  GROUP BY a.produk_id, b.produk_id
  ORDER BY pesanan DESC LIMIT 5
) x JOIN produk ra ON ra.produk_id = x.pa JOIN produk rb ON rb.produk_id = x.pb
ORDER BY x.pesanan DESC;
```
! Gabungkan item_pesanan dengan dirinya sendiri. Syarat produk B lebih besar dari A mencegah pasangan yang sama muncul dua kali.
> Empat pasangan di bawahnya terdiri dari barang laris, jadi wajar sering bertemu. Yang istimewa urutan pertama: kompor dan regulator bukan barang terlaris, tapi paling sering dibeli bersama. Ukuran seberapa jauh sebuah pasangan melebihi dugaan disebut lift.

@@ Kosong paling lama
Cari rentang hari **berturut-turut tanpa penjualan** (semua status) terpanjang untuk **Wajan anti lengket 26 cm** sepanjang 1 Juni sampai 30 November 2026. Tampilkan `mulai`, `sampai`, `hari`.
```sql toko
WITH RECURSIVE hari(t) AS (
  SELECT '2026-06-01' UNION ALL SELECT DATE(t, '+1 day') FROM hari WHERE t < '2026-11-30'
), laku AS (
  SELECT DISTINCT SUBSTR(p.waktu, 1, 10) AS t
  FROM pesanan p JOIN item_pesanan i USING (pesanan_id) JOIN produk r USING (produk_id)
  WHERE r.nama = 'Wajan anti lengket 26 cm'
), kosong AS (
  SELECT t, JULIANDAY(t) - ROW_NUMBER() OVER (ORDER BY t) AS pulau FROM hari WHERE t NOT IN (SELECT t FROM laku)
)
SELECT MIN(t) AS mulai, MAX(t) AS sampai, COUNT(*) AS hari
FROM kosong GROUP BY pulau ORDER BY hari DESC, mulai LIMIT 1;
```
! Ini soal berturut-turut: tanggal dikurangi nomor urutnya selalu sama selama harinya bersambung.
> Rentangnya 20 Agustus sampai 31 Oktober. Wajan adalah salah satu produk terlaris, jadi kosong selama itu langsung terasa di penjualan. Query seperti ini pantas dijadikan peringatan otomatis.

@@ Nilai tengah per kanal
Hitung **median** nilai pesanan Selesai sepanjang 2026 untuk tiap `kanal`. Nilai pesanan adalah jumlah nilai semua itemnya, tanpa ongkir. Kolomnya `kanal`, `pesanan`, `median` dibulatkan. Urutkan dari median terbesar.
```sql toko
WITH n AS (
  SELECT p.kanal, p.pesanan_id, SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) AS nilai
  FROM pesanan p JOIN item_pesanan i USING (pesanan_id)
  WHERE p.status = 'Selesai' AND p.waktu >= '2026-01-01'
  GROUP BY p.pesanan_id
), u AS (
  SELECT kanal, nilai, ROW_NUMBER() OVER (PARTITION BY kanal ORDER BY nilai) AS ke, COUNT(*) OVER (PARTITION BY kanal) AS n FROM n
)
SELECT kanal, MAX(n) AS pesanan, ROUND(AVG(nilai)) AS median
FROM u WHERE ke IN ((n + 1) / 2, (n + 2) / 2)
GROUP BY kanal ORDER BY median DESC;
```
! Kalau jumlah barisnya genap, median adalah rata-rata dua baris di tengah. Pembagian bilangan bulat bisa mengambil keduanya sekaligus.
> `(n + 1) / 2` dan `(n + 2) / 2` menunjuk baris yang sama kalau n ganjil, dan dua baris tengah kalau n genap. Ketiga kanal ternyata hampir sama, jadi kanal bukan penjelasan kalau nilai pesanan turun.

@@ Pelanggan yang perlu dipanggil lagi
Per **1 Desember 2026**, siapa yang dulu setia tapi sekarang diam? Ambil pelanggan dengan **minimal 5 pesanan Selesai** yang pesanan Selesai terakhirnya **lebih dari 120 hari** yang lalu. Tampilkan per `wilayah`: jumlah `pelanggan`, dan rata-rata total belanjanya dibulatkan sebagai `rata_belanja`. Urutkan dari pelanggan terbanyak.
```sql toko
WITH p2 AS (
  SELECT p.pelanggan_id, COUNT(DISTINCT p.pesanan_id) AS kali, MAX(DATE(p.waktu)) AS terakhir, SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) AS belanja
  FROM pesanan p JOIN item_pesanan i USING (pesanan_id)
  WHERE p.status = 'Selesai'
  GROUP BY p.pelanggan_id
)
SELECT k.wilayah, COUNT(*) AS pelanggan, ROUND(AVG(p2.belanja)) AS rata_belanja
FROM p2 JOIN pelanggan l USING (pelanggan_id) JOIN kota k ON k.kota = l.kota
WHERE p2.kali >= 5 AND JULIANDAY('2026-12-01') - JULIANDAY(p2.terakhir) > 120
GROUP BY k.wilayah ORDER BY pelanggan DESC;
```
! Setelah digabung dengan item, satu pesanan jadi beberapa baris. COUNT(*) akan menghitung item, bukan pesanan.
> COUNT(DISTINCT pesanan_id) yang membuatnya benar. Daftar seperti ini biasanya diserahkan ke tim pemasaran lengkap dengan perkiraan nilainya, supaya mereka tahu berapa biaya wajar untuk memanggil kembali.

@@ Barang yang dikembalikan
Bandingkan **Blender 1,2 liter** sebelum dan sejak **10 Juni 2026**. Tampilkan `masa` (`Sebelum` dan `Sejak 10 Juni`), jumlah `pesanan` yang memuat blender dan **tidak dibatalkan**, dan `kembali_persen` satu desimal. Urutkan dengan Sebelum lebih dulu.
```sql toko
SELECT CASE WHEN p.waktu < '2026-06-10' THEN 'Sebelum' ELSE 'Sejak 10 Juni' END AS masa,
       COUNT(*) AS pesanan, ROUND(100.0 * SUM(p.status = 'Dikembalikan') / COUNT(*), 1) AS kembali_persen
FROM pesanan p JOIN item_pesanan i USING (pesanan_id) JOIN produk r USING (produk_id)
WHERE r.nama = 'Blender 1,2 liter' AND p.status <> 'Dibatalkan'
GROUP BY masa ORDER BY masa;
```
! Pesanan yang batal tidak pernah sampai ke pembeli, jadi tidak mungkin dikembalikan. Keluarkan dari pembagi.
> Lonjakannya terlalu besar untuk disebut kebetulan. Langkah berikutnya bukan query lagi: tanyakan ke bagian gudang apakah ada kiriman pabrik yang baru sekitar tanggal itu.

@@ Klik yang mencurigakan
Dari `iklan_harian`, cari hari dengan jumlah klik **lebih dari 3 kali** rata-rata klik kampanye itu selama **14 catatan sebelumnya**. Tampilkan `kampanye`, jumlah `hari`, tanggal `pertama`, dan tanggal `terakhir`. Abaikan catatan yang belum punya 14 catatan sebelumnya.
```sql toko
WITH r AS (
  SELECT tanggal, kampanye, klik,
         AVG(klik) OVER w AS rata, COUNT(*) OVER w AS ada
  FROM iklan_harian
  WINDOW w AS (PARTITION BY kampanye ORDER BY tanggal ROWS BETWEEN 14 PRECEDING AND 1 PRECEDING)
)
SELECT kampanye, COUNT(*) AS hari, MIN(tanggal) AS pertama, MAX(tanggal) AS terakhir
FROM r WHERE ada = 14 AND klik > 3 * rata
GROUP BY kampanye ORDER BY kampanye;
```
! Bingkainya harus berhenti di satu baris sebelum hari ini. Kalau hari ini ikut dirata-rata, lonjakannya menutupi dirinya sendiri.
> Hanya hari-hari pertama yang tertangkap. Setelah beberapa hari, rata-ratanya sudah ikut naik karena lonjakan itu sendiri. Di pekerjaan nyata, pembandingnya sebaiknya diambil dari masa sebelum kejadian, bukan yang terus bergeser.

@@ Memeriksa data sebelum dipakai
Database **kantor**. Buat laporan pemeriksaan tabel `karyawan`: kolom `pemeriksaan` dan `pelanggaran`, tepat empat baris dengan urutan ini:
`Keluar tanpa tanggal`, `Aktif tapi punya tanggal keluar`, `Tanggal keluar sebelum masuk`, `Usia masuk di bawah 18`.
```sql
SELECT 'Keluar tanpa tanggal' AS pemeriksaan, SUM(status = 'Keluar' AND tanggal_keluar IS NULL) AS pelanggaran FROM karyawan
UNION ALL
SELECT 'Aktif tapi punya tanggal keluar', SUM(status = 'Aktif' AND tanggal_keluar IS NOT NULL) FROM karyawan
UNION ALL
SELECT 'Tanggal keluar sebelum masuk', SUM(COALESCE(tanggal_keluar < tanggal_masuk, 0)) FROM karyawan
UNION ALL
SELECT 'Usia masuk di bawah 18', SUM(DATE(tanggal_lahir, '+18 years') > tanggal_masuk) FROM karyawan;
```
! Tiap pemeriksaan satu SELECT, ditumpuk dengan UNION ALL. Pastikan hasilnya 0, bukan NULL, kalau tidak ada pelanggaran.
> Data yang bersih menghasilkan nol di semua baris, dan itu tetap layak dilaporkan. Jalankan query seperti ini tiap kali data diperbarui, supaya kesalahan ketahuan sebelum masuk ke rapat.
