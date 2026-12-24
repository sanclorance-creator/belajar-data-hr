judul: Checkout baru, dipasang atau tidak
tingkat: Intermediate
jam: 5 sampai 7 jam
alat: Python, JASP, atau Excel
ringkas: Uji A/B sudah selesai empat minggu. Tim produk yakin versi baru menang. Kamu yang memutuskan.
dari: Tari, manajer produk
=== PESAN
Uji checkout baru sudah selesai. Versi B konversinya lebih tinggi, jadi minggu depan saya mau pasang untuk semua orang.

Tolong buatkan ringkasannya saja buat direksi, yang simpel, "B menang". Kalau bisa hari ini ya, developernya sudah menunggu.
=== SERAHKAN
- Keputusan: pasang untuk semua, pasang untuk sebagian, atau lanjutkan uji. Pilih satu.
- Satu tabel hasil uji yang bisa dibaca direksi tanpa istilah statistik.
- Balasan untuk Tari kalau keputusanmu berbeda dari yang ia minta, paling banyak lima kalimat.
=== DATA
Tabel `sesi`. Satu baris adalah satu kunjungan. Kolom `varian` berisi A (checkout lama) atau B (baru), hanya selama masa uji 1 sampai 28 Oktober 2026. `bayar` bernilai 1 kalau kunjungan itu berakhir dengan pembayaran.

Konversi di proyek ini berarti persen **kunjungan** yang berakhir dengan pembayaran. Untuk uji beda dua proporsi, pakai uji z dua arah dengan proporsi gabungan.
=== ANGKA
? Konversi versi A | angka:2 | konv('A') | %
? Konversi versi B | angka:2 | konv('B') | %
? p-value beda keduanya, semua perangkat | angka:2 | ujip() | 
? Beda konversi (B dikurangi A) khusus HP | angka:2 | konv('B','HP')-konv('A','HP') | poin
? p-value khusus HP | angka:3~0.0011 | ujip('HP') | 
? Beda konversi (B dikurangi A) khusus Laptop | angka:2 | konv('B','Laptop')-konv('A','Laptop') | poin
=== PETUNJUK
Mulai dari angka total dan hitung seberapa mungkin beda sekecil itu muncul hanya karena kebetulan. Baru setelah itu lihat bagian-bagiannya.
---
Bandingkan A dan B di tiap perangkat. Kalau arahnya berlawanan, rata-rata total menyembunyikan dua cerita.
---
Rumus z: selisih dua proporsi dibagi akar dari p(1-p)(1/n1 + 1/n2), dengan p proporsi gabungan. Di Excel, p-value dua arahnya `=2*(1-NORM.S.DIST(ABS(z),TRUE))`.
=== RUBRIK
Menyatakan jelas bahwa hasil totalnya belum cukup untuk berkata "B menang".
Memisahkan HP dan Laptop, dan menyebut jumlah kunjungan di masing-masing.
Keputusannya satu, dan bisa dikerjakan developer besok.
Menerjemahkan beda konversi jadi jumlah pesanan per bulan.
Mengakui bahwa hasil per perangkat perlu diuji lagi, karena makin banyak bagian yang dilihat makin mudah menemukan kebetulan.
Memeriksa apakah pembagian A dan B seimbang sebelum percaya hasilnya.
Memakai kata sehari-hari di tabel direksi. "p-value" cukup di lampiran.
Balasan ke Tari tetap ramah, dan memberi jalan keluar, bukan hanya menolak.
=== CONTOH
**Pasang checkout baru untuk HP saja. Untuk laptop, tetap pakai yang lama dan lanjutkan ujinya.**

| | Lama (A) | Baru (B) | Beda | Seberapa yakin |
|---|---|---|---|---|
| Semua kunjungan | {{0}}% | {{1}}% | {{=konv('B')-konv('A')|2}} poin | belum, bisa karena kebetulan |
| HP | {{=konv('A','HP')|2}}% | {{=konv('B','HP')|2}}% | {{3}} poin | cukup kuat |
| Laptop | {{=konv('A','Laptop')|2}}% | {{=konv('B','Laptop')|2}}% | {{5}} poin | belum pasti, arahnya memburuk |

[[batang Dari 1.000 kunjungan, berapa yang membayar | {'HP, lama':10*konv('A','HP'),'HP, baru':10*konv('B','HP'),'Laptop, lama':10*konv('A','Laptop'),'Laptop, baru':10*konv('B','Laptop')} | 0 | HP, baru;Laptop, baru | Checkout baru menolong di HP dan kemungkinan mengganggu di laptop.]]

Di HP, yang berubah adalah bagian terakhir: dari orang yang sudah masuk checkout, yang selesai membayar naik dari {{=100*UJ[(UJ.varian=='A')&(UJ.perangkat=='HP')&(UJ.checkout==1)].bayar.mean()|0}} jadi {{=100*UJ[(UJ.varian=='B')&(UJ.perangkat=='HP')&(UJ.checkout==1)].bayar.mean()|0}} persen. Untuk toko dengan sekitar {{=len(SESI[(SESI.perangkat=='HP')&(SESI.tanggal>='2026-11-01')])/1000|0}} ribu kunjungan HP sebulan, itu kira-kira {{=len(SESI[(SESI.perangkat=='HP')&(SESI.tanggal>='2026-11-01')])*(konv('B','HP')-konv('A','HP'))/100/10|0}}0 pesanan tambahan.

**Balasan untuk Tari:**

> Tari, hasilnya bagus di HP: dari 1.000 kunjungan, 8 lebih banyak yang membayar. Tapi di laptop arahnya malah turun, dan kalau digabung bedanya belum bisa dibedakan dari kebetulan. Usulku, minggu depan pasang untuk HP saja, jadi developernya tetap bisa jalan. Laptop kita uji dua minggu lagi setelah tampilannya diperbaiki. Aku bantu siapkan ringkasan direksinya dengan cerita itu, ya.

#### Yang sering menjebak

- **Melihat 6,76 lebih besar dari 6,45 lalu selesai.** Dengan sekitar 13.700 kunjungan per versi, beda sekecil itu muncul karena kebetulan kira-kira 30 kali dari 100.
- **Mencari-cari bagian sampai ada yang "signifikan".** Perangkat masuk akal dibandingkan karena tampilannya memang berbeda. Membandingkan menurut zodiak tidak.
- **Menghapus laptop dari laporan** karena angkanya tidak enak. Direksi akan menemukannya sendiri bulan depan.
