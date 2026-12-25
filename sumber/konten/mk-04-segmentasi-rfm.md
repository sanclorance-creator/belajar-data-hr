<!--
judul: Segmentasi pelanggan
ringkas: Mengelompokkan pelanggan dengan RFM supaya tiap kelompok mendapat tindakan yang berbeda.
-->
# Segmentasi pelanggan

**Tujuan modul:** membagi pelanggan jadi beberapa kelompok yang masing-masing pantas diperlakukan berbeda.

Toko ini punya {{=len(RFM)|0}} orang yang pernah membeli. Mengirim pesan yang sama ke semuanya boros, dan mengirim pesan yang berbeda ke semuanya tidak mungkin. Jalan tengahnya adalah segmen: cukup sedikit untuk dikerjakan, cukup berbeda untuk ada gunanya.

## Tiga angka sudah cukup

**RFM** hanya memakai riwayat belanja. Tidak perlu survei, umur, atau hobi.

| Huruf | Pertanyaan | Cara menghitung |
|---|---|---|
| R, recency | Kapan terakhir membeli? | hari ini dikurangi pembelian terakhir |
| F, frequency | Berapa kali membeli? | jumlah pesanan |
| M, monetary | Berapa banyak belanjanya? | total belanja |

R paling kuat meramal pembelian berikutnya. Orang yang membeli minggu lalu lebih mungkin membeli lagi daripada orang yang berbelanja banyak tapi setahun yang lalu.

## Dari angka ke skor

Cara yang banyak diajarkan adalah membagi pelanggan jadi lima kelompok sama besar untuk tiap huruf, lalu memberi skor 1 sampai 5. Di toko ini cara itu langsung bermasalah: hampir separuh pelanggan ({{=100*(RFM.F==1).mean()|0}}%) baru membeli sekali. Orang yang frekuensinya sama-sama 1 akan terpaksa mendapat skor yang berbeda.

Pakai batas yang punya arti bagi tokonya:

| Skor | R (hari) | F (pesanan) |
|---|---|---|
| 3 | 60 atau kurang | 5 atau lebih |
| 2 | 61 sampai 180 | 2 sampai 4 |
| 1 | lebih dari 180 | 1 |

M sengaja tidak ikut diberi skor. Di toko ini M hampir selalu mengikuti F, jadi menambahkannya hanya memperbanyak kotak tanpa memperbanyak keputusan. M tetap dihitung untuk tahu berapa nilai tiap segmen.

## Memberi nama

Dua skor berarti sembilan kombinasi. Itu masih terlalu banyak untuk dikerjakan. Gabungkan jadi lima segmen, dan pastikan namanya menjelaskan orangnya:

```sql run toko
WITH rfm AS (
  SELECT p.pelanggan_id,
         JULIANDAY('2026-12-01') - JULIANDAY(MAX(DATE(p.waktu))) AS r,
         COUNT(DISTINCT p.pesanan_id) AS f,
         SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) AS m
  FROM pesanan p JOIN item_pesanan i ON i.pesanan_id = p.pesanan_id
  WHERE p.status = 'Selesai'
  GROUP BY p.pelanggan_id
), segmen AS (
  SELECT *, CASE
      WHEN f >= 5 AND r <= 60 THEN 'Setia'
      WHEN f >= 5 THEN 'Hampir hilang'
      WHEN f >= 2 AND r <= 180 THEN 'Berkembang'
      WHEN f = 1 AND r <= 60 THEN 'Baru'
      ELSE 'Sudah pergi' END AS nama
  FROM rfm
)
SELECT nama, COUNT(*) AS orang,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS persen_orang,
       ROUND(100.0 * SUM(m) / SUM(SUM(m)) OVER (), 1) AS persen_belanja
FROM segmen GROUP BY nama ORDER BY persen_belanja DESC;
```

