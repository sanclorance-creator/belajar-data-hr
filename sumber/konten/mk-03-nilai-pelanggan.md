<!--
judul: Nilai pelanggan
ringkas: Berapa yang pantas dibayar untuk satu pelanggan, dan berapa lama uangnya kembali.
-->
# Nilai pelanggan

**Tujuan modul:** menghitung nilai satu pelanggan sepanjang ia berbelanja, lalu memakainya untuk menentukan batas biaya iklan.

Di modul sebelumnya, beberapa kampanye terlihat rugi. Itu kalau dihitung dari pesanan pertamanya saja. Kalau pembelinya kembali tiga kali, ceritanya berubah. **CLV** (*customer lifetime value*) menghitung itu.

## Pesanan pertama hampir tidak menutup biaya

Laba kotor rata-rata dari **hari pertama** seorang pembeli adalah Rp{{=clv('2025-07-01','2026-05-31',1)|0}}. Blended CAC-nya Rp{{=ikl('2026-01').Biaya.sum()/baru('2026-01-01','2026-11-30')|0}}. Masih ada sisa, tapi belum menghitung ongkir, gaji, dan sewa gudang.

Yang membuat toko ini hidup adalah pembelian berikutnya: {{=ulang('2025-07-01','2026-08-31',90)|0}}% pembeli kembali dalam 90 hari.

## Cara pertama: dari data yang sudah terjadi

Ambil sekelompok pembeli yang mulai di waktu yang sama, lalu jumlahkan laba kotor mereka selama jangka waktu yang sama. Tidak ada tebakan di sini.

[[batang Laba kotor rata-rata per pembeli, dihitung sejak pembelian pertamanya (ribu rupiah) | {'Hari pertama':clv('2025-01-01','2025-11-30',1)/1e3,'90 hari':clv('2025-01-01','2025-11-30',90)/1e3,'180 hari':clv('2025-01-01','2025-11-30',180)/1e3,'365 hari':clv('2025-01-01','2025-11-30',365)/1e3} | 0 | 365 hari | Pembeli yang mulai Januari sampai November 2025, jadi semuanya sudah genap setahun.]]

Dua aturan yang tidak boleh dilanggar:

- **Jangka waktunya sama untuk semua.** Pembeli yang baru mendaftar bulan lalu belum sempat kembali. Kalau ikut dihitung, CLV-nya terlihat turun padahal waktunya saja yang belum cukup.
- **Pakai laba kotor, bukan omzet.** CAC dibayar dengan laba.

Query ini menghitung CLV 365 hari. Bagian `WITH` pertama mencari pembelian pertama tiap orang.

```sql run toko
WITH pertama AS (
  SELECT pelanggan_id, MIN(waktu) AS awal
  FROM pesanan WHERE status = 'Selesai'
  GROUP BY pelanggan_id
  HAVING MIN(waktu) < '2025-12-01'
)
SELECT COUNT(DISTINCT p.pelanggan_id) AS pembeli,
       ROUND(SUM(i.jumlah * (i.harga_satuan * (1 - i.diskon_persen / 100.0)
                             - r.harga_modal))
             / COUNT(DISTINCT p.pelanggan_id)) AS clv_365
FROM pertama p
JOIN pesanan s ON s.pelanggan_id = p.pelanggan_id AND s.status = 'Selesai'
              AND JULIANDAY(s.waktu) - JULIANDAY(p.awal) < 365
JOIN item_pesanan i ON i.pesanan_id = s.pesanan_id
JOIN produk r ON r.produk_id = i.produk_id;
```

## Cara kedua: dengan rumus

Kalau datanya belum setahun, pakai perkiraan:

> **CLV = laba kotor per pesanan × pesanan per tahun × lama jadi pelanggan (tahun)**

Contoh: laba kotor per pesanan Rp110.000, rata-rata 2,4 pesanan per tahun, dan pelanggan bertahan 1,5 tahun. CLV-nya Rp110.000 × 2,4 × 1,5 = Rp396.000.

Rumus ini cepat, tapi angka terakhirnya nyaris selalu tebakan. Bisnis langganan punya cara yang lebih rapi: lama jadi pelanggan = 1 ÷ tingkat berhenti per bulan. Kalau tiap bulan 5% berhenti, rata-rata pelanggan bertahan 20 bulan.

## CLV dibanding CAC

Perbandingan keduanya menjawab "bolehkah kita membelanjakan lebih banyak?"

| CLV ÷ CAC | Artinya |
|---|---|
| di bawah 1 | tiap pelanggan baru membuat rugi |
| 1 sampai 3 | hidup, tapi biaya lain mungkin belum tertutup |
| sekitar 3 | patokan umum untuk bisnis yang sehat |
| jauh di atas 3 | mungkin terlalu hemat, ada pertumbuhan yang dilewatkan |

