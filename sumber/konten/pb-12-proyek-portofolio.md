<!--
judul: Proyek portofolio
ringkas: Menyelesaikan satu dashboard dari nol, mendokumentasikannya, dan menyiapkan jawaban untuk wawancara.
-->
# Proyek portofolio

**Tujuan modul:** menyelesaikan satu dashboard yang bisa kamu tunjukkan di wawancara, lengkap dengan cerita di balik keputusannya.

**Siapkan:** [toko-powerbi.zip](latihan/toko-powerbi.zip) dan enam sampai sepuluh jam, dibagi beberapa hari. Kerjakan dari file kosong, jangan melanjutkan file latihan.

## Permintaannya

> Tiap Senin saya membuka tujuh laporan dan tetap tidak tahu apakah minggu kemarin bagus. Saya mau satu layar. Kalau baik, saya tutup. Kalau tidak, saya mau langsung tahu harus menelepon siapa.
>
> Bu Ratna, direktur Toko Maju Online

Ini permintaan yang sama dengan proyek [Satu layar untuk direksi](proyek-satu-layar-untuk-direksi.html). Rubrik, angka kunci, dan contoh jawabannya ada di sana. Di modul ini kita membahas cara mengerjakannya di Power BI.

## Tujuh tahap

| Tahap | Selesai kalau |
|---|---|
| 1. Kertas | lima keputusan dan lima angka sudah tertulis |
| 2. Data | tujuh tabel termuat, jumlah barisnya cocok |
| 3. Model | relasi satu arah, ada Kalender, kunci disembunyikan |
| 4. Measure | sepuluh measure cocok dengan angka di bawah |
| 5. Satu layar | kabarnya terbaca dalam lima detik |
| 6. Rincian | drillthrough produk, dan satu halaman per wilayah |
| 7. Catatan | kamus metrik, sumber, dan batasannya |

Jangan pindah ke tahap 5 sebelum tahap 4 cocok. Memperbaiki angka setelah tampilannya jadi selalu lebih lama.

## Angka untuk mencocokkan

Tahun 2026, Januari sampai November:

[[tabel pd.DataFrame({'Nilai':[jual('2026-01-01','2026-11-30')/1e6, laba('2026-01-01','2026-11-30')/1e6, 100*MG26, npes('2026-01-01','2026-11-30'), jual('2026-01-01','2026-11-30')/npes('2026-01-01','2026-11-30')/1e3, 100*(rentang(PS,'2026-01-01','2026-11-30').status=='Dibatalkan').mean(), IKS.pendapatan.sum()/IKS.biaya.sum()]}, index=['Penjualan (juta)','Laba (juta)','Margin (%)','Jumlah pesanan','Nilai per pesanan (ribu)','Pembatalan (%)','ROAS']) | 1]]

Kalau satu saja tidak cocok, cari penyebabnya sebelum lanjut. Biasanya salah satu dari tiga ini: saringan Selesai terlupa, relasi belum tersambung, atau tanggalnya masih berisi jam.

## Cerita yang harus ketemu

Data ini menyimpan beberapa kejadian. Dashboard yang baik membuat minimal tiga di antaranya terlihat tanpa dicari:

- tiga produk terlaris kosong dari 20 Agustus sampai 31 Oktober
- pembatalan luar Jawa melonjak setelah ongkir naik 1 September
- satu produk yang sering dikembalikan sejak Juni
- klik iklan yang meledak tanpa pesanan di bulan Mei

Coba minta seseorang memakai dashboard-mu selama tiga menit. Berapa yang ia temukan sendiri?

## Cara menampilkannya

Perekrut jarang membuka file `.pbix`. Siapkan tiga hal:

1. **Satu gambar** layar utamanya, tajam dan terbaca.
2. **Satu halaman tulisan**: pertanyaannya, tiga temuan, satu usulan, dan apa yang tidak bisa disimpulkan. Sebutkan bahwa datanya fiktif.
3. **Rekaman satu menit** kamu memakai dashboard-nya, sambil berkata "saya melihat ini, lalu saya klik ini, dan ternyata...".

