<!--
judul: Proyeksi dan kelayakan
ringkas: Memperkirakan kas beberapa bulan ke depan, dan menilai apakah sebuah pembelian besar pantas dilakukan.
-->
# Proyeksi dan kelayakan

**Tujuan modul:** membuat model kecil di Excel yang menjawab "cukupkah uangnya?" dan "sepadankah?".

"Kita mau beli mesin kemas Rp240 juta, bagus kan?" Kalimat seperti ini berisi dua pertanyaan: cukupkah uangnya, dan sepadankah hasilnya. Jawabannya bisa ya untuk yang kedua dan tidak untuk yang pertama. Investasi yang sangat menguntungkan pun percuma kalau tokonya kehabisan uang dua bulan sebelum hasilnya terasa.

## Proyeksi kas

Proyeksi kas hanya memuat uang yang benar-benar berpindah. Tidak ada penyusutan. Tidak ada penjualan yang belum dibayar.

Mulai dari kas akhir November, Rp{{=nr('Kas','2026-11')/1e6|1}} juta, dan asumsi ini:

| Asumsi (juta rupiah) | Des | Jan | Feb | Mar |
|---|---|---|---|---|
| Penjualan online | 640 | 600 | 760 | 640 |
| Tagihan grosir yang cair | 230 | 240 | 250 | 240 |
| Bayar pemasok | 640 | 570 | 640 | 600 |
| Gaji | 106 | 106 | 106 | 106 |
| THR | 0 | 0 | 0 | 106 |
| Sewa, iklan, dan lainnya | 97 | 97 | 97 | 97 |
| Cicilan dan bunga | 12 | 12 | 12 | 12 |

Dari penjualan online, 9,7% habis untuk ongkir dan biaya pembayaran, jadi yang masuk 90,3%.

[[garis Kas akhir bulan: diteruskan atau pesanan ke pemasok dikurangi (juta rupiah) | PROYEKSI | 0 | Skenario kedua memotong pembayaran ke pemasok Rp60 juta per bulan sejak Januari.]]

Skenario pertama masih di atas nol, tapi lihat titik terendahnya: Rp{{=PROYEKSI.iloc[:,0].min()|0}} juta. Biaya tetapnya sekitar Rp200 juta sebulan. Satu klien besar yang terlambat membayar sudah cukup membuatnya negatif.

Dan ada satu baris yang sering dilupakan: **THR**. Lebaran 2027 diperkirakan sekitar 10 Maret, jadi THR sebesar satu bulan gaji harus dibayar paling lambat awal Maret, bersamaan dengan gaji biasa.

## Membuat modelnya di Excel

Tiga aturan yang membuat model bisa dipercaya orang lain:

1. **Asumsi di tempat sendiri.** Semua angka yang ditebak ada di satu blok, diberi warna. Rumus tidak pernah berisi angka yang diketik.
2. **Satu baris satu arti.** Kas akhir bulan ini sama dengan kas awal bulan depan, dan rumusnya sama dari kolom pertama sampai terakhir.
3. **Ada baris pemeriksaan.** Misalnya jumlah semua perubahan ditambah kas awal harus sama dengan kas akhir terakhir.

Setelah itu, mengubah skenario cukup dengan mengubah satu sel. Itu bedanya model dengan tabel.

## Uang hari ini dan uang tahun depan

Sekarang mesin kemasnya. Harganya Rp240 juta, menghemat Rp7,5 juta sebulan (Rp90 juta setahun), dipakai empat tahun, lalu bisa dijual Rp40 juta.

**Balik modal:** 240 ÷ 7,5 = **32 bulan**. Mudah dimengerti, tapi tidak memedulikan apa yang terjadi setelah itu, dan menganggap uang dua tahun lagi sama nilainya dengan uang sekarang.

Padahal tidak sama. Rp90 juta yang diterima tahun depan lebih kecil nilainya, karena uang hari ini bisa dipakai membayar pinjaman atau diputar di tempat lain. Kalau uangmu bisa menghasilkan 14% setahun di tempat lain, Rp90 juta tahun depan setara dengan 90 ÷ 1,14 = Rp{{=90/1.14|1}} juta sekarang.

**NPV** (*net present value*) menjumlahkan semuanya dalam nilai hari ini:

[[tabel NPVT | 0,1]]

Positif Rp{{=NPVT.iloc[:,1].sum()|0}} juta. Artinya, mesin ini lebih baik daripada menaruh uangnya di tempat yang menghasilkan 14%.

Di Excel: `=NPV(14%,C2:F2)+B2`. Perhatikan pengeluaran awal ditambahkan **di luar** NPV, karena terjadi hari ini. Memasukkannya ke dalam adalah kesalahan yang paling banyak dibuat orang.

**IRR** adalah tingkat hasil yang membuat NPV tepat nol: `=IRR(B2:F2)` menghasilkan {{=100*IRRX([-240,90,90,90,130])|0}}%. Bandingkan dengan 14% tadi.

## Bagaimana kalau salah tebak

