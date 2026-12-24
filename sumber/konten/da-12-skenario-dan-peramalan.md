<!--
judul: Skenario dan peramalan
ringkas: Menghitung "bagaimana kalau" dengan Data Table, Goal Seek, dan Solver, lalu meramal dan mengukur kesalahannya.
-->
# Skenario dan peramalan

**Tujuan modul:** menjawab pertanyaan tentang masa depan tanpa pura-pura tahu. Kamu akan menguji untung rugi sebuah rencana, mencari pilihan terbaik di tengah keterbatasan, dan meramal penjualan sambil jujur soal seberapa sering ramalannya meleset.

**Siapkan:** [latihan-penjualan.xlsx](latihan/latihan-penjualan.xlsx), sheet Toko_Baru, Belanja_Stok, Bulanan, dan Kalender. Semua fitur di modul ini ada di Excel 2016 ke atas.

## Menyusun model yang bisa diutak-atik

Buka sheet **Toko_Baru**. Isinya hitungan untung rugi membuka cabang kelima. Perhatikan susunannya:

- **Asumsi** di atas, berlatar kuning. Hanya sel ini yang boleh diubah.
- **Hasil** di bawah, semuanya rumus yang merujuk ke asumsi.

Tidak ada angka yang ditulis langsung di dalam rumus. Kalau sewa naik, kamu mengubah satu sel dan semuanya ikut. Model yang angkanya terkubur di dalam rumus tidak bisa diperiksa, apalagi dipercaya.

Dengan asumsi awal, 180 pelanggan per hari dan belanja rata-rata Rp42.000, laba bersihnya hanya **Rp586.000 per bulan**. Modal Rp250 juta baru kembali setelah 427 bulan, atau 35 tahun. Jadi pertanyaannya bukan "untung atau tidak", melainkan "apa yang harus benar supaya ini layak?".

## Goal Seek: mundur dari hasil yang diinginkan

Berapa pelanggan per hari supaya tidak rugi?

1. **Data > What-If Analysis > Goal Seek**.
2. Set cell: `B15` (laba bersih). To value: `0`. By changing cell: `B2`.
3. OK.

Jawabannya 176,8, jadi **177 pelanggan per hari**. Asumsi awalmu 180, hanya tiga orang di atas titik impas. Hujan seminggu saja sudah membuat rugi.

Sekarang tanyakan yang lebih berguna: berapa pelanggan supaya modal kembali dalam 24 bulan? Laba yang dibutuhkan Rp250 juta dibagi 24, sekitar Rp10,4 juta per bulan. Goal Seek dengan nilai itu memberi **234 pelanggan per hari**. Angka ini yang dibawa ke lapangan: berdirilah di lokasi calon toko, hitung orang yang lewat.

## Data Table: dua asumsi sekaligus

Goal Seek memberi satu jawaban. Data Table memperlihatkan seluruh petanya.

1. Di sel kosong, misalnya D2, ketik `=B15`.
2. Ke kanan, E2 sampai J2, isi jumlah pelanggan: 140, 160, 180, 200, 220, 240.
3. Ke bawah, D3 sampai D7, isi belanja rata-rata: 36000, 39000, 42000, 45000, 48000.
4. Blok D2 sampai J7, lalu **Data > What-If Analysis > Data Table**.
5. Row input cell: `B2`. Column input cell: `B3`.

Laba bersih per bulan, dalam juta rupiah:

| Belanja | 140 | 160 | 180 | 200 | 220 | 240 |
|---|---:|---:|---:|---:|---:|---:|
| 36.000 | -10,4 | -7,2 | -4,1 | -1,0 | 2,2 | 5,3 |
| 39.000 | -8,5 | -5,2 | -1,8 | 1,6 | 5,0 | 8,4 |
| 42.000 | -6,7 | -3,1 | 0,6 | 4,2 | 7,9 | 11,5 |
| 45.000 | -4,9 | -1,0 | 2,9 | 6,9 | 10,8 | 14,7 |
| 48.000 | -3,1 | 1,1 | 5,3 | 9,5 | 13,6 | 17,8 |

