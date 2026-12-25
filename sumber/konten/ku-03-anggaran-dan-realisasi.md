<!--
judul: Anggaran dan realisasi
ringkas: Membandingkan rencana dengan kenyataan, dan menulis penjelasan yang bisa ditindaklanjuti.
-->
# Anggaran dan realisasi

**Tujuan modul:** mengubah tabel penuh selisih jadi tiga kalimat yang membuat orang bertindak.

Tiap awal bulan, analis keuangan di seluruh dunia mengerjakan hal yang sama: menaruh anggaran di sebelah realisasi, menghitung selisihnya, lalu menjelaskan kenapa. Pekerjaan ini disebut *variance analysis*. Bagian hitungannya selesai dalam sepuluh menit. Yang membedakan analis bagus dan biasa saja adalah penjelasannya.

## Selisih yang menguntungkan dan merugikan

> **Selisih = realisasi − anggaran**

Tanda plus belum tentu bagus. Penjualan yang lebih tinggi menguntungkan. Biaya yang lebih tinggi merugikan. Karena itu laporan selisih selalu memberi keterangan **U** (menguntungkan) atau **R** (merugikan) menurut akibatnya terhadap laba.

Triwulan tiga 2026, anggaran disusun Desember 2025:

[[tabel SELQ3 | 1,1,1,1]]

Di Excel, tanda untuk biaya dibalik supaya semuanya berarti sama: `=IF(jenis="biaya", anggaran-realisasi, realisasi-anggaran)`. Setelah itu, minus selalu berarti buruk.

## Jangan menjelaskan semuanya

Laporan lengkapnya di sheet **Anggaran** berisi 17 baris. Menjelaskan semuanya membuat orang berhenti membaca di baris kelima. Tetapkan **batas materialitas**, misalnya: jelaskan kalau selisihnya di atas 5% **dan** di atas Rp10 juta.

Kedua syarat itu perlu. Perangkat lunak meleset 12%, tapi hanya Rp1,8 juta. Penjualan grosir selisihnya Rp27 juta, tapi hanya 4%. Dengan dua syarat, yang perlu dijelaskan tinggal penjualan online beserta biaya yang mengikutinya, modal barang grosir, gaji, sewa, ongkir, dan penyusutan.

## Harga atau jumlah

Penjualan online meleset Rp{{=abs(SELQ3.loc['Penjualan online'].iloc[2])|0}} juta. Kenapa? Ada dua kemungkinan: yang terjual lebih sedikit, atau harganya lebih murah. Pisahkan:

- **Selisih volume** = (unit realisasi − unit anggaran) × harga **anggaran**
- **Selisih harga** = (harga realisasi − harga anggaran) × unit **realisasi**

Dari sheet **Anggaran_Kategori**:

[[tabel SELKAT | 1,1,1]]

Hampir seluruhnya volume. Harga hanya menyumbang Rp{{=abs(SELKAT.loc['Jumlah'].iloc[1])|0}} juta. Dan volume yang hilang terpusat di dua kategori: **Dapur** dan **Elektronik**. Untuk Dapur, penyebabnya panci, wajan, dan blender yang kosong sejak pertengahan Agustus. Cara menemukannya ada di SL-01.

Elektronik lebih menarik. Volume **dan** harganya sama-sama turun. Harga diturunkan, tapi pembelinya tidak bertambah. Itu tanda bahwa masalahnya bukan harga, dan diskon hanya memperburuk keadaan.

## Anggaran yang ikut bergerak

Modal barang online {{=abs(SELQ3.loc['Modal barang online'].iloc[3])|0}}% di bawah anggaran. Apakah bagian pembelian pantas dipuji karena hemat? Tidak juga. Barang yang terjual memang lebih sedikit, jadi modalnya ikut turun.

**Anggaran fleksibel** menghitung ulang anggaran biaya variabel memakai penjualan yang benar-benar terjadi. Anggarannya 60% dari penjualan online. Penjualan online yang terjadi Rp{{=rp('Penjualan online','2026-07','2026-09')/1e6|1}} juta, jadi seharusnya modalnya Rp{{=.6*rp('Penjualan online','2026-07','2026-09')/1e6|1}} juta. Realisasinya Rp{{=rp('Modal barang online','2026-07','2026-09')/1e6|1}} juta. Penghematan yang sesungguhnya Rp{{=(.6*rp('Penjualan online','2026-07','2026-09')-rp('Modal barang online','2026-07','2026-09'))/1e6|0}} juta, bukan Rp{{=abs(SELQ3.loc['Modal barang online'].iloc[2])|0}} juta.

Ongkir kebalikannya. Penjualan turun, seharusnya ongkir ikut turun. Kenyataannya naik {{=SELQ3.loc['Ongkir ditanggung'].iloc[3]|0}}%. Itu bukan soal volume. Itu keputusan gratis ongkir yang tidak pernah masuk ke anggaran.

## Menulis penjelasan yang berguna

Bandingkan dua penjelasan ini untuk baris yang sama:

> **Lemah:** "Ongkir di atas anggaran karena biaya ongkir lebih tinggi dari yang dianggarkan."

