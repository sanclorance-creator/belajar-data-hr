<!--
judul: Model bintang
ringkas: Menghubungkan tujuh tabel, membuat tabel kalender, dan mencegah angka berlipat ganda.
-->
# Model bintang

**Tujuan modul:** menghubungkan ketujuh tabel toko online supaya satu slicer bisa menyaring semuanya, dan angkanya tetap benar.

**Siapkan:** file Power BI baru, muat ketujuh CSV dari [toko-powerbi.zip](latihan/toko-powerbi.zip). Di Power Query, tambahkan kolom `tanggal` di tabel `pesanan` (**Add Column > Date > Date Only** dari `waktu`).

## Kenapa tidak digabung jadi satu tabel

Menggabungkan semuanya kelihatannya praktis. Masalahnya muncul saat menghitung ongkir. Satu pesanan punya satu ongkir, tapi kalau pesanan itu berisi tiga barang, setelah digabung ongkirnya tertulis tiga kali.

| | Total ongkir |
|---|---|
| Benar, dari tabel `pesanan` | Rp{{=PS.ongkir.sum()/1e6|0}} juta |
| Setelah digabung dengan `item_pesanan` | Rp{{=ITEM.ongkir.sum()/1e6|0}} juta |

Lebih dari dua kali lipat, tanpa satu pesan error pun. Model dengan relasi mencegah ini, karena tiap angka tetap tinggal di tabel asalnya.

## Fakta dan keterangan

Ada dua jenis tabel:

- **Tabel fakta** mencatat kejadian: `pesanan`, `item_pesanan`, `iklan_harian`, `sesi`. Barisnya banyak dan terus bertambah.
- **Tabel keterangan** (dimensi) menjelaskan: `produk`, `pelanggan`, `kota`, `Kalender`. Tiap baris unik, dan dari sinilah orang menyaring.

{{gambar:pb_model}}

## Membuat relasinya

1. Buka tampilan **Model** (tombol ketiga di kiri).
2. Power BI mungkin sudah menebak beberapa relasi dari nama kolom yang sama. Periksa semuanya. Tebakan itu kadang salah, misalnya menghubungkan `iklan_harian[pesanan]` ke tabel lain hanya karena namanya mirip.
3. Tarik kolom kunci dari satu tabel ke pasangannya, atau pakai **Manage relationships > New**.

| Dari (sisi 1) | Ke (sisi *) | Kolom |
|---|---|---|
| `kota` | `pelanggan` | kota |
| `pelanggan` | `pesanan` | pelanggan_id |
| `pesanan` | `item_pesanan` | pesanan_id |
| `produk` | `item_pesanan` | produk_id |
| `Kalender` | `pesanan` | Tanggal ke tanggal |
| `Kalender` | `iklan_harian` | Tanggal ke tanggal |
| `Kalender` | `sesi` | Tanggal ke tanggal |

Klik dua kali garisnya untuk melihat dua pengaturan penting:

- **Cardinality**: `One to many (1:*)`. Kalau yang muncul `Many to many`, berarti kunci di tabel keterangan ada yang kembar. Bereskan datanya, jangan diterima begitu saja.
- **Cross-filter direction**: `Single`. Saringan mengalir dari sisi 1 ke sisi *.

## Saringan mengalir satu arah

Pilih wilayah Jawa di slicer. Saringannya mengalir: `kota` ke `pelanggan` ke `pesanan` ke `item_pesanan`. Penjualan per wilayah langsung benar.

Sekarang pilih kategori Dapur. Saringannya sampai ke `item_pesanan`, tapi **tidak** naik ke `pesanan`. Jadi kalau kamu menghitung pesanan dengan menghitung baris tabel `pesanan`, hasilnya sama untuk semua kategori:

| Kategori | Menghitung baris `pesanan` | Yang benar |
|---|---|---|
| Dapur | {{=len(PS)|0}} | {{=ITEM[ITEM.kategori=='Dapur'].pesanan_id.nunique()|0}} |
| Pakaian | {{=len(PS)|0}} | {{=ITEM[ITEM.kategori=='Pakaian'].pesanan_id.nunique()|0}} |

Kalau semua baris menunjukkan angka yang sama, itu tanda saringannya tidak sampai. Obatnya bukan mengubah arah jadi **Both**. Itu memang membuat angkanya benar di sini, tapi bisa membuat jalur ganda di model yang lebih besar, dan hasilnya jadi sulit ditebak. Obatnya menghitung dari tabel yang tersaring: hitung `pesanan_id` yang berbeda di `item_pesanan`. Caranya di modul berikutnya.

## Tabel kalender

