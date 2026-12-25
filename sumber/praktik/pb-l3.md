Lanjutkan model dari level Junior. Semua angka memakai pesanan **Selesai** kecuali disebut lain. Hari terakhir di data 30 November 2026.

@@ Tebak dulu
Sebuah Matrix memakai Rows `produk[kategori]`. Di baris **Dapur**, apa yang dihitung measure ini?

`CALCULATE([Penjualan], produk[kategori] = "Pakaian")`
? Hasilnya | pilih | Penjualan Pakaian, di semua baris | Penjualan Dapur;Kosong, karena Dapur bukan Pakaian;Penjualan Dapur ditambah Pakaian
? Supaya hanya muncul di baris Pakaian, bungkus syaratnya dengan | pilih | KEEPFILTERS | ALL;REMOVEFILTERS;SUMX
? Penjualan Pakaian sepanjang 2026 | angka:1 | rentang(OK_,'2026-01-01','2026-11-30').query("kategori=='Pakaian'").nilai.sum()/1e6 | juta rupiah
! CALCULATE mengganti saringan yang sudah ada pada kolom yang sama.
> Angkanya Rp{{2}} juta di setiap baris. Banyak dashboard salah karena penulisnya mengira CALCULATE menambah saringan, padahal menggantinya.

@@ Persen dari total
Buat `Porsi Kategori` untuk 2026: penjualan kategori dibagi seluruh penjualan.
? Porsi Dapur | angka:1 | 100*rentang(OK_,'2026-01-01','2026-11-30').query("kategori=='Dapur'").nilai.sum()/jual('2026-01-01','2026-11-30') | %
? Porsi Alat tulis | angka:1 | 100*rentang(OK_,'2026-01-01','2026-11-30').query("kategori=='Alat tulis'").nilai.sum()/jual('2026-01-01','2026-11-30') | %
? Penyebut yang tetap mengikuti slicer tahun | pilih | CALCULATE([Penjualan], REMOVEFILTERS(produk)) | CALCULATE([Penjualan], ALL(Kalender));SUM(item_pesanan[jumlah]);[Penjualan]
! Buang saringan produk saja. Saringan tahun harus tetap ada.
> {{0}}% dan {{1}}%. REMOVEFILTERS tanpa isi akan membuang saringan tahun juga, dan porsinya jadi terlalu kecil.

@@ Pelanggan yang kembali
Tulis measure banyaknya pelanggan dengan minimal **tiga** pesanan Selesai (tanpa saringan tahun), dan persen penjualan dari mereka.
? Pelanggan | angka:0 | (RFM.F>=3).sum() | orang
? Persen penjualan | angka:1 | 100*RFM[RFM.F>=3].M.sum()/RFM.M.sum() | %
? Fungsi untuk menghitung pesanan tiap pelanggan di dalam measure | pilih | FILTER atas VALUES(pelanggan[pelanggan_id]) | SUM;TOTALYTD;FORMAT
! `COUNTROWS(FILTER(VALUES(pelanggan[pelanggan_id]), [Jumlah Pesanan] >= 3))`.
> {{0}} orang menyumbang {{1}}% penjualan.

@@ Tahun lalu yang adil
? Pertumbuhan Oktober 2026 dibanding Oktober 2025 | angka:1 | 100*(bln('2026-10')/bln('2025-10')-1) | %
? Pertumbuhan Januari sampai November 2026 dibanding periode yang sama | angka:1 | 100*(jual('2026-01-01','2026-11-30')/jual('2025-01-01','2025-11-30')-1) | %
? Kalau 2026 dibandingkan dengan seluruh 2025, pertumbuhannya terlihat | angka:1 | 100*(jual('2026-01-01','2026-11-30')/jual('2025-01-01','2025-12-31')-1) | %
! SAMEPERIODLASTYEAR, dengan periode yang ada datanya saja.
> {{0}}% untuk Oktober, dan {{1}}% untuk sebelas bulan. Tanpa penyesuaian hasilnya {{2}}%, karena sebelas bulan dilawan dua belas.

@@ Rata-rata bergerak
Tulis rata-rata penjualan **tiga bulan terakhir**, lalu lihat posisi Oktober dan November 2026.
? Oktober 2026 | angka:1 | (bln('2026-08')+bln('2026-09')+bln('2026-10'))/3e6 | juta rupiah
? November 2026 | angka:1 | (bln('2026-09')+bln('2026-10')+bln('2026-11'))/3e6 | juta rupiah
? Gunanya | pilih | Melihat arah tanpa terganggu satu bulan yang aneh | Mengetahui penjualan hari ini;Menggantikan target;Mempercepat laporan
! DATESINPERIOD(Kalender[Tanggal], MAX(Kalender[Tanggal]), -3, MONTH), lalu dibagi 3.
> Rp{{0}} juta dan Rp{{1}} juta. Garis yang halus menunjukkan arah, garis aslinya menunjukkan kejadian.

@@ Akumulasi
? Penjualan sejak 1 Januari sampai 30 September 2026 | angka:1 | jual('2026-01-01','2026-09-30')/1e6 | juta rupiah
? Sejak 1 Januari sampai 30 September 2025 | angka:1 | jual('2025-01-01','2025-09-30')/1e6 | juta rupiah
? Fungsi untuk akumulasi tahunan | pilih | TOTALYTD | DISTINCTCOUNT;RANKX;RELATED
! Tabel Kalender harus lengkap dan ditandai sebagai date table.
> Rp{{0}} juta dibanding Rp{{1}} juta. Grafik akumulasi dua tahun di satu bidang langsung menunjukkan kapan jaraknya melebar.

@@ Satu layar untuk direktur
Direktur membuka dashboard tiga menit sebelum rapat.
? Yang ditaruh di kiri atas | pilih | Penjualan bulan ini beserta perbandingannya | Logo besar;Daftar semua produk;Peta Indonesia
? Banyak visual yang wajar di satu layar | pilih | Sekitar lima sampai tujuh | Dua puluh;Satu;Sebanyak yang muat
? Kartu "Rp640 juta" tanpa keterangan lain. Yang kurang | pilih | Pembandingnya | Warna yang lebih cerah;Angka desimalnya;Bayangan di bawah kartu
! Mata mulai dari kiri atas. Satu angka tanpa pembanding tidak berarti apa-apa.
> Kalau layarnya penuh, pindahkan rinciannya ke halaman drillthrough.

@@ Uji lima detik
Kamu menunjukkan dashboard ke rekan selama lima detik lalu menutupnya. Ia berkata, "Ada banyak grafik, warnanya bagus."
? Artinya | pilih | Pesan utamanya tidak sampai | Dashboardnya berhasil;Rekanmu kurang teliti;Warnanya harus ditambah
? Perbaikan pertama | pilih | Tulis temuannya sebagai judul halaman | Tambah grafik lagi;Ganti jenis huruf;Perbesar logonya
? Batas pembatalan yang disepakati 6%. Pembatalan November 2026 (semua pesanan) | angka:1 | 100*(rentang(PS,'2026-11-01','2026-11-30').status=='Dibatalkan').mean() | %
! Yang dinilai adalah apa yang diingat orang, bukan apa yang ia puji.
> Pembatalannya {{2}}%, melewati batas. Itulah kalimat yang seharusnya diingat rekanmu setelah lima detik.