Beri Conditional Formatting merah untuk angka negatif. Dalam sekali lihat, pembaca tahu daerah mana yang berbahaya, dan bahwa titik awal kita berdiri tepat di tepinya.

## Tiga skenario, bukan satu ramalan

Atasan sering meminta satu angka. Berikan tiga, beserta apa yang harus terjadi supaya masing-masing benar:

| | Pelanggan | Belanja | Laba per bulan | Artinya |
|---|---:|---:|---:|---|
| Pesimis | 150 | 39.000 | -Rp6,9 juta | sama dengan cabang yang sepi |
| Dasar | 180 | 42.000 | Rp0,6 juta | sama dengan rata-rata survei lokasi |
| Optimis | 230 | 45.000 | Rp12,7 juta | sama dengan cabang teramai |

Simpan ketiganya lewat **What-If Analysis > Scenario Manager** supaya bisa berpindah dengan satu klik. Yang membuat skenario berguna adalah kolom terakhir. Skenario tanpa cerita hanyalah angka acak yang diberi nama.

## Solver: pilihan terbaik di tengah keterbatasan

Sheet **Belanja_Stok** berisi soal yang dihadapi tiap pemilik toko. Ada lima produk dengan laba, modal, dan ukuran dus yang berbeda. Uangnya Rp100 juta, gudangnya 14 meter kubik. Tiap produk punya jumlah minimal dan maksimal. Berapa dus masing-masing supaya labanya paling besar?

Aktifkan dulu: **File > Options > Add-ins > Excel Add-ins > Go**, centang Solver Add-in. Lalu **Data > Solver**:

1. Set Objective: `H7` (total laba), pilih **Max**.
2. By Changing Variable Cells: `G2:G6`.
3. Tambahkan batasan:
    - `G2:G6 >= E2:E6` dan `G2:G6 <= F2:F6`
    - `G2:G6` pilih **int** (bilangan bulat)
    - `I7 <= I8` (modal) dan `J7 <= J8` (volume)
4. Solving Method: **Simplex LP**.
5. Klik Options, isi **Integer Optimality** dengan `0`. Bawaannya 1 persen, artinya Solver boleh berhenti sebelum ketemu yang terbaik.
6. Solve.

| Produk | Beli (dus) | Laba |
|---|---:|---:|
| Kopi bubuk | 120 | 8.064.000 |
| Beras | 41 | 902.000 |
| Minyak goreng | 102 | 2.019.600 |
| Mi instan | 56 | 1.612.800 |
| Biskuit kaleng | 80 | 5.040.000 |
| **Total** | **399** | **17.638.400** |

Modalnya terpakai Rp99,8 juta dan volumenya tepat 14 meter kubik. Lihat mi instan: labanya per rupiah hampir dua kali minyak goreng, tapi jumlahnya ditahan karena dusnya besar. Kesimpulan seperti ini sulit ditebak dengan perasaan.

Solver juga menjawab pertanyaan berikutnya. Ganti batas volumenya jadi 16, jalankan lagi, lalu lihat tambahan labanya. Kalau tambahannya lebih besar daripada biaya sewa gudang tambahan, sewalah.

## Meramal: mulai dari cara termalas

Sheet **Bulanan** berisi penjualan 34 bulan. Kita ingin tahu enam bulan ke depan. Tapi bagaimana tahu sebuah cara meramal itu bagus? Sembunyikan enam bulan terakhir, ramal dengan data sebelumnya, lalu bandingkan dengan kenyataan.

Baris 2 sampai 29 (Januari 2024 sampai April 2026) dipakai belajar, baris 30 sampai 35 (Mei sampai Oktober 2026) dipakai menguji. Coba empat cara:

