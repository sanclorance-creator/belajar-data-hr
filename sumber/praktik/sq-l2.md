Lima soal di level ini memakai database **toko online**, tiga lainnya database kantor. Hubungannya: `pelanggan` punya banyak `pesanan`, tiap pesanan punya banyak `item_pesanan`, dan tiap item merujuk ke `produk`. Nilai satu item adalah `jumlah * harga_satuan * (1 - diskon_persen / 100.0)`.

@@ Penjualan per kategori
Hitung nilai penjualan pesanan berstatus **Selesai** sepanjang **2026** untuk tiap kategori. Kolomnya `kategori` dan `penjualan` (dibulatkan tanpa desimal). Urutkan dari yang terbesar.
```sql toko
SELECT r.kategori, ROUND(SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0))) AS penjualan
FROM pesanan p
JOIN item_pesanan i ON i.pesanan_id = p.pesanan_id
JOIN produk r ON r.produk_id = i.produk_id
WHERE p.status = 'Selesai' AND p.waktu >= '2026-01-01'
GROUP BY r.kategori
ORDER BY penjualan DESC;
```
! Tiga tabel: pesanan untuk status dan tanggal, item_pesanan untuk angkanya, produk untuk kategorinya.
> Pakai 100.0, bukan 100. Kalau 100, `diskon_persen / 100` jadi pembagian bilangan bulat yang hasilnya selalu 0, sehingga semua diskon hilang tanpa peringatan.

@@ Daftar, tapi tidak pernah belanja
Berapa pelanggan yang sudah mendaftar tapi **tidak punya satu pun pesanan**? Tampilkan per `sumber_daftar`: jumlah semua `pelanggan`, dan jumlah yang tanpa pesanan sebagai `tanpa_pesanan`. Urutkan dari `tanpa_pesanan` terbanyak.
```sql toko
SELECT l.sumber_daftar, COUNT(*) AS pelanggan, SUM(NOT EXISTS (SELECT 1 FROM pesanan p WHERE p.pelanggan_id = l.pelanggan_id)) AS tanpa_pesanan
FROM pelanggan l
GROUP BY l.sumber_daftar
ORDER BY tanpa_pesanan DESC;
```
! LEFT JOIN ke pesanan akan melipatgandakan pelanggan yang pesanannya banyak. Hitung dengan COUNT(DISTINCT ...), atau pakai NOT EXISTS.
> NOT EXISTS memeriksa tiap pelanggan sekali, jadi jumlah pelanggannya tidak berubah. Versi LEFT JOIN juga bisa: `COUNT(DISTINCT l.pelanggan_id)` untuk semua, dan `SUM(p.pesanan_id IS NULL)` untuk yang kosong.

@@ Kursi yang belum terisi
Kembali ke database **kantor**. Bandingkan `target_headcount` di tabel `departemen` dengan jumlah karyawan aktif. Kolomnya `departemen`, `target_headcount`, `aktif`, `kurang`. Departemen tanpa karyawan harus **tetap muncul** dengan angka 0. Urutkan dari `kurang` terbanyak, lalu nama departemen.
```sql
SELECT d.departemen, d.target_headcount, COUNT(k.id) AS aktif, d.target_headcount - COUNT(k.id) AS kurang
FROM departemen d
LEFT JOIN karyawan k ON k.departemen = d.departemen AND k.status = 'Aktif'
GROUP BY d.departemen, d.target_headcount
ORDER BY kurang DESC, d.departemen;
```
! Kalau syarat status ditulis di WHERE, departemen kosong akan hilang. Taruh di ON.
> Dua jebakan sekaligus. Syarat tabel kanan harus di ON supaya LEFT JOIN tidak berubah jadi JOIN biasa. Dan yang dihitung `COUNT(k.id)`, bukan `COUNT(*)`, karena baris kosong tetap dihitung satu oleh COUNT(*).

@@ Kompor dan regulator
Berapa **pelanggan** yang pernah membeli Kompor gas 2 tungku, dan berapa di antaranya yang **juga** pernah membeli Regulator gas, boleh di pesanan berbeda? Tampilkan satu baris dengan kolom `beli_kompor` dan `juga_regulator`. Semua status pesanan dihitung.
```sql toko
WITH beli AS (
  SELECT DISTINCT p.pelanggan_id, r.nama
  FROM pesanan p
  JOIN item_pesanan i ON i.pesanan_id = p.pesanan_id
  JOIN produk r ON r.produk_id = i.produk_id
  WHERE r.nama IN ('Kompor gas 2 tungku', 'Regulator gas')
)
SELECT COUNT(*) AS beli_kompor,
       SUM(pelanggan_id IN (SELECT pelanggan_id FROM beli WHERE nama = 'Regulator gas')) AS juga_regulator
FROM beli
WHERE nama = 'Kompor gas 2 tungku';
```
! Buat dulu daftar pelanggan unik yang membeli kompor. Lalu periksa satu per satu apakah namanya ada di daftar pembeli regulator.
> Kuncinya DISTINCT: orang yang membeli kompor dua kali tetap satu pelanggan. Temuan seperti ini langsung bisa dipakai, misalnya menawarkan regulator di halaman kompor.

