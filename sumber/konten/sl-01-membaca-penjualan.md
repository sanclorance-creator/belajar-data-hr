<!--
judul: Membaca penjualan
ringkas: Memecah angka penjualan sampai kelihatan apa yang sebenarnya naik atau turun.
-->
# Membaca penjualan

**Tujuan modul:** menjelaskan naik turunnya penjualan dengan angka, bukan dengan dugaan.

Oktober 2026, toko ini mencatat {{=npes('2026-10-01','2026-10-31')|0}} pesanan. Itu rekor, lebih banyak daripada bulan Juli yang hanya {{=npes('2026-07-01','2026-07-31')|0}}. Tim penjualan merayakannya. Tapi penjualannya dalam rupiah malah sedikit lebih rendah daripada Juli. Dua-duanya benar, dan di antara keduanya ada masalah yang belum ada yang sadari.

## Penjualan adalah hasil perkalian

> **Penjualan = jumlah pesanan × nilai per pesanan**

Nilai per pesanan sering disebut **AOV** (*average order value*). AOV sendiri masih bisa dipecah: banyak barang per pesanan × harga rata-rata per barang.

[[tabel PECAH | 0]]

Pesanannya bertambah 17%, nilai per pesanannya turun 15%. Keduanya hampir saling menghapus, jadi grafik penjualan bulanan terlihat tenang. Kalau hanya melihat totalnya, tidak ada yang akan bertanya.

## Berapa rupiah dari masing-masing sebab

Untuk menyebut besarnya, hitung dampak tiap bagian:

- **Dampak jumlah:** (2.362 − 2.014) pesanan × Rp268.066 = {{=(2362-2014)*268066.46/1e6|1}} juta
- **Dampak nilai:** 2.362 pesanan × (Rp226.808 − Rp268.066) = {{=2362*(226808.18-268066.46)/1e6|1}} juta

Jumlah keduanya {{=((2362-2014)*268066.46+2362*(226808.18-268066.46))/1e6|1}} juta, persis selisih penjualan Juli dan Oktober. Cara ini selalu habis tanpa sisa, jadi cocok untuk dijelaskan di rapat.

Lalu kenapa nilai per pesanannya turun? Tiga barang kehilangan penjualan paling banyak: panci, wajan, dan blender. Ketiganya termasuk barang mahal di toko ini, dan tidak satu pun terjual sepanjang September dan Oktober. Bukan karena tidak ada yang mau. Stoknya kosong.

## Kotor, bersih, dan yang hilang di tengah

"Penjualan" bisa berarti empat angka yang berbeda. Ini November 2026:

[[batang Dari Rp765 juta yang dipesan, Rp640 juta yang benar-benar jadi (juta rupiah) | {'Kotor':BUL.set_index('Bulan').Kotor['2026-11']/1e6,'Diskon':BUL.set_index('Bulan').Diskon['2026-11']/1e6,'Dibatalkan':BUL.set_index('Bulan').Dibatalkan['2026-11']/1e6,'Dikembalikan':BUL.set_index('Bulan').Dikembalikan['2026-11']/1e6,'Bersih':BUL.set_index('Bulan').Bersih['2026-11']/1e6} | 0 | Bersih | Bersih = kotor dikurangi diskon, pesanan yang dibatalkan, dan yang dikembalikan.]]

{{=100*(1-BUL.set_index('Bulan').Bersih['2026-11']/BUL.set_index('Bulan').Kotor['2026-11'])|0}}% dari nilai yang dipesan tidak pernah jadi penjualan. Marketplace biasanya memamerkan angka kotor, bagian keuangan memakai angka bersih. Sebelum membandingkan dua laporan, tanyakan dulu keduanya memakai yang mana.

## Membandingkan bulan dengan adil

Tiga hal yang membuat dua bulan tidak setara:

**Jumlah hari.** Februari 2026 hanya naik {{=100*(bln('2026-02')/bln('2026-01')-1)|1}}% dari Januari. Tapi Februari punya 28 hari. Per harinya naik {{=100*(bln('2026-02')/28/(bln('2026-01')/31)-1)|0}}%.

**Hari raya.** Penjualan selalu melonjak beberapa minggu sebelum Lebaran, lalu jatuh di minggu Lebaran itu sendiri. Lebaran maju sekitar 11 hari tiap tahun, jadi bulan puncaknya berpindah. Membandingkan April tahun ini dengan April tahun lalu bisa salah total kalau Lebarannya jatuh di sisi yang berbeda.

**Pertumbuhan tahun lalu.** November 2026 naik {{=100*(bln('2026-11')/bln('2025-11')-1)|0}}% dari November 2025. Januari 2026 naik {{=100*(bln('2026-01')/bln('2025-01')-1)|0}}%. Bukan karena Januari hebat, melainkan karena Januari 2025 adalah bulan pertama toko ini buka.

