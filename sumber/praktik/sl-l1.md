Pakai [latihan-bisnis.xlsx](latihan/latihan-bisnis.xlsx), sheet **Bulanan**, **Produk**, **Penjualan**, dan **Faktur**. "Penjualan" selalu berarti angka bersih, kecuali disebut lain.

@@ Lebaran dibanding bulan biasa
Bandingkan **Maret 2026** dengan **April 2026** dari sheet Bulanan. Tulis penurunan dengan tanda minus.
? Perubahan penjualan | angka:1 | 100*(bln('2026-04')/bln('2026-03')-1) | %
? Perubahan jumlah pesanan | angka:1 | 100*(npes('2026-04-01','2026-04-30')/npes('2026-03-01','2026-03-31')-1) | %
? Nilai per pesanan April | angka:0~2 | bln('2026-04')/npes('2026-04-01','2026-04-30') | rupiah
! Perubahan = nilai April ÷ nilai Maret − 1.
> Penjualan {{0}}%, pesanan {{1}}%. Nilai per pesanannya tetap sekitar Rp{{2}}, jadi yang berkurang orangnya, bukan belanjanya. Itu ciri khas musim yang sudah lewat, bukan masalah.

@@ Memecah selisih
Bandingkan **Agustus 2026** dengan **Oktober 2026**. Berapa rupiah yang datang dari jumlah pesanan, dan berapa dari nilai per pesanan? Dampak yang menurunkan penjualan ditulis minus.
? Dampak jumlah pesanan | angka:1~0.2 | (npes('2026-10-01','2026-10-31')-npes('2026-08-01','2026-08-31'))*bln('2026-08')/npes('2026-08-01','2026-08-31')/1e6 | juta rupiah
? Dampak nilai per pesanan | angka:1~0.2 | npes('2026-10-01','2026-10-31')*(bln('2026-10')/npes('2026-10-01','2026-10-31')-bln('2026-08')/npes('2026-08-01','2026-08-31'))/1e6 | juta rupiah
? Selisih penjualan | angka:1~0.2 | (bln('2026-10')-bln('2026-08'))/1e6 | juta rupiah
! Jumlah: selisih pesanan × nilai per pesanan **lama**. Nilai: pesanan **baru** × selisih nilainya.
> Rp{{0}} juta dari tambahan pesanan, Rp{{1}} juta dari nilai yang turun. Jumlahnya Rp{{2}} juta. Kenaikan kecil di total menyembunyikan dua perubahan besar.

@@ Dari kotor ke bersih
Untuk **Juli 2026** dan **November 2026**, berapa persen nilai pesanan kotor yang hilang karena dibatalkan atau dikembalikan?
? Juli | angka:1 | 100*BUL.set_index('Bulan').loc['2026-07',['Dibatalkan','Dikembalikan']].sum()/BUL.set_index('Bulan').Kotor['2026-07'] | %
? November | angka:1 | 100*BUL.set_index('Bulan').loc['2026-11',['Dibatalkan','Dikembalikan']].sum()/BUL.set_index('Bulan').Kotor['2026-11'] | %
? Tambahan rupiah yang hilang di November karena persennya naik | angka:1~0.2 | BUL.set_index('Bulan').Kotor['2026-11']*(BUL.set_index('Bulan').loc['2026-11',['Dibatalkan','Dikembalikan']].sum()/BUL.set_index('Bulan').Kotor['2026-11']-BUL.set_index('Bulan').loc['2026-07',['Dibatalkan','Dikembalikan']].sum()/BUL.set_index('Bulan').Kotor['2026-07'])/1e6 | juta rupiah
! Untuk angka ketiga: kotor November × selisih kedua persentase.
> Naik dari {{0}}% ke {{1}}%. Kedengarannya kecil, tapi nilainya Rp{{2}} juta dalam sebulan.

@@ Kelas barang
Urutkan 48 barang di sheet Produk menurut penjualan. A sampai 80%, B sampai 95%, sisanya C.
? Kelas Regulator gas | pilih | B | A;C
? Persentase kumulatif di Regulator gas | angka:1 | float((100*PRB.sort_values('Penjualan',ascending=False).set_index('Produk').Penjualan.cumsum()/PRB.Penjualan.sum())['Regulator gas']) | %
? Laba kotor semua barang kelas C | angka:1 | ABC.iloc[2,2] | juta rupiah
! Urutkan dulu dari besar ke kecil, baru hitung kumulatifnya.
> Regulator gas ada di {{1}}%, jadi kelas {{0}}. Delapan barang kelas C bersama-sama menghasilkan laba kotor Rp{{2}} juta, hanya sepertiga lebih besar daripada laba rice cooker sendirian.

