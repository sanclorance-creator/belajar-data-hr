<!--
judul: Eksperimen A/B
ringkas: Merancang percobaan yang bisa dipercaya, membaca hasilnya, dan mengenali percobaan yang rusak.
-->
# Eksperimen A/B

**Tujuan modul:** menjawab "apakah perubahan ini benar-benar menolong?" tanpa membohongi diri sendiri.

Toko ini mencoba halaman checkout baru selama 28 hari di bulan Oktober 2026. Separuh pengunjung, dipilih acak, melihat halaman lama (A). Separuhnya melihat yang baru (B). Tim desain yakin B menang. Datanya ada di tabel `sesi`. Mari lihat apakah mereka benar, dan apa arti "menang" yang sebenarnya.

## Kenapa harus acak

Kalau halaman baru dipasang untuk semua orang tanggal 1 November lalu penjualan naik, apa sebabnya? Halamannya? Gajian? Promo 11 November? Tidak ada yang tahu.

Dengan pembagian acak, kedua kelompok mengalami gajian yang sama dan promo yang sama. Satu-satunya hal yang berbeda secara sistematis adalah halamannya. Itulah satu-satunya alasan percobaan ini boleh bicara tentang **sebab**.

## Sebelum mulai: berapa orang

Tentukan **beda terkecil yang ada gunanya**. Kalau konversi naik dari 6,5% ke 6,51%, tidak ada yang akan merayakannya. Misalkan yang berguna adalah naik sepersepuluhnya, 0,65 poin:

> **Orang per kelompok ≈ 16 × p × (1 − p) ÷ d²**

16 × 0,065 × 0,935 ÷ 0,0065² = **{{=16*.065*.935/.0065**2|0}} orang per kelompok**. Rumus cepat ini memberi peluang 80% untuk menemukan beda sebesar itu kalau memang ada.

Lihat apa yang terjadi kalau bedanya lebih kecil:

[[tabel NAB | 0]]

Beda yang dua kali lebih kecil butuh empat kali lebih banyak orang. Karena itu toko kecil sebaiknya menguji perubahan yang **besar**. Mengganti warna tombol bukan pekerjaan untuk toko dengan 200 pengunjung sehari.

## Periksa percobaannya dulu, baru hasilnya

Yang pertama dilihat bukan siapa yang menang, melainkan apakah pembagiannya benar:

```sql run toko
SELECT varian,
       COUNT(*) AS kunjungan,
       SUM(bayar) AS bayar,
       ROUND(100.0 * AVG(bayar), 2) AS konversi
FROM sesi
WHERE tanggal BETWEEN '2026-10-01' AND '2026-10-28'
GROUP BY varian;
```

13.759 dan 13.731. Hampir sama, seperti yang diharapkan dari undian yang adil. Kalau hasilnya 10.400 dan 9.600, jangan lanjutkan. Selisih sebesar itu hampir mustahil terjadi karena kebetulan, jadi ada yang rusak: mungkin halaman B sering gagal dimuat dan kunjungannya tidak tercatat. Pemeriksaan ini disebut *sample ratio mismatch*, dan aturan kasarnya mudah:

> Kalau (selisih²) ÷ (jumlah keduanya) lebih besar dari 11, pembagiannya bermasalah.

Untuk percobaan kita: 28² ÷ 27.490 = 0,03. Aman. Untuk contoh tadi: 800² ÷ 20.000 = 32. Rusak.

## Membaca hasilnya lewat selangnya

A {{=UJIAB()['a']|2}}%, B {{=UJIAB()['b']|2}}%. Selisihnya {{=UJIAB()['d']|2}} poin. Sekarang seberapa pasti:

- Galat baku selisih = √(pA(1−pA)/nA + pB(1−pB)/nB) = {{=UJIAB()['se']|2}} poin
- Selang 95% = {{=UJIAB()['d']|2}} ± 1,96 × {{=UJIAB()['se']|2}} = **{{=UJIAB()['lo']|2}} sampai {{=UJIAB()['hi']|2}} poin**
- p-value {{=UJIAB()['p']|2}}

Selangnya melewati nol. Halaman baru mungkin menaikkan konversi hampir satu poin, mungkin juga sedikit menurunkannya. **Percobaan ini belum bisa menjawab.** Itu bukan sama dengan "halaman baru tidak ada pengaruhnya". Kita butuh 23.000 orang per kelompok, dan baru punya 13.700.

Selang lebih berguna daripada p-value, karena langsung menunjukkan apa yang masih mungkin:

| Selang | Yang dikatakan |
|---|---|
| 0,4 sampai 1,2 poin | B lebih baik, dan bedanya berguna |
| 0,02 sampai 0,08 poin | B lebih baik, tapi bedanya tidak ada gunanya |
| −0,3 sampai 0,9 poin | belum tahu |
| −0,05 sampai 0,06 poin | hampir pasti tidak ada bedanya, pilih yang lebih murah |

## Pecah menurut perangkat

Sebelum percobaan dimulai, tim sudah menulis bahwa halaman baru dirancang untuk layar kecil. Jadi memeriksa HP dan laptop secara terpisah memang sudah direncanakan:

[[tabel ABALAT | 2,2,2,2,2]]

Di **HP** selangnya seluruhnya di atas nol. Halaman baru menolong. Di **laptop** arahnya terbalik, dan selangnya hampir seluruhnya di bawah nol. Rata-rata gabungannya menyembunyikan dua cerita yang berlawanan.