@@ Kota yang sering batal
Mulai **1 September 2026**, kota mana yang persentase pembatalannya paling tinggi? Tampilkan `kota`, `wilayah`, jumlah `pesanan`, dan `persen_batal` satu desimal, hanya untuk kota dengan **minimal 100 pesanan** di rentang itu. Urutkan dari persen tertinggi, lalu nama kota.
```sql toko
SELECT l.kota, k.wilayah, COUNT(*) AS pesanan, ROUND(100.0 * SUM(p.status = 'Dibatalkan') / COUNT(*), 1) AS persen_batal
FROM pesanan p
JOIN pelanggan l ON l.pelanggan_id = p.pelanggan_id
JOIN kota k ON k.kota = l.kota
WHERE p.waktu >= '2026-09-01'
GROUP BY l.kota, k.wilayah
HAVING COUNT(*) >= 100
ORDER BY persen_batal DESC, l.kota;
```
! Kota ada di tabel pelanggan, wilayahnya di tabel kota. Batas 100 pesanan disaring setelah dikelompokkan.
> Semua kota di urutan atas berada di luar Jawa. Batas minimal pesanan penting: kota dengan sepuluh pesanan dan tiga batal akan tampak paling buruk padahal datanya terlalu sedikit.

@@ Bergaji di atas rata-rata departemennya
Database **kantor**. Untuk tiap departemen, hitung karyawan aktif yang gajinya di atas rata-rata gaji karyawan aktif **di departemennya sendiri**. Kolomnya `departemen` dan `di_atas_rata`. Urutkan menurut abjad departemen.
```sql
SELECT k.departemen, COUNT(*) AS di_atas_rata
FROM karyawan k
JOIN (SELECT departemen, AVG(gaji_pokok) AS rata FROM karyawan WHERE status = 'Aktif' GROUP BY departemen) r
  ON r.departemen = k.departemen
WHERE k.status = 'Aktif' AND k.gaji_pokok > r.rata
GROUP BY k.departemen
ORDER BY k.departemen;
```
! Hitung rata-rata tiap departemen di subquery, lalu gabungkan kembali ke tabel karyawan.
> Subquery-nya berisi satu baris per departemen, jadi penggabungannya tidak melipatgandakan karyawan. Syarat Aktif harus ada di dua tempat: saat menghitung rata-rata dan saat menghitung orangnya.

@@ Keluar masuk tiap bulan
Database **kantor**. Buat daftar keluar masuk karyawan selama **2026**: kolom `bulan` (format 2026-01), `masuk`, dan `keluar`. Urutkan menurut bulan.
```sql
SELECT bulan, SUM(masuk) AS masuk, SUM(keluar) AS keluar
FROM (
  SELECT STRFTIME('%Y-%m', tanggal_masuk) AS bulan, 1 AS masuk, 0 AS keluar FROM karyawan WHERE tanggal_masuk >= '2026-01-01'
  UNION ALL
  SELECT STRFTIME('%Y-%m', tanggal_keluar), 0, 1 FROM karyawan WHERE tanggal_keluar >= '2026-01-01'
)
GROUP BY bulan
ORDER BY bulan;
```
! Dua peristiwa ada di dua kolom tanggal yang berbeda. Ubah masing-masing jadi baris, tumpuk dengan UNION ALL, baru diringkas.
> UNION ALL, bukan UNION. UNION membuang baris kembar, sehingga tiga orang yang masuk di bulan yang sama akan terhitung satu.

@@ Tabel promo yang menolak data salah
Di database **toko online**, buat tabel `promo` dengan kolom `kode` (teks, kunci utama), `persen` (bilangan bulat, wajib antara 1 dan 50), dan `berakhir` (teks, wajib diisi). Masukkan dua baris: `HEMAT10`, 10, `2026-12-31` dan `AKHIRTAHUN`, 25, `2026-12-31`. Lalu tampilkan `kode` dan `persen`, urut dari persen terbesar.
```sql toko
CREATE TABLE promo (
  kode TEXT PRIMARY KEY,
  persen INTEGER NOT NULL CHECK (persen BETWEEN 1 AND 50),
  berakhir TEXT NOT NULL
);
INSERT INTO promo (kode, persen, berakhir) VALUES ('HEMAT10', 10, '2026-12-31'), ('AKHIRTAHUN', 25, '2026-12-31');
SELECT kode, persen FROM promo ORDER BY persen DESC;
```
! Tiga perintah berurutan, masing-masing diakhiri titik koma. Aturan 1 sampai 50 ditulis dengan CHECK.
> Coba tambahkan baris dengan persen 90 dan lihat databasenya menolak. Aturan yang dijaga database berlaku untuk semua aplikasi dan semua orang, termasuk yang lupa membaca dokumentasi.
