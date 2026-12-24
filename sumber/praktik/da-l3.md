Tiga file dipakai di level ini: [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx), [latihan-penjualan.xlsx](latihan/latihan-penjualan.xlsx), dan untuk Power Query [pelamar-per-bulan.zip](latihan/pelamar-per-bulan.zip) serta [toko-online-mentah.zip](latihan/toko-online-mentah.zip). File terakhir berisi ratusan ribu baris, jadi buka lewat Power Query, jangan diklik dua kali.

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

@@ Absen dan engagement
Apakah karyawan yang jarang bersemangat juga lebih sering absen? Untuk karyawan **aktif**, hitung korelasi Hari_Absen_2026 dengan Skor_Engagement.
? Korelasi | angka:2 | AK[['Hari_Absen_2026','Skor_Engagement']].corr().iloc[0,1] |
? Keragaman absen yang dijelaskan (r kuadrat) | angka:1~0.3 | 100*AK[['Hari_Absen_2026','Skor_Engagement']].corr().iloc[0,1]**2 | %
! Saring yang aktif dan salin ke sheet baru supaya dua kolomnya berdampingan tanpa baris kosong, lalu CORREL.
> CORREL menghasilkan {{0}}. Dikuadratkan, engagement hanya menjelaskan sekitar {{1}}% dari naik turunnya absen. Arahnya sesuai dugaan, tapi sisanya dijelaskan hal lain. Kalau dipakai untuk menebak absen satu orang, hasilnya akan sering meleset.

@@ Yang bertahan dan yang pergi
Bandingkan Skor_Engagement karyawan yang masih aktif dengan yang sudah keluar.
? Selisih rata-rata (aktif dikurangi keluar) | angka:2 | AK.Skor_Engagement.mean()-K[K.Status=='Keluar'].Skor_Engagement.mean() | poin
? Cohen's d | angka:2~0.02 | cohen(AK.Skor_Engagement,K[K.Status=='Keluar'].Skor_Engagement) |
! Cohen's d adalah selisih rata-rata dibagi simpangan baku gabungan. Pakai STDEV.S untuk tiap kelompok.
> Selisihnya {{0}} poin dengan d {{1}}. Simpangan baku gabungan dihitung dari `=SQRT(((n1-1)*s1^2+(n2-1)*s2^2)/(n1+n2-2))`. Nilai p hampir pasti kecil karena datanya ratusan, jadi yang perlu dibahas dengan atasan adalah besarnya beda, bukan sekadar signifikan atau tidak.

@@ Seberapa pasti rata-ratanya
Hitung selang kepercayaan 95% untuk rata-rata Skor_Engagement karyawan aktif.
? Batas bawah | angka:2 | AK.Skor_Engagement.mean()-__import__('scipy.stats',fromlist=['t']).t.ppf(.975,AK.Skor_Engagement.count()-1)*AK.Skor_Engagement.sem() |
? Batas atas | angka:2 | AK.Skor_Engagement.mean()+__import__('scipy.stats',fromlist=['t']).t.ppf(.975,AK.Skor_Engagement.count()-1)*AK.Skor_Engagement.sem() |
! CONFIDENCE.T(0.05, simpangan baku, jumlah data) memberi jaraknya dari rata-rata ke tiap batas.
> Rata-rata dikurangi dan ditambah `=CONFIDENCE.T(0.05,STDEV.S(...),COUNT(...))` memberi {{0}} sampai {{1}}. Kalau target perusahaan jatuh di dalam selang ini, kamu belum bisa bilang targetnya tercapai atau tidak.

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
