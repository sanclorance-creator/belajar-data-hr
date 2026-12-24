judul: Diskon pelanggan baru
tingkat: Intermediate
jam: 5 sampai 8 jam
alat: SQL atau Python
ringkas: Kode BARU50 mendatangkan banyak orang. Hitung apakah mereka kembali, dan apakah subsidinya sepadan.
dari: Dimas, kepala pemasaran
=== PESAN
BARU50 sukses besar, lebih dari 1.600 pelanggan baru sampai Agustus. Tiap yang pakai kode kami subsidi Rp50.000. Tahun depan saya mau gandakan.

Bagian keuangan minta bukti kalau ini untung. Tolong buktikan ya.
=== SERAHKAN
- Jawaban untuk bagian keuangan: untung, rugi, atau belum bisa dipastikan, dengan hitungannya.
- Satu tabel kohort yang membandingkan pelanggan dengan dan tanpa kode.
- Usulan untuk tahun depan yang lebih baik daripada "gandakan" atau "hentikan".
=== DATA
`pelanggan` (kolom `kode_promo` dan `sumber_daftar`), `pesanan`, `item_pesanan`, dan `produk`. Subsidi Rp50.000 **tidak tercatat** di tabel mana pun, jadi harus kamu kurangkan sendiri.

Kohort di proyek ini: pelanggan yang pesanan pertamanya (status apa pun) antara **1 Januari dan 31 Agustus 2026**. Semua hitungan memakai 90 hari pertama sejak tanggal pesanan pertama itu. Laba kotor hanya dari pesanan Selesai.
=== ANGKA
? Banyaknya pelanggan BARU50 di kohort ini | angka:0 | int(KH.promo.sum()) | orang
? Persen pelanggan BARU50 yang memesan lagi dalam 90 hari | angka:1 | 100*KH[KH.promo].kembali.mean() | %
? Persen pelanggan **tanpa kode** yang memesan lagi dalam 90 hari | angka:1 | 100*KH[~KH.promo].kembali.mean() | %
? Laba kotor 90 hari per pelanggan BARU50, sebelum subsidi | angka:0~400 | KH[KH.promo].laba.mean() | rupiah
? Laba kotor 90 hari per pelanggan tanpa kode | angka:0~400 | KH[~KH.promo].laba.mean() | rupiah
? Persen yang kembali di antara pelanggan BARU50 dari **TikTok** saja | angka:1 | 100*KH[KH.promo&(KH.sumber=='TikTok')].kembali.mean() | %
=== PETUNJUK
Bentuk kohortnya dulu: satu baris per pelanggan, dengan tanggal pesanan pertamanya. Semua yang lain dihitung dari tabel itu.
---
Laba per pelanggan dibagi dengan **semua** orang di kohort, termasuk yang pesanannya dibatalkan. Kalau yang tidak menghasilkan dibuang, angkanya terlihat terlalu bagus.
---
Pelanggan BARU50 lebih banyak datang dari Meta dan TikTok. Bandingkan juga di dalam sumber yang sama, supaya bukan sumbernya yang sebenarnya kamu ukur.
=== RUBRIK
Kohortnya sama untuk dua kelompok: rentang tanggal yang sama dan lama pengamatan yang sama.
Subsidi Rp50.000 dikurangkan, dan hasilnya disebut per pelanggan.
Membandingkan di dalam sumber pendaftaran yang sama.
Tidak menulis "BARU50 membuat orang tidak kembali". Bisa jadi promonya menarik orang yang memang berbeda.
Menyebut pertanyaan yang paling menentukan: berapa dari mereka yang akan datang juga tanpa kode.
Usulannya berupa uji, dengan kelompok yang tidak diberi kode.
Hasilnya bisa dibaca bagian keuangan tanpa bertanya arti kohort.
Nadanya tetap menghargai kerja Dimas, walaupun jawabannya tidak sesuai harapannya.
=== CONTOH
**BARU50 masih menghasilkan laba, tapi jauh lebih kecil daripada pelanggan biasa, dan kita belum tahu berapa dari mereka yang akan datang juga tanpa kode.**

| 90 hari pertama | BARU50 | Tanpa kode |
|---|---|---|
| Pelanggan | {{0}} | {{=int((~KH.promo).sum())|0}} |
| Memesan lagi | {{1}}% | {{2}}% |
| Laba kotor per pelanggan | Rp{{3}} | Rp{{4}} |
| Setelah subsidi Rp50.000 | Rp{{=KH[KH.promo].laba.mean()-50000|0}} | Rp{{4}} |

[[batang Persen yang memesan lagi dalam 90 hari | {'Meta, BARU50':100*KH[KH.promo&(KH.sumber=='Meta')].kembali.mean(),'Meta, tanpa kode':100*KH[~KH.promo&(KH.sumber=='Meta')].kembali.mean(),'TikTok, BARU50':100*KH[KH.promo&(KH.sumber=='TikTok')].kembali.mean(),'TikTok, tanpa kode':100*KH[~KH.promo&(KH.sumber=='TikTok')].kembali.mean()} | 1 | Meta, BARU50;TikTok, BARU50 | Dari sumber yang sama pun bedanya lebih dari dua kali lipat.]]

Total subsidi sampai Agustus Rp{{=KH.promo.sum()*50000/1e6|1}} juta, dan laba kotor yang dihasilkan kelompok ini Rp{{=KH[KH.promo].laba.sum()/1e6|0}} juta. Untung atau tidaknya tergantung satu hal yang tidak ada di data: berapa dari mereka yang datang **karena** kodenya. Kalau {{=100*50000/KH[KH.promo].laba.mean()|0}} persen, subsidinya pas kembali modal. Di bawah itu, BARU50 merugi.

**Usulan:** jangan digandakan dulu. Mulai Januari, separuh pengunjung baru secara acak melihat kodenya dan separuhnya tidak, selama enam minggu. Yang dibandingkan adalah laba 90 hari per pengunjung, bukan jumlah pendaftar. Sambil menunggu, coba ganti bentuknya: Rp50.000 dibagi dua, separuh untuk pesanan pertama dan separuh untuk pesanan kedua.

#### Yang sering menjebak

- **Jumlah pendaftar sebagai ukuran sukses.** Diskon apa pun menaikkan pendaftar.
- **Lama pengamatan yang tidak sama.** Pelanggan Oktober baru punya 60 hari untuk kembali, jadi belum boleh ikut dihitung.
- **Titik impas dihitung dari penjualan.** Subsidi dibayar dari laba, jadi bandingkan dengan laba.