Penghematan Rp7,5 juta sebulan itu perkiraan. Ubah satu asumsi, biarkan yang lain:

[[batang NPV kalau penghematan per bulannya berbeda (juta rupiah) | {f'Rp{s:.1f} juta'.replace('.',','):NPVX(.14,[-240]+[12*s]*3+[12*s+40]) for s in (6.5,7.5,8.5,9.5)} | 0 | Rp7,5 juta | Kalau hanya hemat Rp5 juta sebulan, NPV-nya minus Rp41 juta.]]

Batasnya sekitar Rp{{=SOLV()|1}} juta sebulan. Di bawah itu, mesinnya tidak sepadan. Jadi pertanyaan untuk bagian gudang menjadi sangat jelas: "Seberapa yakin kalian bisa menghemat paling sedikit Rp6,2 juta sebulan?"

Inilah gunanya model. Bukan untuk menemukan satu jawaban, melainkan untuk menemukan **asumsi mana yang paling menentukan**.

## Dua jawaban yang berbeda

Kembali ke pertanyaan awal. Sepadankah? Ya, asalkan penghematannya tercapai. Cukupkah uangnya? **Tidak.** Kasnya Rp89 juta, harganya Rp240 juta, dan titik terendah proyeksinya sudah tipis.

Jalan tengahnya bisa menyewa mesin, membeli dengan cicilan yang lebih panjang daripada masa balik modalnya, atau menunggu sampai kas dari operasi positif. Rekomendasi yang baik memuat kedua jawaban itu, bukan hanya NPV-nya.

## Kesalahan yang paling sering

- Memasukkan penyusutan ke proyeksi kas.
- Menghitung penghematan yang tidak akan terjadi. Kalau karyawannya tidak dikurangi dan tidak dipindah, gajinya tidak dihemat.
- Memakai satu skenario. Selalu buat yang lebih buruk.
- Menyembunyikan asumsi di dalam rumus.

## Latihan

:::soal 6.1 angka
Bangun proyeksi di atas di Excel, skenario pertama. Kas yang habis ditulis minus.

? Kas akhir Desember | angka:1 | PROYEKSI.iloc[0,0] | juta rupiah
? Kas akhir Februari | angka:1 | PROYEKSI.iloc[2,0] | juta rupiah
? Kas akhir Maret | angka:1 | PROYEKSI.iloc[3,0] | juta rupiah
? Kas akhir Maret kalau penjualan online Februari hanya Rp660 juta | angka:1 | PROYEKSI.iloc[3,0]-100*.903 | juta rupiah
---
Desember Rp{{0}} juta, Februari Rp{{1}} juta, Maret Rp{{2}} juta. Kalau puncak Lebaran mengecewakan, Maret berakhir di Rp{{3}} juta. Kas habis tepat saat THR harus dibayar.
:::

:::soal 6.2 angka
Pilihan lain untuk uang yang sama: renovasi toko fisik Rp150 juta, menambah laba Rp48 juta setahun selama lima tahun, tanpa nilai sisa. Bunga pembanding 14%.

? Balik modal | angka:1 | 150/4 | bulan
? NPV | angka:1~0.2 | NPVX(.14,[-150]+[48]*5) | juta rupiah
? IRR | angka:0~1 | 100*IRRX([-150]+[48]*5) | %
---
Balik dalam {{0}} bulan, NPV Rp{{1}} juta, IRR {{2}}%. Dibanding mesin kemas: balik modalnya lebih lama, NPV-nya lebih kecil, tapi modalnya juga jauh lebih kecil. Dengan kas yang tipis, itu bisa jadi alasan yang menentukan.
:::

:::soal 6.3 angka
Seorang rekan menulis `=NPV(14%,B2:F2)` untuk mesin kemas, dengan pengeluaran awal di B2.

? Hasil yang ia dapat | angka:1~0.2 | NPVX(.14,[-240,90,90,90,130])/1.14 | juta rupiah
? Hasil yang benar | angka:1~0.2 | NPVX(.14,[-240,90,90,90,130]) | juta rupiah
---
Ia mendapat Rp{{0}} juta, seharusnya Rp{{1}} juta. Fungsi NPV menganggap angka pertama terjadi setahun lagi, jadi semuanya terpotong satu tahun terlalu banyak.
:::

:::soal 6.4 teks
Direktur sudah jatuh hati pada sebuah proyek dan memintamu "membuat angkanya masuk". Apa yang kamu lakukan?
---
Jangan mengubah asumsi diam-diam. Tunjukkan angka apa yang harus benar supaya proyeknya layak: "Proyek ini impas kalau penghematannya Rp6,2 juta sebulan. Perkiraan kita sekarang Rp5 juta." Lalu tanyakan apa yang bisa membuatnya mencapai Rp6,2 juta, dan siapa yang bertanggung jawab atas angka itu. Keputusannya tetap milik direktur, tapi ia memutuskan dengan tahu risikonya. Simpan versi asumsi aslinya.
:::