[[batang Porsi belanja tiap segmen (%). Yang hampir hilang nilainya paling besar | (100*SEG.groupby('seg').M.sum()/SEG.M.sum()).sort_values(ascending=False) | 0 | Hampir hilang | Hampir hilang: pernah membeli lima kali atau lebih, tapi sudah lebih dari 60 hari tidak kembali.]]

Lihat baris **Hampir hilang**. Orangnya hanya {{=100*(SEG.seg=='Hampir hilang').mean()|0}}% dari semua pembeli, tapi belanjanya {{=100*SEG[SEG.seg=='Hampir hilang'].M.sum()/SEG.M.sum()|0}}% dari total. Mereka sudah kenal tokonya, sudah percaya, dan sedang menjauh. Tidak ada segmen lain yang lebih pantas ditelepon minggu ini.

## Di Excel

Pakai sheet **Pelanggan**, contoh acak 2.000 pembeli. Tambahkan dua kolom:

- Hari sejak terakhir membeli: `=DATE(2026,12,1)-F2`. Kalau yang muncul tanggal, ubah formatnya ke Number.
- Segmen, dengan hasil di atas berada di kolom J:

```
=IFS(AND(G2>=5,J2<=60),"Setia",
     G2>=5,"Hampir hilang",
     AND(G2>=2,J2<=180),"Berkembang",
     AND(G2=1,J2<=60),"Baru",
     TRUE,"Sudah pergi")
```

`IFS` ada sejak Excel 2019. Di Excel 2016, pakai `IF` bertingkat dengan urutan yang sama. Setelah itu tinggal PivotTable dengan `Segmen` di Rows.

## Tiap segmen, satu tindakan

Segmen tanpa tindakan hanyalah warna di dashboard. Isi tabel seperti ini sebelum mempresentasikannya:

| Segmen | Yang dilakukan | Yang tidak dilakukan |
|---|---|---|
| Setia | akses lebih awal ke produk baru, minta ulasan | memberi diskon, karena mereka tetap membeli |
| Hampir hilang | sapaan pribadi, tanya kabarnya, tawarkan barang yang biasa dibeli | menunggu sampai mereka kembali sendiri |
| Berkembang | sarankan produk pelengkap | membanjiri dengan pesan harian |
| Baru | bantu pembelian kedua dalam 30 hari pertama | langsung menawarkan yang mahal |
| Sudah pergi | satu kali tawaran, lalu berhenti | menghabiskan anggaran terbesar di sini |

## Apakah segmennya berguna

Tiga pemeriksaan, semuanya bisa dihitung:

1. **Ukurannya cukup.** Segmen berisi 12 orang tidak pantas punya kampanye sendiri.
2. **Perilakunya memang beda.** Hitung segmen memakai data sampai Agustus, lalu lihat berapa persen tiap segmen yang membeli pada September sampai November. Kalau hasilnya hampir sama, segmennya tidak menjelaskan apa-apa.
3. **Stabil.** Kalau separuh pelanggan berpindah segmen tiap minggu, batasnya terlalu sempit.

Pemeriksaan kedua sudah kuhitung untuk toko ini:

[[batang Dari segmen per 31 Agustus, berapa persen membeli lagi dalam tiga bulan berikutnya | SEGUJI | 0 | Setia;Sudah pergi | Kedua ujungnya sangat berbeda, jadi segmennya bekerja.]]

Tiga segmen di tengah ternyata mirip, sekitar 30% kembali. Yang membedakan mereka bukan peluang kembalinya, melainkan nilainya: satu orang Hampir hilang rata-rata sudah berbelanja Rp{{=SEG[SEG.seg=='Hampir hilang'].M.mean()/1e6|1}} juta, satu orang Baru hanya Rp{{=SEG[SEG.seg=='Baru'].M.mean()/1e6|2}} juta. Dengan peluang yang sama, dahulukan yang nilainya besar.

## Kesalahan yang paling sering

