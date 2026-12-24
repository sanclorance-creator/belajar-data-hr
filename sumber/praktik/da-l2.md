Pakai [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx). Kali ini semua sheet terpakai, dan tidak selalu disebut harus memakai rumus apa. Anggap hari ini **1 Desember 2026**.

@@ Umur tim IT
Kepala IT khawatir timnya terlalu muda. Hitung usia dalam tahun penuh per 1 Desember 2026 untuk semua karyawan IT yang aktif.
? Rata-rata usia | angka:1 | usia(AK[AK.Departemen=='IT'].Tanggal_Lahir).mean() | tahun
? Yang paling tua | angka:0 | usia(AK[AK.Departemen=='IT'].Tanggal_Lahir).max() | tahun
! DATEDIF menghitung tahun penuh. Membagi selisih hari dengan 365 akan meleset untuk orang yang ulang tahunnya sebentar lagi.
> Kolom bantu `=DATEDIF(D2,DATE(2026,12,1),"y")`, lalu `=AVERAGEIFS` dengan syarat IT dan Aktif: {{0}} tahun, dan yang tertua {{1}} tahun.

@@ Masa kerja lima tahun
Karyawan aktif yang sudah bekerja **minimal lima tahun penuh** berhak istirahat panjang. Berapa orang, dan berapa di antaranya di Operasional?
? Semua departemen | angka:0 | (usia(AK.Tanggal_Masuk)>=5).sum() | orang
? Operasional saja | angka:0 | (usia(AK[AK.Departemen=='Operasional'].Tanggal_Masuk)>=5).sum() | orang
! Masa kerja dihitung dengan cara yang sama seperti usia, hanya tanggal awalnya berbeda. Bisa juga tanpa kolom bantu: masuk paling lambat 1 Desember 2021.
> Cara pendeknya `=COUNTIFS(K:K,"Aktif",I:I,"<="&DATE(2021,12,1))` yang menghasilkan {{0}}. Tambahkan syarat Operasional untuk mendapat {{1}}.

@@ Membersihkan Data_Kotor
Sheet **Data_Kotor** berisi ekspor dari sistem lama. Rapikan, lalu hapus baris yang orangnya tercatat dua kali.
? Baris setelah bersih | angka:0 | X.ID.nunique() | orang
? Orang di Marketing | angka:0 | (K[K.ID.isin(X.ID)].Departemen=='Marketing').sum() | orang
? Rata-rata gaji mereka semua | angka:0~1 | K[K.ID.isin(X.ID)].Gaji_Pokok.mean() | rupiah
! "Mkt", "marketing", dan "Marketing" adalah satu departemen. Untuk gaji, buang Rp, titik, dan spasi sebelum mengubahnya jadi angka.
> Kunci duplikatnya kolom ID, bukan nama, karena ejaan nama bisa berbeda. Setelah Remove Duplicates tersisa {{0}} orang. Dengan tabel pemetaan departemen, Marketing berisi {{1}} orang. Gaji dibersihkan dengan `=VALUE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(G2,"Rp",""),".","")," ",""))` untuk yang berupa teks, dan rata-ratanya Rp{{2}}.

@@ Mencocokkan dua daftar
Bandingkan kota di Data_Kotor yang **kosong** dengan sheet Karyawan memakai ID. Kota mana yang seharusnya mengisi KRY-0229 dan KRY-0226?
? Kota KRY-0229 | teks | K.set_index('ID').Kota['KRY-0229']
? Kota KRY-0226 | teks | K.set_index('ID').Kota['KRY-0226']
! VLOOKUP dengan argumen terakhir FALSE, atau INDEX dan MATCH.
> `=INDEX(Karyawan!H:H,MATCH("KRY-0229",Karyawan!A:A,0))` menghasilkan {{0}}, dan untuk KRY-0226 hasilnya {{1}}. Mengisi nilai kosong dari sumber lain yang lebih dipercaya selalu lebih baik daripada menebak atau menghapus barisnya.

