Tiga soal pertama memakai [latihan-penjualan.xlsx](latihan/latihan-penjualan.xlsx). Sisanya untuk Power Query: [latihan-bisnis.xlsx](latihan/latihan-bisnis.xlsx), [pelamar-per-bulan.zip](latihan/pelamar-per-bulan.zip), dan [toko-online-mentah.zip](latihan/toko-online-mentah.zip). File mentah itu berisi ratusan ribu baris, jadi buka lewat Power Query, jangan diklik dua kali.

@@ Tumbuh atau tidak
Di sheet **Penjualan**, nilai bersih satu baris adalah Jumlah x Harga x (1 - Diskon). Bandingkan Januari sampai Oktober 2026 dengan bulan yang sama di 2025.
? Penjualan Jan-Okt 2026 | angka:0~2 | jp('2026-01-01','2026-10-31').Bersih.sum() | rupiah
? Pertumbuhan | angka:1 | 100*(jp('2026-01-01','2026-10-31').Bersih.sum()/jp('2025-01-01','2025-10-31').Bersih.sum()-1) | %
! Buat kolom Bersih dulu, baru dijumlahkan menurut rentang tanggal. Jangan bandingkan sepuluh bulan dengan setahun penuh.
> Setelah ada kolom Bersih, `=SUMIFS(H:H,B:B,">="&DATE(2026,1,1),B:B,"<="&DATE(2026,10,31))` menghasilkan Rp{{0}}. Dibanding periode yang sama tahun lalu, pertumbuhannya {{1}}%. Kesalahan yang paling umum adalah membandingkannya dengan 2025 setahun penuh, lalu menyimpulkan penjualan anjlok.

@@ Toko yang mengangkat pertumbuhan
Kenaikan di soal sebelumnya datang dari toko mana? Hitung selisih rupiah Jan-Okt 2026 terhadap Jan-Okt 2025 untuk tiap toko, lalu buat grafik batangnya.
? Toko dengan kenaikan rupiah terbesar | teks | (jp('2026-01-01','2026-10-31').groupby('Nama_Toko').Bersih.sum()-jp('2025-01-01','2025-10-31').groupby('Nama_Toko').Bersih.sum()).idxmax()
? Kenaikannya | angka:0~2 | (jp('2026-01-01','2026-10-31').groupby('Nama_Toko').Bersih.sum()-jp('2025-01-01','2025-10-31').groupby('Nama_Toko').Bersih.sum()).max() | rupiah
? Bagiannya dari total kenaikan | angka:0~1 | (lambda d:100*d.max()/d.sum())(jp('2026-01-01','2026-10-31').groupby('Nama_Toko').Bersih.sum()-jp('2025-01-01','2025-10-31').groupby('Nama_Toko').Bersih.sum()) | %
! Kolom bantu Tahun, PivotTable dengan toko di Rows dan tahun di Columns, saring bulan Januari sampai Oktober.
> {{0}} menyumbang Rp{{1}}, kira-kira {{2}}% dari seluruh kenaikan. Grafik batang yang diurutkan dari yang terbesar jauh lebih cepat dibaca daripada empat garis yang saling silang.

@@ Kartu utama dashboard
Baris teratas dashboard-mu berisi tiga kartu untuk **Oktober 2026**: penjualan bersih, dibanding bulan lalu, dan dibanding Oktober tahun lalu. Pakai sheet **Penjualan**.
? Penjualan Oktober 2026 | angka:0~2 | jp('2026-10-01','2026-10-31').Bersih.sum() | rupiah
? Dibanding September 2026 | angka:1 | 100*(jp('2026-10-01','2026-10-31').Bersih.sum()/jp('2026-09-01','2026-09-30').Bersih.sum()-1) | %
? Dibanding Oktober 2025 | angka:1 | 100*(jp('2026-10-01','2026-10-31').Bersih.sum()/jp('2025-10-01','2025-10-31').Bersih.sum()-1) | %
! Satu angka tanpa pembanding tidak berarti apa-apa. Turun ditulis minus.
> Rp{{0}}, {{1}}% dari bulan lalu, dan {{2}}% dari tahun lalu. Dua pembanding itu sering menunjuk arah yang berbeda, dan justru itu yang membuat orang bertanya.

