<!--
judul: Model data dan DAX
ringkas: Menghubungkan tabel lewat relasi, menulis measure, dan membandingkan periode dengan adil.
-->
# Model data dan DAX

**Tujuan modul:** berhenti menempelkan VLOOKUP di ribuan baris. Kamu akan menghubungkan beberapa tabel jadi satu model, menulis ukuran yang bisa dipakai di semua PivotTable, dan membandingkan tahun ini dengan tahun lalu tanpa tertipu.

**Siapkan:** [latihan-penjualan.xlsx](latihan/latihan-penjualan.xlsx). Isinya penjualan sebuah grosir fiktif dengan empat cabang, Januari 2024 sampai Oktober 2026: 5.025 baris, 2.192 nota.

**Alatnya:** Power Pivot. Buka **File > Options > Add-ins**, di bawah pilih COM Add-ins > Go, lalu centang **Microsoft Power Pivot for Excel**. Kalau tidak ada di daftar, edisi Excel-mu tidak membawanya. Pakai [Power BI Desktop](unduhan.html) yang gratis, semua rumus di sini berlaku juga di sana.

## Kenapa model, bukan satu tabel raksasa

Untuk menghitung penjualan per kategori per kota, cara lamanya menambah kolom VLOOKUP: kategori dari sheet Produk, kota dari sheet Toko, bulan dari sheet Kalender. Lima ribu baris dikali lima kolom. File membengkak, dan satu nama kategori yang berubah berarti menghitung ulang semuanya.

{{gambar:da_bintang}}

Dalam model, tiap tabel tetap di tempatnya dan dihubungkan dengan garis. Bentuknya sama dengan *star schema* di petak SQL: satu tabel fakta di tengah, dan tabel keterangan di sekelilingnya.

## Membangun modelnya

1. Klik di dalam tabel `Penjualan`, lalu **Power Pivot > Add to Data Model**. Ulangi untuk `Produk`, `Toko`, dan `Kalender`.
2. Di jendela Power Pivot, pilih **Home > Diagram View**.
3. Tarik garis dari kolom di tabel fakta ke pasangannya:
    - `Penjualan[Produk_ID]` ke `Produk[Produk_ID]`
    - `Penjualan[Toko_ID]` ke `Toko[Toko_ID]`
    - `Penjualan[Tanggal]` ke `Kalender[Tanggal]`
4. Pilih tabel Kalender, lalu **Design > Mark as Date Table**, pilih kolom Tanggal.

Setiap garis punya sisi **1** dan sisi **\***. Sisi 1 ada di tabel keterangan, karena satu produk hanya muncul sekali di sana. Kalau Power Pivot menolak membuat garisnya, kemungkinan ada kunci yang kembar di tabel keterangan.

Saringan mengalir dari sisi 1 ke sisi \*. Memilih kategori Minuman otomatis menyaring penjualan. Sebaliknya tidak.

## Tabel kalender itu wajib

Jangan mengandalkan tanggal di tabel penjualan. Hari tanpa transaksi tidak ada barisnya, dan rumus waktu akan melompatinya. Tabel kalender harus berisi **semua** hari tanpa celah, dari 1 Januari tahun pertama sampai 31 Desember tahun terakhir. Tambahkan keterangan apa pun yang berguna: kuartal, akhir pekan, sampai penanda Ramadan seperti di file ini.

## Measure pertama

*Measure* adalah rumus yang dihitung saat ditampilkan, mengikuti apa pun yang sedang disaring. Buat lewat **Power Pivot > Measures > New Measure**.

```
Penjualan Bersih :=
SUMX(Penjualan,
     Penjualan[Jumlah] * Penjualan[Harga] * (1 - Penjualan[Diskon]))
```

`SUMX` berjalan baris demi baris: untuk tiap baris hitung jumlah kali harga dikurangi diskon, lalu jumlahkan semuanya. Hasil tanpa saringan: **Rp2.183.294.755**.

Dari satu measure, yang lain tumbuh:

```
Modal := SUMX(Penjualan, Penjualan[Jumlah] * RELATED(Produk[Harga_Modal]))

Laba := [Penjualan Bersih] - [Modal]

Margin := DIVIDE([Laba], [Penjualan Bersih])

Jumlah Nota := DISTINCTCOUNT(Penjualan[Nota])

Rata per Nota := DIVIDE([Penjualan Bersih], [Jumlah Nota])
```

