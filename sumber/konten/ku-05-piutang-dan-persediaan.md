<!--
judul: Piutang dan persediaan
ringkas: Menemukan uang yang tertahan di klien dan di gudang, lalu mengurutkan siapa yang ditagih lebih dulu.
-->
# Piutang dan persediaan

**Tujuan modul:** mengukur berapa hari uang tertahan, dan membuat daftar tagih yang bisa dikerjakan pagi ini.

Akhir November, toko ini punya Rp{{=nr('Kas','2026-11')/1e6|0}} juta di bank, dan Rp{{=(nr('Piutang grosir','2026-11')+nr('Persediaan','2026-11'))/1e6|0}} juta yang berbentuk tagihan dan barang di gudang. Uangnya ada. Hanya saja sedang berada di tempat yang salah.

## Umur piutang

Total piutang tidak banyak gunanya. Tagihan yang baru dikirim kemarin dan tagihan yang sudah empat bulan sama-sama masuk ke angka itu. Kelompokkan menurut **berapa hari lewat jatuh tempo**:

[[tabel UMUR | 0,1,0]]

Lebih dari separuh memang belum jatuh tempo. Itu wajar. Yang perlu dikerjakan adalah sisanya, Rp{{=UMUR.iloc[1:,1].sum()|0}} juta.

Di Excel, sheet **Faktur**. Untuk yang kolom Dibayar-nya kosong, hari telatnya `=DATE(2026,11,30)-G2`. Lalu kelompoknya:

```
=IF(I2<=0,"Belum jatuh tempo",
 IF(I2<=30,"1 sampai 30",
 IF(I2<=60,"31 sampai 60",
 IF(I2<=90,"61 sampai 90","Lebih dari 90"))))
```

Makin tua sebuah tagihan, makin kecil kemungkinannya dibayar. Karena itu banyak perusahaan menyisihkan cadangan kerugian, misalnya 1% untuk yang belum jatuh tempo dan 50% untuk yang lewat 90 hari.

## Siapa yang ditagih lebih dulu

Jangan menelepon menurut abjad. Urutkan menurut **nilai × hari telat**. Angka ini kira-kira menunjukkan siapa yang paling banyak "meminjam" uangmu tanpa bunga.

[[tabel TAGIH | 1,0]]

**PT Nusa Ritel** ada di urutan pertama dengan jarak yang jauh. Lihat riwayatnya di sheet Faktur: beberapa tagihannya sudah lewat berbulan-bulan, tapi pesanan baru tetap dikirim. Pembicaraan dengan mereka bukan lagi soal mengingatkan. Pesanan berikutnya sebaiknya menunggu sampai yang lama dibayar.

## DSO, DIO, DPO

Tiga ukuran yang menjawab "berapa hari uangnya tertahan":

| Singkatan | Pertanyaannya | Rumus (tiga bulan terakhir) |
|---|---|---|
| **DSO** | Berapa hari sampai klien membayar? | piutang ÷ penjualan grosir × jumlah hari |
| **DIO** | Berapa hari barang diam di gudang? | persediaan ÷ modal barang × jumlah hari |
| **DPO** | Berapa hari kita baru membayar pemasok? | utang usaha ÷ modal barang × jumlah hari |

Gabungannya disebut **siklus kas**:

> **Siklus kas = DSO + DIO − DPO**

[[tabel SIKLUS | 0]]

Bacalah baris terakhir. (Dihitung sebelum dibulatkan, jadi kadang berbeda satu hari.) Setahun lalu, tiap rupiah yang dibelanjakan untuk barang kembali jadi uang dalam {{=SIKLUS.iloc[3,0]|0}} hari. Sekarang {{=SIKLUS.iloc[3,-1]|0}} hari. Untuk toko dengan modal barang sekitar Rp17 juta per hari, tambahan lebih dari 40 hari itu berarti ratusan juta rupiah yang harus disediakan dari kantong sendiri.

Tempo yang diberikan ke klien 30 hari, tapi DSO-nya {{=SIKLUS.iloc[0,-1]|0}}. Selisihnya menunjukkan seberapa longgar penagihannya.

## Gudang yang terlalu penuh

DIO naik dari {{=SIKLUS.iloc[1,0]|0}} ke {{=SIKLUS.iloc[1,-1]|0}} hari, padahal tiga barang terlarisnya sempat kosong dua bulan. Jadi gudangnya penuh, tapi bukan oleh barang yang dicari orang. Ini keadaan yang sangat umum, dan biasanya datang dari kebiasaan memesan semua barang dalam jumlah yang sama.

Obatnya aturan sederhana per barang:

> **Pesan lagi saat stok tinggal = penjualan per hari × lama pengiriman + cadangan**