[[tabel pd.DataFrame({'CAC':{k:ikl('2026-01',Kanal=k).Biaya.sum()/baru('2026-01-01','2026-11-30',k) for k in ('Google','Meta','TikTok','Influencer')},'CLV 365 hari':{k:clv('2025-01-01','2025-11-30',365,k) for k in ('Google','Meta','TikTok','Influencer')}}).assign(x=lambda d:d['CLV 365 hari']/d.CAC).rename(columns={'x':'CLV ÷ CAC'}) | 0,0,1]]

TikTok yang tadinya terlihat paling buruk menurut ROAS ternyata CLV-nya tidak kalah dari Google, dan rasionya sedikit lebih baik. Pembeli dari TikTok bukan pembeli yang lebih jelek. Mereka hanya jarang diakui oleh laporan iklannya sendiri.

Angka 3 hanyalah patokan umum, bukan hukum. Toko dengan kas tipis perlu lebih peduli pada pertanyaan berikutnya.

## Berapa lama uangnya kembali

**Waktu balik modal** (*payback period*) adalah hari sampai laba kotor kumulatif menutup CAC. Di toko ini rata-rata balik pada pesanan pertama kalau memakai blended CAC. Kalau memakai CAC Google Rp{{=ikl('2026-01',Kanal='Google').Biaya.sum()/baru('2026-01-01','2026-11-30','Google')|0}}, juga hampir seketika.

Bandingkan dengan aplikasi langganan Rp50.000 per bulan bermargin 80% dan CAC Rp400.000. Baliknya 400.000 ÷ 40.000 = 10 bulan. Selama 10 bulan itu, makin banyak pelanggan baru, makin banyak uang yang tertahan. Banyak usaha kehabisan kas justru saat tumbuh cepat, dan itu dibahas di KU-04.

## Kesalahan yang paling sering

- Memakai omzet sebagai CLV. Angkanya jadi dua sampai lima kali terlalu besar.
- Membandingkan CLV kelompok yang umurnya berbeda.
- Menghitung satu CLV untuk semua, padahal pembeli yang datang sendiri nilainya Rp{{=clv('2025-01-01','2025-11-30',365,'Langsung')|0}} dan yang datang dari iklan jauh di bawah itu.
- Meramal CLV lima tahun dari data enam bulan, lalu membelanjakannya sekarang.

## Latihan

:::soal 3.1 angka
Sebuah kafe punya program langganan kopi Rp300.000 per bulan, margin 60%. Tiap bulan 8% pelanggan berhenti. CAC-nya Rp650.000.

? Rata-rata lama berlangganan | angka:1 | 1/.08 | bulan
? CLV | angka:0~1 | 300000*.6/.08 | rupiah
? CLV ÷ CAC | angka:1 | 300000*.6/.08/650000 | kali
? Balik modal | angka:1 | 650000/(300000*.6) | bulan
---
Bertahan {{0}} bulan, CLV Rp{{1}}, rasio {{2}}, dan balik modal dalam {{3}} bulan. Sehat, asalkan 8% itu benar-benar stabil.
:::

:::soal 3.2 angka
Dari situasi di atas, kafe itu bisa memilih satu: menurunkan tingkat berhenti dari 8% ke 6%, atau menurunkan CAC dari Rp650.000 ke Rp550.000.

? CLV ÷ CAC kalau tingkat berhenti turun | angka:2 | 300000*.6/.06/650000 | kali
? CLV ÷ CAC kalau CAC turun | angka:2 | 300000*.6/.08/550000 | kali
---
Menahan pelanggan menghasilkan {{0}}, menurunkan CAC menghasilkan {{1}}. Dua poin retensi mengalahkan potongan biaya iklan 15%.
:::

:::soal 3.3 angka
Pakai sheet **Pelanggan** di latihan-bisnis.xlsx.

? Rata-rata total belanja per pelanggan | angka:0~1 | PGB.Belanja.mean() | rupiah
? Persen pelanggan yang hanya membeli sekali | angka:1 | 100*(PGB.Pesanan==1).mean() | %
? Rata-rata belanja per pelanggan yang datang sendiri (Langsung) | angka:0~1 | PGB[PGB.Sumber=='Langsung'].Belanja.mean() | rupiah
---
Rata-rata Rp{{0}}, {{1}}% hanya sekali membeli, dan yang datang sendiri Rp{{2}}. Ini belum CLV, karena masih omzet dan umur pelanggannya berbeda-beda. Tapi sudah cukup untuk melihat bahwa sumbernya berpengaruh.
:::

:::soal 3.4 teks
Tim marketing melaporkan "CLV naik 30% dibanding tahun lalu" dengan merata-ratakan total belanja semua pelanggan sampai hari ini. Apa yang salah?
---
Total belanja terus bertambah selama orangnya masih membeli. Pelanggan tahun ini sudah lebih lama berada di data daripada saat laporan tahun lalu dibuat, jadi rata-ratanya naik dengan sendirinya. Bandingkan kelompok yang umurnya sama: laba kotor 180 hari pertama dari pembeli yang mulai di semester satu 2025 dengan yang mulai di semester satu 2026.
:::
