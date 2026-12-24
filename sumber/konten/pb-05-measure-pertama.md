<!--
judul: Measure pertama
ringkas: Membedakan measure dan kolom hitungan, lalu menulis penjualan, laba, dan margin yang benar di mana saja.
-->
# Measure pertama

**Tujuan modul:** menulis sepuluh measure dasar yang akan dipakai di semua laporanmu, dan mencocokkannya dengan angka sebenarnya.

**Siapkan:** model dari [Model bintang](pb-04-model-bintang.html), dengan semua relasi tersambung.

## Kolom hitungan atau measure

| | Kolom hitungan | Measure |
|---|---|---|
| Dihitung | saat data dimuat | saat ditampilkan |
| Hasilnya | satu nilai per baris, disimpan | satu angka per sel, tidak disimpan |
| Dipakai untuk | sumbu, slicer, baris matrix | nilai yang ditampilkan |
| Contoh | kelompok umur | margin |

Margin adalah contoh paling jelas. Kalau dihitung per baris lalu dirata-ratakan, sebuah pulpen Rp32.000 sama beratnya dengan kompor Rp389.000. Sebagai measure, margin dihitung dari total laba dibagi total penjualan, di tingkat mana pun ia ditampilkan.

Aturan praktis: kalau hasilnya mau ditaruh di sumbu atau slicer, buat kolom. Selain itu, buat measure.

## Satu tempat untuk semua measure

**Home > Enter data**, beri nama tabelnya `Ukuran`, lalu Load. Setelah measure pertama dibuat di sana, sembunyikan kolom kosongnya. Semua measure berkumpul di satu tempat dan mudah dicari.

Klik kanan tabel `Ukuran` > **New measure**.

## Penjualan

```dax
Penjualan =
CALCULATE(
    SUMX(
        item_pesanan,
        item_pesanan[jumlah] * item_pesanan[harga_satuan]
            * (1 - item_pesanan[diskon_persen] / 100)
    ),
    pesanan[status] = "Selesai"
)
```

Baca dari dalam:

- `SUMX` menyusuri `item_pesanan` baris demi baris, menghitung nilai tiap baris, lalu menjumlahkannya.
- `CALCULATE(..., pesanan[status] = "Selesai")` menambah satu saringan: hanya pesanan Selesai. Saringan itu mengalir dari `pesanan` ke `item_pesanan` lewat relasi yang kamu buat.

Atur formatnya di **Measure tools**: Whole number, dengan pemisah ribuan. Untuk "Rp" di depan, tulis format khusus `"Rp"#,0`.

Taruh di Card. Hasilnya harus **Rp{{=OK_.nilai.sum()|0}}** untuk seluruh periode. Kalau berbeda, jangan lanjut dulu.

## Sembilan yang lain

```dax
Modal =
CALCULATE(
    SUMX(item_pesanan, item_pesanan[jumlah] * RELATED(produk[harga_modal])),
    pesanan[status] = "Selesai"
)

Laba = [Penjualan] - [Modal]

Margin = DIVIDE([Laba], [Penjualan])

Jumlah Pesanan =
CALCULATE(
    DISTINCTCOUNT(item_pesanan[pesanan_id]),
    pesanan[status] = "Selesai"
)

Nilai per Pesanan = DIVIDE([Penjualan], [Jumlah Pesanan])

Semua Pesanan = COUNTROWS(pesanan)

Pembatalan =
DIVIDE(
    CALCULATE([Semua Pesanan], pesanan[status] = "Dibatalkan"),
    [Semua Pesanan]
)

Biaya Iklan = SUM(iklan_harian[biaya])

ROAS = DIVIDE(SUM(iklan_harian[pendapatan]), [Biaya Iklan])
```

Tiga hal yang perlu diperhatikan:

- `RELATED` mengambil nilai dari tabel di sisi 1, mirip VLOOKUP tapi lewat relasi. Ia hanya bekerja di dalam rumus yang menyusuri baris, seperti `SUMX`.
- `DIVIDE` mengembalikan kosong kalau pembaginya nol. Tanda bagi biasa menghasilkan Infinity atau error yang merusak seluruh visual.
- `Jumlah Pesanan` menghitung dari `item_pesanan`, bukan dari `pesanan`, supaya saringan kategori ikut berlaku. Itu jawaban dari masalah di modul sebelumnya.

## Mencocokkan

