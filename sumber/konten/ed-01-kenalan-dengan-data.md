<!--
judul: Kenalan dengan data
ringkas: Lima belas menit pertama dengan file baru, supaya tidak malu di rapat.
-->
# Kenalan dengan data

**Tujuan modul:** tahu apa isi sebuah file, dan apa yang salah dengannya, sebelum membuat satu grafik pun.

Kamu menerima `pelanggan.csv` dari tim teknis. Isinya 17.790 baris. Godaannya besar untuk langsung membuat PivotTable. Kalau itu yang kamu lakukan, laporanmu akan menyebut toko ini melayani 33 kota. Toko ini hanya melayani 12.

Modul ini berisi urutan pemeriksaan yang sama untuk file apa pun. Hafalkan urutannya, bukan rumusnya. File contohnya ada di [toko-online-mentah.zip](latihan/toko-online-mentah.zip).

## 1. Satu baris mewakili apa

Ini pertanyaan pertama, dan yang paling sering dilewati. Satu baris bisa berarti satu pelanggan, satu pesanan, satu barang di dalam pesanan, atau satu hari. Kalau salah menebak, semua hitungan berikutnya ikut salah.

Cara memeriksanya: cari kolom yang seharusnya unik, lalu bandingkan **banyaknya baris** dengan **banyaknya nilai yang berbeda**.

- Baris: 17.790
- `pelanggan_id` yang berbeda: 17.600

Tidak sama. Ada 190 baris berlebih. Jadi satu baris **belum** berarti satu pelanggan.

## 2. Kolomnya apa saja

Buat satu tabel seperti ini untuk setiap file baru. Sepuluh menit membuatnya menghemat berjam-jam.

[[tabel PROFILP]]

Di Python, tiga baris sudah cukup: `df.info()`, `df.nunique()`, `df.describe(include="all")`. Di Excel, buka lewat Power Query dan nyalakan **View > Column quality** serta **Column distribution**.

Dari tabel ini saja sudah ada tiga hal mencurigakan: `kota` punya 33 nilai, `gender` punya 6, dan `tgl_daftar` terbaca sebagai teks.

## 3. Yang kosong

`kode_promo` kosong di 13.978 baris, atau {{=100*13978/17790|0}}%. Apakah kolomnya rusak?

Tidak. Kosong di sini berarti **tidak memakai promo**. Tapi file tidak pernah memberi tahu itu. Ada tiga macam kosong, dan masing-masing diperlakukan berbeda:

| Kosong karena | Contohnya | Yang dilakukan |
|---|---|---|
| Memang tidak ada | tidak memakai promo | isi "Tanpa promo" |
| Ada, tapi tidak diketahui | umur tidak diisi | biarkan kosong, sebutkan banyaknya |
| Belum terjadi | tanggal keluar karyawan yang masih bekerja | biarkan, itu informasi |

Mengisi semuanya dengan nol adalah kesalahan yang mahal. Umur nol akan ikut dirata-ratakan.

## 4. Yang kembar

Ada 190 baris yang sama persis dengan baris lain. Kembar seperti ini aman dibuang, sisakan satu.

Hati-hati dengan yang **mirip**. "Eko Susanti" dan "eko susanti " mungkin orang yang sama, mungkin bukan. Untuk memutuskan, pakai kolom yang paling bisa dipercaya, yaitu ID. Jangan membuang orang hanya karena namanya sama. Di file ini hanya ada sekitar 3.300 nama untuk 17.600 orang.

## 5. Ejaannya

Tiga puluh tiga kota ternyata dua belas kota dengan berbagai ejaan. Yogyakarta saja ditulis empat cara: `Yogyakarta`, `YOGYAKARTA`, `Yogya`, dan `Jogja`. Ada juga `jakarta ` dengan spasi di belakang, yang tidak kelihatan di layar tapi dianggap berbeda oleh Excel.

Merapikannya butuh dua langkah: samakan huruf dan buang spasi (`=PROPER(TRIM(F2))`), lalu buat tabel pemetaan untuk sisanya. Caranya ada di DA-05 dan PY-03.

## 6. Yang tidak masuk akal

Untuk tiap kolom angka dan tanggal, lihat nilai terkecil dan terbesarnya. Lalu tanyakan: mungkinkah?

- `tahun_lahir`: 1960 sampai 2008. Umur 18 sampai 66. Mungkin.
- `tgl_daftar`: 1 Januari 2025 sampai 30 November 2026. Cocok dengan umur tokonya.
- Tanggal pesanan sebelum tanggal daftar? Nol baris. Bagus.

Batasnya wajar, tapi lihat **tahun lahir 2008** lebih dekat:

[[histo Pelanggan menurut tahun lahir. Ada yang aneh di ujung kanan | HISTL | x==2008 | Tahun lahir | Orang yang lahir tahun 2008 empat kali lebih banyak daripada yang lahir tahun 2007.]]

Mustahil orang berumur 18 tahun mendadak empat kali lebih banyak daripada yang 19 tahun. Penjelasan yang paling mungkin: formulir pendaftaran menolak umur di bawah 18, jadi yang lebih muda memilih 2008. Artinya kolom ini tidak boleh dipakai untuk menyimpulkan "pembeli kita banyak yang berumur 18".