`RELATED` mengambil nilai dari tabel keterangan lewat garis yang sudah kamu buat, pengganti VLOOKUP. `DIVIDE` membagi dengan aman: kalau penyebutnya nol, hasilnya kosong, bukan error. `DISTINCTCOUNT` menghitung nota yang berbeda, karena satu nota bisa berisi beberapa baris.

Di Power BI, tanda `:=` ditulis `=` saja. Kalau pengaturan regional Windows-mu Indonesia, pemisah antarbagian memakai titik koma, bukan koma.

Buat PivotTable dari Data Model (**Insert > PivotTable > From Data Model**), taruh Kategori di Rows, lalu tarik ketiga measure:

| Kategori | Penjualan Bersih | Laba | Margin |
|---|---:|---:|---:|
| Sembako | 891.954.695 | 89.083.595 | 10,0% |
| Minuman | 677.394.630 | 146.195.330 | 21,6% |
| Makanan | 373.472.490 | 72.054.290 | 19,3% |
| Rumah tangga | 240.472.940 | 53.747.040 | 22,4% |

Sembako paling laris, tapi Minuman yang paling banyak menghasilkan laba.

## Kolom hitungan atau measure

| | Kolom hitungan | Measure |
|---|---|---|
| Dihitung | sekali, saat data dimuat | setiap kali tabel ditampilkan |
| Disimpan | ya, memakan memori | tidak |
| Cocok untuk | label untuk menyaring, misalnya "Nota besar" | angka yang diringkas |
| Contoh salah | kolom Margin per baris lalu dirata-ratakan | |

Baris terakhir itu kesalahan klasik. Rata-rata dari margin tiap baris bukan margin keseluruhan, karena nota Rp10.000 dihitung sama berat dengan nota Rp10 juta. Persentase selalu dihitung dari total dibagi total, dan itu tugas measure.

## Konteks: kunci memahami DAX

{{gambar:da_konteks}}

Setiap sel di PivotTable melihat bagian datanya sendiri. Sel di baris Minuman dan kolom 2026 hanya melihat penjualan minuman di 2026. Rumusnya tetap satu, yang berubah adalah data yang ia lihat. Itu yang disebut *filter context*.

Karena itu measure yang sama bisa dipakai di mana saja: per toko, per bulan, per produk, tanpa menulis ulang.

## CALCULATE: mengubah konteks

`CALCULATE` menghitung sebuah measure dengan saringan yang kamu ubah. Ini fungsi terpenting di DAX.

```
Penjualan Ramadan :=
CALCULATE([Penjualan Bersih], Kalender[Ramadan] = "Ya")

Pangsa Kategori :=
DIVIDE([Penjualan Bersih],
       CALCULATE([Penjualan Bersih], ALL(Produk)))
```

Yang pertama **menambah** saringan: hanya hari-hari Ramadan. Yang kedua **membuang** saringan: `ALL(Produk)` mengabaikan pilihan kategori, sehingga penyebutnya total semua produk. Hasilnya Sembako 40,9 persen, Minuman 31,0, Makanan 17,1, dan Rumah tangga 11,0.

Kalau ingin persentasenya mengikuti slicer yang dipilih pembaca, ganti `ALL` dengan `ALLSELECTED`.

## Membandingkan dengan tahun lalu

```
Tahun Lalu :=
CALCULATE([Penjualan Bersih], SAMEPERIODLASTYEAR(Kalender[Tanggal]))

Tumbuh := DIVIDE([Penjualan Bersih] - [Tahun Lalu], [Tahun Lalu])

Kumulatif := TOTALYTD([Penjualan Bersih], Kalender[Tanggal])
```

Taruh Tahun di Rows. Hasilnya: 2026 sebesar Rp776,8 juta, tahun lalu Rp743,5 juta, tumbuh **4,5 persen**. Lumayan.

Tapi tunggu. Data 2026 baru sampai Oktober. Kamu sedang membandingkan sepuluh bulan dengan dua belas bulan. Kalau yang dibandingkan Januari sampai Oktober di kedua tahun, angkanya Rp776,8 juta dan Rp599,3 juta: tumbuh **29,6 persen**. Laporan dengan angka 4,5 persen tidak salah hitung, ia salah bandingan, dan itu jauh lebih sulit ketahuan.

