<!--
judul: Perencanaan tenaga kerja
ringkas: Meramal kebutuhan orang tahun depan, menghitung anggarannya, dan menyiapkan skenario sebelum masalahnya datang.
-->
# Perencanaan tenaga kerja

**Tujuan modul:** berhenti merekrut karena panik. Kamu akan menghitung berapa orang yang dibutuhkan tahun depan, kapan mulai mencari, berapa biayanya, dan apa yang dilakukan kalau perkiraannya meleset.

**Siapkan:** [latihan-hr-lanjutan.xlsx](latihan/latihan-hr-lanjutan.xlsx), sheet Rencana_Orang.

## Pertanyaan yang dijawab

Direktur jarang bertanya "berapa headcount kita?". Yang ia tanyakan adalah: *dengan orang yang ada, target tahun depan bisa tercapai atau tidak?* Perencanaan tenaga kerja menerjemahkan target bisnis jadi jumlah orang, keahlian, waktu, dan uang.

{{gambar:hr_aliran}}

Pikirkan karyawan seperti air di dalam bak. Ada yang masuk lewat rekrutmen dan mutasi, ada yang keluar lewat resign, pensiun, dan mutasi. Kalau kamu hanya melihat tinggi airnya, kamu terlambat menyadari kebocorannya.

## Langkah 1: berapa yang dibutuhkan

Ada tiga cara menaksir kebutuhan, dari yang paling kasar:

**Bertanya ke manajer.** Cepat, tapi hampir semua manajer meminta lebih. Selalu minta alasannya dalam bentuk pekerjaan: "Pekerjaan apa yang tidak selesai karena kurang orang?"

**Rasio.** Hitung hubungan jumlah orang dengan sesuatu yang menggerakkan pekerjaannya:

| Departemen | Penggeraknya | Contoh rasio |
|---|---|---|
| Sales | target penjualan | 1 orang untuk Rp400 juta setahun |
| Gudang | jumlah kiriman | 1 orang untuk 900 kiriman sebulan |
| Layanan pelanggan | jumlah keluhan | 1 orang untuk 60 keluhan sehari |
| HR | jumlah karyawan | 1 orang untuk 50 sampai 100 karyawan |

Rasio dari internet hanya titik awal. Rasio perusahaanmu sendiri tiga tahun terakhir jauh lebih bisa dipercaya. Rasio juga berguna untuk bertanya balik: di data latihan, HR berisi 20 orang untuk 179 karyawan, jauh lebih banyak daripada patokan. Sebelum menyetujui penggantinya, tanyakan apa saja yang mereka kerjakan.

**Beban kerja.** Untuk pekerjaan yang berulang, hitung jamnya. Misalnya memproses satu lamaran butuh 25 menit, dan tahun depan ada 3.000 lamaran:

```
Jam dibutuhkan   3.000 x 25 / 60              = 1.250 jam
Jam kerja efektif satu orang setahun:
  hari kerja     240 - 12 cuti - 5 sakit      = 223 hari
  per hari       8 jam x 75% efektif          = 6 jam
                                              = 1.338 jam
Orang            1.250 / 1.338                = 0,93
```

Angka 75 persen itu penting. Tidak ada manusia yang bekerja penuh delapan jam di luar rapat, email, dan istirahat. Perencanaan yang memakai 100 persen dijamin meleset.

## Langkah 2: berapa yang akan pergi

Ini bagian yang paling sering dilupakan. Target 35 orang Sales dari 28 orang sekarang kelihatannya butuh 7 orang. Padahal sebagian dari yang 28 akan keluar.

Pakai turnover dua tahun terakhir sebagai perkiraan, dihitung per departemen:

| Departemen | Keluar 2025 | Keluar 2026 | Perkiraan 2027 |
|---|---:|---:|---:|
| Sales | 8 | 12 | 32% |
| Marketing | 4 | 5 | 14% |
| IT | 3 | 1 | 10% |
| Operasional | 4 | 4 | 9% |
| Keuangan | 0 | 2 | 6% |
| HR | 0 | 1 | 5% |

Jangan memakai satu angka perusahaan untuk semuanya. Rata-rata 14,5 persen akan membuat Sales kekurangan lima orang dan HR kelebihan dua.

