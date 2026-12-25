<!--
judul: Retensi dan kohort
ringkas: Membaca siapa yang kembali, sejak kapan mereka berhenti kembali, dan kenapa.
-->
# Retensi dan kohort

**Tujuan modul:** mengukur berapa banyak pembeli yang kembali, dan menemukan penyebabnya kalau angkanya berubah.

Penjualan toko ini naik terus. Pembeli barunya juga bertambah tiap bulan. Dari dua grafik itu semuanya tampak baik. Padahal sejak Maret 2026 ada yang bocor, dan kebocorannya tidak kelihatan di grafik penjualan mana pun.

## Kenapa jumlah pelanggan aktif bisa menipu

Misalkan ember dengan lubang di bawahnya. Selama air yang masuk makin deras, permukaannya tetap naik, dan tidak ada yang sadar lubangnya membesar. Pembeli baru adalah air yang masuk. Retensi adalah ukuran lubangnya.

Cara melihat lubangnya: kumpulkan orang yang mulai di bulan yang sama, lalu ikuti **kelompok itu saja**. Kelompok seperti ini disebut **kohort**.

## Tabel kohort

Tiap baris satu kohort. Tiap kolom menunjukkan berapa persen dari mereka yang membeli lagi pada bulan ke-1, ke-2, dan seterusnya.

[[tabel KOHORT.loc['Jan 2026':'Agt 2026'] | 0,0,0,0]]

Cara membacanya ada tiga:

- **Ke kanan:** seberapa cepat sebuah kohort menyusut.
- **Ke bawah:** apakah kohort yang lebih baru lebih baik daripada yang lama, pada umur yang sama.
- **Miring:** sel pada diagonal yang sama terjadi di bulan kalender yang sama. Kalau satu diagonal turun semua, penyebabnya kejadian di bulan itu, misalnya barang kosong.

Bacalah kolom Bulan ke-1 dari atas ke bawah. Januari {{=KOHORT.loc['Jan 2026','Bulan ke-1']|0}}%, Februari {{=KOHORT.loc['Feb 2026','Bulan ke-1']|0}}%. Sejak Maret, hampir semuanya di bawah 20%.

## Satu angka yang lebih mudah dibicarakan

Tabel kohort bagus untuk analis, terlalu ramai untuk rapat. Ringkas jadi **pembelian ulang 90 hari**: dari pembeli baru bulan ini, berapa persen yang membeli lagi dalam 90 hari.

[[garis Pembeli yang kembali dalam 90 hari, menurut bulan pembelian pertama (%) | pd.DataFrame({'Semua pembeli':[U90(m) for m in BLN90]}, index=[x[:3] for x in NM90]) | 0 | September 2025 sampai Agustus 2026. Bulan berikutnya belum genap 90 hari, jadi sengaja tidak digambar.]]

Kalimat terakhir di keterangan grafik itu penting. Pembeli Oktober 2026 baru punya waktu sekitar 45 hari. Kalau tetap digambar, garisnya akan terlihat terjun bebas padahal waktunya saja yang belum cukup.

```sql run toko
WITH urut AS (
  SELECT pelanggan_id, waktu,
         ROW_NUMBER() OVER (PARTITION BY pelanggan_id
                            ORDER BY waktu, pesanan_id) AS ke
  FROM pesanan WHERE status = 'Selesai'
), dua AS (
  SELECT a.pelanggan_id, a.waktu AS pertama, b.waktu AS kedua
  FROM urut a
  LEFT JOIN urut b ON b.pelanggan_id = a.pelanggan_id AND b.ke = 2
  WHERE a.ke = 1
)
SELECT SUBSTR(pertama, 1, 7) AS bulan, COUNT(*) AS pembeli_baru,
       ROUND(100.0 * SUM(JULIANDAY(kedua) - JULIANDAY(pertama) < 90)
             / COUNT(*), 1) AS ulang_90
FROM dua
WHERE pertama < '2026-09-01'
GROUP BY bulan ORDER BY bulan;
```

## Mencari penyebabnya

Pembelian ulang turun dari sekitar 43% ke 36%. Ada dua kemungkinan yang harus dipisahkan lebih dulu:

1. Orangnya sama, tapi **perilakunya** berubah. Misalnya barangnya makin jelek.
2. Perilakunya sama, tapi **campuran orangnya** berubah.

Caranya: pecah menurut ciri yang diketahui sejak hari pertama. Di toko ini, salah satunya kode promo pembeli baru, `BARU50`.

[[tabel PROMO90 | 0,0,0]]

Bacalah baris pertama dan kedua. Orang tanpa promo tetap kembali sekitar {{=PROMO90.iloc[0,1]|0}} sampai {{=PROMO90.iloc[0,0]|0}}%. Orang dengan promo tetap kembali sekitar {{=PROMO90.iloc[1,1]|0}}%. **Di dalam tiap kelompok, hampir tidak ada yang berubah.** Yang berubah adalah baris ketiga: porsi pembeli yang datang dengan promo naik dari {{=PROMO90.iloc[2,0]|0}}% jadi {{=PROMO90.iloc[2,1]|0}}%.

Jadi kesimpulannya bukan "pelanggan kita makin tidak setia". Kesimpulannya "kita makin banyak membeli pelanggan yang datang demi potongan".

## Apa yang diputuskan dengan temuan ini

