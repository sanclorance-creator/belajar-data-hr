Level Senior. Pakai [latihan-penjualan.xlsx](latihan/latihan-penjualan.xlsx) untuk enam soal pertama, dan [toko-online-mentah.zip](latihan/toko-online-mentah.zip) untuk dua terakhir. Kalau Excel-mu tidak punya Power Pivot, semua soal DAX di sini juga bisa dijawab dengan kolom bantu dan PivotTable biasa.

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

@@ Tambah gudang atau tidak
Di sheet **Belanja_Stok**, pemilik ditawari sewa gudang tambahan yang menaikkan batas volume dari 14 jadi **18** meter kubik. Modalnya tetap Rp100 juta. Jalankan Solver dua kali.
? Laba maksimal dengan 14 meter kubik | angka:0~1 | solver(1e8,14) | rupiah
? Laba maksimal dengan 18 meter kubik | angka:0~1 | solver(1e8,18) | rupiah
? Sewa tertinggi yang masih masuk akal | angka:0~1 | solver(1e8,18)-solver(1e8,14) | rupiah
! Integer Optimality harus 0, kalau tidak Solver berhenti di jawaban yang hampir terbaik.
> Dari Rp{{0}} jadi Rp{{1}}. Tambahan labanya Rp{{2}}, dan itulah batas tertinggi sewa yang masih masuk akal untuk sekali belanja. Kalau sewanya di atas itu, gudang kecil justru lebih menguntungkan.

@@ Uji halaman bayar
Di **sesi.csv**, selama 1 sampai 28 Oktober 2026 pengunjung dibagi acak ke halaman bayar lama (A) dan baru (B). Bandingkan persen kunjungan yang berakhir dengan **bayar = 1**.
? Konversi A | angka:2 | toko1("select 100.0*avg(bayar) from sesi where varian='A'") | %
? Konversi B | angka:2 | toko1("select 100.0*avg(bayar) from sesi where varian='B'") | %
? Kenaikan B dibanding A pada pengguna HP saja | angka:2 | toko1("select 100.0*(avg(case when varian='B' then bayar end)-avg(case when varian='A' then bayar end)) from sesi where perangkat='HP' and varian is not null") | poin persen
? Kenaikan pada pengguna laptop | angka:2 | toko1("select 100.0*(avg(case when varian='B' then bayar end)-avg(case when varian='A' then bayar end)) from sesi where perangkat='Laptop' and varian is not null") | poin persen
! Baris dengan varian kosong adalah kunjungan setelah uji selesai. Jangan ikut dihitung.
> Keseluruhan {{0}}% lawan {{1}}%. Bedanya tipis dan bisa saja kebetulan (nilai p sekitar 0,30). Dipecah per perangkat ceritanya berubah: di HP naik {{2}} poin dan cukup meyakinkan (p sekitar 0,01), sedangkan di laptop justru {{3}} poin (p sekitar 0,08). Rekomendasi yang bisa dipertanggungjawabkan: pasang B untuk HP, tahan dulu untuk laptop. Rata-rata keseluruhan menyembunyikan dua kabar yang berlawanan.

@@ Iklan yang merugi
Dari **iklan.csv**, hitung ROAS tiap kampanye (pendapatan dibagi biaya) selama 2026. Anggap margin kotornya 38%. Artinya iklan baru impas kalau ROAS-nya melewati satu angka tertentu.
? ROAS impas | angka:2 | 1/.38 |
? Kampanye yang di atas impas | angka:0 | toko1("select count(*) from (select kampanye from iklan_harian where tanggal>='2026-01-01' group by 1 having 1.0*sum(pendapatan)/sum(biaya)>1/0.38)") | kampanye
? Kampanye dengan ROAS terendah | teks | toko1("select kampanye from iklan_harian where tanggal>='2026-01-01' group by 1 order by 1.0*sum(pendapatan)/sum(biaya) limit 1")
! Kalau tiap Rp1 iklan harus kembali jadi laba minimal Rp1, dan laba hanya 38% dari penjualan, berapa penjualan yang dibutuhkan?
> Impasnya 1 / 0,38 = {{0}}. Hanya {{1}} kampanye yang melewatinya, dan yang terendah {{2}}. Sebelum mematikan semuanya, ingat dua hal: pelanggan baru bisa belanja lagi tanpa iklan, dan pencarian merek kelihatan hebat karena orangnya memang sudah mau membeli.
