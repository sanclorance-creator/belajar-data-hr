Filenya [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx), [latihan-penjualan.xlsx](latihan/latihan-penjualan.xlsx), dan [latihan-bisnis.xlsx](latihan/latihan-bisnis.xlsx). Beberapa soal membawa angkanya sendiri.

@@ Dua pusat layanan
Pusat Utara menyelesaikan 540 dari 600 keluhan ringan dan 60 dari 200 keluhan berat. Pusat Selatan menyelesaikan 190 dari 200 keluhan ringan dan 270 dari 600 keluhan berat.
? Tingkat penyelesaian Utara, semua keluhan | angka:1 | 100*600/800 | %
? Tingkat penyelesaian Selatan, semua keluhan | angka:1 | 100*460/800 | %
? Yang lebih baik | pilih | Selatan, di keluhan ringan maupun berat | Utara, karena totalnya lebih tinggi;Sama saja;Tidak bisa diketahui
! Hitung per jenis keluhan sebelum menyimpulkan.
> Utara {{0}}%, Selatan {{1}}%. Tapi Selatan menang di ringan (95% dibanding 90%) dan di berat (45% dibanding 30%). Ia hanya mendapat lebih banyak keluhan berat.

@@ Bertahan atau hilang
Dari sheet **Karyawan** (semua, aktif dan keluar), bandingkan persen yang keluar di **Sales** dan **IT**.
? Sales, semua level | angka:1 | 100*(K[K.Departemen=='Sales'].Status=='Keluar').mean() | %
? IT, semua level | angka:1 | 100*(K[K.Departemen=='IT'].Status=='Keluar').mean() | %
? Selisihnya di antara Staff saja | angka:1 | 100*((K[(K.Departemen=='Sales')&(K.Level=='Staff')].Status=='Keluar').mean()-(K[(K.Departemen=='IT')&(K.Level=='Staff')].Status=='Keluar').mean()) | poin
! COUNTIFS dengan Departemen dan Status, lalu tambahkan Level.
> {{0}}% dan {{1}}%. Di antara Staff saja selisihnya {{2}} poin, malah lebih lebar. Jadi susunan level bukan penjelasannya. Temuannya bertahan.

@@ Setelah bulan terburuk
Di sheet **Tim_Sales**, cari tiga orang dengan pencapaian terendah di **Juni 2026**. Hitung rata-rata pencapaian mereka di Juni dan di Juli.
? Rata-rata Juni | angka:1 | REG3('2026-06')[0] | %
? Rata-rata Juli | angka:1 | REG3('2026-06')[1] | %
? Kalau mereka baru saja ditegur akhir Juni, kesimpulan yang tepat | pilih | Belum tentu karena teguran, yang terburuk biasanya membaik sendiri | Tegurannya manjur;Tegurannya harus diulang tiap bulan;Pencapaian Juli salah catat
! Hitung pencapaian = Realisasi ÷ Target untuk tiap orang, lalu urutkan.
> Dari {{0}}% ke {{1}}%. Untuk tahu tegurannya berpengaruh, bandingkan dengan orang yang sama buruknya tapi tidak ditegur.

@@ Hari yang tidak ada
Di sheet **Penjualan** (latihan-penjualan.xlsx), cari tanggal antara 1 Januari dan 31 Oktober 2026 yang **tidak punya nota sama sekali**.
? Banyak tanggal tanpa nota | angka:0 | len(pd.date_range('2026-01-01','2026-10-31').difference(J.Tanggal.dt.normalize().unique())) | hari
? Di antaranya, yang bukan hari Minggu | angka:0 | (pd.date_range('2026-01-01','2026-10-31').difference(J.Tanggal.dt.normalize().unique()).dayofweek!=6).sum() | hari
? Kesimpulan yang paling masuk akal | pilih | Semua toko tutup di hari Minggu, sisanya perlu ditanyakan | Datanya rusak dan tidak bisa dipakai;Tidak ada pembeli yang datang di hari Minggu;Pencatatannya mati tiap minggu
! Bandingkan dengan daftar tanggal yang lengkap di sheet Kalender. COUNTIFS per tanggal, lalu cari yang nol.
> {{0}} hari tanpa nota, dan hanya {{1}} yang bukan Minggu. Rata-rata per hari harus dibagi dengan hari buka, bukan dengan hari kalender.

