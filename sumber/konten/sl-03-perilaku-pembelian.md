<!--
judul: Perilaku pembelian
ringkas: Siapa yang membeli, apa yang dibeli bersamaan, dan seberapa bergantung toko pada sedikit orang.
-->
# Perilaku pembelian

**Tujuan modul:** memahami dari mana penjualan datang, supaya tahu apa yang harus dijaga.

Dua toko sama-sama menjual Rp500 juta sebulan. Toko pertama hidup dari ribuan pembeli lama yang kembali sendiri. Toko kedua hidup dari tiga pelanggan besar. Laporan penjualannya sama persis. Risikonya sangat berbeda.

## Pembeli baru dan pembeli lama

Pisahkan tiap pesanan: apakah ini pembelian pertama orang itu, atau yang kesekian?

[[garis Dua pertiga penjualan datang dari pembeli lama (juta rupiah) | pd.DataFrame({'Pembeli lama':((BUL.Bersih-BUL.Bersih_Pembeli_Baru)/1e6).iloc[11:].tolist(),'Pembeli baru':(BUL.Bersih_Pembeli_Baru/1e6).iloc[11:].tolist()}, index=[NM26(b) for b in BUL.Bulan.iloc[11:]]) | 0 | Desember 2025 sampai November 2026, pesanan Selesai.]]

Sepanjang 2026, {{=100*(1-BUL[BUL.Bulan>='2026-01'].Bersih_Pembeli_Baru.sum()/BUL[BUL.Bulan>='2026-01'].Bersih.sum())|0}}% penjualan datang dari pembeli lama. Itu kabar baik: mendatangkan mereka lagi jauh lebih murah daripada mencari orang baru.

Tapi lihat arahnya. Porsinya naik sampai {{=LAMA('2026-02')|0}}% di bulan Februari, lalu pelan-pelan turun jadi {{=LAMA('2026-11')|0}}% di bulan November. Penjualan makin bergantung pada pembeli baru, dan pembeli baru datang dari iklan yang harus dibayar. Penyebabnya dibahas di MK-05.

```sql run toko
WITH selesai AS (
  SELECT p.pesanan_id, SUBSTR(p.waktu, 1, 7) AS bulan,
         ROW_NUMBER() OVER (PARTITION BY p.pelanggan_id
                            ORDER BY p.waktu, p.pesanan_id) AS ke
  FROM pesanan p WHERE p.status = 'Selesai'
)
SELECT s.bulan,
       SUM(s.ke = 1) AS pesanan_baru,
       SUM(s.ke > 1) AS pesanan_lama,
       ROUND(100.0 * SUM(s.ke > 1) / COUNT(*), 1) AS persen_lama
FROM selesai s
WHERE s.bulan >= '2026-01'
GROUP BY s.bulan;
```

## Barang yang dibeli bersamaan

{{=100*(OK26.groupby('pesanan_id').produk.nunique()>1).mean()|0}}% pesanan berisi lebih dari satu jenis barang. Pasangan mana yang benar-benar berhubungan?

Menghitung pasangan yang paling sering muncul bersama tidak cukup. Kaus polos dan kerudung sering muncul bersama hanya karena keduanya memang laris. Bandingkan dengan yang diharapkan kalau tidak ada hubungan sama sekali:

> **Lift = seberapa sering keduanya dibeli bersama ÷ seberapa sering seharusnya kalau kebetulan**

| Pasangan | Bersama | Lift | Artinya |
|---|---|---|---|
| Kompor gas dan regulator | 274 pesanan | 16,3 | sangat berhubungan |
| Blender dan wajan | 95 pesanan | 1,3 | sedikit berhubungan |
| Kaus polos dan kerudung | 174 pesanan | 0,9 | kebetulan sama-sama laris |

Lift 1 berarti kebetulan. Di atas 1 berarti saling menarik. Di bawah 1 berarti cenderung saling menggantikan.

Contoh menghitungnya. Dari 23.332 pesanan, 595 berisi kompor (2,55%) dan 661 berisi regulator (2,83%). Kalau tidak ada hubungan, yang berisi keduanya hanya 2,55% × 2,83% × 23.332 = {{=595*661/23332|0}} pesanan. Yang terjadi 274. Lift-nya 274 ÷ 16,9 = {{=274/(595*661/23332)|1}}.

Angka kedua yang berguna adalah **confidence**: dari pembeli kompor, berapa persen yang sekaligus membeli regulator? 274 ÷ 595 = {{=100*274/595|0}}%. Jadi masih ada {{=595-274|0}} pembeli kompor yang mungkin lupa. Satu kalimat di halaman kompor, "Sudah punya regulatornya?", bisa jadi tambahan penjualan termurah tahun ini.

> Lift yang tinggi dari pasangan yang jarang belum berarti apa-apa. Dua barang yang kebetulan dibeli bersama tiga kali bisa punya lift 20. Tetapkan batas minimal, misalnya 50 pesanan bersama.

## Seberapa bergantung pada sedikit orang

Untuk toko online ini, sepuluh pembeli terbesar hanya menyumbang {{=100*OK26.groupby('pelanggan_id').nilai.sum().nlargest(10).sum()/OK26.nilai.sum()|1}}% penjualan. Kalau semuanya pergi, tidak ada yang merasakan.

Penjualan **grosirnya** lain cerita. Hanya ada 30 klien:

[[batang Lima klien grosir terbesar, persen dari penjualan grosir 2026 | (100*FK[FK.Tanggal>='2026-01-01'].groupby('Klien').Nilai.sum()/FK[FK.Tanggal>='2026-01-01'].Nilai.sum()).nlargest(5) | 1 | Warung Berkah;PT Karya Boga;Toko Maju Jaya | Dihitung dari sheet Faktur.]]