Tambahkan yang bisa diketahui pasti: siapa yang pensiun tahun depan, siapa yang kontraknya habis, siapa yang cuti melahirkan. Data latihan kita belum punya karyawan mendekati usia pensiun, tapi perusahaan yang sudah tua sering kaget karena sepuluh orang seniornya lahir di tahun yang sama.

## Langkah 3: menghitung selisihnya

```
Perlu direkrut = target akhir - orang sekarang + yang akan keluar
Yang akan keluar = turnover x rata-rata (sekarang, target)
```

Hasil dari sheet Rencana_Orang:

| Departemen | Sekarang | Target | Akan keluar | Perlu direkrut |
|---|---:|---:|---:|---:|
| HR | 20 | 20 | 1 | 1 |
| IT | 23 | 26 | 2 | 5 |
| Keuangan | 21 | 22 | 1 | 2 |
| Legal | 0 | 3 | 0 | 3 |
| Marketing | 34 | 34 | 5 | 5 |
| Operasional | 53 | 55 | 5 | 7 |
| Sales | 28 | 35 | 10 | 17 |
| **Total** | **179** | **195** | **24** | **40** |

Perusahaan hanya bertambah 16 orang, tapi harus merekrut **40**. Lebih dari separuh pekerjaan rekrutmen tahun depan hanya untuk mengganti yang pergi. Kalimat itu yang seharusnya membuka presentasimu.

## Langkah 4: kapan mulai mencari

Hitung mundur dari hari orangnya harus sudah produktif. Dari data rekrutmen kita, rata-rata 50 hari dari melamar sampai hari pertama bekerja.

```
Sales harus siap              1 April 2027
Masa belajar 2 bulan          mulai kerja 1 Februari
Melamar sampai masuk 50 hari  lamaran masuk pertengahan Desember
Persetujuan dan iklan 2 minggu  mulai 1 Desember 2026
```

Jadi untuk target April, prosesnya sudah harus berjalan sekarang. Kalau rencananya baru disetujui Februari, tim Sales baru siap Juni. Sampaikan ini sebagai tanggal, bukan sebagai keluhan.

Satu catatan lagi: jangan merekrut 17 orang sekaligus di bulan yang sama. Sesuaikan dengan kemampuan supervisor membimbing. Dua orang baru per supervisor per bulan sudah berat.

## Langkah 5: berapa biayanya

Gaji bukan satu-satunya biaya. Untuk satu orang bergaji Rp9.700.000:

| | Dasar | Per bulan |
|---|---|---:|
| Gaji | | 9.700.000 |
| BPJS bagian perusahaan | sekitar 10% | 993.000 |
| THR | 1/12 gaji | 808.000 |
| Cadangan pesangon dan kompensasi | sekitar 4% | 388.000 |
| **Biaya sebenarnya** | sekitar 1,23 x gaji | **11.889.000** |

Lalu masih ada biaya sekali bayar: iklan, waktu pewawancara, laptop, dan pelatihan. Di file latihan dipakai Rp6,5 juta per orang.

Orang baru juga tidak bekerja setahun penuh. Sheet Rencana_Orang menganggap rata-rata enam bulan. Dengan kenaikan gaji 6 persen, hasilnya:

```
Biaya gaji 2027           Rp30.958.731.000
Biaya merekrut            Rp   260.000.000
Total anggaran orang      Rp31.218.731.000
```

Bandingkan dengan pilihan "tidak menambah siapa pun": tetap harus merekrut 23 orang pengganti, dan biayanya Rp29,6 miliar. Jadi tambahan 16 orang itu sebenarnya memakan sekitar Rp1,3 miliar di tahun pertama, bukan Rp31 miliar. Angka inilah yang harus dibandingkan dengan tambahan pendapatannya.

UU Nomor 27 Tahun 2026 juga mewajibkan perusahaan menyiapkan dana cadangan pesangon, kecuali usaha mikro dan kecil. Masukkan sejak perencanaan, supaya tidak jadi kejutan.

## Skenario: bagaimana kalau

Perkiraan tunggal pasti meleset. Siapkan tiga, dan tentukan tanda yang membuatmu berpindah dari satu ke yang lain:

| Skenario | Yang terjadi | Rekrut | Tandanya |
|---|---|---:|---|
| Hemat | target penjualan diturunkan, tidak ada penambahan | 23 | penjualan kuartal 1 di bawah 80% target |
| Dasar | sesuai rencana | 40 | |
| Membaik | turnover Sales turun ke 20% | 36 | keluar di Sales kurang dari 2 orang per kuartal |

