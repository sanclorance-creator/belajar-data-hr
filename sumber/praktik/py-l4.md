Level Senior. Lima soal pertama membangun satu model dari [toko-online.db](latihan/toko-online.db): **siapa yang akan belanja lagi dalam 90 hari setelah pesanan pertamanya**. Kerjakan berurutan, karena tiap soal memakai hasil sebelumnya.

@@ Menyusun data model
Ambil pelanggan yang pesanan **pertamanya** (semua status) jatuh antara 1 Januari dan 31 Agustus 2026. Buat kolom `kembali` = 1 kalau pesanan keduanya datang paling lambat 90 hari kemudian, dihitung dari tanggalnya saja.
? Jumlah pelanggan | angka:0 | len(PM) | orang
? Yang kembali | angka:1 | 100*PM.kembali.mean() | %
! Urutkan menurut pelanggan_id, waktu, lalu pesanan_id. cumcount() memberi nomor urut pesanan tiap pelanggan.
> Ada {{0}} pelanggan dan {{1}}% kembali. Batas 31 Agustus memberi semua orang jendela 90 hari yang utuh. Kalau pelanggan November ikut masuk, mereka tampak tidak kembali padahal belum sempat.

@@ Garis dasar yang malas
Tebakan paling malas adalah "tidak ada yang kembali". Berapa persen tebakan itu benar? Lalu coba satu aturan sederhana: tebak **kembali** untuk semua yang **tidak** memakai kode promo.
? Akurasi tebakan malas | angka:1 | 100*(1-PM.kembali.mean()) | %
? Akurasi aturan promo | angka:1 | 100*((PM.promo==0).astype(int)==PM.kembali).mean() | %
? Recall aturan promo | angka:1 | 100*(PM[PM.kembali==1].promo==0).mean() | %
! Akurasi adalah persentase tebakan yang benar. Recall: dari yang benar-benar kembali, berapa persen yang tertebak.
> Tebakan malas benar {{0}}%, aturan promo {{1}}% dengan recall {{2}}%. Akurasinya malah lebih rendah, tapi aturan itu menemukan sebagian besar orang yang kembali, sedangkan tebakan malas tidak menemukan satu pun. Ini sebabnya akurasi saja tidak cukup. Aturan satu baris ini jadi lawan yang harus dikalahkan modelmu.

@@ Model pertama
Buat kolom dari pesanan pertama: `nilai` (jumlah nilai item), `macam` (jumlah produk berbeda), `promo` (1 kalau BARU50), dan kategori `sumber_daftar`, `wilayah`, `kanal`, `metode_bayar`. Urutkan menurut `pelanggan_id`, lalu bagi dengan `test_size=0.3, stratify=y, random_state=7`. Pakai pipeline StandardScaler, OneHotEncoder, dan `LogisticRegression(class_weight="balanced", max_iter=1000)`.
? Orang di data uji | angka:0 | ML['uji'] | orang
? AUC di data uji | angka:2~0.02 | ML['auc'] |
? Recall di data uji | angka:0~3 | 100*ML['recall'] | %
! Pipeline yang sama persis ada di modul Machine learning. AUC dihitung dari predict_proba, bukan dari predict.
> Dengan {{0}} orang di data uji, AUC-nya sekitar {{1}} dan recall {{2}}%. AUC 0,5 berarti menebak dengan koin, 1 berarti sempurna. Hampir semua kekuatannya datang dari kolom promo, jadi jangan heran kalau hasilnya mirip aturan satu baris tadi.

@@ Memakai peringkat
Anggaran voucher hanya cukup untuk **20% teratas** pelanggan di data uji menurut peluang kembali. Berapa persen dari mereka yang benar-benar kembali, dibanding rata-rata semua orang di data uji?
? Yang kembali di 20% teratas | angka:0~4 | 100*ML['atas'] | %
? Yang kembali di seluruh data uji | angka:1~0.3 | 100*ML['dasar'] | %
! Urutkan data uji menurut predict_proba dari yang terbesar, lalu ambil int(0.2 * jumlah baris).
> Sekitar {{0}}% lawan {{1}}%. Angka ini lebih mudah dijelaskan ke atasan daripada AUC. Tapi pikirkan tujuannya: orang yang memang akan kembali tidak perlu voucher. Voucher lebih berguna untuk yang ragu-ragu, dan itu butuh uji A/B, bukan model ini.

@@ Kebocoran data
Rekanmu menambah kolom `total_pesanan`, yaitu jumlah semua pesanan pelanggan sampai hari ini, dan AUC-nya melompat jadi hampir sempurna. Buktikan masalahnya: dari pelanggan dengan `total_pesanan` = 1, berapa persen yang `kembali` = 1?
? Kembali di antara yang total pesanannya 1 | angka:0 | 100*(lambda t:PM[PM.pelanggan_id.map(t)==1].kembali.mean())(toko('select pelanggan_id from pesanan').pelanggan_id.value_counts()) | %
? Kembali di antara yang total pesanannya 2 atau lebih | angka:1 | 100*(lambda t:PM[PM.pelanggan_id.map(t)>=2].kembali.mean())(toko('select pelanggan_id from pesanan').pelanggan_id.value_counts()) | %
! Hitung value_counts pelanggan_id di tabel pesanan, lalu tempelkan dengan map.
> Tepat {{0}}% lawan {{1}}%. Kolom itu sudah berisi jawabannya, karena pesanan kedua ikut terhitung. Saat tebakan harus dibuat, yaitu tepat setelah pesanan pertama, angka itu belum ada. Tanyakan untuk tiap kolom: apakah aku sudah tahu ini pada saat harus menebak?