Temuan seperti ini tidak akan pernah muncul dari rata-rata.

## 7. Cocokkan dengan sumber lain

Terakhir, bandingkan satu angka total dengan laporan yang sudah dipercaya orang. Kalau bagian keuangan mencatat penjualan September Rp488,9 juta dan hitunganmu Rp546 juta, jangan lanjut. Cari dulu selisihnya. Biasanya dari harga yang kelebihan nol, pesanan yang batal, atau tanggal yang terbaca terbalik.

## Menulis kamus data

Simpan hasil kenalanmu dalam **kamus data**. Satu baris per kolom:

| Kolom | Arti | Contoh | Catatan |
|---|---|---|---|
| pelanggan_id | nomor pelanggan, unik | 255 | 190 baris kembar sudah dibuang |
| kota | kota pengiriman | Karawang | 33 ejaan disatukan jadi 12 |
| kode_promo | kode saat mendaftar | BARU50 | kosong berarti tanpa promo |
| tahun_lahir | diisi sendiri | 1999 | 2008 tidak bisa dipercaya |

Semua dataset di situs ini punya kamus di halaman [Dataset](dataset.html). Pakai sebagai contoh.

## Melaporkannya

Kirim lima kalimat ini **sebelum** mulai menganalisis, bukan sesudahnya:

> File pelanggan berisi 17.790 baris, 190 di antaranya kembar dan sudah kubuang. Kota ditulis dengan 33 ejaan, sudah kusatukan jadi 12. Kode promo kosong kuanggap tidak memakai promo, tolong koreksi kalau salah. Tahun lahir 2008 menumpuk, jadi umur di bawah 20 tidak akan kupakai. Tanggal ditulis dengan tiga gaya, dan kubaca hari lebih dulu.

Kalau ada yang salah, kamu tahu hari ini. Bukan setelah presentasi.

## Kesalahan yang paling sering

- Menganggap file dari sistem pasti bersih.
- Menghapus semua baris yang punya sel kosong. Dari file ini, yang tersisa tinggal {{=100*(1-13978/17790)|0}}%.
- Memperbaiki data langsung di file aslinya. Simpan yang asli, kerjakan salinannya.
- Memeriksa di awal, lalu tidak mencatatnya. Bulan depan kamu akan mengulang semuanya.

## Latihan

:::soal 1.1 angka
Buka **pesanan.csv** dari file mentah.

? Banyak baris | angka:0 | len(mentah('pesanan.csv')) | baris
? `pesanan_id` yang berbeda | angka:0 | mentah('pesanan.csv').pesanan_id.nunique() | nomor
? Banyak cara menulis status | angka:0 | mentah('pesanan.csv').status.nunique() | tulisan
---
{{0}} baris untuk {{1}} nomor pesanan, jadi ada yang kembar. Status punya {{2}} tulisan, padahal hanya tiga yang sungguhan, ditambah TES untuk pesanan percobaan.
:::

:::soal 1.2 toko
Buat profil kecil tabel `pelanggan`: `baris`, `id_unik`, `kota_berbeda`, `tanpa_promo` (yang `kode_promo`-nya kosong), `lahir_termuda`, dan `lahir_tertua`. Hasilnya satu baris.
---
SELECT COUNT(*) AS baris,
       COUNT(DISTINCT pelanggan_id) AS id_unik,
       COUNT(DISTINCT kota) AS kota_berbeda,
       SUM(kode_promo IS NULL) AS tanpa_promo,
       MAX(tahun_lahir) AS lahir_termuda,
       MIN(tahun_lahir) AS lahir_tertua
FROM pelanggan;
:::

:::soal 1.3 angka
Buka **item.csv**. Harga satuan yang wajar di toko ini paling mahal Rp408.500.

? Harga satuan tertinggi di file | angka:0 | mentah('item.csv').harga_satuan.max() | rupiah
? Harga satuan terendah | angka:0 | mentah('item.csv').harga_satuan.min() | rupiah
? Baris yang harganya di atas Rp408.500 | angka:0 | (mentah('item.csv').harga_satuan>408500).sum() | baris
---
Tertinggi Rp{{0}} dan terendah Rp{{1}}, dua-duanya tidak masuk akal. {{2}} baris di atas batas wajar, dan hampir semuanya persis sepuluh kali harga seharusnya: ada nol yang berlebih.
:::

:::soal 1.4 teks
Kamu menerima file absensi. Kolom `jam_pulang` kosong di 6% baris. Sebutkan tiga kemungkinan artinya, dan cara membedakannya.
---
1. **Lupa absen pulang.** Tersebar acak di semua orang dan hari.
2. **Memang belum pulang saat file diambil.** Semuanya di tanggal terakhir.
3. **Mesinnya rusak.** Menumpuk di satu lokasi atau satu hari.

Cara membedakannya: pecah yang kosong menurut tanggal, lokasi, dan orang. Pola kosongnya sendiri adalah data.
:::