```
C30  Bulan terakhir diulang         =$B$29
D30  Bulan yang sama tahun lalu     =B18
E30  Tahun lalu dikali pertumbuhan  =B18*SUM($B$18:$B$29)/SUM($B$6:$B$17)
F30  Garis lurus                    =FORECAST.LINEAR(A30,$B$2:$B$29,$A$2:$A$29)
```

Salin ke bawah sampai baris 35.

## Mengukur kesalahan

Ukuran yang paling mudah dijelaskan adalah MAPE: rata-rata, berapa persen ramalannya meleset?

```
=SUMPRODUCT(ABS(C30:C35-$B30:$B35)/$B30:$B35)/6
```

| Cara | MAPE |
|---|---:|
| Bulan terakhir diulang | 14,1% |
| Bulan yang sama tahun lalu | 25,8% |
| Tahun lalu dikali pertumbuhan | 18,1% |
| Garis lurus | 10,3% |

Cara yang paling malas ternyata mengalahkan dua cara yang kelihatan lebih pintar. Itu sering terjadi, dan itulah alasan garis dasar selalu dihitung lebih dulu. Ramalan yang tidak bisa mengalahkan "ulang saja bulan kemarin" belum layak dipakai.

Hal lain yang menenangkan: untuk **total** enam bulan, cara ketiga hanya meleset 0,5 persen (Rp443,9 juta, kenyataannya Rp446,0 juta). Kesalahan tiap bulan saling menutupi. Jadi pilih ukurannya sesuai keputusan. Untuk anggaran setengah tahun, yang penting totalnya. Untuk stok bulanan, yang penting tiap bulannya.

## Puncak yang berpindah

{{gambar:da_ramadan}}

Kenapa "bulan yang sama tahun lalu" gagal begitu parah? Karena puncak penjualan di Indonesia mengikuti Ramadan, dan Ramadan maju sekitar sebelas hari tiap tahun. Di 2024 puncaknya Maret dan April. Di 2025 Maret. Di 2026 Februari dan Maret. Rumus musiman yang dibuat untuk Natal di luar negeri tidak tahu soal ini.

Solusinya memberi tahu rumusnya. Tambahkan dua kolom di sheet Bulanan: nomor bulan (1, 2, 3, ...) di C, dan jumlah hari Ramadan di bulan itu di D:

```
D2  =COUNTIFS(Kalender[Tahun],YEAR(A2),Kalender[Bulan_Ke],MONTH(A2),Kalender[Ramadan],"Ya")
```

`LINEST` menghitung garis dengan dua penyebab sekaligus:

```
Pengaruh 1 hari Ramadan   =INDEX(LINEST($B$2:$B$29,$C$2:$D$29),1,1)
Kenaikan tiap bulan       =INDEX(LINEST($B$2:$B$29,$C$2:$D$29),1,2)
Titik awal                =INDEX(LINEST($B$2:$B$29,$C$2:$D$29),1,3)
```

Urutannya terbalik dari urutan kolommu, jadi yang pertama adalah kolom terakhir. Hasilnya: setiap satu hari Ramadan di sebuah bulan menambah penjualan sekitar **Rp1,34 juta**, dan di luar itu penjualan naik sekitar Rp1 juta tiap bulan. MAPE-nya turun jadi **9,2 persen**, yang terbaik dari semuanya.

Sekarang ramalannya. Ramadan 2027 diperkirakan mulai sekitar 8 Februari, jadi 21 harinya jatuh di Februari dan 9 di Maret. Dihitung ulang dengan semua data:

| Bulan | Ramalan |
|---|---:|
| November 2026 | Rp78,2 juta |
| Desember 2026 | Rp79,2 juta |
| Januari 2027 | Rp80,2 juta |
| Februari 2027 | **Rp109,5 juta** |
| Maret 2027 | Rp94,3 juta |
| April 2027 | Rp83,2 juta |

Artinya barang untuk Ramadan harus sudah dipesan di awal Januari, sebelas hari lebih awal daripada tahun ini. Satu kalimat itu lebih berharga daripada seluruh tabelnya.

