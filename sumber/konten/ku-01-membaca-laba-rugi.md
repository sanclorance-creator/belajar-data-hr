<!--
judul: Membaca laba rugi
ringkas: Mengikuti uang dari penjualan sampai laba bersih, dan menemukan di mana ia habis.
-->
# Membaca laba rugi

**Tujuan modul:** menjelaskan kenapa penjualan bisa naik sementara labanya hampir habis.

Oktober 2026, toko ini menjual Rp{{=rp('Penjualan','2026-10')/1e6|0}} juta. Lebih tinggi daripada Desember 2025 yang Rp{{=rp('Penjualan','2025-12')/1e6|0}} juta. Tapi laba bersihnya tinggal Rp{{=rp('Laba bersih','2026-10')/1e6|0}} juta, dari sebelumnya Rp{{=rp('Laba bersih','2025-12')/1e6|0}} juta. Pemiliknya bingung, "Kita makin ramai, kok makin tipis?" Jawabannya ada di satu tabel, kalau dibaca dari atas ke bawah.

## Urutannya selalu sama

Laporan **laba rugi** adalah penjualan yang dikurangi satu per satu:

| Baris | Oktober 2026 (juta) | Isinya |
|---|---|---|
| Penjualan | {{=rp('Penjualan','2026-10')/1e6|1}} | toko online dan grosir, setelah diskon dan pengembalian |
| − Modal barang | {{=rp('Modal barang','2026-10')/1e6|1}} | harga beli barang yang terjual |
| **= Laba kotor** | {{=rp('Laba kotor','2026-10')/1e6|1}} | |
| − Biaya operasional | {{=rp('Biaya operasional','2026-10')/1e6|1}} | gaji, sewa, iklan, ongkir, dan lainnya |
| **= Laba usaha** | {{=rp('Laba usaha','2026-10')/1e6|1}} | hasil dari berjualan saja |
| − Bunga dan pajak | {{=(rp('Bunga pinjaman','2026-10')+rp('Pajak penghasilan','2026-10'))/1e6|1}} | urusan dengan bank dan negara |
| **= Laba bersih** | {{=rp('Laba bersih','2026-10')/1e6|1}} | yang tersisa untuk pemilik |

Tiap tingkat menjawab pertanyaan yang berbeda. Laba kotor: apakah barangnya dijual dengan harga yang pantas? Laba usaha: apakah tokonya dijalankan dengan hemat? Laba bersih: apakah pemiliknya jadi lebih kaya?

## Ubah jadi persen dulu

Membandingkan rupiah dua bulan yang penjualannya berbeda itu melelahkan. Bagi semua baris dengan penjualan bulan itu, dan keduanya langsung sebanding. Cara ini disebut *common size*.

[[tabel PERSENLR | 1,1,1]]

Baca kolom terakhir. Selisihnya dihitung sebelum dibulatkan, jadi kadang berbeda 0,1 dari yang kamu hitung sendiri.

Laba kotornya **tidak** memburuk, malah naik sedikit. Jadi masalahnya bukan harga jual atau harga beli. Semua masalahnya ada di bawah: gaji, sewa, dan ongkir yang ditanggung toko.

Di Excel, sheet **Laba_Rugi**: Oktober 2026 ada di kolom W, jadi persen iklannya `=W9/W$4`. Kunci baris penjualannya, lalu salin ke bawah.

## Ke mana perginya Rp51 juta

Persen menunjukkan bagian mana yang membengkak. Rupiahnya menunjukkan seberapa penting. Bandingkan Oktober 2026 dengan Desember 2025:

[[batang Tambahan biaya per bulan sejak Desember 2025 (juta rupiah) | (LR.loc[['Gaji','Ongkir ditanggung','Sewa gudang','Iklan','Penyusutan'],'2026-10']-LR.loc[['Gaji','Ongkir ditanggung','Sewa gudang','Iklan','Penyusutan'],'2025-12'])/1e6 | 1 | Gaji;Ongkir ditanggung;Sewa gudang | Laba kotor hanya bertambah Rp29,8 juta. Lima biaya ini bertambah Rp83 juta.]]

Sekarang tiap angka bisa dicari ceritanya:

- **Gaji** naik Rp44 juta. Ada perekrutan di awal tahun dan sekali lagi di bulan Juli.
- **Ongkir ditanggung** hampir dua kali lipat sejak Juli, saat program gratis ongkir dimulai.
- **Sewa gudang** naik Rp11 juta sejak pindah ke gudang baru di bulan Mei.

Ketiganya keputusan yang masuk akal kalau penjualan tumbuh cepat. Masalahnya, penjualan tidak tumbuh secepat yang diharapkan, sedangkan biayanya sudah terlanjur ada.

## Biaya yang tidak keluar sebagai uang

**Penyusutan** Rp9 juta sebulan tidak dibayarkan ke siapa pun. Itu harga rak dan mesin yang dibeli sekaligus di bulan Mei, lalu dibebankan sedikit demi sedikit selama dipakai. Karena itu laba bisa kecil padahal uang di bank baik-baik saja, dan sebaliknya. Hubungannya dengan kas dibahas di KU-04.

Orang keuangan kadang memakai **EBITDA**, yaitu laba usaha ditambah penyusutan. Gunanya untuk membandingkan usaha yang cara membeli asetnya berbeda. Kelemahannya, mesin tetap akan rusak dan harus diganti.

