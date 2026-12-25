<!--
judul: Pusat dan sebaran
ringkas: Kenapa satu angka rata-rata sering menipu, dan angka apa yang harus menemaninya.
-->
# Pusat dan sebaran

**Tujuan modul:** meringkas ribuan angka jadi dua atau tiga angka tanpa menyesatkan siapa pun.

"Rata-rata belanja pembeli kita Rp264.000." Tim marketing lalu membuat promo untuk belanja sekitar Rp264.000. Hasilnya mengecewakan. Sebabnya sederhana: kebanyakan pembeli belanjanya **di bawah** angka itu. Bukan rata-ratanya yang salah, tapi pemakaiannya.

## Tiga cara menyebut "yang biasa"

| Ukuran | Artinya | Di Excel |
|---|---|---|
| **Mean** (rata-rata) | jumlah semuanya dibagi banyaknya | `AVERAGE` |
| **Median** | nilai orang yang berdiri di tengah setelah diurutkan | `MEDIAN` |
| **Modus** | nilai yang paling sering muncul | `MODE.SNGL` |

Ini sebaran nilai 23.332 pesanan tahun 2026:

[[histo Nilai pesanan toko online, 2026 | HISTP | x==250 | Nilai pesanan (ribu rupiah), tiap batang Rp50.000 | Batang terang adalah tempat rata-ratanya. Puncaknya jauh di sebelah kiri.]]

Rata-ratanya Rp{{=OK26P.mean()|0}}, mediannya Rp{{=OK26P.median()|0}}. {{=100*(OK26P<OK26P.mean()).mean()|0}}% pesanan berada di bawah rata-rata. Beberapa pesanan yang sangat besar menarik rata-rata ke kanan, tapi tidak bisa menggeser orang yang berdiri di tengah.

> Kalau mean jauh lebih besar daripada median, datanya **miring ke kanan**. Gaji, harga rumah, dan belanja hampir selalu begini. Pakai median untuk menyebut "yang biasa".

## Kapan rata-rata tetap dipakai

Median bagus untuk menggambarkan orang. Tapi untuk **menghitung uang**, yang dipakai rata-rata. Kalau ada 2.000 pesanan bulan depan, perkiraan penjualannya 2.000 × rata-rata. Dikalikan median, hasilnya jauh terlalu kecil, karena pesanan besar yang jarang itu ikut membayar.

Aturan praktisnya:

- Menggambarkan yang biasa: **median**.
- Memperkirakan total: **mean**.
- Kategori, seperti ukuran baju yang paling laku: **modus**.

## Dua tim, rata-rata sama

Dua kurir sama-sama butuh rata-rata 3 hari untuk mengantar. Kurir A selalu 3 hari. Kurir B kadang 1 hari, kadang 7. Mana yang kamu pilih untuk kado ulang tahun? Rata-rata tidak bisa menjawab itu. Yang menjawab adalah **sebaran**.

**Simpangan baku** (*standard deviation*, SD) kira-kira berarti "biasanya, satu data berjarak sejauh ini dari rata-ratanya". Menghitungnya dengan tangan sekali saja membuat artinya melekat. Data: 2, 4, 4, 6.

1. Rata-ratanya 4.
2. Jarak tiap angka: −2, 0, 0, 2.
3. Kuadratkan: 4, 0, 0, 4. Jumlahnya 8.
4. Bagi dengan banyaknya data dikurangi satu: 8 ÷ 3 = 2,67.
5. Akarkan: **1,63**.

Di Excel cukup `=STDEV.S(A2:A5)`. Huruf S berarti sampel. `STDEV.P` membagi dengan banyaknya data, dan dipakai kalau datamu memang seluruh populasi. Untuk data ratusan baris, keduanya hampir sama.

## Kuartil, untuk data yang miring

SD ikut ditarik oleh nilai yang ekstrem, seperti rata-rata. Untuk data miring, pakai **kuartil**. Urutkan datanya lalu potong jadi empat bagian yang sama banyak:

- **Q1**: 25% di bawahnya. Rp{{=OK26P.quantile(.25)|0}}
- **Q2**: sama dengan median. Rp{{=OK26P.median()|0}}
- **Q3**: 75% di bawahnya. Rp{{=OK26P.quantile(.75)|0}}

Jarak Q3 dan Q1 disebut **IQR**, dan berisi separuh data yang di tengah. Jadi kalimat yang jujur untuk toko ini: "Separuh pesanan bernilai antara Rp127 ribu dan Rp354 ribu, dengan median Rp216 ribu." Kalimat itu jauh lebih berguna bagi tim marketing daripada satu angka Rp264.000.

Di Excel: `=QUARTILE.INC(A2:A23333,1)`. Untuk batas lain, misalnya 90%, pakai `=PERCENTILE.INC(rentang,0.9)`.

## Satu orang bisa mengubah segalanya

