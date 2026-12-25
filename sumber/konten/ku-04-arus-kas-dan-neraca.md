<!--
judul: Arus kas dan neraca
ringkas: Kenapa usaha yang untung bisa kehabisan uang, dan berapa bulan kasnya bertahan.
-->
# Arus kas dan neraca

**Tujuan modul:** menjelaskan ke mana perginya uang yang tidak ada di laporan laba rugi.

Dari Juni sampai November 2026, toko ini **untung** Rp{{=rp('Laba bersih','2026-06','2026-11')/1e6|0}} juta. Di periode yang sama, uang di banknya turun dari Rp{{=nr('Kas','2026-05')/1e6|0}} juta jadi Rp{{=nr('Kas','2026-11')/1e6|0}} juta. Tidak ada yang mencuri. Tidak ada yang salah catat. Kalau ini berlanjut, toko yang untung ini tidak akan bisa membayar gaji bulan Januari.

## Laba bukan uang

Laba dicatat saat **penjualan terjadi**. Uang berpindah saat **dibayar**. Di antara keduanya ada jarak, dan jarak itulah yang membunuh usaha kecil.

| Kejadian | Laba | Kas |
|---|---|---|
| Menjual ke klien, dibayar 45 hari lagi | naik sekarang | naik 45 hari lagi |
| Membeli stok Rp200 juta | tidak berubah | turun sekarang |
| Barang dari stok itu terjual | naik | naik saat dibayar |
| Membeli rak Rp190 juta | turun sedikit demi sedikit | turun sekaligus |
| Mendapat pinjaman Rp300 juta | tidak berubah | naik |
| Mencicil pokok pinjaman | tidak berubah | turun |

## Neraca, foto di satu hari

**Neraca** menunjukkan apa yang dimiliki dan dari mana uangnya, pada satu tanggal:

> **Aset = utang + modal**

[[tabel NERACA | 0,0,0]]

Kedua sisi selalu sama, karena tiap rupiah aset pasti dibiayai seseorang: pemasok, bank, atau pemilik.

Bacalah kolom terakhir. Kas turun hampir Rp400 juta. Tapi **total asetnya malah naik**. Uangnya tidak hilang, hanya berubah bentuk: jadi barang di gudang dan tagihan ke klien. Masalahnya, gaji tidak bisa dibayar dengan panci.

## Arus kas, cerita di antara dua foto

Laporan **arus kas** dimulai dari laba, lalu membetulkan semua yang bukan uang:

[[batang Dari laba Rp111 juta sampai kas turun Rp397 juta, Juni sampai November 2026 (juta rupiah) | {'Laba bersih':KAS6['Laba bersih'],'Penyusutan':KAS6['Penyusutan'],'Pemasok ditunda':KAS6['Kenaikan utang usaha'],'Cicilan pinjaman':-KAS6['Pinjaman bank'],'Tagihan bertambah':-KAS6['Kenaikan piutang'],'Stok bertambah':-KAS6['Kenaikan persediaan']} | 0 | Cicilan pinjaman;Tagihan bertambah;Stok bertambah | Tiga batang pertama menambah kas. Tiga batang terang menguranginya.]]

Cara membacanya: laba Rp111 juta, ditambah penyusutan Rp54 juta yang tidak keluar sebagai uang, ditambah Rp121 juta karena pembayaran ke pemasok ditunda. Total Rp286 juta masuk. Lalu Rp439 juta dipakai menambah stok, Rp185 juta tertahan di klien, dan Rp60 juta mencicil bank. Hasilnya **−Rp397 juta**.

Dua pertiga masalahnya ada di satu baris: **stok**. Itu berarti juga jalan keluarnya.

## Tiga jenis arus kas

- **Operasi:** dari berjualan. Yang ini harus positif dalam jangka panjang.
- **Investasi:** membeli atau menjual aset. Biasanya negatif saat usaha tumbuh.
- **Pendanaan:** pinjaman dan modal dari pemilik.

Pada Mei 2026, kas naik Rp{{=rp('Perubahan kas','2026-05',None,KAS)/1e6|0}} juta. Kelihatannya bulan yang hebat. Padahal kas dari operasi hanya Rp{{=rp('Kas dari operasi','2026-05',None,KAS)/1e6|0}} juta. Sisanya pinjaman bank Rp300 juta dikurangi pembelian peralatan Rp190 juta. Selalu lihat uangnya datang dari mana.

## Berapa bulan lagi

**Napas kas** (*runway*) adalah perkiraan berapa lama kas bertahan kalau keadaan tidak berubah:

> **Napas kas = kas sekarang ÷ rata-rata kas yang habis per bulan**

