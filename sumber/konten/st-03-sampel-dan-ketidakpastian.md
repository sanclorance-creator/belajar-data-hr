<!--
judul: Sampel dan ketidakpastian
ringkas: Dari sebagian orang, seberapa yakin kita tentang semuanya, dan berapa orang yang harus ditanya.
-->
# Sampel dan ketidakpastian

**Tujuan modul:** menyebut sebuah angka beserta seberapa jauh ia bisa meleset.

Mencicipi satu sendok sudah cukup untuk tahu sepanci sup terlalu asin atau tidak. Syaratnya cuma satu: diaduk dulu. Sendoknya tidak perlu lebih besar kalau pancinya lebih besar. Hampir semua isi modul ini ada di dua kalimat itu.

## Mengaduk lebih penting daripada sendok besar

**Populasi** adalah semua yang ingin kamu ketahui. **Sampel** adalah yang sempat kamu lihat. Sampel yang bagus dipilih **acak**: tiap anggota populasi punya kesempatan yang sama untuk terpilih.

| Cara memilih | Contohnya | Masalahnya |
|---|---|---|
| Acak sederhana | nomor pelanggan diundi | tidak ada, asalkan daftarnya lengkap |
| Acak berstrata | 50 orang diundi dari tiap cabang | harus ditimbang lagi saat digabung |
| Yang mudah ditemui | orang yang lewat di depan kantin | yang jarang ke kantin tidak pernah ditanya |
| Yang mau menjawab | tautan survei di grup | yang marah dan yang sangat puas lebih rajin menjawab |

Di Excel, sampel acak dibuat dengan menambah kolom `=RAND()`, mengurutkan menurut kolom itu, lalu mengambil baris teratas. Tempel dulu hasilnya sebagai nilai supaya tidak berubah terus.

Kesalahan cara memilih disebut **bias**, dan bias tidak bisa disembuhkan dengan menambah orang. Survei kepuasan yang hanya sampai ke karyawan yang masih bekerja tidak akan pernah menemukan alasan orang keluar, sebanyak apa pun yang menjawab.

## Kalau diulang, hasilnya berubah

Rata-rata belanja {{=len(RFM)|0}} pembeli toko ini Rp{{=RFM.M.mean()/1e3|0}} ribu. Kita tahu karena punya data semuanya. Sekarang pura-pura tidak tahu, dan ambil 100 orang secara acak. Rata-ratanya? Tergantung siapa yang terambil. Kuulangi 2.000 kali:

[[histo Rata-rata belanja dari 100 orang, diulang 2.000 kali | SIMM | 600<=x<900 | Rata-rata sampel (ribu rupiah), tiap batang Rp50.000 | Nilai yang sebenarnya Rp750 ribu. Sebagian besar sampel meleset kurang dari Rp150 ribu.]]

Perhatikan dua hal. Pertama, tebakannya berkumpul di sekitar jawaban yang benar. Kedua, bentuknya lonceng, padahal belanja tiap orang sangat miring. Itu selalu terjadi kalau sampelnya cukup besar, dan karena itu rumus-rumus berikutnya bisa dipakai hampir di mana saja.

## Seberapa jauh melesetnya

Lebar lonceng tadi disebut **galat baku** (*standard error*, SE), dan tidak perlu mengulang 2.000 kali untuk mengetahuinya:

> **SE = simpangan baku ÷ √banyaknya data**

Simpangan baku belanja Rp941 ribu. Untuk 100 orang: 941 ÷ 10 = Rp94 ribu. Persis lebar lonceng di gambar.

Tanda akar itu penting. Supaya SE-nya **separuh**, sampelnya harus **empat kali** lebih banyak. Dari 100 ke 400 orang membantu banyak. Dari 10.000 ke 10.300 hampir tidak terasa.

## Selang kepercayaan

Daripada menyebut satu angka, sebutkan rentangnya:

> **Selang 95% ≈ rata-rata ± 2 × SE**

Dari satu sampel berisi 100 orang, rata-ratanya Rp760 ribu dan SD-nya Rp1.026 ribu. SE = 103, jadi selangnya 760 ± 205, yaitu **Rp555 ribu sampai Rp965 ribu**. Nilai yang sebenarnya, Rp750 ribu, memang ada di dalamnya.

Artinya: kalau cara ini diulang berkali-kali, sekitar 95 dari 100 selang yang dihasilkan memuat nilai yang benar. Di kantor, cukup katakan "rata-ratanya sekitar Rp760 ribu, bisa meleset sampai Rp200 ribu".

Untuk **persentase**, rumusnya:

> **SE = √(p × (1 − p) ÷ n)**

Dari 692 pembeli baru bulan Agustus, 37,4% kembali dalam 90 hari. SE = √(0,374 × 0,626 ÷ 692) = 1,8%. Selangnya 37,4 ± 3,6, yaitu **34% sampai 41%**. Jadi kalau bulan sebelumnya 34,3%, kenaikannya belum bisa dirayakan.

Di Excel: `=2*SQRT(B2*(1-B2)/B3)`, dengan persentase di B2 dan banyaknya orang di B3.

## Berapa orang yang harus ditanya

