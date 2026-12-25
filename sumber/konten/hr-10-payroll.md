<!--
judul: Payroll dari absensi ke gaji
ringkas: Menghitung lembur, BPJS, dan PPh 21 sampai jadi slip gaji, lalu memeriksanya sebelum uang ditransfer.
-->
# Payroll dari absensi ke gaji

**Tujuan modul:** mengikuti satu gaji dari kartu absen sampai masuk rekening, dan bisa menjelaskan setiap angka di slipnya. Payroll adalah pekerjaan yang dianggap biasa saja kalau benar, dan langsung diprotes satu perusahaan kalau salah.

**Siapkan:** [latihan-hr-lanjutan.xlsx](latihan/latihan-hr-lanjutan.xlsx), sheet Lembur, Payroll, TER, dan Slip. Semua rumusnya terbuka untuk kamu bongkar.

Angka iuran dan pajak di sini sesuai aturan yang berlaku per Desember 2026. Batas upah dan tarif berubah hampir setiap tahun, jadi periksa lagi ke situs BPJS dan DJP sebelum dipakai sungguhan.

## Alurnya

{{gambar:hr_payroll}}

Payroll berjalan mengikuti kalender. Contoh perusahaan yang membayar tanggal 28:

| Tanggal | Yang terjadi |
|---|---|
| 20 | Absensi dan lembur ditutup. Yang masuk setelah ini dihitung bulan depan |
| 21–23 | Data karyawan baru, keluar, naik gaji, dan pindah dicocokkan |
| 24 | Gaji dihitung |
| 25 | Diperiksa oleh orang yang **berbeda** dari yang menghitung |
| 26 | Disetujui manajer |
| 28 | Ditransfer, slip dibagikan |
| Bulan depan | Iuran BPJS dan PPh 21 disetor serta dilaporkan |

## Yang menambah dan yang mengurangi

| Menambah | Mengurangi |
|---|---|
| Gaji pokok | PPh 21 |
| Tunjangan tetap | BPJS Kesehatan 1% |
| Uang makan dan transport per hari hadir | Jaminan Hari Tua 2% |
| Upah lembur | Jaminan Pensiun 1% |
| Komisi, bonus, THR | Pinjaman, tidak hadir tanpa izin |

Upah pokok harus paling sedikit 75 persen dari jumlah upah pokok dan tunjangan tetap. Jadi gaji Rp6 juta tidak boleh dipecah jadi pokok Rp3 juta dan tunjangan Rp3 juta supaya lemburnya murah.

## Menghitung lembur

UU Nomor 27 Tahun 2026 membatasi lembur paling banyak 4 jam sehari dan 18 jam seminggu, dengan persetujuan pekerja dan perintah tertulis atau digital. Tarifnya dihitung dari **upah sejam**:

```
Upah sejam = (gaji pokok + tunjangan tetap) / 173
```

| | Jam ke- | Pengali |
|---|---|---:|
| Hari kerja | 1 | 1,5 |
| | 2 dan seterusnya | 2 |
| Hari libur, pola 5 hari kerja | 1 sampai 8 | 2 |
| | 9 | 3 |
| | 10 sampai 12 | 4 |

Pengali hari libur mengikuti PP Nomor 35 Tahun 2021, yang masih berlaku sampai aturan pelaksana yang baru terbit.

Rina bergaji pokok Rp8.000.000 dan tunjangan tetap Rp500.000. Bulan ini ia lembur dua kali di hari kerja, 2 jam dan 3 jam:

```
Upah sejam    8.500.000 / 173               = 49.133
Pengali       (1,5 + 2) + (1,5 + 2 + 2)     = 9
Upah lembur   49.133 x 9                    = 442.197
```

Di Excel, satu rumus untuk pengalinya (hari di C, jam di D):

```
=IF(C2="Kerja", 1.5*MIN(D2,1)+2*MAX(D2-1,0),
    2*MIN(D2,8)+3*MAX(MIN(D2,9)-8,0)+4*MAX(D2-9,0))
```

Hitung per hari dulu, baru dijumlahkan. Lima jam dalam satu hari dan lima jam dalam dua hari tarifnya berbeda.

## Iuran BPJS

Dasarnya gaji pokok ditambah tunjangan tetap, dengan batas atas untuk dua program.

| Program | Perusahaan | Karyawan | Batas atas upah |
|---|---:|---:|---|
| Kesehatan | 4% | 1% | Rp12.000.000 |
| Jaminan Hari Tua | 3,7% | 2% | tidak ada |
| Jaminan Pensiun | 2% | 1% | Rp11.086.300 |
| Kecelakaan Kerja | 0,24% sampai 1,74% | | tidak ada |
| Kematian | 0,30% | | tidak ada |