Tiga bulan terakhir, kasnya habis rata-rata Rp{{=-rp('Perubahan kas','2026-09','2026-11',KAS)/3e6|1}} juta per bulan. Kas akhir November Rp{{=nr('Kas','2026-11')/1e6|1}} juta. Napasnya **{{=nr('Kas','2026-11')/(-rp('Perubahan kas','2026-09','2026-11',KAS)/3)|1}} bulan**.

Ini kalimat yang harus sampai ke pemilik hari ini, bukan di laporan akhir bulan.

## Apa yang bisa dilakukan minggu ini

Urut dari yang paling cepat:

1. **Berhenti memesan** barang yang stoknya masih cukup untuk dua bulan. Stok bertambah Rp231 juta hanya di bulan November.
2. **Tagih** yang sudah lewat jatuh tempo, sekitar Rp173 juta. Caranya di KU-05.
3. **Minta tempo** 30 hari ke pemasok terbesar, sebelum terlambat membayar. Meminta di awal jauh lebih mudah daripada menjelaskan keterlambatan.
4. **Bicara dengan bank** selagi laporan labanya masih positif.

Memotong biaya iklan atau gaji juga membantu, tapi dampaknya puluhan juta sebulan. Uang yang tertahan di gudang ratusan juta.

## Kesalahan yang paling sering

- Mengira usaha yang untung pasti punya uang.
- Melihat kas naik karena pinjaman, lalu merasa aman.
- Menghitung napas kas dari satu bulan yang kebetulan bagus.
- Membeli stok besar karena "diskon pemasok 5%", padahal kasnya tinggal sebulan.

## Latihan

:::soal 4.1 angka
Pakai sheet **Arus_Kas**, **Agustus 2026**. Uang yang keluar ditulis minus.

? Laba bersih | angka:2 | rp('Laba bersih','2026-08')/1e6 | juta rupiah
? Kas dari operasi | angka:2 | rp('Kas dari operasi','2026-08',None,KAS)/1e6 | juta rupiah
? Penyebab terbesar selisihnya | pilih | Kenaikan piutang | Penyusutan;Kenaikan utang usaha;Cicilan pinjaman
---
Untung Rp{{0}} juta, tapi operasinya menghabiskan Rp{{1}} juta. {{2}} yang paling besar: penjualan grosir ditagihkan, tapi belum dibayar.
:::

:::soal 4.2 angka
Sebuah toko mulai bulan dengan kas Rp120 juta. Labanya Rp25 juta, penyusutan Rp5 juta. Piutang naik Rp40 juta, persediaan naik Rp30 juta, utang usaha naik Rp18 juta. Ia juga membeli motor Rp22 juta secara tunai.

? Kas dari operasi | angka:0 | 25+5-40-30+18 | juta rupiah
? Perubahan kas | angka:0 | 25+5-40-30+18-22 | juta rupiah
? Kas akhir bulan | angka:0 | 120+25+5-40-30+18-22 | juta rupiah
---
Operasinya Rp{{0}} juta, setelah membeli motor Rp{{1}} juta, sisa kas Rp{{2}} juta. Padahal labanya Rp25 juta.
:::

:::soal 4.3 angka
Kalau toko di modul ini berhenti menambah stok di bulan November (kenaikan persediaan nol), dan utang ke pemasok juga tidak bertambah:

? Kas dari operasi November akan menjadi | angka:1 | (rp('Kas dari operasi','2026-11',None,KAS)-rp('Kenaikan persediaan','2026-11',None,KAS)-rp('Kenaikan utang usaha','2026-11',None,KAS))/1e6 | juta rupiah
? Lebih baik daripada kenyataannya sebesar | angka:1 | (-rp('Kenaikan persediaan','2026-11',None,KAS)-rp('Kenaikan utang usaha','2026-11',None,KAS))/1e6 | juta rupiah
---
Jadi Rp{{0}} juta, lebih baik Rp{{1}} juta. Masih negatif, karena tagihan ke klien juga melonjak di bulan yang sama. Jadi stok saja tidak cukup. Penagihannya harus ikut dibereskan.
:::

:::soal 4.4 teks
Pemilik toko melihat kasnya Rp487 juta di akhir Mei dan berencana membuka cabang. Kamu melihat laporan yang sama. Apa yang kamu katakan?
---
"Dari Rp487 juta itu, Rp300 juta adalah pinjaman yang baru cair bulan ini dan harus dicicil Rp10 juta sebulan ditambah bunga. Uang yang benar-benar dihasilkan toko dari berjualan di bulan Mei sekitar Rp29 juta. Kalau dipakai untuk cabang, kita tidak punya cadangan saat stok Lebaran atau klien terlambat membayar. Usulku: pastikan dulu kas dari operasi positif tiga bulan berturut-turut, dan sisihkan cadangan minimal tiga bulan biaya tetap."
:::
