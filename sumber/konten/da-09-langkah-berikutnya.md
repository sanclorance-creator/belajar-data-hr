<!--
judul: Dari angka ke keputusan
ringkas: Membedah masalah jadi pohon pertanyaan, menguji ide dengan uji A/B, dan menulis rekomendasi yang ditindaklanjuti.
-->
# Dari angka ke keputusan

**Tujuan modul:** menutup jarak antara analisis yang benar dan analisis yang mengubah sesuatu. Ini keahlian yang membedakan analis senior: mengurai masalah yang kabur, menguji ide sebelum uangnya habis, dan menulis rekomendasi yang disetujui.

Kasusnya satu jaringan grosir. Penjualan cabang Purwakarta turun 17,5 persen, sementara cabang lain tumbuh. Datanya di [latihan-penjualan.xlsx](latihan/latihan-penjualan.xlsx).

## Mulai dari keputusannya

Sebelum menyentuh data, isi empat baris ini bersama orang yang meminta:

| | Contoh untuk Purwakarta |
|---|---|
| Keputusan apa yang harus diambil? | mempertahankan, memperbaiki, atau menutup cabang |
| Siapa yang memutuskan, kapan? | direktur operasional, rapat 15 November |
| Pilihan apa saja yang masuk akal? | tiga pilihan di atas, tidak lebih |
| Angka seperti apa yang akan mengubah pilihannya? | kalau pelanggan masih datang, perbaiki. Kalau pergi, tutup |

Baris terakhir yang paling berharga. Kalau tidak ada angka yang bisa mengubah keputusan, analisisnya tidak perlu dibuat.

## Pohon pertanyaan

"Kenapa penjualan turun?" terlalu besar untuk dijawab. Pecah jadi bagian yang bisa dihitung, dan pastikan bagian-bagiannya lengkap tanpa tumpang tindih:

{{gambar:da_pohon}}

Penjualan adalah jumlah nota dikali rata-rata nilai per nota. Tidak ada kemungkinan ketiga. Itu sebabnya pemecahan memakai perkalian atau penjumlahan lebih kuat daripada daftar dugaan seperti "mungkin pesaing, mungkin cuaca, mungkin pelayanannya".

Isi cabang pertamanya dengan data Januari sampai Oktober:

| | 2025 | 2026 | Perubahan |
|---|---:|---:|---:|
| Jumlah nota | 136 | 129 | -5% |
| Rata-rata per nota | 800.939 | 696.415 | -13% |
| Penjualan | 108.927.760 | 89.837.535 | -17,5% |

## Berapa sumbangan tiap penyebab

Turunnya Rp19,1 juta. Berapa karena notanya berkurang, dan berapa karena isinya mengecil?

```
Karena jumlah nota  = (129 - 136) x 800.939      = -Rp5,6 juta   (29%)
Karena nilai nota   = (696.415 - 800.939) x 129  = -Rp13,5 juta  (71%)
```

Ini temuan yang mengubah arah pembicaraan. **Pelanggan masih datang. Belanjanya yang mengecil.** Jadi menambah iklan untuk mendatangkan orang baru kemungkinan salah sasaran. Pertanyaan berikutnya jauh lebih sempit: apa yang tidak lagi mereka beli?

Turuni pohonnya satu tingkat lagi, kali ini per kategori:

| Kategori | Jan–Okt 2025 | Jan–Okt 2026 | Selisih |
|---|---:|---:|---:|
| Minuman | 33.784.350 | 25.868.590 | -7.915.760 |
| Makanan | 22.247.980 | 14.551.940 | -7.696.040 |
| Sembako | 40.448.340 | 37.869.640 | -2.578.700 |
| Rumah tangga | 12.447.090 | 11.547.365 | -899.725 |

Minuman dan makanan menyumbang 82 persen penurunan. Sembako hampir bertahan. Pelanggan masih mengandalkan cabang ini untuk beras dan minyak, tapi membeli makanan ringan dan minuman di tempat lain. Sekarang kamu punya sesuatu yang bisa diperiksa langsung ke lapangan: rak, harga, dan stok dua kategori itu.

## Lima kali "lalu kenapa?"

Data menunjukkan di mana, jarang menunjukkan kenapa. Untuk itu kamu harus bertanya ke orang:

- Kepala cabang: apakah ada barang yang sering kosong?
- Kasir: apa yang ditanyakan pelanggan tapi tidak ada?
- Lima pelanggan lama: di mana mereka sekarang membeli minuman, dan kenapa?

Tulis dugaanmu **sebelum** bertanya, supaya kamu sadar kalau jawabannya ternyata berbeda. Misalkan hasilnya: sebuah minimarket baru buka Agustus tahun lalu dan menjual minuman lebih murah lewat aplikasi.

