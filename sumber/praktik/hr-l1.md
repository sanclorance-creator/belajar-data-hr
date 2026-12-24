Pakai [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx), sheet **Rekrutmen** dan **Karyawan**, ditambah beberapa kasus yang cukup dihitung dengan kalkulator. Anggap hari ini 1 Desember 2026.

@@ Kandidat gugur di mana
Dari semua pelamar di sheet Rekrutmen, berapa yang **mencapai** Interview HR, dan di perpindahan tahap mana persentase yang gugur paling besar?
? Mencapai Interview HR | angka:0 | (R.ke>=3).sum() | orang
? Lolos dari screening CV ke psikotes | angka:1 | 100*(R.ke>=2).sum()/len(R) | %
? Perpindahan yang paling banyak menggugurkan (menurut persen) | pilih | Interview User ke Offering | Screening CV ke Psikotes;Psikotes ke Interview HR;Interview HR ke Interview User
! Tahap_Terakhir adalah tahap terjauh yang dicapai. Orang yang sampai Offering berarti juga melewati semua tahap sebelumnya.
> Ubah nama tahap jadi nomor dengan MATCH, lalu hitung yang nomornya minimal 3: {{0}} orang. Dari screening lolos {{1}}%. Perpindahan yang paling ketat adalah {{2}}. Kalau di situ banyak yang gugur, tanyakan apakah atasan peminta karyawan dan HR punya gambaran yang sama tentang orang yang dicari.

@@ Tawaran yang diterima
Berapa orang yang mendapat tawaran (punya Tgl_Offer), dan berapa persen yang akhirnya **Diterima**?
? Mendapat tawaran | angka:0 | R.Tgl_Offer.notna().sum() | orang
? Tingkat penerimaan tawaran | angka:1 | 100*(R.Status_Akhir=='Diterima').sum()/R.Tgl_Offer.notna().sum() | %
! Offer acceptance rate dibagi dengan jumlah tawaran, bukan jumlah pelamar.
> Dari {{0}} tawaran, {{1}}% diterima. Kalau angkanya rendah, penyebabnya biasanya gaji yang baru disebut di akhir, atau prosesnya terlalu lama sehingga kandidat sudah menerima tempat lain.

@@ Biaya satu karyawan baru
Selama 2026 perusahaan mengeluarkan Rp48.000.000 untuk iklan lowongan, Rp36.500.000 untuk alat psikotes, dan Rp65.000.000 untuk gaji perekrut yang dipakai untuk merekrut. Bagi dengan jumlah yang Diterima di sheet Rekrutmen.
? Biaya per orang yang direkrut | angka:0~1 | (48e6+36.5e6+65e6)/(R.Status_Akhir=='Diterima').sum() | rupiah
? Kalau 6 orang lagi diterima dari pelamar yang sama, dengan tambahan biaya Rp5.000.000 | angka:0~1 | (48e6+36.5e6+65e6+5e6)/((R.Status_Akhir=='Diterima').sum()+6) | rupiah
! Cost per hire adalah total biaya dibagi jumlah yang direkrut.
> Sekarang Rp{{0}} per orang, dan turun jadi Rp{{1}} kalau enam lagi diterima. Sebagian besar biayanya tetap, jadi mengolah pelamar lama lebih hemat daripada memasang iklan baru.

@@ Bertahan atau pergi cepat
Quality of hire bisa dilihat dari siapa yang masih bertahan setelah setahun. Dari sheet **Karyawan**, ambil yang masuk sepanjang **2024**. Berapa orang, dan berapa persen yang bekerja **minimal satu tahun penuh**?
? Masuk 2024 | angka:0 | len(K[K.Tanggal_Masuk.dt.year==2024]) | orang
? Bertahan minimal satu tahun | angka:1 | (lambda k:100*(k.Tanggal_Keluar.isna()|(k.Tanggal_Keluar>=k.Tanggal_Masuk+pd.DateOffset(years=1))).mean())(K[K.Tanggal_Masuk.dt.year==2024]) | %
! Yang masih aktif pasti sudah lewat setahun, karena masuknya paling lambat Desember 2024. Untuk yang keluar, hitung DATEDIF dari masuk ke keluar.
> Ada {{0}} orang dan {{1}}% bertahan minimal setahun. Memakai angkatan 2025 untuk soal ini akan keliru, karena sebagian belum genap setahun bekerja.

@@ Skor wawancara terstruktur
Tiga kompetensi dinilai 1 sampai 5 dengan bobot: Analisis 40%, Komunikasi 35%, Ketelitian 25%.

| Kandidat | Analisis | Komunikasi | Ketelitian |
|---|---|---|---|
| Dina | 4 | 3 | 5 |
| Fajar | 5 | 3 | 3 |
| Sinta | 3 | 5 | 4 |

