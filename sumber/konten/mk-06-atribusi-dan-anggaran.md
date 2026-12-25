<!--
judul: Atribusi dan anggaran
ringkas: Siapa yang berhak mengaku membawa pembeli, dan ke mana rupiah berikutnya sebaiknya pergi.
-->
# Atribusi dan anggaran

**Tujuan modul:** membagi anggaran iklan berdasarkan dampaknya, bukan berdasarkan siapa yang paling pandai mengaku.

Seseorang melihat videomu di TikTok hari Senin. Rabu ia melihat ulasan influencer. Jumat ia mengetik nama tokomu di Google, mengklik iklan paling atas, lalu membeli. Siapa yang membawa pembeli ini? Google akan mengaku. TikTok juga.

## Aturan atribusi

**Atribusi** adalah aturan untuk membagi pujian. Tidak ada aturan yang benar. Yang ada adalah aturan yang cocok untuk pertanyaan tertentu.

| Aturan | Pujian diberikan ke | Condong membela |
|---|---|---|
| Laporan platform | dirinya sendiri, kalau iklannya pernah dilihat atau diklik | platform itu sendiri |
| Klik terakhir | kanal terakhir sebelum membeli | pencarian dan email |
| Klik pertama | kanal yang pertama mengenalkan | video dan influencer |
| Merata | semua kanal, sama besar | tidak ada, tapi juga tidak menjelaskan apa-apa |

## Satu toko, tiga jawaban

Tiga aturan berikut dihitung dari toko yang sama, untuk Oktober dan November 2026. Angkanya persen dari total menurut aturan itu.

[[tabel ATRIB | 0,0,0]]

Perhatikan **Google** dan **Influencer**. Menurut laporan platform, Google membawa hampir separuh pesanan. Menurut asal pelanggannya, hanya seperempat. Influencer sebaliknya: {{=ATRIB.loc['Influencer'].iloc[0]|0}}% menurut platform, {{=ATRIB.loc['Influencer'].iloc[2]|0}}% menurut asalnya. Kalau anggaran dibagi hanya memakai kolom pertama, influencer akan dicoret, dan beberapa bulan kemudian pencarian nama toko di Google ikut turun tanpa ada yang mengerti sebabnya.

Perhatikan juga kolom pertama tidak punya baris **Langsung**. Platform tidak pernah melaporkan pembeli yang datang sendiri.

## Pertanyaan yang sebenarnya

Aturan apa pun yang dipilih, semuanya hanya menjawab "siapa yang menyentuh pembeli ini". Yang ingin diketahui pemilik uang adalah: **kalau iklannya dimatikan, berapa pesanan yang hilang?** Itu disebut dampak tambahan (*incrementality*), dan hanya bisa dijawab dengan percobaan.

Percobaan yang paling mudah untuk toko kecil adalah mematikan iklan di sebagian kota. Contoh angkanya begini:

| 4 minggu | Sebelum | Selama percobaan |
|---|---|---|
| Kota yang iklannya dimatikan | 1.240 pesanan | 1.208 pesanan |
| Kota pembanding | 1.310 pesanan | 1.336 pesanan |

Kota pembanding tumbuh {{=100*(1336/1310-1)|1}}%. Kalau iklannya tidak dimatikan, kota pertama seharusnya ikut tumbuh, jadi 1.240 × 1,0198 = {{=1240*1336/1310|0}}. Yang terjadi 1.208. Dampak sebenarnya: **{{=1240*1336/1310-1208|0}} pesanan**.

Padahal laporan platform mengaku membawa 310 pesanan di kota-kota itu. Artinya hanya {{=100*(1240*1336/1310-1208)/310|0}}% yang benar-benar tambahan. Sisanya tetap membeli tanpa iklan.