## Menguji ide sebelum dijalankan penuh

Tim mengusulkan kirim promo minuman lewat WhatsApp. Ada dua versi pesan. Mana yang lebih manjur? Jangan diperdebatkan. Uji.

*Uji A/B* membagi pelanggan secara **acak** jadi dua kelompok. Kelompok A menerima pesan lama, kelompok B menerima pesan baru, dan sisanya sama persis. Karena acak, satu-satunya perbedaan yang sistematis adalah pesannya.

Lima hal yang ditentukan sebelum mulai:

1. **Ukuran utamanya satu**: persentase yang berbelanja dalam tujuh hari.
2. **Beda terkecil yang berarti**: naik dari 6 persen ke 8 persen.
3. **Jumlah orang** per kelompok.
4. **Lamanya**: satu minggu penuh, supaya hari kerja dan akhir pekan terwakili.
5. **Apa yang dilakukan** untuk setiap kemungkinan hasil.

Untuk nomor tiga ada rumus cepat, dengan `p` rata-rata kedua persentase dan `d` selisihnya:

```
Orang per kelompok = 16 x p x (1 - p) / d^2
                   = 16 x 0,07 x 0,93 / 0,02^2  = 2.604
```

Sekitar 2.600 orang per kelompok. Banyak orang terkejut di sini, dan itulah gunanya menghitung di depan.

## Membaca hasil uji A/B di Excel

Misalkan tim tidak sabar dan berhenti di 1.000 orang per kelompok. A menghasilkan 62 pembelian, B 84. Di Excel, dengan A di kolom B dan B di kolom C:

```
B4  Persen A          =62/1000                            6,2%
C4  Persen B          =84/1000                            8,4%
B5  Selisih           =C4-B4                              2,2 poin
B6  Galat baku        =SQRT(B4*(1-B4)/1000+C4*(1-C4)/1000)
B7  Batas bawah       =B5-1.96*B6                         -0,1 poin
B8  Batas atas        =B5+1.96*B6                          4,5 poin
```

Selangnya dari -0,1 sampai 4,5 poin. Mungkin B jauh lebih baik, mungkin tidak ada bedanya sama sekali. Uji ini belum menjawab apa pun.

Kalau diteruskan sampai 2.600 orang per kelompok dengan persentase yang sama (161 dan 218 pembelian), selangnya menyempit jadi 0,8 sampai 3,6 poin. Sekarang B terbukti lebih baik.

Tiga kecurangan yang sering terjadi tanpa disadari:

- **Mengintip setiap hari dan berhenti saat menang.** Kalau diintip cukup sering, hampir semua uji akan terlihat menang di suatu titik.
- **Mencari kelompok yang menang.** "Untuk perempuan di atas 35 di hari Selasa, B unggul." Kalau dipecah jadi dua puluh, satu akan menang karena kebetulan.
- **Membagi tidak acak.** Pelanggan aktif di A dan yang jarang datang di B. Yang diukur jadi pelanggannya, bukan pesannya.

## Menghitung nilai sebuah pilihan

Beda yang nyata belum tentu layak dikejar. Terjemahkan ke rupiah:

```
Pelanggan yang dikirimi pesan            8.000
Tambahan pembeli    8.000 x 2,2%         176 orang
Laba per pembeli                         Rp25.000
Tambahan laba                            Rp4,4 juta per kiriman
Biaya kirim         8.000 x Rp350        Rp2,8 juta
Bersih                                   Rp1,6 juta
```

Pakai juga batas bawahnya, 0,8 poin: tambahan 64 orang, laba Rp1,6 juta, dikurangi biaya Rp2,8 juta. Rugi Rp1,2 juta. Jadi keputusan yang bijak bukan "kirim ke semua orang", melainkan "kirim ke yang paling mungkin membeli dulu, lalu ukur lagi".

## Rekomendasi satu halaman

Pengambil keputusan membaca paragraf pertama, melihat tabel, lalu mungkin membaca sisanya. Susun seperti itu:

> **Perbaiki cabang Purwakarta, jangan ditutup. Mulai dari rak minuman dan makanan.**
>
> Penjualan Januari sampai Oktober turun Rp19,1 juta (17,5 persen). Pelanggannya masih datang: jumlah nota hanya turun 5 persen. Yang berkurang isi belanjanya, dan 82 persen penurunannya ada di minuman dan makanan. Kepala cabang membenarkan bahwa minimarket baru di seberang menjual keduanya lebih murah.
>
> **Usulan**
>
> 1. Samakan harga sepuluh minuman terlaris selama November dan Desember. Biaya: Rp2,1 juta.
> 2. Pastikan sepuluh barang itu tidak pernah kosong. Biaya: tidak ada.
>
> **Ukuran berhasil:** rata-rata per nota kembali di atas Rp760.000 pada akhir Desember. Kalau tidak tercapai, kita bahas pilihan menutup di rapat Januari.
>
> **Yang belum kami tahu:** laba per kategori di cabang ini, karena harga modalnya hanya tersimpan yang terbaru.

