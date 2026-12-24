<!--
judul: CALCULATE dan konteks
ringkas: Memahami konteks saringan sampai bisa menebak hasil measure sebelum menjalankannya.
-->
# CALCULATE dan konteks

**Tujuan modul:** menebak hasil sebuah measure sebelum menjalankannya. Kalau itu sudah bisa, sisanya tinggal mencari nama fungsi.

**Siapkan:** model dan measure dari modul [Measure pertama](pb-05-measure-pertama.html). Buat halaman kosong untuk mencoba.

## Satu rumus, banyak jawaban

`[Penjualan]` ditulis sekali, tapi menghasilkan angka berbeda di tiap sel. Yang berubah bukan rumusnya, melainkan baris mana yang masih tersisa saat rumusnya dihitung. Kumpulan saringan itu disebut **konteks saringan**.

{{gambar:pb_konteks}}

Urutannya selalu sama: saring dulu, baru hitung. Tiap sel dihitung sendiri-sendiri, termasuk baris Total. Baris Total bukan jumlah dari baris di atasnya. Ia dihitung ulang dengan saringan yang lebih longgar. Itu sebabnya total margin selalu benar walaupun margin tidak bisa dijumlahkan.

## CALCULATE mengubah saringannya

```dax
Penjualan Dapur = CALCULATE([Penjualan], produk[kategori] = "Dapur")
```

Taruh di Matrix dengan baris `produk[kategori]`. Sebelum melihat hasilnya, tebak dulu: berapa di baris Pakaian?

[[tabel pd.DataFrame({'Penjualan (juta)':_tab('kategori')['Penjualan (juta)'],'Penjualan Dapur (juta)':_tab('kategori')['Penjualan (juta)'].max()}) | 1,1]]

Semua baris berisi angka yang sama. Syarat di dalam CALCULATE **menggantikan** saringan pada kolom yang sama. Saringan "Pakaian" dibuang, diganti "Dapur". Saringan pada kolom lain, misalnya tahun, tetap berlaku.

Kalau yang kamu mau adalah "Dapur, tapi hanya kalau barisnya memang Dapur", tambahkan `KEEPFILTERS`:

```dax
Hanya Dapur = CALCULATE([Penjualan], KEEPFILTERS(produk[kategori] = "Dapur"))
```

Sekarang baris selain Dapur kosong.

## Persen dari total

Pertanyaan yang paling sering: kategori ini berapa persen dari semuanya?

```dax
Penjualan Semua Kategori =
CALCULATE([Penjualan], REMOVEFILTERS(produk))

Porsi Kategori = DIVIDE([Penjualan], [Penjualan Semua Kategori])
```

`REMOVEFILTERS(produk)` membuang semua saringan dari tabel produk. Untuk tahun 2026:

[[tabel pd.DataFrame({'Penjualan (juta)':_tab('kategori')['Penjualan (juta)'],'Porsi %':100*_tab('kategori')['Penjualan (juta)']/_tab('kategori')['Penjualan (juta)'].sum()}) | 1,1]]

Sekarang bayangkan ada slicer kategori, dan orang memilih Dapur dan Pakaian saja. Dengan `REMOVEFILTERS`, porsinya tetap {{=100*_tab('kategori')['Penjualan (juta)']['Dapur']/_tab('kategori')['Penjualan (juta)'].sum()|1}} dan {{=100*_tab('kategori')['Penjualan (juta)']['Pakaian']/_tab('kategori')['Penjualan (juta)'].sum()|1}} persen, karena pembaginya masih seluruh toko. Kalau yang diinginkan adalah porsi dari **yang dipilih**, pakai `ALLSELECTED`:

```dax
Porsi dari Pilihan =
DIVIDE([Penjualan], CALCULATE([Penjualan], ALLSELECTED(produk)))
```

Dapur jadi {{=100*_tab('kategori')['Penjualan (juta)']['Dapur']/(_tab('kategori')['Penjualan (juta)']['Dapur']+_tab('kategori')['Penjualan (juta)']['Pakaian'])|1}} persen dan Pakaian {{=100*_tab('kategori')['Penjualan (juta)']['Pakaian']/(_tab('kategori')['Penjualan (juta)']['Dapur']+_tab('kategori')['Penjualan (juta)']['Pakaian'])|1}} persen. Dua-duanya benar, untuk pertanyaan yang berbeda. Tulis di judulnya mana yang kamu pakai.

| Fungsi | Membuang saringan dari |
|---|---|
| `REMOVEFILTERS(produk)` | seluruh tabel produk |
| `REMOVEFILTERS(produk[kategori])` | satu kolom saja |
| `REMOVEFILTERS()` | semuanya |
| `ALLSELECTED(produk)` | baris visual, tapi slicer tetap berlaku |

## VAR membuatnya terbaca

```dax
Selisih dari Rata-rata Kategori =
VAR PenjualanIni = [Penjualan]
VAR RataKategori =
    AVERAGEX(
        ALL(produk[kategori]),
        [Penjualan]
    )
RETURN
PenjualanIni - RataKategori
```

`VAR` dihitung sekali, di tempat ia ditulis, lalu nilainya tidak berubah lagi. Dua akibatnya: rumus lebih cepat karena tidak dihitung ulang, dan hati-hati, membungkus sebuah variabel dengan `CALCULATE` tidak mengubah apa pun:

