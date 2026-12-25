<!--
judul: Waktu dan keanehan
ringkas: Memisahkan arah, pola, dan kejadian dalam data harian, lalu menelusuri hari yang tidak wajar.
-->
# Waktu dan keanehan

**Tujuan modul:** membaca data harian, menemukan hari yang aneh, dan menelusuri sebabnya sampai ketemu.

Grafik harian selalu bergerigi. Kalau tiap gerigi dijelaskan, kamu akan mengarang cerita sepanjang hari. Kalau tidak ada yang diperhatikan, kejadian penting terlewat. Modul ini mengajarkan cara menarik batasnya.

## Tiga lapis dalam satu garis

Data dari waktu ke waktu hampir selalu berisi tiga hal yang bertumpuk:

- **Arah:** naik, turun, atau datar selama berbulan-bulan.
- **Pola berulang:** hari Minggu lebih ramai, akhir bulan lebih ramai.
- **Kejadian:** promo, liburan, gangguan sistem.

Sisanya kebetulan. Lihat pola mingguan toko ini, dibanding hari rata-rata:

[[batang Pesanan per hari dibanding rata-rata (100 = hari biasa) | HARIAN7 | 0 | Minggu | Januari 2025 sampai November 2026.]]

Karena itu, "Senin turun 16% dari kemarin" bukan berita. Senin selalu turun dari Minggu. Bandingkan Senin dengan **Senin lalu**.

## Pilih besar potongannya

- **Harian** untuk mencari kejadian.
- **Mingguan** untuk melihat arah tanpa terganggu pola hari.
- **Bulanan** untuk laporan, dengan catatan jumlah hari dan hari raya.

Kalau grafikmu penuh gerigi dan tidak ada ceritanya, biasanya potongannya terlalu kecil.

## Garis yang biasa

Untuk tahu sebuah hari aneh atau tidak, kamu butuh "biasanya berapa". Rata-rata seluruh periode tidak bisa dipakai, karena tokonya tumbuh. Pakai **median bergerak**: median dari dua minggu sebelum sampai dua minggu sesudah hari itu.

Kenapa median, bukan rata-rata? Karena hari yang aneh ikut menarik rata-ratanya. Median tidak terpengaruh satu atau dua hari yang melonjak.

Di Excel, dengan pesanan per hari di kolom B dan baris 16 adalah hari ke-15:

```
C16  Biasanya        =MEDIAN(B2:B30)
D16  Selisih         =B16-C16
E16  Selisih biasa   =MEDIAN dari 29 nilai ABS(D) di sekitarnya
F16  Skor            =D16/(1.4826*E16)
```

Angka 1,4826 membuat hasilnya setara dengan simpangan baku. **Skor di atas 4 atau di bawah −4** pantas diperiksa.

## Daftar hari yang aneh

Dari 699 hari, hanya ini yang lolos:

[[tabel ANEH | 0,0,1]]

Sekarang jelaskan satu per satu, dari yang paling mudah:

- **9.9, 10.10, 11.11, 12.12.** Promo tanggal kembar. Sudah direncanakan, jadi dicatat lalu dilewati.
- **17 Agustus 2025.** Promo kemerdekaan.
- **24 Maret 2026, sangat sepi.** Minggu Lebaran.
- **31 Agustus 2025 dan 30 November 2026.** Tidak ada promo di kalender. **Ini yang harus ditelusuri.**

Sebagian besar keanehan punya penjelasan yang membosankan. Tugasmu menyingkirkan yang membosankan supaya yang benar-benar aneh tersisa.

## Menelusuri 30 November

Hari itu ada 162 pesanan. Hari biasa di bulan November berisi sekitar 82. Pecah satu per satu, dan cari kolom yang **komposisinya berubah**:

[[tabel TELUSUR | 0,0]]

Aplikasi, COD, dan luar Jawa naik sebanding, semuanya sekitar dua kali. Yang tidak sebanding hanya satu: **pembelian pertama**, 103 orang, biasanya 26. Pembeli lama justru sama seperti biasa.

Lanjut satu langkah. Kalau pembeli baru melonjak, seharusnya pendaftaran juga melonjak. Ternyata yang mendaftar hari itu hanya 24 orang. Jadi ini orang-orang yang **sudah lama mendaftar tapi belum pernah membeli**, lalu serentak membeli pada tanggal 30.

Dan satu petunjuk lagi: 30 November adalah **hari terakhir di file ini**.

Sampai di sini datanya tidak bisa bercerita lebih jauh, dan kamu tidak boleh mengarang sisanya. Kirim pertanyaan yang tepat ke tim teknis: "Pada 30 November ada 103 pembelian pertama dari orang yang sudah lama mendaftar, empat kali biasanya. Apakah ada proses yang mengisi tanggal pesanan dengan tanggal pengambilan data?" Sambil menunggu, keluarkan hari itu dari rata-rata dan sebutkan di catatan.

> Hari **pertama** dan **terakhir** di sebuah file selalu pantas dicurigai. Sering kali datanya belum lengkap, atau justru berisi sisa yang dikumpulkan.

## Menelusuri lonjakan klik

Contoh kedua, dari iklan. ROAS bulan Mei 2026 turun. Pecah per kampanye, dan hanya satu yang berubah: Katalog dinamis. Lalu pecah per hari:

[[garis Klik per hari kampanye Katalog dinamis, 28 April sampai 24 Mei 2026 | pd.DataFrame({'Klik':KLIKM.tolist()}, index=[k if i%3==0 else '' for i, k in enumerate(KLIKM.index)]) | 0 | Naik lima kali lipat pada 4 Mei, dan kembali normal tepat dua minggu kemudian.]]

