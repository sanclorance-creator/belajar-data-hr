<!--
judul: Analisis jabatan dan kompetensi
ringkas: Menggali isi sebuah pekerjaan lewat wawancara, menuliskannya jadi uraian jabatan, dan menilai bobotnya untuk struktur upah.
-->
# Analisis jabatan dan kompetensi

**Tujuan modul:** bisa menjawab "pekerjaan ini sebenarnya apa, dan orang seperti apa yang cocok" dengan bukti, bukan perkiraan. Hampir semua pekerjaan HR lain berdiri di atas jawaban ini.

**Siapkan:** [latihan-hr-lanjutan.xlsx](latihan/latihan-hr-lanjutan.xlsx), sheet Bobot_Jabatan.

## Kenapa semuanya bermula di sini

Lowongan yang ditulis tanpa analisis biasanya hasil salin tempel dari internet: "mampu bekerja di bawah tekanan, menguasai Microsoft Office, berpenampilan menarik". Tidak ada yang tahu kenapa syarat itu ada. Akibatnya merembet.

{{gambar:hr_jabatan}}

- **Rekrutmen** menyaring dengan syarat yang salah.
- **Penilaian kinerja** mengukur hal yang bukan tugas orangnya.
- **Pelatihan** mengajarkan yang tidak dibutuhkan.
- **Gaji** ditentukan oleh siapa yang paling pandai menawar.

Satu analisis yang baik memperbaiki keempatnya sekaligus.

## Istilah yang perlu dibedakan

| Istilah | Artinya | Contoh |
|---|---|---|
| Tugas | kegiatan dengan hasil yang jelas | menyusun laporan turnover bulanan |
| Jabatan | sekumpulan tugas dan tanggung jawab | Analis Data SDM |
| Uraian jabatan | isi pekerjaannya | tugas, hasil, wewenang, hubungan kerja |
| Spesifikasi jabatan | syarat orangnya | pengetahuan, keterampilan, kemampuan |
| Kompetensi | perilaku yang membedakan kinerja baik dan biasa | menjelaskan angka ke orang yang bukan analis |

Di psikologi industri, syarat orang dirangkum dalam **KSAO**: *knowledge* (yang diketahui), *skill* (yang bisa dilakukan karena latihan), *ability* (kemampuan dasar, misalnya penalaran angka), dan *other* (hal lain seperti sertifikat atau bersedia kerja malam).

## Mengumpulkan datanya

| Cara | Kuat untuk | Lemahnya |
|---|---|---|
| Wawancara pemegang jabatan | pekerjaan kantor, keputusan yang tidak terlihat | orang cenderung membesarkan perannya |
| Pengamatan langsung | pekerjaan fisik dan berulang | orang berubah saat diamati, dan pikiran tidak terlihat |
| Kuesioner | banyak pemegang jabatan sekaligus | jawabannya dangkal |
| Catatan harian kerja | pekerjaan yang berubah tiap hari | sering tidak diisi |
| Kejadian penting (*critical incident*) | menemukan perilaku yang membedakan hasil | butuh waktu dan ingatan yang baik |

Pakai minimal dua. Yang paling umum: wawancara pemegang jabatan, lalu dikonfirmasi ke atasannya. Kalau keduanya bercerita hal yang berbeda, kamu baru saja menemukan sumber konflik yang sebenarnya.

## Memandu wawancara

Buka dengan menjelaskan tujuannya. Banyak orang mengira wawancara ini untuk mencari kesalahan atau mengurangi pegawai.

> "Saya ingin memahami pekerjaannya, bukan menilai Bapak. Hasilnya akan Bapak baca dulu sebelum dipakai."

Lalu ikuti urutan ini:

1. Dalam satu kalimat, jabatan ini ada untuk apa?
2. Ceritakan hari kerja terakhir Anda, dari datang sampai pulang.
3. Apa yang hanya terjadi seminggu sekali, sebulan sekali, setahun sekali?
4. Dari semua itu, mana yang kalau salah akibatnya paling besar?
5. Keputusan apa yang boleh Anda ambil sendiri? Mana yang harus bertanya dulu?
6. Dengan siapa saja Anda bekerja, dan untuk urusan apa?
7. Alat atau program apa yang dipakai?
8. Ceritakan satu kejadian ketika pekerjaan ini berjalan sangat baik. Apa yang Anda lakukan?
9. Ceritakan satu kejadian yang kacau. Apa penyebabnya?
10. Kalau ada orang baru, apa yang harus sudah bisa di hari pertama, dan apa yang bisa diajarkan?

Pertanyaan 8 dan 9 yang paling berharga. Dari dua cerita itu biasanya muncul kompetensi yang sebenarnya, yang tidak akan disebut kalau kamu bertanya "kompetensi apa yang dibutuhkan?".

## Menulis pernyataan tugas

Rumusnya: **kata kerja + objek + untuk apa**.

| Kabur | Jelas |
|---|---|
| Bertanggung jawab atas data karyawan | Memperbarui data karyawan di sistem setiap hari supaya payroll tidak salah bayar |
| Membantu rekrutmen | Menjadwalkan wawancara dan mengabari kandidat dalam dua hari kerja |
| Mengurus laporan | Menyusun laporan turnover bulanan untuk rapat direksi |

Hindari "membantu", "terlibat dalam", dan "dan lain-lain". Kata-kata itu yang nanti dipakai saat orang saling melempar tanggung jawab.

## Memilih tugas yang inti

Kamu akan mendapat 20 sampai 40 pernyataan. Minta pemegang jabatan dan atasannya memberi nilai 1 sampai 5 untuk dua hal: seberapa **penting** dan seberapa **sering**. Di Excel, dengan Penting di B dan Sering di C:

```
D2  Bobot   =B2*2+C2
```

Kepentingan dikali dua supaya tugas langka yang akibatnya besar tidak kalah oleh rutinitas. Contoh untuk Analis Data SDM:

| Tugas | Penting | Sering | Bobot |
|---|---:|---:|---:|
| Menyusun laporan turnover bulanan | 5 | 3 | 13 |
| Memeriksa kewajaran data payroll | 5 | 3 | 13 |
| Menjawab permintaan data manajer | 3 | 5 | 11 |
| Memperbarui dashboard | 3 | 4 | 10 |
| Mengarsipkan formulir | 1 | 4 | 6 |

Ambil 6 sampai 10 teratas. Uraian jabatan berisi tiga puluh tugas tidak akan dibaca siapa pun.

## Dari tugas ke syarat orang

Untuk setiap tugas inti, tanyakan: apa yang harus diketahui atau dikuasai seseorang untuk mengerjakannya? Lalu pisahkan mana yang wajib **sejak hari pertama** dan mana yang bisa dilatih dalam tiga bulan.

| Tugas | Syarat | Kapan harus bisa |
|---|---|---|
| Laporan turnover | Excel: PivotTable dan COUNTIFS | hari pertama |
| Laporan turnover | paham rumus turnover perusahaan | bisa dilatih |
| Menjawab manajer | menjelaskan angka dengan bahasa sederhana | hari pertama |
| Dashboard | Power BI | bisa dilatih |

Hanya kolom "hari pertama" yang masuk lowongan sebagai syarat wajib. Sisanya nilai tambah. Dengan cara ini daftar syarat biasanya menyusut separuh, dan jumlah pelamar yang cocok naik.

## Menguji setiap syarat

Satu pertanyaan cukup: **apakah orang tanpa syarat ini pasti gagal?** Kalau jawabannya "belum tentu", hapus.

