Filenya [toko-online-mentah.zip](latihan/toko-online-mentah.zip), [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx), dan [latihan-bisnis.xlsx](latihan/latihan-bisnis.xlsx). Alatnya bebas. File mentahnya memakai pemisah titik koma, jadi di Excel buka lewat **Data > From Text/CSV**.

@@ Jenis pertanyaan
Tentukan jenis analisis yang menjawab tiap pertanyaan.
? "Berapa orang yang keluar di 2026, per departemen?" | pilih | Deskriptif | Diagnostik;Prediktif;Preskriptif
? "Kenapa orang Sales lebih banyak yang keluar?" | pilih | Diagnostik | Deskriptif;Prediktif;Preskriptif
? "Kalau target Sales diturunkan 10%, apa yang sebaiknya dilakukan dengan bonusnya?" | pilih | Preskriptif | Deskriptif;Diagnostik;Prediktif
! Apa yang terjadi, kenapa, apa yang akan terjadi, apa yang sebaiknya dilakukan.
> Pertanyaan pertama {{0}}, kedua {{1}}, ketiga {{2}}. Hampir semua permintaan dimulai dari jenis pertama, walaupun yang diucapkan jenis ketiga.

@@ Dari kabur jadi bisa dihitung
Manajer berkata, "Cek dong, karyawan baru kita kok kayaknya kurang betah."
? Pertanyaan terbaik untuk mulai bekerja | pilih | Berapa persen yang keluar dalam 6 bulan pertama, untuk angkatan 2024, 2025, dan 2026? | Kenapa karyawan baru tidak betah bekerja di sini?;Berapa rata-rata umur karyawan baru?;Apakah karyawan baru sekarang lebih malas daripada dulu?
? Yang harus disepakati dulu dengan manajernya | pilih | Arti "baru" dan arti "tidak betah" | Warna grafiknya;Nama filenya;Jumlah halamannya
! Pertanyaan yang baik punya ukuran, kelompok, dan batas waktu.
> Pilihan pertama menyebut ukurannya (persen yang keluar), batasnya (6 bulan), dan pembandingnya (tiga angkatan). Hasilnya bisa membantah dugaan manajer, dan justru itu gunanya.

@@ Satu baris mewakili apa
Buka **pesanan.csv**.
? Banyak baris | angka:0 | len(mentah('pesanan.csv')) | baris
? Baris berlebih karena kembar | angka:0 | mentah('pesanan.csv').duplicated().sum() | baris
? Setelah yang kembar dibuang, satu baris mewakili | pilih | Satu pesanan | Satu pelanggan;Satu barang;Satu hari
! Bandingkan banyaknya baris dengan banyaknya pesanan_id yang berbeda.
> {{0}} baris, {{1}} di antaranya kembar persis. Sisanya satu baris per pesanan. Barang di dalam pesanan ada di item.csv.

@@ Kosong yang berarti
Di sheet **Rekrutmen**, kolom **Tgl_Offer** dan **Skor_Interview_User** banyak yang kosong.
? Tgl_Offer yang kosong | angka:0 | R.Tgl_Offer.isna().sum() | orang
? Persen dari semua pelamar | angka:1 | 100*R.Tgl_Offer.isna().mean() | %
? Arti kosongnya | pilih | Pelamar itu tidak pernah sampai ke tahap tawaran | Datanya hilang saat dipindahkan;Tawarannya diberikan lisan;Tanggalnya nol
! COUNTBLANK, lalu lihat kolom Status_Akhir orang-orang itu.
> {{0}} orang atau {{1}}% kosong, dan semuanya berstatus Tidak lolos. Jadi kosong adalah informasi. Kalau diisi tanggal bawaan, rata-rata waktu perekrutan langsung rusak.

@@ Satu arti, enam tulisan
Di **pelanggan.csv**, kolom gender ditulis dengan enam cara. Buang dulu baris kembar, lalu satukan jadi dua.
? Pelanggan setelah bersih | angka:0 | len(mentah('pelanggan.csv').drop_duplicates()) | orang
? Perempuan | angka:0 | mentah('pelanggan.csv').drop_duplicates().gender.str.strip().str.lower().str.startswith('p').sum() | orang
? Persennya | angka:1 | 100*mentah('pelanggan.csv').drop_duplicates().gender.str.strip().str.lower().str.startswith('p').mean() | %
! `=IF(LEFT(LOWER(TRIM(C2)))="p","P","L")` cukup, karena keenam tulisannya berawalan p atau l.
> Dari {{0}} orang, {{1}} perempuan atau {{2}}%. Kalau langsung di-PivotTable tanpa dirapikan, "P" saja hanya terlihat sekitar separuhnya.

@@ Pagar kuartil
Sheet **Pelanggan** di latihan-bisnis.xlsx, kolom **Belanja**.
? Pagar atas | angka:0~2 | PGB.Belanja.quantile(.75)+1.5*(PGB.Belanja.quantile(.75)-PGB.Belanja.quantile(.25)) | rupiah
? Pelanggan di atas pagar | angka:0 | (PGB.Belanja>PGB.Belanja.quantile(.75)+1.5*(PGB.Belanja.quantile(.75)-PGB.Belanja.quantile(.25))).sum() | orang
? Porsi belanja mereka | angka:1 | 100*PGB[PGB.Belanja>PGB.Belanja.quantile(.75)+1.5*(PGB.Belanja.quantile(.75)-PGB.Belanja.quantile(.25))].Belanja.sum()/PGB.Belanja.sum() | %
! Q3 + 1,5 × (Q3 − Q1), dengan QUARTILE.INC.
> Pagarnya Rp{{0}}. Di atasnya ada {{1}} orang yang menyumbang {{2}}% belanja. Menghapus mereka sebagai "pencilan" berarti menghapus pelanggan terbaik toko ini.

@@ Nasib nilai yang aneh
Tentukan perlakuan untuk tiap kasus.
? Harga satuan Rp4.085.000, padahal harga barangnya Rp408.500 | pilih | Perbaiki, lalu catat | Biarkan;Hapus barisnya tanpa catatan;Ganti dengan rata-rata
? Gaji direktur Rp42,75 juta di antara staf | pilih | Biarkan, dan bandingkan per level | Hapus supaya rata-ratanya wajar;Bagi sepuluh;Ganti dengan median
? Pesanan berstatus TES dengan pelanggan nomor 0 | pilih | Pisahkan dari data penjualan | Hitung sebagai penjualan;Ganti jadi Selesai;Hubungi pelanggannya
! Salah catat, dari kelompok lain, atau sungguhan?
> Yang salah catat diperbaiki, yang sungguhan dibiarkan, yang bukan bagian dari pertanyaan dipisahkan. Semuanya dicatat.

@@ Satu kalimat untuk satu kolom
Dari sheet **Faktur**, hitung berapa hari dari Tanggal sampai Dibayar, untuk yang sudah dibayar.
? Median | angka:0 | (FK.Dibayar-FK.Tanggal).dt.days.median() | hari
? Yang paling lama | angka:0 | (FK.Dibayar-FK.Tanggal).dt.days.max() | hari
? Kalimat ringkasan terbaik | pilih | Biasanya dibayar dalam 30 hari, separuhnya antara 24 dan 42 hari, tapi ada yang sampai lima bulan | Rata-rata dibayar dalam 38 hari;Klien kita membayar tepat waktu;Lama pembayarannya bervariasi
! Kolom bantu Dibayar − Tanggal, kosongkan kalau belum dibayar.
> Mediannya {{0}} hari dan yang paling lama {{1}} hari. Kalimat yang baik memuat yang biasa, seberapa beragam, dan yang aneh.