Mulai dan berhentinya **tajam**. Orang sungguhan tidak pernah datang dan pergi serentak seperti itu. Tayangan naik lima kali, klik naik lima kali, biaya hampir dua kali, dan **pesanan tidak bergerak sama sekali**. Itu ciri lalu lintas yang bukan calon pembeli. Minta platformnya memeriksa dan mengembalikan biayanya.

Bentuk lonjakannya sendiri adalah petunjuk:

| Bentuk | Dugaan |
|---|---|
| Naik tajam, turun tajam | kejadian, promo, atau gangguan |
| Naik tajam, lalu menetap | aturan atau definisi berubah |
| Naik pelan | perubahan perilaku orang |
| Nol selama beberapa jam | pencatatannya mati, bukan pembelinya hilang |

## Buat catatan kejadian

Simpan satu tabel kecil: tanggal, kejadian, siapa yang memberi tahu. Promo, ganti harga, gangguan server, libur, perubahan formulir. Enam bulan lagi tidak ada yang ingat kenapa tanggal 24 Maret sepi, dan tabel ini menghemat dua jam penelusuran.

## Kesalahan yang paling sering

- Menjelaskan setiap naik turun.
- Membandingkan hari ini dengan kemarin, bukan dengan hari yang sama minggu lalu.
- Lupa hari yang tidak punya baris. Hari tanpa pesanan tidak muncul di `GROUP BY`, dan garisnya melompatinya diam-diam.
- Berhenti di penjelasan pertama yang masuk akal, tanpa memeriksa apakah angkanya cocok.

## Latihan

:::soal 4.1 toko
Tampilkan pesanan per hari untuk 8 sampai 14 November 2026, bersama jumlah tujuh hari sebelumnya: `tanggal`, `pesanan`, dan `minggu_lalu`. Semua status dihitung. Urut menurut tanggal.
---
WITH h AS (
  SELECT DATE(waktu) AS tanggal, COUNT(*) AS pesanan
  FROM pesanan GROUP BY 1
), l AS (
  SELECT tanggal, pesanan, LAG(pesanan, 7) OVER (ORDER BY tanggal) AS minggu_lalu FROM h
)
SELECT tanggal, pesanan, minggu_lalu
FROM l
WHERE tanggal BETWEEN '2026-11-08' AND '2026-11-14'
ORDER BY tanggal;
:::

:::soal 4.2 angka
Pesanan per hari selama 9 hari: 80, 84, 79, 190, 82, 77, 85, 81, 83.

? Median | angka:0 | 82 |
? Selisih hari keempat dari median | angka:0 | 108 |
? Median dari semua selisih mutlak | angka:0 | float(np.median(np.abs(np.array([80,84,79,190,82,77,85,81,83])-82))) |
? Skor hari keempat | angka:1 | 108/(1.4826*float(np.median(np.abs(np.array([80,84,79,190,82,77,85,81,83])-82)))) |
---
Median {{0}}, selisihnya {{1}}, selisih yang biasa hanya {{2}}. Skornya {{3}}, jauh di atas 4. Kalau memakai rata-rata dan SD, hari itu sendiri ikut memperbesar SD-nya, dan skornya tinggal sekitar 2,7.
:::

:::soal 4.3 angka
Kampanye Katalog dinamis, tabel `iklan_harian`, 4 sampai 17 Mei 2026.

? Total biaya selama 14 hari itu | angka:2 | toko1("select sum(biaya) from iklan_harian where kampanye='Katalog dinamis' and tanggal between '2026-05-04' and '2026-05-17'")/1e6 | juta rupiah
? Biaya per hari di luar masa itu (20 April sampai 31 Mei) | angka:0~2 | toko1("select avg(biaya) from iklan_harian where kampanye='Katalog dinamis' and tanggal between '2026-04-20' and '2026-05-31' and tanggal not between '2026-05-04' and '2026-05-17'") | rupiah
? Perkiraan biaya yang terbuang | angka:1~0.1 | (toko1("select sum(biaya) from iklan_harian where kampanye='Katalog dinamis' and tanggal between '2026-05-04' and '2026-05-17'")-14*toko1("select avg(biaya) from iklan_harian where kampanye='Katalog dinamis' and tanggal between '2026-04-20' and '2026-05-31' and tanggal not between '2026-05-04' and '2026-05-17'"))/1e6 | juta rupiah
---
Rp{{0}} juta selama dua minggu, padahal biasanya Rp{{1}} per hari. Yang terbuang sekitar Rp{{2}} juta. Angka itu yang ditulis di surat ke platform iklannya.
:::

:::soal 4.4 teks
Grafik pendaftaran aplikasi jatuh ke nol pada 14 Juni pukul 02.00 sampai 09.00. Pemilik produk panik dan ingin membuat promo darurat. Apa yang kamu periksa?
---
Nol yang bersih selama tujuh jam hampir pasti masalah pencatatan atau server, bukan orang yang serentak berhenti mendaftar. Periksa apakah data lain di jam yang sama juga nol, misalnya kunjungan halaman dan pesanan. Kalau pesanan tetap masuk, pencatatan pendaftarannya yang mati. Tanyakan ke tim teknis apakah ada pemeliharaan malam itu. Promo tidak menolong apa pun di sini. Setelah jelas, tulis di catatan kejadian supaya jam itu tidak ikut dihitung di laporan bulanan.
:::