## Tiga margin, jangan tertukar

| Nama | Rumus | Oktober 2026 |
|---|---|---|
| Margin kotor | laba kotor ÷ penjualan | {{=100*rp('Laba kotor','2026-10')/rp('Penjualan','2026-10')|1}}% |
| Margin usaha | laba usaha ÷ penjualan | {{=100*rp('Laba usaha','2026-10')/rp('Penjualan','2026-10')|1}}% |
| Margin bersih | laba bersih ÷ penjualan | {{=100*rp('Laba bersih','2026-10')/rp('Penjualan','2026-10')|1}}% |

Kalau seseorang berkata "margin kita 36%", tanyakan margin yang mana. Selisih antara 36% dan 1% adalah seluruh biaya menjalankan toko.

## Yang ditulis untuk pemilik

> Penjualan Oktober naik 9% dari Desember lalu, dan margin kotornya sedikit membaik. Laba turun dari Rp57 juta jadi Rp6 juta karena tiga keputusan tahun ini: tambahan karyawan (+Rp44 juta per bulan), gratis ongkir (+Rp15 juta), dan gudang baru (+Rp11 juta). Yang paling mudah diubah adalah gratis ongkir, misalnya dengan batas minimal belanja.

Empat kalimat. Tidak ada istilah yang harus dicari di kamus, dan ada satu usul yang bisa diputuskan.

## Kesalahan yang paling sering

- Menyebut penjualan sebagai "pendapatan bersih" atau "keuntungan".
- Membandingkan rupiah tanpa melihat persennya, atau persen tanpa melihat rupiahnya.
- Menyalahkan harga padahal margin kotornya tidak berubah.
- Menganggap satu bulan mewakili setahun. Maret selalu bagus karena Lebaran.

## Latihan

:::soal 1.1 angka
Pakai sheet **Laba_Rugi**, bulan **September 2026**. Tulis rugi dengan tanda minus.

? Margin kotor | angka:1 | 100*rp('Laba kotor','2026-09')/rp('Penjualan','2026-09') | %
? Laba bersih | angka:2 | rp('Laba bersih','2026-09')/1e6 | juta rupiah
? Gaji sebagai persen penjualan | angka:1 | 100*rp('Gaji','2026-09')/rp('Penjualan','2026-09') | %
---
Margin kotornya masih {{0}}%, tapi laba bersihnya Rp{{1}} juta. Gaji memakan {{2}}% penjualan. Satu bulan yang sepi sudah cukup membuat rugi, karena biayanya tidak ikut turun.
:::

:::soal 1.2 angka
Bandingkan **Januari sampai Juni 2026** dengan **Juli sampai November 2026**, masing-masing sebagai persen dari penjualan periode itu.

? Biaya operasional, Januari sampai Juni | angka:1 | 100*rp('Biaya operasional','2026-01','2026-06')/rp('Penjualan','2026-01','2026-06') | %
? Biaya operasional, Juli sampai November | angka:1 | 100*rp('Biaya operasional','2026-07','2026-11')/rp('Penjualan','2026-07','2026-11') | %
? Kalau persennya tidak naik, laba usaha Juli sampai November akan lebih besar | angka:0 | rp('Penjualan','2026-07','2026-11')*(rp('Biaya operasional','2026-07','2026-11')/rp('Penjualan','2026-07','2026-11')-rp('Biaya operasional','2026-01','2026-06')/rp('Penjualan','2026-01','2026-06'))/1e6 | juta rupiah
---
Naik dari {{0}}% ke {{1}}%. Kedengarannya hanya beberapa poin, tapi nilainya Rp{{2}} juta dalam lima bulan.
:::

:::soal 1.3 angka
Sebuah warung kopi mencatat penjualan Rp85 juta, modal bahan Rp31 juta, gaji Rp22 juta, sewa Rp9 juta, listrik dan lainnya Rp8 juta, penyusutan mesin Rp3 juta, dan bunga Rp2 juta.

? Laba kotor | angka:0 | 85-31 | juta rupiah
? Laba usaha | angka:0 | 85-31-22-9-8-3 | juta rupiah
? Margin bersih sebelum pajak | angka:1 | 100*(85-31-22-9-8-3-2)/85 | %
? EBITDA | angka:0 | 85-31-22-9-8 | juta rupiah
---
Laba kotor Rp{{0}} juta, laba usaha Rp{{1}} juta, margin bersih {{2}}%, dan EBITDA Rp{{3}} juta.
:::

:::soal 1.4 teks
Pemilik toko berkata, "Laba turun, berarti kita harus menaikkan harga." Setelah melihat tabelnya, apa tanggapanmu?
---
Margin kotornya tidak turun, jadi harga jual bukan penyebabnya. Menaikkan harga mungkin menambah laba, mungkin juga mengurangi pembeli, dan belum tentu menyelesaikan masalahnya. Yang berubah adalah gaji, sewa, dan gratis ongkir. Mulai dari sana: apakah gratis ongkir benar-benar menambah pesanan? Apakah karyawan baru sudah menambah penjualan? Kalau setelah itu harga tetap ingin dicoba, coba dulu di beberapa barang.
:::
