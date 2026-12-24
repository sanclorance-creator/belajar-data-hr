judul: Lima ratus hadiah akhir tahun
tingkat: Intermediate
jam: 5 sampai 7 jam
alat: SQL, Python, atau PivotTable
ringkas: Ada anggaran untuk 500 hadiah. Tentukan siapa yang menerima, dan buktikan kenapa bukan pelanggan terbesar.
dari: Mbak Sinta, layanan pelanggan
=== PESAN
Direksi setuju kita kirim 500 hadiah akhir tahun ke pelanggan. Isinya paket dapur kecil, kira-kira Rp60.000 satu orang.

Awalnya mau saya kirim ke 500 yang belanjanya paling banyak. Tapi teman saya bilang itu buang uang, karena mereka toh tetap belanja. Menurut datanya bagaimana? Saya butuh daftar namanya hari Jumat.
=== SERAHKAN
- Daftar 500 pelanggan (file atau tabel) dengan alasan pemilihannya dalam dua kalimat.
- Pembagian pelanggan jadi empat sampai enam kelompok, dengan jumlah orang dan nilai belanjanya.
- Cara mengukur bulan Maret nanti apakah hadiahnya berhasil.
=== DATA
`pesanan` berstatus **Selesai**, `item_pesanan`, dan `pelanggan`. Hari ini 1 Desember 2026.

Tiga ukuran yang dipakai di angka kunci: **R** hari sejak tanggal pesanan Selesai terakhir, **F** banyaknya pesanan Selesai, **M** total nilai belanjanya. Batas kelompoknya boleh kamu tentukan sendiri untuk daftarnya, tapi angka kunci memakai batas yang tertulis.
=== ANGKA
? Pelanggan yang punya minimal satu pesanan Selesai | angka:0 | len(RFM) | orang
? Persen dari mereka yang baru sekali belanja | angka:1 | 100*(RFM.F==1).mean() | %
? Persen penjualan yang berasal dari 10% pelanggan dengan belanja terbesar | angka:1~0.15 | 100*RFM.M.sort_values(ascending=False).head(int(len(RFM)*.1)).sum()/RFM.M.sum() | %
? Pelanggan setia yang menjauh: F minimal 3 dan R lebih dari 120 hari | angka:0 | len(MENJAUH) | orang
? Total belanja kelompok yang menjauh itu selama ini | angka:2 | MENJAUH.M.sum()/1e9 | miliar rupiah
? Pelanggan setia yang masih aktif: F minimal 3 dan R paling banyak 90 hari | angka:0 | int(((RFM.F>=3)&(RFM.R<=90)).sum()) | orang
=== PETUNJUK
Buat satu tabel berisi satu baris per pelanggan dengan tiga kolom: R, F, dan M. Semua pertanyaan di atas dijawab dari tabel itu.
---
Tanyakan untuk tiap kelompok: apa yang berubah kalau mereka diberi hadiah? Orang yang belanja tiap minggu akan belanja lagi, dengan atau tanpa hadiah.
---
Supaya nanti bisa dibuktikan, kamu butuh pembanding. Siapkan lebih dari 500 orang yang memenuhi syarat, lalu acak siapa yang menerima.
=== RUBRIK
Satu baris per pelanggan, dan hanya pesanan Selesai yang dihitung.
Batas tiap kelompok ditulis, dan ada alasannya.
Memilih penerima berdasarkan apa yang bisa berubah, bukan hanya siapa yang paling besar.
Menghitung apakah biaya Rp30 juta masuk akal dibanding laba yang mungkin kembali.
Ada kelompok pembanding yang dipilih secara acak.
Menulis ukuran berhasil dan tanggal memeriksanya sebelum hadiahnya dikirim.
Daftarnya bisa langsung dipakai Mbak Sinta: nama, kota, dan kelompoknya.
Data pribadi dijaga: hanya kolom yang dibutuhkan yang dibagikan.
=== CONTOH
**Kirim ke pelanggan setia yang mulai menjauh, bukan ke yang belanjanya paling banyak.**

Dari {{0}} pelanggan, {{1}} persen baru sekali belanja. Yang menarik ada di tengah: {{3}} orang sudah belanja minimal tiga kali, tapi tidak kembali lebih dari 120 hari. Selama ini mereka menghabiskan Rp{{4}} miliar.

[[batang Jumlah pelanggan per kelompok | {'Sekali belanja, sudah lama':int(((RFM.F==1)&(RFM.R>90)).sum()),'Sekali belanja, baru':int(((RFM.F==1)&(RFM.R<=90)).sum()),'Dua kali belanja':int((RFM.F==2).sum()),'Setia, menjauh':len(MENJAUH),'Setia, masih aktif':int(((RFM.F>=3)&(RFM.R<=90)).sum()),'Setia, 91-120 hari':int(((RFM.F>=3)&(RFM.R>90)&(RFM.R<=120)).sum())} | 0 | Setia, menjauh | Setia berarti minimal tiga pesanan Selesai.]]

**Kenapa bukan 500 teratas?** Dari 500 pelanggan dengan belanja terbesar, {{=100*(RFM.sort_values('M',ascending=False).head(500).R<=90).mean()|0}} persen masih belanja dalam 90 hari terakhir. Kebanyakan akan datang lagi tanpa hadiah. Untuk mereka, ucapan terima kasih yang tulus sudah cukup.

**Cara memilihnya:** urutkan kelompok yang menjauh menurut total belanja, ambil 1.000 teratas, lalu acak 500 yang menerima hadiah dan 500 yang tidak. Belanja rata-rata 1.000 orang ini Rp{{=MENJAUH.M.sort_values(ascending=False).head(1000).mean()/1e6|1}} juta, jadi masih layak dikejar.

**Cara mengukurnya:** 31 Maret, bandingkan persen yang belanja lagi di dua kelompok itu. Dengan laba kotor sekitar {{=100*MG26|0}} persen dan nilai pesanan rata-rata Rp{{=jual('2026-01-01','2026-11-30')/rentang(OK_,'2026-01-01','2026-11-30').pesanan_id.nunique()/1000|0}} ribu, biaya Rp30 juta kembali kalau ada sekitar {{=30e6/(MG26*jual('2026-01-01','2026-11-30')/rentang(OK_,'2026-01-01','2026-11-30').pesanan_id.nunique())|0}} pesanan **tambahan**. Itu lebih dari separuh penerimanya, jadi wajar kalau kamu menyarankan hadiah yang lebih murah atau kelompok yang lebih kecil.

#### Yang sering menjebak

- **Menghitung pesanan yang dibatalkan.** Orang yang membatalkan lima pesanan bukan pelanggan setia.
- **Memakai skor RFM 1 sampai 5 tanpa melihat isinya.** Skor memudahkan, tapi dengan separuh orang baru sekali belanja, F-nya banyak yang seri.
- **Tidak menyisakan pembanding.** Bulan Maret kamu akan melihat "30 persen kembali" dan tidak tahu apakah itu bagus.