- *Minimal S1 semua jurusan.* Kenapa S1 kalau jurusannya bebas? Kemungkinan yang dicari sebenarnya kemampuan menulis atau berpikir runtut. Uji langsung dengan tugas kecil.
- *Usia maksimal 27 tahun.* Hampir tidak pernah berhubungan dengan pekerjaannya. Surat Edaran Menaker Nomor M/6/HK.04/V/2025 melarang diskriminasi dalam rekrutmen, termasuk batas usia yang tidak terkait kebutuhan jabatan.
- *Pengalaman 3 tahun.* Tiga tahun mengerjakan apa? Ganti dengan "pernah menyusun laporan bulanan dari data mentah".

## Contoh uraian jabatan

> **Analis Data SDM** · melapor ke Manajer HR
>
> **Tujuan jabatan:** memastikan keputusan tentang karyawan dibuat dengan angka yang benar.
>
> **Tugas inti**
>
> 1. Menyusun laporan turnover, headcount, dan absensi setiap bulan untuk rapat direksi.
> 2. Memeriksa kewajaran data payroll sebelum dibayar.
> 3. Menjawab permintaan data dari manajer dalam dua hari kerja.
> 4. Menjaga definisi metrik dan dashboard supaya seragam.
>
> **Wewenang:** boleh menahan laporan kalau datanya belum lolos pemeriksaan. Tidak berwenang membuka data gaji perorangan ke luar tim HR.
>
> **Ukuran berhasil:** laporan terbit paling lambat tanggal 5, tanpa koreksi setelah rapat.
>
> **Syarat hari pertama:** PivotTable dan COUNTIFS, menjelaskan angka ke orang awam, menjaga kerahasiaan.
>
> **Bisa dipelajari di sini:** SQL, Power BI, definisi metrik perusahaan.

Satu halaman. Ada tujuan, wewenang, dan ukuran berhasilnya. Tiga bagian itu yang paling sering hilang, padahal dari sanalah KPI disusun.

## Kompetensi yang bisa diamati

"Komunikatif" tidak bisa dinilai. Tulis sebagai perilaku yang bertingkat, supaya dua penilai yang berbeda memberi nilai yang mirip:

| Tingkat | Menjelaskan angka |
|---|---|
| 1 | Membacakan angka dari tabel |
| 2 | Menjelaskan arti angka dan perbandingannya |
| 3 | Menyesuaikan penjelasan dengan pendengar, dan mengecek pemahamannya |
| 4 | Mengubah pertanyaan kabur jadi analisis, lalu mengajak pendengar mengambil keputusan |

Untuk satu jabatan, cukup empat sampai enam kompetensi. Rubrik ini bisa langsung dipakai di wawancara terstruktur dan penilaian kinerja.

## Menilai bobot jabatan

Sekarang pertanyaan yang sulit: siapa yang seharusnya digaji lebih tinggi, Staf Pajak atau Supervisor Gudang? Menebak berarti mengundang pertengkaran. **Sistem poin** membuat alasannya terlihat.

1. Pilih faktor yang dihargai perusahaan, beri bobot sampai jumlahnya 100 persen.
2. Nilai tiap jabatan 1 sampai 5 di setiap faktor, bersama panel berisi tiga sampai lima orang.
3. Hitung poinnya. Di file latihan: nilai tertimbang dikali 200.

Buka sheet Bobot_Jabatan. Bobotnya Pengetahuan 35 persen, Masalah 25, Tanggung jawab 30, Kondisi kerja 10:

| Jabatan | Poin | Grade | Gaji sekarang | Menurut garis | Selisih |
|---|---:|---:|---:|---:|---:|
| Manajer Keuangan | 920 | 4 | 26.500.000 | 21.380.000 | +24% |
| Supervisor Sales | 690 | 3 | 13.200.000 | 12.790.000 | +3% |
| Analis Data | 620 | 3 | 9.600.000 | 10.930.000 | -12% |
| Supervisor Gudang | 600 | 3 | 9.100.000 | 10.460.000 | -13% |
| Staf Pajak | 570 | 2 | 8.300.000 | 9.780.000 | -15% |
| Rekruter | 500 | 2 | 7.800.000 | 8.360.000 | -7% |
| Admin HR | 320 | 1 | 6.200.000 | 5.590.000 | +11% |
| Operator Gudang | 260 | 1 | 5.700.000 | 4.890.000 | +17% |

