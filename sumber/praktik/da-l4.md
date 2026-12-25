Level Senior. Pakai [latihan-penjualan.xlsx](latihan/latihan-penjualan.xlsx) untuk semua soal. Kalau Excel-mu tidak punya Power Pivot, semua soal DAX di sini juga bisa dijawab dengan kolom bantu dan PivotTable biasa.

@@ Laba kotor, bukan omzet
Hitung laba kotor Januari sampai Oktober 2026: penjualan bersih dikurangi Jumlah x Harga_Modal dari sheet Produk. Berapa persen marginnya?
? Laba kotor | angka:0~3 | jp('2026-01-01','2026-10-31').Laba.sum() | rupiah
? Margin | angka:1 | 100*jp('2026-01-01','2026-10-31').Laba.sum()/jp('2026-01-01','2026-10-31').Bersih.sum() | %
! Margin total dihitung dari total laba dibagi total penjualan. Merata-ratakan margin tiap baris hasilnya berbeda, dan salah.
> Di DAX: `Laba = SUMX(Penjualan, Penjualan[Jumlah]*(Penjualan[Harga]*(1-Penjualan[Diskon])-RELATED(Produk[Harga_Modal])))`, lalu `Margin = DIVIDE([Laba],[Penjualan])`. Hasilnya Rp{{0}} dengan margin {{1}}%.

@@ Kategori yang menipu
Kategori mana yang penjualannya paling besar di Jan-Okt 2026, dan kategori mana yang labanya paling besar?
? Penjualan terbesar | teks | jp('2026-01-01','2026-10-31').groupby('Kategori').Bersih.sum().idxmax()
? Laba terbesar | teks | jp('2026-01-01','2026-10-31').groupby('Kategori').Laba.sum().idxmax()
? Margin kategori yang labanya terbesar | angka:1 | (lambda g:(100*g.Laba/g.Bersih)[g.Laba.idxmax()])(jp('2026-01-01','2026-10-31').groupby('Kategori')[['Laba','Bersih']].sum()) | %
! Satu PivotTable dengan Kategori di Rows dan dua measure di Values sudah cukup.
> Penjualan terbesar ada di {{0}}, tapi laba terbesar dari {{1}} dengan margin {{2}}%. Kalau rapat hanya melihat omzet, rak terbaik akan diberikan ke barang yang untungnya tipis.

@@ Sejak awal tahun
Hitung penjualan bersih sejak 1 Januari sampai **31 Juli 2026**, dan pertumbuhannya dibanding rentang yang sama tahun lalu.
? Sejak awal tahun 2026 | angka:0~2 | jp('2026-01-01','2026-07-31').Bersih.sum() | rupiah
? Tumbuh dibanding tahun lalu | angka:1 | 100*(jp('2026-01-01','2026-07-31').Bersih.sum()/jp('2025-01-01','2025-07-31').Bersih.sum()-1) | %
! TOTALYTD dan SAMEPERIODLASTYEAR membutuhkan tabel kalender yang lengkap, tanpa tanggal yang bolong.
> `YTD = TOTALYTD([Penjualan],Kalender[Tanggal])` dan `YTD Lalu = CALCULATE([YTD],SAMEPERIODLASTYEAR(Kalender[Tanggal]))`. Hasilnya Rp{{0}}, naik {{1}}%.

@@ Toko paling efisien
Pemilik mau menutup satu toko. Bandingkan laba kotor per meter persegi Jan-Okt 2026 dengan kolom Luas_M2.
? Toko paling efisien | teks | (lambda g:(g.Laba.sum()/g.Luas_M2.first()).idxmax())(jp('2026-01-01','2026-10-31').groupby('Nama_Toko'))
? Laba per meter persegi toko itu | angka:0~2 | (lambda g:(g.Laba.sum()/g.Luas_M2.first()).max())(jp('2026-01-01','2026-10-31').groupby('Nama_Toko')) | rupiah
? Toko paling tidak efisien | teks | (lambda g:(g.Laba.sum()/g.Luas_M2.first()).idxmin())(jp('2026-01-01','2026-10-31').groupby('Nama_Toko'))
! Luas toko tidak boleh ikut dijumlahkan tiap baris nota. Bagi total laba dengan satu angka luas.
> {{0}} menghasilkan Rp{{1}} per meter persegi, dan yang terendah {{2}}. Di DAX, luasnya diambil dengan `SUM(Toko[Luas_M2])` dari tabel Toko, sehingga tiap toko hanya terhitung sekali. Sebelum menutup yang terendah, tanyakan biaya sewanya: sewa murah bisa membalik urutan ini.

