<!--
judul: Membersihkan di Power Query
ringkas: Memeriksa mutu kolom, membaca tanggal Indonesia, dan membuat langkah pembersihan yang bisa diulang.
-->
# Membersihkan di Power Query

**Tujuan modul:** mengambil data yang berantakan langsung dari sistem, lalu membersihkannya dengan langkah yang tercatat dan bisa dijalankan lagi bulan depan.

**Siapkan:** [toko-online-mentah.zip](latihan/toko-online-mentah.zip), ekstrak ke folder terpisah. Buat file Power BI baru, jangan dicampur dengan laporan kemarin.

## Load atau Transform Data

Setiap memuat file ada dua tombol. **Load** memasukkan data apa adanya. **Transform Data** membuka Power Query dulu. Kalau kamu belum pernah melihat isi filenya, selalu pilih yang kedua.

Power Query di Power BI sama dengan yang ada di Excel. Kalau modul [Power Query](da-10-power-query.html) di petak Excel sudah kamu selesaikan, bagian awal ini tinggal pengulangan.

1. **Get data > Text/CSV**, pilih `pesanan.csv`. Pemisahnya titik koma, dan biasanya terbaca otomatis.
2. Pilih **Transform Data**.
3. Beri nama query-nya `pesanan` di kotak **Name** sebelah kanan.

Setiap yang kamu lakukan muncul di **Applied Steps**. File aslinya tidak pernah berubah.

## Periksa mutunya dulu

Di tab **View**, centang **Column quality**, **Column distribution**, dan **Column profile**. Di atas tiap kolom muncul persentase nilai yang sah, error, dan kosong.

Satu jebakan: di pojok kiri bawah tertulis *Column profiling based on top 1000 rows*. Klik tulisan itu dan ganti jadi **entire data set**. Kotoran sering bersembunyi setelah baris ke-1000.

Klik kolom `status`. Yang seharusnya tiga nilai ternyata jauh lebih banyak: `Selesai`, `SELESAI`, `selesai ` dengan spasi, bahkan `TES`.

## Empat perbaikan yang paling sering dipakai

**1. Teks yang tidak seragam.** Pilih kolom `status`, lalu **Transform > Format > Trim**, disusul **Capitalize Each Word**. `SELESAI` dan `selesai ` sekarang sama-sama jadi `Selesai`.

**2. Baris yang tidak seharusnya ada.** Buka saringan kolom `status`, hilangkan centang `Tes`. Ada {{=int((mentah('pesanan.csv').status=='TES').sum())|0}} pesanan percobaan.

**3. Baris kembar.** Pilih semua kolom (klik kolom pertama, tahan Shift, klik kolom terakhir), lalu **Home > Remove Rows > Remove Duplicates**. Memilih semua kolom berarti hanya baris yang benar-benar sama persis yang dibuang. {{=int(mentah('pesanan.csv').duplicated().sum())|0}} baris hilang.

**4. Nilai yang salah tulis.** **Transform > Replace Values** untuk mengganti `Bayar di tempat` jadi `COD`, `Transfer` jadi `Transfer bank`, dan `E-wallet` jadi `Dompet digital`. Kalau penggantinya banyak, buat tabel kecil berisi pasangan "tertulis" dan "seharusnya", lalu gabungkan dengan **Merge Queries**. Tabel pemetaan jauh lebih mudah diperiksa daripada dua puluh langkah Replace.

## Tanggal: bagian yang paling berbahaya

Kolom `waktu` memakai tiga gaya:

| Tertulis | Artinya |
|---|---|
| `2026-03-05 14:20` | 5 Maret |
| `05/03/2026 14:20` | 5 Maret, gaya Indonesia |
| `5 Maret 2026 14:20` | 5 Maret |

Kalau kamu mengubah tipenya begitu saja, hasilnya bergantung pada pengaturan wilayah laptopmu. Di pengaturan Amerika, `05/03/2026` jadi 3 Mei, tanpa pesan error apa pun.

Cara yang aman: hapus dulu langkah **Changed Type** yang dibuat otomatis untuk kolom itu, supaya isinya kembali jadi teks. Lalu klik kanan kolomnya, **Change Type > Using Locale**, pilih **Date/Time** dan **Indonesian (Indonesia)**. Dengan pengaturan ini `05/03/2026` dibaca 5 Maret, dan nama bulan seperti `Maret` dikenali.