Matikan dulu kalender tersembunyi yang dibuat otomatis: **File > Options and settings > Options > Current File > Data Load**, hilangkan centang **Auto date/time**. Kalau dibiarkan, tiap kolom tanggal mendapat tabel tersembunyi sendiri, dan ukuran filenya membengkak.

Lalu buat satu kalender untuk semuanya: **Modeling > New table**.

```dax
Kalender =
ADDCOLUMNS(
    CALENDAR(DATE(2025, 1, 1), DATE(2026, 12, 31)),
    "Tahun", YEAR([Date]),
    "Bulan No", MONTH([Date]),
    "Bulan", FORMAT([Date], "MMM", "id-ID"),
    "Kuartal", "K" & ROUNDUP(MONTH([Date]) / 3, 0),
    "Tahun Bulan", FORMAT([Date], "yyyy-MM"),
    "Akhir Pekan", WEEKDAY([Date], 2) >= 6
)
```

Ganti nama kolom `Date` jadi `Tanggal`. Setelah itu tiga hal:

1. Klik kanan tabelnya, **Mark as date table**, pilih kolom `Tanggal`.
2. Klik kolom `Bulan`, lalu **Column tools > Sort by column > Bulan No**. Tanpa ini, bulannya berurut abjad: Agu, Apr, Des.
3. Kalendernya sampai 31 Desember 2026 walaupun datanya berhenti 30 November. Kalender harus selalu penuh satu tahun supaya rumus waktu bekerja benar.

Tabelnya harus berisi **{{=730|0}}** baris, dua tahun tanpa celah.

## Merapikan supaya orang lain tidak salah

- **Sembunyikan kunci di tabel fakta.** Klik kanan `item_pesanan[produk_id]` > **Hide in report view**. Orang akan memakai kolom dari tabel `produk`, yang saringannya mengalir ke mana-mana.
- **Atur Summarization.** `tahun_lahir` jangan dijumlahkan. **Column tools > Summarization > Don't summarize**.
- **Beri nama yang dimengerti.** `tgl_daftar` jadi `Tanggal Daftar`. Ganti nama sekarang, sebelum ada dua puluh measure yang memakainya. Power BI ikut memperbarui rumusnya, tapi catatan dan ingatan orang tidak.

## Kesalahan yang paling sering

- Mengubah semua relasi jadi **Both** karena satu tabel tidak cocok.
- Menghubungkan `pesanan[waktu]` yang berisi jam ke kalender. Pukul 14:20 tidak pernah sama dengan tanggal pukul 00:00, jadi hampir semua baris kehilangan pasangannya.
- Kalender yang hanya berisi tanggal yang ada penjualannya.

## Latihan

:::soal 4.1 angka
Buat Matrix: Rows `kota[wilayah]`, Values Count of `pesanan[pesanan_id]`.

? Pesanan (semua status) dari Sumatera | angka:0 | int((PS.wilayah=='Sumatera').sum()) | pesanan
? Pesanan (semua status) dari Bali | angka:0 | int((PS.wilayah=='Bali').sum()) | pesanan
---
Sumatera {{0}}, Bali {{1}}. Kalau semua wilayah menunjukkan {{=len(PS)|0}}, relasi `kota` ke `pelanggan` atau `pelanggan` ke `pesanan` belum tersambung.
:::

:::soal 4.2 angka
Buat Matrix: Rows `Kalender[Tahun Bulan]`, Values Sum of `iklan_harian[biaya]` dan Count of `pesanan[pesanan_id]`.

? Biaya iklan November 2026 | angka:1 | IK[IK.t>='2026-11-01'].biaya.sum()/1e6 | juta rupiah
? Pesanan (semua status) November 2026 | angka:0 | len(rentang(PS,'2026-11-01','2026-11-30')) | pesanan
? Jumlah baris tabel Kalender | angka:0 | 730 | baris
---
Biaya Rp{{0}} juta dan {{1}} pesanan. Dua tabel fakta bisa berdampingan di satu matrix karena sama-sama disaring oleh `Kalender`. Itu gunanya satu kalender untuk semua.
:::

:::soal 4.3 teks
Temanmu menggabungkan `pesanan` dan `item_pesanan` lewat Merge Queries, lalu menjumlahkan ongkir. Jelaskan dalam dua kalimat kenapa hasilnya terlalu besar, dan apa yang sebaiknya ia lakukan.
---
Ongkir dicatat sekali per pesanan, tapi setelah digabung ia terulang di setiap barang dalam pesanan itu, jadi pesanan berisi tiga barang dihitung tiga kali. Sebaiknya kedua tabel dibiarkan terpisah dan dihubungkan dengan relasi, lalu ongkir dijumlahkan dari tabel `pesanan`.
:::
