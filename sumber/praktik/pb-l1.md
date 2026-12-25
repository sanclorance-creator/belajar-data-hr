Pakai Power BI Desktop. Soal satu sampai empat memakai [toko-powerbi.zip](latihan/toko-powerbi.zip), soal lima dan enam memakai [toko-online-mentah.zip](latihan/toko-online-mentah.zip) yang belum dibersihkan, dan dua soal terakhir tidak butuh data. Kalau tidak ada Windows, angka soal satu sampai empat juga bisa dicari dengan [toko-online.db](latihan/toko-online.db).

@@ Tiga kartu pertama
Muat `pesanan.csv` dan buat tiga Card.
? Banyak pesanan, semua status | angka:0 | len(PS) | pesanan
? Pesanan lewat Marketplace | angka:0 | (PS.kanal=='Marketplace').sum() | pesanan
? Pesanan yang dibayar COD | angka:0 | (PS.metode_bayar=='COD').sum() | pesanan
! Values: `pesanan_id` diatur ke Count (Distinct). Dua kartu lainnya memakai Filters on this visual.
> {{0}}, {{1}}, dan {{2}}. Kalau angkanya jutaan, Power BI sedang menjumlahkan nomor pesanannya, bukan menghitungnya.

@@ Slicer yang bekerja
Buat Card rata-rata `ongkir`, lalu slicer `status`.
? Rata-rata ongkir pesanan Dibatalkan | angka:0~2 | PS[PS.status=='Dibatalkan'].ongkir.mean() | rupiah
? Rata-rata ongkir pesanan Selesai | angka:0~2 | PS[PS.status=='Selesai'].ongkir.mean() | rupiah
? Yang bisa dikatakan | pilih | Pesanan yang batal rata-rata ongkirnya lebih mahal | Ongkir mahal terbukti menyebabkan pembatalan;Ongkir tidak ada hubungannya;Pesanan yang selesai ongkirnya lebih mahal
! Klik panah kecil di sebelah nama kolom di Values, pilih Average.
> Rp{{0}} dibanding Rp{{1}}. Hubungannya ada. Untuk bicara sebab, periksa per wilayah dan per bulan dulu.

@@ Produk yang mahal
Muat `produk.csv`. Buat grafik batang rata-rata `harga_jual` per `kategori`.
? Kategori dengan harga rata-rata tertinggi | teks | toko('select kategori, avg(harga_jual) h from produk group by 1').set_index('kategori').h.idxmax()
? Rata-ratanya | angka:0~1 | toko('select kategori, avg(harga_jual) h from produk group by 1').h.max() | rupiah
? Banyak produk di toko ini | angka:0 | toko1('select count(*) from produk') | produk
! Bawaannya Sum. Untuk harga, jumlah tidak punya arti.
> {{0}}, Rp{{1}}, dari {{2}} produk. Harga, umur, dan persentase hampir tidak pernah boleh dijumlahkan.

@@ Lima tampilan di sisi kiri
? Melihat isi tabel baris demi baris | pilih | Table view | Report view;Model view;DAX query view
? Menarik garis hubungan antartabel | pilih | Model view | Table view;Report view;Power Query Editor
? Menyusun grafik dan slicer | pilih | Report view | Model view;Table view;TMDL view
! Ikonnya ada di tepi kiri jendela.
> {{0}}, {{1}}, {{2}}. Power Query Editor adalah jendela terpisah yang dibuka lewat Transform data.

@@ Membersihkan pesanan mentah
Muat `pesanan.csv` **mentah** lewat Transform Data. Rapikan status, buang pesanan tes, buang yang kembar.
? Pesanan setelah bersih | angka:0 | len(PS) | baris
? Pesanan Dibatalkan setelah bersih | angka:0 | (PS.status=='Dibatalkan').sum() | baris
? Urutan langkah yang benar | pilih | Trim dan Capitalize dulu, baru saring dan hapus yang kembar | Hapus yang kembar dulu, lalu ganti nama kolom;Tutup dan muat, lalu bersihkan di Report view;Urutannya bebas
! Format > Trim, lalu Capitalize Each Word. Setelah itu status tinggal beberapa.
> {{0}} baris, {{1}} dibatalkan. Kalau disaring sebelum dirapikan, "SELESAI" dan "selesai " bisa terlewat.

@@ Tanggal dengan tiga gaya
Masih file mentah. Kolom `waktu` ditulis dengan beberapa gaya. Setelah dibaca benar:
? Pesanan (semua status) pada Februari 2026 | angka:0 | len(rentang(PS,'2026-02-01','2026-02-28')) | pesanan
? Pesanan pada 3 April 2026 | angka:0 | len(rentang(PS,'2026-04-03','2026-04-03')) | pesanan
? Cara mengubah jenisnya supaya 03/04 dibaca 3 April | pilih | Using Locale, Indonesian (Indonesia) | Klik ikon ABC lalu pilih Date;Replace Values garis miring jadi strip;Split Column menurut spasi
! Klik kanan kolom > Change Type > Using Locale.
> {{0}} dan {{1}}. Kalau angkamu berbeda jauh, kemungkinan hari dan bulannya tertukar untuk tanggal 1 sampai 12.

@@ Memilih visual
? Perbandingan pembatalan 12 kota | pilih | Clustered bar chart, diurutkan | Pie chart;Line chart;Map tiga dimensi
? Penjualan tiap bulan selama dua tahun | pilih | Line chart | Treemap;Pie chart;Table
? Satu angka penjualan bulan ini dan pembandingnya | pilih | Card atau KPI | Matrix;Scatter chart;Funnel
! Kategori, waktu, atau satu angka?
> Pie chart jarang jadi jawaban. Untuk dua belas potongan, tidak ada yang bisa membedakan 7% dan 8%.

@@ Judul yang bekerja
Grafik batang menunjukkan COD dibatalkan 10,5%, cara bayar lain sekitar 4%.
? Judul terbaik | pilih | Pesanan COD batal dua kali lebih sering daripada cara bayar lain | Persentase Pembatalan Berdasarkan Metode Bayar;Analisis Metode Pembayaran 2026;Count of pesanan_id by metode_bayar
? Warna terbaik | pilih | Batang COD terang, yang lain abu-abu | Tiap batang warna berbeda;Semua batang merah;Gradasi pelangi
? Yang dihapus dari grafik | pilih | Garis kisi dan sumbu yang angkanya sudah tertulis di batang | Nama kategorinya;Angka di ujung batang;Judulnya
! Judul yang baik adalah kalimat yang bisa dibantah.
> Pembaca yang hanya membaca judulnya sudah mendapat temuannya. Warna dipakai untuk menunjuk, bukan untuk menghias.