Wahyu bergaji Rp12.500.000 dan tunjangan tetap Rp1.500.000, jumlahnya Rp14 juta. Potongan BPJS Kesehatannya bukan 1 persen dari Rp14 juta, melainkan dari Rp12 juta, yaitu Rp120.000. Rumusnya selalu memakai `MIN`:

```
=MIN(E2+F2, 12000000)*1%
```

Batas Jaminan Pensiun diperbarui setiap Maret. Simpan batas itu di sel tersendiri, jangan ditanam di dalam rumus.

## PPh 21 bulanan

Dari Januari sampai November, pajaknya dihitung dengan **tarif efektif rata-rata (TER)**: penghasilan bruto sebulan dikali satu persentase dari tabel. Ada tiga tabel, dipilih menurut status keluarga:

| Kategori | Status | Bebas pajak sampai |
|---|---|---:|
| A | TK/0, TK/1, K/0 | Rp5.400.000 |
| B | TK/2, TK/3, K/1, K/2 | Rp6.200.000 |
| C | K/3 | Rp6.600.000 |

TK artinya tidak kawin, K artinya kawin, dan angkanya jumlah tanggungan.

Yang sering terlewat: **bruto pajak lebih besar daripada uang yang diterima.** Iuran BPJS Kesehatan, Kecelakaan Kerja, dan Kematian yang dibayar perusahaan ikut dihitung sebagai penghasilan. Iuran Hari Tua dan Pensiun dari perusahaan tidak.

```
Dibayar kotor          8.000.000 + 500.000 + 900.000 + 442.197  =  9.842.197
Iuran kena pajak       8.500.000 x (4% + 0,24% + 0,30%)         =    385.900
Bruto pajak                                                     = 10.228.097
Tarif kategori A       untuk 10.050.001 sampai 10.350.000       =       2,25%
PPh 21                 10.228.097 x 2,25%                       =    230.132
```

Mengambil tarif dari tabel di Excel memakai `LOOKUP`, yang mencari batas bawah terdekat:

```
=LOOKUP(M2, TER!$A$2:$A$45, TER!$B$2:$B$45)
```

## Sampai ke slip

| Rina Santoso | |
|---|---:|
| Dibayar kotor | 9.842.197 |
| PPh 21 | -230.132 |
| BPJS Kesehatan 1% | -85.000 |
| Jaminan Hari Tua 2% | -170.000 |
| Jaminan Pensiun 1% | -85.000 |
| **Ditransfer** | **9.272.065** |

Biaya perusahaan untuk Rina bulan itu Rp10.712.597, karena iuran bagian perusahaan ditanggung di luar slip. Selisihnya sekitar Rp1,4 juta. Angka inilah yang dipakai saat menyusun anggaran.

Buka sheet Slip dan ganti kode di sel kuning. Slipnya dibuat dengan `INDEX` dan `MATCH`, teknik yang sama dengan modul Lookup di petak Excel.

## Kenapa THR terasa dipotong besar

Pertanyaan yang paling sering datang ke HR setiap tahun. Bulan biasa tanpa lembur, bruto pajak Rina sekitar Rp9,79 juta dan tarifnya 2 persen. Di bulan THR, brutonya bertambah Rp8,5 juta jadi Rp18,29 juta, dan tarifnya melompat ke 8 persen. Pajaknya sekitar Rp1,46 juta, padahal biasanya kurang dari Rp200 ribu.

Uangnya tidak hilang. Tarif bulanan hanya cicilan. Di bulan Desember pajak setahun dihitung ulang dengan tarif yang sebenarnya, dan kelebihannya dikembalikan. Jawaban singkat yang menenangkan:

> "Potongan bulan ini memang besar karena gaji dan THR dihitung bersama. Desember nanti dihitung ulang untuk setahun penuh. Kalau kelebihan, dikembalikan di gaji Desember."

## Hitungan Desember

Contoh sederhana: status TK/0, bruto pajak tetap Rp10 juta sebulan, potongan JHT dan JP Rp255.000 sebulan.