"Menurut garis" adalah gaji yang wajar untuk poin sebesar itu kalau perusahaan konsisten dengan dirinya sendiri. Cara membacanya:

- **Staf Pajak dan Supervisor Gudang** dibayar jauh di bawah bobotnya. Mereka calon resign berikutnya.
- **Operator Gudang** di atas garis karena ada batas upah minimum. Itu wajar, bukan kesalahan.
- **Manajer Keuangan** di atas garis. Bisa karena pasar, bisa karena sejarah. Cari alasannya sebelum ada yang bertanya.

Yang dinilai adalah **jabatannya, bukan orangnya**. Kinerja orang masuk lewat posisi gajinya di dalam rentang, seperti compa-ratio di modul Gaji dan aturan kerja. UU Nomor 27 Tahun 2026 mewajibkan perusahaan menyusun struktur dan skala upah, dan sistem poin adalah salah satu cara menyusunnya.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Uraian jabatan tidak pernah dibuka lagi | terlalu panjang, tidak dipakai di proses lain | satu halaman, jadikan dasar KPI dan lowongan |
| Semua jabatan "penting sekali" | penilai menilai orangnya | tutup nama pemegangnya saat menilai |
| Syarat terlalu tinggi, pelamar sedikit | syarat tidak pernah diuji | tanyakan "pasti gagal?" untuk setiap syarat |
| Pemegang jabatan menolak hasilnya | tidak dilibatkan | minta ia membaca dan mengoreksi drafnya |

## Latihan HR-09

:::soal 9.1 teks
Perbaiki pernyataan tugas ini: "Terlibat dalam kegiatan pelatihan karyawan dan hal-hal lain yang berhubungan."
---
Contoh: "Menyiapkan ruang, peserta, dan materi pelatihan supaya kelas mulai tepat waktu", dan "Mengirim evaluasi ke peserta dalam sehari setelah pelatihan untuk menilai hasilnya". Satu kalimat kabur biasanya menyembunyikan dua atau tiga tugas.
:::

:::soal 9.2 teks
Buka sheet Bobot_Jabatan. Ubah bobot Kondisi kerja dari 10 persen jadi 25 persen, dan Pengetahuan dari 35 jadi 20. Jabatan mana yang poinnya paling banyak naik, dan apa artinya?
---
Operator Gudang, dari 260 jadi 350 poin, disusul Supervisor Gudang yang tetap 600. Jabatan yang kondisi kerjanya berat naik, sedangkan yang bertumpu pada pengetahuan turun, misalnya Analis Data dari 620 jadi 530. Memilih bobot berarti memilih apa yang dihargai perusahaan. Itu keputusan direksi, bukan keputusan Excel.
:::

:::soal 9.3 teks
Sebuah lowongan admin toko mensyaratkan: S1, usia maksimal 25, pengalaman 2 tahun, bisa Excel, jujur. Pertahankan, ubah, atau hapus masing-masing, beserta alasannya.
---
S1: hapus, tugasnya bisa dikerjakan lulusan SMA/SMK. Usia 25: hapus, tidak berhubungan dengan pekerjaan dan berisiko diskriminatif. Pengalaman 2 tahun: ubah jadi "pernah mencatat penjualan atau stok". Excel: pertahankan, tapi sebutkan tingkatnya, lalu uji dengan tugas 10 menit. Jujur: hapus dari daftar syarat karena tidak bisa dibuktikan dari lamaran. Periksa lewat referensi dan sistem kontrol kas.
:::

