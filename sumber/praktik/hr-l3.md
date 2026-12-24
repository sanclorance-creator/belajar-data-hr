File yang dipakai: [latihan-hr-lanjutan.xlsx](latihan/latihan-hr-lanjutan.xlsx) untuk payroll dan bobot jabatan, [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx) untuk kasus turnover. Batas upah BPJS dan tabel TER mengikuti modul Payroll.

@@ Upah pokok yang dipecah
Sebuah perusahaan membayar upah pokok Rp4.200.000 dan tunjangan tetap Rp2.800.000.
? Persentase upah pokok | angka:0 | 100*4.2/7 | %
? Upah pokok terendah yang sah untuk jumlah yang sama | angka:0 | .75*7e6 | rupiah
? Upah lembur 2 jam di hari kerja | angka:0~2 | 7e6/173*3.5 | rupiah
! Upah pokok minimal 75% dari upah pokok ditambah tunjangan tetap. Dasar lembur adalah jumlah keduanya.
> Hanya {{0}}%, jadi melanggar. Upah pokoknya harus minimal Rp{{1}}. Lemburnya Rp{{2}}. Memecah upah tidak mengurangi biaya lembur, karena tunjangan tetap ikut dihitung.

@@ Payroll satu orang
Hitung gaji satu bulan biasa (bukan Desember) untuk Laras: status **K/1**, gaji pokok Rp10.000.000, tunjangan tetap Rp1.000.000, uang makan dan transport Rp900.000, tanpa lembur. JKK 0,24% dan JKM 0,30%.
? Bruto pajak | angka:0~2 | bersihin(10e6,1e6,9e5,'B')['bruto'] | rupiah
? Tarif TER | angka:2~0.01 | 100*bersihin(10e6,1e6,9e5,'B')['tarif'] | %
? PPh 21 | angka:0~5 | bersihin(10e6,1e6,9e5,'B')['pph'] | rupiah
? Ditransfer | angka:0~10 | bersihin(10e6,1e6,9e5,'B')['bersih'] | rupiah
! Bruto pajak ditambah iuran BPJS Kesehatan 4%, JKK, dan JKM dari perusahaan. K/1 masuk kategori B di sheet TER.
> Brutonya Rp{{0}}, tarif {{1}}%, pajaknya Rp{{2}}. Setelah potongan BPJS Kesehatan 1%, JHT 2%, dan JP 1%, yang ditransfer Rp{{3}}. Salah kategori TER adalah kesalahan payroll yang paling sering dan paling sulit disadari karyawannya.

@@ Total biaya, bukan gaji
Dari sheet **Payroll**, berapa total Biaya perusahaan untuk delapan orang itu, dan berapa kali lipatnya dibanding yang Diterima karyawan?
? Total biaya perusahaan | angka:0~2 | PAY['Biaya perusahaan'].sum() | rupiah
? Kali lipat dari yang diterima | angka:2 | PAY['Biaya perusahaan'].sum()/PAY['Diterima'].sum() | kali
? Kode karyawan dengan potongan persentase terbesar dari yang Dibayar kotor | teks | (lambda p:p.loc[(p['Jumlah potongan']/p['Dibayar kotor']).idxmax(),'Kode'])(PAY)
! Baris Total sudah ada, tapi hitung sendiri lalu cocokkan. Untuk potongan, bagi Jumlah potongan dengan Dibayar kotor.
> Totalnya Rp{{0}}, atau {{1}} kali yang diterima karyawan. Potongan terbesar menurut persentase dialami {{2}}. Saat menyusun anggaran, angka pertamalah yang dipakai, bukan jumlah gaji pokok.

@@ Batas lembur seminggu
Dari sheet **Lembur** (November 2026), cari karyawan yang lemburnya melewati **4 jam di hari kerja**, dan orang dengan total jam lembur terbanyak bulan itu.
? Kejadian lebih dari 4 jam di hari kerja | angka:0 | len(LB[(LB.Hari=='Kerja')&(LB.Jam>4)]) | kejadian
? Kode dengan jam terbanyak | teks | LB.groupby('Kode').Jam.sum().idxmax()
? Jumlah jamnya | angka:0 | LB.groupby('Kode').Jam.sum().max() | jam
! PivotTable: Kode di Rows, Jam sebagai Sum. Untuk batas harian, saring Hari = Kerja lebih dulu.
> Ada {{0}} pelanggaran batas harian. {{1}} paling banyak lembur, {{2}} jam. Nol pelanggaran pun tetap layak dilaporkan, karena artinya sudah diperiksa.