Lima unsur itu selalu ada: keputusan di kalimat pertama, bukti yang dipilih, usulan beserta biayanya, ukuran berhasil beserta tanggalnya, dan yang belum diketahui.

## Menghadapi keberatan

- **"Datanya salah."** Jangan membela diri. Tanyakan bagian mana, lalu telusuri bersama. Kalau memang salah, kamu baru saja diselamatkan.
- **"Perasaan saya tidak begitu."** Pengalaman juga data. Tanyakan apa yang ia lihat, lalu cari cara mengujinya.
- **"Bagus. Nanti kita bahas lagi."** Tawarkan langkah terkecil yang bisa diputuskan sekarang, misalnya mencoba dua minggu.
- **"Kenapa tidak dianalisis lebih dalam?"** Tanyakan keputusan apa yang akan berubah kalau angkanya lebih teliti.

## Memakai AI sebagai rekan kerja

AI sangat menolong analis, asal kamu tahu batasnya.

| Bagus untuk | Jangan untuk |
|---|---|
| menjelaskan error atau rumus | menghitung angka yang masuk ke laporan |
| menulis draf rumus, SQL, atau Python yang kamu uji sendiri | menyimpulkan data yang tidak pernah ia lihat |
| mencari penjelasan lain yang belum terpikir | mengolah data pribadi karyawan atau pelanggan |
| memendekkan tulisanmu | menggantikan percakapan dengan orang di lapangan |

Pola permintaan yang hasilnya bisa dipakai: **konteks, tugas, batasan.**

```
Konteks: aku analis di grosir dengan empat cabang. Penjualan satu cabang
turun 17,5%. Jumlah nota turun 5%, nilai per nota turun 13%.
Tugas: sebutkan lima penjelasan yang cocok dengan pola itu, dan data
apa yang bisa membantah masing-masing.
Batasan: jangan mengarang angka. Kalau butuh informasi tambahan, tanyakan.
```

Perhatikan permintaannya: data yang bisa **membantah**. Itu yang membuat jawabannya berguna, dan itu juga cara berpikir yang sebaiknya kamu pakai untuk dugaanmu sendiri.

## Kalau yang kurang alatnya

Cara berpikir di petak ini berlaku untuk alat apa pun. Kalau pertanyaannya sudah jelas tapi tanganmu belum sanggup menjawabnya, pilih menurut hambatannya:

- **[SQL](sql.html)** kalau datamu ada di database. Pohon pertanyaan yang sama, dijawab lebih cepat.
- **[Python](python.html)** kalau pekerjaanmu berulang, atau datanya tidak kuat lagi dibuka di Excel.
- **[Power BI](power-bi.html)** kalau laporanmu dibaca banyak orang setiap hari.
- **[Statistik](statistik.html)** kalau hambatannya bukan alat, tapi yakin atau tidaknya kamu pada hasilnya.

## Latihan DA-09

:::soal 9.1 teks
Penjualan sebuah kafe sama dengan bulan lalu, tapi labanya turun. Buat pohon pertanyaan dua tingkat.
---
Laba = penjualan dikurangi biaya. Penjualan tetap, jadi biayanya yang naik, atau susunan yang terjual berubah. Tingkat dua: (1) biaya bahan per porsi naik karena harga atau karena porsinya membesar, (2) biaya tetap naik: sewa, gaji, listrik, (3) pelanggan bergeser ke menu yang marginnya kecil, (4) diskon bertambah. Urutkan dari yang paling mudah diperiksa.
:::

:::soal 9.2 teks
Uji A/B dengan 5.000 orang per kelompok: A 400 pembelian, B 425. Hitung selisih dan selang 95 persennya. Apa keputusanmu?
---
A 8,0 persen, B 8,5 persen, selisih 0,5 poin. Galat bakunya 0,55 poin, jadi selangnya -0,6 sampai 1,6 poin. Belum ada bukti B lebih baik. Kalau B tidak lebih mahal, boleh dipakai, tapi jangan melaporkannya sebagai kemenangan.
:::

