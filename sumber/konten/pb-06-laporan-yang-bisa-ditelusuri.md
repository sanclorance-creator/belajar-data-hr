<!--
judul: Laporan yang bisa ditelusuri
ringkas: Mengatur slicer, interaksi, drillthrough, tooltip, dan bookmark supaya pembaca menemukan jawabannya sendiri.
-->
# Laporan yang bisa ditelusuri

**Tujuan modul:** membuat laporan yang bisa menjawab pertanyaan kedua dan ketiga, tanpa kamu harus hadir di rapatnya.

**Siapkan:** model dan measure dari modul [Measure pertama](pb-05-measure-pertama.html).

## Tiga lapis pertanyaan

Orang tidak berhenti di "penjualan turun". Pertanyaan berikutnya selalu "di mana?" lalu "pesanan yang mana?". Laporan yang baik menyiapkan ketiganya:

1. **Ringkasan**: satu halaman berisi angka utama.
2. **Rincian**: satu halaman per topik, misalnya per produk.
3. **Bukti**: daftar pesanan yang membentuk angka itu.

## Slicer yang patuh

Buat slicer dari `Kalender[Tahun]` dan `kota[wilayah]`. Beberapa pengaturan yang sering dibutuhkan, di **Format your visual > Slicer settings**:

- **Single select** untuk tahun, supaya orang tidak tanpa sadar menjumlahkan dua tahun.
- Gaya **Dropdown** kalau pilihannya lebih dari enam.
- Judul yang jelas: "Tahun", bukan "Kalender Tahun".

Supaya pilihan di halaman pertama ikut berlaku di halaman lain, buka **View > Sync slicers**. Centang halaman mana yang ikut tersaring (ikon panah) dan mana yang ikut menampilkan slicernya (ikon mata).

## Mengatur interaksi

Secara bawaan, mengklik sebuah batang menyorot visual lain. Itu tidak selalu masuk akal. Card berisi total perusahaan, misalnya, sebaiknya tetap.

Pilih visual yang diklik, lalu **Format > Edit interactions**. Di pojok visual lain muncul tiga ikon: **Filter**, **Highlight**, dan **None**. Pilih None untuk visual yang harus diam.

## Turun ke rincian

**Hierarki.** Taruh `produk[kategori]` dan `produk[nama]` bersama di Y-axis. Ikon panah di atas visual sekarang bisa dipakai turun satu tingkat. Klik kanan sebuah batang > **Drill down** juga bisa.

**Drillthrough** lebih kuat: klik kanan sebuah produk, lalu melompat ke halaman khusus produk itu.

1. Buat halaman baru, beri nama `Rincian Produk`.
2. Di panel **Visualizations**, bagian **Drillthrough**, tarik `produk[nama]` ke kotak **Add drillthrough fields here**.
3. Power BI menambahkan tombol **Back** sendiri. Taruh di pojok kiri atas.
4. Isi halamannya: Card penjualan, margin, grafik penjualan per bulan, dan tabel pesanan terakhir.

Coba dari halaman ringkasan: klik kanan batang "Blender 1,2 liter" > **Drill through > Rincian Produk**. Seluruh halaman tersaring ke blender.

Satu halaman ini menggantikan 48 halaman, satu untuk tiap produk.

## Tooltip yang membantu

Saat kursor diarahkan ke sebuah titik, muncul kotak kecil. Isinya bisa kamu rancang sendiri:

1. Buat halaman baru, buka **Format page > Page information**, lalu ubah **Page type** jadi Tooltip. Di sebagian versi, pengaturannya berupa tombol **Allow use as tooltip**.
2. Isi halaman kecil itu, misalnya grafik penjualan 6 bulan terakhir.
3. Di visual utama, **Format your visual > General > Tooltips**, pilih **Report page** dan halaman tadi.

Taruh rincian yang hanya dibutuhkan sesekali di sini, supaya halaman utamanya tetap lega.

## Bookmark untuk dua keadaan

Bookmark menyimpan keadaan halaman: saringan, urutan, dan visual mana yang terlihat. Pemakaian yang paling berguna adalah tombol ganti tampilan, misalnya "Rupiah" dan "Persen".

1. Buat dua visual yang bertumpuk. Buka **View > Selection** dan **View > Bookmarks**.
2. Sembunyikan visual kedua lewat ikon mata di panel Selection, lalu **Add** bookmark, beri nama `Rupiah`.
3. Balik keadaannya, lalu simpan bookmark `Persen`.
4. Klik tiga titik di tiap bookmark, dan hilangkan centang **Data** supaya saringan pembaca tidak ikut kembali ke semula.
5. **Insert > Buttons > Navigator > Bookmark navigator**.

Dua atau tiga bookmark sudah cukup. Laporan dengan dua puluh bookmark sulit dirawat, dan kamu sendiri akan lupa mana yang masih dipakai.

## Kesalahan yang paling sering

- Tidak memberi tahu pembaca bahwa mereka bisa klik kanan. Tulis satu baris kecil: "Klik kanan sebuah produk untuk melihat rinciannya".
- Delapan slicer di satu halaman. Pembaca tidak tahu mana yang sedang aktif.
- Menyembunyikan saringan di tingkat laporan tanpa keterangan, lalu orang heran kenapa angkanya berbeda dari sistem.

## Latihan

:::soal 6.1 angka
Buat halaman `Rincian Produk` dengan drillthrough. Masuk ke **Blender 1,2 liter** untuk tahun 2026.

? Penjualan blender | angka:1 | jual('2026-01-01','2026-11-30',OK_[OK_.produk=='Blender 1,2 liter'])/1e6 | juta rupiah
? Margin blender | angka:1 | 100*laba('2026-01-01','2026-11-30',OK_[OK_.produk=='Blender 1,2 liter'])/jual('2026-01-01','2026-11-30',OK_[OK_.produk=='Blender 1,2 liter']) | %
? Banyaknya bulan di 2026 (Januari sampai November) yang penjualannya kosong | angka:0 | 2 | bulan
---
Penjualan Rp{{0}} juta dengan margin {{1}} persen. September dan Oktober kosong sama sekali. Grafik per bulan di halaman rincian langsung menunjukkannya, sesuatu yang tidak terlihat di halaman ringkasan.
:::

:::soal 6.2 angka
Pakai slicer wilayah dan tahun 2026.

? Pembatalan di Sulawesi | angka:1 | 100*(rentang(PS[PS.wilayah=='Sulawesi'],'2026-01-01','2026-11-30').status=='Dibatalkan').mean() | %
? Pembatalan di Jawa | angka:1 | 100*(rentang(PS[PS.wilayah=='Jawa'],'2026-01-01','2026-11-30').status=='Dibatalkan').mean() | %
---
Sulawesi {{0}} persen, Jawa {{1}} persen. Buat grafik garis pembatalan per bulan untuk wilayah di luar Jawa, dan kamu akan melihat kapan mulainya.
:::

:::soal 6.3 teks
Kamu punya Card "Penjualan seluruh perusahaan" dan bar chart per wilayah di satu halaman. Saat orang mengklik Jawa, Card-nya ikut berubah dan mereka bingung. Sebutkan dua cara mengatasinya, dan mana yang kamu pilih.
---
Cara pertama: Edit interactions, pilih bar chart, lalu None untuk Card itu. Cara kedua: biarkan berubah, tapi beri judul yang ikut berubah mengikuti pilihannya. Kalau tujuan Card-nya sebagai pembanding tetap, cara pertama lebih jelas. Tulis juga di judulnya: "Seluruh perusahaan".
:::
