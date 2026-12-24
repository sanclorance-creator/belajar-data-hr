judul: Pesanan ramai, uangnya turun
tingkat: Junior
jam: 4 sampai 6 jam
alat: SQL atau Excel
ringkas: Penjualan September paling rendah tahun ini, padahal pesanan dan iklannya bertambah. Cari ke mana uangnya pergi.
dari: Bu Ratna, direktur Toko Maju Online
=== PESAN
September kemarin cuma 488 juta. Juli masih 539. Padahal tim gudang bilang pesanannya ramai terus, dan iklan juga saya tambah.

Saya sudah tanya tiga orang dan dapat tiga jawaban. Ada yang bilang diskon 9.9, ada yang bilang ekonomi lagi lesu, ada yang bilang ongkir. Saya butuh satu jawaban yang ada angkanya. Rapat Senin pagi, satu halaman saja.
=== SERAHKAN
Memo satu halaman untuk Bu Ratna, berisi:

- satu kalimat jawaban di paling atas
- paling banyak tiga angka yang membuktikannya, dan satu grafik
- satu usulan tindakan, lengkap dengan siapa yang mengerjakan dan kapan
- satu hal yang belum bisa kamu pastikan dari data ini
=== DATA
`pesanan`, `item_pesanan`, dan `produk` di toko-online.db. Kalau memakai Excel, muat file mentahnya lewat Power Query, atau ambil hasil query-mu dari kotak di bawah.

Penjualan di proyek ini berarti nilai barang dari pesanan berstatus **Selesai**, tanpa ongkir: `jumlah x harga_satuan x (1 - diskon_persen/100)`.
=== ANGKA
? Selisih penjualan September 2026 dikurangi Juli 2026 | angka:1 | (bln('2026-09')-bln('2026-07'))/1e6 | juta rupiah
? Rata-rata nilai satu pesanan di September 2026 | angka:0~300 | bln('2026-09')/rentang(OK_,'2026-09-01','2026-09-30').pesanan_id.nunique() | rupiah
? Banyaknya produk yang laku di Juli tapi tidak terjual sama sekali di September | angka:0 | len(HABIS) | produk
? Penjualan Juli dari produk-produk itu | angka:1 | bln('2026-07',OH)/1e6 | juta rupiah
? Perubahan penjualan semua produk **lainnya**, Juli ke September | angka:1 | 100*(bln('2026-09',OL)/bln('2026-07',OL)-1) | %
? Berapa hari produk-produk itu berturut-turut tidak terjual | angka:0 | 73 | hari
=== PETUNJUK
Penjualan = jumlah pesanan x nilai per pesanan. Lihat dulu bagian mana yang turun. Kalau pesanannya justru naik, pertanyaannya berubah jadi: kenapa isi keranjangnya mengecil?
---
Bandingkan Juli dan September per produk, dan pastikan produk yang hilang tetap ikut terlihat. `JOIN` biasa menyembunyikan produk yang penjualannya nol di salah satu bulan, jadi pakai `LEFT JOIN` atau pivot.
---
Setelah menemukan produknya, lihat penjualan hariannya. Cari tanggal terakhir sebelum kosong dan tanggal pertama muncul lagi.
=== RUBRIK
Jawabannya ada di kalimat pertama, sebelum angka apa pun.
Memisahkan jumlah pesanan dari nilai per pesanan, bukan hanya melaporkan totalnya.
Menyebut nama ketiga produk dan tanggal kosongnya.
Menunjukkan bahwa produk lain justru naik, jadi "ekonomi lesu" tidak cocok dengan datanya.
Menaksir uang yang hilang selama kosong, dan menulis cara menaksirnya.
Grafiknya punya judul yang berisi temuan, bukan "Penjualan per bulan".
Usulannya punya nama orang, tanggal, dan ukuran berhasil.
Mengakui yang belum diketahui, misalnya kenapa stoknya habis.
=== CONTOH
**Penjualan September turun karena tiga produk terlaris kosong, bukan karena pembelinya pergi.**

Panci serbaguna 24 cm, wajan anti lengket 26 cm, dan blender 1,2 liter tidak terjual satu pun dari 20 Agustus sampai 31 Oktober. Di bulan Juli ketiganya menghasilkan Rp{{3}} juta, sekitar {{=100*bln('2026-07',OH)/bln('2026-07')|0}} persen penjualan. Penjualan semua produk lain malah naik {{4}} persen.

[[garis Tiga produk hilang, sisanya terus naik (juta rupiah) | pd.DataFrame({'Produk lain':[bln(b,OL)/1e6 for b in BLN26[4:]],'Tiga produk yang kosong':[bln(b,OH)/1e6 for b in BLN26[4:]]}, index=['Mei','Jun','Jul','Agt','Sep','Okt','Nov']) | 0 | Penjualan berstatus Selesai per bulan, 2026.]]

Pesanan September justru lebih banyak daripada Juli, {{=rentang(OK_,'2026-09-01','2026-09-30').pesanan_id.nunique()|0}} dibanding {{=rentang(OK_,'2026-07-01','2026-07-31').pesanan_id.nunique()|0}}. Yang mengecil isi keranjangnya: rata-rata satu pesanan turun dari Rp{{=bln('2026-07')/rentang(OK_,'2026-07-01','2026-07-31').pesanan_id.nunique()|0}} jadi Rp{{1}}.

**Uang yang hilang:** sekitar Rp{{=jual('2026-06-01','2026-07-31',OH)/61*73/1e6|0}} juta selama 73 hari, kalau ketiganya terjual secepat Juni dan Juli. Ini taksiran kasar, karena sebagian pembeli mungkin memilih produk lain.

**Usulan:** Pak Hadi memasang peringatan otomatis untuk sepuluh produk terlaris mulai minggu ini. Produk yang stoknya kurang dari 21 hari penjualan langsung dipesan. Diukur dari jumlah hari kosong, targetnya nol sampai Januari.

**Belum diketahui:** kenapa pemasoknya terlambat. Data ini hanya mencatat penjualan, bukan pembelian barang.

#### Yang sering menjebak

- **Bulan November terlihat pulih** karena stoknya datang lagi, tapi juga karena 11.11. Jangan mengaku semuanya hasil perbaikan.
- **Diskon 9.9 memang mengecilkan nilai per pesanan**, tapi hanya satu hari. Coba keluarkan tanggal itu dan lihat apakah kesimpulannya berubah.
- **Ongkir luar Jawa naik** mulai 1 September dan pembatalannya ikut naik. Itu masalah kedua yang lebih kecil, dan ada proyeknya sendiri.
