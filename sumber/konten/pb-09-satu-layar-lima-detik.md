<!--
judul: Satu layar, lima detik
ringkas: Merancang dashboard yang kabarnya terbaca dalam lima detik, lalu mengujinya dengan orang sungguhan.
-->
# Satu layar, lima detik

**Tujuan modul:** merancang satu halaman yang menjawab "apakah semuanya baik?" dalam lima detik, dan "apa yang harus kulakukan?" dalam satu menit.

**Siapkan:** semua measure dari modul sebelumnya, selembar kertas, dan satu orang yang mau diminta melihat layarmu.

## Mulai dari kertas

Sebelum membuka Power BI, jawab tiga pertanyaan ini di kertas:

1. Siapa yang membuka, dan kapan? *Bu Ratna, tiap Senin jam 8.*
2. Keputusan apa yang diambil sesudahnya? *Menelepon orang yang bagiannya bermasalah.*
3. Angka apa yang membuat keputusannya berubah? *Pembatalan di atas 5 persen, retur di atas 5 persen, margin di bawah 40 persen.*

Angka yang tidak mengubah keputusan apa pun tidak masuk halaman utama. Biasanya dari dua puluh usulan tersisa lima.

## Tata letak

{{gambar:pb_tata}}

Mata membaca dari kiri atas. Taruh kabar utamanya di sana, sebagai kalimat. Lalu kartu, lalu tren, lalu rincian. Jarak antar kotak sama semua. Ukuran halaman **16:9** (**Format page > Canvas settings**), dan nyalakan **View > Snap to grid** supaya rapi tanpa menebak.

## Kartu yang punya pembanding

Card dengan angka 640,2 juta tidak berkata apa-apa. Tambahkan pembandingnya di **Reference labels**, dan tulis dengan measure:

```dax
Teks Pembanding =
VAR P = [Pertumbuhan]
RETURN
IF(
    ISBLANK(P),
    "belum ada pembanding",
    FORMAT(P, "+0.0%;-0.0%", "id-ID") & " dari tahun lalu"
)
```

Di dalam pola format, titik selalu berarti desimal dan koma pemisah ribuan. Yang membuat hasilnya tampil sebagai `23,9%` adalah `"id-ID"` di belakangnya.

Untuk warnanya, buat measure yang mengembalikan kode warna, lalu pakai lewat tombol **fx** dengan format style **Field value**:

```dax
Warna Pembatalan =
IF([Pembatalan] > 0.05, "#D98A3D", "#8A9691")
```

Batas 5 persen ditulis di satu tempat. Kalau besok disepakati jadi 6 persen, kamu mengubah satu angka.

## Judul yang ikut berubah

Judul visual juga bisa berisi measure:

```dax
Judul Utama =
VAR P = [Pertumbuhan]
VAR B = [Pembatalan]
RETURN
"Penjualan " & IF(P >= 0, "naik ", "turun ") & FORMAT(ABS(P), "0%")
    & IF(B > 0.05, ", pembatalan di atas batas", ", pembatalan aman")
```

Pasang lewat **Format your visual > General > Title > fx**. Hasilnya untuk November 2026: *Penjualan naik {{=100*(bln('2026-11')/bln('2025-11')-1)|0}}%, pembatalan di atas batas*. Bulan depan kalimatnya menyesuaikan sendiri.

## Tema sekali untuk semuanya

**View > Themes > Customize current theme**. Tentukan warna, huruf, dan ukuran di sini, bukan di tiap visual. Simpan temanya sebagai file JSON (**Save current theme**) dan pakai di laporan berikutnya. Semua laporanmu langsung terlihat satu keluarga.

Untuk latar gelap: warna halamannya jangan hitam pekat, dan pastikan teks abu-abunya masih terbaca. Perbandingan kontras teks dengan latarnya minimal 4,5 banding 1.

## Bisa dipakai semua orang

- **Alt text**: Format your visual > General > Alt text. Satu kalimat berisi temuannya, bukan "grafik batang".
- **Tab order**: View > Selection > Tab order. Orang yang memakai keyboard membaca sesuai urutan ini.
- **Jangan mengandalkan warna saja.** Tambahkan tanda atau tulisan.
- **Mobile layout**: View > Mobile layout. Susun ulang untuk layar HP: kartu dulu, satu grafik, sisanya ditinggal.

## Uji lima detik

Cari satu orang yang belum pernah melihat laporannya.

1. Tunjukkan layarnya lima detik, lalu tutup.
2. Tanya: "Kabarnya baik atau buruk? Siapa yang harus ditelepon?"
3. Buka lagi, dan minta ia mencari penjualan Sumatera bulan Oktober. Diam, dan catat di mana ia ragu.

Tiap keraguan adalah satu hal yang harus diperbaiki, bukan dijelaskan. Kalau kamu harus menjelaskan, laporannya belum selesai.

## Kesalahan yang paling sering

- Logo besar di pojok kiri atas, tempat paling berharga di layar.
- Dua belas kartu berjajar. Tidak ada yang menonjol, jadi tidak ada yang dibaca.
- Batas "bagus" dan "buruk" yang tidak pernah disepakati dengan orang yang bertanggung jawab.

## Latihan

:::soal 9.1 angka
Buat lima kartu untuk November 2026.

? Penjualan | angka:1 | bln('2026-11')/1e6 | juta rupiah
? Pembatalan | angka:1 | 100*(rentang(PS,'2026-11-01','2026-11-30').status=='Dibatalkan').mean() | %
? Margin | angka:1 | 100*laba('2026-11-01','2026-11-30')/bln('2026-11') | %
? ROAS | angka:2 | (lambda x: x.pendapatan.sum()/x.biaya.sum())(IK[IK.t>='2026-11-01']) | kali
? Retur: pesanan Dikembalikan dibagi (Selesai + Dikembalikan) | angka:1 | (lambda x: 100*(x.status=='Dikembalikan').sum()/x.status.isin(['Selesai','Dikembalikan']).sum())(rentang(PS,'2026-11-01','2026-11-30')) | %
---
Penjualan Rp{{0}} juta, pembatalan {{1}} persen, margin {{2}} persen, ROAS {{3}}, retur {{4}} persen. Retur keseluruhan terlihat aman. Masalahnya baru terlihat kalau dilihat per produk, jadi pertimbangkan kartu "produk dengan retur tertinggi".
:::

:::soal 9.2 teks
Tulis tiga kalimat judul dinamis yang mungkin muncul untuk dashboard ini, untuk keadaan baik, buruk, dan campuran.
---
Contoh. Baik: "Penjualan naik 24%, semua ukuran di dalam batas." Buruk: "Penjualan turun 8%, pembatalan dan retur di atas batas." Campuran: "Penjualan naik 24%, tapi pembatalan luar Jawa tiga kali lipat batasnya." Periksa: apakah pembaca tahu harus ke mana setelah membacanya?
:::

:::soal 9.3 teks
Lakukan uji lima detik. Tulis apa yang orang itu katakan, dan satu perubahan yang kamu buat karenanya.
---
Tidak ada satu jawaban. Yang dinilai: kamu mengutip kata-katanya, bukan kesimpulanmu, dan perubahannya menjawab kutipan itu. "Katanya bagus" berarti ujinya perlu diulang dengan tugas yang lebih jelas.
:::