Buat Matrix: Rows `produk[kategori]`, Values keempat measure ini, dengan saringan tahun 2026. Hasilnya harus persis begini:

[[tabel _tab('kategori') | 1,1,1,0]]

Perhatikan jumlah pesanannya. Kalau keenam baris itu dijumlahkan, hasilnya {{=_tab('kategori').Pesanan.sum()|0}}, padahal totalnya {{=npes('2026-01-01','2026-11-30')|0}}. Bukan salah hitung: satu pesanan bisa berisi barang dari beberapa kategori. Baris Total di matrix menunjukkan {{=npes('2026-01-01','2026-11-30')|0}}, dan itu yang benar.

## Measure memakai measure

`Laba` memakai `[Penjualan]`, tidak menulis ulang rumusnya. Kalau suatu hari definisi penjualan berubah, misalnya retur ikut dikurangi, kamu mengubah satu tempat dan semuanya ikut benar.

Penulisan yang disepakati banyak orang: nama kolom selalu lengkap dengan tabelnya, `pesanan[status]`. Nama measure tanpa tabel, `[Penjualan]`. Sekali lihat, kamu tahu mana yang mana.

## Implicit measure, sebaiknya tidak

Menarik kolom `ongkir` ke visual dan membiarkan Power BI menjumlahkannya disebut *implicit measure*. Boleh untuk mengintip, tapi jangan untuk laporan. Definisinya tersembunyi di dalam visual, tidak punya nama, dan tidak bisa dipakai measure lain.

## Kesalahan yang paling sering

- Membuat kolom hitungan untuk semuanya. File membengkak, dan persentasenya salah saat dijumlahkan.
- Lupa saringan Selesai di salah satu measure, sehingga `Laba` dan `Penjualan` bercerita tentang pesanan yang berbeda.
- Mencocokkan hanya totalnya. Selalu cocokkan juga dua atau tiga baris rinciannya.

## Latihan

:::soal 5.1 angka
Pakai measure di atas, saring tahun 2026.

? Laba seluruh toko | angka:1 | laba('2026-01-01','2026-11-30')/1e6 | juta rupiah
? Margin | angka:1 | 100*MG26 | %
? Nilai per Pesanan | angka:0~2 | jual('2026-01-01','2026-11-30')/npes('2026-01-01','2026-11-30') | rupiah
? Pembatalan | angka:1 | 100*(rentang(PS,'2026-01-01','2026-11-30').status=='Dibatalkan').mean() | %
---
Laba Rp{{0}} juta, margin {{1}} persen, nilai per pesanan Rp{{2}}, pembatalan {{3}} persen.
:::

:::soal 5.2 angka
Tulis measure `Barang per Pesanan`: rata-rata banyaknya barang (jumlah `jumlah`) dalam satu pesanan Selesai.

? Barang per pesanan, 2026 | angka:2 | rentang(OK_,'2026-01-01','2026-11-30').jumlah.sum()/npes('2026-01-01','2026-11-30') | barang
? Barang per pesanan, 2025 | angka:2 | rentang(OK_,'2025-01-01','2025-12-31').jumlah.sum()/npes('2025-01-01','2025-12-31') | barang
---
```dax
Barang per Pesanan =
DIVIDE(
    CALCULATE(SUM(item_pesanan[jumlah]), pesanan[status] = "Selesai"),
    [Jumlah Pesanan]
)
```

Hasilnya {{0}} di 2026 dan {{1}} di 2025.
:::

:::soal 5.3 angka
Buat kolom hitungan `Kelompok Umur` di tabel `pelanggan` dari `tahun_lahir`: di bawah 25, 25 sampai 34, dan 35 ke atas, memakai umur di tahun 2026 (2026 dikurangi tahun lahir).

? Pelanggan berumur di bawah 25 | angka:0 | int((2026-toko('select tahun_lahir from pelanggan').tahun_lahir<25).sum()) | orang
? Pelanggan berumur 35 ke atas | angka:0 | int((2026-toko('select tahun_lahir from pelanggan').tahun_lahir>=35).sum()) | orang
---
```dax
Kelompok Umur =
VAR Umur = 2026 - pelanggan[tahun_lahir]
RETURN
SWITCH(
    TRUE(),
    Umur < 25, "Di bawah 25",
    Umur < 35, "25 sampai 34",
    "35 ke atas"
)
```

Ini harus kolom, bukan measure, karena mau dipakai sebagai baris atau slicer.
:::
