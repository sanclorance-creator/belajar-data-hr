judul: Angka yang tidak pernah cocok
tingkat: Junior
jam: 6 sampai 10 jam
alat: Power Query atau Python
ringkas: Tiga file langsung dari sistem, belum dibersihkan siapa pun. Bersihkan, catat semua langkahnya, dan buat angkanya bisa dipercaya.
dari: Bu Lina, bagian keuangan
=== PESAN
Tiap bulan angka penjualan dari tim data beda dengan catatan saya. Auditor datang tanggal 10 dan saya tidak mau menjelaskan kenapa ada dua angka.

Ini file mentahnya langsung dari sistem. Tolong dibersihkan, dan tolong tulis apa saja yang kamu ubah. Kalau auditor bertanya "kenapa baris ini dibuang?", saya harus bisa menjawab.
=== SERAHKAN
- Tiga tabel bersih: pelanggan, pesanan, dan item.
- **Catatan perubahan**: tiap masalah satu baris, berisi apa masalahnya, berapa baris yang kena, apa yang dilakukan, dan alasannya.
- Satu halaman pencocokan: penjualan sebelum dibersihkan, sesudah, dan dari mana selisihnya.
=== DATA
`toko-online-mentah.zip`. Isinya `pelanggan.csv`, `pesanan.csv`, `item.csv`, dan tiga file yang sudah rapi. Pemisah kolomnya titik koma. Baca `BACA-DULU.txt` lebih dulu.

Jangan mengintip toko-online.db sebelum selesai. Itu versi bersihnya, dan baru boleh dipakai untuk mencocokkan hasil akhirmu.
=== ANGKA
? Baris kembar yang dibuang dari pesanan.csv | angka:0 | int(mentah('pesanan.csv').duplicated().sum()) | baris
? Pesanan percobaan yang bukan penjualan sungguhan | angka:0 | int((mentah('pesanan.csv').status=='TES').sum()) | baris
? Baris item yang harganya kelebihan satu nol | angka:0 | n_nol() | baris
? Banyaknya tulisan kota yang berbeda sebelum dirapikan (huruf besar, spasi, dan ejaan dihitung beda) | angka:0 | int(mentah('pelanggan.csv').kota.nunique()) | tulisan
? Penjualan Selesai seluruh periode, setelah bersih | angka:1 | OK_.nilai.sum()/1e6 | juta rupiah
? Banyaknya pelanggan setelah bersih | angka:0 | 17600 | orang
=== PETUNJUK
Kerjakan satu file sampai selesai, lalu pindah. Untuk tiap kolom, lihat dulu daftar nilai uniknya. Kebanyakan masalah sudah terlihat dari situ.
---
Harga yang kelebihan nol bisa ditemukan tanpa menebak: bandingkan `harga_satuan` dengan `harga_jual` di produk.csv. Yang wajar tidak akan sepuluh kali lipat.
---
Ada tiga gaya tanggal. Ubah tiap gaya dengan aturannya sendiri, lalu pastikan tidak ada yang kosong dan semuanya jatuh antara 1 Januari 2025 dan 30 November 2026.
=== RUBRIK
File mentah tidak pernah diubah, hasilnya disimpan di file lain.
Tiap langkah punya jumlah baris sebelum dan sesudah.
Baris kembar dibuktikan kembar di semua kolom, bukan hanya kodenya.
Pesanan percobaan dikeluarkan dengan alasan, dan itemnya ikut dikeluarkan.
Harga diperbaiki dengan aturan yang bisa diperiksa, bukan diganti satu per satu.
Kota, status, dan cara bayar disamakan lewat tabel pemetaan.
Ada pemeriksaan akhir: kunci unik, tidak ada item tanpa pesanan, rentang tanggal benar.
Langkahnya bisa dijalankan ulang bulan depan tanpa mengetik lagi.
=== CONTOH
**Penjualan Selesai yang benar Rp{{4}} juta. Tanpa dibersihkan, angkanya jadi Rp{{=AUD['mentah']/1e6|1}} juta.**

| Masalah | Kena | Yang dilakukan | Alasan |
|---|---|---|---|
| Pesanan kembar | {{0}} | dibuang, sisakan satu | semua kolomnya sama persis |
| Pesanan percobaan | {{1}} | dikeluarkan, beserta itemnya | status TES, pelanggan 0, harga Rp1 |
| Harga kelebihan nol | {{2}} | dibagi 10 | sepuluh kali harga jualnya |
| Pelanggan kembar | {{=int(mentah('pelanggan.csv').duplicated().sum())|0}} | dibuang, sisakan satu | semua kolomnya sama persis |
| Ejaan kota | {{3}} jadi 12 | dipetakan ke nama resmi | contoh: Bdg, bandung, Bandung |
| Tanggal | 3 gaya | diubah jadi tanggal sungguhan | tidak ada yang bermakna ganda setelah gayanya dikenali |
| Ongkir berupa teks | {{=int(mentah('pesanan.csv').ongkir.astype(str).str.contains('Rp').sum())|0}} | dibuang "Rp" dan titiknya | supaya bisa dijumlahkan |

**Pencocokan:**

[[batang Dari angka mentah ke angka yang benar (juta rupiah) | {'Mentah, apa adanya':AUD['mentah']/1e6,'Setelah kembar dibuang':AUD['kembar']/1e6,'Setelah harga diperbaiki':AUD['harga']/1e6} | 0 | Setelah harga diperbaiki | Status sudah disamakan dulu di ketiga angka.]]

{{0}} baris kembar menambah Rp{{=(AUD['mentah']-AUD['kembar'])/1e6|0}} juta. Yang mengejutkan harganya: hanya {{2}} baris dari seratus ribu lebih, tapi menambah Rp{{=(AUD['kembar']-AUD['harga'])/1e6|0}} juta. Itu alasan selalu memeriksa nilai yang paling besar.

**Pemeriksaan akhir:** {{=len(PS)|0}} pesanan dengan kode unik, {{=len(ITEM)|0}} item, semuanya punya pesanan, dan semua tanggal ada di dalam periode. Cocokkan dengan toko-online.db: jumlah barisnya sama dan total penjualannya sama sampai rupiah terakhir.

#### Yang sering menjebak

- **Status "SELESAI" dan "selesai " tidak ikut terhitung** kalau penyaringnya persis "Selesai". Sekitar satu dari sepuluh pesanan hilang tanpa pesan error.
- **Tanggal 03/04/2026 terbaca 4 Maret** karena pengaturan Amerika. Di Power Query, pakai Change Type Using Locale dan pilih Indonesia.
- **Membuang duplikat sebelum merapikan spasi.** Di file ini kebetulan aman, di file lain belum tentu. Biasakan urutannya.
- **Menghapus baris yang harganya aneh.** Penjualannya sungguhan, yang salah hanya satu angka nolnya.
