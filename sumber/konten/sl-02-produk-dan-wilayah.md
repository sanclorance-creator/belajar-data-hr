<!--
judul: Produk dan wilayah
ringkas: Barang mana yang menghidupi toko, mana yang diam-diam merugikan, dan cara adil membandingkan wilayah.
-->
# Produk dan wilayah

**Tujuan modul:** memilih barang dan wilayah yang pantas mendapat perhatian lebih dulu.

Toko ini menjual 48 barang ke 12 kota. Tidak ada tim yang sanggup mengurus 48 × 12 = 576 kombinasi dengan sama telitinya. Modul ini tentang memilih yang mana dulu, dan tidak tertipu saat memilih.

## Analisis ABC

Urutkan barang dari penjualan terbesar, lalu hitung persentase kumulatifnya. Setelah itu bagi tiga:

- **A:** barang yang bersama-sama mencapai 80% penjualan pertama.
- **B:** berikutnya, sampai 95%.
- **C:** sisanya.

[[tabel ABC | 0,0,0,1]]

Banyak buku menyebut "20% barang menghasilkan 80% penjualan". Di toko ini kenyataannya {{=ABC.iloc[0,0]|0}} dari 48 barang, atau {{=100*ABC.iloc[0,0]/48|0}}%. Jadi aturan 80/20 bukan hukum alam. Hitung sendiri sebelum mengutipnya.

Di Excel, pakai sheet **Produk** yang sudah diurutkan dari Penjualan terbesar:

- Kumulatif: `=SUM(D$2:D2)/SUM(D$2:D$49)`
- Kelas: `=IF(G2<=0.8,"A",IF(G2<=0.95,"B","C"))`

Kelasnya dipakai untuk membagi perhatian. Stok barang A diperiksa tiap minggu dan tidak boleh kosong. Barang C cukup diperiksa sebulan sekali. Kalau aturan ini dijalankan, panci, wajan, dan blender yang semuanya kelas A tidak akan kosong selama dua bulan lebih.

## Margin besar atau laba besar

Barang dengan margin tertinggi di toko ini adalah **Lip balm**, {{=MPR.loc['Lip balm','margin']|0}}%. Yang terendah **Rice cooker**, {{=MPR.loc['Rice cooker 1,8 liter','margin']|0}}%. Apakah rice cooker sebaiknya dihentikan?

Rupiahnya: rice cooker menyumbang laba kotor Rp{{=MPR.loc['Rice cooker 1,8 liter','laba']/1e6|0}} juta, terbesar dari semua barang. Lip balm Rp{{=MPR.loc['Lip balm','laba']/1e6|0}} juta. Margin menunjukkan seberapa efisien tiap rupiah penjualan. Yang membayar gaji adalah rupiahnya. Lihat keduanya.

## Barang laku yang menggerus laba

Blender ada di urutan kedua. Tapi ada satu kolom yang jarang dilihat orang penjualan: **Diretur**.

[[batang Persen barang yang dikembalikan, 2026. Satu barang menonjol | MPR.sort_values('penjualan',ascending=False).head(8).retur.rename(index=lambda s:s.split(' 1')[0].split(' 2')[0]) | 1 | Blender | Delapan barang dengan penjualan terbesar.]]

Sampai Mei, blender dikembalikan sekitar 4%, seperti barang lain. Sejak Juni angkanya melompat ke belasan persen, lalu di atas 20%. Ada yang berubah pada barangnya, bukan pada pembelinya.

Berapa ruginya? Buat perkiraan yang asumsinya ditulis jelas. Misalkan tiap barang kembali menghabiskan Rp45.000 untuk ongkir dan pemeriksaan, dan separuhnya tidak bisa dijual lagi:

`134 blender × (Rp45.000 + 50% × modal Rp215.000) = Rp{{=134*(45000+.5*215000)/1e6|1}} juta`

Laba blender turun dari Rp{{=MPR.loc['Blender 1,2 liter','laba']/1e6|0}} juta jadi Rp{{=MPR.loc['Blender 1,2 liter','laba']/1e6-134*(45000+.5*215000)/1e6|0}} juta, dan peringkatnya turun ke bawah panci. Belum termasuk pembeli yang kapok.

## Membandingkan wilayah yang ukurannya beda

Jawa menghasilkan {{=100*WIL.loc['Jawa'].iloc[0]/WIL.iloc[:,0].sum()|0}}% penjualan. Apakah tim Kalimantan bekerja lebih buruk? Total tidak bisa menjawabnya, karena jumlah pembelinya jauh berbeda.

[[tabel WIL | 0,0,0,1]]

Lihat kolom **Belanja per pembeli**. Hampir sama di semua wilayah. Artinya perbedaan total murni karena jumlah orang, bukan karena orang Kalimantan belanjanya lebih sedikit.

Kolom terakhir menceritakan hal lain. Pembatalan di luar Jawa jauh lebih tinggi. Kalau dipecah per waktu, lonjakannya mulai September 2026, bersamaan dengan ongkir rata-rata ke luar Jawa yang naik dari sekitar Rp32.000 jadi Rp45.000.

