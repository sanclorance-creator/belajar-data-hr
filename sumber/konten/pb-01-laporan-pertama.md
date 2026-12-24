<!--
judul: Laporan pertama
ringkas: Memasang Power BI Desktop, memuat CSV, dan membuat laporan pertama yang angkanya bisa dicocokkan.
-->
# Laporan pertama

**Tujuan modul:** memasang Power BI Desktop, memuat data toko online, dan membuat satu halaman berisi tiga visual yang angkanya sudah kamu cocokkan.

**Siapkan:** [toko-powerbi.zip](latihan/toko-powerbi.zip), lalu ekstrak ke satu folder, misalnya `Dokumen\toko`. Isinya tujuh file CSV yang sudah rapi.

## Power BI itu apa, dan kapan dipakai

Excel cocok untuk menghitung dan mencoba-coba. Power BI cocok saat angka yang sama akan dilihat banyak orang, berulang kali, dari data yang terus bertambah. Sekali laporannya jadi, bulan depan kamu cukup menekan **Refresh**.

{{gambar:pb_alur}}

| Pakai Excel kalau | Pakai Power BI kalau |
|---|---|
| hitungannya sekali jadi | laporannya dibuka tiap minggu |
| perlu mengetik atau mengubah angka | datanya hanya dibaca |
| satu dua tabel kecil | beberapa tabel, ratusan ribu baris |
| yang membuka hanya kamu | yang membuka satu tim |

Power BI Desktop gratis dan berjalan di Windows 10 atau 11. Minimal 2 GB memori kosong, lebih baik 4 GB ke atas. Kamu **tidak perlu akun** untuk membuat laporan. Akun baru dibutuhkan untuk membagikannya lewat internet, dan itu dibahas di level Senior.

## Memasangnya

1. Buka [halaman Unduhan](unduhan.html#un-pb), lalu pasang lewat Microsoft Store. Versi Store diperbarui sendiri tiap bulan dan tidak butuh izin admin.
2. Jalankan. Kalau muncul ajakan masuk dengan akun, tutup saja.
3. Kalau tombol di sebuah jendela terpotong, periksa **Settings > System > Display** di Windows. Microsoft menyarankan skala 100 persen, karena di skala yang lebih besar sebagian jendela tidak tampil utuh.

{{gambar:pb_layar}}

Banyak tutorial lama memakai visual **Q&A**, tempat mengetik pertanyaan dalam bahasa Inggris. Lewati saja bagian itu, karena Microsoft memensiunkannya akhir Desember 2026.

## Memuat data

1. Di ribbon **Home**, pilih **Get data > Text/CSV**, lalu buka `pesanan.csv`.
2. Muncul pratinjau. Periksa dua hal: kolomnya terpisah rapi, dan `waktu` terbaca sebagai tanggal.
3. Pilih **Load**.
4. Ulangi untuk `item_pesanan.csv`, `produk.csv`, dan `pelanggan.csv`.

Di panel **Data** sebelah kanan sekarang ada empat tabel. Ikon Σ di depan sebuah kolom berarti Power BI menganggapnya angka yang boleh dijumlahkan. Hati-hati: `pesanan_id` juga angka, tapi menjumlahkan nomor pesanan tidak ada artinya.

Buka tampilan **Table** (tombol kedua di kiri) dan klik tabel `pesanan`. Di bawah tertulis jumlah barisnya: **{{=len(PS)|0}}**. Biasakan mencocokkan angka ini dengan sumbernya sebelum membuat apa pun.

## Visual pertama

Kembali ke tampilan **Report**.

1. Klik bagian kosong di kanvas, lalu pilih ikon **Clustered column chart** di panel Visualizations.
2. Tarik `pesanan[status]` ke **X-axis**, dan `pesanan[pesanan_id]` ke **Y-axis**.
3. Power BI menjumlahkan nomornya. Klik panah kecil di samping nama kolom itu, lalu ganti **Sum** jadi **Count**.

Hasil yang benar:

[[tabel PS.status.value_counts().rename_axis('status').to_frame('Pesanan') | 0]]

Kesalahan "menjumlahkan nomor" ini yang paling sering dibuat pemula. Batangnya tetap muncul dan terlihat meyakinkan, hanya saja angkanya miliaran.

## Dua visual lagi dan satu slicer

- **Card**: tarik `pesanan_id`, ubah jadi Count. Satu angka besar untuk total pesanan.
- **Line chart**: X-axis `pesanan[waktu]`, Y-axis Count of `pesanan_id`. Power BI otomatis membuat tingkatan tahun, kuartal, bulan. Klik ikon panah bercabang di atas grafik untuk turun ke bulan.
- **Slicer**: tarik `pesanan[kanal]`. Klik salah satu kanal, dan ketiga visual lain ikut berubah.

Itulah kekuatan utamanya: semua visual di satu halaman saling menyaring. Klik batang Dibatalkan, dan grafik garisnya hanya menyorot pesanan yang batal.

## Menyimpan

**File > Save**, hasilnya satu file `.pbix`. File ini memuat salinan datanya, jadi memindahkannya ke laptop lain tidak membuat laporannya kosong. Yang perlu diingat: file dari versi baru tidak bisa dibuka di versi yang lebih lama. Kalau bekerja berdua, samakan versinya.

## Kesalahan yang paling sering

- Menyimpan CSV di folder Downloads, lalu folder itu dibersihkan. Laporan tetap terbuka, tapi Refresh gagal karena alamat filenya hilang.
- Membuat sepuluh visual sebelum mencocokkan satu angka pun.
- Menganggap Sum selalu benar. Tanyakan dulu: kolom ini masuk akal kalau dijumlahkan?

## Latihan

:::soal 1.1 angka
Muat keempat tabel, lalu jawab dari visual yang kamu buat.

? Banyaknya pesanan lewat kanal Aplikasi | angka:0 | int((PS.kanal=='Aplikasi').sum()) | pesanan
? Banyaknya pesanan berstatus Dikembalikan | angka:0 | int((PS.status=='Dikembalikan').sum()) | pesanan
? Banyaknya produk di tabel produk | angka:0 | 48 | produk
---
Aplikasi {{0}}, Dikembalikan {{1}}. Produknya {{2}}, terlihat di bagian bawah tampilan Table.
:::

:::soal 1.2 angka
Buat Card berisi rata-rata `ongkir` (ganti Sum jadi Average), lalu pakai slicer untuk melihat COD saja.

? Rata-rata ongkir semua pesanan | angka:0~2 | PS.ongkir.mean() | rupiah
? Rata-rata ongkir pesanan COD | angka:0~2 | PS[PS.metode_bayar=='COD'].ongkir.mean() | rupiah
---
Semua pesanan Rp{{0}}, COD Rp{{1}}. Hampir sama, karena ongkir ditentukan oleh kota, bukan cara bayar.
:::

:::soal 1.3 teks
Tambahkan slicer `status` di halaman yang sama. Pilih Selesai. Apakah Card total pesanan ikut berubah? Jelaskan kenapa.
---
Ikut berubah jadi lebih kecil, karena slicer menyaring tabel `pesanan`, dan Card menghitung dari tabel yang sama. Semua visual di halaman itu menerima saringannya, kecuali kamu mematikannya lewat Edit interactions.
:::
