<!--
judul: Margin dan titik impas
ringkas: Berapa yang harus terjual supaya tidak rugi, dan apa yang terjadi saat memberi diskon.
-->
# Margin dan titik impas

**Tujuan modul:** menghitung batas aman sebuah usaha, dan menilai diskon sebelum diberikan.

"Kasih diskon 10% saja, nanti juga balik dari volumenya." Kalimat ini diucapkan ribuan kali sehari. Modul ini mengajarkan menghitung berapa volume yang dimaksud. Jawabannya biasanya membuat orang terdiam.

## Biaya yang ikut dan biaya yang diam

Bagi biaya menurut satu pertanyaan: kalau besok penjualan naik dua kali lipat, apakah biaya ini ikut naik?

| | Contoh di toko ini | Sifatnya |
|---|---|---|
| **Variabel** | modal barang, ongkir ditanggung, biaya pembayaran | ikut naik turun dengan penjualan |
| **Tetap** | gaji, sewa, perangkat lunak, penyusutan | sama saja, ramai atau sepi |

Iklan ada di tengah. Bisa dinaikkan dan diturunkan sesuka hati, tapi tidak otomatis ikut penjualan. Di sini kumasukkan ke biaya tetap karena anggarannya sudah diputuskan di awal bulan.

## Margin kontribusi

Dari tiap Rp100 penjualan, berapa yang tersisa untuk membayar biaya tetap?

> **Margin kontribusi = (penjualan − biaya variabel) ÷ penjualan**

Oktober 2026: penjualan Rp762,2 juta, biaya variabelnya Rp{{=IMP('2026-10')['variabel']|1}} juta. Margin kontribusinya **{{=IMP('2026-10')['kontribusi']|1}}%**. Tiap barang yang terjual seharga Rp100.000 menyumbang sekitar Rp29.000 untuk gaji dan sewa.

## Titik impas

> **Titik impas = biaya tetap ÷ margin kontribusi**

Biaya tetap Oktober Rp{{=IMP('2026-10')['tetap']|1}} juta. Dibagi {{=IMP('2026-10')['kontribusi']|1}}%, hasilnya **Rp{{=IMP('2026-10')['impas']|0}} juta**. Itu penjualan yang dibutuhkan hanya untuk tidak rugi.

Lihat bagaimana batas itu bergerak:

[[garis Penjualan yang dibutuhkan supaya impas naik lebih cepat daripada penjualannya (juta rupiah) | pd.DataFrame({'Penjualan':[rp('Penjualan',m)/1e6 for m in BLN12],'Titik impas':[IMP(m)['impas'] for m in BLN12]}, index=[NM26(m) for m in BLN12]) | 0 | Desember 2025 sampai November 2026. Di bulan September garisnya bersilang: penjualan di bawah titik impas, jadi rugi.]]

Desember lalu toko ini sudah aman setelah menjual Rp{{=IMP('2025-12')['impas']|0}} juta. Sekarang butuh lebih dari Rp{{=int(IMP('2026-10')['impas']/10)*10|0}} juta. **Jarak aman** (*margin of safety*) adalah selisih penjualan dengan titik impas, dalam persen penjualan:

- Desember 2025: {{=IMP('2025-12')['aman']|0}}%. Penjualan boleh turun hampir sepertiga sebelum rugi.
- Oktober 2026: {{=IMP('2026-10')['aman']|0}}%. Satu minggu yang sepi sudah cukup.

Angka terakhir ini lebih penting daripada labanya sendiri. Laba Rp6 juta terdengar masih untung. Jarak aman 4% memberi tahu betapa tipisnya.

## Impas dalam satuan barang

Untuk usaha yang menjual satu jenis barang, hitung per satuan. Sebuah kedai menjual es kopi Rp18.000, bahannya Rp7.000, dan biaya tetapnya Rp16,5 juta sebulan:

`16.500.000 ÷ (18.000 − 7.000) = 1.500 gelas sebulan, atau 50 gelas sehari`

"Lima puluh gelas sehari" jauh lebih mudah dibayangkan daripada "Rp27 juta sebulan". Kalau di depan lokasinya hanya lewat 300 orang sehari, satu dari enam harus membeli. Sekarang rencananya bisa dinilai.

## Harga diskon yang sebenarnya

Sebuah barang dijual Rp100.000 dengan modal Rp65.000. Marginnya 35%. Diberi diskon 10%, harganya jadi Rp90.000 dan labanya tinggal Rp25.000 dari Rp35.000. Supaya labanya sama, yang terjual harus 35 ÷ 25 = 1,4 kali lipat. **Naik 40%**, hanya untuk kembali ke tempat semula.

