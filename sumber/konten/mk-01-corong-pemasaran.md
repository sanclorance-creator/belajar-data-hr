<!--
judul: Corong pemasaran
ringkas: Mengikuti orang dari melihat iklan sampai membayar, dan menemukan tahap yang paling bocor.
-->
# Corong pemasaran

**Tujuan modul:** membaca angka iklan sebagai satu perjalanan, bukan sebagai enam angka yang berdiri sendiri.

Mulai dari satu pertanyaan yang sering muncul: "Iklan kita di TikTok ditonton jutaan orang, kenapa pesanannya segitu saja?" Jawabannya tidak ada di jumlah penonton. Jawabannya ada di berapa banyak orang yang bertahan di tiap langkah sesudahnya.

## Lima langkah, empat perbandingan

Tiap iklan melewati urutan yang sama: tampil, diklik, dibuka, dimasukkan keranjang, dibayar. Yang dihitung adalah perbandingan antarlangkahnya.

| Ukuran | Rumus | Pertanyaan yang dijawab |
|---|---|---|
| CTR | klik ÷ tayang | Apakah iklannya menarik untuk orang yang melihatnya? |
| CPC | biaya ÷ klik | Berapa harga satu pengunjung? |
| Conversion rate | pesanan ÷ klik | Dari yang datang, berapa yang membeli? |
| CPA | biaya ÷ pesanan | Berapa biaya untuk satu pesanan? |

Keempatnya saling terkait: CPA selalu sama dengan CPC dibagi conversion rate. Kalau CPA naik, penyebabnya hanya dua: pengunjungnya lebih mahal, atau yang datang lebih jarang membeli.

## Menghitungnya dari data mentah

Tabel `iklan_harian` berisi satu baris untuk tiap kampanye tiap hari. Jalankan query ini, lalu coba ganti tahunnya.

```sql run toko
SELECT kanal,
       SUM(tayang) AS tayang,
       SUM(klik) AS klik,
       SUM(pesanan) AS pesanan,
       ROUND(100.0 * SUM(klik) / SUM(tayang), 2) AS ctr,
       ROUND(1.0 * SUM(biaya) / SUM(klik)) AS cpc,
       ROUND(100.0 * SUM(pesanan) / SUM(klik), 2) AS konversi,
       ROUND(1.0 * SUM(biaya) / SUM(pesanan)) AS cpa
FROM iklan_harian
WHERE tanggal >= '2026-01-01'
GROUP BY kanal
ORDER BY cpa;
```

Baca tiap baris dari kiri ke kanan. TikTok paling banyak tayang dan kliknya murah, hanya Rp{{=iks(ikl('2026-01',Kanal='TikTok')).CPC[0]|0}}. Tapi dari 1.000 orang yang mengklik, hanya {{=10*iks(ikl('2026-01',Kanal='TikTok')).KONV[0]|0}} yang membeli. Google kliknya hampir tiga kali lebih mahal, dan yang membeli {{=10*iks(ikl('2026-01',Kanal='Google')).KONV[0]|0}} orang per 1.000 klik. Akhirnya biaya per pesanan Google malah kurang dari separuh TikTok.

[[batang Biaya untuk mendapat satu pesanan, 2026 (ribu rupiah) | (iks(ikl('2026-01'),'Kanal').CPA/1e3).sort_values() | 0 | TikTok | Klik termurah kedua, tapi salah satu pesanan termahal.]]

Di Excel hasilnya sama. Buka sheet **Iklan**, buat PivotTable dengan `Kanal` di Rows, lalu tambahkan **Calculated Field** bernama `CPA` dengan rumus `=Biaya/Pesanan`.

> Rasio harus dihitung dari jumlahnya, bukan dirata-ratakan. Rata-rata CTR harian memberi bobot yang sama untuk hari yang tayang 500 kali dan 50.000 kali.

## Kenapa TikTok ramai tapi sepi pembeli

Ini bukan berarti TikTok jelek. Orang yang mengetik "panci anti lengket" di Google sudah berniat membeli. Orang yang sedang menonton video tidak. Jadi dua kanal itu mengerjakan tugas yang berbeda:

- **Menangkap niat:** Google pencarian, email ke pelanggan lama. Konversinya tinggi, jangkauannya terbatas.
- **Menciptakan niat:** TikTok, video, influencer. Konversi langsungnya rendah, tapi sebagian penontonnya kembali beberapa hari kemudian lewat pencarian.

Membandingkan keduanya hanya dengan conversion rate sama seperti menilai penyerang dan kiper dari jumlah gol. Cara mengukur sumbangan yang tidak langsung ada di MK-06.

## Bocornya di mana

Setelah iklan diklik, corongnya pindah ke dalam toko. Tabel `sesi` mencatat 60.000 kunjungan Oktober dan November 2026.

```sql run toko
SELECT perangkat,
       COUNT(*) AS kunjungan,
       ROUND(100.0 * SUM(lihat_produk) / COUNT(*), 1) AS lihat_produk,
       ROUND(100.0 * SUM(keranjang) / SUM(lihat_produk), 1) AS lalu_keranjang,
       ROUND(100.0 * SUM(checkout) / SUM(keranjang), 1) AS lalu_checkout,
       ROUND(100.0 * SUM(bayar) / SUM(checkout), 1) AS lalu_bayar
FROM sesi
GROUP BY perangkat;
```

