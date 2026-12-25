Pakai [latihan-bisnis.xlsx](latihan/latihan-bisnis.xlsx), sheet **Laba_Rugi**, **Anggaran**, dan **Anggaran_Kategori**. Semua jawaban dalam juta rupiah kecuali disebut lain.

@@ Ringkasan satu bulan
Ambil **Juli 2026** dari sheet Laba_Rugi.
? Margin kotor | angka:1 | 100*rp('Laba kotor','2026-07')/rp('Penjualan','2026-07') | %
? Margin usaha | angka:1 | 100*rp('Laba usaha','2026-07')/rp('Penjualan','2026-07') | %
? Laba bersih | angka:2 | rp('Laba bersih','2026-07')/1e6 | juta rupiah
! Bagi masing-masing laba dengan baris Penjualan bulan yang sama.
> Margin kotor {{0}}%, margin usaha tinggal {{1}}%. Hampir 35 dari tiap Rp100 penjualan habis untuk biaya operasional, dan yang tersisa Rp{{2}} juta.

@@ Bulan ketika semuanya berubah
Bandingkan **Juni** dan **Juli 2026**. Penjualannya hampir sama. Biaya mana yang paling banyak bertambah?
? Biaya dengan tambahan terbesar | teks | (LR.loc['Iklan':'Penyusutan','2026-07']-LR.loc['Iklan':'Penyusutan','2026-06']).idxmax()
? Tambahannya | angka:1 | (LR.loc['Iklan':'Penyusutan','2026-07']-LR.loc['Iklan':'Penyusutan','2026-06']).max()/1e6 | juta rupiah
? Tambahan semua biaya operasional | angka:1 | (rp('Biaya operasional','2026-07')-rp('Biaya operasional','2026-06'))/1e6 | juta rupiah
! Satu kolom bantu berisi Juli dikurangi Juni, lalu urutkan.
> {{0}} naik Rp{{1}} juta, setengah dari total kenaikan Rp{{2}} juta. Sisanya hampir seluruhnya dari ongkir yang ditanggung. Dua keputusan di bulan yang sama.

@@ Batas aman November
Hitung untuk **November 2026**. Variabel: Modal barang, Ongkir ditanggung, Biaya pembayaran dan marketplace. Biaya operasional lainnya tetap.
? Margin kontribusi | angka:1 | IMP('2026-11')['kontribusi'] | %
? Titik impas | angka:1~0.6 | IMP('2026-11')['impas'] | juta rupiah
? Jarak aman | angka:1 | IMP('2026-11')['aman'] | %
! Titik impas = biaya tetap ÷ margin kontribusi.
> Impasnya Rp{{1}} juta, jarak amannya {{2}}%. Lebih baik daripada Oktober, tapi November terbantu promo 11 November.

@@ Kedai roti
Sebuah kedai menjual roti isi Rp24.000. Bahannya Rp10.500, kemasan Rp1.500. Biaya tetapnya Rp21,6 juta sebulan dan buka 30 hari.
? Titik impas sebulan | angka:0 | 21600000/12000 | roti
? Per hari | angka:0 | 21600000/12000/30 | roti
? Kalau harga dinaikkan Rp3.000 dan tidak ada pembeli yang pergi, impas per hari jadi | angka:0 | 21600000/15000/30 | roti
! Kontribusi per roti = harga − bahan − kemasan.
> {{0}} roti sebulan, {{1}} sehari. Kenaikan harga Rp3.000 menurunkannya jadi {{2}} sehari.

@@ Diskon akhir tahun
Barang bermargin 32% akan didiskon 12%.
? Tambahan volume supaya laba kotornya tetap | angka:0 | 100*(32/20-1) | %
? Volume ternyata hanya naik 35%. Laba kotornya berubah | angka:1 | 100*(1.35*20/32-1) | %
? Keputusan | pilih | Jangan diulang dengan besaran yang sama, diskon berikutnya diberi syarat minimal belanja | Diulang, karena penjualan naik 35%;Diskonnya dinaikkan jadi 20% supaya volumenya mengejar;Harga normalnya dinaikkan dulu lalu didiskon
! Laba per barang turun dari 32 jadi 20.
> Butuh +{{0}}%, yang tercapai +35%. Laba kotornya berubah {{1}}%. Menaikkan harga lalu "mendiskonnya" adalah penipuan harga, dan bisa melanggar aturan perlindungan konsumen.

@@ Anggaran setahun
Bandingkan realisasi dan anggaran **Januari sampai November 2026**. Yang merugikan laba ditulis minus.
? Selisih laba kotor | angka:1 | (rp('Laba kotor','2026-01','2026-11')-rp('Laba kotor','2026-01','2026-11',AGR))/1e6 | juta rupiah
? Selisih gaji | angka:1 | -(rp('Gaji','2026-01','2026-11')-rp('Gaji','2026-01','2026-11',AGR))/1e6 | juta rupiah
? Selisih sewa gudang | angka:1 | -(rp('Sewa gudang','2026-01','2026-11')-rp('Sewa gudang','2026-01','2026-11',AGR))/1e6 | juta rupiah
! Untuk biaya: anggaran − realisasi. Untuk laba: realisasi − anggaran.
> Laba kotornya hanya meleset Rp{{0}} juta. Gaji Rp{{1}} juta dan sewa Rp{{2}} juta. Yang terjadi di toko ini bukan masalah penjualan, melainkan biaya yang tidak direncanakan.

@@ Kenapa Elektronik meleset
Dari sheet Anggaran_Kategori, kategori **Elektronik**.
? Selisih volume | angka:1 | SELKAT.loc['Elektronik'].iloc[0] | juta rupiah
? Selisih harga | angka:1 | SELKAT.loc['Elektronik'].iloc[1] | juta rupiah
? Yang bisa disimpulkan | pilih | Harga diturunkan tapi pembelinya tidak bertambah, jadi masalahnya kemungkinan bukan harga | Harga diturunkan sehingga volumenya naik;Volumenya turun karena harganya dinaikkan;Selisihnya hanya karena pembulatan
! Volume memakai harga anggaran, harga memakai unit realisasi.
> Volume Rp{{0}} juta, harga Rp{{1}} juta. Keduanya merugikan. Periksa stok, tampilan, dan pesaing sebelum menurunkan harga lagi.

@@ Penjelasan untuk direksi
Baris: **Ongkir ditanggung**, Januari sampai November 2026.
? Selisih dari anggaran | angka:1 | (rp('Ongkir ditanggung','2026-01','2026-11')-rp('Ongkir ditanggung','2026-01','2026-11',AGR))/1e6 | juta rupiah di atas anggaran
? Berapa persen di atas anggaran | angka:0 | 100*(rp('Ongkir ditanggung','2026-01','2026-11')/rp('Ongkir ditanggung','2026-01','2026-11',AGR)-1) | %
? Penjelasan yang paling baik | pilih | Sejak Juli ongkir digratiskan untuk semua pesanan. Akan berlanjut sekitar Rp15 juta per bulan. Usul: batasi mulai belanja Rp250.000 | Ongkir di atas anggaran karena biaya ongkir meningkat dibanding rencana;Kurir menaikkan tarif secara sepihak dan kita tidak bisa berbuat apa-apa;Selisihnya kecil dan akan hilang sendiri akhir tahun
! Penjelasan yang baik memuat sebab, apakah berlanjut, dan usul.
> Rp{{0}} juta atau {{1}}% di atas anggaran. Pilihan yang benar menyebut kapan mulainya, berapa ke depannya, dan apa yang diusulkan.
