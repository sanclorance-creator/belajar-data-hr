"""Kurikulum: 10 petak yang berdiri sendiri. Satu-satunya tempat mengatur urutan belajar, nama, dan kemampuan.

Tiap petak punya batu, level, dan ujian sendiri. Petak alat dan HR punya empat level, petak lain dua level (Dasar dan Lanjut).
Jumlah modul tiap level boleh berbeda."""

LEVEL = ['Beginner', 'Junior', 'Intermediate', 'Senior']
LEVEL2 = ['Dasar', 'Lanjut']
KELOMPOK = [('alat', 'Alat', 'Yang dipakai untuk mengolah dan menampilkan data.'),
            ('dasar', 'Dasar analisis', 'Cara berpikirnya, apa pun alatnya.'),
            ('bisnis', 'Bidang bisnis', 'Tempat semuanya dipakai.')]
GRATIS = ('da', 'sq', 'py', 'hr')   # di situs jualan level pertamanya terbuka penuh; di petak lain hanya modul pertamanya
# keadaan batu saat berada di level itu; indeks 4 = semua level lulus
TAHAP = [('Bongkahan', 'Masih berkulit. Warnanya baru mengintip.'),
         ('Dipotong', 'Kulitnya mulai lepas, warnanya mulai kelihatan.'),
         ('Dibentuk', 'Sudah melengkung, tinggal menghaluskan.'),
         ('Digosok', 'Cahaya sudah tembus. Hampir jadi.'),
         ('Jadi cincin', 'Dipoles, diikat perak, siap dipakai.')]

