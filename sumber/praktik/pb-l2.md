Lanjutkan file dari [toko-powerbi.zip](latihan/toko-powerbi.zip) dengan ketujuh tabelnya, relasinya, dan tabel Kalender. "Penjualan" selalu berarti pesanan **Selesai** setelah diskon.

@@ Memeriksa relasi
Buat Matrix: Rows `kota[wilayah]`, Values banyaknya pesanan (semua status).
? Pesanan dari Kalimantan | angka:0 | (PS.wilayah=='Kalimantan').sum() | pesanan
? Pesanan dari Jawa | angka:0 | (PS.wilayah=='Jawa').sum() | pesanan
? Kalau semua wilayah menunjukkan angka yang sama persis | pilih | Saringan wilayah tidak sampai ke tabel pesanan, periksa relasinya | Semua wilayah memang sama ramainya;Matrix-nya rusak, pasang ulang;Datanya perlu dimuat dua kali
! Jalurnya kota → pelanggan → pesanan.
> {{0}} dan {{1}}. Angka yang sama di semua baris hampir selalu berarti relasinya putus atau arahnya terbalik.

@@ Fakta atau keterangan
? Tabel `item_pesanan` | pilih | Fakta | Keterangan;Kalender;Tidak perlu dimuat
? Arah relasi dari `produk` ke `item_pesanan` | pilih | Satu ke banyak | Banyak ke satu;Banyak ke banyak;Satu ke satu
? Yang salah dengan menggabungkan ongkir ke `item_pesanan` lalu menjumlahkannya | pilih | Ongkir terhitung sebanyak barang di pesanan itu | Ongkir jadi nol;Barangnya hilang;Tidak ada yang salah
! Fakta mencatat kejadian, keterangan menjelaskannya.
> Tabel fakta panjang dan terus bertambah. Tabel keterangan pendek, dan kuncinya tidak boleh kembar.

@@ Tiga measure dasar
Tulis measure Penjualan, Laba, dan Margin. Saring ke **triwulan 3 tahun 2026**.
? Penjualan | angka:1 | jual('2026-07-01','2026-09-30')/1e6 | juta rupiah
? Laba | angka:1 | laba('2026-07-01','2026-09-30')/1e6 | juta rupiah
? Margin | angka:1 | 100*laba('2026-07-01','2026-09-30')/jual('2026-07-01','2026-09-30') | %
! `SUMX(item_pesanan, jumlah * harga_satuan * (1 - diskon_persen/100))` di dalam CALCULATE dengan status Selesai. Margin memakai DIVIDE.
> Rp{{0}} juta, Rp{{1}} juta, {{2}}%. Margin selalu dihitung dari dua totalnya, tidak pernah dijumlahkan atau dirata-ratakan.

@@ Per kategori
Masih triwulan 3 tahun 2026. Matrix dengan Rows `produk[kategori]`.
? Kategori dengan penjualan terbesar | teks | rentang(OK_,'2026-07-01','2026-09-30').groupby('kategori').nilai.sum().idxmax()
? Penjualannya | angka:1 | rentang(OK_,'2026-07-01','2026-09-30').groupby('kategori').nilai.sum().max()/1e6 | juta rupiah
? Kategori dengan margin tertinggi | teks | (lambda x:(1-(x.assign(m=x.jumlah*x.harga_modal).groupby('kategori').m.sum()/x.groupby('kategori').nilai.sum())).idxmax())(rentang(OK_,'2026-07-01','2026-09-30'))
! Measure yang sama dipakai di semua baris. Tidak perlu menulis measure per kategori.
> {{0}} dengan Rp{{1}} juta. Margin tertinggi {{2}}. Kedua peringkat itu jarang dipegang kategori yang sama.

@@ Measure atau kolom
? Margin yang harus benar di tiap kategori, bulan, dan total | pilih | Measure | Kolom hitungan;Kolom di Power Query;Tabel baru
? Kelompok Umur untuk dijadikan slicer | pilih | Kolom hitungan | Measure;Kartu;Bookmark
? Harga × jumlah per baris, hanya untuk dijumlahkan | pilih | SUMX di dalam measure, tanpa kolom baru | Kolom hitungan wajib dibuat dulu;Measure per baris;Tabel baru
! Slicer dan sumbu butuh kolom. Angka yang berubah mengikuti saringan butuh measure.
> Kolom memakan tempat di setiap baris. Measure hanya dihitung saat dilihat.

@@ Halaman rincian
Buat halaman drillthrough untuk produk. Masuk ke **Rice cooker 1,8 liter**, tahun 2026.
? Penjualan | angka:1 | jual('2026-01-01','2026-11-30',OK_[OK_.produk=='Rice cooker 1,8 liter'])/1e6 | juta rupiah
? Margin | angka:1 | 100*laba('2026-01-01','2026-11-30',OK_[OK_.produk=='Rice cooker 1,8 liter'])/jual('2026-01-01','2026-11-30',OK_[OK_.produk=='Rice cooker 1,8 liter']) | %
? Terjual | angka:0 | rentang(OK_,'2026-01-01','2026-11-30').query("produk=='Rice cooker 1,8 liter'").jumlah.sum() | buah
! Taruh `produk[nama]` di kotak Drill through pada halaman rincian.
> Rp{{0}} juta, margin {{1}}%, {{2}} buah. Pembaca masuk lewat klik kanan, dan tombol kembali dibuat otomatis.

@@ Interaksi yang mengganggu
Di satu halaman ada Card "Penjualan seluruh toko" dan bar chart per kategori.
? Saat Dapur diklik, Card ikut berubah. Supaya tetap | pilih | Edit interactions, atur None untuk Card itu | Hapus relasinya;Buat file kedua;Kunci visualnya dengan gembok
? Satu slicer tahun untuk tiga halaman | pilih | Sync slicers | Salin slicer lalu atur satu per satu tiap hari;Bookmark;Drillthrough
? Tombol untuk berpindah antara tampilan grafik dan tabel | pilih | Bookmark | Hierarki;RLS;Quick measure
! View > Sync slicers. Format > Edit interactions.
> Uji halamanmu dengan mengklik semua yang bisa diklik. Kalau ada yang membuatmu bingung, pembacamu pasti bingung.

@@ Bulan yang urutannya salah
? Bulan tampil Agu, Apr, Des. Perbaikannya | pilih | Sort by column, memakai nomor bulan | Ketik ulang nama bulannya dengan angka;Ubah jadi pie chart;Hapus tabel Kalender
? Tabel Kalender harus | pilih | Punya semua tanggal tanpa celah, lalu ditandai sebagai date table | Hanya berisi tanggal yang ada pesanannya;Berisi satu baris per bulan;Dibuat di tiap halaman
? Pesanan (semua status) sepanjang Desember 2025 menurut Kalender | angka:0 | len(rentang(PS,'2025-12-01','2025-12-31')) | pesanan
! Pilih kolom nama bulan di Table view, lalu Column tools > Sort by column.
> {{2}} pesanan. Kalau hasilnya jauh lebih kecil, kolom `waktu` masih memuat jam sehingga tidak cocok dengan tanggal di Kalender.