```
Bruto setahun              12 x 10.000.000             120.000.000
Biaya jabatan 5%           paling banyak 6.000.000      -6.000.000
JHT dan JP dari karyawan   12 x 255.000                 -3.060.000
Penghasilan neto                                       110.940.000
PTKP untuk TK/0                                        -54.000.000
Penghasilan kena pajak                                  56.940.000
Pajak setahun 5%                                         2.847.000
Sudah dipotong Jan–Nov     11 x 2% x 10.000.000         -2.200.000
Dipotong di Desember                                       647.000
```

PTKP bertambah Rp4.500.000 kalau kawin, dan Rp4.500.000 lagi untuk tiap tanggungan, paling banyak tiga. Tarif progresifnya 5 persen sampai Rp60 juta, lalu 15, 25, 30, dan 35 persen untuk lapisan di atasnya.

## Memeriksa sebelum dibayar

Kesalahan payroll hampir selalu bisa ditemukan sebelum uangnya keluar, asal diperiksa dengan pertanyaan yang tepat:

1. **Jumlah orang.** Bulan lalu + masuk - keluar = bulan ini?
2. **Selisih per orang.** Siapa yang gajinya berubah lebih dari 10 persen dari bulan lalu? Setiap nama harus punya alasan.
3. **Nilai aneh.** Ada yang nol, negatif, atau di bawah upah minimum?
4. **Rekening kembar.** `=COUNTIF(rekening, A2)>1`. Dua karyawan, satu rekening, adalah tanda kecurangan yang klasik.
5. **Karyawan yang sudah keluar.** Apakah masih ada di daftar?
6. **Lembur melewati batas.** Lebih dari 4 jam sehari di hari kerja, atau 18 jam seminggu?
7. **Total biaya.** Bandingkan dengan bulan lalu dan anggaran. Bedanya harus bisa dijelaskan dalam dua kalimat.
8. **Hitung manual dua orang.** Pilih acak, hitung dengan kalkulator dari awal.

Orang yang menghitung tidak boleh sama dengan orang yang menyetujui dan orang yang mentransfer. Bukan karena tidak percaya, melainkan karena itu melindungi ketiganya.

## Setor dan lapor

| Kewajiban | Paling lambat |
|---|---|
| Iuran BPJS Kesehatan | tanggal 10 bulan berjalan |
| Setor PPh 21 | tanggal 15 bulan berikutnya |
| Iuran BPJS Ketenagakerjaan | tanggal 15 bulan berikutnya |
| Lapor SPT Masa PPh 21 | tanggal 20 bulan berikutnya |

Pasang pengingat tiga hari lebih awal. Telat bisa kena denda atau bunga, dan status BPJS Kesehatan bisa nonaktif tepat saat ada karyawan yang masuk rumah sakit.

## Menjaga kerahasiaan

Slip gaji dikirim ke satu orang, bukan ke grup. File payroll dikunci sandi, dan sandinya dikirim lewat jalur lain. Jangan menaruhnya di folder bersama. Kalau ada yang bertanya gaji rekannya, jawabannya selalu sama, siapa pun yang bertanya: "Maaf, itu tidak bisa saya sampaikan."

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Lembur kurang bayar | tunjangan tetap tidak ikut dihitung | dasar = pokok + tunjangan tetap |
| Potongan BPJS gaji tinggi terlalu besar | batas atas upah lupa dipakai | bungkus dengan `MIN` |
| PPh 21 terlalu kecil | iuran perusahaan tidak masuk bruto | tambahkan BPJS Kesehatan, JKK, JKM |
| Tarif TER salah kategori | status keluarga tidak diperbarui | minta pembaruan setiap Desember, berlaku Januari |
| Karyawan baru digaji penuh | tanggal masuknya di tengah bulan | gaji x hari kerja yang dijalani / hari kerja sebulan |

## Latihan HR-10

:::soal 10.1 teks
Upah pokok dan tunjangan tetap Rp6.920.000. Lembur hari Sabtu 9 jam di perusahaan dengan pola 5 hari kerja. Berapa upah lemburnya?
---
Upah sejam 6.920.000 / 173 = Rp40.000. Pengali 8 x 2 + 1 x 3 = 19. Upah lembur Rp760.000.
:::

:::soal 10.2 teks
Maya bergaji pokok Rp15.500.000 dan tunjangan tetap Rp2.500.000. Berapa potongan BPJS Kesehatan, JHT, dan JP dari gajinya?
---
Kesehatan 1% x 12.000.000 = Rp120.000. JHT 2% x 18.000.000 = Rp360.000. JP 1% x 11.086.300 = Rp110.863. Jumlahnya Rp590.863. Dua dari tiga memakai batas atas.
:::