Keputusan yang masuk akal: pasang halaman baru **hanya di HP**, pertahankan yang lama di laptop, dan cari tahu apa yang mengganggu di layar besar.

Yang tidak boleh: memecah data menurut kota, umur, hari, dan sumber setelah melihat hasilnya, lalu melaporkan satu potongan yang menang. Dari dua puluh potongan, satu akan terlihat menang karena kebetulan.

## Bahaya mengintip

Anggap kedua halaman **sama persis**. Tidak ada beda sama sekali. Tim memeriksa hasilnya tiap pagi selama 28 hari dan berhenti begitu p di bawah 0,05. Kusimulasikan 4.000 kali:

[[batang Seberapa sering tim menyatakan "menang" padahal tidak ada bedanya (%) | {'Diperiksa sekali, di akhir':5,'Diperiksa tiap hari':28} | 0 | Diperiksa tiap hari | Padahal batas kesalahan yang dijanjikan hanya 5%.]]

Lebih dari seperempat percobaan akan "menang" tanpa ada pemenangnya. Boleh memantau tiap hari untuk memastikan tidak ada yang rusak. Tidak boleh berhenti lebih awal karena angkanya sedang bagus.

## Ukuran yang dijaga

Satu percobaan punya satu ukuran utama, dan beberapa **ukuran penjaga** yang tidak boleh memburuk: nilai per pesanan, tingkat pembatalan, waktu muat halaman. Halaman baru yang menaikkan konversi dengan menyembunyikan ongkir sampai langkah terakhir akan terlihat menang, sampai pembatalannya dihitung.

## Berapa lama

- **Minimal dua minggu penuh**, supaya tiap hari dalam seminggu terwakili.
- **Jangan mulai saat keadaan khusus**, seperti minggu Lebaran, kecuali memang itu yang mau diuji.
- **Hati-hati dengan yang baru.** Orang mengklik hal baru karena penasaran. Kalau pengaruhnya mengecil dari minggu ke minggu, itu kebaruan, bukan perbaikan.

## Kesalahan yang paling sering

- Menyimpulkan "tidak ada pengaruh" dari percobaan yang orangnya kurang.
- Mengganti ukuran utama setelah melihat hasilnya.
- Membagi menurut hari: Senin halaman lama, Selasa halaman baru. Itu bukan acak.
- Orang yang sama melihat kedua halaman. Undi orangnya, bukan kunjungannya.

## Latihan

:::soal 4.1 angka
Sebuah klinik gigi mengirim pengingat lewat SMS (A) atau WhatsApp (B). Saat ini 70% pasien datang. Mereka ingin menemukan kenaikan 6 poin.

? Orang per kelompok | angka:0 | 16*.7*.3/.06**2 | orang
? Kalau hanya ada 40 janji temu per hari untuk kedua kelompok, lamanya | angka:0 | math.ceil(2*16*.7*.3/.06**2/40) | hari
? Orang per kelompok kalau cukup menemukan kenaikan 10 poin | angka:0 | 16*.7*.3/.1**2 | orang
---
{{0}} orang per kelompok, sekitar {{1}} hari. Kalau hanya peduli pada beda 10 poin, cukup {{2}} orang.
:::

:::soal 4.2 angka
Hasilnya: A 1.000 pasien, 702 datang. B 1.000 pasien, 751 datang.

? Selisih | angka:1 | 4.9 | poin
? Batas bawah selang 95% | angka:1~0.1 | 4.9-196*(.702*.298/1000+.751*.249/1000)**.5 | poin
? Batas atas | angka:1~0.1 | 4.9+196*(.702*.298/1000+.751*.249/1000)**.5 | poin
---
Selisih {{0}} poin, selangnya {{1}} sampai {{2}}. Tidak melewati nol, jadi WhatsApp lebih baik. Seberapa baiknya masih lebar, dari hampir satu poin sampai hampir sembilan.
:::

:::soal 4.3 toko
Untuk percobaan checkout (1 sampai 28 Oktober 2026), tampilkan `perangkat`, `varian`, `kunjungan`, dan `konversi` (persen, dua desimal). Urutkan menurut `perangkat`, lalu `varian`.
---
SELECT perangkat, varian, COUNT(*) AS kunjungan,
       ROUND(100.0 * AVG(bayar), 2) AS konversi
FROM sesi
WHERE tanggal BETWEEN '2026-10-01' AND '2026-10-28'
GROUP BY perangkat, varian
ORDER BY perangkat, varian;
:::

:::soal 4.4 teks
Percobaan tim lain sudah berjalan 5 dari 14 hari. Hasil sementara: B unggul, p = 0,03. Manajer ingin menghentikannya dan memasang B hari ini. Apa jawabanmu?
---
"Kalau kita berhenti setiap kali angkanya sedang bagus, lebih dari seperempat percobaan yang tidak ada bedanya akan terlihat menang. Kita sudah sepakat 14 hari, jadi tunggu 9 hari lagi. Lima hari juga belum mewakili satu minggu penuh, padahal hari kerja dan akhir pekan pembelinya berbeda. Kalau B memang lebih baik, 9 hari menunggu harganya kecil. Kalau ternyata tidak, kita terhindar dari memasang perubahan yang tidak menolong." Satu-satunya alasan berhenti lebih awal: ada yang rusak atau merugikan pembeli.
:::