## Forecast Sheet

Excel 2016 ke atas punya jalan pintas: blok kolom Bulan dan Penjualan, lalu **Data > Forecast Sheet**. Ia memakai metode pemulusan eksponensial, menemukan pola musim sendiri, dan menggambar rentang ketidakpastiannya. Rumus di baliknya `FORECAST.ETS`.

Cocok untuk data dengan musim yang tetap, misalnya penjualan es krim atau pendaftaran mahasiswa. Untuk data kita, jangan kaget kalau hasilnya tidak lebih baik daripada garis lurus, dan kamu sudah tahu sebabnya. Selalu uji dengan cara yang sama: sembunyikan enam bulan terakhir, lalu hitung MAPE-nya.

## Menyampaikan ramalan

Jangan pernah menulis satu angka. Tulis rentang dan dasarnya:

> Penjualan Februari 2027 diperkirakan Rp109 juta. Berdasarkan ketepatan enam bulan terakhir, wajar kalau hasilnya antara Rp99 juta dan Rp120 juta. Perkiraan ini menganggap tidak ada cabang baru dan awal Ramadan sekitar 8 Februari.

Rentangnya diambil dari MAPE, sekitar 9 persen ke atas dan ke bawah. Kasar, tapi jujur dan mudah dijelaskan. Lalu catat ramalanmu, dan bandingkan dengan kenyataan setiap bulan. Dalam setahun kamu akan tahu seberapa bisa dipercaya ramalanmu sendiri.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Data Table berisi angka yang sama semua | perhitungan otomatis untuk Data Table dimatikan | Formulas > Calculation Options > Automatic |
| Goal Seek tidak menemukan jawaban | nilai awalnya terlalu jauh | isi tebakan yang lebih masuk akal |
| Solver bilang tidak ada solusi | batasannya saling bertentangan | longgarkan satu per satu untuk menemukan penyebabnya |
| Ramalan sangat tepat di data lama, meleset di data baru | diuji dengan data yang dipakai belajar | sembunyikan beberapa bulan terakhir |
| Ramalan musiman meleset di sekitar Lebaran | bulannya sama, posisi Ramadannya tidak | masukkan jumlah hari Ramadan |

## Latihan DA-12

:::soal 12.1 teks
Di sheet Toko_Baru, pemilik gedung menawarkan sewa Rp9 juta. Berapa pelanggan per hari supaya impas sekarang?
---
161 pelanggan. Biaya tetapnya jadi Rp29.300.000, dibagi laba kotor per pelanggan harian (42.000 x 30 x 14,5% = Rp182.700), hasilnya 160,4.
:::

:::soal 12.2 teks
Kembalikan sewanya. Margin kotor naik jadi 17 persen karena kamu dapat harga grosir yang lebih murah. Berapa laba bersih per bulan dan berapa lama balik modal?
---
Laba bersih Rp6.256.000 per bulan, balik modal sekitar 40 bulan. Kenaikan margin 2,5 poin jauh lebih berpengaruh daripada potongan sewa Rp3 juta.
:::

:::soal 12.3 teks
Jalankan Solver dengan batas uang Rp90 juta dan volume 14 meter kubik. Produk mana yang jumlahnya paling banyak berubah dibanding jawaban di atas, dan berapa laba totalnya?
---
Minyak goreng turun dari 102 ke 30 dus, dan mi instan naik dari 56 ke 91. Laba totalnya Rp17.198.800, hanya Rp439.600 lebih rendah walaupun uangnya berkurang Rp10 juta. Tambahan Rp10 juta itu ternyata hampir tidak menghasilkan apa-apa.
:::