Balik rumusnya. Tentukan dulu mau meleset paling banyak berapa (*margin of error*, e). Untuk persentase, dengan keadaan terburuk p = 50%:

> **n = 1 ÷ e²** (pembulatan yang aman dari 0,96 ÷ e²)

[[tabel NSAMP | 0,0]]

Kolom terakhir untuk populasi kecil, misalnya perusahaan berisi 800 orang. Kalau populasinya puluhan ribu ke atas, besarnya hampir tidak berpengaruh. Itulah sendok dan panci tadi: survei 1.100 orang cukup untuk kota kecil maupun untuk seluruh Indonesia, asalkan acak.

Di skripsi kamu mungkin mengenal **rumus Slovin**, n = N ÷ (1 + N × e²). Itu rumus yang sama, dengan p = 50% dan angka 1,96 dibulatkan jadi 2. Untuk 800 orang dan e = 5%, Slovin memberi {{=800/(1+800*.0025)|0}}, tabel di atas {{=NSAMP.iloc[1,1]|0}}. Slovin hanya cocok untuk memperkirakan **persentase** dari sampel acak. Untuk membandingkan dua kelompok, hitungannya lain dan ada di ST-04.

## Hati-hati dengan potongan kecil

Survei 400 orang punya margin 5%. Kalau dipecah per cabang jadi 20 orang, margin tiap cabang melonjak jadi sekitar {{=100*2*(.25/20)**.5|0}}%. "Cabang Bekasi paling puas, 85%" dari 20 orang bisa jadi hanya undian. Tentukan dari awal potongan mana yang akan dilaporkan, dan pastikan tiap potongan cukup orangnya.

## Kesalahan yang paling sering

- Mengira 30 orang selalu cukup. Tiga puluh cukup supaya loncengnya terbentuk, bukan supaya jawabannya tepat.
- Menulis "95% yakin nilainya di dalam selang ini" seolah-olah selangnya pasti benar. Lima dari seratus selang meleset, dan kamu tidak tahu yang mana.
- Menghitung selang kepercayaan untuk data seluruh karyawan. Kalau semuanya sudah dihitung, tidak ada yang diperkirakan.
- Melaporkan tingkat jawaban survei hanya kalau tinggi. Tingkat jawaban 20% harus disebut, karena 80% yang diam mungkin berpikir lain.

## Latihan

:::soal 3.1 angka
Dari 250 responden acak, 30% menyatakan akan merekomendasikan kantornya.

? SE | angka:1 | 100*(.3*.7/250)**.5 | %
? Batas bawah selang 95% (pakai ± 2 SE) | angka:1 | 30-200*(.3*.7/250)**.5 | %
? Batas atas | angka:1 | 30+200*(.3*.7/250)**.5 | %
---
SE {{0}}%, jadi selangnya {{1}}% sampai {{2}}%. Kalau tahun lalu 27%, belum ada bukti bahwa keadaannya membaik.
:::

:::soal 3.2 angka
Rata-rata nilai 64 transaksi acak Rp180.000 dengan SD Rp96.000.

? SE | angka:0 | 96000/8 | rupiah
? Lebar kemungkinan meleset (2 SE) | angka:0 | 24000 | rupiah
? Banyak transaksi supaya melesetnya paling banyak Rp10.000 | angka:0 | math.ceil((2*96000/10000)**2) | transaksi
---
SE Rp{{0}}, jadi bisa meleset sampai Rp{{1}}. Supaya hanya Rp10.000, butuh (2 × 96.000 ÷ 10.000)² = {{2}} transaksi.
:::

:::soal 3.3 angka
Kampus dengan 2.400 mahasiswa. Kamu ingin tahu persentase yang bekerja sambil kuliah, dengan margin 5%.

? Jumlah responden, rumus Slovin | angka:0~1 | math.ceil(2400/(1+2400*.0025)) | orang
? Kalau marginnya diperketat jadi 3% | angka:0~1 | math.ceil(2400/(1+2400*.0009)) | orang
? Undangan yang harus dikirim untuk margin 5%, kalau biasanya 40% yang menjawab | angka:0~3 | math.ceil(2400/(1+2400*.0025)/.4) | orang
---
{{0}} orang untuk 5%, {{1}} orang untuk 3%. Karena hanya 40% yang menjawab, undangannya {{2}}. Tetap undi siapa yang diundang, dan hubungi ulang yang belum menjawab, supaya yang rajin saja tidak mendominasi.
:::

:::soal 3.4 teks
Sebuah aplikasi punya nilai 4,9 dari 12.000 ulasan. Ulasannya diminta tepat setelah pembeli mendapat potongan harga. Bolehkah disebut "pembeli kami sangat puas"?
---
Jumlahnya besar, jadi angka 4,9 itu sangat pasti **untuk orang yang diminta pada saat itu**. Masalahnya di cara memilihnya: orang yang baru mendapat potongan sedang senang, dan yang kecewa tidak pernah sampai ke halaman itu. Dua belas ribu orang tidak menghapus bias. Minta ulasan ke pembeli yang diundi, beberapa hari setelah barangnya sampai, lalu bandingkan.
:::