JALUR = {
 'da': dict(kelompok='alat', rumah='excel', level=LEVEL, nama='Excel', batu='bacan', nama_batu='Bacan', asal='Halmahera Selatan, Maluku Utara',
   kekuatan='Membuat angka berantakan jadi jawaban.',
   desk='Dari sel pertama sampai model data, dashboard, dan peramalan.',
   posisi=['Merapikan data ke dalam tabel dan menjawab pertanyaan "berapa" dengan rumus.',
           'Menggabungkan tabel, membereskan data kotor, dan meringkas ribuan baris dengan PivotTable.',
           'Membuat dashboard satu halaman dan mengimpor data tanpa kerja ulang.',
           'Membangun model data, meramal, dan menghitung skenario.']),
 'sq': dict(kelompok='alat', rumah='sql', level=LEVEL, nama='SQL', batu='spiritus', nama_batu='Spiritus', asal='Baturaja, Sumatera Selatan',
   kekuatan='Bertanya langsung ke database.',
   desk='Semua query di materi ini bisa kamu jalankan dan ubah di halamannya, tanpa memasang apa pun.',
   posisi=['Mengambil, menyaring, dan meringkas data dari satu tabel.',
           'Menggabungkan beberapa tabel dan merancang tabel sendiri.',
           'Menulis query bertingkat, membandingkan antarwaktu, dan membaca kohort.',
           'Membuat query cepat, merancang model data, dan menjawab soal wawancara senior.']),
 'py': dict(kelompok='alat', rumah='python', level=LEVEL, nama='Python', batu='wonogiri', nama_batu='Fire Opal', asal='Wonogiri, Jawa Tengah',
   kekuatan='Kerja sekali, jalan berkali-kali.',
   desk='Mulai dari baris kode pertama sampai model prediksi dan aplikasi yang bisa dibuka orang lain.',
   posisi=['Menulis kode kecil, memahami pesan error, dan membuka data dengan pandas.',
           'Membersihkan, menggabungkan, dan menggambar data tanpa menyentuh Excel.',
           'Menarik data dari API dan database, dan membuat laporan yang jalan sendiri.',
           'Melatih model prediksi, menulis kode yang bisa dipercaya, dan merilis proyek akhir.']),
 'pb': dict(kelompok='alat', rumah='power-bi', level=LEVEL, nama='Power BI', batu='belimbing', nama_batu='Belimbing', asal='Nagan Raya, Aceh',
   kekuatan='Dashboard yang dibuka orang.',
   desk='Dari file CSV sampai dashboard yang cepat, aman, dan layak masuk portofolio. Semua angkanya bisa kamu cocokkan.',
   posisi=['Memuat data, membersihkannya, dan memilih visual yang tepat.', 'Menyusun model bintang, menulis measure, dan membuat laporan yang bisa ditelusuri.',
           'Menguasai CALCULATE, membandingkan waktu, dan merancang satu layar yang terbaca dalam lima detik.', 'Mempercepat model, mengatur siapa boleh melihat apa, dan menyelesaikan proyek portofolio.']),
 'st': dict(kelompok='dasar', rumah='statistik', level=LEVEL2, nama='Statistik', batu='kecubung', nama_batu='Kecubung', asal='Ketapang, Kalimantan Barat',
   kekuatan='Membedakan pola dari kebetulan.',
   desk='Rata-rata, peluang, sampel, dan uji hipotesis, dijelaskan lewat pertanyaan kantor. Rumusnya dikerjakan di Excel dan Python.',
   posisi=['Meringkas data dengan ukuran yang tepat dan menyebut seberapa pasti angkanya.', 'Menguji dugaan, membaca hubungan antarvariabel, dan merancang eksperimen A/B.']),
 'ed': dict(kelompok='dasar', rumah='eda', level=LEVEL2, nama='EDA', batu='kalimaya', nama_batu='Kalimaya', asal='Lebak, Banten',
   kekuatan='Mengenal data sebelum menyimpulkan.',
   desk='Exploratory data analysis: apa yang diperiksa lebih dulu, pola apa yang dicari, dan kapan harus curiga.',
   posisi=['Memeriksa file yang baru diterima dan membaca satu kolom sampai tuntas.', 'Membandingkan kelompok, menemukan keanehan, dan mengubah temuan jadi rekomendasi.']),
 'hr': dict(kelompok='bisnis', rumah='hr', level=LEVEL, nama='HR', batu='raflesia', nama_batu='Raflesia', asal='Bengkulu',
   kekuatan='Paham orang di balik datanya.',
   desk='Rekrutmen, kinerja, gaji, dan aturan kerja terbaru, sampai people analytics dan strategi.',
   posisi=['Paham siklus kerja HR, dari membuka lowongan sampai karyawan betah.',
           'Mengelola kinerja, gaji, aturan kerja, dan hubungan karyawan.',
           'Menganalisis jabatan, menghitung payroll, dan memecahkan kasus turnover dengan data.',
           'Merencanakan tenaga kerja, merancang organisasi, dan jadi mitra bisnis.']),
 'mk': dict(kelompok='bisnis', rumah='marketing', level=LEVEL2, nama='Marketing', batu='pancawarna', nama_batu='Pancawarna', asal='Garut, Jawa Barat',
   kekuatan='Tahu iklan mana yang membawa pembeli.',
   desk='Dari tayangan iklan sampai pelanggan yang kembali, memakai data toko online dua tahun.',
   posisi=['Membaca corong, biaya, dan nilai pelanggan tanpa tertipu angka yang terlihat bagus.', 'Mengelompokkan pelanggan, mengukur retensi, dan membagi anggaran iklan.']),
 'sl': dict(kelompok='bisnis', rumah='sales', level=LEVEL2, nama='Sales', batu='solar', nama_batu='Bio Solar', asal='Nagan Raya, Aceh',
   kekuatan='Menjelaskan kenapa penjualan naik atau turun.',
   desk='Produk, wilayah, target, pipeline, dan perkiraan bulan depan.',
   posisi=['Memecah penjualan jadi bagian yang bisa dijelaskan: pesanan, produk, wilayah, dan pembeli.', 'Menilai target dengan adil, membaca pipeline, dan meramal penjualan.']),
 'ku': dict(kelompok='bisnis', rumah='keuangan', level=LEVEL2, nama='Keuangan', batu='es', nama_batu='Kecubung Es', asal='Pontianak, Kalimantan Barat',
   kekuatan='Omzet naik belum tentu untung.',
   desk='Laba rugi, anggaran, arus kas, dan kelayakan, dibaca sebagai analis data. Bukan pengganti belajar akuntansi.',
   posisi=['Membaca laba rugi, menghitung titik impas, dan menjelaskan selisih anggaran.', 'Mengikuti uangnya sampai ke kas, memeriksa piutang, dan menilai sebuah rencana.']),
}

