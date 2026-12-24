Level Senior. Pakai [latihan-hr-lanjutan.xlsx](latihan/latihan-hr-lanjutan.xlsx) sheet **Rencana_Orang** dan [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx). Beberapa soal adalah keputusan. Pilih yang bisa kamu pertanggungjawabkan di depan direksi.

@@ Orang yang benar-benar perlu direkrut
Tim Layanan Pelanggan berisi 24 orang. Target akhir 2027 adalah 30 orang, dan turnover-nya diperkirakan 25% setahun.
? Diperkirakan pergi (dari 24 orang, dibulatkan) | angka:0 | round(24*.25) | orang
? Perlu direkrut | angka:0 | 30-24+round(24*.25) | orang
? Biaya merekrutnya kalau Rp6.500.000 per orang | angka:0 | (30-24+round(24*.25))*6.5e6 | rupiah
! Selisih target saja belum cukup. Yang pergi juga harus diganti.
> Yang pergi {{0}}, jadi yang direkrut {{1}}, bukan 6. Biayanya Rp{{2}}. Perencanaan yang lupa menghitung yang pergi hampir selalu kehabisan anggaran di pertengahan tahun.

@@ Menghitung orang dari jam kerja
Satu keluhan pelanggan diselesaikan rata-rata dalam 14 menit. Tahun depan diperkirakan ada 62.000 keluhan. Hari kerja 240, dikurangi 12 hari cuti dan 5 hari sakit, 8 jam sehari dengan 75% waktu efektif.
? Jam kerja efektif satu orang setahun | angka:0 | (240-17)*6 | jam
? Jam yang dibutuhkan | angka:0~1 | 62000*14/60 | jam
? Orang yang dibutuhkan, dibulatkan ke atas | angka:0 | math.ceil(62000*14/60/((240-17)*6)) | orang
? Kalau satu perbaikan memangkas waktunya jadi 11 menit | angka:0 | math.ceil(62000*11/60/((240-17)*6)) | orang
! Kalikan jumlah keluhan dengan menitnya, ubah ke jam, lalu bagi dengan jam efektif satu orang.
> Satu orang punya {{0}} jam efektif. Kebutuhannya {{1}} jam atau {{2}} orang. Memangkas tiga menit menurunkannya jadi {{3}} orang. Sebelum meminta orang baru, tanyakan dulu apa yang membuat pekerjaannya lama.

@@ Anggaran gaji tahun depan
Di sheet **Rencana_Orang**, kenaikan gaji 2027 semula 6%. Direksi minta diturunkan jadi 4%. Untuk tiap departemen, biaya gaji 2027 = (orang sekarang x 12 + tambahan orang x bulan terisi) x rata-rata gaji x (1 + kenaikan) x (1 + beban di luar gaji), dengan tambahan orang = target dikurangi orang sekarang.
? Biaya gaji Sales dengan kenaikan 4% | angka:0~100 | (28*12+7*6)*9.7e6*1.04*1.23 | rupiah
? Hemat di Sales dibanding kenaikan 6% | angka:0~100 | (28*12+7*6)*9.7e6*.02*1.23 | rupiah
? Kalau penurunan itu membuat 2 orang Sales lebih banyak pergi, dengan biaya Rp33.200.000 per orang | pilih | Penghematannya tinggal sekitar seperempat | Penghematannya habis;Penghematannya tinggal sekitar separuh;Tidak ada pengaruhnya
! Cocokkan dulu rumusmu dengan angka 6% yang sudah ada di sheet: Sales Rp4.780.513.080.
> Dengan 4% biayanya Rp{{0}}, hemat Rp{{1}}. Dikurangi dua orang yang pergi (Rp66.400.000), sisanya sekitar Rp23,8 juta.

@@ Atasan dan bawahan
Dari sheet **Karyawan** yang aktif, hitung staf per atasan (Supervisor + Manager) untuk tiap departemen.
? Departemen dengan rentang paling sempit | teks | (lambda g:(g['Staff']/(g['Supervisor']+g.get('Manager',0))).idxmin())(pd.crosstab(AK.Departemen,AK.Level))
? Rentangnya | angka:1 | (lambda g:(g['Staff']/(g['Supervisor']+g.get('Manager',0))).min())(pd.crosstab(AK.Departemen,AK.Level)) | staf per atasan
? Kalau departemen itu ingin rentang 5, cukup berapa atasan (dibulatkan ke atas) | angka:0 | (lambda g:math.ceil(g.loc[(g['Staff']/(g['Supervisor']+g.get('Manager',0))).idxmin(),'Staff']/5))(pd.crosstab(AK.Departemen,AK.Level)) | orang
! PivotTable dengan departemen di baris dan level di kolom, lalu bagi staf dengan jumlah dua level di atasnya.
> {{0}} paling sempit, hanya {{1}} staf per atasan. Dengan rentang 5 cukup {{2}} atasan. Jangan langsung memotong jabatan. Kemungkinan besar sebagian supervisor di sana dinaikkan supaya gajinya naik, dan yang dibutuhkan adalah jalur keahlian.

