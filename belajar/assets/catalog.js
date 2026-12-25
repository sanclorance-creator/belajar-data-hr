// Dibuat otomatis oleh sumber/bangun.py dari sumber/kurikulum.py. Jangan diedit langsung.
// Urutan PAGES, QUIZZES, dan UJIAN dipakai Kunci Progres: isi baru hanya boleh ditambah di akhir.
export const PAGES = [
  {"slug": "00-mulai-di-sini", "jalur": "", "level": 0, "nomor": 0, "code": "Panduan", "title": "Cara main", "minutes": 12, "bisa": []},
  {"slug": "da-01-apa-itu-data-analyst", "jalur": "ed", "level": 1, "nomor": 1, "code": "EDA 1.1", "title": "Apa itu data analyst", "minutes": 45, "bisa": ["Menjelaskan kerja data analyst dengan bahasa sederhana", "Membedakan empat jenis analisis", "Mengubah pertanyaan kabur jadi pertanyaan yang bisa dihitung"]},
  {"slug": "da-02-excel-fondasi", "jalur": "da", "level": 1, "nomor": 1, "code": "Excel 1.1", "title": "Fondasi Excel", "minutes": 120, "bisa": ["Menyusun data jadi Excel Table yang rapi", "Mengunci sel dengan tanda dolar secara tepat", "Membaca arti pesan error Excel"]},
  {"slug": "da-03-excel-rumus-inti", "jalur": "da", "level": 1, "nomor": 2, "code": "Excel 1.2", "title": "Rumus inti", "minutes": 150, "bisa": ["Menghitung dengan COUNTIFS, SUMIFS, dan AVERAGEIFS", "Membuat tabel ringkasan dengan satu rumus", "Menulis logika IF bertingkat tanpa bingung"]},
  {"slug": "da-04-excel-lookup-tanggal-teks", "jalur": "da", "level": 2, "nomor": 1, "code": "Excel 2.1", "title": "Lookup, tanggal, teks", "minutes": 180, "bisa": ["Mengambil data antartabel dengan VLOOKUP dan INDEX MATCH", "Menghitung usia dan masa kerja", "Memecah dan menggabungkan teks"]},
  {"slug": "da-05-excel-data-cleaning", "jalur": "da", "level": 2, "nomor": 2, "code": "Excel 2.2", "title": "Data cleaning", "minutes": 180, "bisa": ["Menemukan duplikat, spasi liar, dan format campur", "Menstandarkan kategori dengan tabel pemetaan", "Mencatat perubahan supaya bisa diperiksa orang lain"]},
  {"slug": "da-06-excel-pivottable", "jalur": "da", "level": 2, "nomor": 3, "code": "Excel 2.3", "title": "PivotTable", "minutes": 150, "bisa": ["Meringkas ribuan baris tanpa rumus", "Menampilkan persentase dan kelompok umur", "Menghitung turnover rate dengan benar"]},
  {"slug": "da-07-excel-visualisasi-dashboard", "jalur": "da", "level": 3, "nomor": 1, "code": "Excel 3.1", "title": "Visualisasi & dashboard", "minutes": 180, "bisa": ["Memilih grafik dari pertanyaannya", "Merancang dashboard satu halaman", "Mengenali grafik yang menipu"]},
  {"slug": "da-08-statistik-untuk-analis", "jalur": "st", "level": 2, "nomor": 1, "code": "Statistik 2.1", "title": "Uji statistik di Excel", "minutes": 180, "bisa": ["Membaca mean, median, dan simpangan baku", "Menguji beda dua kelompok dengan T.TEST", "Melaporkan effect size, bukan cuma p-value"]},
  {"slug": "da-09-langkah-berikutnya", "jalur": "ed", "level": 2, "nomor": 3, "code": "EDA 2.3", "title": "Dari angka ke keputusan", "minutes": 80, "bisa": ["Membedah masalah bisnis jadi pohon pertanyaan", "Merancang dan membaca uji A/B", "Menulis rekomendasi satu halaman"]},
  {"slug": "hr-01-peta-dunia-hr", "jalur": "hr", "level": 1, "nomor": 1, "code": "HR 1.1", "title": "Peta dunia HR", "minutes": 50, "bisa": ["Menjelaskan fungsi-fungsi di dalam HR", "Mengikuti siklus hidup karyawan", "Tahu siapa yang boleh menafsirkan psikotes"]},
  {"slug": "hr-02-rekrutmen-dan-seleksi", "jalur": "hr", "level": 1, "nomor": 2, "code": "HR 1.2", "title": "Rekrutmen & seleksi", "minutes": 75, "bisa": ["Memilih metode seleksi yang terbukti", "Menjalankan wawancara terstruktur", "Menghitung metrik rekrutmen"]},
  {"slug": "hr-03-onboarding-dan-pengembangan", "jalur": "hr", "level": 1, "nomor": 3, "code": "HR 1.3", "title": "Onboarding & pengembangan", "minutes": 70, "bisa": ["Menyusun rencana 30-60-90 hari", "Menganalisis kebutuhan pelatihan", "Mengukur dampak pelatihan"]},
  {"slug": "hr-04-manajemen-kinerja", "jalur": "hr", "level": 2, "nomor": 1, "code": "HR 2.1", "title": "Manajemen kinerja", "minutes": 70, "bisa": ["Menulis KPI yang bisa diukur", "Memberi umpan balik dengan model SBI", "Mengenali bias penilai di data"]},
  {"slug": "hr-05-kompensasi-dan-aturan-ketenagakerjaan", "jalur": "hr", "level": 2, "nomor": 2, "code": "HR 2.2", "title": "Gaji & aturan kerja", "minutes": 90, "bisa": ["Menyusun rentang gaji dan compa-ratio", "Menerapkan UU 27/2026 untuk kontrak, lembur, dan cuti", "Menghitung THR dan pesangon"]},
  {"slug": "hr-06-engagement-dan-hubungan-karyawan", "jalur": "hr", "level": 2, "nomor": 3, "code": "HR 2.3", "title": "Engagement & hubungan karyawan", "minutes": 75, "bisa": ["Merancang survei yang jujur", "Membaca eNPS dan tanda burnout", "Menangani pelanggaran sesuai prosedur"]},
  {"slug": "hr-07-people-analytics", "jalur": "hr", "level": 3, "nomor": 3, "code": "HR 3.3", "title": "People analytics: studi kasus", "minutes": 130, "bisa": ["Memecah masalah turnover jadi pertanyaan", "Menggabungkan tiga sumber bukti", "Menjaga etika data karyawan"]},
  {"slug": "hr-08-karier-dan-portofolio", "jalur": "hr", "level": 4, "nomor": 3, "code": "HR 4.3", "title": "Karier & portofolio", "minutes": 75, "bisa": ["Menyusun portofolio dari proyek di situs ini", "Menulis CV yang lolos penyaringan", "Menjawab wawancara dengan cerita STAR"]},
  {"slug": "kunci-jawaban", "jalur": "", "level": 0, "nomor": 0, "code": "Kunci", "title": "Kunci jawaban", "minutes": 0, "bisa": []},
  {"slug": "sq-01-mengambil-data", "jalur": "sq", "level": 1, "nomor": 1, "code": "SQL 1.1", "title": "Mengambil data", "minutes": 70, "bisa": ["Mengambil kolom dan baris dengan SELECT dan WHERE", "Menggabungkan syarat dengan AND, OR, dan kurung", "Menangani NULL tanpa salah hitung"]},
  {"slug": "sq-02-meringkas-data", "jalur": "sq", "level": 1, "nomor": 2, "code": "SQL 1.2", "title": "Meringkas data", "minutes": 75, "bisa": ["Meringkas per kelompok dengan GROUP BY", "Menyaring ringkasan dengan HAVING", "Membuat kategori dengan CASE WHEN"]},
  {"slug": "sq-03-menggabungkan-tabel", "jalur": "sq", "level": 2, "nomor": 1, "code": "SQL 2.1", "title": "Menggabungkan tabel", "minutes": 80, "bisa": ["Memilih antara JOIN dan LEFT JOIN", "Mencari data yang tidak punya pasangan", "Menghindari baris yang berlipat ganda"]},
  {"slug": "sq-04-query-bertingkat", "jalur": "sq", "level": 3, "nomor": 1, "code": "SQL 3.1", "title": "Query bertingkat & studi kasus", "minutes": 90, "bisa": ["Memecah query panjang dengan WITH", "Membuat peringkat dalam kelompok", "Menjawab kasus turnover dari awal sampai kesimpulan"]},
  {"slug": "py-01-dasar-python", "jalur": "py", "level": 1, "nomor": 1, "code": "Python 1.1", "title": "Dasar Python", "minutes": 80, "bisa": ["Menyimpan nilai di variabel, list, dan dict", "Mengulang pekerjaan dengan for", "Menulis fungsi pertama"]},
  {"slug": "py-02-pandas", "jalur": "py", "level": 1, "nomor": 3, "code": "Python 1.3", "title": "Mengenal pandas", "minutes": 80, "bisa": ["Membuka file Excel dan CSV", "Memilih kolom dan menyaring baris", "Membuat kolom baru dari kolom lama"]},
  {"slug": "py-03-meringkas-dan-membersihkan", "jalur": "py", "level": 2, "nomor": 1, "code": "Python 2.1", "title": "Meringkas & membersihkan", "minutes": 95, "bisa": ["Meringkas dengan groupby dan pivot_table", "Menggabungkan tabel dengan merge", "Membereskan data kotor langkah demi langkah"]},
  {"slug": "py-04-grafik-dan-statistik", "jalur": "py", "level": 2, "nomor": 3, "code": "Python 2.3", "title": "Grafik & laporan", "minutes": 90, "bisa": ["Membuat grafik batang, histogram, dan sebar", "Memberi judul yang menyampaikan temuan", "Menyusun laporan bulanan otomatis"]},
  {"slug": "da-10-power-query", "jalur": "da", "level": 3, "nomor": 2, "code": "Excel 3.2", "title": "Power Query", "minutes": 150, "bisa": ["Menggabungkan banyak file sekaligus", "Mengubah tabel melebar jadi memanjang", "Memperbarui laporan bulanan dengan sekali klik"]},
  {"slug": "da-11-model-data-dan-dax", "jalur": "da", "level": 4, "nomor": 1, "code": "Excel 4.1", "title": "Model data & DAX", "minutes": 180, "bisa": ["Menghubungkan tabel lewat relasi", "Menulis measure dengan CALCULATE", "Membandingkan angka antarperiode"]},
  {"slug": "da-12-skenario-dan-peramalan", "jalur": "da", "level": 4, "nomor": 2, "code": "Excel 4.2", "title": "Skenario & peramalan", "minutes": 150, "bisa": ["Menghitung skenario dengan Data Table dan Goal Seek", "Mencari pilihan terbaik dengan Solver", "Meramal dan mengukur kesalahan ramalan"]},
  {"slug": "sq-05-teks-tanggal-kosong", "jalur": "sq", "level": 1, "nomor": 3, "code": "SQL 1.3", "title": "Teks, tanggal, nilai kosong", "minutes": 75, "bisa": ["Membersihkan teks dengan TRIM, UPPER, dan REPLACE", "Menghitung umur dan selisih hari", "Mengisi nilai kosong dengan COALESCE"]},
  {"slug": "sq-06-subquery-dan-himpunan", "jalur": "sq", "level": 2, "nomor": 2, "code": "SQL 2.2", "title": "Subquery & himpunan", "minutes": 75, "bisa": ["Menyaring dengan IN, EXISTS, dan NOT EXISTS", "Menumpuk hasil dengan UNION ALL", "Menghubungkan tabel dengan dirinya sendiri"]},
  {"slug": "sq-07-merancang-tabel", "jalur": "sq", "level": 2, "nomor": 3, "code": "SQL 2.3", "title": "Merancang tabel", "minutes": 85, "bisa": ["Membuat tabel dengan kunci dan aturan", "Menambah, mengubah, dan menghapus baris dengan aman", "Memecah tabel supaya tidak berulang"]},
  {"slug": "sq-08-window-function", "jalur": "sq", "level": 3, "nomor": 2, "code": "SQL 3.2", "title": "Window function", "minutes": 90, "bisa": ["Menghitung total berjalan dan rata-rata bergerak", "Membandingkan dengan baris sebelumnya memakai LAG", "Mengambil baris terbaik tiap kelompok"]},
  {"slug": "sq-09-kohort-dan-funnel", "jalur": "sq", "level": 3, "nomor": 3, "code": "SQL 3.3", "title": "Kohort, funnel, dan tren", "minutes": 90, "bisa": ["Membuat tabel retensi per angkatan", "Menghitung konversi tiap tahap funnel", "Mengisi bulan yang kosong supaya tren jujur"]},
  {"slug": "sq-10-query-cepat", "jalur": "sq", "level": 4, "nomor": 1, "code": "SQL 4.1", "title": "Query cepat", "minutes": 85, "bisa": ["Membaca EXPLAIN QUERY PLAN", "Memilih kolom yang pantas diberi indeks", "Menulis ulang query yang lambat"]},
  {"slug": "sq-11-model-dan-kualitas-data", "jalur": "sq", "level": 4, "nomor": 2, "code": "SQL 4.2", "title": "Model & kualitas data", "minutes": 95, "bisa": ["Merancang tabel fakta dan dimensi", "Membuat view untuk definisi metrik", "Menulis tes kualitas data"]},
  {"slug": "sq-12-kasus-senior", "jalur": "sq", "level": 4, "nomor": 3, "code": "SQL 4.3", "title": "Kasus senior & wawancara", "minutes": 110, "bisa": ["Memecahkan soal gaps and islands", "Menelusuri struktur atasan dengan rekursi", "Menjelaskan jawaban sambil berpikir di wawancara"]},
  {"slug": "py-05-logika-fungsi-error", "jalur": "py", "level": 1, "nomor": 2, "code": "Python 1.2", "title": "Logika, fungsi, dan error", "minutes": 80, "bisa": ["Menulis list comprehension", "Membaca dan menulis file", "Menangani error dengan try dan except"]},
  {"slug": "py-06-tanggal-dan-teks", "jalur": "py", "level": 2, "nomor": 2, "code": "Python 2.2", "title": "Tanggal & teks", "minutes": 80, "bisa": ["Mengolah tanggal dengan .dt dan resample", "Mencari pola teks dengan regex", "Mengubah bentuk tabel dengan melt dan pivot"]},
  {"slug": "py-07-uji-hipotesis-dan-regresi", "jalur": "st", "level": 2, "nomor": 2, "code": "Statistik 2.2", "title": "Uji hipotesis & regresi di Python", "minutes": 100, "bisa": ["Memilih uji statistik yang tepat", "Melaporkan selang kepercayaan dan effect size", "Membaca hasil regresi"]},
  {"slug": "py-08-sql-api-json", "jalur": "py", "level": 3, "nomor": 1, "code": "Python 3.1", "title": "SQL, API, dan JSON", "minutes": 85, "bisa": ["Menjalankan SQL dari Python", "Mengambil data dari API", "Meratakan JSON jadi tabel"]},
  {"slug": "py-09-laporan-otomatis", "jalur": "py", "level": 3, "nomor": 2, "code": "Python 3.2", "title": "Laporan yang jalan sendiri", "minutes": 90, "bisa": ["Mengolah satu folder berisi banyak file", "Membuat Excel berformat dari Python", "Menjadwalkan skrip di Windows"]},
  {"slug": "py-10-machine-learning", "jalur": "py", "level": 4, "nomor": 1, "code": "Python 4.1", "title": "Machine learning", "minutes": 120, "bisa": ["Membagi data latih dan data uji", "Menilai model dengan recall dan precision", "Mengenali model yang bocor dan tidak adil"]},
  {"slug": "py-11-kode-yang-bisa-dipercaya", "jalur": "py", "level": 4, "nomor": 2, "code": "Python 4.2", "title": "Kode yang bisa dipercaya", "minutes": 95, "bisa": ["Menyusun proyek dan lingkungan Python", "Menulis tes otomatis dengan pytest", "Menyimpan riwayat kerja dengan Git"]},
  {"slug": "py-12-proyek-akhir", "jalur": "py", "level": 4, "nomor": 3, "code": "Python 4.3", "title": "Proyek akhir", "minutes": 180, "bisa": ["Membangun alur data dari mentah sampai laporan", "Membuat aplikasi data dengan Streamlit", "Menulis README yang meyakinkan perekrut"]},
  {"slug": "hr-09-analisis-jabatan", "jalur": "hr", "level": 3, "nomor": 1, "code": "HR 3.1", "title": "Analisis jabatan & kompetensi", "minutes": 85, "bisa": ["Mewawancarai pemegang jabatan", "Menulis uraian dan spesifikasi jabatan", "Menilai bobot jabatan dengan sistem poin"]},
  {"slug": "hr-10-payroll", "jalur": "hr", "level": 3, "nomor": 2, "code": "HR 3.2", "title": "Payroll dari absensi ke gaji", "minutes": 95, "bisa": ["Menghitung lembur, BPJS, dan PPh 21", "Membuat slip gaji di Excel", "Memeriksa payroll sebelum dibayar"]},
  {"slug": "hr-11-perencanaan-tenaga-kerja", "jalur": "hr", "level": 4, "nomor": 1, "code": "HR 4.1", "title": "Perencanaan tenaga kerja", "minutes": 95, "bisa": ["Meramal kebutuhan orang tahun depan", "Menghitung anggaran headcount", "Menyiapkan skenario perekrutan"]},
  {"slug": "hr-12-desain-organisasi", "jalur": "hr", "level": 4, "nomor": 2, "code": "HR 4.2", "title": "Desain organisasi & perubahan", "minutes": 90, "bisa": ["Memilih struktur sesuai strategi", "Memimpin perubahan tanpa bikin panik", "Mengukur kerja HR dengan scorecard"]},
  {"slug": "pb-01-laporan-pertama", "jalur": "pb", "level": 1, "nomor": 1, "code": "Power BI 1.1", "title": "Laporan pertama", "minutes": 90, "bisa": ["Memuat file CSV ke Power BI Desktop", "Membuat tiga visual dan satu slicer", "Mengenali kelima tampilan di sisi kiri"]},
  {"slug": "pb-02-membersihkan-di-power-query", "jalur": "pb", "level": 1, "nomor": 2, "code": "Power BI 1.2", "title": "Membersihkan di Power Query", "minutes": 130, "bisa": ["Memeriksa mutu kolom sebelum memakainya", "Membaca tanggal Indonesia tanpa tertukar", "Membuat langkah yang bisa diulang bulan depan"]},
  {"slug": "pb-03-visual-yang-tepat", "jalur": "pb", "level": 1, "nomor": 3, "code": "Power BI 1.3", "title": "Visual yang tepat", "minutes": 110, "bisa": ["Memilih visual dari pertanyaannya", "Menulis judul yang berisi temuan", "Memakai warna hanya untuk arti"]},
  {"slug": "pb-04-model-bintang", "jalur": "pb", "level": 2, "nomor": 1, "code": "Power BI 2.1", "title": "Model bintang", "minutes": 130, "bisa": ["Menghubungkan tujuh tabel dengan arah saringan yang benar", "Membuat tabel kalender", "Mencegah angka berlipat ganda"]},
  {"slug": "pb-05-measure-pertama", "jalur": "pb", "level": 2, "nomor": 2, "code": "Power BI 2.2", "title": "Measure pertama", "minutes": 150, "bisa": ["Membedakan measure dan kolom hitungan", "Menulis penjualan, laba, dan margin yang bisa dipakai di mana saja", "Mencocokkan measure dengan angka aslinya"]},
  {"slug": "pb-06-laporan-yang-bisa-ditelusuri", "jalur": "pb", "level": 2, "nomor": 3, "code": "Power BI 2.3", "title": "Laporan yang bisa ditelusuri", "minutes": 120, "bisa": ["Mengatur slicer dan interaksi antarvisual", "Membuat halaman rincian dengan drillthrough", "Memakai bookmark dan tooltip secukupnya"]},
  {"slug": "pb-07-calculate-dan-konteks", "jalur": "pb", "level": 3, "nomor": 1, "code": "Power BI 3.1", "title": "CALCULATE dan konteks", "minutes": 170, "bisa": ["Menebak hasil measure sebelum menjalankannya", "Menghitung persen dari total dengan benar", "Menulis measure panjang yang mudah dibaca dengan VAR"]},
  {"slug": "pb-08-membandingkan-waktu", "jalur": "pb", "level": 3, "nomor": 2, "code": "Power BI 3.2", "title": "Membandingkan waktu", "minutes": 150, "bisa": ["Membandingkan dengan tahun lalu secara adil", "Menghitung akumulasi dan rata-rata bergerak", "Menangani bulan yang belum selesai"]},
  {"slug": "pb-09-satu-layar-lima-detik", "jalur": "pb", "level": 3, "nomor": 3, "code": "Power BI 3.3", "title": "Satu layar, lima detik", "minutes": 140, "bisa": ["Menyusun layar menurut urutan mata membaca", "Membuat kartu yang punya pembanding", "Menguji dashboard dengan orang sungguhan"]},
  {"slug": "pb-10-model-yang-cepat", "jalur": "pb", "level": 4, "nomor": 1, "code": "Power BI 4.1", "title": "Model yang cepat", "minutes": 150, "bisa": ["Menemukan visual yang lambat dengan Performance Analyzer", "Mengecilkan ukuran model", "Mengurangi measure kembar dengan calculation group"]},
  {"slug": "pb-11-berbagi-dan-mengamankan", "jalur": "pb", "level": 4, "nomor": 2, "code": "Power BI 4.2", "title": "Berbagi dan mengamankan", "minutes": 130, "bisa": ["Membatasi baris yang boleh dilihat tiap orang", "Memilih cara berbagi sesuai lisensinya", "Menjadwalkan pembaruan data"]},
  {"slug": "pb-12-proyek-portofolio", "jalur": "pb", "level": 4, "nomor": 3, "code": "Power BI 4.3", "title": "Proyek portofolio", "minutes": 180, "bisa": ["Menyelesaikan dashboard dari nol sampai jadi", "Mendokumentasikan model dan keputusanmu", "Menjawab pertanyaan wawancara Power BI"]},
  {"slug": "st-01-pusat-dan-sebaran", "jalur": "st", "level": 1, "nomor": 1, "code": "Statistik 1.1", "title": "Pusat dan sebaran", "minutes": 80, "bisa": ["Memilih mean, median, atau modus", "Membaca simpangan baku dan kuartil", "Mengenali data yang miring sebelum merata-ratakannya"]},
  {"slug": "st-02-peluang-dan-distribusi", "jalur": "st", "level": 1, "nomor": 2, "code": "Statistik 1.2", "title": "Peluang dan distribusi", "minutes": 85, "bisa": ["Menghitung peluang dan peluang bersyarat", "Memakai distribusi binomial dan normal", "Menilai apakah sebuah kejadian memang langka"]},
  {"slug": "st-03-sampel-dan-ketidakpastian", "jalur": "st", "level": 1, "nomor": 3, "code": "Statistik 1.3", "title": "Sampel dan ketidakpastian", "minutes": 85, "bisa": ["Mengambil sampel yang mewakili", "Menghitung selang kepercayaan", "Menentukan jumlah responden"]},
  {"slug": "st-04-eksperimen-ab", "jalur": "st", "level": 2, "nomor": 3, "code": "Statistik 2.3", "title": "Eksperimen A/B", "minutes": 90, "bisa": ["Menghitung ukuran sampel sebelum mulai", "Membaca hasil lewat selangnya, bukan cuma p-value", "Mengenali uji yang rusak"]},
  {"slug": "ed-01-kenalan-dengan-data", "jalur": "ed", "level": 1, "nomor": 2, "code": "EDA 1.2", "title": "Kenalan dengan data", "minutes": 75, "bisa": ["Memeriksa file baru dengan daftar periksa yang sama", "Menulis kamus data", "Menemukan baris yang hilang atau kembar"]},
  {"slug": "ed-02-satu-kolom-dulu", "jalur": "ed", "level": 1, "nomor": 3, "code": "EDA 1.3", "title": "Satu kolom dulu", "minutes": 75, "bisa": ["Membaca bentuk sebaran dari histogram", "Memutuskan nasib pencilan", "Meringkas satu kolom dalam satu kalimat"]},
  {"slug": "ed-03-membandingkan-kelompok", "jalur": "ed", "level": 2, "nomor": 1, "code": "EDA 2.1", "title": "Membandingkan kelompok", "minutes": 85, "bisa": ["Memilih pembanding yang adil", "Membongkar rata-rata yang menipu", "Membedakan hubungan dan sebab"]},
  {"slug": "ed-04-waktu-dan-keanehan", "jalur": "ed", "level": 2, "nomor": 2, "code": "EDA 2.2", "title": "Waktu dan keanehan", "minutes": 85, "bisa": ["Memisahkan tren, musim, dan kebetulan", "Menandai hari yang tidak wajar", "Menelusuri penyebabnya sampai ketemu"]},
  {"slug": "mk-01-corong-pemasaran", "jalur": "mk", "level": 1, "nomor": 1, "code": "Marketing 1.1", "title": "Corong pemasaran", "minutes": 80, "bisa": ["Menghitung CTR, CPC, dan conversion rate", "Menemukan tahap yang paling bocor", "Membandingkan kanal dengan adil"]},
  {"slug": "mk-02-biaya-dan-hasil-iklan", "jalur": "mk", "level": 1, "nomor": 2, "code": "Marketing 1.2", "title": "Biaya dan hasil iklan", "minutes": 85, "bisa": ["Menghitung CAC dan ROAS", "Mencari ROAS impas dari margin", "Mengenali iklan yang rugi walaupun ramai"]},
  {"slug": "mk-03-nilai-pelanggan", "jalur": "mk", "level": 1, "nomor": 3, "code": "Marketing 1.3", "title": "Nilai pelanggan", "minutes": 85, "bisa": ["Menghitung CLV dengan dua cara", "Membandingkan CLV dengan CAC", "Menghitung waktu balik modal"]},
  {"slug": "mk-04-segmentasi-rfm", "jalur": "mk", "level": 2, "nomor": 1, "code": "Marketing 2.1", "title": "Segmentasi pelanggan", "minutes": 85, "bisa": ["Membuat skor RFM", "Memberi nama dan tindakan untuk tiap segmen", "Memeriksa apakah segmennya berguna"]},
  {"slug": "mk-05-retensi-dan-kohort", "jalur": "mk", "level": 2, "nomor": 2, "code": "Marketing 2.2", "title": "Retensi dan kohort", "minutes": 85, "bisa": ["Membaca tabel kohort", "Menghitung tingkat pembelian ulang", "Membedakan retensi yang membaik dan yang kebetulan"]},
  {"slug": "mk-06-atribusi-dan-anggaran", "jalur": "mk", "level": 2, "nomor": 3, "code": "Marketing 2.3", "title": "Atribusi dan anggaran", "minutes": 90, "bisa": ["Membandingkan aturan atribusi", "Mengukur dampak iklan dengan kelompok pembanding", "Memindahkan anggaran dengan alasan yang kuat"]},
  {"slug": "sl-01-membaca-penjualan", "jalur": "sl", "level": 1, "nomor": 1, "code": "Sales 1.1", "title": "Membaca penjualan", "minutes": 80, "bisa": ["Memecah penjualan jadi pesanan dan nilai per pesanan", "Membedakan penjualan kotor dan bersih", "Membandingkan bulan dengan adil"]},
  {"slug": "sl-02-produk-dan-wilayah", "jalur": "sl", "level": 1, "nomor": 2, "code": "Sales 1.2", "title": "Produk dan wilayah", "minutes": 80, "bisa": ["Mengurutkan produk dengan analisis ABC", "Menemukan produk laku yang tidak untung", "Membandingkan wilayah yang ukurannya beda"]},
  {"slug": "sl-03-perilaku-pembelian", "jalur": "sl", "level": 1, "nomor": 3, "code": "Sales 1.3", "title": "Perilaku pembelian", "minutes": 80, "bisa": ["Memisahkan pembeli baru dan pembeli lama", "Mencari produk yang dibeli bersamaan", "Mengukur ketergantungan pada sedikit pembeli"]},
  {"slug": "sl-04-target-dan-tim", "jalur": "sl", "level": 2, "nomor": 1, "code": "Sales 2.1", "title": "Target dan kinerja tim", "minutes": 85, "bisa": ["Menghitung pencapaian dan laju ke target", "Menilai tenaga penjual dengan adil", "Menyusun target yang masuk akal"]},
  {"slug": "sl-05-pipeline-penjualan", "jalur": "sl", "level": 2, "nomor": 2, "code": "Sales 2.2", "title": "Pipeline penjualan", "minutes": 85, "bisa": ["Menghitung win rate dan lama penjualan", "Menimbang nilai pipeline", "Menemukan tahap yang macet"]},
  {"slug": "sl-06-meramal-penjualan", "jalur": "sl", "level": 2, "nomor": 3, "code": "Sales 2.3", "title": "Meramal penjualan", "minutes": 90, "bisa": ["Membuat ramalan pembanding yang sederhana", "Memasukkan pola musiman", "Mengukur kesalahan ramalan"]},
  {"slug": "ku-01-membaca-laba-rugi", "jalur": "ku", "level": 1, "nomor": 1, "code": "Keuangan 1.1", "title": "Membaca laba rugi", "minutes": 80, "bisa": ["Mengikuti uang dari penjualan sampai laba bersih", "Mengubah laporan jadi persentase penjualan", "Menjelaskan kenapa omzet naik tapi laba turun"]},
  {"slug": "ku-02-margin-dan-titik-impas", "jalur": "ku", "level": 1, "nomor": 2, "code": "Keuangan 1.2", "title": "Margin dan titik impas", "minutes": 80, "bisa": ["Memisahkan biaya tetap dan biaya variabel", "Menghitung titik impas", "Menilai diskon sebelum diberikan"]},
  {"slug": "ku-03-anggaran-dan-realisasi", "jalur": "ku", "level": 1, "nomor": 3, "code": "Keuangan 1.3", "title": "Anggaran dan realisasi", "minutes": 85, "bisa": ["Menghitung selisih yang menguntungkan dan merugikan", "Memecah selisih jadi harga dan volume", "Menulis penjelasan selisih yang berguna"]},
  {"slug": "ku-04-arus-kas-dan-neraca", "jalur": "ku", "level": 2, "nomor": 1, "code": "Keuangan 2.1", "title": "Arus kas dan neraca", "minutes": 90, "bisa": ["Membaca neraca dan arus kas", "Menjelaskan kenapa untung tapi kas kosong", "Menghitung berapa bulan kas bertahan"]},
  {"slug": "ku-05-piutang-dan-persediaan", "jalur": "ku", "level": 2, "nomor": 2, "code": "Keuangan 2.2", "title": "Piutang dan persediaan", "minutes": 80, "bisa": ["Menyusun umur piutang", "Menghitung DSO, DIO, dan DPO", "Menemukan uang yang tertahan"]},
  {"slug": "ku-06-proyeksi-dan-kelayakan", "jalur": "ku", "level": 2, "nomor": 3, "code": "Keuangan 2.3", "title": "Proyeksi dan kelayakan", "minutes": 90, "bisa": ["Menyusun proyeksi laba dengan asumsi yang jelas", "Menghitung NPV dan waktu balik modal", "Menguji asumsi yang paling berpengaruh"]}
];
export const QUIZZES = [
  {"id": "da-01", "slug": "da-01-apa-itu-data-analyst", "code": "EDA 1.1", "title": "Apa itu data analyst", "soal": 30},
  {"id": "da-02", "slug": "da-02-excel-fondasi", "code": "Excel 1.1", "title": "Fondasi Excel", "soal": 30},
  {"id": "da-03", "slug": "da-03-excel-rumus-inti", "code": "Excel 1.2", "title": "Rumus inti", "soal": 30},
  {"id": "da-04", "slug": "da-04-excel-lookup-tanggal-teks", "code": "Excel 2.1", "title": "Lookup, tanggal, teks", "soal": 30},
  {"id": "da-05", "slug": "da-05-excel-data-cleaning", "code": "Excel 2.2", "title": "Data cleaning", "soal": 30},
  {"id": "da-06", "slug": "da-06-excel-pivottable", "code": "Excel 2.3", "title": "PivotTable", "soal": 30},
  {"id": "da-07", "slug": "da-07-excel-visualisasi-dashboard", "code": "Excel 3.1", "title": "Visualisasi & dashboard", "soal": 30},
  {"id": "da-08", "slug": "da-08-statistik-untuk-analis", "code": "Statistik 2.1", "title": "Uji statistik di Excel", "soal": 30},
  {"id": "da-09", "slug": "da-09-langkah-berikutnya", "code": "EDA 2.3", "title": "Dari angka ke keputusan", "soal": 30},
  {"id": "hr-01", "slug": "hr-01-peta-dunia-hr", "code": "HR 1.1", "title": "Peta dunia HR", "soal": 30},
  {"id": "hr-02", "slug": "hr-02-rekrutmen-dan-seleksi", "code": "HR 1.2", "title": "Rekrutmen & seleksi", "soal": 30},
  {"id": "hr-03", "slug": "hr-03-onboarding-dan-pengembangan", "code": "HR 1.3", "title": "Onboarding & pengembangan", "soal": 30},
  {"id": "hr-04", "slug": "hr-04-manajemen-kinerja", "code": "HR 2.1", "title": "Manajemen kinerja", "soal": 30},
  {"id": "hr-05", "slug": "hr-05-kompensasi-dan-aturan-ketenagakerjaan", "code": "HR 2.2", "title": "Gaji & aturan kerja", "soal": 30},
  {"id": "hr-06", "slug": "hr-06-engagement-dan-hubungan-karyawan", "code": "HR 2.3", "title": "Engagement & hubungan karyawan", "soal": 30},
  {"id": "hr-07", "slug": "hr-07-people-analytics", "code": "HR 3.3", "title": "People analytics: studi kasus", "soal": 30},
  {"id": "hr-08", "slug": "hr-08-karier-dan-portofolio", "code": "HR 4.3", "title": "Karier & portofolio", "soal": 30},
  {"id": "sq-01", "slug": "sq-01-mengambil-data", "code": "SQL 1.1", "title": "Mengambil data", "soal": 30},
  {"id": "sq-02", "slug": "sq-02-meringkas-data", "code": "SQL 1.2", "title": "Meringkas data", "soal": 30},
  {"id": "sq-03", "slug": "sq-03-menggabungkan-tabel", "code": "SQL 2.1", "title": "Menggabungkan tabel", "soal": 30},
  {"id": "sq-04", "slug": "sq-04-query-bertingkat", "code": "SQL 3.1", "title": "Query bertingkat & studi kasus", "soal": 30},
  {"id": "py-01", "slug": "py-01-dasar-python", "code": "Python 1.1", "title": "Dasar Python", "soal": 30},
  {"id": "py-02", "slug": "py-02-pandas", "code": "Python 1.3", "title": "Mengenal pandas", "soal": 30},
  {"id": "py-03", "slug": "py-03-meringkas-dan-membersihkan", "code": "Python 2.1", "title": "Meringkas & membersihkan", "soal": 30},
  {"id": "py-04", "slug": "py-04-grafik-dan-statistik", "code": "Python 2.3", "title": "Grafik & laporan", "soal": 30},
  {"id": "da-10", "slug": "da-10-power-query", "code": "Excel 3.2", "title": "Power Query", "soal": 30},
  {"id": "da-11", "slug": "da-11-model-data-dan-dax", "code": "Excel 4.1", "title": "Model data & DAX", "soal": 30},
  {"id": "da-12", "slug": "da-12-skenario-dan-peramalan", "code": "Excel 4.2", "title": "Skenario & peramalan", "soal": 30},
  {"id": "sq-05", "slug": "sq-05-teks-tanggal-kosong", "code": "SQL 1.3", "title": "Teks, tanggal, nilai kosong", "soal": 30},
  {"id": "sq-06", "slug": "sq-06-subquery-dan-himpunan", "code": "SQL 2.2", "title": "Subquery & himpunan", "soal": 30},
  {"id": "sq-07", "slug": "sq-07-merancang-tabel", "code": "SQL 2.3", "title": "Merancang tabel", "soal": 30},
  {"id": "sq-08", "slug": "sq-08-window-function", "code": "SQL 3.2", "title": "Window function", "soal": 30},
  {"id": "sq-09", "slug": "sq-09-kohort-dan-funnel", "code": "SQL 3.3", "title": "Kohort, funnel, dan tren", "soal": 30},
  {"id": "sq-10", "slug": "sq-10-query-cepat", "code": "SQL 4.1", "title": "Query cepat", "soal": 30},
  {"id": "sq-11", "slug": "sq-11-model-dan-kualitas-data", "code": "SQL 4.2", "title": "Model & kualitas data", "soal": 30},
  {"id": "sq-12", "slug": "sq-12-kasus-senior", "code": "SQL 4.3", "title": "Kasus senior & wawancara", "soal": 30},
  {"id": "py-05", "slug": "py-05-logika-fungsi-error", "code": "Python 1.2", "title": "Logika, fungsi, dan error", "soal": 30},
  {"id": "py-06", "slug": "py-06-tanggal-dan-teks", "code": "Python 2.2", "title": "Tanggal & teks", "soal": 30},
  {"id": "py-07", "slug": "py-07-uji-hipotesis-dan-regresi", "code": "Statistik 2.2", "title": "Uji hipotesis & regresi di Python", "soal": 30},
  {"id": "py-08", "slug": "py-08-sql-api-json", "code": "Python 3.1", "title": "SQL, API, dan JSON", "soal": 30},
  {"id": "py-09", "slug": "py-09-laporan-otomatis", "code": "Python 3.2", "title": "Laporan yang jalan sendiri", "soal": 30},
  {"id": "py-10", "slug": "py-10-machine-learning", "code": "Python 4.1", "title": "Machine learning", "soal": 30},
  {"id": "py-11", "slug": "py-11-kode-yang-bisa-dipercaya", "code": "Python 4.2", "title": "Kode yang bisa dipercaya", "soal": 30},
  {"id": "py-12", "slug": "py-12-proyek-akhir", "code": "Python 4.3", "title": "Proyek akhir", "soal": 30},
  {"id": "hr-09", "slug": "hr-09-analisis-jabatan", "code": "HR 3.1", "title": "Analisis jabatan & kompetensi", "soal": 30},
  {"id": "hr-10", "slug": "hr-10-payroll", "code": "HR 3.2", "title": "Payroll dari absensi ke gaji", "soal": 30},
  {"id": "hr-11", "slug": "hr-11-perencanaan-tenaga-kerja", "code": "HR 4.1", "title": "Perencanaan tenaga kerja", "soal": 30},
  {"id": "hr-12", "slug": "hr-12-desain-organisasi", "code": "HR 4.2", "title": "Desain organisasi & perubahan", "soal": 30},
  {"id": "pb-01", "slug": "pb-01-laporan-pertama", "code": "Power BI 1.1", "title": "Laporan pertama", "soal": 30},
  {"id": "pb-02", "slug": "pb-02-membersihkan-di-power-query", "code": "Power BI 1.2", "title": "Membersihkan di Power Query", "soal": 30},
  {"id": "pb-03", "slug": "pb-03-visual-yang-tepat", "code": "Power BI 1.3", "title": "Visual yang tepat", "soal": 30},
  {"id": "pb-04", "slug": "pb-04-model-bintang", "code": "Power BI 2.1", "title": "Model bintang", "soal": 30},
  {"id": "pb-05", "slug": "pb-05-measure-pertama", "code": "Power BI 2.2", "title": "Measure pertama", "soal": 30},
  {"id": "pb-06", "slug": "pb-06-laporan-yang-bisa-ditelusuri", "code": "Power BI 2.3", "title": "Laporan yang bisa ditelusuri", "soal": 30},
  {"id": "pb-07", "slug": "pb-07-calculate-dan-konteks", "code": "Power BI 3.1", "title": "CALCULATE dan konteks", "soal": 30},
  {"id": "pb-08", "slug": "pb-08-membandingkan-waktu", "code": "Power BI 3.2", "title": "Membandingkan waktu", "soal": 30},
  {"id": "pb-09", "slug": "pb-09-satu-layar-lima-detik", "code": "Power BI 3.3", "title": "Satu layar, lima detik", "soal": 30},
  {"id": "pb-10", "slug": "pb-10-model-yang-cepat", "code": "Power BI 4.1", "title": "Model yang cepat", "soal": 30},
  {"id": "pb-11", "slug": "pb-11-berbagi-dan-mengamankan", "code": "Power BI 4.2", "title": "Berbagi dan mengamankan", "soal": 30},
  {"id": "pb-12", "slug": "pb-12-proyek-portofolio", "code": "Power BI 4.3", "title": "Proyek portofolio", "soal": 30},
  {"id": "st-01", "slug": "st-01-pusat-dan-sebaran", "code": "Statistik 1.1", "title": "Pusat dan sebaran", "soal": 20},
  {"id": "st-02", "slug": "st-02-peluang-dan-distribusi", "code": "Statistik 1.2", "title": "Peluang dan distribusi", "soal": 20},
  {"id": "st-03", "slug": "st-03-sampel-dan-ketidakpastian", "code": "Statistik 1.3", "title": "Sampel dan ketidakpastian", "soal": 20},
  {"id": "st-04", "slug": "st-04-eksperimen-ab", "code": "Statistik 2.3", "title": "Eksperimen A/B", "soal": 20},
  {"id": "ed-01", "slug": "ed-01-kenalan-dengan-data", "code": "EDA 1.2", "title": "Kenalan dengan data", "soal": 20},
  {"id": "ed-02", "slug": "ed-02-satu-kolom-dulu", "code": "EDA 1.3", "title": "Satu kolom dulu", "soal": 20},
  {"id": "ed-03", "slug": "ed-03-membandingkan-kelompok", "code": "EDA 2.1", "title": "Membandingkan kelompok", "soal": 20},
  {"id": "ed-04", "slug": "ed-04-waktu-dan-keanehan", "code": "EDA 2.2", "title": "Waktu dan keanehan", "soal": 20},
  {"id": "mk-01", "slug": "mk-01-corong-pemasaran", "code": "Marketing 1.1", "title": "Corong pemasaran", "soal": 20},
  {"id": "mk-02", "slug": "mk-02-biaya-dan-hasil-iklan", "code": "Marketing 1.2", "title": "Biaya dan hasil iklan", "soal": 20},
  {"id": "mk-03", "slug": "mk-03-nilai-pelanggan", "code": "Marketing 1.3", "title": "Nilai pelanggan", "soal": 20},
  {"id": "mk-04", "slug": "mk-04-segmentasi-rfm", "code": "Marketing 2.1", "title": "Segmentasi pelanggan", "soal": 20},
  {"id": "mk-05", "slug": "mk-05-retensi-dan-kohort", "code": "Marketing 2.2", "title": "Retensi dan kohort", "soal": 20},
  {"id": "mk-06", "slug": "mk-06-atribusi-dan-anggaran", "code": "Marketing 2.3", "title": "Atribusi dan anggaran", "soal": 20},
  {"id": "sl-01", "slug": "sl-01-membaca-penjualan", "code": "Sales 1.1", "title": "Membaca penjualan", "soal": 20},
  {"id": "sl-02", "slug": "sl-02-produk-dan-wilayah", "code": "Sales 1.2", "title": "Produk dan wilayah", "soal": 20},
  {"id": "sl-03", "slug": "sl-03-perilaku-pembelian", "code": "Sales 1.3", "title": "Perilaku pembelian", "soal": 20},
  {"id": "sl-04", "slug": "sl-04-target-dan-tim", "code": "Sales 2.1", "title": "Target dan kinerja tim", "soal": 20},
  {"id": "sl-05", "slug": "sl-05-pipeline-penjualan", "code": "Sales 2.2", "title": "Pipeline penjualan", "soal": 20},
  {"id": "sl-06", "slug": "sl-06-meramal-penjualan", "code": "Sales 2.3", "title": "Meramal penjualan", "soal": 20},
  {"id": "ku-01", "slug": "ku-01-membaca-laba-rugi", "code": "Keuangan 1.1", "title": "Membaca laba rugi", "soal": 20},
  {"id": "ku-02", "slug": "ku-02-margin-dan-titik-impas", "code": "Keuangan 1.2", "title": "Margin dan titik impas", "soal": 20},
  {"id": "ku-03", "slug": "ku-03-anggaran-dan-realisasi", "code": "Keuangan 1.3", "title": "Anggaran dan realisasi", "soal": 20},
  {"id": "ku-04", "slug": "ku-04-arus-kas-dan-neraca", "code": "Keuangan 2.1", "title": "Arus kas dan neraca", "soal": 20},
  {"id": "ku-05", "slug": "ku-05-piutang-dan-persediaan", "code": "Keuangan 2.2", "title": "Piutang dan persediaan", "soal": 20},
  {"id": "ku-06", "slug": "ku-06-proyeksi-dan-kelayakan", "code": "Keuangan 2.3", "title": "Proyeksi dan kelayakan", "soal": 20}
];
export const UJIAN = ["da-l1", "da-l2", "da-l3", "da-l4", "sq-l1", "sq-l2", "sq-l3", "sq-l4", "py-l1", "py-l2", "py-l3", "py-l4", "hr-l1", "hr-l2", "hr-l3", "hr-l4", "pb-l1", "pb-l2", "pb-l3", "pb-l4", "st-l1", "st-l2", "ed-l1", "ed-l2", "mk-l1", "mk-l2", "sl-l1", "sl-l2", "ku-l1", "ku-l2"];
// Jumlah halaman dan kuis pada Kunci Progres versi lama, supaya kodenya tetap terbaca.
export const V1 = {"pages": 19, "quizzes": 17};
export const V2 = {"pages": 27, "quizzes": 25};
export const V3 = {"pages": 50, "quizzes": 48, "levels": 16};
export const BERKAS = {"assets/bank-da.json": "assets/bank-da.json?v=176bf960", "assets/bank-sq.json": "assets/bank-sq.json?v=7f431d24", "assets/bank-py.json": "assets/bank-py.json?v=6d70219d", "assets/bank-pb.json": "assets/bank-pb.json?v=f3868f56", "assets/bank-st.json": "assets/bank-st.json?v=23a37a66", "assets/bank-ed.json": "assets/bank-ed.json?v=7ed12c77", "assets/bank-hr.json": "assets/bank-hr.json?v=a0d9a88b", "assets/bank-mk.json": "assets/bank-mk.json?v=226842d5", "assets/bank-sl.json": "assets/bank-sl.json?v=3c0ba429", "assets/bank-ku.json": "assets/bank-ku.json?v=38783463", "assets/sql/pekerja.js": "assets/sql/pekerja.js?v=3a3c329d", "latihan/kantor.db": "latihan/kantor.db?v=f9c4bb62", "latihan/toko-online.db": "latihan/toko-online.db?v=78212071"};
export const DEMO = true;
// alamat situs jualan, untuk batu yang belum dibeli
export const JUALAN = "";
// Banyak level yang terbuka penuh di tiap petak. Di situs jualan 1 atau 0.
export const BUKA = {"da": 1, "sq": 1, "py": 1, "pb": 0, "st": 0, "ed": 0, "hr": 1, "mk": 0, "sl": 0, "ku": 0};
// Halaman yang tidak ada di situs ini.
export const TERKUNCI = ["da-04-excel-lookup-tanggal-teks", "da-05-excel-data-cleaning", "da-06-excel-pivottable", "da-07-excel-visualisasi-dashboard", "da-10-power-query", "da-11-model-data-dan-dax", "da-12-skenario-dan-peramalan", "sq-03-menggabungkan-tabel", "sq-06-subquery-dan-himpunan", "sq-07-merancang-tabel", "sq-04-query-bertingkat", "sq-08-window-function", "sq-09-kohort-dan-funnel", "sq-10-query-cepat", "sq-11-model-dan-kualitas-data", "sq-12-kasus-senior", "py-03-meringkas-dan-membersihkan", "py-06-tanggal-dan-teks", "py-04-grafik-dan-statistik", "py-08-sql-api-json", "py-09-laporan-otomatis", "py-10-machine-learning", "py-11-kode-yang-bisa-dipercaya", "py-12-proyek-akhir", "pb-02-membersihkan-di-power-query", "pb-03-visual-yang-tepat", "pb-04-model-bintang", "pb-05-measure-pertama", "pb-06-laporan-yang-bisa-ditelusuri", "pb-07-calculate-dan-konteks", "pb-08-membandingkan-waktu", "pb-09-satu-layar-lima-detik", "pb-10-model-yang-cepat", "pb-11-berbagi-dan-mengamankan", "pb-12-proyek-portofolio", "st-02-peluang-dan-distribusi", "st-03-sampel-dan-ketidakpastian", "da-08-statistik-untuk-analis", "py-07-uji-hipotesis-dan-regresi", "st-04-eksperimen-ab", "ed-01-kenalan-dengan-data", "ed-02-satu-kolom-dulu", "ed-03-membandingkan-kelompok", "ed-04-waktu-dan-keanehan", "da-09-langkah-berikutnya", "hr-04-manajemen-kinerja", "hr-05-kompensasi-dan-aturan-ketenagakerjaan", "hr-06-engagement-dan-hubungan-karyawan", "hr-09-analisis-jabatan", "hr-10-payroll", "hr-07-people-analytics", "hr-11-perencanaan-tenaga-kerja", "hr-12-desain-organisasi", "hr-08-karier-dan-portofolio", "mk-02-biaya-dan-hasil-iklan", "mk-03-nilai-pelanggan", "mk-04-segmentasi-rfm", "mk-05-retensi-dan-kohort", "mk-06-atribusi-dan-anggaran", "sl-02-produk-dan-wilayah", "sl-03-perilaku-pembelian", "sl-04-target-dan-tim", "sl-05-pipeline-penjualan", "sl-06-meramal-penjualan", "ku-02-margin-dan-titik-impas", "ku-03-anggaran-dan-realisasi", "ku-04-arus-kas-dan-neraca", "ku-05-piutang-dan-persediaan", "ku-06-proyeksi-dan-kelayakan"];
export const PETA = {"analis": ["ed-l1", "da-l1", "sq-l1", "st-l1", "da-l2", "sq-l2", "pb-l1", "sl-l1", "pb-l2", "py-l1", "st-l2", "ed-l2"], "hr": ["hr-l1", "da-l1", "hr-l2", "st-l1", "da-l2", "hr-l3", "st-l2", "hr-l4"], "bisnis": ["da-l1", "sl-l1", "mk-l1", "ku-l1", "st-l1", "mk-l2", "sl-l2", "ku-l2", "pb-l1"]};
export const TAHAP = [["Bongkahan", "Masih berkulit. Warnanya baru mengintip."], ["Dipotong", "Kulitnya mulai lepas, warnanya mulai kelihatan."], ["Dibentuk", "Sudah melengkung, tinggal menghaluskan."], ["Digosok", "Cahaya sudah tembus. Hampir jadi."], ["Jadi cincin", "Dipoles, diikat perak, siap dipakai."]];
export const JALUR = {
 "da": {
  "nama": "Excel",
  "kelompok": "alat",
  "rumah": "excel",
  "level": [
   "Beginner",
   "Junior",
   "Intermediate",
   "Senior"
  ],
  "batu": "bacan",
  "nama_batu": "Bacan",
  "asal": "Halmahera Selatan, Maluku Utara",
  "kekuatan": "Membuat angka berantakan jadi jawaban.",
  "posisi": [
   "Merapikan data ke dalam tabel dan menjawab pertanyaan \"berapa\" dengan rumus.",
   "Menggabungkan tabel, membereskan data kotor, dan meringkas ribuan baris dengan PivotTable.",
   "Membuat dashboard satu halaman dan mengimpor data tanpa kerja ulang.",
   "Membangun model data, meramal, dan menghitung skenario."
  ]
 },
 "sq": {
  "nama": "SQL",
  "kelompok": "alat",
  "rumah": "sql",
  "level": [
   "Beginner",
   "Junior",
   "Intermediate",
   "Senior"
  ],
  "batu": "spiritus",
  "nama_batu": "Spiritus",
  "asal": "Baturaja, Sumatera Selatan",
  "kekuatan": "Bertanya langsung ke database.",
  "posisi": [
   "Mengambil, menyaring, dan meringkas data dari satu tabel.",
   "Menggabungkan beberapa tabel dan merancang tabel sendiri.",
   "Menulis query bertingkat, membandingkan antarwaktu, dan membaca kohort.",
   "Membuat query cepat, merancang model data, dan menjawab soal wawancara senior."
  ]
 },
 "py": {
  "nama": "Python",
  "kelompok": "alat",
  "rumah": "python",
  "level": [
   "Beginner",
   "Junior",
   "Intermediate",
   "Senior"
  ],
  "batu": "wonogiri",
  "nama_batu": "Fire Opal",
  "asal": "Wonogiri, Jawa Tengah",
  "kekuatan": "Kerja sekali, jalan berkali-kali.",
  "posisi": [
   "Menulis kode kecil, memahami pesan error, dan membuka data dengan pandas.",
   "Membersihkan, menggabungkan, dan menggambar data tanpa menyentuh Excel.",
   "Menarik data dari API dan database, dan membuat laporan yang jalan sendiri.",
   "Melatih model prediksi, menulis kode yang bisa dipercaya, dan merilis proyek akhir."
  ]
 },
 "pb": {
  "nama": "Power BI",
  "kelompok": "alat",
  "rumah": "power-bi",
  "level": [
   "Beginner",
   "Junior",
   "Intermediate",
   "Senior"
  ],
  "batu": "belimbing",
  "nama_batu": "Belimbing",
  "asal": "Nagan Raya, Aceh",
  "kekuatan": "Dashboard yang dibuka orang.",
  "posisi": [
   "Memuat data, membersihkannya, dan memilih visual yang tepat.",
   "Menyusun model bintang, menulis measure, dan membuat laporan yang bisa ditelusuri.",
   "Menguasai CALCULATE, membandingkan waktu, dan merancang satu layar yang terbaca dalam lima detik.",
   "Mempercepat model, mengatur siapa boleh melihat apa, dan menyelesaikan proyek portofolio."
  ]
 },
 "st": {
  "nama": "Statistik",
  "kelompok": "dasar",
  "rumah": "statistik",
  "level": [
   "Dasar",
   "Lanjut"
  ],
  "batu": "kecubung",
  "nama_batu": "Kecubung",
  "asal": "Ketapang, Kalimantan Barat",
  "kekuatan": "Membedakan pola dari kebetulan.",
  "posisi": [
   "Meringkas data dengan ukuran yang tepat dan menyebut seberapa pasti angkanya.",
   "Menguji dugaan, membaca hubungan antarvariabel, dan merancang eksperimen A/B."
  ]
 },
 "ed": {
  "nama": "EDA",
  "kelompok": "dasar",
  "rumah": "eda",
  "level": [
   "Dasar",
   "Lanjut"
  ],
  "batu": "kalimaya",
  "nama_batu": "Kalimaya",
  "asal": "Lebak, Banten",
  "kekuatan": "Mengenal data sebelum menyimpulkan.",
  "posisi": [
   "Memeriksa file yang baru diterima dan membaca satu kolom sampai tuntas.",
   "Membandingkan kelompok, menemukan keanehan, dan mengubah temuan jadi rekomendasi."
  ]
 },
 "hr": {
  "nama": "HR",
  "kelompok": "bisnis",
  "rumah": "hr",
  "level": [
   "Beginner",
   "Junior",
   "Intermediate",
   "Senior"
  ],
  "batu": "raflesia",
  "nama_batu": "Raflesia",
  "asal": "Bengkulu",
  "kekuatan": "Paham orang di balik datanya.",
  "posisi": [
   "Paham siklus kerja HR, dari membuka lowongan sampai karyawan betah.",
   "Mengelola kinerja, gaji, aturan kerja, dan hubungan karyawan.",
   "Menganalisis jabatan, menghitung payroll, dan memecahkan kasus turnover dengan data.",
   "Merencanakan tenaga kerja, merancang organisasi, dan jadi mitra bisnis."
  ]
 },
 "mk": {
  "nama": "Marketing",
  "kelompok": "bisnis",
  "rumah": "marketing",
  "level": [
   "Dasar",
   "Lanjut"
  ],
  "batu": "pancawarna",
  "nama_batu": "Pancawarna",
  "asal": "Garut, Jawa Barat",
  "kekuatan": "Tahu iklan mana yang membawa pembeli.",
  "posisi": [
   "Membaca corong, biaya, dan nilai pelanggan tanpa tertipu angka yang terlihat bagus.",
   "Mengelompokkan pelanggan, mengukur retensi, dan membagi anggaran iklan."
  ]
 },
 "sl": {
  "nama": "Sales",
  "kelompok": "bisnis",
  "rumah": "sales",
  "level": [
   "Dasar",
   "Lanjut"
  ],
  "batu": "solar",
  "nama_batu": "Bio Solar",
  "asal": "Nagan Raya, Aceh",
  "kekuatan": "Menjelaskan kenapa penjualan naik atau turun.",
  "posisi": [
   "Memecah penjualan jadi bagian yang bisa dijelaskan: pesanan, produk, wilayah, dan pembeli.",
   "Menilai target dengan adil, membaca pipeline, dan meramal penjualan."
  ]
 },
 "ku": {
  "nama": "Keuangan",
  "kelompok": "bisnis",
  "rumah": "keuangan",
  "level": [
   "Dasar",
   "Lanjut"
  ],
  "batu": "es",
  "nama_batu": "Kecubung Es",
  "asal": "Pontianak, Kalimantan Barat",
  "kekuatan": "Omzet naik belum tentu untung.",
  "posisi": [
   "Membaca laba rugi, menghitung titik impas, dan menjelaskan selisih anggaran.",
   "Mengikuti uangnya sampai ke kas, memeriksa piutang, dan menilai sebuah rencana."
  ]
 }
};
export const DISPLAY_ORDER = ["00-mulai-di-sini", "da-02-excel-fondasi", "da-03-excel-rumus-inti", "da-04-excel-lookup-tanggal-teks", "da-05-excel-data-cleaning", "da-06-excel-pivottable", "da-07-excel-visualisasi-dashboard", "da-10-power-query", "da-11-model-data-dan-dax", "da-12-skenario-dan-peramalan", "sq-01-mengambil-data", "sq-02-meringkas-data", "sq-05-teks-tanggal-kosong", "sq-03-menggabungkan-tabel", "sq-06-subquery-dan-himpunan", "sq-07-merancang-tabel", "sq-04-query-bertingkat", "sq-08-window-function", "sq-09-kohort-dan-funnel", "sq-10-query-cepat", "sq-11-model-dan-kualitas-data", "sq-12-kasus-senior", "py-01-dasar-python", "py-05-logika-fungsi-error", "py-02-pandas", "py-03-meringkas-dan-membersihkan", "py-06-tanggal-dan-teks", "py-04-grafik-dan-statistik", "py-08-sql-api-json", "py-09-laporan-otomatis", "py-10-machine-learning", "py-11-kode-yang-bisa-dipercaya", "py-12-proyek-akhir", "pb-01-laporan-pertama", "pb-02-membersihkan-di-power-query", "pb-03-visual-yang-tepat", "pb-04-model-bintang", "pb-05-measure-pertama", "pb-06-laporan-yang-bisa-ditelusuri", "pb-07-calculate-dan-konteks", "pb-08-membandingkan-waktu", "pb-09-satu-layar-lima-detik", "pb-10-model-yang-cepat", "pb-11-berbagi-dan-mengamankan", "pb-12-proyek-portofolio", "st-01-pusat-dan-sebaran", "st-02-peluang-dan-distribusi", "st-03-sampel-dan-ketidakpastian", "da-08-statistik-untuk-analis", "py-07-uji-hipotesis-dan-regresi", "st-04-eksperimen-ab", "da-01-apa-itu-data-analyst", "ed-01-kenalan-dengan-data", "ed-02-satu-kolom-dulu", "ed-03-membandingkan-kelompok", "ed-04-waktu-dan-keanehan", "da-09-langkah-berikutnya", "hr-01-peta-dunia-hr", "hr-02-rekrutmen-dan-seleksi", "hr-03-onboarding-dan-pengembangan", "hr-04-manajemen-kinerja", "hr-05-kompensasi-dan-aturan-ketenagakerjaan", "hr-06-engagement-dan-hubungan-karyawan", "hr-09-analisis-jabatan", "hr-10-payroll", "hr-07-people-analytics", "hr-11-perencanaan-tenaga-kerja", "hr-12-desain-organisasi", "hr-08-karier-dan-portofolio", "mk-01-corong-pemasaran", "mk-02-biaya-dan-hasil-iklan", "mk-03-nilai-pelanggan", "mk-04-segmentasi-rfm", "mk-05-retensi-dan-kohort", "mk-06-atribusi-dan-anggaran", "sl-01-membaca-penjualan", "sl-02-produk-dan-wilayah", "sl-03-perilaku-pembelian", "sl-04-target-dan-tim", "sl-05-pipeline-penjualan", "sl-06-meramal-penjualan", "ku-01-membaca-laba-rugi", "ku-02-margin-dan-titik-impas", "ku-03-anggaran-dan-realisasi", "ku-04-arus-kas-dan-neraca", "ku-05-piutang-dan-persediaan", "ku-06-proyeksi-dan-kelayakan", "kunci-jawaban"];
export const PRAKTIK = {"da-l1": "praktik-excel-1.html", "da-l2": "praktik-excel-2.html", "da-l3": "praktik-excel-3.html", "da-l4": "praktik-excel-4.html", "sq-l1": "praktik-sql-1.html", "sq-l2": "praktik-sql-2.html", "sq-l3": "praktik-sql-3.html", "sq-l4": "praktik-sql-4.html", "py-l1": "praktik-python-1.html", "py-l2": "praktik-python-2.html", "py-l3": "praktik-python-3.html", "py-l4": "praktik-python-4.html", "pb-l1": "praktik-power-bi-1.html", "pb-l2": "praktik-power-bi-2.html", "pb-l3": "praktik-power-bi-3.html", "pb-l4": "praktik-power-bi-4.html", "st-l1": "praktik-statistik-1.html", "st-l2": "praktik-statistik-2.html", "ed-l1": "praktik-eda-1.html", "ed-l2": "praktik-eda-2.html", "hr-l1": "praktik-hr-1.html", "hr-l2": "praktik-hr-2.html", "hr-l3": "praktik-hr-3.html", "hr-l4": "praktik-hr-4.html", "mk-l1": "praktik-marketing-1.html", "mk-l2": "praktik-marketing-2.html", "sl-l1": "praktik-sales-1.html", "sl-l2": "praktik-sales-2.html", "ku-l1": "praktik-keuangan-1.html", "ku-l2": "praktik-keuangan-2.html"};
export const PROYEK = [{"id": "01", "slug": "proyek-pesanan-ramai-uangnya-turun", "judul": "Pesanan ramai, uangnya turun", "tingkat": "Junior", "angka": 6, "rubrik": 8}, {"id": "02", "slug": "proyek-kampanye-mana-yang-dihentikan", "judul": "Kampanye mana yang dihentikan", "tingkat": "Junior", "angka": 6, "rubrik": 8}, {"id": "03", "slug": "proyek-checkout-baru", "judul": "Checkout baru, dipasang atau tidak", "tingkat": "Intermediate", "angka": 6, "rubrik": 8}, {"id": "04", "slug": "proyek-diskon-pelanggan-baru", "judul": "Diskon pelanggan baru", "tingkat": "Intermediate", "angka": 6, "rubrik": 8}, {"id": "05", "slug": "proyek-lima-ratus-hadiah", "judul": "Lima ratus hadiah akhir tahun", "tingkat": "Intermediate", "angka": 6, "rubrik": 8}, {"id": "06", "slug": "proyek-gudang-retur-penuh", "judul": "Gudang retur penuh", "tingkat": "Junior", "angka": 6, "rubrik": 8}, {"id": "07", "slug": "proyek-ongkir-luar-jawa", "judul": "Ongkir luar Jawa", "tingkat": "Intermediate", "angka": 6, "rubrik": 8}, {"id": "08", "slug": "proyek-angka-yang-tidak-pernah-cocok", "judul": "Angka yang tidak pernah cocok", "tingkat": "Junior", "angka": 6, "rubrik": 8}, {"id": "09", "slug": "proyek-stok-ramadan", "judul": "Stok Ramadan 2027", "tingkat": "Senior", "angka": 6, "rubrik": 8}, {"id": "10", "slug": "proyek-satu-layar-untuk-direksi", "judul": "Satu layar untuk direksi", "tingkat": "Senior", "angka": 6, "rubrik": 8}];
export const AMBANG = {"kuis": 7, "ujian": 7, "praktik": 6};
export const SOAL_PRAKTIK = 8;
export const EXAM_QUESTION_COUNT = 30;
export const STORAGE_KEY = 'coba-bdh:progress:v1';