> **Kuat:** "Ongkir Rp36 juta di atas anggaran. Sejak 1 Juli ongkir digratiskan untuk semua pesanan, dan ini tidak ada di anggaran. Porsinya dari penjualan online naik dari 2,8% jadi 5,6%. Kalau diteruskan, sampai Desember melewati anggaran sekitar Rp80 juta. Usul: batasi untuk belanja di atas Rp250.000, atau minta tambahan anggaran."

Yang kuat selalu memuat empat hal: **berapa**, **kenapa**, **berlanjut atau sekali saja**, dan **apa yang diusulkan**.

"Berlanjut atau sekali saja" paling sering dilupakan. Denda satu kali tidak perlu dipikirkan lagi bulan depan. Sewa yang naik akan muncul lagi sampai akhir tahun.

## Perkiraan akhir tahun

Setelah sembilan bulan, anggaran awal tidak lagi berguna untuk merencanakan. Buat **perkiraan baru** (*forecast*): sembilan bulan realisasi ditambah tiga bulan perkiraan yang memakai keadaan sekarang. Anggarannya tetap disimpan sebagai pembanding. Jangan pernah mengubah anggaran supaya selisihnya terlihat kecil.

## Kesalahan yang paling sering

- Menulis penjelasan yang hanya mengulang angkanya.
- Memuji biaya variabel yang turun padahal penjualannya turun.
- Memakai harga realisasi untuk selisih volume, sehingga kedua selisihnya tidak lagi berjumlah tepat.
- Saling menghapus. Dua selisih besar yang berlawanan bisa membuat totalnya nol dan masalahnya tidak terlihat.

## Latihan

:::soal 3.1 angka
Pakai sheet **Anggaran** dan **Laba_Rugi**, **Januari sampai November 2026**. Selisih yang merugikan ditulis minus.

? Selisih penjualan (semua) | angka:1 | (rp('Penjualan','2026-01','2026-11')-rp('Penjualan','2026-01','2026-11',AGR))/1e6 | juta rupiah
? Selisih biaya operasional | angka:1 | -(rp('Biaya operasional','2026-01','2026-11')-rp('Biaya operasional','2026-01','2026-11',AGR))/1e6 | juta rupiah
? Selisih laba usaha | angka:1 | (rp('Laba usaha','2026-01','2026-11')-rp('Laba usaha','2026-01','2026-11',AGR))/1e6 | juta rupiah
? Laba usaha meleset | angka:0 | 100*(rp('Laba usaha','2026-01','2026-11')/rp('Laba usaha','2026-01','2026-11',AGR)-1) | %
---
Penjualan meleset Rp{{0}} juta, tapi laba kotornya hampir tepat karena modal barang ikut turun. Yang merusak laba adalah biaya operasional, Rp{{1}} juta. Laba usaha meleset Rp{{2}} juta, atau {{3}}%.
:::

:::soal 3.2 angka
Hitung untuk kategori **Pakaian** dari sheet Anggaran_Kategori.

? Selisih volume | angka:2 | SELKAT.loc['Pakaian'].iloc[0] | juta rupiah
? Selisih harga | angka:2 | SELKAT.loc['Pakaian'].iloc[1] | juta rupiah
? Total selisih | angka:2 | SELKAT.loc['Pakaian'].iloc[2] | juta rupiah
---
Volume +Rp{{0}} juta dan harga +Rp{{1}} juta, total +Rp{{2}} juta. Satu-satunya kategori yang keduanya positif. Pertanyaan yang bagus: apa yang dilakukan tim Pakaian, dan bisakah ditiru?
:::

:::soal 3.3 angka
Anggaran sebuah pabrik roti: 10.000 roti dengan bahan Rp3.000 per roti. Realisasinya 12.000 roti dengan biaya bahan Rp37,2 juta.

? Selisih terhadap anggaran awal | angka:1 | 37.2-30 | juta rupiah di atas anggaran
? Anggaran fleksibel untuk 12.000 roti | angka:1 | 12000*3000/1e6 | juta rupiah
? Selisih terhadap anggaran fleksibel | angka:1 | 37.2-36 | juta rupiah di atas anggaran
? Bahan per roti yang sebenarnya | angka:0 | 37200000/12000 | rupiah
---
Sekilas boros Rp{{0}} juta. Setelah disesuaikan dengan jumlah roti, anggarannya Rp{{1}} juta, jadi borosnya hanya Rp{{2}} juta. Bahannya Rp{{3}} per roti, Rp100 di atas rencana.
:::

:::soal 3.4 teks
Tulis penjelasan untuk baris **Sewa gudang** triwulan tiga: anggaran Rp48 juta, realisasi Rp81 juta.
---
Contoh: "Sewa gudang Rp33 juta di atas anggaran (69%). Sejak Mei kita pindah ke gudang yang lebih besar dengan sewa Rp27 juta per bulan, dari Rp16 juta. Kepindahan ini diputuskan setelah anggaran disusun. Selisih Rp11 juta per bulan akan berlanjut sampai kontraknya berakhir, jadi setahun penuh melewati anggaran Rp88 juta. Usul: hitung berapa persen gudang yang benar-benar terpakai. Kalau di bawah 70%, sebagian bisa disewakan."
:::