@@ Menilai jabatan baru
Jabatan baru **Spesialis People Analytics** dinilai panel: Pengetahuan 4, Masalah 4, Tanggung jawab 3, Kondisi kerja 1. Pakai bobot dan rumus di sheet **Bobot_Jabatan** (poin = nilai tertimbang x 200).
? Poin | angka:0 | (4*.35+4*.25+3*.3+1*.1)*200 | poin
? Gaji menurut garis, dengan rumus yang sama seperti di sheet | angka:0~20000 | (lambda b:np.exp(np.polyval(np.polyfit(b['Poin'].astype(float),np.log(b['Gaji sekarang'].astype(float)),1),(4*.35+4*.25+3*.3+1*.1)*200)))(pd.read_excel(A/'latihan/latihan-hr-lanjutan.xlsx',sheet_name='Bobot_Jabatan',header=3).iloc[:8]) | rupiah
! Isi nilai jabatan ini di baris kosong paling bawah, lalu salin rumus kolom Poin dan kolom Gaji menurut garis. Pastikan rentang delapan jabatannya terkunci.
> Poinnya {{0}} dan gaji menurut garis sekitar Rp{{1}}. Garisnya melengkung (LN dan EXP), karena gaji antarlevel naik menurut persen, bukan menurut rupiah yang sama. Garis itu dibuat dari gaji yang sekarang, jadi ia menjaga keadilan di dalam perusahaan. Untuk memastikan orangnya mau datang, bandingkan juga dengan harga pasar.

@@ Dari tugas ke syarat
Kamu menyusun uraian jabatan **Admin Gudang**. Pilih yang paling tepat.
? Pernyataan tugas yang baik | pilih | Mencatat barang masuk dan keluar di sistem setiap hari supaya stok sesuai dengan fisik | Bertanggung jawab atas gudang;Rajin mengurus barang;Membantu pekerjaan gudang bila diperlukan
? Syarat "minimal S1" untuk jabatan ini sebaiknya | pilih | Dihapus, kecuali terbukti tugasnya tidak bisa dikerjakan tanpa itu | Dipertahankan supaya pelamarnya sedikit;Dinaikkan jadi S2;Diganti "berpenampilan menarik"
? Kompetensi yang bisa diamati | pilih | Menemukan dan melaporkan selisih stok sebelum tutup hari | Berjiwa teliti;Punya semangat tinggi;Memiliki integritas
! Tugas yang baik memuat kata kerja, objek, dan tujuannya. Syarat harus bisa dilacak ke tugas.
> Kata kerja, objek, tujuan: ketiganya ada di jawaban pertama. Syarat yang tidak terhubung ke tugas hanya membuang pelamar bagus. Kompetensi ditulis sebagai perilaku yang bisa dilihat dua orang berbeda dengan kesimpulan yang sama.

@@ Kenapa Sales banyak pergi
Kepala Sales yakin orang pergi karena gaji. Periksa di sheet **Karyawan** untuk Sales yang sudah **Keluar**: alasan apa yang terbanyak? Lalu lihat sheet **Survei** untuk Sales.
? Alasan keluar terbanyak di Sales | teks | K[(K.Departemen=='Sales')&(K.Status=='Keluar')].Alasan_Keluar.value_counts().index[0]
? Persennya dari yang keluar di Sales | angka:0 | (lambda s:100*s.value_counts(normalize=True).iloc[0])(K[(K.Departemen=='Sales')&(K.Status=='Keluar')].Alasan_Keluar) | %
? Rata-rata Q4 (umpan balik atasan) di Sales | angka:2 | S[S.Departemen=='Sales'].Q4.mean() |
? Rata-rata Q4 di departemen lain | angka:2 | S[S.Departemen!='Sales'].Q4.mean() |
! PivotTable untuk alasan. AVERAGEIFS untuk Q4, dan "<>Sales" untuk departemen lain.
> Saat pamit, {{1}}% menyebut {{0}}, jadi kepala Sales tidak sepenuhnya salah. Tapi survei anonim bercerita lain: umpan balik atasan di Sales bernilai {{2}}, di tempat lain {{3}}. Orang yang pamit cenderung memberi alasan yang aman, dan "atasan saya bermasalah" jarang diucapkan ke atasannya sendiri. Laporkan kedua sumbernya, lalu periksa keduanya sebelum mengusulkan apa pun.

@@ Biaya orang pergi
Pakai perkiraan modul People analytics: satu orang Sales yang pergi menghabiskan Rp33.200.000. Hitung untuk karyawan Sales yang keluar selama **2026**.
? Orang Sales yang keluar 2026 | angka:0 | len(K[(K.Departemen=='Sales')&(K.Tanggal_Keluar>='2026-01-01')]) | orang
? Biayanya | angka:0 | len(K[(K.Departemen=='Sales')&(K.Tanggal_Keluar>='2026-01-01')])*33.2e6 | rupiah
? Pelatihan supervisor Rp55.000.000. Minimal orang yang harus batal pergi supaya impas | angka:0 | math.ceil(55/33.2) | orang
! Impas: biaya pelatihan dibagi biaya satu orang pergi, dibulatkan ke atas.
> {{0}} orang, biayanya Rp{{1}}. Pelatihannya impas kalau {{2}} orang saja batal pergi. Tulis semua asumsinya di halaman yang sama, supaya yang diperdebatkan asumsinya, bukan kejujuranmu.