```sql run toko
SELECT SUBSTR(p.waktu, 1, 7) AS bulan,
       CASE WHEN k.wilayah = 'Jawa' THEN 'Jawa'
            ELSE 'Luar Jawa' END AS daerah,
       COUNT(*) AS pesanan,
       ROUND(AVG(p.ongkir)) AS ongkir,
       ROUND(100.0 * AVG(p.status = 'Dibatalkan'), 1) AS batal
FROM pesanan p
JOIN pelanggan l ON l.pelanggan_id = p.pelanggan_id
JOIN kota k ON k.kota = l.kota
WHERE p.waktu >= '2026-06-01'
GROUP BY bulan, daerah
ORDER BY daerah DESC, bulan;
```

Selama tiga bulan itu, 323 pesanan dari luar Jawa dibatalkan, senilai Rp78 juta. Kalau tingkat pembatalannya tetap seperti sebelumnya, seharusnya hanya sekitar 75 pesanan.

## Tumbuh dari angka kecil

Kota dengan pertumbuhan tertinggi adalah **Medan**, naik {{=TUMBUH['Medan']|0}}% dari periode yang sama tahun lalu. Jakarta "hanya" {{=TUMBUH['Jakarta']|0}}%. Tapi tambahan rupiah Jakarta dua kali lebih besar daripada Medan, karena titik awalnya lebih tinggi.

Laporkan persen dan rupiahnya bersama-sama. Persen menunjukkan ke mana arah pasar. Rupiah menunjukkan di mana uangnya sekarang.

## Kesalahan yang paling sering

- Menghapus barang C tanpa memeriksa apakah ia dibeli bersama barang A.
- Mengurutkan barang hanya menurut margin.
- Membandingkan total antarwilayah tanpa membaginya dengan jumlah pembeli.
- Menyimpulkan dari kota kecil. Dengan 80 pesanan sebulan, satu pembeli besar saja sudah mengubah grafiknya.

## Latihan

:::soal 2.1 angka
Pakai sheet **Produk**.

? Banyak barang kelas B | angka:0 | ABC.iloc[1,0] | barang
? Margin Kabel data 1 meter | angka:1 | MPR.loc['Kabel data 1 meter','margin'] | %
? Kategori dengan laba kotor terbesar | teks | PRB.assign(l=PRB.Penjualan-PRB.Modal).groupby('Kategori').l.sum().idxmax()
? Laba kotornya | angka:1 | PRB.assign(l=PRB.Penjualan-PRB.Modal).groupby('Kategori').l.sum().max()/1e6 | juta rupiah
---
Kelas B berisi {{0}} barang. Margin kabel data {{1}}%, salah satu yang tertinggi. Kategori dengan laba terbesar {{2}}, Rp{{3}} juta, walaupun margin kategorinya paling tipis.
:::

:::soal 2.2 angka
Pakai asumsi yang sama untuk **Kerudung segi empat**: 182 barang kembali, Rp45.000 per barang untuk ongkir dan pemeriksaan, separuhnya tidak bisa dijual lagi. Modalnya Rp22.000 per lembar.

? Biaya pengembaliannya | angka:2 | 182*(45000+11000)/1e6 | juta rupiah
? Itu berapa persen dari laba kotor kerudung | angka:1 | 100*182*56000/MPR.loc['Kerudung segi empat','laba'] | %
? Untuk blender berapa persen | angka:1 | 100*134*152500/MPR.loc['Blender 1,2 liter','laba'] | %
---
Kerudung Rp{{0}} juta, atau {{1}}% dari labanya. Blender {{2}}%. Barang murah pun bisa tergerus pengembalian, karena ongkir dan pemeriksaannya hampir sama dengan barang mahal.
:::

:::soal 2.3 toko
Untuk tiap **kota**, tampilkan penjualan `Selesai` sepanjang 2026 dalam juta sebagai `juta` (satu desimal), banyak pembeli sebagai `pembeli`, dan belanja per pembeli sebagai `per_pembeli` (dibulatkan). Urutkan dari belanja per pembeli tertinggi.
---
SELECT l.kota,
       ROUND(SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) / 1e6, 1) AS juta,
       COUNT(DISTINCT l.pelanggan_id) AS pembeli,
       ROUND(SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) / COUNT(DISTINCT l.pelanggan_id)) AS per_pembeli
FROM pesanan p
JOIN item_pesanan i ON i.pesanan_id = p.pesanan_id
JOIN pelanggan l ON l.pelanggan_id = p.pelanggan_id
WHERE p.status = 'Selesai' AND p.waktu >= '2026-01-01'
GROUP BY l.kota
ORDER BY per_pembeli DESC;
:::

:::soal 2.4 teks
Regulator gas ada di urutan ke-36 dari 48 barang, dan marginnya di bawah rata-rata toko. Bagian gudang ingin berhenti menyediakannya. Apa yang kamu periksa sebelum setuju?
---
Periksa apakah barang itu dibeli bersama barang lain. Di toko ini, hampir separuh pembeli kompor gas sekaligus membeli regulator. Kalau regulatornya hilang, sebagian dari mereka mungkin membeli kompornya di toko lain, dan kompor adalah barang kelas A. Cara menghitungnya ada di SL-03.
:::