[[batang Tambahan volume yang dibutuhkan supaya labanya tetap, margin awal 35% (%) | {f'Diskon {d}%':100*(35/(35-d)-1) for d in (5,10,15,20,25)} | 0 | Diskon 10% | Rumusnya: margin lama ÷ (margin lama − diskon) − 1.]]

Diskon 25% membutuhkan volume 3,5 kali lipat. Kalau marginnya 35% dan diskonnya 35%, tidak ada volume yang cukup.

Kapan diskon masuk akal? Saat barangnya akan kedaluwarsa. Saat pembelinya benar-benar baru dan nilainya setelah itu besar. Atau saat diskonnya bersyarat, misalnya "minimal belanja Rp300.000", sehingga nilai pesanannya ikut naik.

## Markup bukan margin

Barang modal Rp65.000 dijual Rp100.000:

- **Margin** = 35 ÷ 100 = 35%, dihitung dari harga jual.
- **Markup** = 35 ÷ 65 = 54%, dihitung dari modal.

Kalau pemilik berkata "ambil untung 50%", tanyakan yang mana. Markup 50% hanya menghasilkan margin 33%. Margin 50% berarti harga jualnya dua kali modal.

## Kesalahan yang paling sering

- Menganggap biaya tetap benar-benar tetap selamanya. Kalau penjualan naik tiga kali lipat, gudangnya harus bertambah.
- Lupa bahwa titik impas berubah tiap ada karyawan baru atau sewa baru.
- Menghitung titik impas dengan margin kotor. Ongkir dan biaya pembayaran ikut mengurangi.
- Menilai diskon dari penjualan yang naik, bukan dari laba kotornya.

## Latihan

:::soal 2.1 angka
Pakai sheet **Laba_Rugi**, **Juni 2026**. Biaya variabel: Modal barang, Ongkir ditanggung, Biaya pembayaran dan marketplace. Biaya tetap: semua biaya operasional lainnya.

? Margin kontribusi | angka:1 | IMP('2026-06')['kontribusi'] | %
? Titik impas | angka:1~0.5 | IMP('2026-06')['impas'] | juta rupiah
? Jarak aman | angka:1 | IMP('2026-06')['aman'] | %
---
Margin kontribusi {{0}}%, titik impas Rp{{1}} juta, jarak aman {{2}}%. Sebulan kemudian gaji naik dan gratis ongkir dimulai, dan jarak amannya langsung tinggal {{=IMP('2026-07')['aman']|0}}%.
:::

:::soal 2.2 angka
Usaha katering menjual paket Rp35.000. Bahan dan kemasannya Rp21.000, ongkir ditanggung Rp3.000. Biaya tetap Rp19,8 juta sebulan.

? Kontribusi per paket | angka:0 | 35000-21000-3000 | rupiah
? Titik impas | angka:0 | 19800000/11000 | paket per bulan
? Kalau ingin laba Rp8,8 juta sebulan, harus terjual | angka:0 | (19800000+8800000)/11000 | paket per bulan
---
Tiap paket menyumbang Rp{{0}}. Impasnya {{1}} paket. Untuk laba Rp8,8 juta, tambahkan targetnya ke biaya tetap lalu bagi lagi: {{2}} paket.
:::

:::soal 2.3 angka
Margin sebuah barang 28%. Tim penjualan mengusulkan diskon 8%.

? Tambahan volume supaya laba kotornya tetap | angka:0 | 100*(28/(28-8)-1) | %
? Kalau volume hanya naik 25%, laba kotornya berubah | angka:1 | 100*(1.25*20/28-1) | %
? Diskon terbesar yang masih tertutup oleh kenaikan volume 25% | angka:1 | 28-28/1.25 | %
---
Butuh {{0}}%. Dengan kenaikan 25%, laba kotornya berubah {{1}}%. Diskon yang masih sepadan paling besar {{2}}%.
:::

:::soal 2.4 teks
Pemilik toko ini ingin menurunkan titik impas. Sebutkan tiga cara, dan mana yang paling cepat terasa.
---
1. **Menurunkan biaya tetap:** menahan perekrutan, atau menyewakan sebagian gudang. Dampaknya besar, tapi biasanya butuh berbulan-bulan.
2. **Menaikkan margin kontribusi:** gratis ongkir hanya untuk belanja di atas Rp250.000. Bisa dimulai besok, dan tiap 1 poin margin kontribusi menurunkan titik impas sekitar Rp24 juta.
3. **Mengubah campuran:** mendorong barang bermargin tebal. Pelan, tapi tidak menyakitkan siapa pun.

Yang paling cepat terasa nomor dua. Ukur jumlah pesanannya sebelum dan sesudah, supaya ketahuan berapa pembeli yang pergi.
:::