@@ Seberapa aneh hari ini
Pesanan selama 11 hari: 142, 150, 139, 147, 144, 96, 151, 145, 148, 141, 146.
? Median | angka:0 | 145 |
? Selisih yang biasa (median selisih mutlak) | angka:0 | float(np.median(np.abs(np.array([142,150,139,147,144,96,151,145,148,141,146])-145))) |
? Skor hari dengan 96 pesanan | angka:1 | (96-145)/(1.4826*float(np.median(np.abs(np.array([142,150,139,147,144,96,151,145,148,141,146])-145)))) |
! Skor = (nilai − median) ÷ (1,4826 × selisih yang biasa). Yang di bawah median skornya minus.
> Median {{0}}, selisih biasa {{1}}, skornya {{2}}. Jauh di bawah −4, jadi hari itu pantas ditelusuri.

@@ Uji kecil yang terburu-buru
Dari 1.200 orang yang menerima pesan A, 84 membeli. Dari 1.200 orang yang menerima pesan B, 104 membeli.
? Selisih | angka:2 | 100*(104-84)/1200 | poin
? Batas bawah selang 95% | angka:2~0.05 | 100*(20/1200-1.96*((84/1200*(1-84/1200)+104/1200*(1-104/1200))/1200)**.5) | poin
? Yang kamu laporkan | pilih | Belum bisa disimpulkan, uji diteruskan sampai jumlah yang direncanakan | B menang, kirim ke semua orang;A dan B sama;Ulangi dengan orang yang lebih sedikit
! Galat baku = √(pA(1−pA)/nA + pB(1−pB)/nB). Batas bawah bisa minus.
> Selisih {{0}} poin, tapi batas bawahnya {{1}}. Selangnya melewati nol.

@@ Nilai sebuah pilihan
Pesan B menambah pembeli 1,5 poin (batas bawah 0,4 poin). Akan dikirim ke 20.000 orang dengan biaya Rp400 per pesan. Laba per pembeli Rp60.000.
? Laba bersih memakai 1,5 poin | angka:1 | 20000*.015*60000/1e6-8 | juta rupiah
? Laba bersih memakai batas bawah | angka:1 | 20000*.004*60000/1e6-8 | juta rupiah
? Tambahan pembeli supaya impas | angka:2 | 100*8e6/60000/20000 | poin
! Laba = orang × tambahan × laba per pembeli − biaya kirim. Kalau rugi, tulis minus.
> Perkiraannya untung Rp{{0}} juta, tapi batas bawahnya Rp{{1}} juta. Impas di {{2}} poin. Kirim dulu ke yang paling mungkin membeli.

@@ Kalimat pertama
Analisismu menemukan: pembatalan pesanan luar Jawa naik dari 4% ke 16% sejak ongkir dinaikkan September, dan hilang sekitar Rp60 juta dalam tiga bulan.
? Kalimat pembuka terbaik untuk direksi | pilih | Kembalikan ongkir luar Jawa ke tarif Agustus untuk belanja di atas Rp200.000, mulai minggu depan | Kami telah menganalisis 25.511 pesanan dengan SQL dan Excel;Pembatalan adalah masalah yang penting bagi semua toko online;Terdapat beberapa temuan menarik mengenai pembatalan
? Ukuran keberhasilannya | pilih | Pembatalan luar Jawa turun di bawah 7% dalam enam minggu | Direksi menyetujui usulannya;Semua orang membaca laporannya;Ongkirnya turun
? Yang jujur ditambahkan di akhir | pilih | Alasan pembatalan belum pernah ditanyakan langsung ke pembeli | Semua data sudah pasti benar;Analisis ini tidak perlu diperiksa lagi;Kami sangat yakin
! Keputusan dulu, bukti kemudian. Sertakan ukuran berhasil dan yang belum diketahui.
> Pembaca yang hanya membaca satu kalimat tetap tahu apa yang diminta darinya.