Dari 179 karyawan aktif di data HR, rata-rata gajinya Rp{{=AK.Gaji_Pokok.mean()/1e6|1}} juta dan mediannya Rp{{=AK.Gaji_Pokok.median()/1e6|2}} juta. Di departemen Keuangan yang hanya berisi 21 orang, jaraknya lebih ekstrem:

[[tabel GAJID | 0,1,1,1]]

Median Keuangan setara departemen lain, tapi rata-ratanya jauh lebih tinggi, dan SD-nya hampir sebesar rata-ratanya. Itu tanda pasti bahwa ada satu atau dua gaji yang sangat besar. Kalau kamu melapor "gaji rata-rata Keuangan Rp11,9 juta", staf Keuangan yang gajinya Rp8 juta akan bertanya-tanya siapa yang mendapat sisanya.

## Membandingkan sebaran yang satuannya beda

SD gaji Rp5 juta, SD hari absen 1,9 hari. Mana yang lebih beragam? Bagi SD dengan rata-ratanya. Hasilnya disebut **koefisien variasi**:

- Gaji: 5,9 ÷ 10,6 = {{=100*AK.Gaji_Pokok.std()/AK.Gaji_Pokok.mean()|0}}%
- Hari absen: 1,9 ÷ 2,6 = {{=100*AK.Hari_Absen_2026.std()/AK.Hari_Absen_2026.mean()|0}}%

Hari absen lebih beragam dibanding rata-ratanya, walaupun angka SD-nya jauh lebih kecil.

## Kesalahan yang paling sering

- Menyebut rata-rata tanpa banyaknya data. "Rata-rata nilai 4,8" dari tiga orang tidak sama dengan dari tiga ribu.
- Merata-ratakan rata-rata. Rata-rata tiap toko yang dirata-ratakan lagi menyamakan toko kecil dan toko besar.
- Merata-ratakan kode, seperti nomor ID atau kode pos.
- Menghapus nilai ekstrem supaya rata-ratanya bagus. Cari tahu dulu siapa dia.

## Latihan

:::soal 1.1 angka
Hitung untuk karyawan **aktif** di [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx), kolom **Hari_Absen_2026**.

? Rata-rata | angka:2 | AK.Hari_Absen_2026.mean() | hari
? Median | angka:0 | AK.Hari_Absen_2026.median() | hari
? Simpangan baku sampel | angka:2 | AK.Hari_Absen_2026.std() | hari
? Persen karyawan yang absennya lebih dari 5 hari | angka:1 | 100*(AK.Hari_Absen_2026>5).mean() | %
---
Rata-rata {{0}} hari, median {{1}}, SD {{2}}. Hanya {{3}}% yang lebih dari 5 hari. Salin dulu baris yang Status-nya Aktif ke sheet baru supaya rumusnya sederhana.
:::

:::soal 1.2 angka
Waktu antar tujuh paket (hari): 2, 3, 3, 4, 2, 3, 18.

? Mean | angka:1 | (2+3+3+4+2+3+18)/7 | hari
? Median | angka:0 | 3 | hari
? Mean kalau paket yang 18 hari tidak dihitung | angka:2 | 17/6 | hari
---
Mean {{0}} hari, median {{1}}. Tanpa satu paket itu, mean-nya {{2}}. Untuk janji di halaman toko, "biasanya 3 hari" lebih jujur. Untuk memperbaiki layanan, justru paket yang 18 hari itu yang harus diselidiki.
:::

:::soal 1.3 toko
Median tidak ada di SQLite, tapi kuartil bisa dihitung dengan `NTILE`. Dari pesanan `Selesai` tahun 2026, hitung nilai tiap pesanan, bagi jadi empat kelompok, lalu tampilkan `kuartil`, `pesanan`, `terkecil`, dan `terbesar` (dibulatkan).
---
WITH n AS (
  SELECT p.pesanan_id, SUM(i.jumlah * i.harga_satuan * (1 - i.diskon_persen / 100.0)) AS nilai
  FROM pesanan p JOIN item_pesanan i ON i.pesanan_id = p.pesanan_id
  WHERE p.status = 'Selesai' AND p.waktu >= '2026-01-01'
  GROUP BY p.pesanan_id
), k AS (
  SELECT nilai, NTILE(4) OVER (ORDER BY nilai) AS kuartil FROM n
)
SELECT kuartil, COUNT(*) AS pesanan, ROUND(MIN(nilai)) AS terkecil, ROUND(MAX(nilai)) AS terbesar
FROM k GROUP BY kuartil;
:::

:::soal 1.4 teks
Sebuah kampus mengiklankan "gaji rata-rata lulusan kami Rp15 juta". Tiga pertanyaan apa yang kamu ajukan?
---
1. **Berapa mediannya?** Beberapa lulusan yang menjadi direktur sudah cukup menaikkan rata-ratanya.
2. **Berapa orang yang menjawab, dari berapa lulusan?** Yang gajinya besar biasanya lebih senang mengisi survei. Dibahas di ST-03.
3. **Berapa tahun setelah lulus?** Lulusan tahun lalu dan lulusan 20 tahun lalu tidak boleh dicampur.
:::
