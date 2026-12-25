Pakai [latihan-bisnis.xlsx](latihan/latihan-bisnis.xlsx), sheet **Pelanggan** dan **Iklan**. Sheet Pelanggan adalah contoh acak 2.000 pembeli. Anggap hari ini **1 Desember 2026**.

Batas segmennya: **Setia** pesanan ≥ 5 dan terakhir membeli ≤ 60 hari lalu, **Hampir hilang** pesanan ≥ 5 selebihnya, **Berkembang** pesanan 2 sampai 4 dan ≤ 180 hari, **Baru** pesanan 1 dan ≤ 60 hari, sisanya **Sudah pergi**.

@@ Menghitung segmen
Beri segmen ke semua 2.000 pelanggan.
? Berkembang | angka:0 | (segp()=='Berkembang').sum() | orang
? Sudah pergi | angka:0 | (segp()=='Sudah pergi').sum() | orang
? Porsi belanja segmen Setia | angka:1 | 100*PGB[segp()=='Setia'].Belanja.sum()/PGB.Belanja.sum() | %
! Kolom bantu: hari sejak Beli_Terakhir. Lalu IFS dengan urutan persis seperti di atas.
> Berkembang {{0}} orang, Sudah pergi {{1}} orang. Setia hanya 7% dari orangnya, tapi {{2}}% dari belanjanya.

@@ Asal pelanggan terbaik
Hitung berapa persen pelanggan dari tiap **Sumber** yang masuk segmen Setia atau Hampir hilang, yaitu yang pernah membeli lima kali atau lebih.
? Sumber dengan persentase tertinggi | teks | (100*(PGB.Pesanan>=5).groupby(PGB.Sumber).mean()).idxmax()
? Persentasenya | angka:1 | (100*(PGB.Pesanan>=5).groupby(PGB.Sumber).mean()).max() | %
? Persentase untuk Meta | angka:1 | 100*(PGB[PGB.Sumber=='Meta'].Pesanan>=5).mean() | %
! COUNTIFS dengan dua syarat, dibagi COUNTIFS satu syarat.
> {{0}} tertinggi, {{1}}%. Meta {{2}}%. Orang yang mencari sendiri tokomu lebih sering kembali, dan mereka tidak bisa dibeli dengan iklan.

@@ Promo dan pembelian ulang
Ambil pelanggan yang pembelian pertamanya **sebelum 1 September 2026**, supaya semuanya punya waktu minimal 90 hari. Berapa persen yang pesanannya dua atau lebih?
? Tanpa promo | angka:1 | 100*(PGB[(PGB.Beli_Pertama<'2026-09-01')&(PGB.Promo=='Tanpa promo')].Pesanan>1).mean() | %
? Dengan BARU50 | angka:1 | 100*(PGB[(PGB.Beli_Pertama<'2026-09-01')&(PGB.Promo=='BARU50')].Pesanan>1).mean() | %
! `=COUNTIFS(I:I,"BARU50",E:E,"<"&DATE(2026,9,1),G:G,">1")` lalu dibagi jumlah semuanya.
> Tanpa promo {{0}}%, dengan promo {{1}}%. Bedanya hampir dua kali lipat. Perhatikan juga keterbatasannya: umur pelanggannya belum sama persis, jadi untuk laporan resmi pakai jendela 90 hari yang tetap.

@@ Campuran yang berubah
Tahun lalu 85% pembeli baru datang tanpa promo dan 48% dari mereka kembali. Sisanya memakai promo dan 17% kembali. Tahun ini tingkat kembali kedua kelompok **tetap sama**, tapi porsi promonya jadi 35%.
? Tingkat kembali gabungan tahun lalu | angka:1 | 85*.48+15*.17 | %
? Tingkat kembali gabungan tahun ini | angka:1 | 65*.48+35*.17 | %
? Penyebab penurunannya | pilih | Porsi pembeli berpromo membesar | Pelanggan makin tidak setia;Kualitas barang menurun;Pembeli tanpa promo makin jarang kembali
! Kalikan porsi dengan tingkatnya, lalu jumlahkan.
> Dari {{0}}% jadi {{1}}%, tanpa satu orang pun berubah perilakunya. Kalau tidak dipecah, tim akan sibuk memperbaiki hal yang tidak rusak.