- Membuat 27 segmen lalu bingung sendiri. Mulai dari empat atau lima.
- Memasukkan pesanan yang dibatalkan ke dalam F.
- Memakai batas 60 hari untuk semua jenis toko. Toko kopi dan toko mebel punya jarak beli yang sangat berbeda. Lihat dulu jarak antarpembelian yang biasa.
- Membuat segmen sekali, lalu memakainya setahun. Orang berpindah segmen tiap hari.

## Latihan

:::soal 4.1 angka
Pakai sheet **Pelanggan** dan rumus segmen di atas.

? Banyak pelanggan segmen Setia | angka:0 | (segp()=='Setia').sum() | orang
? Banyak pelanggan segmen Hampir hilang | angka:0 | (segp()=='Hampir hilang').sum() | orang
? Rata-rata belanja per orang di segmen Hampir hilang | angka:0~2 | PGB[segp()=='Hampir hilang'].Belanja.mean() | rupiah
---
Setia {{0}} orang, Hampir hilang {{1}} orang dengan rata-rata belanja Rp{{2}}. Periksa urutan syarat di `IFS` kalau jumlahmu berbeda: yang paling ketat harus diperiksa lebih dulu.
:::

:::soal 4.2 toko
Cari 10 pelanggan **Hampir hilang** dengan belanja terbesar: pesanan `Selesai` minimal 5, dan pembelian terakhir lebih dari 60 hari sebelum 1 Desember 2026. Tampilkan `pelanggan_id`, `pesanan`, `terakhir` (tanggalnya), dan `belanja` (dibulatkan).
---
SELECT p.pelanggan_id,
       COUNT(DISTINCT p.pesanan_id) AS pesanan,
       MAX(DATE(p.waktu)) AS terakhir,
       ROUND(SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0))) AS belanja
FROM pesanan p
JOIN item_pesanan i ON i.pesanan_id = p.pesanan_id
WHERE p.status = 'Selesai'
GROUP BY p.pelanggan_id
HAVING COUNT(DISTINCT p.pesanan_id) >= 5
   AND MAX(DATE(p.waktu)) < DATE('2026-12-01', '-60 days')
ORDER BY belanja DESC
LIMIT 10;
:::

:::soal 4.3 angka
Toko ingin mengirim paket kecil seharga Rp25.000 ke semua orang di segmen Hampir hilang. Kalau berhasil membuat seseorang membeli lagi, laba kotornya rata-rata Rp110.000.

? Biaya kampanye untuk seluruh segmen | angka:2 | (SEG.seg=='Hampir hilang').sum()*25000/1e6 | juta rupiah
? Tambahan orang yang harus kembali supaya impas | angka:0 | math.ceil((SEG.seg=='Hampir hilang').sum()*25000/110000) | orang
? Itu berapa persen dari segmennya | angka:1 | 100*25000/110000 | %
---
Biayanya Rp{{0}} juta. Impas kalau {{1}} orang, atau {{2}}%, kembali **karena** paketnya. Kata "karena" itu penting: sebagian dari mereka akan kembali tanpa dikirimi apa pun. Cara mengukurnya ada di MK-06.
:::

:::soal 4.4 teks
Seorang rekan mengusulkan segmentasi menurut umur dan jenis kelamin karena "lebih mudah dibayangkan orangnya". Kapan itu lebih baik daripada RFM, dan kapan tidak?
---
Untuk memilih gambar iklan, bahasa, atau tempat memasang iklan, umur bisa lebih berguna, karena calon pembeli belum punya riwayat belanja. Untuk memutuskan siapa yang dihubungi dan seberapa besar tawarannya, RFM hampir selalu lebih baik, karena perilaku sendiri lebih kuat meramal perilaku berikutnya daripada ciri kelompok. Uji keduanya dengan cara yang sama: apakah tingkat pembelian berikutnya benar-benar berbeda antarkelompok?
:::