Perbaikannya: tandai hari yang sudah ada datanya, lalu suruh rumus berhenti di sana. Tambahkan kolom hitungan di tabel Kalender:

```
Ada_Data = Kalender[Tanggal] <= MAX(Penjualan[Tanggal])
```

Lalu ubah measure-nya:

```
Tahun Lalu Setara :=
CALCULATE([Penjualan Bersih],
    CALCULATETABLE(SAMEPERIODLASTYEAR(Kalender[Tanggal]),
                   Kalender[Ada_Data] = TRUE()))
```

`CALCULATETABLE` memotong kalendernya lebih dulu, baru digeser setahun ke belakang.

## Membaca hasilnya per cabang

Dengan measure yang sudah setara, taruh Nama_Toko di Rows dan 2026 di filter:

| Cabang | Jan–Okt 2026 | Jan–Okt 2025 | Tumbuh |
|---|---:|---:|---:|
| Bekasi Timur | 231.551.800 | 126.228.485 | 83,4% |
| Karawang Pusat | 271.314.530 | 198.873.220 | 36,4% |
| Cikampek | 184.132.300 | 165.317.510 | 11,4% |
| Purwakarta | 89.837.535 | 108.927.760 | -17,5% |

Totalnya tumbuh, tapi satu cabang menyusut. Kalau kamu hanya melaporkan total, berita terpentingnya hilang. Kasus Purwakarta dibedah sampai ke rekomendasinya di petak EDA, modul [Dari angka ke keputusan](da-09-langkah-berikutnya.html).

## Jebakan harga modal

Lihat margin per tahun: 13,3 persen di 2024, 16,3 di 2025, dan 19,6 di 2026. Kelihatannya grosir ini makin untung. Sebenarnya belum tentu. Tabel Produk hanya menyimpan satu harga modal, yaitu harga **sekarang**, sedangkan harga jualnya mengikuti waktu. Modal tahun 2024 dihitung dengan harga 2026, jadi labanya tampak terlalu kecil.

Obatnya menyimpan riwayat harga modal beserta masa berlakunya. Kalau datanya tidak ada, tulis batasan ini di bawah tabel. Jangan sampai orang lain yang menemukannya.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Semua baris menampilkan angka yang sama | relasinya belum dibuat atau putus | periksa Diagram View |
| Ada baris (blank) di PivotTable | kunci di tabel fakta tidak ada di tabel keterangan | lengkapi tabel keterangannya |
| Rumus waktu kosong atau salah | kalender bolong, atau belum ditandai | isi semua hari, Mark as Date Table |
| Total persentase bukan 100 persen | `ALL` dipakai di tempat `ALLSELECTED` | sesuaikan dengan slicer |
| Total kolom tidak sama dengan jumlah barisnya | measure dihitung ulang di baris total | itu memang benar untuk rasio dan hitungan unik |

## Latihan DA-11

:::soal 11.1 teks
Buat measure `Rata per Nota` dan bandingkan keempat cabang untuk Januari sampai Oktober 2026. Cabang mana yang tertinggi?
---
Karawang Pusat, sekitar Rp1.450.880 per nota. Berikutnya Bekasi Timur Rp1.293.586, Cikampek Rp1.083.131, dan Purwakarta Rp696.415.
:::

:::soal 11.2 teks
Tulis measure untuk penjualan yang memakai diskon 5 persen ke atas, lalu persentasenya dari total.
---
```
Penjualan Diskon := CALCULATE([Penjualan Bersih], Penjualan[Diskon] >= 0.05)
Persen Diskon := DIVIDE([Penjualan Diskon], [Penjualan Bersih])
```

Hasilnya 16,6 persen dari total penjualan.
:::

:::soal 11.3 teks
Tiga produk dengan laba terbesar di 2026? Apakah sama dengan tiga produk dengan penjualan terbesar?
---
Laba: Beras 5 kg (Rp19,8 juta), Biskuit kaleng (Rp15,6 juta), Mi instan (Rp14,5 juta). Penjualan: Beras, Minyak goreng, Mi instan. Minyak goreng laris tapi marginnya hanya 14 persen, sedangkan biskuit 24 persen.
:::