```dax
Salah =
VAR P = [Penjualan]
RETURN CALCULATE(P, REMOVEFILTERS(produk))   // tetap P yang tadi
```

Variabel juga alat terbaik untuk mencari kesalahan. Ganti baris setelah `RETURN` dengan nama variabelnya satu per satu, dan lihat di mana angkanya mulai aneh.

## Konteks baris

`SUMX` dan `AVERAGEX` menyusuri baris. Saat menyusuri, ada konteks lain: **konteks baris**, yaitu baris yang sedang dilihat. Menyebut sebuah measure di dalamnya otomatis mengubah baris itu jadi saringan. Inilah yang membuat `AVERAGEX(ALL(produk[kategori]), [Penjualan])` bekerja: untuk tiap kategori, `[Penjualan]` dihitung hanya untuk kategori itu.

Contoh yang berguna:

```dax
Pelanggan Setia =
COUNTROWS(
    FILTER(
        VALUES(pesanan[pelanggan_id]),
        [Jumlah Pesanan] >= 3
    )
)
```

Untuk tiap pelanggan, hitung jumlah pesanannya, lalu simpan yang minimal tiga. Tanpa saringan tahun, hasilnya {{=int((RFM.F>=3).sum())|0}} orang.

## Kapan memakai FILTER

`CALCULATE([Penjualan], produk[kategori] = "Dapur")` sudah cukup untuk syarat sederhana. `FILTER` dibutuhkan saat syaratnya memakai measure, seperti contoh di atas. Hindari menyaring seluruh tabel fakta:

```dax
// lambat: menyusuri 101 ribu baris, dan mengganti saringan seluruh tabel
CALCULATE([Penjualan], FILTER(item_pesanan, item_pesanan[diskon_persen] > 0))

// cukup begini
CALCULATE([Penjualan], item_pesanan[diskon_persen] > 0)
```

## Kesalahan yang paling sering

- Mengira CALCULATE menambah saringan. Untuk kolom yang sama, ia mengganti.
- Memakai `ALL` untuk porsi, lalu bingung kenapa jumlahnya tidak 100 persen saat slicer dipakai.
- Menulis satu measure sepanjang 40 baris. Pecah jadi tiga measure bernama.

## Latihan

:::soal 7.1 angka
Tulis `Penjualan Diskon` (barang dengan `diskon_persen` di atas nol) dan `Porsi Diskon`. Saring tahun 2026.

? Porsi penjualan yang memakai diskon | angka:1 | 100*rentang(OK_[OK_.diskon_persen>0],'2026-01-01','2026-11-30').nilai.sum()/jual('2026-01-01','2026-11-30') | %
? Porsi yang sama, khusus November 2026 | angka:1 | 100*rentang(OK_[OK_.diskon_persen>0],'2026-11-01','2026-11-30').nilai.sum()/bln('2026-11') | %
---
```dax
Penjualan Diskon = CALCULATE([Penjualan], item_pesanan[diskon_persen] > 0)
Porsi Diskon = DIVIDE([Penjualan Diskon], [Penjualan])
```

{{0}} persen sepanjang 2026 dan {{1}} persen di November, karena di 11.11 semua barang didiskon.
:::

:::soal 7.2 angka
Buat Matrix: Rows `kota[wilayah]`, Values `[Penjualan]`, dan porsi tiap wilayah dari seluruh toko. Saring 2026.

? Porsi Jawa | angka:1 | 100*_tab('wilayah')['Penjualan (juta)']['Jawa']/_tab('wilayah')['Penjualan (juta)'].sum() | %
? Porsi Bali | angka:1 | 100*_tab('wilayah')['Penjualan (juta)']['Bali']/_tab('wilayah')['Penjualan (juta)'].sum() | %
---
```dax
Porsi Wilayah =
DIVIDE([Penjualan], CALCULATE([Penjualan], REMOVEFILTERS(kota)))
```

Jawa {{0}} persen, Bali {{1}} persen. Kalau semua barisnya 100 persen, saringan yang dibuang salah tabel.
:::

:::soal 7.3 angka
Tulis `Pelanggan Setia` seperti contoh, lalu buat versi yang minimal **lima** pesanan Selesai, tanpa saringan tahun.

? Pelanggan dengan minimal lima pesanan Selesai | angka:0 | int((RFM.F>=5).sum()) | orang
? Persen penjualan yang berasal dari mereka | angka:1 | 100*RFM[RFM.F>=5].M.sum()/RFM.M.sum() | %
---
```dax
Pelanggan Lima Kali =
VAR Setia = FILTER(VALUES(pesanan[pelanggan_id]), [Jumlah Pesanan] >= 5)
RETURN COUNTROWS(Setia)

Porsi Pelanggan Lima Kali =
VAR Setia = FILTER(VALUES(pesanan[pelanggan_id]), [Jumlah Pesanan] >= 5)
RETURN DIVIDE(CALCULATE([Penjualan], Setia), [Penjualan])
```

{{0}} orang menyumbang {{1}} persen penjualan. Tabel hasil `FILTER` bisa langsung dipakai sebagai saringan di `CALCULATE`.
:::
