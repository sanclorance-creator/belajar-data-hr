judul: Gudang retur penuh
tingkat: Junior
jam: 3 sampai 5 jam
alat: SQL atau PivotTable
ringkas: Barang kembalian menumpuk sejak pertengahan tahun. Temukan sumbernya, dan putuskan apakah barangnya masih boleh dijual.
dari: Pak Hadi, kepala gudang
=== PESAN
Rak retur saya sudah penuh dari bulan Juli. Anak-anak bilang semua barang sekarang banyak yang balik, mungkin karena kurirnya kasar.

Saya mau ganti kurir. Tapi kata Bu Ratna, cek datanya dulu. Tolong ya, soalnya kontrak kurirnya habis tanggal 15.
=== SERAHKAN
- Jawaban untuk Pak Hadi: ganti kurir atau tidak, dan kenapa.
- Satu grafik yang menunjukkan kapan masalahnya mulai.
- Pesan ke pemasok, satu paragraf, berisi angka yang bisa mereka periksa sendiri.
=== DATA
`pesanan`, `item_pesanan`, `produk`, dan `pelanggan` dengan `kota` kalau ingin membandingkan wilayah.

Tingkat retur di proyek ini: dari pesanan yang memuat produk itu dan berstatus Selesai atau Dikembalikan, berapa persen yang **Dikembalikan**. Status dicatat per pesanan, bukan per barang.
=== ANGKA
? Produk dengan tingkat retur tertinggi sejak 10 Juni 2026 | teks | 'Blender 1,2 liter' | blender;blender 1.2 liter;blender 1,2 l
? Tingkat retur produk itu, 1 Januari sampai 9 Juni 2026 | angka:1 | retur('Blender 1,2 liter','2026-01-01','2026-06-09') | %
? Tingkat retur produk itu, 10 Juni sampai 30 November 2026 | angka:1 | retur('Blender 1,2 liter','2026-06-10','2026-11-30') | %
? Tingkat retur produk itu khusus November 2026 | angka:1 | retur('Blender 1,2 liter','2026-11-01','2026-11-30') | %
? Tingkat retur semua pesanan yang **tidak** memuat produk itu, 10 Juni sampai 30 November | angka:1 | retur_tanpa('Blender 1,2 liter','2026-06-10','2026-11-30') | %
? Banyaknya pesanan berisi produk itu yang dikembalikan sejak 10 Juni | angka:0 | jml_retur('Blender 1,2 liter','2026-06-10','2026-11-30') | pesanan
=== PETUNJUK
Kalau kurirnya yang salah, retur akan naik di semua produk. Kalau barangnya, retur menumpuk di satu tempat. Hitung tingkat retur per produk dulu.
---
Beberapa produk lain ikut terlihat tinggi karena statusnya menempel di pesanan. Orang yang mengembalikan satu barang membuat semua isi pesanannya tercatat Dikembalikan. Hitung ulang tanpa pesanan yang memuat produk utama.
---
Lihat tingkat returnya per minggu di bulan Mei sampai Juli untuk mencari kapan mulainya. Lalu lihat apakah stok baru di bulan November sudah lebih baik.
=== RUBRIK
Menguji dugaan kurir dengan data, bukan langsung membantahnya.
Menyebut tanggal kira-kira masalahnya mulai.
Menjelaskan kenapa produk lain ikut terlihat bermasalah.
Memeriksa apakah stok yang datang bulan November masih rusak.
Menulis jumlah pesanannya, bukan hanya persentase.
Memberi keputusan yang bisa dikerjakan hari itu juga: tahan penjualannya, cek satu dus.
Pesan ke pemasok berisi merek, produk, tanggal, dan angka, tanpa menuduh.
Menyebut yang belum diketahui, misalnya jenis kerusakannya.
=== CONTOH
**Jangan ganti kurir. Yang bermasalah satu produk: blender 1,2 liter, sejak sekitar 10 Juni.**

Sebelum tanggal itu, {{1}} dari 100 pesanan berisi blender dikembalikan. Sesudahnya jadi {{2}}. Pesanan yang tidak berisi blender tetap di {{4}} persen, sama seperti awal tahun. Kalau kurirnya kasar, semuanya akan ikut naik.

[[garis Retur blender melonjak di bulan Juni (persen pesanan) | pd.DataFrame({'Berisi blender':[retur('Blender 1,2 liter',f'2026-{m:02d}-01',f'2026-{m:02d}-{d}') for m,d in ((1,31),(2,28),(3,31),(4,30),(5,31),(6,30),(7,31),(8,19))],'Tanpa blender':[retur_tanpa('Blender 1,2 liter',f'2026-{m:02d}-01',f'2026-{m:02d}-{d}') for m,d in ((1,31),(2,28),(3,31),(4,30),(5,31),(6,30),(7,31),(8,19))]}, index=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agt']) | 0 | Sampai 19 Agustus, hari terakhir sebelum stoknya kosong.]]

**Yang lebih mendesak:** stok baru yang mulai dijual 1 November masih sama buruknya, {{3}} persen. Jadi barang penggantinya belum diperbaiki.

**Hari ini:** hentikan penjualan blender, buka satu dus, dan coba sepuluh buah. Kontrak kurir boleh diperpanjang seperti biasa.

**Pesan ke pemasok:**

> Selamat siang. Sejak pertengahan Juni, pengembalian Blender 1,2 liter Arunika di toko kami naik dari sekitar 4 jadi {{=retur('Blender 1,2 liter','2026-06-10','2026-11-30')|0}} dari 100 pesanan, total {{5}} pesanan. Barang dari kiriman terakhir, yang kami jual mulai 1 November, masih sama. Kami menahan penjualannya mulai hari ini. Mohon informasi nomor produksi yang dikirim sejak Juni, dan apakah ada perubahan komponen. Kami bisa mengirim sepuluh unit untuk diperiksa.

#### Yang sering menjebak

- **Percaya bahwa "semua barang banyak yang balik".** Rak yang penuh memang terlihat seperti itu. Dari {{=int((rentang(PS,'2026-06-10','2026-11-30').status=='Dikembalikan').sum())|0}} pesanan yang kembali sejak 10 Juni, {{5}} berisi blender, padahal blender hanya ada di {{=100*rentang(ITEM[ITEM.produk=='Blender 1,2 liter'],'2026-06-10','2026-11-30').pesanan_id.nunique()/len(rentang(PS,'2026-06-10','2026-11-30'))|0}} persen pesanan.
- **Menuduh kompor dan panci.** Tingkat returnya ikut naik karena sering dibeli bersama blender.
- **Menghitung jumlah retur, bukan tingkatnya.** Pakaian juga banyak yang kembali karena jumlah terjualnya besar, tapi tingkatnya jauh di bawah blender.