@@ Dari melamar sampai ditawari
Di sheet **Rekrutmen**, hitung berapa hari rata-rata dari Tgl_Melamar sampai Tgl_Offer untuk kandidat yang mendapat tawaran. Bandingkan yang tercepat dan yang terlama menurut departemen.
? Rata-rata semua | angka:1 | (R.Tgl_Offer-R.Tgl_Melamar).dt.days.mean() | hari
? Departemen paling lama | teks | (R.Tgl_Offer-R.Tgl_Melamar).dt.days.groupby(R.Departemen).mean().idxmax()
? Rata-ratanya | angka:1 | (R.Tgl_Offer-R.Tgl_Melamar).dt.days.groupby(R.Departemen).mean().max() | hari
! Kandidat tanpa tanggal offer harus dibiarkan kosong, bukan dihitung nol.
> Kolom bantu `=IF(I2="","",I2-E2)`. AVERAGE otomatis melewati teks kosong, hasilnya {{0}} hari. PivotTable dengan Departemen di Rows dan kolom bantu sebagai Average menunjukkan {{1}} paling lama, {{2}} hari. Sebelum menegur timnya, lihat jumlahnya: di HR baru dua kandidat yang ditawari, jadi angka itu belum bisa disebut kebiasaan.

@@ Sumber pelamar terbaik
Anggaran iklan lowongan mau dipindah ke sumber yang paling manjur. Sumber mana yang persentase **Diterima**-nya paling tinggi? Bandingkan juga jumlah orang yang diterima dari Jobstreet, sumber dengan pelamar terbanyak.
? Persentase tertinggi | teks | R.groupby('Sumber').Status_Akhir.apply(lambda s:(s=='Diterima').mean()).idxmax()
? Persentasenya | angka:1 | 100*R.groupby('Sumber').Status_Akhir.apply(lambda s:(s=='Diterima').mean()).max() | %
? Diterima dari Jobstreet | angka:0 | ((R.Sumber=='Jobstreet')&(R.Status_Akhir=='Diterima')).sum() | orang
! PivotTable: Sumber di Rows, Status_Akhir di Columns, lalu tampilkan sebagai persentase baris.
> Pakai Show Values As, % of Row Total. {{0}} tertinggi dengan {{1}}%. Dari Jobstreet yang diterima {{2}} orang, sama banyaknya, padahal pelamarnya dua setengah kali lipat. Artinya dua setengah kali lipat juga waktu yang habis untuk menyaring.

@@ Turnover per departemen
Hitung turnover rate 2026 untuk tiap departemen dengan rumus di modul PivotTable: keluar selama 2026 dibagi rata-rata headcount awal tahun dan sekarang.
? Seluruh perusahaan | angka:1 | turnover(K) | %
? Departemen tertinggi | teks | K.groupby('Departemen').apply(turnover).idxmax()
? Turnover-nya | angka:1 | K.groupby('Departemen').apply(turnover).max() | %
! Headcount awal terdiri dari dua kelompok yang dijumlahkan: yang belum pernah keluar, dan yang keluarnya baru di 2026. Dua-duanya harus sudah masuk sebelum 1 Januari 2026.
> Untuk seluruh perusahaan hasilnya {{0}}%. Yang tertinggi {{1}}, {{2}}%. Menghitung jumlah orang keluar saja akan menunjuk departemen terbesar, padahal yang perlu ditolong adalah yang paling cepat bocor.

@@ Alasan keluar menurut umur
Kelompokkan karyawan yang **keluar** menurut usia **saat keluar**: di bawah 30, dan 30 ke atas. Apa alasan terbanyak di tiap kelompok?
? Keluar saat berusia di bawah 30 | angka:0 | (lambda k:((k.Tanggal_Keluar-k.Tanggal_Lahir).dt.days/365.25<30).sum())(K[K.Status=='Keluar']) | orang
? Alasan terbanyak di bawah 30 | teks | (lambda k:k[(k.Tanggal_Keluar-k.Tanggal_Lahir).dt.days/365.25<30].Alasan_Keluar.value_counts().index[0])(K[K.Status=='Keluar'])
? Alasan terbanyak 30 ke atas | teks | (lambda k:k[(k.Tanggal_Keluar-k.Tanggal_Lahir).dt.days/365.25>=30].Alasan_Keluar.value_counts().index[0])(K[K.Status=='Keluar'])
! DATEDIF dari Tanggal_Lahir ke Tanggal_Keluar, bukan ke hari ini.
> Kolom bantu `=IF(K2="Keluar",DATEDIF(D2,J2,"y"),"")`, lalu IF untuk kelompoknya, lalu PivotTable. Di bawah 30 ada {{0}} orang dengan alasan terbanyak {{1}}. Untuk 30 ke atas, {{2}}.
