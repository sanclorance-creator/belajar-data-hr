<!--
judul: Meramal penjualan
ringkas: Membuat ramalan yang sederhana, mengukur kesalahannya, dan tahu kapan harus curiga.
-->
# Meramal penjualan

**Tujuan modul:** memberi perkiraan bulan depan beserta seberapa besar kemungkinan salahnya.

Semua ramalan salah. Pertanyaannya hanya seberapa jauh, dan apakah kamu tahu itu sebelum orang lain mengetahuinya. Modul ini memakai cara-cara yang bisa dihitung dengan satu rumus Excel. Cara yang lebih rumit ada di DA-12 dan PY-10, dan baru pantas dipakai kalau terbukti mengalahkan yang di sini.

## Mulai dari ramalan yang malas

**Ramalan naif:** bulan depan sama dengan bulan ini. Tidak ada rumus, tidak ada model.

Kelihatannya konyol, tapi ini pembanding yang wajib. Kalau model yang dikerjakan dua minggu tidak bisa mengalahkan "sama dengan bulan ini", modelnya tidak berguna.

Tiga cara lain yang sama sederhananya:

- **Rata-rata tiga bulan:** rata-rata dari tiga bulan terakhir.
- **Tahun lalu:** sama dengan bulan yang sama tahun lalu.
- **Tahun lalu × pertumbuhan:** bulan yang sama tahun lalu, dikalikan pertumbuhan bulan terakhir.

## Mengadu keempatnya

Jangan memilih cara dari yang terdengar paling pintar. Uji dengan masa lalu: pura-pura berada di akhir Mei, ramal Juni, lalu bandingkan dengan yang terjadi. Ulangi sampai November.

[[tabel RAMAL | 0,0,0,0,0]]

Lalu hitung kesalahannya. **MAPE** adalah rata-rata dari besarnya kesalahan dalam persen, tanpa memedulikan tandanya.

[[batang Rata-rata kesalahan enam bulan terakhir, MAPE (%) | MAPER.sort_values() | 1 | Naif | Makin kecil makin baik.]]

Pemenangnya ramalan yang paling malas. Rata-rata meleset {{=MAPER['Naif']|0}}%. Yang memakai data tahun lalu justru paling jauh, karena toko ini masih muda: pertumbuhannya melambat dari 53% di bulan Juni jadi 8% di bulan September, jadi tahun lalu bukan cermin yang baik.

Kesimpulan ini **khusus untuk toko ini, di enam bulan ini**. Di toko yang sudah sepuluh tahun berdiri, cara tahun lalu bisa jadi yang terbaik. Karena itu yang harus ditiru adalah pengujiannya.

Di Excel, dengan sheet **Bulanan**: ramalan naif untuk November `=I23`, rata-rata tiga bulan `=AVERAGE(I21:I23)`, dan kesalahannya `=ABS(L24-I24)/I24` kalau ramalannya kamu taruh di kolom L.

## Meleset ke arah yang sama

Selain besarnya, lihat arahnya. Ramalan yang kadang terlalu tinggi dan kadang terlalu rendah masih bisa dipakai. Ramalan yang **selalu** terlalu tinggi punya **bias**, dan akibatnya gudang selalu kelebihan barang.

Cara tahun lalu × pertumbuhan terlalu tinggi empat bulan berturut-turut, Juni sampai September. Sebagian karena pertumbuhannya memang melambat. Sebagian lagi karena hal yang tidak ada di data mana pun yang dipakai meramal: sejak pertengahan Agustus, tiga dari empat barang terlaris kosong.

Jadi ramalan yang meleset pun berguna. Ia menunjukkan bulan mana yang berjalan tidak seperti biasanya. Selisih di bulan September adalah perkiraan kasar dari penjualan yang hilang karena rak yang kosong.

## Musim yang berpindah tanggal

Ramalan naif gagal total saat musim berganti. Di toko ini ada dua jenis musim:

**Tanggalnya tetap.** 11 November dan 12 Desember. Di hari itu penjualan melonjak dua sampai tiga kali lipat, lalu kembali normal esoknya.

**Tanggalnya berpindah.** Lebaran maju sekitar 11 hari tiap tahun. Karena itu, meramal per bulan menyesatkan. Lihat rata-rata per hari di sekitar Lebaran 2026, yang jatuh sekitar 20 Maret:

[[batang Penjualan rata-rata per hari, 2026 (juta rupiah) | HARIAN | 1 | 26 Feb sampai 18 Mar | Puncaknya mulai tiga minggu sebelum Lebaran dan berhenti beberapa hari sebelumnya, saat orang mulai mudik dan paket tidak akan sampai tepat waktu.]]

Dari situ didapat dua faktor: selama tiga minggu puncak penjualan **{{=HARIAN['26 Feb sampai 18 Mar']/HARIAN['1 sampai 25 Feb']|1}} kali** hari biasa, dan di minggu Lebaran hanya **{{=HARIAN['19 sampai 25 Mar']/HARIAN['1 sampai 25 Feb']|1}} kali**.