Pembeli dengan promo tidak otomatis rugi. Hitung nilainya, seperti di MK-03: dalam 90 hari pertama, laba kotor satu pembeli tanpa promo Rp{{=KH[~KH.promo].laba.mean()|0}}, dengan promo Rp{{=KH[KH.promo].laba.mean()|0}}. Selisih Rp{{=KH[~KH.promo].laba.mean()-KH[KH.promo].laba.mean()|0}} itu harus lebih kecil daripada penghematan biaya iklannya, supaya promonya masuk akal.

Promonya hampir seluruhnya dipakai pembeli dari Meta dan TikTok. Jadi pertanyaan berikutnya jelas: apakah kedua kanal itu masih menghasilkan pembeli kalau promonya dihentikan? Itu dijawab dengan percobaan, bukan dengan perdebatan. Caranya di MK-06.

> Data ini menunjukkan bahwa orang yang memakai promo lebih jarang kembali. Data ini **tidak** membuktikan bahwa promo membuat orang jadi jarang kembali. Bisa jadi mereka memang pemburu diskon sejak awal.

## Membaik sungguhan atau kebetulan

Kohort bulan September 2025 ulangnya {{=U90('2025-09')|1}}%, Oktober {{=U90('2025-10')|1}}%. Apakah itu penurunan? Tiap kohort berisi sekitar 590 orang. Dengan ukuran segitu, angka 43% bisa bergeser sekitar 4 poin ke atas atau ke bawah hanya karena kebetulan. Jadi selisih dua poin belum berarti apa-apa.

Dari 43% ke 36% dengan ribuan orang di tiap sisi jelas bukan kebetulan. Cara menghitungnya ada di ST-03.

## Kesalahan yang paling sering

- Mencampur kohort yang umurnya belum cukup.
- Menghitung retensi dengan membagi pembeli bulan ini dengan pembeli bulan lalu. Pembeli baru ikut terhitung, dan angkanya bisa di atas 100%.
- Berhenti di kalimat "retensi turun" tanpa memecahnya.
- Menyamakan retensi langganan dan retensi toko. Pelanggan langganan jelas kapan berhentinya. Pembeli toko tidak pernah berpamitan, jadi kamu yang harus menentukan batas waktunya.

## Latihan

:::soal 5.1 angka
Hitung untuk pembeli yang pembelian pertamanya di **Mei 2026** (tabel `pesanan`, status Selesai).

? Banyak pembeli baru | angka:0 | baru('2026-05-01','2026-05-31') | orang
? Membeli lagi dalam 30 hari | angka:1~0.2 | ulang('2026-05-01','2026-05-31',30) | %
? Membeli lagi dalam 90 hari | angka:1~0.2 | ulang('2026-05-01','2026-05-31',90) | %
---
{{0}} orang, {{1}}% kembali dalam 30 hari dan {{2}}% dalam 90 hari. Separuh lebih dari pembelian kedua terjadi di bulan pertama, jadi di situlah waktu terbaik untuk mengingatkan.
:::

:::soal 5.2 toko
Bandingkan pembeli dengan dan tanpa promo. Dari tabel `pelanggan`, tampilkan `promo` (isi `'BARU50'` atau `'Tanpa promo'`), banyak pendaftar sebagai `pendaftar`, dan persennya yang mendaftar sejak 1 Maret 2026 sebagai `persen_baru` (satu desimal). Urutkan menurut `promo`.
---
SELECT COALESCE(kode_promo, 'Tanpa promo') AS promo,
       COUNT(*) AS pendaftar,
       ROUND(100.0 * SUM(tgl_daftar >= '2026-03-01') / COUNT(*), 1) AS persen_baru
FROM pelanggan
GROUP BY promo
ORDER BY promo;
:::

:::soal 5.3 angka
Sebuah aplikasi langganan punya 2.000 pelanggan di awal bulan. Selama bulan itu 90 berhenti dan 240 mendaftar baru.

? Tingkat berhenti bulan itu | angka:1 | 100*90/2000 | %
? Pelanggan di akhir bulan | angka:0 | 2000-90+240 | orang
? Kalau tingkat berhentinya tetap, sisa dari 2.000 orang itu setelah 12 bulan | angka:0~2 | 2000*(1-.045)**12 | orang
---
{{0}}% per bulan terdengar kecil. Tapi setelah setahun hanya {{2}} orang yang tersisa dari 2.000. Pendaftar baru menutupinya di grafik, sampai suatu saat pendaftarannya melambat.
:::

:::soal 5.4 teks
Tim produk meluncurkan program poin pada bulan Juli, dan pembelian ulang kohort Agustus naik dari 34% ke 37%. Mereka menyimpulkan programnya berhasil. Apa yang kamu tanyakan?
---
Tiga pertanyaan:

1. **Kebetulan atau bukan?** Dengan sekitar 690 orang per kohort, selisih 3 poin masih mungkin terjadi tanpa sebab.
2. **Campurannya sama?** Periksa porsi pembeli berpromo di kedua bulan. Di data ini, porsi promonya memang sedikit lebih rendah di Agustus, dan itu saja sudah menaikkan angka gabungannya.
3. **Ada pembandingnya?** Kalau program poin hanya diberikan ke sebagian orang secara acak, bandingkan kedua kelompok itu. Kalau diberikan ke semua orang, kesimpulan paling jujur adalah "naik setelah program diluncurkan", bukan "naik karena program".
:::