# jalur -> level -> [(slug, menit, judul, [kemampuan])]
MODUL = {
'da': [[
 ('da-02-excel-fondasi', 120, 'Fondasi Excel', ['Menyusun data jadi Excel Table yang rapi', 'Mengunci sel dengan tanda dolar secara tepat', 'Membaca arti pesan error Excel']),
 ('da-03-excel-rumus-inti', 150, 'Rumus inti', ['Menghitung dengan COUNTIFS, SUMIFS, dan AVERAGEIFS', 'Membuat tabel ringkasan dengan satu rumus', 'Menulis logika IF bertingkat tanpa bingung']),
],[
 ('da-04-excel-lookup-tanggal-teks', 180, 'Lookup, tanggal, teks', ['Mengambil data antartabel dengan VLOOKUP dan INDEX MATCH', 'Menghitung usia dan masa kerja', 'Memecah dan menggabungkan teks']),
 ('da-05-excel-data-cleaning', 180, 'Data cleaning', ['Menemukan duplikat, spasi liar, dan format campur', 'Menstandarkan kategori dengan tabel pemetaan', 'Mencatat perubahan supaya bisa diperiksa orang lain']),
 ('da-06-excel-pivottable', 150, 'PivotTable', ['Meringkas ribuan baris tanpa rumus', 'Menampilkan persentase dan kelompok umur', 'Menghitung turnover rate dengan benar']),
],[
 ('da-07-excel-visualisasi-dashboard', 180, 'Visualisasi & dashboard', ['Memilih grafik dari pertanyaannya', 'Merancang dashboard satu halaman', 'Mengenali grafik yang menipu']),
 ('da-10-power-query', 150, 'Power Query', ['Menggabungkan banyak file sekaligus', 'Mengubah tabel melebar jadi memanjang', 'Memperbarui laporan bulanan dengan sekali klik']),
],[
 ('da-11-model-data-dan-dax', 180, 'Model data & DAX', ['Menghubungkan tabel lewat relasi', 'Menulis measure dengan CALCULATE', 'Membandingkan angka antarperiode']),
 ('da-12-skenario-dan-peramalan', 150, 'Skenario & peramalan', ['Menghitung skenario dengan Data Table dan Goal Seek', 'Mencari pilihan terbaik dengan Solver', 'Meramal dan mengukur kesalahan ramalan']),
]],
'sq': [[
 ('sq-01-mengambil-data', 70, 'Mengambil data', ['Mengambil kolom dan baris dengan SELECT dan WHERE', 'Menggabungkan syarat dengan AND, OR, dan kurung', 'Menangani NULL tanpa salah hitung']),
 ('sq-02-meringkas-data', 75, 'Meringkas data', ['Meringkas per kelompok dengan GROUP BY', 'Menyaring ringkasan dengan HAVING', 'Membuat kategori dengan CASE WHEN']),
 ('sq-05-teks-tanggal-kosong', 75, 'Teks, tanggal, nilai kosong', ['Membersihkan teks dengan TRIM, UPPER, dan REPLACE', 'Menghitung umur dan selisih hari', 'Mengisi nilai kosong dengan COALESCE']),
],[
 ('sq-03-menggabungkan-tabel', 80, 'Menggabungkan tabel', ['Memilih antara JOIN dan LEFT JOIN', 'Mencari data yang tidak punya pasangan', 'Menghindari baris yang berlipat ganda']),
 ('sq-06-subquery-dan-himpunan', 75, 'Subquery & himpunan', ['Menyaring dengan IN, EXISTS, dan NOT EXISTS', 'Menumpuk hasil dengan UNION ALL', 'Menghubungkan tabel dengan dirinya sendiri']),
 ('sq-07-merancang-tabel', 85, 'Merancang tabel', ['Membuat tabel dengan kunci dan aturan', 'Menambah, mengubah, dan menghapus baris dengan aman', 'Memecah tabel supaya tidak berulang']),
],[
 ('sq-04-query-bertingkat', 90, 'Query bertingkat & studi kasus', ['Memecah query panjang dengan WITH', 'Membuat peringkat dalam kelompok', 'Menjawab kasus turnover dari awal sampai kesimpulan']),
 ('sq-08-window-function', 90, 'Window function', ['Menghitung total berjalan dan rata-rata bergerak', 'Membandingkan dengan baris sebelumnya memakai LAG', 'Mengambil baris terbaik tiap kelompok']),
 ('sq-09-kohort-dan-funnel', 90, 'Kohort, funnel, dan tren', ['Membuat tabel retensi per angkatan', 'Menghitung konversi tiap tahap funnel', 'Mengisi bulan yang kosong supaya tren jujur']),
],[
 ('sq-10-query-cepat', 85, 'Query cepat', ['Membaca EXPLAIN QUERY PLAN', 'Memilih kolom yang pantas diberi indeks', 'Menulis ulang query yang lambat']),
 ('sq-11-model-dan-kualitas-data', 95, 'Model & kualitas data', ['Merancang tabel fakta dan dimensi', 'Membuat view untuk definisi metrik', 'Menulis tes kualitas data']),
 ('sq-12-kasus-senior', 110, 'Kasus senior & wawancara', ['Memecahkan soal gaps and islands', 'Menelusuri struktur atasan dengan rekursi', 'Menjelaskan jawaban sambil berpikir di wawancara']),
]],
'py': [[
 ('py-01-dasar-python', 80, 'Dasar Python', ['Menyimpan nilai di variabel, list, dan dict', 'Mengulang pekerjaan dengan for', 'Menulis fungsi pertama']),
 ('py-05-logika-fungsi-error', 80, 'Logika, fungsi, dan error', ['Menulis list comprehension', 'Membaca dan menulis file', 'Menangani error dengan try dan except']),
 ('py-02-pandas', 80, 'Mengenal pandas', ['Membuka file Excel dan CSV', 'Memilih kolom dan menyaring baris', 'Membuat kolom baru dari kolom lama']),
],[
 ('py-03-meringkas-dan-membersihkan', 95, 'Meringkas & membersihkan', ['Meringkas dengan groupby dan pivot_table', 'Menggabungkan tabel dengan merge', 'Membereskan data kotor langkah demi langkah']),
 ('py-06-tanggal-dan-teks', 80, 'Tanggal & teks', ['Mengolah tanggal dengan .dt dan resample', 'Mencari pola teks dengan regex', 'Mengubah bentuk tabel dengan melt dan pivot']),
 ('py-04-grafik-dan-statistik', 90, 'Grafik & laporan', ['Membuat grafik batang, histogram, dan sebar', 'Memberi judul yang menyampaikan temuan', 'Menyusun laporan bulanan otomatis']),
],[
 ('py-08-sql-api-json', 85, 'SQL, API, dan JSON', ['Menjalankan SQL dari Python', 'Mengambil data dari API', 'Meratakan JSON jadi tabel']),
 ('py-09-laporan-otomatis', 90, 'Laporan yang jalan sendiri', ['Mengolah satu folder berisi banyak file', 'Membuat Excel berformat dari Python', 'Menjadwalkan skrip di Windows']),
],[
 ('py-10-machine-learning', 120, 'Machine learning', ['Membagi data latih dan data uji', 'Menilai model dengan recall dan precision', 'Mengenali model yang bocor dan tidak adil']),
 ('py-11-kode-yang-bisa-dipercaya', 95, 'Kode yang bisa dipercaya', ['Menyusun proyek dan lingkungan Python', 'Menulis tes otomatis dengan pytest', 'Menyimpan riwayat kerja dengan Git']),
 ('py-12-proyek-akhir', 180, 'Proyek akhir', ['Membangun alur data dari mentah sampai laporan', 'Membuat aplikasi data dengan Streamlit', 'Menulis README yang meyakinkan perekrut']),
]],
'hr': [[
 ('hr-01-peta-dunia-hr', 50, 'Peta dunia HR', ['Menjelaskan fungsi-fungsi di dalam HR', 'Mengikuti siklus hidup karyawan', 'Tahu siapa yang boleh menafsirkan psikotes']),
 ('hr-02-rekrutmen-dan-seleksi', 75, 'Rekrutmen & seleksi', ['Memilih metode seleksi yang terbukti', 'Menjalankan wawancara terstruktur', 'Menghitung metrik rekrutmen']),
 ('hr-03-onboarding-dan-pengembangan', 70, 'Onboarding & pengembangan', ['Menyusun rencana 30-60-90 hari', 'Menganalisis kebutuhan pelatihan', 'Mengukur dampak pelatihan']),
],[
 ('hr-04-manajemen-kinerja', 70, 'Manajemen kinerja', ['Menulis KPI yang bisa diukur', 'Memberi umpan balik dengan model SBI', 'Mengenali bias penilai di data']),
 ('hr-05-kompensasi-dan-aturan-ketenagakerjaan', 90, 'Gaji & aturan kerja', ['Menyusun rentang gaji dan compa-ratio', 'Menerapkan UU 27/2026 untuk kontrak, lembur, dan cuti', 'Menghitung THR dan pesangon']),
 ('hr-06-engagement-dan-hubungan-karyawan', 75, 'Engagement & hubungan karyawan', ['Merancang survei yang jujur', 'Membaca eNPS dan tanda burnout', 'Menangani pelanggaran sesuai prosedur']),
],[
 ('hr-09-analisis-jabatan', 85, 'Analisis jabatan & kompetensi', ['Mewawancarai pemegang jabatan', 'Menulis uraian dan spesifikasi jabatan', 'Menilai bobot jabatan dengan sistem poin']),
 ('hr-10-payroll', 95, 'Payroll dari absensi ke gaji', ['Menghitung lembur, BPJS, dan PPh 21', 'Membuat slip gaji di Excel', 'Memeriksa payroll sebelum dibayar']),
 ('hr-07-people-analytics', 130, 'People analytics: studi kasus', ['Memecah masalah turnover jadi pertanyaan', 'Menggabungkan tiga sumber bukti', 'Menjaga etika data karyawan']),
],[
 ('hr-11-perencanaan-tenaga-kerja', 95, 'Perencanaan tenaga kerja', ['Meramal kebutuhan orang tahun depan', 'Menghitung anggaran headcount', 'Menyiapkan skenario perekrutan']),
 ('hr-12-desain-organisasi', 90, 'Desain organisasi & perubahan', ['Memilih struktur sesuai strategi', 'Memimpin perubahan tanpa bikin panik', 'Mengukur kerja HR dengan scorecard']),
 ('hr-08-karier-dan-portofolio', 75, 'Karier & portofolio', ['Menyusun portofolio dari proyek di situs ini', 'Menulis CV yang lolos penyaringan', 'Menjawab wawancara dengan cerita STAR']),
]],
 'pb': [[
 ('pb-01-laporan-pertama', 90, 'Laporan pertama', ['Memuat file CSV ke Power BI Desktop', 'Membuat tiga visual dan satu slicer', 'Mengenali kelima tampilan di sisi kiri']),
 ('pb-02-membersihkan-di-power-query', 130, 'Membersihkan di Power Query', ['Memeriksa mutu kolom sebelum memakainya', 'Membaca tanggal Indonesia tanpa tertukar', 'Membuat langkah yang bisa diulang bulan depan']),
 ('pb-03-visual-yang-tepat', 110, 'Visual yang tepat', ['Memilih visual dari pertanyaannya', 'Menulis judul yang berisi temuan', 'Memakai warna hanya untuk arti']),
],[
 ('pb-04-model-bintang', 130, 'Model bintang', ['Menghubungkan tujuh tabel dengan arah saringan yang benar', 'Membuat tabel kalender', 'Mencegah angka berlipat ganda']),
 ('pb-05-measure-pertama', 150, 'Measure pertama', ['Membedakan measure dan kolom hitungan', 'Menulis penjualan, laba, dan margin yang bisa dipakai di mana saja', 'Mencocokkan measure dengan angka aslinya']),
 ('pb-06-laporan-yang-bisa-ditelusuri', 120, 'Laporan yang bisa ditelusuri', ['Mengatur slicer dan interaksi antarvisual', 'Membuat halaman rincian dengan drillthrough', 'Memakai bookmark dan tooltip secukupnya']),
],[
 ('pb-07-calculate-dan-konteks', 170, 'CALCULATE dan konteks', ['Menebak hasil measure sebelum menjalankannya', 'Menghitung persen dari total dengan benar', 'Menulis measure panjang yang mudah dibaca dengan VAR']),
 ('pb-08-membandingkan-waktu', 150, 'Membandingkan waktu', ['Membandingkan dengan tahun lalu secara adil', 'Menghitung akumulasi dan rata-rata bergerak', 'Menangani bulan yang belum selesai']),
 ('pb-09-satu-layar-lima-detik', 140, 'Satu layar, lima detik', ['Menyusun layar menurut urutan mata membaca', 'Membuat kartu yang punya pembanding', 'Menguji dashboard dengan orang sungguhan']),
],[
 ('pb-10-model-yang-cepat', 150, 'Model yang cepat', ['Menemukan visual yang lambat dengan Performance Analyzer', 'Mengecilkan ukuran model', 'Mengurangi measure kembar dengan calculation group']),
 ('pb-11-berbagi-dan-mengamankan', 130, 'Berbagi dan mengamankan', ['Membatasi baris yang boleh dilihat tiap orang', 'Memilih cara berbagi sesuai lisensinya', 'Menjadwalkan pembaruan data']),
 ('pb-12-proyek-portofolio', 180, 'Proyek portofolio', ['Menyelesaikan dashboard dari nol sampai jadi', 'Mendokumentasikan model dan keputusanmu', 'Menjawab pertanyaan wawancara Power BI']),
]],
'st': [[
 ('st-01-pusat-dan-sebaran', 80, 'Pusat dan sebaran', ['Memilih mean, median, atau modus', 'Membaca simpangan baku dan kuartil', 'Mengenali data yang miring sebelum merata-ratakannya']),
 ('st-02-peluang-dan-distribusi', 85, 'Peluang dan distribusi', ['Menghitung peluang dan peluang bersyarat', 'Memakai distribusi binomial dan normal', 'Menilai apakah sebuah kejadian memang langka']),
 ('st-03-sampel-dan-ketidakpastian', 85, 'Sampel dan ketidakpastian', ['Mengambil sampel yang mewakili', 'Menghitung selang kepercayaan', 'Menentukan jumlah responden']),
],[
 ('da-08-statistik-untuk-analis', 180, 'Uji statistik di Excel', ['Membaca mean, median, dan simpangan baku', 'Menguji beda dua kelompok dengan T.TEST', 'Melaporkan effect size, bukan cuma p-value']),
 ('py-07-uji-hipotesis-dan-regresi', 100, 'Uji hipotesis & regresi di Python', ['Memilih uji statistik yang tepat', 'Melaporkan selang kepercayaan dan effect size', 'Membaca hasil regresi']),
 ('st-04-eksperimen-ab', 90, 'Eksperimen A/B', ['Menghitung ukuran sampel sebelum mulai', 'Membaca hasil lewat selangnya, bukan cuma p-value', 'Mengenali uji yang rusak']),
]],
'ed': [[
 ('da-01-apa-itu-data-analyst', 45, 'Apa itu data analyst', ['Menjelaskan kerja data analyst dengan bahasa sederhana', 'Membedakan empat jenis analisis', 'Mengubah pertanyaan kabur jadi pertanyaan yang bisa dihitung']),
 ('ed-01-kenalan-dengan-data', 75, 'Kenalan dengan data', ['Memeriksa file baru dengan daftar periksa yang sama', 'Menulis kamus data', 'Menemukan baris yang hilang atau kembar']),
 ('ed-02-satu-kolom-dulu', 75, 'Satu kolom dulu', ['Membaca bentuk sebaran dari histogram', 'Memutuskan nasib pencilan', 'Meringkas satu kolom dalam satu kalimat']),
],[
 ('ed-03-membandingkan-kelompok', 85, 'Membandingkan kelompok', ['Memilih pembanding yang adil', 'Membongkar rata-rata yang menipu', 'Membedakan hubungan dan sebab']),
 ('ed-04-waktu-dan-keanehan', 85, 'Waktu dan keanehan', ['Memisahkan tren, musim, dan kebetulan', 'Menandai hari yang tidak wajar', 'Menelusuri penyebabnya sampai ketemu']),
 ('da-09-langkah-berikutnya', 80, 'Dari angka ke keputusan', ['Membedah masalah bisnis jadi pohon pertanyaan', 'Merancang dan membaca uji A/B', 'Menulis rekomendasi satu halaman']),
]],
'mk': [[
 ('mk-01-corong-pemasaran', 80, 'Corong pemasaran', ['Menghitung CTR, CPC, dan conversion rate', 'Menemukan tahap yang paling bocor', 'Membandingkan kanal dengan adil']),
 ('mk-02-biaya-dan-hasil-iklan', 85, 'Biaya dan hasil iklan', ['Menghitung CAC dan ROAS', 'Mencari ROAS impas dari margin', 'Mengenali iklan yang rugi walaupun ramai']),
 ('mk-03-nilai-pelanggan', 85, 'Nilai pelanggan', ['Menghitung CLV dengan dua cara', 'Membandingkan CLV dengan CAC', 'Menghitung waktu balik modal']),
],[
 ('mk-04-segmentasi-rfm', 85, 'Segmentasi pelanggan', ['Membuat skor RFM', 'Memberi nama dan tindakan untuk tiap segmen', 'Memeriksa apakah segmennya berguna']),
 ('mk-05-retensi-dan-kohort', 85, 'Retensi dan kohort', ['Membaca tabel kohort', 'Menghitung tingkat pembelian ulang', 'Membedakan retensi yang membaik dan yang kebetulan']),
 ('mk-06-atribusi-dan-anggaran', 90, 'Atribusi dan anggaran', ['Membandingkan aturan atribusi', 'Mengukur dampak iklan dengan kelompok pembanding', 'Memindahkan anggaran dengan alasan yang kuat']),
]],
'sl': [[
 ('sl-01-membaca-penjualan', 80, 'Membaca penjualan', ['Memecah penjualan jadi pesanan dan nilai per pesanan', 'Membedakan penjualan kotor dan bersih', 'Membandingkan bulan dengan adil']),
 ('sl-02-produk-dan-wilayah', 80, 'Produk dan wilayah', ['Mengurutkan produk dengan analisis ABC', 'Menemukan produk laku yang tidak untung', 'Membandingkan wilayah yang ukurannya beda']),
 ('sl-03-perilaku-pembelian', 80, 'Perilaku pembelian', ['Memisahkan pembeli baru dan pembeli lama', 'Mencari produk yang dibeli bersamaan', 'Mengukur ketergantungan pada sedikit pembeli']),
],[
 ('sl-04-target-dan-tim', 85, 'Target dan kinerja tim', ['Menghitung pencapaian dan laju ke target', 'Menilai tenaga penjual dengan adil', 'Menyusun target yang masuk akal']),
 ('sl-05-pipeline-penjualan', 85, 'Pipeline penjualan', ['Menghitung win rate dan lama penjualan', 'Menimbang nilai pipeline', 'Menemukan tahap yang macet']),
 ('sl-06-meramal-penjualan', 90, 'Meramal penjualan', ['Membuat ramalan pembanding yang sederhana', 'Memasukkan pola musiman', 'Mengukur kesalahan ramalan']),
]],
'ku': [[
 ('ku-01-membaca-laba-rugi', 80, 'Membaca laba rugi', ['Mengikuti uang dari penjualan sampai laba bersih', 'Mengubah laporan jadi persentase penjualan', 'Menjelaskan kenapa omzet naik tapi laba turun']),
 ('ku-02-margin-dan-titik-impas', 80, 'Margin dan titik impas', ['Memisahkan biaya tetap dan biaya variabel', 'Menghitung titik impas', 'Menilai diskon sebelum diberikan']),
 ('ku-03-anggaran-dan-realisasi', 85, 'Anggaran dan realisasi', ['Menghitung selisih yang menguntungkan dan merugikan', 'Memecah selisih jadi harga dan volume', 'Menulis penjelasan selisih yang berguna']),
],[
 ('ku-04-arus-kas-dan-neraca', 90, 'Arus kas dan neraca', ['Membaca neraca dan arus kas', 'Menjelaskan kenapa untung tapi kas kosong', 'Menghitung berapa bulan kas bertahan']),
 ('ku-05-piutang-dan-persediaan', 80, 'Piutang dan persediaan', ['Menyusun umur piutang', 'Menghitung DSO, DIO, dan DPO', 'Menemukan uang yang tertahan']),
 ('ku-06-proyeksi-dan-kelayakan', 90, 'Proyeksi dan kelayakan', ['Menyusun proyeksi laba dengan asumsi yang jelas', 'Menghitung NPV dan waktu balik modal', 'Menguji asumsi yang paling berpengaruh']),
]],
}


