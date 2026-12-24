judul: Ongkir luar Jawa
tingkat: Intermediate
jam: 4 sampai 6 jam
alat: SQL, Excel, atau Python
ringkas: Ongkir naik mulai 1 September. Ukur apa akibatnya, dan pisahkan dari hal lain yang juga berubah di bulan itu.
dari: Bu Ratna, direktur
=== PESAN
Mulai 1 September ongkir luar Jawa saya naikkan, karena selama ini kita nombok. Kata Mbak Sinta banyak yang protes, tapi kata Dimas pesanannya masih naik.

Jadi keputusan saya kemarin itu benar atau salah? Kalau salah, saya kembalikan minggu ini.
=== SERAHKAN
- Satu halaman yang menjawab: dampaknya sebesar apa, dan sebaiknya dikembalikan, dipertahankan, atau diubah.
- Tabel perbandingan sebelum dan sesudah, untuk wilayah yang kena dan yang tidak kena.
- Dua pilihan selain "kembalikan" dan "pertahankan", masing-masing dengan kira-kira biayanya.
=== DATA
`pesanan` (kolom `ongkir` dan `status`), `pelanggan`, dan `kota` (kolom `wilayah`). Luar Jawa berarti semua wilayah selain Jawa.

**Sebelum** berarti 1 Juni sampai 31 Agustus 2026, **sesudah** berarti 1 September sampai 30 November 2026. Tingkat pembatalan dihitung dari semua pesanan di periode itu.
=== ANGKA
? Kenaikan rata-rata ongkir per pesanan luar Jawa, sebelum ke sesudah | angka:1 | 100*(ongkir(True,'2026-09-01','2026-11-30')/ongkir(True,'2026-06-01','2026-08-31')-1) | %
? Tingkat pembatalan luar Jawa, sebelum | angka:1 | batal(True,'2026-06-01','2026-08-31') | %
? Tingkat pembatalan luar Jawa, sesudah | angka:1 | batal(True,'2026-09-01','2026-11-30') | %
? Tingkat pembatalan **Jawa**, sesudah | angka:1 | batal(False,'2026-09-01','2026-11-30') | %
? Kenaikan pembatalan luar Jawa setelah dikurangi perubahan di Jawa | angka:1 | (batal(True,'2026-09-01','2026-11-30')-batal(True,'2026-06-01','2026-08-31'))-(batal(False,'2026-09-01','2026-11-30')-batal(False,'2026-06-01','2026-08-31')) | poin
? Nilai barang dari pesanan luar Jawa yang dibatalkan, sesudah | angka:1 | rentang(PS,'2026-09-01','2026-11-30').query("wilayah!='Jawa' and status=='Dibatalkan'").nilai.sum()/1e6 | juta rupiah
=== PETUNJUK
Jumlah pesanan bisa naik karena banyak hal: 9.9, 10.10, 11.11, pelanggan baru. Cari ukuran yang langsung terkena ongkir.
---
Jawa tidak kena kenaikan ini, jadi bisa jadi pembanding. Kalau Jawa juga berubah, kurangi dulu perubahannya. Cara ini disebut beda dari beda.
---
Hitung dua sisi: tambahan ongkir yang diterima dari pesanan yang jadi, dan laba yang hilang dari pesanan yang batal karena kenaikan itu.
=== RUBRIK
Memilih tingkat pembatalan, dan menjelaskan kenapa bukan jumlah pesanan.
Memakai Jawa sebagai pembanding, dan menuliskan hitungannya.
Menghitung untung dan ruginya dalam rupiah, bukan hanya persen.
Menyebut bahwa sebagian pembatalan akan terjadi juga tanpa kenaikan.
Memeriksa apakah dampaknya sama di Sumatera, Kalimantan, Sulawesi, dan Bali.
Memberi dua pilihan lain dengan biaya kasarnya.
Menyebut orang yang tidak jadi memesan sama sekali, karena mereka tidak tercatat di data ini.
Jawabannya tidak menyalahkan Bu Ratna, dan tetap jelas.
=== CONTOH
**Tambahan ongkirnya lebih kecil daripada laba yang hilang. Dari tiap 100 pesanan luar Jawa, sekitar 12 lagi yang batal. Jangan sekadar dikembalikan, ubah bentuknya.**

| Tingkat pembatalan | Sebelum | Sesudah | Perubahan |
|---|---|---|---|
| Luar Jawa | {{1}}% | {{2}}% | {{=batal(True,'2026-09-01','2026-11-30')-batal(True,'2026-06-01','2026-08-31')|1}} poin |
| Jawa | {{=batal(False,'2026-06-01','2026-08-31')|1}}% | {{3}}% | {{=batal(False,'2026-09-01','2026-11-30')-batal(False,'2026-06-01','2026-08-31')|1}} poin |
| **Karena ongkir** | | | **{{4}} poin** |

[[garis Pembatalan luar Jawa melonjak sejak September (persen pesanan) | pd.DataFrame({'Luar Jawa':[batal(True,f'2026-{m:02d}-01',f'2026-{m:02d}-{d}') for m,d in ((5,31),(6,30),(7,31),(8,31),(9,30),(10,31),(11,30))],'Jawa':[batal(False,f'2026-{m:02d}-01',f'2026-{m:02d}-{d}') for m,d in ((5,31),(6,30),(7,31),(8,31),(9,30),(10,31),(11,30))]}, index=['Mei','Jun','Jul','Agt','Sep','Okt','Nov']) | 0 | Ongkir hanya naik di luar Jawa, jadi Jawa bisa jadi pembanding.]]

**Hitungan tiga bulan:**

- Tambahan ongkir dari pesanan luar Jawa yang Selesai: sekitar Rp{{=OT['tambah']/1e6|1}} juta.
- Pesanan batal karena kenaikan: sekitar {{=OT['batal']|0}}, dengan laba kotor sekitar Rp{{=OT['hilang']/1e6|1}} juta.

Jadi dari sisi uang, keputusannya {{=OT['kata']}} selama tiga bulan ini, walaupun selisihnya tipis. Hitungan ini juga belum memuat orang yang melihat ongkirnya lalu tidak jadi memesan, atau pembelian berikutnya dari pelanggan yang kecewa.

**Dua pilihan yang patut diuji:**

1. Ongkir lama untuk belanja di atas Rp300 ribu. Orang terdorong menambah isi keranjang.
2. Tampilkan ongkir di halaman produk, bukan di akhir. Biayanya hampir nol, dan pembatalan karena kaget akan berkurang.

Jalankan keduanya selama empat minggu di dua wilayah yang berbeda, lalu bandingkan.

#### Yang sering menjebak

- **"Pesanannya masih naik, jadi aman."** Pesanan Jawa juga naik karena 10.10 dan 11.11. Tanpa kenaikan ongkir, luar Jawa bisa naik lebih banyak.
- **Rata-rata ongkir seluruh toko.** Jawa lebih banyak, jadi rata-ratanya hanya bergerak sedikit.
- **Mengira semua pembatalan akibat ongkir.** Sebelum September pun sudah ada sekitar 4 dari 100.