**9.4 (praktik)** Wawancarai satu orang tentang pekerjaannya selama 30 menit dengan sepuluh pertanyaan di atas. Tulis uraian jabatan satu halaman, lalu minta ia mengoreksinya. Catat berapa banyak yang ia ubah.
===KUIS===
?? Apa bedanya uraian jabatan dan spesifikasi jabatan?
= Yang pertama tentang pekerjaannya, yang kedua tentang syarat orangnya
- Yang pertama untuk atasan, yang kedua untuk staf
- Yang pertama ditulis oleh HR, yang kedua ditulis oleh direktur utamanya
- Keduanya sama, hanya beda nama
> Uraian menjawab "apa yang dikerjakan", spesifikasi menjawab "siapa yang bisa".
?? Pernyataan tugas mana yang paling baik?
= Menyusun laporan absensi bulanan untuk rapat direksi
- Bertanggung jawab atas absensi
- Membantu berbagai urusan laporan dan pekerjaan lain-lain
- Terlibat dalam pengelolaan data
> Kata kerja yang jelas, objek, dan tujuannya.
?? Kenapa wawancara pemegang jabatan perlu dikonfirmasi ke atasannya?
= Orang bisa membesarkan atau melupakan bagian pekerjaannya
- Atasan selalu lebih benar
- Karena diwajibkan undang-undang ketenagakerjaan yang baru
- Supaya wawancaranya lebih lama
> Perbedaan jawaban keduanya sering jadi temuan yang paling berguna.
?? Pertanyaan mana yang paling mungkin memunculkan kompetensi yang sebenarnya?
= Ceritakan satu kejadian ketika pekerjaan ini berjalan sangat baik
- Kompetensi apa yang dibutuhkan di jabatan ini
- Apakah Anda orang yang komunikatif
- Berapa lama Anda bekerja di sini
> Itu teknik kejadian penting. Perilaku nyata muncul dari cerita, bukan dari daftar istilah.
?? Cara menguji apakah sebuah syarat layak ditulis sebagai wajib?
= Menanyakan apakah orang tanpa syarat itu pasti gagal
- Melihat apakah perusahaan lain juga menuliskannya
- Menambahkannya supaya pelamar tidak terlalu banyak
- Menanyakan pendapat pemegang jabatan yang lama
> Kalau jawabannya "belum tentu", jadikan nilai tambah atau hapus.
?? Dalam sistem poin, yang dinilai apa?
= Jabatannya, tanpa melihat siapa yang memegangnya
- Kinerja orang yang sedang menjabat selama setahun ini
- Lama bekerja pemegang jabatan
- Gaji pasar untuk jabatan itu
> Kinerja dan pengalaman orang masuk lewat posisi gajinya di dalam rentang.
?? Staf Pajak dibayar 15 persen di bawah garis. Artinya?
= Gajinya lebih rendah dari yang sepadan dengan bobot jabatannya
- Kinerjanya 15 persen di bawah rata-rata staf lain di departemennya
- Ia melanggar aturan pajak
- Poin jabatannya salah hitung
> Garis menunjukkan gaji yang konsisten dengan jabatan lain di perusahaan yang sama.
?? Kenapa Penting diberi bobot lebih besar daripada Sering?
= Tugas langka bisa berakibat besar kalau salah
- Tugas sering selalu mudah
- Supaya jumlah nilainya genap
- Karena Excel mengurutkan dari yang penting
> Menghitung pesangon mungkin jarang, tapi sekali salah akibatnya panjang.
?? Rubrik kompetensi yang baik berisi apa?
= Perilaku yang bisa diamati di tiap tingkat
- Kata sifat seperti komunikatif dan tangguh
- Daftar gelar dan sertifikat
- Skor kepribadian pemegang jabatan
> Dengan perilaku yang jelas, dua penilai akan memberi nilai yang mirip.
?? Berapa banyak tugas inti yang sebaiknya ada di uraian jabatan?
= Sekitar 6 sampai 10
- Sebanyak mungkin supaya lengkap
- Cukup satu
- Tepat 30
> Yang panjang tidak dibaca. Ambil yang bobotnya paling tinggi.
