Tulis query-nya langsung di halaman ini, lalu tekan **Jalankan dan cek**. Soal 1 sampai 6 memakai database kantor yang sudah kamu kenal. Soal 7 dan 8 memakai database baru, toko online, dengan tabel `produk`, `pelanggan`, dan `pesanan`. Tulis `SELECT * FROM nama_tabel LIMIT 5` dulu kalau belum hafal kolomnya.

@@ Gaji besar di dua kota
Tampilkan `nama`, `kota`, dan `gaji_pokok` karyawan **aktif** di **Bandung atau Surabaya** yang gajinya **di atas 12 juta**. Urutkan dari gaji terbesar, lalu nama menurut abjad.
```sql
SELECT nama, kota, gaji_pokok
FROM karyawan
WHERE status = 'Aktif' AND kota IN ('Bandung', 'Surabaya') AND gaji_pokok > 12000000
ORDER BY gaji_pokok DESC, nama;
```
! Kalau memakai OR untuk dua kota, bungkus dengan kurung. Tanpa kurung, syarat Aktif hanya berlaku untuk salah satunya.
> `IN ('Bandung', 'Surabaya')` lebih pendek dan tidak bisa salah kurung. Mengurutkan dengan kolom kedua membuat hasilnya selalu sama saat ada gaji yang kembar.

@@ Yang datanya belum lengkap
Ada karyawan aktif yang `jam_pelatihan_2026`-nya nol. Hitung per departemen: nama departemen, jumlah karyawan aktif, dan jumlah yang jam pelatihannya nol. Beri nama kolomnya `departemen`, `aktif`, `belum_dilatih`. Urutkan dari `belum_dilatih` terbanyak, lalu nama departemen.
```sql
SELECT departemen, COUNT(*) AS aktif, SUM(CASE WHEN jam_pelatihan_2026 = 0 THEN 1 ELSE 0 END) AS belum_dilatih
FROM karyawan
WHERE status = 'Aktif'
GROUP BY departemen
ORDER BY belum_dilatih DESC, departemen;
```
! Kalau syarat nol ditaruh di WHERE, jumlah karyawan aktifnya ikut berkurang. Hitung dengan CASE WHEN di dalam SUM.
> CASE WHEN di dalam SUM menghitung sebagian baris tanpa membuang baris lain. Pola ini dipakai hampir tiap hari untuk membuat laporan "sekian dari sekian".

@@ Departemen besar saja
Untuk karyawan aktif, tampilkan `departemen`, jumlah orang sebagai `jumlah`, dan rata-rata gaji dibulatkan tanpa desimal sebagai `rata_gaji`. Hanya departemen dengan **minimal 25 orang**. Urutkan dari rata-rata gaji tertinggi.
```sql
SELECT departemen, COUNT(*) AS jumlah, ROUND(AVG(gaji_pokok)) AS rata_gaji
FROM karyawan
WHERE status = 'Aktif'
GROUP BY departemen
HAVING COUNT(*) >= 25
ORDER BY rata_gaji DESC;
```
! WHERE menyaring orang sebelum dikelompokkan, HAVING menyaring kelompoknya.
> Urutannya: WHERE membuang yang sudah keluar, GROUP BY mengelompokkan, HAVING membuang departemen kecil. Syarat jumlah tidak bisa ditaruh di WHERE karena jumlahnya belum ada saat WHERE bekerja.

@@ Corong rekrutmen per sumber
Dari tabel `rekrutmen`, tampilkan `sumber`, jumlah `pelamar`, jumlah yang `status_akhir`-nya Diterima sebagai `diterima`, dan persentasenya satu desimal sebagai `persen`. Urutkan dari persen tertinggi.
```sql
SELECT sumber, COUNT(*) AS pelamar, SUM(status_akhir = 'Diterima') AS diterima,
       ROUND(100.0 * SUM(status_akhir = 'Diterima') / COUNT(*), 1) AS persen
FROM rekrutmen
GROUP BY sumber
ORDER BY persen DESC;
```
! Kalikan dengan 100.0, bukan 100. Bilangan bulat dibagi bilangan bulat membuang desimalnya.
> Di SQLite, `status_akhir = 'Diterima'` bernilai 1 atau 0, jadi bisa langsung dijumlahkan. Di database lain tulis dengan CASE WHEN, dan hasilnya sama.