# URUTAN TIDAK BOLEH DIUBAH: dipakai Kunci Progres. Halaman baru hanya boleh ditambah di AKHIR.
URUTAN_KODE = ['00-mulai-di-sini', 'da-01', 'da-02', 'da-03', 'da-04', 'da-05', 'da-06', 'da-07', 'da-08', 'da-09',
 'hr-01', 'hr-02', 'hr-03', 'hr-04', 'hr-05', 'hr-06', 'hr-07', 'hr-08', 'kunci-jawaban',
 'sq-01', 'sq-02', 'sq-03', 'sq-04', 'py-01', 'py-02', 'py-03', 'py-04',
 # versi 3 (Desember 2026)
 'da-10', 'da-11', 'da-12', 'sq-05', 'sq-06', 'sq-07', 'sq-08', 'sq-09', 'sq-10', 'sq-11', 'sq-12',
 'py-05', 'py-06', 'py-07', 'py-08', 'py-09', 'py-10', 'py-11', 'py-12', 'hr-09', 'hr-10', 'hr-11', 'hr-12',
 # jalur tambahan
 'pb-01', 'pb-02', 'pb-03', 'pb-04', 'pb-05', 'pb-06', 'pb-07', 'pb-08', 'pb-09', 'pb-10', 'pb-11', 'pb-12',
 # versi 5: petak baru
 'st-01', 'st-02', 'st-03', 'st-04', 'ed-01', 'ed-02', 'ed-03', 'ed-04', 'mk-01', 'mk-02', 'mk-03', 'mk-04', 'mk-05', 'mk-06',
 'sl-01', 'sl-02', 'sl-03', 'sl-04', 'sl-05', 'sl-06', 'ku-01', 'ku-02', 'ku-03', 'ku-04', 'ku-05', 'ku-06']