:::soal 11.4 teks
(Tantangan) Buat measure `Penjualan per Hari Buka` yang membagi penjualan dengan jumlah hari yang punya transaksi, lalu bandingkan Ramadan dan di luar Ramadan di 2026.
---
```
Penjualan per Hari Buka :=
DIVIDE([Penjualan Bersih], DISTINCTCOUNT(Penjualan[Tanggal]))
```

Saat Ramadan sekitar Rp5,2 juta per hari, di luar Ramadan Rp2,8 juta. Hampir dua kali lipat.
:::
===KUIS===
?? Di model data, sisi "1" dari sebuah relasi biasanya ada di tabel mana?
= Tabel keterangan seperti Produk
- Tabel fakta seperti Penjualan
- Tabel yang barisnya paling banyak
- Tabel yang dibuat paling akhir
> Satu produk hanya muncul sekali di tabel Produk, tapi bisa berkali-kali di Penjualan.
?? Kenapa margin tidak dihitung sebagai kolom per baris lalu dirata-ratakan?
= Nota kecil dan nota besar jadi sama berat
- Kolom tidak bisa berisi persentase
- Rata-rata hanya berlaku untuk kolom yang berisi tanggal
- Power Pivot membatasi jumlah kolom
> Margin keseluruhan adalah total laba dibagi total penjualan, dan itu tugas measure.
?? Apa yang dilakukan `ALL(Produk)` di dalam `CALCULATE`?
= Mengabaikan saringan produk yang sedang aktif
- Menampilkan semua produk satu per satu di tabel
- Menghapus produk yang tidak laku
- Menjumlahkan harga semua produk
> Itu yang membuat penyebut persentase tetap total semua produk.
?? Penjualan 2026 (Januari sampai Oktober) dibandingkan 2025 setahun penuh. Masalahnya?
= Sepuluh bulan dibandingkan dengan dua belas bulan
- Tahun 2026 belum boleh dilaporkan
- `SAMEPERIODLASTYEAR` hanya bekerja untuk satu bulan saja
- Angkanya harus dibulatkan dulu
> Bandingkan rentang yang sama. Di data ini, tumbuh 4,5 persen ternyata 29,6 persen.
?? Kenapa tabel kalender harus berisi semua hari, termasuk yang tanpa transaksi?
= Rumus waktu butuh urutan hari tanpa celah
- Supaya ukuran filenya cukup besar
- Supaya hari libur bisa dihapus
- Supaya PivotTable punya warna
> Tanpa itu, fungsi seperti `SAMEPERIODLASTYEAR` menghasilkan angka yang salah atau kosong.
?? `DIVIDE(a, b)` lebih aman daripada `a / b` karena apa?
= Penyebut nol menghasilkan kosong, bukan error
- Hasilnya selalu dibulatkan ke dua angka di belakang koma
- Bisa membagi teks
- Dihitung sekali saja
> Cabang baru yang belum punya penjualan tidak akan merusak laporan.
?? Apa yang dimaksud *filter context*?
= Bagian data yang dilihat sebuah sel saat rumusnya dihitung
- Daftar slicer yang tersedia
- Tabel yang disembunyikan dari orang yang membaca laporannya
- Urutan rumus di dalam measure
> Rumusnya satu. Yang berbeda di tiap sel adalah data yang terlihat olehnya.
?? PivotTable menampilkan baris (blank) di Kategori. Artinya?
= Ada produk di Penjualan yang tidak ada di tabel Produk
- Ada kategori yang namanya terlalu panjang untuk ditampilkan
- Measure-nya belum diberi format
- Slicer sedang tidak dipakai
> Kunci yang tidak punya pasangan dikumpulkan di baris kosong. Lengkapi tabel keterangannya.
?? Tabel Produk hanya menyimpan harga modal sekarang. Akibatnya?
= Laba tahun-tahun lama tidak akurat
- Penjualan tahun lama ikut berubah
- Relasinya tidak bisa dibuat
- Margin selalu nol
> Harga modal berubah dari waktu ke waktu. Simpan riwayatnya, atau tulis batasan ini di laporan.
?? Total penjualan naik 29,6 persen. Kenapa tetap perlu dilihat per cabang?
= Kenaikan total bisa menyembunyikan cabang yang menyusut
- Total tidak boleh ditampilkan ke atasan
- Persentase hanya berlaku untuk cabang
- Cabang selalu tumbuh dengan angka yang sama
> Purwakarta turun 17,5 persen, dan itu tidak terlihat sama sekali di angka total.
