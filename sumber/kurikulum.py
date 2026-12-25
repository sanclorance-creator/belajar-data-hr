"""Kurikulum: 4 batu (jalur) x 4 level x 3 modul. Satu-satunya tempat mengatur urutan belajar, nama, dan kemampuan."""

LEVEL = ['Beginner', 'Junior', 'Intermediate', 'Senior']
# keadaan batu saat berada di level itu; indeks 4 = semua level lulus
TAHAP = [('Bongkahan', 'Masih berkulit. Warnanya baru mengintip.'),
         ('Dipotong', 'Kulitnya mulai lepas, warnanya mulai kelihatan.'),
         ('Dibentuk', 'Sudah melengkung, tinggal menghaluskan.'),
         ('Digosok', 'Cahaya sudah tembus. Hampir jadi.'),
         ('Jadi cincin', 'Dipoles, diikat perak, siap dipakai.')]

JALUR = {
 'da': dict(nama='Excel', batu='bacan', nama_batu='Bacan', asal='Halmahera Selatan, Maluku Utara',
   kekuatan='Membuat angka berantakan jadi jawaban.',
   desk='Dari sel pertama sampai model data dan peramalan, dengan cara berpikir data analyst.',
   posisi=['Merapikan data ke dalam tabel dan menjawab pertanyaan "berapa" dengan rumus.',
           'Menggabungkan tabel, membereskan data kotor, dan meringkas ribuan baris dengan PivotTable.',
           'Membuat dashboard, menguji dugaan dengan statistik, dan mengimpor data tanpa kerja ulang.',
           'Membangun model data, meramal, menghitung skenario, dan meyakinkan atasan dengan angka.']),
 'sq': dict(nama='SQL', batu='spiritus', nama_batu='Spiritus', asal='Baturaja, Sumatera Selatan',
   kekuatan='Bertanya langsung ke database.',
   desk='Semua query di materi ini bisa kamu jalankan dan ubah di halamannya, tanpa memasang apa pun.',
   posisi=['Mengambil, menyaring, dan meringkas data dari satu tabel.',
           'Menggabungkan beberapa tabel dan merancang tabel sendiri.',
           'Menulis query bertingkat, membandingkan antarwaktu, dan membaca kohort.',
           'Membuat query cepat, merancang model data, dan menjawab soal wawancara senior.']),
 'py': dict(nama='Python', batu='wonogiri', nama_batu='Fire Opal', asal='Wonogiri, Jawa Tengah',
   kekuatan='Kerja sekali, jalan berkali-kali.',
   desk='Mulai dari baris kode pertama sampai model prediksi dan aplikasi yang bisa dibuka orang lain.',
   posisi=['Menulis kode kecil, memahami pesan error, dan membuka data dengan pandas.',
           'Membersihkan, menggabungkan, dan menggambar data tanpa menyentuh Excel.',
           'Menguji hipotesis, menarik data dari API dan database, dan membuat laporan yang jalan sendiri.',
           'Melatih model prediksi, menulis kode yang bisa dipercaya, dan merilis proyek akhir.']),
 'hr': dict(nama='HR', batu='raflesia', nama_batu='Raflesia', asal='Bengkulu',
   kekuatan='Paham orang di balik datanya.',
   desk='Rekrutmen, kinerja, gaji, dan aturan kerja terbaru, sampai people analytics dan strategi.',
   posisi=['Paham siklus kerja HR, dari membuka lowongan sampai karyawan betah.',
           'Mengelola kinerja, gaji, aturan kerja, dan hubungan karyawan.',
           'Menganalisis jabatan, menghitung payroll, dan memecahkan kasus turnover dengan data.',
           'Merencanakan tenaga kerja, merancang organisasi, dan jadi mitra bisnis.']),
}