# Urutan ujian di Kunci Progres. Aturannya sama: hanya boleh ditambah di akhir.
UJIAN = [f'{j}-l{i}' for j in ('da', 'sq', 'py', 'hr', 'pb') for i in range(1, 5)] + [f'{j}-l{i}' for j in ('st', 'ed', 'mk', 'sl', 'ku') for i in (1, 2)]
V1 = dict(pages=19, quizzes=17)
V2 = dict(pages=27, quizzes=25)
V3 = dict(pages=50, quizzes=48, levels=16)
AMBANG_KUIS = 7      # dari 10
SOAL_KUIS = 30       # isi bank per modul, sekali kuis keluar 10
SOAL_KUIS_BARU = 20  # untuk petak Statistik, EDA, Marketing, Sales, dan Keuangan
AMBANG_UJIAN = 7     # dari 10 soal ujian naik level
AMBANG_PRAKTIK = 6   # dari 8 soal ujian praktik
SOAL_PRAKTIK = 8

# Peta belajar: urutan (petak, level) yang disarankan. Dipakai halaman peta-belajar.html dan tombol di beranda.
PETA = [
 dict(id='analis', judul='Data analyst, dari nol', ket='Untuk yang belum pernah mengolah data dan ingin sampai bisa melamar.',
      langkah=[('ed', 1, 'Mulai dari cara berpikirnya, sebelum alat apa pun.'), ('da', 1, 'Alat yang ada di hampir semua kantor.'), ('sq', 1, 'Mengambil data sendiri tanpa menunggu tim lain.'),
               ('st', 1, 'Supaya tidak salah membaca rata-rata.'), ('da', 2, 'Membereskan data kotor dan meringkasnya.'), ('sq', 2, 'Menggabungkan beberapa tabel.'), ('pb', 1, 'Menampilkan hasilnya ke orang lain.'),
               ('sl', 1, 'Memakai semuanya untuk pertanyaan bisnis yang paling umum.'), ('pb', 2, 'Dashboard yang bisa ditelusuri.'), ('py', 1, 'Mengerjakan yang tidak kuat lagi dikerjakan Excel.'), ('st', 2, 'Membuktikan dugaan, bukan sekadar menduga.'), ('ed', 2, 'Dari temuan sampai rekomendasi.')]),
 dict(id='hr', judul='HR analyst', ket='Untuk yang bekerja atau ingin bekerja di HR, dan ingin keputusannya punya angka.',
      langkah=[('hr', 1, 'Kenali dulu pekerjaannya.'), ('da', 1, 'Alat utama tim HR.'), ('hr', 2, 'Kinerja, gaji, dan aturan kerja.'), ('st', 1, 'Membaca survei dan rata-rata dengan benar.'), ('da', 2, 'Turnover dan rekap ribuan baris.'), ('hr', 3, 'Payroll dan people analytics.'), ('st', 2, 'Menguji apakah sebuah program benar-benar berhasil.'), ('hr', 4, 'Merencanakan tenaga kerja.')]),
 dict(id='bisnis', judul='Analis bisnis dan marketing', ket='Untuk yang mengurus jualan, iklan, atau usahanya sendiri.',
      langkah=[('da', 1, 'Cukup untuk menghitung hampir semua angka di bawah.'), ('sl', 1, 'Pahami dulu penjualannya.'), ('mk', 1, 'Lalu dari mana pembelinya datang.'), ('ku', 1, 'Lalu apakah semua itu untung.'), ('st', 1, 'Membedakan hasil dan kebetulan.'), ('mk', 2, 'Pelanggan yang kembali dan pembagian anggaran.'), ('sl', 2, 'Target, pipeline, dan ramalan.'), ('ku', 2, 'Kas dan kelayakan rencana.'), ('pb', 1, 'Satu layar yang dibuka tiap Senin.')]),
]