@@ Berapa pelanggan supaya impas
Di sheet **Toko_Baru**, laba bersihnya hampir nol. Pakai Goal Seek untuk dua pertanyaan pemilik.
? Pelanggan per hari supaya laba bersih Rp5 juta sebulan | angka:0~1 | math.ceil((32300000+5000000)/(.145*42000*30)) | orang
? Belanja rata-rata supaya balik modal dalam 36 bulan, pelanggan tetap 180 | angka:0~100 | (32300000+250000000/36)/(.145*180*30) | rupiah
! Untuk pertanyaan kedua, ubah dulu targetnya jadi laba per bulan: modal awal dibagi 36.
> Goal Seek pada B15 dengan target 5.000.000 mengubah B2 jadi sekitar {{0}} orang (dibulatkan ke atas, karena pelanggan tidak bisa setengah). Untuk balik modal 36 bulan, laba yang dibutuhkan Rp6.944.444 sebulan, dan belanja rata-ratanya harus sekitar Rp{{1}}. Tanyakan mana yang lebih masuk akal: menambah pengunjung atau menaikkan isi keranjang.

@@ Tabel seribu kemungkinan
Di sheet **Toko_Baru**, buat Data Table dua arah: pelanggan per hari 150 sampai 240 ke bawah, belanja rata-rata Rp38.000 sampai Rp50.000 ke samping, isinya laba bersih per bulan.
? Laba pada 210 pelanggan dan belanja Rp45.000 | angka:0~2 | .145*45000*210*30-32300000 | rupiah
? Laba pada 150 pelanggan dan belanja Rp50.000 | angka:0~2 | .145*50000*150*30-32300000 | rupiah
? Belanja minimal supaya impas dengan 240 pelanggan | angka:0~50 | 32300000/(.145*240*30) | rupiah
! Sel pojoknya `=B15`. Row input belanja (B3), Column input pelanggan (B2). Rugi ditulis minus.
> Rp{{0}} dan Rp{{1}}. Dengan 240 pelanggan, belanjanya cukup Rp{{2}}. Satu tabel ini menjawab puluhan pertanyaan "bagaimana kalau" tanpa mengubah satu asumsi pun di modelnya.

@@ Tambah gudang atau tidak
Di sheet **Belanja_Stok**, pemilik ditawari sewa gudang tambahan yang menaikkan batas volume dari 14 jadi **18** meter kubik. Modalnya tetap Rp100 juta. Jalankan Solver dua kali.
? Laba maksimal dengan 14 meter kubik | angka:0~1 | solver(1e8,14) | rupiah
? Laba maksimal dengan 18 meter kubik | angka:0~1 | solver(1e8,18) | rupiah
? Sewa tertinggi yang masih masuk akal | angka:0~1 | solver(1e8,18)-solver(1e8,14) | rupiah
! Integer Optimality harus 0, kalau tidak Solver berhenti di jawaban yang hampir terbaik.
> Dari Rp{{0}} jadi Rp{{1}}. Tambahan labanya Rp{{2}}, dan itulah batas tertinggi sewa yang masih masuk akal untuk sekali belanja. Kalau sewanya di atas itu, gudang kecil justru lebih menguntungkan.

@@ Meramal lalu mengaku salah
Dari sheet **Bulanan**, ramal **Mei sampai Oktober 2026** dengan cara "bulan yang sama tahun lalu", lalu ukur kesalahannya.
? MAPE | angka:1 | MPJ()[0] | %
? Bulan dengan kesalahan terbesar | teks | MPJ()[1] | Juni 2026;Jun 2026;Jun
? Rata-rata selisih, ramalan dikurangi kenyataan | angka:1 | MPJ()[2] | juta rupiah
! Kesalahan = |ramalan − kenyataan| ÷ kenyataan. Selisih rata-ratanya bisa minus.
> MAPE {{0}}%, paling meleset di bulan {{1}}. Selisih rata-ratanya {{2}} juta, jadi cara ini cenderung terlalu rendah untuk toko yang sedang tumbuh. Kalikan dengan pertumbuhannya, lalu ukur lagi.