@@ Barang yang sering kembali
Hitung persentase pengembalian tiap barang: Diretur ÷ (Terjual + Diretur).
? Barang dengan persentase tertinggi | teks | MPR.retur.idxmax() | Blender;Blender 1.2 liter
? Persentasenya | angka:1 | MPR.retur.max() | %
? Persentase tertinggi kedua | angka:1 | MPR.retur.nlargest(2).iloc[1] | %
! Penyebutnya barang yang sudah sampai ke pembeli, bukan yang terjual saja.
> {{0}} dikembalikan {{1}}%, dua kali lipat barang di urutan kedua yang {{2}}%. Selisih sejauh itu tidak perlu uji statistik. Yang perlu: buka satu blender dan lihat apa yang rusak.

@@ Wilayah yang adil
Sepanjang 2026, toko ini punya 7.600 pembeli di Jawa dan 1.386 pembeli di Sumatera. Ambil penjualannya dari sheet **Penjualan**.
? Penjualan Sumatera Januari sampai November 2026 | angka:1 | PJB[(PJB.Bulan>='2026-01')&(PJB.Wilayah=='Sumatera')].Penjualan.sum()/1e6 | juta rupiah
? Belanja per pembeli Sumatera | angka:0~100 | PJB[(PJB.Bulan>='2026-01')&(PJB.Wilayah=='Sumatera')].Penjualan.sum()/1386 | rupiah
? Belanja per pembeli Jawa | angka:0~100 | PJB[(PJB.Bulan>='2026-01')&(PJB.Wilayah=='Jawa')].Penjualan.sum()/7600 | rupiah
! PivotTable dengan Wilayah di Rows dan Bulan sebagai Filter.
> Sumatera Rp{{0}} juta, seperlima dari Jawa. Per pembelinya Rp{{1}} dibanding Rp{{2}}. Hampir sama, jadi Sumatera tidak kalah belanja. Ia hanya punya lebih sedikit pembeli.

@@ Keranjang belanja
Dari 8.000 pesanan sebuah toko bahan kue, 1.200 berisi tepung, 640 berisi cokelat bubuk, dan 288 berisi keduanya.
? Pesanan bersama kalau hanya kebetulan | angka:0 | 1200*640/8000 | pesanan
? Lift | angka:1 | 288/(1200*640/8000) | kali
? Dari pembeli cokelat bubuk, berapa persen membeli tepung | angka:0 | 100*288/640 | %
! Kebetulan = jumlah A × jumlah B ÷ semua pesanan.
> Kalau kebetulan hanya {{0}} pesanan, yang terjadi 288, jadi lift {{1}}. Hampir separuh ({{2}}%) pembeli cokelat sekaligus membeli tepung.

@@ Bergantung pada siapa
Dari sheet **Faktur**, tagihan yang tanggalnya di tahun 2026.
? Klien terbesar | teks | FK[FK.Tanggal>='2026-01-01'].groupby('Klien').Nilai.sum().idxmax()
? Porsi lima klien terbesar | angka:1 | (100*FK[FK.Tanggal>='2026-01-01'].groupby('Klien').Nilai.sum()/FK[FK.Tanggal>='2026-01-01'].Nilai.sum()).nlargest(5).sum() | %
? Kalimat yang paling tepat untuk direksi | pilih | Lima dari tiga puluh klien memegang sepertiga penjualan grosir, jadi perlu menambah klien menengah | Klien kita ada tiga puluh, jadi risikonya kecil;Klien terbesar memegang sepertiga penjualan, jadi harus segera dilepas;Semua klien sama pentingnya
! PivotTable, urutkan dari terbesar, tampilkan sebagai % of Grand Total.
> {{0}} terbesar, tapi masih di bawah 10%. Lima teratas {{1}}%. Belum gawat, dan justru sekarang waktu yang tepat untuk menambah klien, sebelum terpaksa.
