Pakai [latihan-bisnis.xlsx](latihan/latihan-bisnis.xlsx), sheet **Neraca**, **Arus_Kas**, **Faktur**, dan **Laba_Rugi**. Anggap hari ini **1 Desember 2026**, dan neraca terakhir per 30 November.

@@ Untung tapi kasnya turun
Bandingkan **Juli sampai September 2026**.
? Jumlah laba bersih | angka:1 | rp('Laba bersih','2026-07','2026-09')/1e6 | juta rupiah
? Perubahan kas | angka:1 | rp('Perubahan kas','2026-07','2026-09',KAS)/1e6 | juta rupiah
? Baris yang paling banyak menghabiskan kas | pilih | Kenaikan persediaan | Kenaikan piutang;Pinjaman bank;Penyusutan
! Jumlahkan tiap baris sheet Arus_Kas untuk tiga bulan itu. Uang keluar bertanda minus.
> Untung Rp{{0}} juta, kas berubah Rp{{1}} juta. {{2}} paling besar, disusul tagihan ke klien.

@@ Napas kas
Pakai rata-rata perubahan kas **Agustus sampai November 2026**.
? Kas habis rata-rata per bulan | angka:1 | -rp('Perubahan kas','2026-08','2026-11',KAS)/4e6 | juta rupiah
? Kas akhir November cukup untuk | angka:1 | nr('Kas','2026-11')/(-rp('Perubahan kas','2026-08','2026-11',KAS)/4) | bulan
? Yang disampaikan ke pemilik | pilih | Hentikan pesanan barang yang stoknya cukup dua bulan, dan mulai menagih hari ini | Tidak perlu khawatir karena labanya masih positif;Ajukan pinjaman baru sebesar mungkin;Tunggu laporan akhir tahun
! Kas ÷ rata-rata yang habis per bulan.
> Rp{{0}} juta per bulan, jadi cukup {{1}} bulan. Dua tindakan di jawaban itu tidak butuh uang dan bisa dimulai hari ini.

@@ Tagihan yang lewat
Dari sheet Faktur, yang belum dibayar per 30 November 2026.
? Total yang sudah lewat jatuh tempo | angka:1 | UMUR.iloc[1:,1].sum() | juta rupiah
? Porsinya dari semua piutang | angka:1 | UMUR.iloc[1:,2].sum() | %
? Klien dengan tunggakan terbesar | teks | TUNG[TUNG.telat>0].groupby('Klien').Nilai.sum().idxmax()
! Hari telat = 30 November 2026 − Jatuh_Tempo. Hanya baris yang Dibayar-nya kosong.
> Rp{{0}} juta atau {{1}}% sudah lewat, dengan {{2}} di urutan teratas.

@@ Berapa hari uangnya tertahan
Hitung untuk **Agustus sampai Oktober 2026** (92 hari), posisi akhir Oktober.
? DSO grosir | angka:1 | SIK('2026-10')[0] | hari
? DIO | angka:1 | SIK('2026-10')[1] | hari
? Siklus kas | angka:1 | SIK('2026-10')[3] | hari
! DSO = piutang ÷ penjualan grosir tiga bulan × 92. DIO dan DPO memakai modal barang.
> DSO {{0}} hari, DIO {{1}} hari, siklus kas {{2}} hari. Sebulan kemudian naik lagi jadi 96 hari.

@@ Mencairkan gudang
Modal barang toko ini sekitar Rp16,8 juta per hari dan DIO-nya 63 hari.
? Kas yang cair kalau DIO turun ke 48 hari | angka:0 | 16.8*15 | juta rupiah
? Kalau butuh 90 hari untuk mencapainya, pengurangan pembelian per hari | angka:1 | 16.8*15/90 | juta rupiah
? Yang harus dijaga sambil melakukannya | pilih | Barang kelas A tidak ikut dikurangi | Semua barang dikurangi sama rata;Pemasok dibayar lebih cepat;Harga semua barang dinaikkan
! Selisih hari × modal barang per hari.
> Rp{{0}} juta cair, dengan membeli Rp{{1}} juta lebih sedikit tiap hari selama tiga bulan. Mengurangi sama rata justru mengosongkan barang terlaris lagi.

@@ Titik pesan lagi
Panci terjual 8 buah per hari di hari biasa dan 14 buah menjelang Lebaran. Pengiriman pemasok 12 hari, cadangan 6 hari.
? Titik pesan di hari biasa | angka:0 | 8*18 | buah
? Titik pesan menjelang Lebaran | angka:0 | 14*18 | buah
? Kalau tetap memakai angka hari biasa menjelang Lebaran, stoknya habis berapa hari setelah memesan | angka:1 | 8*18/14 | hari
! (hari pengiriman + hari cadangan) × penjualan per hari.
> Biasanya {{0}} buah, menjelang Lebaran {{1}}. Kalau lupa mengubahnya, stok habis dalam {{2}} hari, dua hari sebelum kiriman datang.

@@ Mobil boks
Mobil boks seharga Rp180 juta menghemat ongkir Rp66 juta setahun selama empat tahun, lalu laku dijual Rp60 juta. Bunga pembanding 12%.
? Balik modal | angka:1 | 180/66*12 | bulan
? NPV | angka:1~0.2 | NPVX(.12,[-180,66,66,66,126]) | juta rupiah
? NPV kalau hematnya hanya Rp45 juta setahun | angka:1~0.2 | NPVX(.12,[-180,45,45,45,105]) | juta rupiah
! `=NPV(12%,C2:F2)+B2`. Nilai jual masuk ke tahun keempat. Kalau rugi, tulis minus.
> Balik dalam {{0}} bulan, NPV Rp{{1}} juta. Kalau hematnya hanya Rp45 juta, NPV-nya Rp{{2}} juta. Batasnya sekitar Rp47 juta setahun, jadi periksa dulu dari mana angka Rp66 juta itu datang.

@@ Keputusan bulan Desember
Kas toko Rp89 juta. Ada tiga usulan di meja direksi. Mana yang dijalankan sekarang?
? Pilihan | pilih | Menahan pesanan barang yang lambat laku dan menagih PT Nusa Ritel | Membeli mobil boks Rp180 juta secara tunai karena NPV-nya positif;Membeli stok Lebaran sekarang untuk mendapat diskon pemasok 5%;Membuka cabang baru karena labanya masih positif
? Alasannya | pilih | NPV yang positif tidak menjawab apakah kasnya cukup | Mobil boks tidak akan pernah menguntungkan;Diskon pemasok selalu merugikan;Menagih klien tidak ada risikonya
? Kapan mobil boks dibahas lagi | pilih | Setelah kas dari operasi positif beberapa bulan, atau dengan cicilan yang sesuai masa pakainya | Setelah Lebaran, apa pun keadaannya;Tidak pernah;Minggu depan, dengan pinjaman 12 bulan
! Bedakan "sepadan" dan "cukup uangnya".
> Mobilnya layak di atas kertas. Tapi dengan napas kas kurang dari dua bulan, membelinya tunai berarti tidak bisa membayar gaji.
