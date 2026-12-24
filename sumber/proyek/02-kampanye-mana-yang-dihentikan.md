judul: Kampanye mana yang dihentikan
tingkat: Junior
jam: 4 sampai 6 jam
alat: Excel atau SQL
ringkas: Anggaran iklan tahun depan dipotong. Tentukan kampanye mana yang dikurangi, dan jelaskan lonjakan klik di bulan Mei.
dari: Dimas, kepala pemasaran
=== PESAN
Direksi minta anggaran iklan 2027 dipotong 20 persen. Saya tidak mau asal potong rata, jadi tolong lihat kampanye mana yang memang tidak menghasilkan.

Oh ya, bulan Mei Katalog dinamis kliknya meledak, sampai seribu sehari. Saya mau pamerkan itu di laporan tahunan. Tolong siapkan grafiknya sekalian.
=== SERAHKAN
- Tabel delapan kampanye: biaya, pendapatan, ROAS, dan keputusanmu (tambah, pertahankan, kurangi, hentikan).
- Rencana pemotongan 20 persen dalam rupiah, diambil dari kampanye mana saja.
- Dua atau tiga kalimat untuk Dimas tentang klik bulan Mei, sebelum ia memamerkannya.
=== DATA
`iklan_harian` untuk iklannya, dan `item_pesanan` dengan `produk` untuk mencari margin toko. `pendapatan` di tabel iklan adalah nilai penjualan yang dicatat platform iklannya, bukan laba.

Semua angka di proyek ini memakai data **2026**, 1 Januari sampai 30 November.
=== ANGKA
? ROAS kampanye Video pendek (pendapatan dibagi biaya) | angka:2 | ROAS['Video pendek'] | kali
? Margin kotor toko: laba kotor dibagi penjualan Selesai | angka:1 | 100*MG26 | %
? ROAS paling kecil supaya iklannya impas menurut margin itu | angka:2 | 1/MG26 | kali
? Banyaknya kampanye yang ROAS-nya di bawah titik impas | angka:0 | int((ROAS<1/MG26).sum()) | dari 8
? Biaya Katalog dinamis selama klik yang aneh, 4 sampai 17 Mei | angka:1 | KDM.biaya.sum()/1e6 | juta rupiah
? Dari 100 klik pada dua minggu itu, berapa yang jadi pesanan | angka:2 | 100*KDM.pesanan.sum()/KDM.klik.sum() | %
=== PETUNJUK
ROAS 2 terdengar untung, padahal belum tentu. Kalau dari penjualan Rp100 kamu hanya mendapat laba kotor Rp42, berapa penjualan yang dibutuhkan untuk menutup iklan Rp100?
---
Margin kotor = (nilai penjualan - jumlah x harga_modal) / nilai penjualan, untuk semua barang di pesanan Selesai. Titik impas ROAS adalah 1 dibagi margin itu.
---
Untuk bulan Mei, jangan hanya melihat klik. Bandingkan klik, biaya, dan pesanan per hari sebelum, selama, dan sesudah lonjakan.
=== RUBRIK
Titik impas dihitung dari margin toko sendiri, bukan dari patokan di internet.
Tiap kampanye punya keputusan, dan alasannya berbeda-beda sesuai angkanya.
Pemotongan 20 persen ditulis dalam rupiah dan jumlahnya cocok.
Menjelaskan bahwa klik bulan Mei hampir tidak menghasilkan pesanan, dan menyarankan tidak dipamerkan.
Menyarankan langkah untuk klik palsu: laporkan ke platform dan minta pengembalian biaya.
Menyebut bahwa ROAS hanya menghitung pesanan pertama yang tercatat, bukan pembelian ulang.
Mempertanyakan Pencarian merek: sebagian orang itu mungkin tetap datang tanpa iklan.
Keputusannya bisa dibatalkan, misalnya dikurangi bertahap sambil dipantau dua minggu.
=== CONTOH
**Lima dari delapan kampanye belum menutup biayanya sendiri.** Dengan margin kotor {{1}} persen, iklan baru impas kalau tiap Rp1 menghasilkan penjualan Rp{{2}}.

[[batang ROAS 2026 per kampanye, titik impas 2,39 | ROAS.sort_values() | 2 | Video pendek;Ulasan rumah tangga;Video diskon;Katalog dinamis;Pencarian produk | Yang berwarna terang masih di bawah titik impas.]]

Anggaran 2026 sampai November Rp{{=IKS.biaya.sum()/1e6|0}} juta, jadi 20 persennya Rp{{=IKS.biaya.sum()*.2/1e6|0}} juta. Usulannya:

| Kampanye | Keputusan | Alasan |
|---|---|---|
| Video pendek | hentikan | ROAS {{0}}, paling jauh dari impas, dan terus melemah. Hemat Rp{{=IKS.biaya['Video pendek']/1e6|0}} juta |
| Ulasan rumah tangga | kurangi separuh | ROAS {{=ROAS['Ulasan rumah tangga']|2}}. Hemat Rp{{=IKS.biaya['Ulasan rumah tangga']/2e6|0}} juta |
| Video diskon, Katalog, Pencarian produk | pertahankan, perbaiki | sekitar 2,0. Kurang sedikit dari impas, sebelum pembelian ulang dihitung |
| Siaran langsung | pertahankan | {{=ROAS['Siaran langsung']|2}}, sudah impas |
| Pencarian merek, Buletin | pertahankan | {{=ROAS['Pencarian merek']|1}} dan {{=ROAS['Buletin mingguan']|1}}, tapi uji dulu apakah orangnya tetap datang tanpa iklan |

**Tentang klik bulan Mei, jangan dipamerkan.** Dari 4 sampai 17 Mei ada {{=KDM.klik.sum()|0}} klik, dan hanya {{=KDM.pesanan.sum()|0}} yang jadi pesanan. Itu {{5}} persen, padahal hari lain {{=100*KDN.pesanan.sum()/KDN.klik.sum()|1}} persen. Kemungkinan besar kliknya palsu. Biaya dua minggu itu Rp{{4}} juta, sekitar dua kali lipat biasanya. Laporkan ke platformnya dan minta sebagian biayanya kembali.

#### Yang sering menjebak

- **Membandingkan ROAS dengan 1.** ROAS 1 berarti penjualannya sama dengan iklannya, dan itu rugi, karena barangnya juga harus dibeli.
- **Menilai Katalog dinamis dengan dua minggu anehnya ikut terhitung.** Tanpa itu ROAS-nya {{=KDN.pendapatan.sum()/KDN.biaya.sum()|2}}, sedikit lebih baik.
- **Buletin punya ROAS tertinggi**, tapi biayanya hanya Rp{{=IKS.biaya['Buletin mingguan']/1e6|1}} juta. Menambah anggarannya sepuluh kali tidak akan menghasilkan sepuluh kali lipat.