def semua():
    """Daftar semua modul dalam urutan belajar."""
    out = []
    for j, v in JALUR.items():
        for lv, L in enumerate(MODUL[j]):
            for i, (slug, menit, judul, bisa) in enumerate(L):
                out.append(dict(slug=slug, jalur=j, level=lv + 1, nomor=i + 1, dari=len(L), kode=f"{v['nama']} {lv+1}.{i+1}", menit=menit, judul=judul, bisa=bisa))
    return out
def langkah(j):
    """Banyak langkah satu petak: tiap modul dibaca dan dikuis, tiap level punya ujian teori dan praktik."""
    return sum(2*len(L) + 2 for L in MODUL[j])

if __name__ == '__main__':
    M = semua(); assert len(M) == len({m['slug'] for m in M})
    k = {m['slug'][:5] for m in M}; assert k | {'00-mulai-di-sini', 'kunci-jawaban'} == set(URUTAN_KODE), k ^ set(URUTAN_KODE)
    for j, v in JALUR.items(): assert len(MODUL[j]) == len(v['level']) == len(v['posisi']), j
    assert set(UJIAN) == {f'{j}-l{i+1}' for j, v in JALUR.items() for i in range(len(v['level']))}
    for j, v in JALUR.items(): print(j, v['nama'], [len(L) for L in MODUL[j]], langkah(j), 'langkah', round(sum(m['menit'] for m in M if m['jalur'] == j)/60), 'jam')
    print(len(M), 'modul,', sum(m['menit'] for m in M) // 60, 'jam belajar')