:::soal 10.3 teks
Di sheet Lembur, tambah jam lembur Rina tanggal 11 dari 2 jadi 4. Berapa PPh 21 dan uang yang ditransfer sekarang? Naik berapa lembur kotornya, dan berapa yang benar-benar ia terima?
---
Upah lembur naik Rp196.531 jadi Rp638.728. Bruto pajaknya Rp10.424.628, melewati batas Rp10.350.000, sehingga tarifnya naik dari 2,25 jadi 2,5 persen. PPh 21 jadi Rp260.615 dan yang ditransfer Rp9.438.113. Dari tambahan Rp196.531, ia menerima Rp166.048. Sisanya cicilan pajak yang dihitung ulang di Desember.
:::

:::soal 10.4 teks
Total payroll bulan ini Rp96 juta, bulan lalu Rp81 juta. Jumlah orang tetap. Sebutkan tiga kemungkinan penyebab dan cara memeriksanya dalam lima menit.
---
Contoh: (1) lembur melonjak, bandingkan jumlah kolom upah lembur; (2) bonus atau THR masuk bulan ini, lihat kolomnya; (3) ada gaji yang salah ketik, urutkan selisih per orang dari yang terbesar. Mulai dari nomor tiga, karena kesalahan satu orang sering menjelaskan sebagian besar selisihnya.
:::
===KUIS===
?? Dasar perhitungan upah lembur adalah apa?
= Gaji pokok ditambah tunjangan tetap
- Gaji pokok saja
- Semua yang diterima bulan itu
- Upah minimum daerah
> Dibagi 173 untuk mendapat upah sejam.
?? Lembur 3 jam di hari kerja. Berapa jumlah pengalinya?
= 5,5
- 6
- 4,5
- 3
> Jam pertama 1,5, lalu dua jam berikutnya masing-masing 2.
?? Gaji pokok dan tunjangan tetap Rp20 juta. Potongan BPJS Kesehatan karyawan?
= Rp120.000
- Rp200.000
- Rp240.000
- Rp800.000
> Batas atas upahnya Rp12 juta, jadi 1 persen dari Rp12 juta.
?? Iuran perusahaan mana yang ikut dihitung sebagai bruto pajak karyawan?
= BPJS Kesehatan, Kecelakaan Kerja, dan Kematian
- Jaminan Hari Tua dan Jaminan Pensiun
- Semua iuran perusahaan
- Tidak ada satu pun
> Karena itu bruto pajak selalu lebih besar daripada uang yang dibayarkan.
?? Kenapa potongan pajak di bulan THR terasa sangat besar?
= Gaji dan THR digabung sehingga tarif bulanannya lebih tinggi
- THR dikenai pajak khusus
- Perusahaan salah memotong
- THR dipotong BPJS dua kali, sebelum dan sesudah dibayarkan
> Tarif bulanan adalah cicilan. Pajak setahun dihitung ulang di Desember.
?? Status K/2 memakai kategori TER yang mana?
= B
- A
- C
- Tidak dikenai TER
> A untuk TK/0, TK/1, K/0. B untuk TK/2, TK/3, K/1, K/2. C untuk K/3.
?? Pemeriksaan mana yang paling cepat menemukan karyawan fiktif?
= Mencari nomor rekening yang dipakai lebih dari satu nama
- Mengurutkan nama menurut abjad lalu membacanya satu per satu
- Menghitung rata-rata gaji
- Mencocokkan jumlah hari libur
> Dua nama dengan satu rekening adalah tanda klasik.
?? Siapa yang sebaiknya memeriksa payroll?
= Orang yang berbeda dari yang menghitung
- Orang yang menghitung, supaya ia makin paham
- Karyawan yang gajinya paling tinggi
- Siapa pun yang sedang senggang
> Pemisahan tugas menangkap kesalahan dan melindungi semua yang terlibat.
?? Perusahaan memecah upah jadi pokok Rp3 juta dan tunjangan tetap Rp3 juta. Masalahnya?
= Upah pokok kurang dari 75 persen
- Tunjangan tetap harus lebih besar dari pokok
- Jumlahnya harus ganjil
- Tidak ada masalah
> Upah pokok paling sedikit 75 persen dari jumlah pokok dan tunjangan tetap.
?? Kapan status keluarga untuk pajak sebaiknya diperbarui?
= Setiap Desember, untuk dipakai mulai Januari
- Setiap kali gajian
- Hanya sekali, saat karyawan masuk pertama kali
- Setiap ada kenaikan gaji
> Status di awal tahun pajak menentukan kategori TER dan PTKP.