:::soal 9.3 teks
Tulis ulang kalimat ini supaya bisa ditindaklanjuti: "Tingkat turnover Sales cukup tinggi dan perlu mendapat perhatian lebih lanjut."
---
Contoh: "Sales kehilangan 12 dari rata-rata 30 orang tahun ini, sekitar 40 persen. Kami mengusulkan setiap supervisor Sales mengadakan percakapan 30 menit dengan tiap anggota timnya sebelum 15 Januari, dan HR melaporkan temuannya di rapat 20 Januari." Ada besarnya, ada tindakannya, ada orangnya, ada tanggalnya.
:::

**9.4 (praktik)** Ambil satu keputusan yang sedang kamu atau keluargamu pertimbangkan, misalnya membeli motor atau membuka usaha kecil. Isi empat baris di awal modul, buat pohon pertanyaannya, lalu tulis rekomendasi satu halaman. Perlihatkan ke orang yang memutuskan.
===KUIS===
?? Pertanyaan pertama sebelum memulai analisis?
= Keputusan apa yang akan diambil dari hasilnya
- Alat apa yang paling cocok dipakai untuk datanya
- Berapa banyak data yang tersedia
- Grafik apa yang paling menarik
> Kalau tidak ada keputusan yang bisa berubah, analisisnya hanya menghabiskan waktu.
?? Kenapa penjualan dipecah jadi jumlah nota dikali nilai per nota?
= Bagiannya lengkap dan tidak tumpang tindih
- Karena keduanya selalu naik bersama
- Karena angkanya lebih kecil
- Karena Excel hanya bisa mengalikan dua angka
> Tidak ada penyebab ketiga, jadi tidak ada yang terlewat.
?? Jumlah nota turun 5 persen, nilai per nota turun 13 persen. Tindakan mana yang paling masuk akal lebih dulu?
= Mencari tahu barang apa yang tidak lagi dibeli
- Memasang iklan untuk pelanggan baru
- Menutup cabangnya
- Menambah jam buka
> Orangnya masih datang. Masalahnya ada pada isi belanjanya.
?? Apa syarat utama uji A/B?
= Pembagian kelompoknya acak
- Kelompok B lebih besar daripada A
- Dilakukan di hari yang berbeda
- Pesertanya tahu mereka sedang diuji
> Tanpa pengacakan, perbedaan hasil bisa berasal dari orangnya, bukan perlakuannya.
?? Selang selisih A dan B adalah -0,1 sampai 4,5 poin. Kesimpulannya?
= Belum cukup bukti, perlu lebih banyak peserta
- B pasti lebih baik 2,2 poin
- A dan B pasti sama
- Ujinya gagal dan harus dibuang seluruh datanya
> Selangnya masih memuat nol, tapi juga memuat beda yang besar.
?? Apa bahayanya berhenti begitu B terlihat menang?
= Hampir semua uji tampak menang di suatu titik karena kebetulan
- Pesertanya belum menerima hadiah yang dijanjikan di awal uji coba
- Excel belum selesai menghitung
- Kelompok A jadi merasa dirugikan
> Tentukan jumlah peserta dan lamanya di awal, lalu patuhi.
?? Kalimat pembuka rekomendasi yang terbaik?
= Perbaiki cabang Purwakarta, mulai dari rak minuman
- Analisis ini dilakukan dengan data 34 bulan
- Penjualan merupakan hal yang penting bagi perusahaan
- Terdapat beberapa temuan yang menarik
> Taruh keputusannya di depan. Pembaca yang hanya membaca satu kalimat tetap mendapat intinya.
?? Tambahan laba dari promo dihitung dengan angka tengah dan batas bawah. Kenapa batas bawah perlu?
= Untuk tahu apa yang terjadi kalau hasilnya lebih buruk
- Supaya laporannya terlihat lebih panjang
- Karena angka tengah selalu salah
- Karena diwajibkan oleh Excel
> Kalau di batas bawah rugi besar, mulai kecil dulu dan ukur lagi.
?? Bagian "yang belum kami tahu" di rekomendasi gunanya apa?
= Memberi tahu risiko dan menambah kepercayaan pembaca
- Mengisi ruang kosong di halaman
- Memindahkan tanggung jawab ke orang yang membacanya nanti
- Meminta tambahan waktu
> Lebih baik kamu yang menyebutkannya daripada pembaca yang menemukannya.
?? Permintaan mana ke AI yang paling berguna untuk analis?
= Sebutkan penjelasan lain dan data yang bisa membantahnya
- Buatkan kesimpulan lengkap dari data yang belum saya kirim
- Hitung turnover perusahaan kami
- Tulis bahwa promo ini berhasil
> Mencari yang bisa membantah dugaanmu jauh lebih berharga daripada mencari yang membenarkan.