Tiap kolom dibagi **langkah sebelumnya**, bukan dibagi kunjungan. Dengan begitu kelihatan langkah mana yang lebih buruk di HP daripada di laptop. Melihat produk dan memasukkan ke keranjang nyaris sama. Bedanya muncul di dua langkah terakhir: di HP hanya {{=100*SESI[SESI.perangkat=='HP'].bayar.sum()/SESI[SESI.perangkat=='HP'].checkout.sum()|1}}% dari yang sampai checkout akhirnya membayar, di laptop {{=100*SESI[SESI.perangkat=='Laptop'].bayar.sum()/SESI[SESI.perangkat=='Laptop'].checkout.sum()|1}}%.

Sekarang pertanyaannya jadi jauh lebih sempit: apa yang terjadi di halaman bayar versi HP? Itu pertanyaan yang bisa dikerjakan tim produk minggu ini.

## Seberapa berharga kalau diperbaiki

Kalau orang yang memakai HP membayar sama seringnya dengan yang memakai laptop, setelah sampai checkout, tambahannya:

`4.700 checkout di HP × (67,6% − 53,7%) = sekitar {{=SESI[SESI.perangkat=='HP'].checkout.sum()*(SESI[SESI.perangkat=='Laptop'].bayar.sum()/SESI[SESI.perangkat=='Laptop'].checkout.sum()-SESI[SESI.perangkat=='HP'].bayar.sum()/SESI[SESI.perangkat=='HP'].checkout.sum())|0}} pesanan dalam dua bulan`

Kemungkinan besar tidak semuanya bisa dikejar, karena sebagian orang memang hanya melihat-lihat lewat HP. Tapi angka ini cukup untuk memutuskan apakah layak dikerjakan lebih dulu.

## Kesalahan yang paling sering

- Membandingkan CTR antarplatform. Tayangan di TikTok dan di Google dihitung dengan cara yang berbeda. Bandingkan CTR hanya di dalam satu platform.
- Merayakan klik murah. Yang membayar gaji bukan klik.
- Membagi semua langkah dengan kunjungan, lalu heran karena langkah terakhir selalu paling kecil.
- Menilai kampanye setelah dua hari. Sebagian pembeli baru membayar seminggu kemudian.

## Latihan

:::soal 1.1 angka
Pakai sheet **Iklan** atau tabel `iklan_harian`, November 2026 saja.

? CTR seluruh iklan | angka:2 | iks(ikl('2026-11')).CTR[0] | %
? CPC kampanye Pencarian merek | angka:0~2 | iks(ikl('2026-11',Kampanye='Pencarian merek')).CPC[0] | rupiah
? Conversion rate kampanye Video pendek | angka:2 | iks(ikl('2026-11',Kampanye='Video pendek')).KONV[0] | %
---
CTR {{0}}%, CPC Pencarian merek Rp{{1}}, dan konversi Video pendek {{2}}%.

Di Excel, misalnya untuk CTR: `=SUMIFS(F:F,A:A,"2026-11")/SUMIFS(E:E,A:A,"2026-11")`.
:::

:::soal 1.2 toko
Tampilkan `sumber`, banyak kunjungan sebagai `kunjungan`, dan persen kunjungan yang membayar sebagai `konversi` (dua desimal) dari tabel `sesi`. Urutkan dari konversi tertinggi.
---
SELECT sumber, COUNT(*) AS kunjungan,
       ROUND(100.0 * SUM(bayar) / COUNT(*), 2) AS konversi
FROM sesi
GROUP BY sumber
ORDER BY konversi DESC;
:::

:::soal 1.3 angka
CPC sebuah kampanye Rp1.800 dan conversion rate-nya 2,4%.

? CPA | angka:0~1 | 1800/.024 | rupiah
? CPA kalau conversion rate naik jadi 3% | angka:0~1 | 1800/.03 | rupiah
? CPC paling mahal supaya CPA tetap di bawah Rp50.000 dengan konversi 2,4% | angka:0~1 | 50000*.024 | rupiah
---
CPA = CPC ÷ konversi, jadi Rp{{0}}. Kalau konversi naik ke 3%, turun jadi Rp{{1}}. Batas CPC-nya Rp{{2}}. Memperbaiki halaman toko sering lebih murah daripada mencari klik yang lebih murah.
:::

:::soal 1.4 teks
Atasanmu berkata, "CTR kita turun dari 2,1% ke 1,9%. Ganti semua gambarnya." Apa yang kamu periksa sebelum setuju?
---
Tiga hal, menurut urutan:

1. **Campurannya.** CTR gabungan bisa turun hanya karena anggaran bergeser ke kanal yang CTR-nya memang rendah. Hitung CTR tiap kampanye. Kalau tiap kampanye stabil, gambarnya tidak bersalah.
2. **Ujungnya.** Kalau CPA dan jumlah pesanan membaik, CTR yang turun tidak perlu dikhawatirkan.
3. **Ukurannya.** Selisih 0,2 poin dari beberapa ribu tayangan bisa jadi kebetulan, dari jutaan tayangan tidak.
:::
