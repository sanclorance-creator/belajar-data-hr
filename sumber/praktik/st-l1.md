Pakai [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx). Untuk soal karyawan aktif, saring dulu Status = Aktif dan salin ke sheet baru. Beberapa soal membawa angkanya sendiri. Boleh dikerjakan di Excel, Python, atau JASP.

@@ Gaji yang biasa
Untuk karyawan **aktif**, kolom Gaji_Pokok.
? Rata-rata | angka:0~1 | AK.Gaji_Pokok.mean() | rupiah
? Median | angka:0~1 | AK.Gaji_Pokok.median() | rupiah
? Persentil ke-90 | angka:0~1 | AK.Gaji_Pokok.quantile(.9) | rupiah
! AVERAGE, MEDIAN, dan PERCENTILE.INC(rentang,0.9).
> Rata-rata Rp{{0}}, median Rp{{1}}. Sembilan dari sepuluh orang bergaji di bawah Rp{{2}}. Kalau ditanya "gaji di sini biasanya berapa?", jawab dengan median.

@@ Mana yang lebih beragam
Masih karyawan aktif. Hitung koefisien variasi (SD sampel ÷ rata-rata) untuk **Gaji_Pokok** dan **Jam_Pelatihan_2026**.
? Koefisien variasi gaji | angka:1 | 100*AK.Gaji_Pokok.std()/AK.Gaji_Pokok.mean() | %
? Koefisien variasi jam pelatihan | angka:1 | 100*AK.Jam_Pelatihan_2026.std()/AK.Jam_Pelatihan_2026.mean() | %
? Yang lebih beragam dibanding rata-ratanya | pilih | Jam pelatihan | Gaji;Sama saja;Tidak bisa dibandingkan
! STDEV.S dibagi AVERAGE.
> Gaji {{0}}%, jam pelatihan {{1}}%. Dibanding rata-ratanya, {{2}} sedikit lebih beragam, walaupun SD-nya hanya beberapa jam dan SD gajinya jutaan rupiah.

@@ Rata-rata dari rata-rata
Tiga cabang melaporkan nilai kepuasan: Karawang 4,6 dari 40 orang, Bekasi 3,9 dari 310 orang, Bandung 4,2 dari 150 orang.
? Rata-rata semua responden | angka:2 | (4.6*40+3.9*310+4.2*150)/500 |
? Kalau ketiga angka langsung dirata-ratakan | angka:2 | (4.6+3.9+4.2)/3 |
? Yang benar untuk laporan perusahaan | pilih | Yang pertama, karena tiap orang berbobot sama | Yang kedua, karena tiap cabang berbobot sama;Keduanya sama benarnya;Yang lebih besar, supaya terlihat baik
! Kalikan tiap rata-rata dengan banyak orangnya, jumlahkan, lalu bagi dengan jumlah semua orang.
> Yang benar {{0}}. Cara cepatnya menghasilkan {{1}}, terlalu tinggi karena cabang kecil yang nilainya bagus dianggap sebesar Bekasi.

@@ Dua peluang yang sering tertukar
Pakai **semua** karyawan, aktif dan keluar.
? Peluang seseorang keluar kalau ia di Sales | angka:1 | 100*(K[K.Departemen=='Sales'].Status=='Keluar').mean() | %
? Peluang seseorang dari Sales kalau ia sudah keluar | angka:1 | 100*(K[K.Status=='Keluar'].Departemen=='Sales').mean() | %
? Peluang keluar untuk semua karyawan | angka:1 | 100*(K.Status=='Keluar').mean() | %
! Penyebut pertama: semua orang Sales. Penyebut kedua: semua yang keluar.
> {{0}}% dari orang Sales sudah keluar, jauh di atas rata-rata {{2}}%. Tapi dari semua yang keluar, hanya {{1}}% berasal dari Sales. Judul berita yang menukar keduanya akan menyesatkan.

@@ Pelamar yang lolos
Biasanya 25% pelamar lolos psikotes. Dari 40 pelamar kampus A, 17 lolos.
? Yang diharapkan lolos | angka:0 | 10 | orang
? Peluang 17 atau lebih lolos kalau peluang tiap orang 25% | angka:1 | 100*(1-sum(BINOM(k,40,.25) for k in range(17))) | %
? Kesimpulannya | pilih | Sulit disebut kebetulan, pantas dicari sebabnya | Kebetulan biasa, tidak perlu dilihat lagi;Terbukti lulusan kampus A lebih pintar;Tes psikotesnya bocor
! `=1-BINOM.DIST(16,40,25%,TRUE)`.
> Harapannya {{0}} orang, dan peluang sebanyak itu hanya {{1}}%. Jadi ada sesuatu. Tapi belum tentu soal kepintaran: mungkin kampus itu punya kursus persiapan, atau yang melamar hanya yang terbaik.

@@ Janji ke pembeli
Lama pengiriman mendekati normal dengan rata-rata 70 jam dan SD 10 jam.
? Peluang paket tiba dalam 80 jam atau kurang | angka:1~0.3 | 100*PHI(1) | %
? Janji waktu supaya 95% paket tepat waktu | angka:0~0.6 | 70+1.6449*10 | jam
? Sebuah paket tiba dalam 104 jam. Skor z-nya | angka:1 | 3.4 |
! NORM.DIST(80,70,10,TRUE) dan NORM.INV(0.95,70,10).
> {{0}}% tiba dalam 80 jam. Janjikan {{1}} jam, bukan 70. Paket 104 jam punya skor z {{2}}, jadi pantas dilacak satu per satu.

@@ Seberapa pasti rata-ratanya
Hitung selang kepercayaan 95% untuk rata-rata **Skor_Engagement** karyawan aktif.
? Batas bawah | angka:2 | AK.Skor_Engagement.mean()-__import__('scipy.stats',fromlist=['t']).t.ppf(.975,AK.Skor_Engagement.count()-1)*AK.Skor_Engagement.sem() |
? Batas atas | angka:2 | AK.Skor_Engagement.mean()+__import__('scipy.stats',fromlist=['t']).t.ppf(.975,AK.Skor_Engagement.count()-1)*AK.Skor_Engagement.sem() |
! CONFIDENCE.T(0.05, simpangan baku, jumlah data) memberi jaraknya dari rata-rata ke tiap batas.
> Rata-rata dikurangi dan ditambah `=CONFIDENCE.T(0.05,STDEV.S(...),COUNT(...))` memberi {{0}} sampai {{1}}. Kalau target perusahaan jatuh di dalam selang ini, kamu belum bisa bilang targetnya tercapai atau tidak.

@@ Merancang survei
Perusahaan dengan 1.500 karyawan ingin tahu berapa persen yang puas, dengan margin 5%. Biasanya 60% yang diundang akan menjawab.
? Responden yang dibutuhkan, rumus Slovin | angka:0~1 | math.ceil(1500/(1+1500*.0025)) | orang
? Undangan yang dikirim | angka:0~3 | math.ceil(1500/(1+1500*.0025)/.6) | orang
? Cara memilih yang diundang | pilih | Diundi dari daftar seluruh karyawan | Yang datang ke acara perusahaan;Semua yang mengisi tautan di grup;Karyawan yang direkomendasikan manajernya
! n = N ÷ (1 + N × e²). Lalu bagi dengan tingkat jawabannya.
> {{0}} responden, jadi {{1}} undangan. Tiga cara lain menghasilkan jawaban dari orang-orang tertentu saja, dan menambah jumlahnya tidak akan memperbaikinya.