Sesudahnya, periksa: apakah ada yang Error, dan apakah tanggal terkecil dan terbesarnya masuk akal? Di file ini seharusnya 1 Januari 2025 sampai 30 November 2026.

> Nama bulan berbahasa Indonesia bisa diperlakukan sedikit berbeda antar versi Windows. Kalau masih ada Error, saring baris yang Error, lihat isinya, lalu ganti nama bulannya dengan angka lewat tabel pemetaan.

## Menambah kolom tanggal

Model kita nanti butuh tanggal tanpa jam. Pilih kolom `waktu`, lalu **Add Column > Date > Date Only**, dan beri nama `tanggal`. Buat juga **Add Column > Time > Hour > Hour**, beri nama `jam`.

Dua kolom kecil ini lebih berguna, dan lebih ringan, daripada satu kolom berisi menit yang hampir semuanya berbeda.

## Mengawasi harga yang aneh

Buka `item.csv` di query baru. Gabungkan dengan `produk.csv` lewat **Merge Queries** (kunci `produk_id`, jenis **Left Outer**), ambil kolom `harga_jual`. Sebagian harga kelebihan satu nol, jadi sepuluh kali lipat harga jualnya. **Conditional Column** bisa membandingkan dua kolom, tapi tidak bisa mengalikan di dalam syaratnya. Untuk itu pakai **Add Column > Custom Column**:

```
if [harga_satuan] > 5 * [harga_jual]
then [harga_satuan] / 10
else [harga_satuan]
```

Itu bahasa M, bahasa di balik semua tombol Power Query. Huruf besar kecilnya berpengaruh: `if`, `then`, dan `else` selalu huruf kecil. {{=n_nol()|0}} baris diperbaiki dengan satu aturan yang bisa dibaca siapa saja.

## Tutup dan simpan

**Home > Close & Apply**. Query bantuan, misalnya tabel pemetaan, tidak perlu ikut masuk ke model: klik kanan query-nya dan hilangkan centang **Enable load**.

## Kesalahan yang paling sering

- Mengubah tipe tanggal di langkah pertama, sebelum tahu gayanya.
- Menghapus duplikat hanya berdasarkan `pesanan_id`, lalu heran kenapa versi yang tersisa bukan yang terbaru.
- Memberi nama langkah `Filtered Rows3`. Klik kanan dan ganti jadi `Buang pesanan tes`. Enam bulan lagi kamu akan berterima kasih.

## Latihan

:::soal 2.1 angka
Bersihkan `pesanan.csv` sampai selesai: status rapi, pesanan tes dan baris kembar dibuang.

? Jumlah baris setelah bersih | angka:0 | len(PS) | baris
? Pesanan berstatus Selesai | angka:0 | int((PS.status=='Selesai').sum()) | pesanan
? Pesanan dengan pembayaran COD | angka:0 | int((PS.metode_bayar=='COD').sum()) | pesanan
---
{{0}} baris, {{1}} Selesai, {{2}} COD. Kalau COD-nya lebih kecil, `Bayar di tempat` belum disamakan.
:::

:::soal 2.2 angka
Periksa tanggalmu dengan menghitung per bulan.

? Pesanan (semua status) di bulan Maret 2026 | angka:0 | len(rentang(PS,'2026-03-01','2026-03-31')) | pesanan
? Pesanan pada tanggal 11 November 2026 | angka:0 | len(rentang(PS,'2026-11-11','2026-11-11')) | pesanan
---
Maret {{0}}, dan 11 November {{1}}. Kalau angkanya beda jauh, hari dan bulan sebagian baris tertukar.
:::

:::soal 2.3 teks
Rapikan kolom `kota` di `pelanggan.csv` jadi 12 nama resmi memakai tabel pemetaan. Bagaimana caramu memastikan tidak ada ejaan yang terlewat?
---
Gabungkan dengan Left Outer, lalu saring kolom hasil gabungan yang kosong. Yang tersisa adalah ejaan yang belum ada di tabel pemetaan. Setelah kosong semua, hitung nilai uniknya: harus tepat 12. Bulan depan, saringan yang sama langsung menunjukkan kalau ada ejaan baru.
:::
