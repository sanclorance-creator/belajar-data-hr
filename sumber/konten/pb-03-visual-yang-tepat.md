<!--
judul: Visual yang tepat
ringkas: Memilih visual dari pertanyaannya, menulis judul berisi temuan, dan memakai warna untuk arti.
-->
# Visual yang tepat

**Tujuan modul:** memilih visual dari pertanyaannya, bukan dari yang paling menarik, lalu merapikannya sampai orang mengerti tanpa kamu jelaskan.

**Siapkan:** laporan dari modul [Laporan pertama](pb-01-laporan-pertama.html), dengan `toko-powerbi`. Tambahkan juga `kota.csv` dan `iklan_harian.csv`.

## Mulai dari pertanyaannya

| Pertanyaan | Visual | Hindari |
|---|---|---|
| Naik atau turun dari waktu ke waktu? | Line chart | kolom untuk lebih dari 12 titik |
| Mana yang terbesar? | Clustered bar chart, diurutkan | pie lebih dari tiga potong |
| Berapa sekarang? | Card, dengan pembanding | gauge |
| Seberapa rincinya? | Matrix atau Table | tabel 30 kolom |
| Apakah dua angka bergerak bersama? | Scatter chart | dua sumbu di satu grafik garis |
| Dari mana selisihnya? | Waterfall chart | dua pie berdampingan |

Kalau ragu, pilih batang mendatar. Nama kategorinya terbaca tanpa dimiringkan, dan mata mudah membandingkan panjangnya.

## Batang yang selesai

Buat **Clustered bar chart** dari `iklan_harian`: Y-axis `kampanye`, X-axis Sum of `biaya`. Lalu lakukan lima hal ini.

1. **Urutkan.** Klik tiga titik di pojok visual, **Sort axis**, pilih Sum of biaya, Sort descending.
2. **Hapus yang tidak perlu.** Di **Format your visual**, matikan judul sumbu dan garis bantu. Kalau label angkanya dinyalakan, sumbunya boleh dimatikan sekalian.
3. **Nyalakan Data labels.** Atur satuannya ke Millions dan satu desimal, supaya tertulis 105,6M, bukan 105.617.000.
4. **Tulis judulnya.** Ganti "Sum of biaya by kampanye" jadi temuan.
5. **Beri warna hanya pada yang dibahas.** Semua batang abu-abu, satu yang berwarna.

[[batang Seperlima anggaran iklan habis di Pencarian produk (juta rupiah, 2026) | (IKS.biaya/1e6).sort_values(ascending=False) | 1 | Pencarian produk | Judulnya sudah menjawab. Pembaca tidak perlu mencari sendiri batang mana yang penting.]]

Judul "Biaya per Kampanye" memaksa orang membaca delapan batang untuk mencari maksudmu. Judul yang berisi temuan membuat batangnya jadi bukti.

## Warna yang berarti

Pilih satu warna utama, satu abu-abu, dan satu warna peringatan. Selesai. Untuk mewarnai batang tertentu: **Format your visual > Bars > Color**, pilih kategorinya di daftar, lalu ganti warnanya.

Supaya otomatis, klik tombol **fx** di samping pilihan warna. Muncul jendela **Conditional formatting**. Format style **Rules**, misalnya: kalau nilainya di bawah 5 warna abu-abu, 5 ke atas warna peringatan. Bulan depan warnanya berubah sendiri mengikuti data.

Sekitar satu dari dua belas laki-laki sulit membedakan merah dan hijau. Jangan mengandalkan dua warna itu saja, tambahkan tulisan atau ikon.

## Matrix dengan warna latar

**Matrix** adalah PivotTable-nya Power BI. Isi Rows `kampanye`, Columns bulan, Values Sum of `biaya`. Lalu **Cell elements > Background color**, nyalakan. Tabel yang tadinya sekumpulan angka sekarang menunjukkan bulan mana yang boros.

Matrix juga tempat terbaik untuk mencocokkan angka. Sebelum percaya pada sebuah grafik, ubah dulu jadi matrix dan bandingkan dengan sumbernya.

## Sumbu yang jujur

Grafik batang selalu mulai dari nol. Power BI melakukannya otomatis, dan jangan diubah. Grafik garis boleh tidak dari nol kalau yang ingin ditunjukkan perubahannya, asal sumbunya tertulis jelas.

Bandingkan sendiri: konversi versi A {{=konv('A')|1}} persen dan versi B {{=konv('B')|1}} persen. Kalau sumbunya mulai dari 6, batang B terlihat hampir dua kali lipat. Mulai dari nol, keduanya hampir sama tinggi, dan itu yang benar.

## Slicer secukupnya

Slicer memakan tempat. Paling banyak tiga, di satu baris atau satu kolom. Untuk tanggal, pakai gaya **Between** kalau orang butuh rentang bebas, atau **Dropdown** berisi tahun dan bulan kalau tidak.

Saringan yang tidak perlu dilihat pembaca, misalnya "hanya pesanan Selesai", taruh di panel **Filters** tingkat halaman, bukan jadi slicer.

## Kesalahan yang paling sering

- Memakai pie untuk delapan kampanye.
- Memberi warna berbeda untuk tiap batang padahal semuanya kategori yang sama.
- Membiarkan judul bawaan "Sum of ... by ...". Itu nama rumusnya, bukan ceritanya.
- Mengunduh visual tambahan sebelum menguasai visual bawaan.

## Latihan

:::soal 3.1 angka
Dari `iklan_harian`, tahun 2026.

? Kampanye dengan biaya terbesar | teks | IKS.biaya.idxmax() | 
? Biayanya | angka:1 | IKS.biaya.max()/1e6 | juta rupiah
? Jumlah klik kampanye Katalog dinamis di bulan Mei 2026 | angka:0 | int(IK26[(IK26.kampanye=='Katalog dinamis')&(IK26.t.dt.month==5)].klik.sum()) | klik
---
{{0}} dengan Rp{{1}} juta. Klik Katalog dinamis bulan Mei {{2}}, jauh di atas bulan lain. Itu bahan salah satu [proyek](proyek-kampanye-mana-yang-dihentikan.html).
:::

:::soal 3.2 angka
Pilih visual yang paling cocok.

? Margin tiap kategori, enam kategori | pilih | Clustered bar chart | Pie chart;Gauge;Scatter chart
? Penjualan harian selama dua tahun | pilih | Line chart | Clustered column chart;Matrix;Treemap
? Kenapa laba September lebih kecil daripada Juli | pilih | Waterfall chart | Line chart;Card;Pie chart
? Apakah kampanye yang mahal menghasilkan lebih banyak pesanan | pilih | Scatter chart | Waterfall chart;Donut chart;Card
---
Batang untuk membandingkan, garis untuk waktu, waterfall untuk mengurai selisih, dan scatter untuk hubungan dua angka.
:::

:::soal 3.3 teks
Ambil satu grafik dari laporanmu di modul pertama. Tulis judul lama dan judul barunya, lalu sebutkan apa saja yang kamu hapus dari grafik itu.
---
Tidak ada satu jawaban. Periksa dengan tiga pertanyaan: apakah judul barunya kalimat yang bisa disetujui atau dibantah? Apakah yang kamu hapus tidak membuat orang kehilangan informasi? Apakah hanya satu hal yang berwarna?
:::