Hasilnya bisa sangat berbeda antarperusahaan. eBay pernah [mematikan iklan pencarian memakai namanya sendiri](https://www.nber.org/papers/w20171), dan hampir semua pengunjungnya tetap datang lewat hasil pencarian biasa. Saat Edmunds.com, situs yang lebih kecil, [melakukan hal serupa](https://cepr.org/voxeu/columns/experiment-estimate-effectiveness-branded-search-ads), lebih dari separuh pengunjung dari iklan itu hilang. Jadi jangan meniru kesimpulannya. Tiru percobaannya.

> Syarat percobaan kota: pilih kotanya **secara acak**, jumlahnya cukup, dan periksa dulu bahwa kedua kelompok bergerak bersama sebelum percobaan dimulai.

## Rupiah berikutnya

Setelah tahu mana yang bekerja, masih ada satu jebakan. Kampanye dengan rata-rata terbaik belum tentu yang paling layak ditambah. Yang penting adalah hasil dari **tambahan** anggarannya.

Bandingkan Juli sampai November 2025 dengan bulan yang sama di 2026:

[[tabel TAMBAH | 1,1,2,2]]

- **Pencarian merek:** tambahannya masih kembali {{=TAMBAH.loc['Pencarian merek'].iloc[3]|1}} kali lipat. Tapi ingat bagian sebelumnya: sebagian besar pembelinya mungkin tetap datang.
- **Pencarian produk:** rata-ratanya terlihat lumayan, padahal tambahannya hanya kembali {{=TAMBAH.loc['Pencarian produk'].iloc[3]|1}}. Kampanye ini sudah jenuh.
- **Video pendek:** biayanya ditambah, hasilnya malah turun. Tambahannya negatif.

Ingat ROAS impas toko ini 2,39 dari MK-02. Selain Pencarian merek, tidak ada satu pun kampanye yang tambahannya menutup modal barang dari pembelian pertama. Jadi masalahnya bukan "ke kampanye mana uangnya dipindah", melainkan "apakah uangnya masih pantas ditambahkan ke iklan".

ROAS Video pendek memang turun dari {{=iks(ikl('2025-01','2025-12',Kampanye='Video pendek')).ROAS[0]|1}} di tahun 2025 jadi {{=iks(ikl('2026-01',Kampanye='Video pendek')).ROAS[0]|1}} di 2026. Penyebab yang paling sering: videonya sama terus, dan orang yang sama sudah melihatnya berkali-kali. Langkah pertamanya mengganti videonya, bukan mengganti anggarannya.

## Menulis usulan anggaran

Usulan yang bisa disetujui dalam satu rapat berisi empat kalimat:

1. **Pindahkan apa:** Rp2 juta per bulan, dari Video pendek ke paket sapaan untuk pelanggan yang hampir hilang.
2. **Kenapa:** tambahan biaya Video pendek setahun ini tidak menambah penjualan, sedangkan {{=(SEG.seg=='Hampir hilang').sum()|0}} orang yang pernah membeli lima kali atau lebih sedang menjauh.
3. **Bagaimana kita tahu berhasil:** paketnya dikirim ke separuh dari mereka yang dipilih acak. Setelah enam minggu, bandingkan berapa persen yang membeli di kedua kelompok.
4. **Kapan dibatalkan:** kalau pembeli baru dari TikTok turun lebih dari 15%, atau kedua kelompok ternyata sama saja.

Tanpa kalimat keempat, usulan jadi janji. Dengan kalimat keempat, usulan jadi percobaan yang aman untuk disetujui.

## Kesalahan yang paling sering

- Menjumlahkan laporan semua platform lalu heran karena melebihi jumlah pesanan yang ada.
- Mengganti aturan atribusi di tengah tahun, lalu membandingkan angkanya dengan bulan sebelumnya.
- Memindahkan separuh anggaran sekaligus. Pindahkan sedikit, ukur, lalu lanjutkan.
- Menganggap perbandingan tahun lalu dengan tahun ini sebagai bukti. Itu petunjuk ke mana harus mencoba, bukan jawabannya.

## Latihan

:::soal 6.1 angka
Percobaan lain: iklan Katalog dinamis dimatikan di sebagian kota selama 4 minggu. Kota yang dimatikan turun dari 860 ke 790 pesanan. Kota pembanding dari 905 ke 896.

? Pesanan yang seharusnya terjadi tanpa percobaan | angka:0 | 860*896/905 | pesanan
? Pesanan yang hilang karena iklan mati | angka:0 | 860*896/905-790 | pesanan
? Kalau platform mengaku 140 pesanan, berapa persen yang benar-benar tambahan | angka:0~1 | 100*(860*896/905-790)/140 | %
? Biaya per pesanan tambahan, kalau biaya iklannya Rp9,8 juta | angka:0~2000 | 9.8e6/(860*896/905-790) | rupiah
---
Seharusnya {{0}}, jadi {{1}} pesanan hilang. Itu {{2}}% dari yang diakui. Biaya per pesanan tambahan Rp{{3}}. Bandingkan dengan laba kotor per pesanan sekitar Rp110.000: kampanye ini rugi.
:::

:::soal 6.2 angka
Pakai sheet **Iklan**. Bandingkan Januari sampai Mei 2025 dengan Januari sampai Mei 2026 untuk kampanye **Pencarian merek**.

? Tambahan biaya | angka:2 | (ikl('2026-01','2026-05',Kampanye='Pencarian merek').Biaya.sum()-ikl('2025-01','2025-05',Kampanye='Pencarian merek').Biaya.sum())/1e6 | juta rupiah
? Tambahan pendapatan | angka:2 | (ikl('2026-01','2026-05',Kampanye='Pencarian merek').Pendapatan.sum()-ikl('2025-01','2025-05',Kampanye='Pencarian merek').Pendapatan.sum())/1e6 | juta rupiah
? ROAS dari tambahannya | angka:2~0.05 | (ikl('2026-01','2026-05',Kampanye='Pencarian merek').Pendapatan.sum()-ikl('2025-01','2025-05',Kampanye='Pencarian merek').Pendapatan.sum())/(ikl('2026-01','2026-05',Kampanye='Pencarian merek').Biaya.sum()-ikl('2025-01','2025-05',Kampanye='Pencarian merek').Biaya.sum()) | kali
---
Tambahan biaya Rp{{0}} juta menghasilkan tambahan Rp{{1}} juta, atau {{2}} kali. Lebih rendah daripada ROAS rata-ratanya yang di atas 8, seperti biasanya: rupiah berikutnya bekerja lebih lemah daripada rupiah pertama.
:::

:::soal 6.3 toko
Dari tabel `sesi`, tampilkan `sumber`, banyak kunjungan yang membayar sebagai `pesanan`, dan porsinya dari semua kunjungan yang membayar sebagai `porsi` (persen, satu desimal). Urutkan dari porsi terbesar. Ini adalah atribusi klik terakhir.
---
SELECT sumber, SUM(bayar) AS pesanan,
       ROUND(100.0 * SUM(bayar) / (SELECT SUM(bayar) FROM sesi), 1) AS porsi
FROM sesi
GROUP BY sumber
ORDER BY porsi DESC;
:::

:::soal 6.4 teks
Manajer marketing meminta anggaran Google dinaikkan dua kali lipat karena "ROAS-nya empat, paling tinggi dari semua kanal besar". Tulis jawabanmu dalam tiga sampai empat kalimat.
---
Contoh jawaban: "ROAS Google tinggi terutama karena kampanye Pencarian merek, yaitu orang yang sudah mengetik nama toko kita. Jumlah orang seperti itu terbatas, jadi menggandakan anggaran tidak menggandakan mereka. Di Pencarian produk, tambahan anggaran setahun terakhir hanya kembali 0,4 kali. Aku usul menahan anggaran Google di angka sekarang, lalu mencoba mematikan Pencarian merek di empat kota selama empat minggu untuk tahu berapa pesanan yang benar-benar hilang."
:::
