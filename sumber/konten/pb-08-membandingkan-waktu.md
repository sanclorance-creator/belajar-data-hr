<!--
judul: Membandingkan waktu
ringkas: Membandingkan dengan tahun lalu secara adil, menghitung akumulasi, dan menangani bulan yang belum selesai.
-->
# Membandingkan waktu

**Tujuan modul:** membandingkan periode tanpa menipu diri sendiri. Kebanyakan laporan yang salah bukan salah rumus, tapi salah pembanding.

**Siapkan:** model dengan tabel `Kalender` yang sudah ditandai sebagai *date table*.

## Tahun lalu

```dax
Penjualan Tahun Lalu =
CALCULATE([Penjualan], SAMEPERIODLASTYEAR(Kalender[Tanggal]))

Pertumbuhan =
DIVIDE([Penjualan] - [Penjualan Tahun Lalu], [Penjualan Tahun Lalu])
```

Buat Matrix dengan baris `Kalender[Tahun Bulan]`. Tiap bulan sudah benar. November 2026, misalnya, tumbuh {{=100*(bln('2026-11')/bln('2025-11')-1)|1}} persen.

Sekarang lihat baris tahunnya. Pertumbuhan 2026 tertulis {{=100*(jual('2026-01-01','2026-11-30')/jual('2025-01-01','2025-12-31')-1)|1}} persen. Angka ini **salah**, karena 2026 baru berjalan sebelas bulan sedangkan pembandingnya dua belas bulan penuh. Yang adil:

| Pembanding | Pertumbuhan 2026 |
|---|---|
| 2025 setahun penuh | {{=100*(jual('2026-01-01','2026-11-30')/jual('2025-01-01','2025-12-31')-1)|1}}% |
| Januari sampai November 2025 | {{=100*(jual('2026-01-01','2026-11-30')/jual('2025-01-01','2025-11-30')-1)|1}}% |

Beda dua puluh poin lebih, dari data yang sama.

## Memperbaikinya sekali untuk selamanya

Tambahkan kolom di `Kalender` yang menandai hari mana yang datanya sudah ada:

```dax
Ada Data = Kalender[Tanggal] <= MAX(pesanan[tanggal])
```

Lalu pakai di measure-nya:

```dax
Penjualan Tahun Lalu =
CALCULATE(
    [Penjualan],
    CALCULATETABLE(
        SAMEPERIODLASTYEAR(Kalender[Tanggal]),
        Kalender[Ada Data] = TRUE
    )
)
```

Baca dari dalam: ambil tanggal yang sudah ada datanya, geser setahun ke belakang, baru hitung penjualannya. Baris tahun sekarang menunjukkan {{=100*(jual('2026-01-01','2026-11-30')/jual('2025-01-01','2025-11-30')-1)|1}} persen, dan bulan berjalan pun dibandingkan dengan jumlah hari yang sama.

## Akumulasi dan rata-rata bergerak

```dax
Penjualan Sejak Januari = TOTALYTD([Penjualan], Kalender[Tanggal])

Rata-rata 3 Bulan =
VAR Akhir = MAX(Kalender[Tanggal])
RETURN
DIVIDE(
    CALCULATE(
        [Penjualan],
        DATESINPERIOD(Kalender[Tanggal], Akhir, -3, MONTH)
    ),
    3
)
```

[[garis Rata-rata tiga bulan menghaluskan lonjakan Ramadan (juta rupiah) | pd.DataFrame({'Rata-rata 3 bulan':[np.mean([bln(str(pd.Period(b,'M')-k))/1e6 for k in range(3)]) for b in BLN26],'Penjualan':[bln(b)/1e6 for b in BLN26]}, index=B2[:11]) | 0 | Untuk melihat arah, lihat garis yang halus. Untuk melihat kejadian, lihat garis aslinya.]]

Hati-hati dengan bulan pertama data. Januari 2025 hanya punya satu bulan, tapi tetap dibagi tiga, jadi rata-ratanya terlalu kecil. Mulai grafiknya dari bulan ketiga, atau hitung pembaginya dari bulan yang benar-benar ada.

## Perhitungan langsung di visual

Untuk akumulasi yang hanya dipakai di satu visual, ada cara yang lebih singkat. Pilih visualnya, lalu **Home > New visual calculation**:

```dax
Akumulasi = RUNNINGSUM([Penjualan])

Perubahan = [Penjualan] - PREVIOUS([Penjualan])

Rata Bergerak = MOVINGAVERAGE([Penjualan], 3)
```

Rumusnya bekerja pada baris yang terlihat di visual itu, seperti menulis rumus di sebelah tabel Excel. Kelebihannya sederhana. Kekurangannya, hasilnya tidak bisa dipakai di visual lain dan tidak ikut saat datanya diekspor. Kalau angkanya dibutuhkan di dua tempat, tulis sebagai measure.

## Ramadan dan pembanding yang bergeser

Ramadan 2025 jatuh di bulan Maret, Ramadan 2026 mulai 19 Februari. Membandingkan Maret dengan Maret berarti membandingkan 30 hari Ramadan dengan 20 hari. Untuk toko seperti ini, tambahkan kolom `Musim` di Kalender:

```dax
Musim =
VAR T = Kalender[Tanggal]
RETURN
SWITCH(
    TRUE(),
    T >= DATE(2025, 3, 1) && T <= DATE(2025, 3, 30), "Ramadan",
    T >= DATE(2026, 2, 19) && T <= DATE(2026, 3, 20), "Ramadan",
    "Biasa"
)
```

Penjualan per hari selama Ramadan 2026 Rp{{=jual('2026-02-19','2026-03-20')/30e6|1}} juta, dibanding Rp{{=jual('2025-03-01','2025-03-30')/30e6|1}} juta di Ramadan 2025. Itu perbandingan yang adil.

## Kesalahan yang paling sering

- Pertumbuhan tahun berjalan dibandingkan dengan setahun penuh.
- Tabel Kalender yang berhenti di tanggal data terakhir, atau tidak ditandai sebagai date table. Rumus waktu bisa kosong atau meleset.
- Memakai kolom `pesanan[tanggal]` di sumbu, bukan `Kalender[Tanggal]`. Hari tanpa penjualan hilang, dan `SAMEPERIODLASTYEAR` tidak bekerja seperti yang diharapkan.

## Latihan

:::soal 8.1 angka
Pakai measure yang sudah diperbaiki.

? Pertumbuhan Agustus 2026 dibanding Agustus 2025 | angka:1 | 100*(bln('2026-08')/bln('2025-08')-1) | %
? Pertumbuhan 2026 yang adil | angka:1 | 100*(jual('2026-01-01','2026-11-30')/jual('2025-01-01','2025-11-30')-1) | %
? Bulan di 2026 dengan pertumbuhan paling kecil | teks | 'September' | sep;2026-09
---
Agustus {{0}} persen, seluruh 2026 {{1}} persen, dan yang paling kecil {{2}}, saat tiga produk terlaris kosong.
:::

:::soal 8.2 angka
Tulis `Penjualan Sejak Januari` dan versi tahun lalunya, lalu lihat posisi akhir Juni.

? Akumulasi sampai 30 Juni 2026 | angka:1 | jual('2026-01-01','2026-06-30')/1e6 | juta rupiah
? Akumulasi sampai 30 Juni 2025 | angka:1 | jual('2025-01-01','2025-06-30')/1e6 | juta rupiah
---
```dax
Sejak Januari Tahun Lalu =
CALCULATE([Penjualan Sejak Januari], SAMEPERIODLASTYEAR(Kalender[Tanggal]))
```

Rp{{0}} juta dibanding Rp{{1}} juta. Lebih dari dua kali lipat, karena awal 2025 tokonya baru mulai.
:::

:::soal 8.3 teks
Hari ini 12 Desember. Kepala penjualan membandingkan Desember berjalan dengan seluruh Desember tahun lalu dan panik karena turun 60 persen. Apa yang kamu jelaskan, dan measure mana yang kamu ganti?
---
Pembandingnya tidak setara: 12 hari melawan 31 hari. Pakai measure yang menyaring `Kalender[Ada Data] = TRUE` sebelum digeser setahun, jadi 1 sampai 12 Desember dibandingkan dengan 1 sampai 12 Desember tahun lalu. Tambahkan juga keterangan "sampai 12 Desember" di judul kartunya, supaya tidak ada yang salah baca lagi.
:::
