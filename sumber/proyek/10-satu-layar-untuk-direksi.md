judul: Satu layar untuk direksi
tingkat: Senior
jam: 8 sampai 12 jam
alat: Power BI atau Excel
ringkas: Direksi membuka tujuh laporan tiap Senin. Ganti dengan satu layar yang bisa dibaca dalam satu menit.
dari: Bu Ratna, direktur
=== PESAN
Tiap Senin saya buka tujuh file dan tetap tidak tahu apakah minggu kemarin bagus. Saya mau satu layar saja. Kalau semuanya baik, saya tutup dan lanjut kerja. Kalau ada yang tidak baik, saya mau langsung tahu harus menelepon siapa.

Jangan yang ramai seperti yang dulu dibuat vendor. Saya tidak pernah membukanya.
=== SERAHKAN
- Satu halaman dashboard yang muat di layar laptop tanpa digulir.
- Kamus metrik: nama, rumus, sumber data, dan siapa pemiliknya, untuk setiap angka di layar.
- Percakapan uji coba dengan satu orang: apa yang ia lihat pertama kali, dan apa yang membuatnya bingung.
=== DATA
Seluruh toko-online.db. Untuk Power BI, muat file CSV dari `toko-online-mentah.zip` setelah kamu bersihkan, atau ekspor tabel dari DB Browser.

Angka kunci di bawah memakai November 2026. Pakai untuk memastikan ukuran di dashboard-mu benar sebelum mengurus tampilannya.
=== ANGKA
? Penjualan Selesai November 2026 | angka:1 | bln('2026-11')/1e6 | juta rupiah
? Perubahannya dibanding November 2025 | angka:1 | 100*(bln('2026-11')/bln('2025-11')-1) | %
? Margin kotor November 2026 | angka:1 | 100*(1-rentang(OK_,'2026-11-01','2026-11-30').eval('jumlah*harga_modal').sum()/bln('2026-11')) | %
? Tingkat pembatalan November 2026, dari semua pesanan | angka:1 | 100*(rentang(PS,'2026-11-01','2026-11-30').status=='Dibatalkan').mean() | %
? Pelanggan yang pesanan pertamanya (status apa pun) di November 2026 | angka:0 | len(rentang(PS[PS.ke==1],'2026-11-01','2026-11-30')) | orang
? ROAS semua kampanye digabung, November 2026 | angka:2 | (lambda x: x.pendapatan.sum()/x.biaya.sum())(IK[IK.t>='2026-11-01']) | kali
=== PETUNJUK
Mulai dari keputusan, bukan dari grafik. Tulis lima keputusan yang diambil Bu Ratna hari Senin, lalu pilih satu angka untuk tiap keputusan.
---
Angka tanpa pembanding tidak bisa dinilai. Tiap kartu butuh target, periode lalu, atau batas yang wajar.
---
Uji dengan orang sungguhan. Tunjukkan layarnya lima detik, tutup, lalu tanya: "Kabar toko ini baik atau buruk? Siapa yang harus ditelepon?"
=== RUBRIK
Muat di satu layar laptop tanpa digulir, dan hurufnya terbaca dari jarak duduk.
Paling banyak enam angka utama, masing-masing dengan pembanding.
Yang bermasalah terlihat dalam lima detik, tanpa harus membaca semuanya.
Tiap angka punya pemilik yang bisa ditelepon.
Paling banyak tiga grafik, dan tiap judulnya berisi temuan.
Warna hanya dipakai untuk arti: baik, perlu dilihat, bermasalah.
Ada tanggal data terakhir diperbarui.
Kamus metriknya lengkap, dan angka di layar cocok dengan angka kunci.
=== CONTOH
**Isi layarnya, dari kiri atas:**

| Kartu | November 2026 | Pembanding | Kalau merah, telepon |
|---|---|---|---|
| Penjualan | Rp{{0}} juta | naik {{1}}% dari tahun lalu | Dimas |
| Margin kotor | {{2}}% | {{=100*(1-rentang(OK_,'2026-10-01','2026-10-31').eval('jumlah*harga_modal').sum()/bln('2026-10'))|1}}% di Oktober | Bu Lina |
| Pembatalan | {{3}}% | {{=100*(rentang(PS,'2026-06-01','2026-08-31').status=='Dibatalkan').mean()|1}}% sebelum ongkir naik | Mbak Sinta |
| Retur blender | {{=retur('Blender 1,2 liter','2026-11-01','2026-11-30')|0}}% | di bawah 5% | Pak Hadi |
| Pelanggan baru | {{4}} | {{=len(rentang(PS[PS.ke==1],'2026-10-01','2026-10-31'))|0}} di Oktober | Dimas |
| ROAS iklan | {{5}} kali | impas di {{=1/MG26|2}} | Dimas |

Dua kartu merah: pembatalan dan retur blender. Itu yang dilihat Bu Ratna dalam lima detik pertama.

[[garis Penjualan pulih setelah stok kembali (juta rupiah) | pd.DataFrame({'2026':[bln(b)/1e6 for b in BLN26],'2025':[bln(b.replace('2026','2025'))/1e6 for b in BLN26]}, index=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agt','Sep','Okt','Nov']) | 0 | Grafik utama di dashboard-nya. Puncak Maret adalah Ramadan.]]

**Yang sengaja tidak dimasukkan:** jumlah kunjungan, jumlah klik, dan penjualan per kota. Semuanya menarik, tapi tidak mengubah apa yang dilakukan Bu Ratna hari Senin. Simpan di halaman kedua untuk yang ingin menelusuri.

**Contoh kamus metrik:**

| Metrik | Rumus | Sumber | Pemilik |
|---|---|---|---|
| Penjualan | jumlah x harga_satuan x (1 - diskon), pesanan Selesai, tanpa ongkir | pesanan, item_pesanan | Dimas |
| Pembatalan | pesanan Dibatalkan / semua pesanan di bulan itu | pesanan | Mbak Sinta |
| Retur | pesanan Dikembalikan / (Selesai + Dikembalikan) | pesanan | Pak Hadi |

#### Yang sering menjebak

- **Memulai dari memilih warna.** Dashboard yang indah dengan angka yang salah lebih berbahaya daripada tabel polos yang benar.
- **Semua kartu hijau.** Kalau tidak pernah ada yang merah, batasnya terlalu longgar dan orang berhenti melihatnya.
- **November terlihat hebat** karena 11.11 dan stok yang kembali. Tulis catatan kecil di grafiknya supaya target Desember tidak dibuat dari angka itu.
