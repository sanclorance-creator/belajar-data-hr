Sebagian soal memakai [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx), sisanya kasus yang dihitung sendiri. Aturan kerja mengikuti UU Nomor 27 Tahun 2026 seperti di modul Gaji & aturan kerja.

@@ Penilai yang murah hati
Dari karyawan **aktif**, hitung persen yang mendapat **Rating_Kinerja 4 atau 5** di tiap departemen. Departemen mana yang paling murah hati, dan mana yang paling pelit?
? Paling murah hati | teks | AK.groupby('Departemen').Rating_Kinerja.apply(lambda s:(s>=4).mean()).idxmax()
? Persennya | angka:1 | 100*AK.groupby('Departemen').Rating_Kinerja.apply(lambda s:(s>=4).mean()).max() | %
? Paling pelit | teks | AK.groupby('Departemen').Rating_Kinerja.apply(lambda s:(s>=4).mean()).idxmin()
! PivotTable: departemen di baris, rating di kolom, tampilkan sebagai persentase baris.
> {{0}} memberi {{1}}% orangnya nilai 4 atau 5, sedangkan {{2}} paling sedikit. Sebelum menyebutnya bias, periksa hasil kerjanya. Bisa saja departemen itu memang sedang bagus. Kalibrasi antar atasan dibuat untuk membicarakan hal ini dengan bukti.

@@ Posisi gaji di dalam rentang
Rentang gaji Analis Data: minimum Rp8.000.000, titik tengah Rp10.000.000, maksimum Rp12.000.000. Rara bergaji Rp8.700.000.
? Compa-ratio Rara | angka:2 | 8.7/10 |
? Penetrasi rentangnya | angka:1 | 100*(8.7-8)/(12-8) | %
? Gaji baru kalau ia dinaikkan sampai compa-ratio 0,95 | angka:0 | .95*10e6 | rupiah
! Compa-ratio = gaji dibagi titik tengah. Penetrasi = jarak dari minimum dibagi lebar rentang.
> Compa-ratio {{0}} dan penetrasi {{1}}%. Untuk mencapai 0,95 gajinya jadi Rp{{2}}, naik 9,2%. Compa-ratio di bawah 0,9 wajar untuk orang baru, tapi berbahaya kalau orangnya sudah mahir dan mudah dibajak.

@@ Kontrak yang diperpanjang
Bagas dikontrak 1 Desember 2026 selama 2 tahun. Perusahaan ingin memperpanjang selama mungkin.
? Total masa kontrak paling lama | angka:0 | 4 | tahun
? Uang kompensasi saat kontrak pertama (24 bulan) berakhir, upahnya Rp5.800.000 | angka:0 | 24/12*5.8e6 | rupiah
? Kalau ia berhenti sendiri di bulan ke-15, kompensasinya | angka:0 | 15/12*5.8e6 | rupiah
? Batas akhir pemberitahuan perpanjangan | pilih | 7 hari sebelum kontrak berakhir | Pada hari kontrak berakhir;30 hari setelah kontrak berakhir;Tidak perlu diberitahukan
! Kontrak pertama paling lama 2 tahun, dengan dua kali perpanjangan yang masing-masing paling lama 1 tahun. Kompensasi = masa kerja / 12 x upah sebulan.
> Totalnya {{0}} tahun, bukan 5 seperti aturan lama. Kompensasi 24 bulan Rp{{1}}, dan 15 bulan Rp{{2}}. Uang ini tetap dibayar meskipun kontraknya diperpanjang, jadi masukkan ke anggaran sejak awal.

@@ Lembur akhir pekan
Upah pokok Yusuf Rp5.700.000 dan tunjangan tetapnya Rp525.000. Minggu ini ia lembur 3 jam di hari Rabu dan 9 jam di hari Sabtu (libur, pola 5 hari kerja).
? Upah sejam | angka:0~1 | 6225000/173 | rupiah
? Jumlah pengali | angka:1 | (1.5+2*2)+lembur_libur(9) |
? Upah lembur minggu ini | angka:0~3 | 6225000/173*((1.5+2*2)+lembur_libur(9)) | rupiah
! Hari kerja: jam pertama 1,5 lalu 2. Hari libur: 2 untuk delapan jam pertama, lalu 3 untuk jam ke-9.
> Upah sejamnya Rp{{0}} dan jumlah pengalinya {{1}}, jadi lemburnya Rp{{2}}. Periksa juga batasnya: total 12 jam seminggu masih di bawah 18 jam.

@@ THR yang belum setahun
Hari raya jatuh pada 10 Maret 2027. Hitung THR untuk dua orang ini, memakai bulan penuh.

