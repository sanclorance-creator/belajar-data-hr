Buka [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx), lalu kerjakan di sheet **Karyawan**. Semua soal di level ini bisa dijawab dengan rumus dari modul Fondasi Excel dan Rumus inti, tanpa PivotTable.

@@ Siapa yang masih bekerja
Atasanmu membuka rapat dengan pertanyaan paling dasar: dari semua nama di daftar, berapa yang masih bekerja dan berapa persennya?
? Karyawan aktif | angka:0 | len(AK) | orang
? Persen dari semua nama | angka:1 | 100*len(AK)/len(K) | %
! Kolom Status hanya berisi dua nilai. Untuk persennya, bagi dengan jumlah semua ID, bukan jumlah baris sheet.
> `=COUNTIFS(K:K,"Aktif")` menghasilkan {{0}}. Untuk persennya, `=COUNTIFS(K:K,"Aktif")/(COUNTA(A:A)-1)` menghasilkan {{1}}%. Dikurangi satu karena COUNTA ikut menghitung judul kolom.

@@ Gaji Staff di Sales
Tim Sales merasa gajinya di bawah departemen lain. Hitung rata-rata gaji pokok karyawan **aktif** ber-level **Staff** di departemen Sales, dan bandingkan dengan Staff aktif di semua departemen.
? Rata-rata Staff di Sales | angka:0~1 | AK[(AK.Departemen=='Sales')&(AK.Level=='Staff')].Gaji_Pokok.mean() | rupiah
? Rata-rata Staff di semua departemen | angka:0~1 | AK[AK.Level=='Staff'].Gaji_Pokok.mean() | rupiah
! AVERAGEIFS menerima banyak syarat sekaligus. Kolom yang dirata-rata ditulis paling depan.
> `=AVERAGEIFS(M:M,F:F,"Sales",G:G,"Staff",K:K,"Aktif")` menghasilkan Rp{{0}}. Tanpa syarat departemen hasilnya Rp{{1}}. Jangan lupa syarat Aktif: gaji orang yang sudah keluar beberapa tahun lalu akan menarik rata-ratanya.

@@ Yang bergabung sepanjang 2025
HR ingin tahu seberapa awet perekrutan tahun lalu. Dari semua orang yang masuk antara 1 Januari dan 31 Desember 2025, berapa yang sekarang sudah keluar?
? Masuk di 2025 | angka:0 | ((K.Tanggal_Masuk>='2025-01-01')&(K.Tanggal_Masuk<='2025-12-31')).sum() | orang
? Dari mereka, yang sudah keluar | angka:0 | ((K.Tanggal_Masuk>='2025-01-01')&(K.Tanggal_Masuk<='2025-12-31')&(K.Status=='Keluar')).sum() | orang
! Rentang tanggal butuh dua syarat pada kolom yang sama: mulai dari dan sampai dengan. Tulis tanggalnya dengan DATE.
> `=COUNTIFS(I:I,">="&DATE(2025,1,1),I:I,"<="&DATE(2025,12,31))` menghasilkan {{0}}. Tambahkan `,K:K,"Keluar"` dan hasilnya {{1}}. Menulis tanggal dengan DATE lebih aman daripada mengetik "1/1/2025", karena arti urutannya bisa berbeda di tiap komputer.

@@ Bergaji di atas rata-rata
Berapa karyawan aktif yang gajinya di atas rata-rata gaji semua karyawan aktif? Banyak orang menebak setengahnya. Buktikan.
? Jumlah orang | angka:0 | (AK.Gaji_Pokok>AK.Gaji_Pokok.mean()).sum() | orang
? Persen dari karyawan aktif | angka:1 | 100*(AK.Gaji_Pokok>AK.Gaji_Pokok.mean()).mean() | %
! Hitung rata-ratanya di satu sel dulu. Di COUNTIFS, gabungkan tanda lebih besar dengan alamat selnya memakai tanda &.
> Misalkan rata-ratanya ada di S1: `=AVERAGEIFS(M:M,K:K,"Aktif")`. Lalu `=COUNTIFS(K:K,"Aktif",M:M,">"&S1)` menghasilkan {{0}} orang atau {{1}}%. Bukan setengahnya, karena beberapa gaji yang sangat besar menarik rata-rata ke atas. Ini alasan median lebih sering dipakai untuk membahas gaji.