# jalur -> level -> [(slug, menit, judul, [kemampuan])]
MODUL = {
'da': [[
 ('da-01-apa-itu-data-analyst', 45, 'Apa itu data analyst', ['Menjelaskan kerja data analyst dengan bahasa sederhana', 'Membedakan empat jenis analisis', 'Mengubah pertanyaan kabur jadi pertanyaan yang bisa dihitung']),
 ('da-02-excel-fondasi', 120, 'Fondasi Excel', ['Menyusun data jadi Excel Table yang rapi', 'Mengunci sel dengan tanda dolar secara tepat', 'Membaca arti pesan error Excel']),
 ('da-03-excel-rumus-inti', 150, 'Rumus inti', ['Menghitung dengan COUNTIFS, SUMIFS, dan AVERAGEIFS', 'Membuat tabel ringkasan dengan satu rumus', 'Menulis logika IF bertingkat tanpa bingung']),
],[
 ('da-04-excel-lookup-tanggal-teks', 180, 'Lookup, tanggal, teks', ['Mengambil data antartabel dengan VLOOKUP dan INDEX MATCH', 'Menghitung usia dan masa kerja', 'Memecah dan menggabungkan teks']),
 ('da-05-excel-data-cleaning', 180, 'Data cleaning', ['Menemukan duplikat, spasi liar, dan format campur', 'Menstandarkan kategori dengan tabel pemetaan', 'Mencatat perubahan supaya bisa diperiksa orang lain']),
 ('da-06-excel-pivottable', 150, 'PivotTable', ['Meringkas ribuan baris tanpa rumus', 'Menampilkan persentase dan kelompok umur', 'Menghitung turnover rate dengan benar']),
],[
 ('da-07-excel-visualisasi-dashboard', 180, 'Visualisasi & dashboard', ['Memilih grafik dari pertanyaannya', 'Merancang dashboard satu halaman', 'Mengenali grafik yang menipu']),
 ('da-08-statistik-untuk-analis', 180, 'Statistik untuk analis', ['Membaca mean, median, dan simpangan baku', 'Menguji beda dua kelompok dengan T.TEST', 'Melaporkan effect size, bukan cuma p-value']),
 ('da-10-power-query', 150, 'Power Query', ['Menggabungkan banyak file sekaligus', 'Mengubah tabel melebar jadi memanjang', 'Memperbarui laporan bulanan dengan sekali klik']),
],[
 ('da-11-model-data-dan-dax', 180, 'Model data & DAX', ['Menghubungkan tabel lewat relasi', 'Menulis measure dengan CALCULATE', 'Membandingkan angka antarperiode']),
 ('da-12-skenario-dan-peramalan', 150, 'Skenario & peramalan', ['Menghitung skenario dengan Data Table dan Goal Seek', 'Mencari pilihan terbaik dengan Solver', 'Meramal dan mengukur kesalahan ramalan']),
 ('da-09-langkah-berikutnya', 80, 'Dari angka ke keputusan', ['Membedah masalah bisnis jadi pohon pertanyaan', 'Merancang dan membaca uji A/B', 'Menulis rekomendasi satu halaman']),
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
 ('py-07-uji-hipotesis-dan-regresi', 100, 'Uji hipotesis & regresi', ['Memilih uji statistik yang tepat', 'Melaporkan selang kepercayaan dan effect size', 'Membaca hasil regresi']),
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
}

# Jalur tambahan di luar empat batu: tidak punya batu, tidak punya ujian level, dan tidak dihitung untuk cincin.
BONUS = {'pb': dict(nama='Power BI', kekuatan='Dashboard yang dibuka orang, bukan yang dipamerkan.',
   desk='Dari file CSV sampai dashboard yang cepat, aman, dan layak masuk portofolio. Semua angkanya bisa kamu cocokkan.',
   posisi=['Memuat data, membersihkannya, dan memilih visual yang tepat.', 'Menyusun model bintang, menulis measure, dan membuat laporan yang bisa ditelusuri.',
           'Menguasai CALCULATE, membandingkan waktu, dan merancang satu layar yang terbaca dalam lima detik.', 'Mempercepat model, mengatur siapa boleh melihat apa, dan menyelesaikan proyek portofolio.'])}
MODUL_BONUS = {'pb': [[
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
]]}

# URUTAN TIDAK BOLEH DIUBAH: dipakai Kunci Progres. Halaman baru hanya boleh ditambah di AKHIR.
URUTAN_KODE = ['00-mulai-di-sini', 'da-01', 'da-02', 'da-03', 'da-04', 'da-05', 'da-06', 'da-07', 'da-08', 'da-09',
 'hr-01', 'hr-02', 'hr-03', 'hr-04', 'hr-05', 'hr-06', 'hr-07', 'hr-08', 'kunci-jawaban',
 'sq-01', 'sq-02', 'sq-03', 'sq-04', 'py-01', 'py-02', 'py-03', 'py-04',
 # versi 3 (Desember 2026)
 'da-10', 'da-11', 'da-12', 'sq-05', 'sq-06', 'sq-07', 'sq-08', 'sq-09', 'sq-10', 'sq-11', 'sq-12',
 'py-05', 'py-06', 'py-07', 'py-08', 'py-09', 'py-10', 'py-11', 'py-12', 'hr-09', 'hr-10', 'hr-11', 'hr-12',
 # jalur tambahan
 'pb-01', 'pb-02', 'pb-03', 'pb-04', 'pb-05', 'pb-06', 'pb-07', 'pb-08', 'pb-09', 'pb-10', 'pb-11', 'pb-12']
V1 = dict(pages=19, quizzes=17)
V2 = dict(pages=27, quizzes=25)
V3 = dict(pages=50, quizzes=48, levels=16)
AMBANG_KUIS = 7      # dari 10
SOAL_KUIS = 30       # isi bank per modul, sekali kuis keluar 10
AMBANG_UJIAN = 7     # dari 10 soal ujian naik level
AMBANG_PRAKTIK = 6   # dari 8 soal ujian praktik
SOAL_PRAKTIK = 8
LANGKAH = 32         # 4 level x (3 modul dibaca + 3 kuis + ujian teori + ujian praktik)

def semua(daftar=None, modul=None):
    """Daftar semua modul empat batu dalam urutan belajar. semua(BONUS, MODUL_BONUS) untuk jalur tambahan."""
    out = []; daftar = daftar or JALUR; modul = modul or MODUL
    for j in daftar:
        for lv, L in enumerate(modul[j]):
            for i, (slug, menit, judul, bisa) in enumerate(L):
                out.append(dict(slug=slug, jalur=j, level=lv + 1, nomor=i + 1, kode=f"{daftar[j]['nama']} {lv+1}.{i+1}", menit=menit, judul=judul, bisa=bisa))
    return out

if __name__ == '__main__':
    M = semua(); assert len(M) == 48 and len({m['slug'] for m in M}) == 48
    k = {m['slug'][:5] for m in M}; assert k | {'00-mulai-di-sini', 'kunci-jawaban'} == set(URUTAN_KODE), k ^ set(URUTAN_KODE)
    print(len(M), 'modul,', sum(m['menit'] for m in M) // 60, 'jam belajar')