@@ Aplikasi langganan
Sebuah aplikasi mulai bulan dengan 8.000 pelanggan. Selama bulan itu 360 berhenti dan 900 mendaftar.
? Tingkat berhenti | angka:1 | 100*360/8000 | %
? Sisa dari 8.000 orang itu setelah 6 bulan, kalau tingkatnya tetap | angka:0~3 | 8000*(1-.045)**6 | orang
? Pendaftar yang dibutuhkan bulan depan supaya jumlahnya tidak turun | angka:0 | (8000-360+900)*.045 | orang
! Untuk angka ketiga, hitung dulu jumlah pelanggan di akhir bulan ini.
> {{0}}% per bulan. Setelah enam bulan tinggal {{1}} orang. Makin besar aplikasinya, makin banyak pendaftar yang dibutuhkan hanya untuk diam di tempat: {{2}} orang bulan depan.

@@ Iklan dimatikan di enam kota
Selama empat minggu iklan Meta dimatikan di enam kota yang dipilih acak. Pesanan di sana turun dari 1.820 ke 1.703. Di kota pembanding, pesanan naik dari 1.760 ke 1.795. Platform mengaku membawa 420 pesanan di enam kota itu, dengan biaya Rp31 juta.
? Pesanan yang hilang karena iklan mati | angka:0 | 1820*1795/1760-1703 | pesanan
? Persen pengakuan platform yang benar-benar tambahan | angka:0~1 | 100*(1820*1795/1760-1703)/420 | %
? Biaya per pesanan tambahan | angka:0~1500 | 31e6/(1820*1795/1760-1703) | rupiah
! Kota percobaan seharusnya ikut tumbuh sebesar kota pembanding.
> Seharusnya 1.856 pesanan, jadi {{0}} hilang. Itu {{1}}% dari yang diakui. Biaya per pesanan tambahannya Rp{{2}}, jauh di atas CPA di laporan platform yang hanya sekitar Rp74.000.

@@ Tambahan yang tidak menambah
Bandingkan **Juni sampai November 2025** dengan **Juni sampai November 2026** untuk kampanye **Pencarian produk**.
? Tambahan biaya | angka:2 | (ikl('2026-06','2026-11',Kampanye='Pencarian produk').Biaya.sum()-ikl('2025-06','2025-11',Kampanye='Pencarian produk').Biaya.sum())/1e6 | juta rupiah
? Tambahan pendapatan | angka:2 | (ikl('2026-06','2026-11',Kampanye='Pencarian produk').Pendapatan.sum()-ikl('2025-06','2025-11',Kampanye='Pencarian produk').Pendapatan.sum())/1e6 | juta rupiah
? ROAS dari tambahannya | angka:2~0.03 | (ikl('2026-06','2026-11',Kampanye='Pencarian produk').Pendapatan.sum()-ikl('2025-06','2025-11',Kampanye='Pencarian produk').Pendapatan.sum())/(ikl('2026-06','2026-11',Kampanye='Pencarian produk').Biaya.sum()-ikl('2025-06','2025-11',Kampanye='Pencarian produk').Biaya.sum()) | kali
! SUMIFS dua kali per periode, lalu kurangkan.
> Biaya bertambah Rp{{0}} juta, pendapatan bertambah Rp{{1}} juta. Tiap tambahan Rp1 hanya kembali Rp{{2}}, padahal impasnya 2,4.

@@ Usulan yang bisa disetujui
Dari semua yang sudah kamu hitung, mana usulan yang paling kuat untuk direksi?
? Usulan | pilih | Kembalikan anggaran Pencarian produk ke tingkat 2025, pakai selisihnya untuk menyapa separuh segmen Hampir hilang yang dipilih acak, bandingkan setelah enam minggu | Naikkan semua anggaran 20% karena penjualan sedang tumbuh;Hentikan semua iklan karena sebagian besar pesanan tetap terjadi tanpa iklan;Beri diskon 50% ke semua pelanggan supaya retensi naik
? Yang membuat usulan itu bisa diuji | pilih | Separuhnya dipilih acak, jadi ada pembandingnya | Anggarannya lebih kecil;Segmennya bernilai besar;Waktunya enam minggu
! Usulan yang baik punya sumber uang, sasaran, dan cara mengukur.
> Yang terpilih tidak butuh uang tambahan, menyasar orang yang nilainya besar, dan hasilnya bisa dibaca karena ada kelompok yang tidak disapa. Diskon untuk semua orang akan menggerus laba dari orang yang tetap membeli.