:::soal 12.4 teks
Kenapa MAPE dari 28 bulan yang dipakai belajar tidak boleh dilaporkan sebagai ketepatan ramalan?
---
Karena rumusnya sudah melihat jawabannya. Ketepatan yang jujur hanya bisa diukur pada bulan yang disembunyikan saat rumusnya dibuat.
:::
===KUIS===
?? Kamu tahu hasil yang diinginkan dan ingin tahu nilai satu asumsinya. Alat yang tepat?
= Goal Seek
- Data Table
- PivotTable
- Forecast Sheet
> Goal Seek berjalan mundur dari hasil ke satu sel asumsi.
?? Apa kelebihan Data Table dua arah dibanding Goal Seek?
= Menampilkan hasil untuk banyak kombinasi sekaligus
- Bisa mengubah tiga asumsi atau lebih sekaligus
- Selalu menemukan nilai terbaik
- Tidak membutuhkan rumus
> Kamu melihat seluruh peta, termasuk seberapa dekat dengan daerah rugi.
?? Solver dipakai saat ada apa?
= Pilihan yang banyak dan sumber daya yang terbatas
- Data yang belum dibersihkan
- Tabel yang perlu digabung
- Grafik yang perlu diberi judul
> Solver mencari kombinasi terbaik yang tidak melanggar satu pun batasan.
?? Cara paling jujur menguji ramalan?
= Menyembunyikan beberapa bulan terakhir untuk mengujinya
- Menghitung kecocokan dengan data yang dipakai belajar
- Meminta pendapat atasan
- Memakai cara yang paling rumit
> Bulan yang disembunyikan mewakili masa depan yang sebenarnya belum terlihat.
?? MAPE sebesar 10 persen berarti apa?
= Rata-rata ramalannya meleset 10 persen dari kenyataan
- Peluang ramalannya benar hanya 10 persen tiap bulannya
- Penjualan akan naik 10 persen
- Ada 10 persen data yang hilang
> MAPE menjumlahkan kesalahan tanpa melihat arahnya, lalu merata-ratakannya.
?? Ramalan "sama dengan bulan yang sama tahun lalu" gagal di data grosir ini. Penyebab utamanya?
= Ramadan jatuh di bulan yang berbeda tiap tahun
- Datanya kurang dari sepuluh tahun
- Excel tidak mengenal bulan Februari yang harinya 28
- Penjualannya terlalu kecil
> Ramadan maju sekitar sebelas hari tiap tahun, jadi puncaknya berpindah bulan.
?? Kenapa cara "ulangi bulan terakhir" tetap dihitung walaupun sederhana?
= Jadi patokan: cara lain harus bisa mengalahkannya
- Karena selalu paling tepat
- Karena diwajibkan oleh Excel
- Karena tidak membutuhkan data dan selalu benar
> Kalau cara yang rumit kalah dari yang termalas, kerumitannya tidak ada gunanya.
?? Atasan meminta satu angka untuk penjualan bulan depan. Jawaban terbaik?
= Satu angka beserta rentangnya dan asumsi yang dipakai
- Satu angka tanpa keterangan supaya terlihat yakin
- Menolak karena masa depan tidak bisa diketahui
- Sepuluh angka dari sepuluh metode
> Rentang memberi tahu seberapa besar persiapan yang perlu dibuat.
?? Di model untung rugi, angka sewa ditulis langsung di dalam rumus laba. Apa akibatnya?
= Asumsi itu sulit ditemukan dan diuji
- Rumusnya berjalan lebih cepat
- Goal Seek jadi lebih tepat
- Hasilnya otomatis dibulatkan
> Taruh semua asumsi di sel tersendiri supaya bisa diubah dan diperiksa.
?? Kesalahan per bulan 18 persen, tapi total enam bulan hanya meleset 0,5 persen. Untuk apa ramalan ini cukup baik?
= Menyusun anggaran setengah tahun
- Menentukan stok tiap minggu
- Menentukan jadwal kerja harian
- Memilih produk yang dipromosikan besok
> Kesalahan bulanan saling menutupi. Pakai untuk keputusan yang bergantung pada totalnya.