@@ Grafik untuk pertanyaannya
Pilih grafik yang paling cepat menjawab tiap pertanyaan.
? "Toko mana yang penjualannya paling besar bulan ini?" | pilih | Batang mendatar yang diurutkan | Lingkaran;Garis;Sebar
? "Apakah penjualan naik selama 34 bulan terakhir?" | pilih | Garis | Batang bertumpuk;Lingkaran;Tabel berisi 34 angka
? "Apakah barang yang lebih mahal lebih jarang terjual?" | pilih | Sebar | Garis;Lingkaran;Batang yang diurutkan
! Membandingkan kategori, melihat waktu, atau mencari hubungan dua angka?
> Pertama {{0}}, kedua {{1}}, ketiga {{2}}. Kalau ragu, coba baca grafiknya dari jarak tiga meter. Kalau jawabannya tidak kelihatan, grafiknya salah.

@@ Dari melebar ke memanjang
Buka sheet **Laba_Rugi** di [latihan-bisnis.xlsx](latihan/latihan-bisnis.xlsx) lewat Power Query. Bulannya melebar ke samping. Ubah jadi tiga kolom: Akun, Bulan, Nilai.
? Baris setelah diubah | angka:0 | LR.shape[0]*LR.shape[1] | baris
? Total akun Iklan sepanjang 2026 | angka:0~1 | rp('Iklan','2026-01','2026-11') | rupiah
? Bulan dengan Laba bersih tertinggi | teks | LR.loc['Laba bersih'].idxmax() | Maret 2026;Mar 2026
! Klik kolom Akun, lalu Transform, **Unpivot Other Columns**.
> Dari 20 akun × 23 bulan jadi {{0}} baris. Setelah memanjang, total Iklan tinggal disaring: Rp{{1}}. Laba tertinggi di {{2}}. Pilih Unpivot Other Columns, bukan Unpivot Columns, supaya bulan Desember yang ditambahkan nanti ikut terbaca.

@@ Sembilan file jadi satu
Ekstrak **pelamar-per-bulan.zip**, lalu gabungkan semua isinya dengan Power Query memakai From Folder.
? Baris setelah digabung | angka:0 | len(pelamar()) | baris
? Jumlah file | angka:0 | pelamar().file.nunique() | file
! Data, Get Data, From File, From Folder. Pilih Combine & Transform, jangan Load langsung.
> Hasil gabungannya {{0}} baris dari {{1}} file. Kalau jumlahmu lebih banyak sembilan, judul kolom tiap file ikut terbaca sebagai data. Selalu cocokkan jumlah baris gabungan dengan jumlah tiap file sebelum memakai hasilnya.

@@ Pesanan yang asli
Ekstrak **toko-online-mentah.zip** dan buka **pesanan.csv** lewat Power Query. Buang pesanan uji coba dan baris kembar.
? Baris di file mentah | angka:0 | len(mentah('pesanan.csv')) | baris
? Pesanan uji coba | angka:0 | (mentah('pesanan.csv').status=='TES').sum() | baris
? Pesanan asli setelah bersih | angka:0 | toko1('select count(*) from pesanan') | pesanan
! Lihat isi kolom status satu per satu lewat panah saringannya. Untuk yang kembar, hapus duplikat berdasarkan pesanan_id saja.
> File mentahnya {{0}} baris. Ada {{1}} pesanan berstatus TES dengan pelanggan_id 0, buatan tim teknis. Setelah itu dibuang dan pesanan_id kembar dihapus, tersisa {{2}} pesanan. Menghapus duplikat berdasarkan semua kolom juga berhasil di sini, tapi lebih rapuh: satu spasi berbeda dan kembarannya lolos.

@@ Penjualan September 2026
Lanjutkan dari soal sebelumnya. Gabungkan dengan **item.csv**, lalu hitung nilai penjualan pesanan berstatus **Selesai** selama September 2026. Hati-hati, ada harga yang kelebihan satu nol.
? Item dengan harga yang salah | angka:0 | (lambda i:(i.harga_satuan>5*i.harga_jual).sum())(mentah('item.csv').merge(toko('select produk_id,harga_jual from produk'))) | baris
? Penjualan Selesai September 2026 | angka:0~5 | toko1("select sum(jumlah*harga_satuan*(1-diskon_persen/100.0)) from pesanan join item_pesanan using(pesanan_id) where status='Selesai' and waktu like '2026-09%'") | rupiah
! Merge item dengan produk.csv, lalu bandingkan harga_satuan dengan harga_jual. Status juga ditulis bermacam-macam: rapikan dengan Trim dan Lowercase dulu.
> Ada {{0}} baris yang harganya lebih dari lima kali harga jual. Dibagi sepuluh, semuanya kembali wajar. Setelah status dirapikan dan tanggalnya dibaca dengan benar (ada tiga gaya penulisan), penjualan Selesai September 2026 adalah Rp{{1}}. Kalau hasilmu lebih besar beberapa puluh juta, biasanya nol yang berlebih itu belum dibetulkan.