@@ Fungsi yang tahan uji
Tulis `turnover(df, mulai, akhir)` yang menghitung turnover rate dari sheet Karyawan: keluar selama rentang itu dibagi rata-rata headcount di kedua ujungnya. Headcount pada tanggal t adalah yang masuk sebelum t dan belum keluar sebelum t. Pakai `mulai` = 1 Januari 2025 dan `akhir` = 1 Januari 2026.
? Turnover 2025 | angka:1 | (lambda k:100*((k.Tanggal_Keluar>='2025-01-01')&(k.Tanggal_Keluar<'2026-01-01')).sum()/((hc(k,'2025-01-01')+hc(k,'2026-01-01'))/2))(K) | %
? Headcount 1 Januari 2025 | angka:0 | hc(K,'2025-01-01') | orang
? Hasil untuk tabel kosong | teks | '0' | 0.0;nol;None;nan;0,0
! Uji tiga kasus: data normal, satu departemen saja, dan tabel kosong. Yang terakhir membagi dengan nol kalau tidak dijaga.
> Turnover 2025 sebesar {{0}}% dengan headcount awal {{1}}. Untuk tabel kosong, tentukan sendiri hasilnya, nol atau None, tulis di docstring, dan buat tesnya. Yang tidak boleh adalah ZeroDivisionError di tengah malam saat laporan otomatis berjalan.

@@ Ramalan penjualan
Dari penjualan Selesai bulanan Januari 2025 sampai November 2026, ramal **September, Oktober, dan November 2026** dengan dua cara: mengulang bulan sebelumnya, dan mengulang bulan yang sama tahun lalu dikali pertumbuhan (jumlah Jan-Agu 2026 dibagi Jan-Agu 2025).
? MAPE mengulang bulan sebelumnya | angka:1 | (lambda h:100*np.mean([abs(h[T(f'2026-{m-1:02d}-01')]/h[T(f'2026-{m:02d}-01')]-1) for m in (9,10,11)]))(peramalan()) | %
? MAPE tahun lalu dikali pertumbuhan | angka:1 | (lambda h:100*np.mean([abs(h[T(f'2025-{m:02d}-01')]*h['2026-01':'2026-08'].sum()/h['2025-01':'2025-08'].sum()/h[T(f'2026-{m:02d}-01')]-1) for m in (9,10,11)]))(peramalan()) | %
! MAPE adalah rata-rata dari |ramalan - kenyataan| dibagi kenyataan.
> Mengulang bulan lalu meleset {{0}}%, cara kedua {{1}}%. Cara kedua gagal parah karena tokonya masih sangat kecil di awal 2025. Pertumbuhan setinggi itu tidak mungkin bertahan, apalagi tiga produk laris sedang kosong dan ongkir luar Jawa naik. Ramalan memperpanjang masa lalu, dan ia tidak tahu apa yang berubah hari ini.

@@ Siap diserahkan
Buat file `cek.py` berisi pemeriksaan data `toko-online.db` yang berhenti dengan pesan jelas kalau gagal. Jalankan empat pemeriksaan ini dan laporkan jumlah pelanggarannya.
? Item dengan produk yang tidak dikenal | angka:0 | toko1('select count(*) from item_pesanan where produk_id not in (select produk_id from produk)') | baris
? Pesanan tanpa item | angka:0 | toko1('select count(*) from pesanan where pesanan_id not in (select pesanan_id from item_pesanan)') | pesanan
? Pesanan sebelum tanggal daftar pelanggannya | angka:0 | toko1('select count(*) from pesanan join pelanggan using(pelanggan_id) where date(waktu)<tgl_daftar') | pesanan
? Produk yang pernah dijual dengan margin di bawah 10% (setelah diskon) | angka:0 | toko1('select count(distinct produk_id) from item_pesanan join produk using(produk_id) where harga_satuan*(1-diskon_persen/100.0)-harga_modal < 0.10*harga_satuan*(1-diskon_persen/100.0)') | produk
! Tiga yang pertama seharusnya nol. Yang keempat bukan kesalahan data, tapi pantas dilaporkan.
> Hasilnya {{0}}, {{1}}, {{2}}, dan {{3}} produk. Pemeriksaan keempat menunjukkan bahwa tes data bisa menemukan masalah bisnis: diskon tanggal kembar menggerus margin barang tertentu sampai hampir habis. Taruh `cek.py` di awal alur kerja, sebelum angka apa pun dihitung.