@@ Kinerja bagus, semangat rendah
Orang yang paling rugi kalau pergi adalah yang kerjanya bagus tapi semangatnya sudah turun. Hitung karyawan **aktif** dengan **Rating_Kinerja 4 atau 5** dan **Skor_Engagement di bawah 3,5**. Lalu sebutkan departemen yang paling banyak memilikinya.
? Jumlah orang | angka:0 | len(AK[(AK.Rating_Kinerja>=4)&(AK.Skor_Engagement<3.5)]) | orang
? Departemen terbanyak | teks | AK[(AK.Rating_Kinerja>=4)&(AK.Skor_Engagement<3.5)].Departemen.value_counts().index[0]
! Buat tabel kecil berisi nama departemen, lalu satu rumus COUNTIFS dengan empat syarat yang ditarik ke bawah.
> `=COUNTIFS(K:K,"Aktif",N:N,">=4",O:O,"<3.5")` menghasilkan {{0}}. Tambahkan syarat `F:F,U2` dan tarik ke bawah untuk tiap departemen. Yang terbanyak {{1}}. Angka seperti ini lebih berguna daripada rata-rata engagement satu perusahaan, karena langsung menunjuk siapa yang perlu diajak bicara.

@@ Tabel level dan kota
Buat tabel silang dengan **satu rumus** yang ditarik ke kanan dan ke bawah: baris berisi level, kolom berisi kota, isinya jumlah karyawan aktif. Dari tabel itu, jawab dua pertanyaan ini.
? Staff aktif di Bandung | angka:0 | len(AK[(AK.Level=='Staff')&(AK.Kota=='Bandung')]) | orang
? Kota dengan orang aktif paling sedikit | teks | AK.Kota.value_counts().index[-1]
! Kunci kolom untuk nama level dan kunci baris untuk nama kota: $U2 dan V$1.
> Rumusnya `=COUNTIFS($G:$G,$U2,$H:$H,V$1,$K:$K,"Aktif")`. Staff di Bandung ada {{0}} orang, dan kota yang paling sedikit adalah {{1}}. Kalau angkanya aneh setelah ditarik, hampir selalu tanda dolarnya yang salah tempat.

@@ Biaya gaji sebulan
Berapa total gaji pokok yang dibayar perusahaan tiap bulan untuk karyawan aktif, dan berapa persen yang mengalir ke departemen terbesar?
? Total gaji karyawan aktif | angka:0~1 | AK.Gaji_Pokok.sum() | rupiah
? Departemen dengan total terbesar | teks | AK.groupby('Departemen').Gaji_Pokok.sum().idxmax()
? Bagiannya | angka:1 | 100*AK.groupby('Departemen').Gaji_Pokok.sum().max()/AK.Gaji_Pokok.sum() | %
! SUMIFS sekali untuk semua, lalu SUMIFS lagi per departemen.
> `=SUMIFS(M:M,K:K,"Aktif")` menghasilkan Rp{{0}}. Departemen terbesar {{1}} dengan {{2}}%. Departemen dengan orang terbanyak belum tentu departemen dengan gaji terbesar, jadi hitung dua-duanya sebelum bicara soal anggaran.

@@ Kelompok absen
Buat kolom bantu yang mengelompokkan **Hari_Absen_2026** untuk karyawan aktif: "Rendah" untuk 0 sampai 1 hari, "Sedang" untuk 2 sampai 4, dan "Tinggi" untuk 5 ke atas. Berapa orang di kelompok Tinggi, dan berapa rata-rata engagement mereka?
? Orang di kelompok Tinggi | angka:0 | (AK.Hari_Absen_2026>=5).sum() | orang
? Rata-rata engagement mereka | angka:2 | AK[AK.Hari_Absen_2026>=5].Skor_Engagement.mean() |
? Rata-rata engagement kelompok Rendah | angka:2 | AK[AK.Hari_Absen_2026<=1].Skor_Engagement.mean() |
! IF bertingkat dari yang terbesar: kalau 5 ke atas, kalau tidak lalu 2 ke atas, sisanya Rendah.
> Kolom bantunya `=IF(K2<>"Aktif","",IF(P2>=5,"Tinggi",IF(P2>=2,"Sedang","Rendah")))`. Kelompok Tinggi berisi {{0}} orang dengan engagement {{1}}, sedangkan kelompok Rendah {{2}}. Bedanya ada, tapi belum menjawab mana yang menyebabkan mana.