Tiga klien pertama memegang {{=(100*FK[FK.Tanggal>='2026-01-01'].groupby('Klien').Nilai.sum()/FK[FK.Tanggal>='2026-01-01'].Nilai.sum()).nlargest(3).sum()|0}}%. Kehilangan satu saja langsung terasa di laporan bulan depan.

Patokan sederhana yang sering dipakai: kalau satu pelanggan di atas 10%, atau lima pelanggan di atas 30%, perlu ada rencana cadangan. Di sini tidak ada yang melewati 10%, tapi lima klien teratas sudah memegang {{=(100*FK[FK.Tanggal>='2026-01-01'].groupby('Klien').Nilai.sum()/FK[FK.Tanggal>='2026-01-01'].Nilai.sum()).nlargest(5).sum()|0}}%.

## Kesalahan yang paling sering

- Menyebut pasangan barang berhubungan hanya karena sering muncul bersama.
- Menyimpulkan bahwa menjual A menyebabkan B laku. Data keranjang menunjukkan hubungan, bukan sebab.
- Menghitung "pembeli baru" dari tanggal mendaftar. Orang bisa mendaftar di Januari dan baru membeli di Maret.
- Menilai ketergantungan dari jumlah pelanggan. Yang penting porsi rupiahnya.

## Latihan

:::soal 3.1 angka
Dari 12.000 pesanan sebuah minimarket, 1.800 berisi roti, 900 berisi selai, dan 420 berisi keduanya.

? Lift roti dan selai | angka:2 | 420*12000/(1800*900) | kali
? Dari pembeli selai, berapa persen membeli roti | angka:1 | 100*420/900 | %
? Dari pembeli roti, berapa persen membeli selai | angka:1 | 100*420/1800 | %
---
Lift {{0}}, jadi keduanya saling menarik. Confidence-nya tidak sama ke dua arah: {{1}}% dari pembeli selai, tapi hanya {{2}}% dari pembeli roti. Jadi tawarkan roti di rak selai, bukan sebaliknya.
:::

:::soal 3.2 angka
Pakai sheet **Bulanan**, Juli sampai September 2026.

? Porsi penjualan dari pembeli baru | angka:1 | 100*BUL[BUL.Bulan.between('2026-07','2026-09')].Bersih_Pembeli_Baru.sum()/BUL[BUL.Bulan.between('2026-07','2026-09')].Bersih.sum() | %
? Nilai pesanan rata-rata pembeli baru | angka:0~2 | BUL[BUL.Bulan.between('2026-07','2026-09')].Bersih_Pembeli_Baru.sum()/BUL[BUL.Bulan.between('2026-07','2026-09')].Pembeli_Baru.sum() | rupiah
? Nilai pesanan rata-rata pembeli lama | angka:0~2 | (BUL[BUL.Bulan.between('2026-07','2026-09')].Bersih.sum()-BUL[BUL.Bulan.between('2026-07','2026-09')].Bersih_Pembeli_Baru.sum())/(BUL[BUL.Bulan.between('2026-07','2026-09')].Pesanan.sum()-BUL[BUL.Bulan.between('2026-07','2026-09')].Pembeli_Baru.sum()) | rupiah
---
Pembeli baru menyumbang {{0}}%. Nilai pesanannya Rp{{1}}, pembeli lama Rp{{2}}. Hampir sama, jadi nilai pembeli lama datang dari seringnya mereka kembali, bukan dari besarnya tiap pesanan.
:::

:::soal 3.3 toko
Dari pesanan `Selesai` tahun 2026 yang berisi **Kompor gas 2 tungku**, hitung `kompor` (banyak pesanan), `dengan_regulator` (yang juga berisi **Regulator gas**), dan `persen` (satu desimal).
---
WITH k AS (
  SELECT DISTINCT p.pesanan_id
  FROM pesanan p JOIN item_pesanan i ON i.pesanan_id = p.pesanan_id JOIN produk r ON r.produk_id = i.produk_id
  WHERE p.status = 'Selesai' AND p.waktu >= '2026-01-01' AND r.nama = 'Kompor gas 2 tungku'
), g AS (
  SELECT DISTINCT i.pesanan_id
  FROM item_pesanan i JOIN produk r ON r.produk_id = i.produk_id
  WHERE r.nama = 'Regulator gas'
)
SELECT COUNT(*) AS kompor, COUNT(g.pesanan_id) AS dengan_regulator,
       ROUND(100.0 * COUNT(g.pesanan_id) / COUNT(*), 1) AS persen
FROM k LEFT JOIN g ON g.pesanan_id = k.pesanan_id;
:::

:::soal 3.4 teks
Klien terbesar meminta potongan 12% dengan ancaman pindah. Ia memegang 8% dari penjualan grosir, dengan margin 22%. Apa yang kamu siapkan untuk rapat?
---
Hitung kedua pilihannya. Kalau diberi, margin dari klien itu turun dari 22% jadi sekitar 11% (harga 88, modal 78, laba 10). Labanya tinggal sekitar 45% dari semula, padahal penjualannya hanya turun 12%. Kalau tidak diberi dan ia pergi, seluruh labanya hilang. Lalu siapkan jalan tengah: potongan bertingkat menurut volume, atau tempo pembayaran yang lebih pendek sebagai gantinya. Terakhir, tunjukkan risikonya kalau klien lain mendengar.
:::