Contoh: blender terjual 4 buah per hari, pengiriman dari pemasok 14 hari, cadangan seminggu. Pesan lagi saat stoknya tinggal 4 × 14 + 28 = 84 buah. Untuk barang yang terjual 5 buah sebulan, hitungan yang sama menghasilkan angka yang sangat kecil, dan itu memang benar.

## Berapa yang bisa dicairkan

Kalau DSO turun ke 40 hari:

`penjualan grosir per hari Rp{{=LR.loc['Penjualan grosir','2026-09':'2026-11'].sum()/91/1e6|2}} juta × ({{=SIKLUS.iloc[0,-1]|1}} − 40) hari = Rp{{=LR.loc['Penjualan grosir','2026-09':'2026-11'].sum()/91/1e6*(SIKLUS.iloc[0,-1]-40)|0}} juta`

Kalau DIO kembali ke 45 hari:

`modal barang per hari Rp{{=LR.loc['Modal barang','2026-09':'2026-11'].sum()/91/1e6|1}} juta × ({{=SIKLUS.iloc[1,-1]|1}} − 45) hari = Rp{{=LR.loc['Modal barang','2026-09':'2026-11'].sum()/91/1e6*(SIKLUS.iloc[1,-1]-45)|0}} juta`

Bersama-sama lebih dari Rp400 juta. Itu lebih besar daripada pinjaman banknya, dan tidak berbunga.

## Kesalahan yang paling sering

- Menghitung umur dari tanggal faktur, bukan dari jatuh tempo. Klien yang temponya 45 hari jadi terlihat telat padahal belum.
- Merayakan DPO yang tinggi. Menunda pembayaran memang menahan kas, sampai pemasok berhenti mengirim.
- Membandingkan DSO dengan memasukkan penjualan tunai. Penjualan online dibayar saat itu juga, jadi hanya grosir yang dihitung.
- Memberi diskon besar untuk menghabiskan stok, tanpa berhenti memesan barang yang sama.

## Latihan

:::soal 5.1 angka
Pakai sheet **Faktur**, posisi **30 November 2026**.

? Banyak faktur yang belum dibayar | angka:0 | UMUR.iloc[:,0].sum() | faktur
? Nilai yang lewat lebih dari 90 hari | angka:2 | UMUR.iloc[4,1] | juta rupiah
? Klien pemilik tagihan yang paling lama lewat | teks | TUNG.sort_values('telat').Klien.iloc[-1]
? Berapa hari lewatnya | angka:0 | TUNG.telat.max() | hari
---
{{0}} faktur belum dibayar, Rp{{1}} juta di antaranya sudah lewat 90 hari. Yang paling lama {{2}}, {{3}} hari.
:::

:::soal 5.2 angka
Usaha lain: piutang Rp240 juta, persediaan Rp180 juta, utang usaha Rp90 juta. Dalam 90 hari terakhir penjualan kreditnya Rp540 juta dan modal barangnya Rp360 juta.

? DSO | angka:0 | 240/540*90 | hari
? DIO | angka:0 | 180/360*90 | hari
? DPO | angka:1 | 90/360*90 | hari
? Siklus kas | angka:1 | 240/540*90+180/360*90-90/360*90 | hari
---
{{0}} + {{1}} − {{2}} = {{3}} hari. Selama itu uangnya harus disediakan sendiri.
:::

:::soal 5.3 angka
Sebuah barang terjual rata-rata 12 buah per hari. Pengiriman pemasok 10 hari, cadangan 5 hari. Sekarang stoknya 260 buah.

? Titik pesan lagi | angka:0 | 12*15 | buah
? Berapa hari lagi harus memesan | angka:1 | (260-180)/12 | hari
? Kalau pengirimannya molor jadi 18 hari, kekurangan stoknya | angka:0 | 12*18-180 | buah
---
Pesan saat tinggal {{0}} buah, sekitar {{1}} hari lagi. Kalau pengiriman molor sampai 18 hari, kurang {{2}} buah. Cadangan lima hari hanya menolong untuk keterlambatan yang wajar.
:::

:::soal 5.4 teks
Tim penjualan menolak menahan kiriman ke PT Nusa Ritel karena "mereka klien besar". Bagaimana kamu menanggapinya dengan angka?
---
Tunjukkan dua angka berdampingan: laba kotor dari klien itu sepanjang tahun, dan tagihan mereka yang belum dibayar. Margin grosir sekitar 22%, jadi dari penjualan Rp137 juta labanya sekitar Rp30 juta. Tagihan yang lewat jatuh tempo Rp47 juta. Kalau tagihan itu tidak pernah dibayar, seluruh laba dari mereka tahun ini hilang dan masih rugi. Usulkan jalan tengah: kiriman berikutnya setelah separuh tunggakan dibayar, lalu tempo baru hanya 14 hari.
:::