@@ Mengumumkan perubahan
Perusahaan akan menggabungkan dua tim bulan depan. Belum ada yang tahu.
? Yang disampaikan lebih dulu | pilih | Alasannya, dampaknya bagi tiap orang, dan apa yang belum diputuskan | Struktur baru dalam bentuk bagan;Daftar jabatan yang dihapus;Kata-kata penyemangat
? Siapa yang diberi tahu paling awal | pilih | Atasan langsung kedua tim, supaya siap menjawab pertanyaan | Semua orang lewat email malam hari;Media sosial perusahaan;Hanya direksi sampai hari pelaksanaan
? Ukuran yang menunjukkan perubahannya jadi | pilih | Waktu penyelesaian pekerjaan lintas tim sebelum dan sesudah | Jumlah peserta rapat pengumuman;Jumlah poster yang dipasang;Jumlah email yang terkirim
! Orang menolak perubahan yang tidak dijelaskan akibatnya untuk dirinya.
> Mulai dari alasan dan dampaknya, dan jujur soal yang belum diputuskan. Atasan langsung adalah orang pertama yang ditanya, jadi ia harus tahu lebih dulu. Ukur hasil kerjanya, bukan keramaian acaranya.

@@ Risiko kursi penting
Lima jabatan kunci dinilai: kemungkinan kosong (1 sampai 5) dan dampaknya (1 sampai 5).

| Jabatan | Kemungkinan | Dampak | Pengganti siap |
|---|---|---|---|
| Manajer Gudang | 4 | 4 | tidak ada |
| Kepala IT | 2 | 5 | 1 orang |
| Manajer Keuangan | 3 | 5 | tidak ada |
| Supervisor Sales | 5 | 2 | 3 orang |
| Kepala Marketing | 3 | 3 | 1 orang |

? Skor risiko tertinggi (kemungkinan x dampak) | angka:0 | 16 |
? Jabatan yang digarap lebih dulu | pilih | Manajer Gudang | Kepala IT;Supervisor Sales;Kepala Marketing;Manajer Keuangan
? Jabatan tanpa pengganti | angka:0 | 2 | jabatan
! Kalikan dua nilainya, lalu lihat kolom penggantinya.
> Skor tertinggi {{0}} dan tanpa pengganti, jadi {{1}} didahulukan. Manajer Keuangan menyusul dengan skor 15. Supervisor Sales sering kosong, tapi ada tiga orang siap, jadi bukan keadaan darurat.

@@ Kartu nilai HR
Hitung tiga angka untuk kartu nilai HR 2026 dari data latihan.
? Turnover perusahaan 2026 | angka:1 | turnover(K) | %
? Rata-rata hari dari melamar sampai ditawari | angka:1 | (R.Tgl_Offer-R.Tgl_Melamar).dt.days.mean() | hari
? Rata-rata jam pelatihan per karyawan aktif | angka:1 | AK.Jam_Pelatihan_2026.mean() | jam
! Turnover memakai rata-rata headcount awal tahun dan sekarang. Dua angka lainnya cukup dengan rata-rata biasa.
> Turnover {{0}}%, perekrutan {{1}} hari, dan pelatihan {{2}} jam per orang. Tiap angka butuh pembanding (tahun lalu atau target) dan satu kalimat arti. Tanpa itu, kartu nilai hanya hiasan dinding.

@@ Cerita untuk wawancara
Pewawancara bertanya: "Ceritakan pengalamanmu memakai data untuk memecahkan masalah." Pilih isi terbaik untuk tiap bagian STAR.
? Situasi | pilih | Turnover Sales 40%, sedangkan departemen lain sekitar 5 sampai 15% | Saya sangat menyukai data;Perusahaan sedang banyak masalah;Saat itu saya mahasiswa yang rajin
? Tindakan | pilih | Saya menggabungkan data keluar, survei, dan masa kerja, lalu menemukan masalahnya ada di umpan balik atasan | Kami bekerja sama dengan sangat baik;Saya membuat banyak grafik berwarna;Saya mempelajari Excel, SQL, dan Python
? Hasil, padahal ini proyek latihan | pilih | Menyebut temuannya dan jujur bahwa ini data latihan, lalu apa langkah berikutnya kalau datanya nyata | Mengaku turnover turun 50%;Mengatakan hasilnya rahasia;Melewati bagian hasil
! Angka yang spesifik lebih kuat daripada kata sifat. Kejujuran tentang data latihan tidak mengurangi nilaimu.
> Pewawancara yang berpengalaman akan menanyakan detail. Cerita yang jujur tahan ditanya sampai lapisan ketiga, cerita yang dikarang biasanya runtuh di pertanyaan kedua.
