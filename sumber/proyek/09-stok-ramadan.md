judul: Stok Ramadan 2027
tingkat: Senior
jam: 6 sampai 9 jam
alat: Excel atau Python
ringkas: Ramadan maju lagi tahun depan. Ramalkan kebutuhan stoknya, dan jujur soal seberapa jauh ramalanmu bisa meleset.
dari: Pak Hadi, kepala gudang
=== PESAN
Tahun ini saya kelabakan, mukena hampir habis di minggu ketiga puasa. Tahun depan saya tidak mau begitu lagi, dan pemasok minta kepastian paling lambat akhir Desember.

Saya sudah hitung sendiri: Maret kemarin paling ramai, jadi Maret depan saya siapkan stok dua kali lipat. Sudah betul, kan?
=== SERAHKAN
- Jawaban untuk Pak Hadi: bulan apa yang harus disiapkan, dan kenapa rencananya perlu diubah.
- Perkiraan jumlah mukena yang dibutuhkan selama Ramadan 2027, berupa **rentang**, dengan asumsinya.
- Tanggal terakhir untuk memesan, kalau pemasok butuh 30 hari.
=== DATA
`pesanan` berstatus **Selesai**, `item_pesanan`, dan `produk`. Tanggal Ramadan yang dipakai di proyek ini:

| Tahun | Ramadan |
|---|---|
| 2025 | 1 sampai 30 Maret 2025 |
| 2026 | 19 Februari sampai 20 Maret 2026 |
| 2027 | sekitar 8 Februari sampai 9 Maret 2027, bisa bergeser sehari |

Kesalahan ramalan (MAPE) di angka kunci adalah rata-rata dari selisih mutlak dibagi penjualan sebenarnya, untuk Juni sampai November 2026.
=== ANGKA
? Rata-rata penjualan per hari selama Ramadan 2026 | angka:1 | jual('2026-02-19','2026-03-20')/30e6 | juta rupiah
? Kenaikannya dibanding 30 hari sebelum Ramadan (20 Januari sampai 18 Februari) | angka:1 | 100*(jual('2026-02-19','2026-03-20')/jual('2026-01-20','2026-02-18')-1) | %
? Porsi kategori Pakaian selama Ramadan 2026 | angka:1 | porsi('2026-02-19','2026-03-20','Pakaian') | %
? Mukena bepergian yang terjual selama Ramadan 2026 | angka:0 | int(rentang(OK_[OK_.produk=='Mukena bepergian'],'2026-02-19','2026-03-20').jumlah.sum()) | buah
? MAPE kalau meramal "sama dengan bulan yang sama tahun lalu" | angka:1 | mape_toko(12) | %
? Berapa hari Ramadan 2027 yang jatuh di bulan Februari | angka:0 | 21 | hari
=== PETUNJUK
Ramadan maju sekitar sebelas hari tiap tahun. Kalau bulannya yang kamu bandingkan, puncaknya terlihat pindah-pindah. Kalau Ramadannya yang kamu bandingkan, polanya jadi jelas.
---
Pisahkan dua hal: seberapa besar lonjakan Ramadan dibanding hari biasa, dan seberapa besar tokonya tumbuh dalam setahun. Kalikan keduanya untuk tahun depan.
---
Pertumbuhan tokonya melambat. Hitung pertumbuhan tiga bulan terakhir dibanding tahun lalu, jangan memakai pertumbuhan awal 2026.
=== RUBRIK
Menunjukkan bahwa puncaknya mengikuti Ramadan, bukan bulan Maret.
Ramalannya berupa rentang, dengan batas bawah dan atas yang ada alasannya.
Asumsi pertumbuhan ditulis, dan diambil dari data terbaru.
Menguji cara ramalnya di data lama sebelum dipakai.
Menyebut bahwa hanya ada dua Ramadan di data, jadi keyakinannya terbatas.
Menghitung mundur tanggal pemesanan dengan benar.
Memikirkan akibat dua arah: kehabisan stok, dan sisa stok setelah Lebaran.
Membandingkan perkiraannya dengan penjualan mukena di bulan biasa, supaya sisa stoknya terbayang.
=== CONTOH
**Puncaknya Februari, bukan Maret. Siapkan 130 sampai 170 mukena, dan pesan paling lambat 8 Januari.**

Ramadan 2027 diperkirakan mulai 8 Februari, jadi {{5}} dari 30 harinya ada di bulan Februari. Kalau stoknya baru datang di bulan Maret, sebagian besar pembeli sudah lewat.

[[garis Penjualan per hari dihitung dari awal Ramadan (juta rupiah) | pd.DataFrame({'2026':[jual(str((T('2026-02-19')+pd.Timedelta(days=7*i)).date()),str((T('2026-02-19')+pd.Timedelta(days=7*i+6)).date()))/7e6 for i in range(-4,7)],'2025':[jual(str((T('2025-03-01')+pd.Timedelta(days=7*i)).date()),str((T('2025-03-01')+pd.Timedelta(days=7*i+6)).date()))/7e6 for i in range(-4,7)]}, index=['-4','-3','-2','-1','1','2','3','4','5','6','7']) | 0 | Angka di bawah adalah minggu ke berapa sejak Ramadan mulai. Bentuk kedua tahun itu mirip walaupun bulannya berbeda.]]

**Yang berubah selama Ramadan:** penjualan harian naik {{1}} persen, dan porsi Pakaian naik dari {{=porsi('2026-04-01','2026-05-31','Pakaian')|0}} persen di hari biasa jadi {{2}} persen.

**Perkiraan mukena:**

- Ramadan 2026 terjual {{3}} buah, naik dari {{=int(rentang(OK_[OK_.produk=='Mukena bepergian'],'2025-03-01','2025-03-30').jumlah.sum())|0}} di 2025.
- Toko tumbuh {{=100*(jual('2026-09-01','2026-11-30')/jual('2025-09-01','2025-11-30')-1)|0}} persen untuk tiga bulan terakhir, jauh lebih pelan dari awal tahun. Sebagian karena tiga produk dapur kosong sampai Oktober.
- Batas bawah: {{3}} x 1,15 = sekitar 130. Batas atas: {{3}} x 1,45 = sekitar 170, kalau pertumbuhannya kembali secepat Juni dan Juli.

**Tanggal:** barang harus ada seminggu sebelum Ramadan, 1 Februari. Dikurangi 30 hari jadi 2 Januari. Paling lambat, dengan barang datang tepat saat Ramadan mulai: 9 Januari, jadi tulis 8 Januari di kalender.

**Batas keyakinannya:** datanya hanya memuat dua Ramadan, dan tahun pertama toko masih kecil. Minta pemasok mengirim dua tahap: 130 di akhir Januari, sisanya setelah melihat penjualan minggu pertama.

#### Yang sering menjebak

- **Meramal Februari 2027 dari Februari 2026.** Tahun ini Ramadan baru mulai tanggal 19, jadi Februari kemarin belum menunjukkan puncaknya.
- **Cara "sama dengan tahun lalu" meleset {{4}} persen** untuk toko yang masih tumbuh. Cara "sama dengan bulan sebelumnya" hanya {{=mape_toko(1)|1}} persen, tapi cara itu tidak akan pernah melihat Ramadan datang.
- **Memakai pertumbuhan 100 persen** dari awal 2026. Toko yang baru buka memang tumbuh cepat, dan itu tidak berulang.