Lihat skenario ketiga. Menurunkan turnover Sales dari 32 ke 20 persen menghemat empat perekrutan. Biaya merekrutnya hanya Rp26 juta, tapi empat orang Sales yang tidak perlu diganti berarti sekitar delapan bulan kerja yang tidak hilang. Di sini perencanaan bertemu dengan people analytics: memperbaiki atasan di Sales lebih murah daripada merekrut terus.

## Merekrut bukan satu-satunya jawaban

| Pilihan | Cocok kalau | Perhatikan |
|---|---|---|
| Rekrut tetap | kebutuhannya jangka panjang | biaya terus berjalan |
| Kembangkan orang dalam | ada yang hampir siap | tempat lamanya jadi kosong |
| Kontrak (PKWT) | proyek atau musim tertentu | paling lama 2 tahun, diperpanjang paling banyak dua kali masing-masing 1 tahun, hanya untuk pekerjaan sementara |
| Alih daya | jasa penunjang | menurut UU 27/2026 terbatas pada jasa penunjang seperti kebersihan, keamanan, katering, dan angkutan pekerja |
| Otomatisasi | pekerjaannya berulang | butuh waktu membangun |
| Berhenti mengerjakannya | tidak ada yang memakai hasilnya | jarang ditanyakan, sering paling tepat |

Baris terakhir layak dicoba lebih dulu. Laporan mingguan yang tidak pernah dibuka memakan jam yang sama dengan laporan yang dipakai.

## Kursi yang tidak boleh kosong

Untuk beberapa jabatan, kosong sebulan saja sudah mahal. Buat daftarnya, lalu isi tiga kolom:

| Jabatan kunci | Pengganti siap sekarang | Siap dalam 1–2 tahun |
|---|---|---|
| Manajer Keuangan | tidak ada | Dewi (butuh pengalaman audit) |
| Supervisor Gudang Karawang | Yusuf | Rudi |
| Manajer Sales | tidak ada | tidak ada |

Baris yang kosong semua adalah risiko yang harus disampaikan ke direksi. Jangan mengumumkan nama calon pengganti ke orangnya tanpa rencana pengembangan yang nyata, karena itu janji yang mudah dilanggar.

## Menyajikannya

Satu halaman, dengan urutan ini:

1. "Untuk mencapai target 2027, kita perlu merekrut 40 orang. 24 di antaranya untuk mengganti yang keluar."
2. Tabel per departemen.
3. "Sales harus mulai dicari sekarang, karena butuh 50 hari sampai masuk dan dua bulan sampai produktif."
4. Tambahan biaya dibanding tidak menambah orang: Rp1,3 miliar di tahun pertama.
5. Yang perlu diputuskan hari ini: menyetujui 17 posisi Sales.

Setelah disetujui, bandingkan rencana dengan kenyataan setiap bulan. Rencana yang hanya dibuka setahun sekali adalah arsip.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Rekrutmen selalu terlambat | lama proses tidak dihitung | hitung mundur dari tanggal siap |
| Anggaran jebol di bulan THR | hanya menghitung gaji pokok | pakai biaya sebenarnya, sekitar 1,2 kali gaji |
| Kurang orang padahal target rekrut tercapai | yang keluar tidak diperhitungkan | tambahkan perkiraan turnover per departemen |
| Semua departemen minta tambah | tidak ada ukuran beban | minta alasan dalam bentuk pekerjaan dan jam |

## Latihan HR-11

:::soal 11.1 teks
Tim gudang punya 12 orang, target akhir tahun 15, turnover 20 persen. Berapa yang perlu direkrut?
---
Yang keluar 20% x (12 + 15) / 2 = 2,7, dibulatkan 3. Perlu direkrut 15 - 12 + 3 = 6 orang.
:::

:::soal 11.2 teks
Di sheet Rencana_Orang, ubah turnover Marketing dari 14 jadi 25 persen. Berapa tambahan orang yang harus direkrut?
---
Yang keluar jadi 9 (dari 5), sehingga perlu merekrut 9 orang, bertambah 4. Totalnya dari 40 jadi 44.
:::