| Nama | Masuk | Upah pokok + tunjangan tetap |
|---|---|---|
| Teguh | 15 Agustus 2026 | Rp7.200.000 |
| Maya | 2 Februari 2025 | Rp8.350.000 |

? THR Teguh | angka:0~1 | 6/12*7.2e6 | rupiah
? THR Maya | angka:0 | 8.35e6 | rupiah
? Dibayar paling lambat | teks | '2027-03-03' | 3 Maret 2027;3/3/2027;03/03/2027;03-03-2027
! Dari 15 Agustus ke 10 Maret, hitung bulan penuhnya dengan DATEDIF. Tanggal bayarnya tujuh hari sebelum hari raya.
> Teguh baru enam bulan penuh (bulan ketujuh genap tanggal 15 Maret), jadi Rp{{0}}. Maya sudah lebih dari setahun, jadi satu bulan upah, Rp{{1}}. Batas bayarnya {{2}}. Buat pengingat sebulan sebelumnya, karena uangnya harus disiapkan bagian keuangan.

@@ Kapan pesangon dibayar dua kali
Pak Hendra pensiun setelah bekerja **11 tahun 4 bulan** dengan upah Rp9.500.000.
? Pengali pesangon (sudah dikali faktor pensiun) | angka:0 | pesangon(11)*2 | bulan upah
? Pengali uang penghargaan masa kerja | angka:0 | upmk(11) | bulan upah
? Jumlah keduanya | angka:0 | (pesangon(11)*2+upmk(11))*9.5e6 | rupiah
! Masa kerja 8 tahun ke atas mendapat 9 bulan. Faktor untuk pensiun: pesangon 2 kali, penghargaan 1 kali.
> Pesangon 9 x 2 = {{0}} bulan, penghargaan {{1}} bulan, jumlahnya Rp{{2}}, belum termasuk penggantian hak. Angka sebesar ini tidak boleh jadi kejutan, karena tanggal pensiun sudah diketahui bertahun-tahun sebelumnya.

@@ eNPS dan yang tersembunyi
Dari sheet **Survei**, hitung eNPS perusahaan dan eNPS departemen **Sales**.
? eNPS perusahaan | angka:0 | 100*((S.eNPS_0_10>=9).mean()-(S.eNPS_0_10<=6).mean()) |
? eNPS Sales | angka:0 | (lambda s:100*((s.eNPS_0_10>=9).mean()-(s.eNPS_0_10<=6).mean()))(S[S.Departemen=='Sales']) |
? Kelompok dengan 3 responden sebaiknya | pilih | Digabung atau tidak dilaporkan | Dilaporkan dengan nama;Dilaporkan tanpa nama;Dikirim ke atasannya saja
! Persen yang menjawab 9 atau 10, dikurangi persen yang menjawab 0 sampai 6. Yang 7 dan 8 tetap ikut di pembagi.
> Perusahaan {{0}}, Sales {{1}}. Angka tunggal seperti ini hanya memberi tahu ada masalah, bukan apa masalahnya. Untuk kelompok kecil: {{2}}, karena orang akan mudah menebak siapa menjawab apa, dan survei berikutnya tidak ada yang jujur.

@@ Pelanggaran di gudang
Seorang staf gudang tiga kali terlambat dalam sebulan. Ia belum pernah mendapat surat peringatan.
? Langkah pertama yang tepat | pilih | Bicara berdua dan mencari tahu penyebabnya, lalu mencatatnya | Langsung memecatnya;Memotong gajinya tanpa aturan tertulis;Mengumumkan namanya di papan
? Cara menyampaikan umpan balik dengan model SBI | pilih | "Tanggal 3, 9, dan 17 kamu datang pukul 08.40. Dua truk tertahan karena belum ada yang membuka gudang." | "Kamu memang pemalas.";"Kinerjamu mengecewakan belakangan ini.";"Orang-orang sudah capek dengan kelakuanmu."
? Kalau setelah peringatan 1 sampai 3 tetap berulang dan akhirnya PHK, faktor pesangonnya | pilih | 1 kali | 2 kali;Setengah kali;Tidak dapat pesangon
! SBI: situasi, perilaku yang terlihat, lalu dampaknya. Tidak ada label untuk orangnya.
> Cari sebabnya dulu: bisa jadi jadwal busnya berubah. Umpan balik yang baik menyebut tanggal, perilaku, dan akibatnya, sehingga tidak bisa dibantah dan tidak menyakiti. PHK setelah surat peringatan tetap membawa pesangon {{2}}.