| Bandingkan dengan | Bagus untuk | Hati-hati kalau |
|---|---|---|
| Bulan lalu | melihat perubahan yang baru terjadi | jumlah hari atau musimnya berbeda |
| Bulan yang sama tahun lalu | menghapus pengaruh musim | tahun lalu ada kejadian khusus |
| Rata-rata tiga bulan | melihat arahnya | perubahan mendadak jadi terlambat kelihatan |
| Target | menilai rencana | targetnya disusun asal |

## Menghitungnya sendiri

```sql run toko
SELECT SUBSTR(p.waktu, 1, 7) AS bulan,
       COUNT(DISTINCT p.pesanan_id) AS pesanan,
       ROUND(SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0))
             / 1e6, 1) AS juta,
       ROUND(SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0))
             / COUNT(DISTINCT p.pesanan_id)) AS per_pesanan,
       ROUND(1.0 * SUM(i.jumlah) / COUNT(DISTINCT p.pesanan_id), 2) AS barang
FROM pesanan p
JOIN item_pesanan i ON i.pesanan_id = p.pesanan_id
WHERE p.status = 'Selesai' AND p.waktu >= '2026-01-01'
GROUP BY bulan;
```

Perhatikan `COUNT(DISTINCT p.pesanan_id)`. Setelah digabung ke `item_pesanan`, satu pesanan muncul sebanyak barangnya. `COUNT(*)` akan menghitung barang, bukan pesanan.

Di Excel, pakai sheet **Bulanan**: `=I2/C2` untuk nilai per pesanan, dan `=I2/B2` untuk penjualan per hari.

## Kesalahan yang paling sering

- Melaporkan "pesanan naik 17%" tanpa menyebut nilainya.
- Membandingkan bulan yang belum selesai dengan bulan penuh.
- Memakai angka kotor di satu bulan dan angka bersih di bulan lain.
- Menjumlahkan jumlah pesanan per kategori. Satu pesanan bisa berisi panci dan kaus, jadi terhitung dua kali.

## Latihan

:::soal 1.1 angka
Pakai sheet **Bulanan**. Bandingkan **September 2026** dengan **Agustus 2026**.

? Perubahan jumlah pesanan | angka:1 | 100*(npes('2026-09-01','2026-09-30')/npes('2026-08-01','2026-08-31')-1) | %
? Perubahan nilai per pesanan | angka:1 | 100*((bln('2026-09')/npes('2026-09-01','2026-09-30'))/(bln('2026-08')/npes('2026-08-01','2026-08-31'))-1) | %
? Perubahan penjualan bersih | angka:1 | 100*(bln('2026-09')/bln('2026-08')-1) | %
---
Pesanan naik {{0}}%, nilai per pesanan turun {{1}}%, penjualan turun {{2}}%. Yang perlu dicari sebabnya nilai per pesanannya, bukan jumlah pembelinya.
:::

:::soal 1.2 angka
Dari Agustus ke September itu, hitung dampaknya dalam rupiah.

? Dampak jumlah pesanan | angka:2 | (npes('2026-09-01','2026-09-30')-npes('2026-08-01','2026-08-31'))*bln('2026-08')/npes('2026-08-01','2026-08-31')/1e6 | juta rupiah
? Dampak nilai per pesanan | angka:2 | npes('2026-09-01','2026-09-30')*(bln('2026-09')/npes('2026-09-01','2026-09-30')-bln('2026-08')/npes('2026-08-01','2026-08-31'))/1e6 | juta rupiah
---
Rp{{0}} juta dari jumlah, Rp{{1}} juta dari nilai. Kalau dijumlahkan hasilnya persis selisih penjualan kedua bulan.
:::

:::soal 1.3 toko
Tampilkan penjualan `Selesai` per **hari dalam seminggu** sepanjang 2026: `hari` (0 = Minggu sampai 6 = Sabtu, dari `STRFTIME('%w', waktu)`), `pesanan`, dan `juta` (juta rupiah, satu desimal). Urutkan menurut `hari`.
---
SELECT STRFTIME('%w', p.waktu) AS hari,
       COUNT(DISTINCT p.pesanan_id) AS pesanan,
       ROUND(SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) / 1e6, 1) AS juta
FROM pesanan p
JOIN item_pesanan i ON i.pesanan_id = p.pesanan_id
WHERE p.status = 'Selesai' AND p.waktu >= '2026-01-01'
GROUP BY hari
ORDER BY hari;
:::

:::soal 1.4 teks
Manajer bertanya, "Penjualan bulan ini turun 7% dari bulan lalu. Apa kita perlu diskon besar-besaran?" Sebutkan apa yang kamu periksa dulu, berurutan.
---
1. **Apakah bulannya setara?** Jumlah hari, hari raya, dan apakah datanya sudah lengkap.
2. **Yang turun jumlah pesanan atau nilainya?** Diskon hanya masuk akal kalau yang turun jumlah pesanan.
3. **Turunnya merata atau di satu tempat?** Pecah menurut produk dan wilayah. Kalau semuanya berasal dari tiga barang yang stoknya kosong, diskon tidak akan menolong apa-apa. Yang dibutuhkan adalah memesan barangnya.
:::