Lebaran 2027 diperkirakan sekitar 10 Maret. Puncaknya ikut maju, kira-kira 15 Februari sampai 7 Maret. Jadi Februari 2027 yang biasanya sepi akan berisi 14 hari puncak, dan Maret hanya tujuh. Siapa pun yang meramal Februari dari Februari tahun lalu akan kehabisan barang.

## Memberi rentang, bukan satu angka

"Desember sekitar Rp640 juta" terdengar pasti, padahal tidak. Pakai kesalahan masa lalu untuk membuat rentang:

`Ramalan Rp640 juta, kesalahan biasanya 7%, terburuk 16% → katakan "Rp595 sampai Rp685 juta, dan kalau ada kejadian khusus bisa sampai Rp540 juta"`

Rentang membuat orang lain bisa merencanakan. Bagian gudang memakai batas atas supaya barang tidak kosong. Bagian keuangan memakai batas bawah supaya kas tidak kering.

## Menulis asumsinya

Ramalan tanpa asumsi tidak bisa diperiksa. Tulis tiga baris di bawahnya:

1. Anggaran iklan sama dengan November.
2. Stok ketiga barang terlaris aman sampai akhir bulan.
3. Belum memasukkan promo 12 Desember, yang tahun lalu menambah sekitar Rp35 juta dalam sehari.

Kalau bulan depan meleset, kamu tinggal memeriksa asumsi mana yang tidak terjadi.

## Kesalahan yang paling sering

- Memakai garis tren lurus untuk toko yang baru setahun. Pertumbuhan awal hampir selalu melambat.
- Memilih cara karena paling cocok dengan data yang sudah ada, tanpa mengujinya pada bulan yang disembunyikan.
- Meramal dari bulan yang belum selesai.
- Mengubah ramalan diam-diam setelah hasilnya keluar. Simpan ramalan lama, supaya kamu bisa belajar dari kesalahannya.

## Latihan

:::soal 6.1 angka
Pakai sheet **Bulanan**. Ramal **Oktober 2026** seolah-olah kamu masih di akhir September.

? Ramalan naif | angka:1 | bln('2026-09')/1e6 | juta rupiah
? Rata-rata tiga bulan | angka:1 | (bln('2026-07')+bln('2026-08')+bln('2026-09'))/3e6 | juta rupiah
? Kesalahan ramalan naif | angka:1 | 100*abs(bln('2026-09')-bln('2026-10'))/bln('2026-10') | %
? Kesalahan rata-rata tiga bulan | angka:1 | 100*abs((bln('2026-07')+bln('2026-08')+bln('2026-09'))/3-bln('2026-10'))/bln('2026-10') | %
---
Naif Rp{{0}} juta (meleset {{2}}%), rata-rata tiga bulan Rp{{1}} juta (meleset {{3}}%). Kali ini rata-rata tiga bulan menang. Karena itu satu bulan tidak cukup untuk memilih cara.
:::

:::soal 6.2 angka
Ramal Februari dan Maret 2027 dari harian. Anggap hari biasa Rp20 juta, hari puncak 1,7 kali, minggu Lebaran 0,5 kali. Februari 2027 berisi 14 hari biasa dan 14 hari puncak. Maret berisi 7 hari puncak, 7 hari Lebaran, dan 17 hari biasa.

? Februari 2027 | angka:0 | 14*20+14*34 | juta rupiah
? Maret 2027 | angka:0 | 7*34+7*10+17*20 | juta rupiah
? Kalau Lebaran diabaikan dan semua hari dianggap biasa, Februari diperkirakan | angka:0 | 28*20 | juta rupiah
---
Februari Rp{{0}} juta, lebih tinggi daripada Maret yang Rp{{1}} juta. Tanpa memperhitungkan Lebaran, Februari hanya diperkirakan Rp{{2}} juta, kurang hampir Rp200 juta.
:::

:::soal 6.3 angka
Ramalan dan kenyataan empat bulan: 100 dan 90, 110 dan 100, 105 dan 100, 120 dan 125 (juta rupiah, ramalan disebut lebih dulu).

? MAPE | angka:1 | 100*(10/90+10/100+5/100+5/125)/4 | %
? Rata-rata selisih, ramalan dikurangi kenyataan | angka:1 | (10+10+5-5)/4 | juta rupiah
---
MAPE {{0}}%. Rata-rata selisihnya +{{1}} juta, jadi cenderung terlalu tinggi. Dua angka ini menjawab pertanyaan yang berbeda: seberapa jauh, dan ke arah mana.
:::

:::soal 6.4 teks
Direktur meminta satu angka penjualan tahun 2027 "untuk dimasukkan ke rencana". Datamu baru 23 bulan. Apa yang kamu berikan?
---
Berikan tiga skenario dengan asumsi yang jelas, misalnya tumbuh 5%, 15%, dan 25%, lalu sebutkan mana yang kamu anggap paling mungkin dan kenapa. Jelaskan bahwa dengan 23 bulan data, baru ada satu perbandingan tahun ke tahun untuk tiap bulan, dan itu pun dipengaruhi tahun pertama toko. Usulkan tanggal untuk memperbarui angkanya, misalnya setelah Lebaran. Satu angka tanpa rentang akan dipakai orang seolah-olah itu janji.
:::