Taruh di GitHub atau situsmu, dengan file `.pbix` sebagai tambahan bagi yang ingin memeriksa.

## Pertanyaan wawancara

**"Apa bedanya measure dan calculated column?"**
Kolom dihitung sekali saat data dimuat dan disimpan per baris, jadi dipakai untuk slicer dan sumbu. Measure dihitung saat ditampilkan mengikuti saringan. Beri contoh margin.

**"Kenapa memakai star schema?"**
Saringannya mengalir jelas dari keterangan ke fakta, angkanya tidak berlipat ganda, dan modelnya lebih ringan. Ceritakan kasus ongkir yang jadi dua kali lipat.

**"Laporanmu lambat. Apa yang kamu lakukan?"**
Ukur dulu dengan Performance analyzer. Kurangi visual, buang kolom yang tidak dipakai, lalu perbaiki measure yang terlama. Pastikan angkanya tetap sama.

**"Direktur bilang angkamu salah. Apa yang kamu lakukan?"**
Tanya angka mana dan dibanding sumber apa. Samakan definisi dan periodenya, lalu telusuri satu contoh sampai ke barisnya. Baru simpulkan siapa yang benar.

## Sertifikasi

Ujian resminya bernama **PL-300: Microsoft Power BI Data Analyst**. Isinya empat bagian: menyiapkan data, membuat model, dan membuat visual masing-masing 25 sampai 30 persen, lalu mengelola dan mengamankan 15 sampai 20 persen. Nilai lulusnya 700. Jalur ini sudah menyentuh sebagian besar materinya, kecuali Copilot, DirectLake, dan sebagian pengelolaan service yang butuh akun kerja.

Sertifikat menolong lolos penyaringan awal, terutama kalau belum punya pengalaman kerja. Tapi kalau harus memilih satu, dashboard yang bisa kamu jelaskan lebih kuat. Baca [panduan resminya](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/pl-300) sebelum mendaftar, karena isinya diperbarui berkala.

## Latihan

:::soal 12.1 angka
Pemeriksaan akhir sebelum dashboard-mu disebut selesai. Semuanya untuk **Oktober 2026**.

? Penjualan | angka:1 | bln('2026-10')/1e6 | juta rupiah
? Pertumbuhan dari Oktober 2025 | angka:1 | 100*(bln('2026-10')/bln('2025-10')-1) | %
? Pembatalan di luar Jawa | angka:1 | batal(True,'2026-10-01','2026-10-31') | %
? ROAS | angka:2 | (lambda x: x.pendapatan.sum()/x.biaya.sum())(IK[(IK.t>='2026-10-01')&(IK.t<='2026-10-31')]) | kali
? Kategori dengan penurunan terbesar dibanding Juli 2026 | teks | (lambda a,b: (a-b).idxmin())(rentang(OK_,'2026-10-01','2026-10-31').groupby('kategori').nilai.sum(), rentang(OK_,'2026-07-01','2026-07-31').groupby('kategori').nilai.sum()) | 
---
Penjualan Rp{{0}} juta, tumbuh {{1}} persen, pembatalan luar Jawa {{2}} persen, ROAS {{3}}, dan kategori yang paling turun {{4}}. Kalau kelimanya cocok, modelmu bisa dipercaya.
:::

:::soal 12.2 teks
Tulis tulisan satu halaman untuk portofoliomu. Minta satu orang di luar bidang data membacanya, lalu minta ia menceritakan ulang isinya.
---
Kalau ia bisa menyebut masalahnya, temuannya, dan usulannya tanpa melihat lagi, tulisannya berhasil. Kalau yang ia ingat hanya "pakai Power BI", tulisannya masih tentang alatnya, belum tentang masalahnya.
:::