:::soal 11.3 teks
Satu pekerjaan memakan 45 menit dan datang 4.000 kali setahun. Berapa orang yang dibutuhkan dengan 1.338 jam efektif per orang? Kalau hasilnya 2,24, apakah kamu merekrut dua atau tiga orang?
---
4.000 x 45 / 60 = 3.000 jam, dibagi 1.338 = 2,24 orang. Dua orang kalau pekerjaannya bisa dipercepat atau 0,24 sisanya dibagi ke tim lain. Tiga kalau pekerjaannya tidak boleh tertunda. Coba dulu mengurangi waktunya: turun dari 45 ke 40 menit saja sudah cukup untuk dua orang.
:::

**11.4 (praktik)** Ambil organisasi yang kamu kenal, misalnya himpunan kampus atau usaha keluarga. Susun tabel rencana untuk tahun depan: orang sekarang, target, perkiraan keluar, dan yang perlu dicari. Tulis satu kalimat pembuka presentasinya.
===KUIS===
?? Sales punya 28 orang, target 35, dan sekitar 10 orang diperkirakan keluar. Berapa yang perlu direkrut?
= 17
- 7
- 10
- 35
> Tambahan 7 orang ditambah pengganti 10 orang.
?? Kenapa turnover dihitung per departemen, bukan satu angka perusahaan?
= Tingkatnya bisa sangat berbeda antar departemen
- Karena rumusnya berbeda tiap departemen
- Supaya tabelnya lebih panjang
- Karena rata-rata perusahaan tidak boleh dilaporkan
> Di data ini rentangnya dari 5 sampai 32 persen.
?? Jam kerja efektif dihitung sekitar 75 persen dari 8 jam karena apa?
= Ada rapat, email, dan jeda yang tidak terhindarkan
- Karyawan biasanya malas
- Undang-undang membatasi kerja efektif paling lama 6 jam
- Supaya hasil hitungannya bulat
> Rencana yang memakai 100 persen akan selalu kekurangan orang.
?? Rata-rata 50 hari dari melamar sampai masuk, lalu 2 bulan belajar. Orangnya harus siap 1 April. Kapan lamaran harus sudah masuk?
= Pertengahan Desember
- Awal Maret
- 1 April
- Pertengahan Februari
> Mundur dua bulan ke 1 Februari, lalu mundur lagi 50 hari.
?? Biaya sebenarnya seorang karyawan biasanya berapa kali gajinya?
= Sekitar 1,2 kali
- Tepat 1 kali
- Sekitar 3 kali
- Setengahnya
> Ditambah iuran BPJS, THR, dan cadangan pesangon.
?? Menurut UU 27/2026, pekerjaan apa yang boleh dialihdayakan?
= Jasa penunjang seperti kebersihan dan keamanan
- Semua jenis pekerjaan
- Hanya pekerjaan manajer
- Pekerjaan inti perusahaan
> Ruang alih daya dibatasi pada jasa penunjang.
?? Apa yang membuat sebuah skenario berguna?
= Tanda yang jelas kapan harus berpindah ke skenario itu
- Jumlahnya minimal lima
- Angkanya dibulatkan ke atas supaya mudah diingat direksi
- Dibuat oleh konsultan
> Tanpa tanda, skenario hanya jadi tabel yang tidak pernah dipakai.
?? Perusahaan bertambah 16 orang tapi harus merekrut 40. Cerita utamanya apa?
= Lebih dari separuh rekrutmen untuk mengganti yang keluar
- Perusahaan tumbuh 40 orang
- Tim rekrutmen bekerja terlalu lambat sepanjang tahun lalu
- Targetnya salah hitung
> Mengurangi yang keluar bisa lebih murah daripada mempercepat rekrutmen.
?? Manajer meminta dua orang tambahan. Pertanyaan pertama yang paling berguna?
= Pekerjaan apa yang tidak selesai karena kurang orang
- Berapa gaji yang mau ditawarkan untuk kedua orang itu
- Siapa calon yang sudah ada
- Kapan iklannya bisa dipasang
> Jawabannya bisa menunjukkan bahwa yang dibutuhkan bukan orang, melainkan mengurangi pekerjaan.
?? Bagaimana menghitung biaya sebenarnya dari penambahan 16 orang?
= Membandingkan anggaran dengan dan tanpa penambahan
- Melihat total anggaran gaji seluruh orang setahun
- Mengalikan 16 dengan upah minimum
- Menjumlahkan biaya iklan lowongan
> Selisihnya sekitar Rp1,3 miliar di tahun pertama, bukan seluruh Rp31 miliar.