? Skor Dina | angka:2 | .4*4+.35*3+.25*5 |
? Skor tertinggi | pilih | Sinta | Dina;Fajar
? Skor tertinggi kalau bobot Analisis dan Komunikasi ditukar | angka:2 | max(.35*4+.4*3+.25*5,.35*5+.4*3+.25*3,.35*3+.4*5+.25*4) |
! Kalikan tiap nilai dengan bobotnya, lalu jumlahkan. SUMPRODUCT mengerjakannya dalam satu rumus.
> Dina {{0}}, dan {{1}} tertinggi. Setelah bobot ditukar pun pemenangnya sama dengan skor {{2}}, jadi keputusannya tidak bergantung pada bobot yang diperdebatkan. Tetapkan bobot **sebelum** wawancara. Kalau sesudahnya, bobot akan diatur supaya favorit seseorang menang.

@@ Dampak pelatihan yang sebenarnya
Dua puluh orang ikut pelatihan. Kesalahan input mereka turun dari 24 jadi 15 per minggu. Pada periode yang sama, tim lain yang tidak ikut turun dari 22 jadi 19.
? Penurunan yang pantas diakui karena pelatihan | angka:0 | (24-15)-(22-19) | kesalahan per minggu
? Kalau satu kesalahan menghabiskan Rp35.000 dan setahun 48 minggu kerja, hematnya | angka:0 | ((24-15)-(22-19))*35000*48 | rupiah
? Biaya pelatihan Rp6.000.000. Hasil bersih setahun dibagi biaya | angka:0 | 100*(((24-15)-(22-19))*35000*48-6e6)/6e6 | %
! Tim lain juga membaik tanpa pelatihan. Kurangi dulu penurunan yang akan terjadi juga.
> Yang diakui {{0}} kesalahan per minggu, bukan 9. Hematnya Rp{{1}} dan hasil bersihnya {{2}}% dari biaya. Mengaku 9 akan membuat laporanmu lebih indah selama satu hari, sampai ada yang bertanya soal tim lain.

@@ Siapa yang boleh
Kamu lulusan S1 Psikologi, bukan psikolog, dan bekerja sebagai staf rekrutmen. Pilih tindakan yang tepat.
? Atasan memintamu menandatangani laporan hasil tes kepribadian | pilih | Menolak dan meminta psikolog berizin yang menandatangani | Menandatangani karena kamu lulusan psikologi;Menandatangani dengan catatan "tidak resmi";Menandatangani kalau atasan ikut tanda tangan
? Kandidat bertanya kenapa ia gugur di psikotes | pilih | Menyampaikan bahwa hasilnya belum sesuai kebutuhan posisi, tanpa membuka skor | Mengirimkan foto lembar jawabannya;Menyebut ia punya gangguan kepribadian;Tidak membalas sama sekali
? Manajer meminta kandidat perempuan ditanya rencana menikah | pilih | Menolak pertanyaannya dan menggantinya dengan pertanyaan tentang pekerjaan | Menanyakannya dengan nada bercanda;Menanyakannya hanya ke kandidat terakhir;Mencatatnya tanpa memberi tahu manajer
! Pikirkan izin praktik, kerahasiaan, dan apakah pertanyaannya berhubungan dengan pekerjaan.
> Tafsir tes psikologi adalah wewenang psikolog yang punya izin. Hasilnya rahasia, tapi kandidat tetap berhak mendapat jawaban yang sopan. Pertanyaan tentang rencana menikah tidak memprediksi kinerja dan membuka pintu diskriminasi.

@@ Rencana 90 hari
Karyawan baru mulai **Senin, 4 Januari 2027**. Kontraknya tetap (PKWTT) dengan masa percobaan 3 bulan. Kamu menyusun jadwal evaluasinya.
? Hari terakhir masa percobaan | teks | '2027-04-03' | 3 April 2027;3/4/2027;03/04/2027;03-04-2027;3 Apr 2027
? Upah penuhnya Rp6.400.000. Upah terendah yang boleh dibayar selama percobaan, kalau upah minimum setempat Rp5.100.000 | angka:0 | max(.75*6.4e6,5.1e6) | rupiah
? Apakah karyawan kontrak (PKWT) boleh diberi masa percobaan | pilih | Tidak boleh | Boleh, paling lama 1 bulan;Boleh, paling lama 3 bulan
! Tiga bulan dari 4 Januari berakhir sehari sebelum 4 April. Untuk upahnya ada dua batas sekaligus. Tulis tanggal seperti 2027-01-31.
> Masa percobaan berakhir {{0}}. Tujuh puluh lima persen dari upahnya Rp4.800.000, tapi tidak boleh di bawah upah minimum, jadi Rp{{1}}. Untuk kontrak: {{2}}. Kalau tetap ditulis, syarat percobaannya batal demi hukum.