@@ Merapikan nama departemen
Di tabel `data_kotor`, nama departemen ditulis macam-macam. Buang spasi di ujung dan ubah ke huruf kecil, lalu hitung jumlah **id yang berbeda** untuk tiap tulisan. Kolomnya `departemen` dan `orang`. Urutkan dari yang terbanyak, lalu menurut abjad.
```sql
SELECT LOWER(TRIM(departemen)) AS departemen, COUNT(DISTINCT id) AS orang
FROM data_kotor
GROUP BY LOWER(TRIM(departemen))
ORDER BY orang DESC, departemen;
```
! TRIM membuang spasi di ujung, LOWER menyamakan huruf. Untuk menghitung orang, jangan menghitung baris, karena ada yang tercatat dua kali.
> Hasilnya masih memisahkan "mkt" dan "marketing", juga "hr" dan "human resources". Fungsi teks tidak bisa menebak singkatan. Untuk itu butuh tabel pemetaan atau CASE WHEN.

@@ Lima yang termuda
Tampilkan `nama`, `departemen`, dan usia dalam tahun penuh per **1 Desember 2026** sebagai `usia` untuk lima karyawan aktif termuda. Urutkan dari tanggal lahir terbaru.
```sql
SELECT nama, departemen,
       2026 - STRFTIME('%Y', tanggal_lahir) - (STRFTIME('%m-%d', tanggal_lahir) > '12-01') AS usia
FROM karyawan
WHERE status = 'Aktif'
ORDER BY tanggal_lahir DESC
LIMIT 5;
```
! Selisih tahun harus dikurangi satu kalau ulang tahunnya belum lewat. Bandingkan bulan-tanggalnya dengan '12-01'.
> Tahun lahir saja tidak cukup: orang yang lahir 20 Desember belum berulang tahun. Ekspresi perbandingan di dalam kurung bernilai 1 atau 0, jadi bisa langsung dikurangkan.

@@ Margin produk
Sekarang database **toko online**. Dari tabel `produk`, tampilkan `nama`, `kategori`, dan margin persen satu desimal sebagai `margin`, yaitu (harga_jual - harga_modal) dibagi harga_jual. Ambil **enam** dengan margin tertinggi, lalu urutkan nama kalau marginnya sama.
```sql toko
SELECT nama, kategori, ROUND(100.0 * (harga_jual - harga_modal) / harga_jual, 1) AS margin
FROM produk
ORDER BY margin DESC, nama
LIMIT 6;
```
! Pembaginya harga jual, bukan harga modal. Kalau dibagi harga modal, itu markup.
> Margin dan markup sering tertukar. Modal 50 dijual 100: marginnya 50%, markup-nya 100%. Barang murah sering punya margin persen tertinggi, tapi untungnya per buah kecil.

@@ Pesanan yang batal
Dari tabel `pesanan`, tampilkan `metode_bayar`, jumlah `pesanan`, dan persen yang berstatus Dibatalkan satu desimal sebagai `persen_batal`, hanya untuk pesanan sepanjang **2026**. Urutkan dari persen tertinggi.
```sql toko
SELECT metode_bayar, COUNT(*) AS pesanan, ROUND(100.0 * SUM(status = 'Dibatalkan') / COUNT(*), 1) AS persen_batal
FROM pesanan
WHERE waktu >= '2026-01-01'
GROUP BY metode_bayar
ORDER BY persen_batal DESC;
```
! Kolom waktu berisi tanggal dan jam dalam bentuk teks, misalnya 2026-03-05 14:20. Teks seperti ini bisa dibandingkan langsung.
> Karena ditulis tahun-bulan-tanggal, urutan teksnya sama dengan urutan waktu. COD paling sering batal: pembelinya belum mengeluarkan uang, jadi tidak rugi apa-apa kalau berubah pikiran.
