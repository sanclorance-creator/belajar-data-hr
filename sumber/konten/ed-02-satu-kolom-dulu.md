<!--
judul: Satu kolom dulu
ringkas: Membaca bentuk sebuah kolom, memutuskan nasib nilai yang aneh, dan meringkasnya dalam satu kalimat.
-->
# Satu kolom dulu

**Tujuan modul:** memahami satu kolom sampai tuntas sebelum menghubungkannya dengan kolom lain.

Rata-rata ongkir toko ini Rp{{=ONGK.mean()|0}}. Coba cari pesanan yang ongkirnya sekitar segitu. Hampir tidak ada. Angka yang paling sering dikutip di rapat ternyata tidak pernah dibayar siapa pun. Kamu tidak akan tahu itu dari tabel, tapi langsung tahu dari satu gambar.

## Lihat bentuknya

**Histogram** membagi angka ke dalam rentang yang sama lebar, lalu menghitung isinya. Ini ongkir 25.511 pesanan tahun 2026:

[[histo Ongkir per pesanan, 2026 | HISTO | 18<=x<20 | Ongkir (ribu rupiah), tiap batang Rp2.000 | Batang terang adalah tempat rata-ratanya. Nyaris kosong.]]

Ada **dua bukit**. Bukit kiri yang tinggi di Rp10.000 sampai Rp18.000, dan bukit kanan yang rendah dan melebar di atas Rp24.000. Dua puncak hampir selalu berarti **dua kelompok yang tercampur**. Di sini Jawa dan luar Jawa. Rata-ratanya jatuh di lembah di antara keduanya, tempat tidak ada siapa-siapa.

Yang harus dilakukan: pisahkan kelompoknya, baru dirata-ratakan. Jawa Rp{{=ONGK[ONGL=='Jawa'].mean()|0}}, luar Jawa Rp{{=ONGK[ONGL!='Jawa'].mean()|0}}. Dua angka itu langsung bisa dipakai.

## Empat bentuk yang perlu dikenali

| Bentuk | Artinya | Langkah berikutnya |
|---|---|---|
| Satu bukit, simetris | satu kelompok yang wajar | rata-rata dan SD aman dipakai |
| Ekor panjang ke kanan | beberapa nilai sangat besar | pakai median dan kuartil |
| Dua bukit | dua kelompok tercampur | cari kolom yang memisahkannya |
| Menumpuk di satu angka | aturan sistem, nilai bawaan, atau batas alat ukur | tanya asalnya, jangan dirata-ratakan |

Bentuk keempat sudah kamu lihat di ED-01: tahun lahir yang menumpuk di 2008. Contoh lain yang sering: ratusan karyawan lahir 1 Januari (nilai bawaan formulir), dan lama telepon yang menumpuk di 60 menit (batas sistem).

## Lebar batang mengubah cerita

Data yang sama, batang yang terlalu lebar:

[[histo Ongkir yang sama, tiap batang Rp20.000 | HISTO20 | False | Ongkir (ribu rupiah) | Dua bukitnya hilang. Kelihatannya hanya ekor yang panjang.]]

Coba tiga lebar yang berbeda sebelum memutuskan. Terlalu lebar menyembunyikan bentuknya. Terlalu sempit membuat gambarnya bergerigi oleh kebetulan. Di Excel: klik grafik histogramnya, lalu **Format Axis > Bin width**.

## Nilai yang jauh sendiri

**Pencilan** (*outlier*) adalah nilai yang jauh dari kawanannya. Aturan yang umum dipakai adalah pagar kuartil:

> **Pagar atas = Q3 + 1,5 × IQR**

Untuk nilai pesanan: 354.125 + 1,5 × 227.344 = **Rp{{=PAGAR|0}}**. Ada {{=(OK26P>PAGAR).sum()|0}} pesanan di atasnya, {{=100*(OK26P>PAGAR).mean()|1}}% dari semuanya.

Banyak tutorial berhenti di sini dan menyuruh menghapusnya. Lihat dulu apa yang ikut terhapus: {{=100*(OK26P>PAGAR).mean()|1}}% pesanan itu menyumbang **{{=100*OK26P[OK26P>PAGAR].sum()/OK26P.sum()|0}}% penjualan**. Pagar kuartil adalah alat untuk **menemukan** yang perlu dilihat, bukan alasan untuk membuangnya.

## Tiga macam pencilan

Buka beberapa barisnya satu per satu. Hampir selalu masuk ke salah satu dari ini:

| Macam | Contohnya di toko ini | Yang dilakukan |
|---|---|---|
| **Salah catat** | harga Rp4.085.000 untuk barang Rp408.500 | perbaiki kalau yakin, buang kalau tidak, catat dua-duanya |
| **Dari kelompok lain** | pesanan percobaan tim teknis, harga Rp1 | pisahkan, karena bukan yang sedang dipelajari |
| **Sungguhan** | seorang pembeli dengan {{=RFM.F.max()|0}} pesanan dalam 22 bulan | biarkan, dan cari tahu siapa dia |

Pembeli terakhir itu membeli rata-rata tiap 11 hari, semua kategori. Bukan kesalahan. Mungkin ia menjual lagi ke tetangganya. Orang seperti itu pantas ditelepon, bukan dihapus.

Kalau ragu, **laporkan dua-duanya**: "Rata-rata Rp264 ribu, atau Rp{{=OK26P[OK26P<=PAGAR].mean()/1e3|0}} ribu tanpa {{=(OK26P>PAGAR).sum()|0}} pesanan terbesar." Pembaca bisa menilai sendiri seberapa besar pengaruhnya.

## Kolom yang berisi kategori

Untuk kategori, histogramnya jadi grafik batang yang diurutkan. Tiga hal yang diperiksa:

- **Ada yang menguasai?** Kalau 92% isinya sama, kolom itu hampir tidak memberi informasi.
- **Ada ekor yang panjang?** Gabungkan yang di bawah 2% jadi "Lainnya".
- **Urutannya punya arti?** Hari, bulan, dan tingkat pendidikan diurutkan menurut artinya, bukan menurut besarnya.

```sql run toko
SELECT metode_bayar, COUNT(*) AS pesanan,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS persen
FROM pesanan
WHERE waktu >= '2026-01-01'
GROUP BY metode_bayar
ORDER BY pesanan DESC;
```

## Satu kalimat per kolom

Latihan terbaik di modul ini: tulis satu kalimat untuk tiap kolom, yang memuat **yang biasa**, **seberapa beragam**, dan **yang aneh**.

> Nilai pesanan biasanya Rp216 ribu, separuhnya antara Rp127 ribu dan Rp354 ribu, dengan ekor panjang sampai Rp2,1 juta.

> Ongkir terbagi dua: sekitar Rp13 ribu di Jawa dan Rp36 ribu di luar Jawa.

> Jam pembelian memuncak dua kali, sekitar tengah hari dan pukul delapan malam.

Kalau tidak bisa menulis kalimatnya, berarti kolomnya belum dipahami. Belum waktunya membuat grafik dua kolom.

## Kesalahan yang paling sering

- Menghapus pencilan supaya gambarnya rapi.
- Memakai rata-rata untuk data yang punya dua bukit.
- Menerima lebar batang bawaan aplikasi tanpa mencoba yang lain.
- Memakai grafik lingkaran untuk tujuh kategori atau lebih.

## Latihan

:::soal 2.1 angka
Pakai **Gaji_Pokok** karyawan aktif di [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx).

? Q3 | angka:0~1 | AK.Gaji_Pokok.quantile(.75) | rupiah
? Pagar atas | angka:0~1 | AK.Gaji_Pokok.quantile(.75)+1.5*(AK.Gaji_Pokok.quantile(.75)-AK.Gaji_Pokok.quantile(.25)) | rupiah
? Karyawan di atas pagar | angka:0 | (AK.Gaji_Pokok>AK.Gaji_Pokok.quantile(.75)+1.5*(AK.Gaji_Pokok.quantile(.75)-AK.Gaji_Pokok.quantile(.25))).sum() | orang
---
Q3 Rp{{0}}, pagar atasnya Rp{{1}}, dan {{2}} orang di atasnya. Buka satu per satu: sepuluh Manager dan lima Supervisor. Itu bukan kesalahan, itu kelompok lain. Bandingkan gaji di dalam level yang sama.
:::

:::soal 2.2 angka
Masih data yang sama, kolom **Jam_Pelatihan_2026**.

? Median | angka:0 | AK.Jam_Pelatihan_2026.median() | jam
? Karyawan aktif yang nol jam | angka:0 | (AK.Jam_Pelatihan_2026==0).sum() | orang
? Selisih mean dan median | angka:2 | AK.Jam_Pelatihan_2026.mean()-AK.Jam_Pelatihan_2026.median() | jam
---
Median {{0}} jam dan selisihnya dengan mean hanya {{2}}, jadi bentuknya cukup simetris. Yang menarik adalah {{1}} orang yang belum pernah dilatih tahun ini. Rata-rata tidak akan pernah menyebut mereka.
:::

:::soal 2.3 toko
Buat histogram jam pembelian dengan SQL: tampilkan `jam` (dua angka, dari `waktu`) dan `pesanan` untuk semua pesanan tahun 2026, urut menurut jam.
---
SELECT SUBSTR(waktu, 12, 2) AS jam, COUNT(*) AS pesanan
FROM pesanan
WHERE waktu >= '2026-01-01'
GROUP BY jam
ORDER BY jam;
:::

:::soal 2.4 teks
Kolom "lama kerja di perusahaan sebelumnya" punya 40% nilai tepat 0, dan sisanya membentuk bukit di sekitar 3 tahun. Apa artinya, dan bagaimana kamu meringkasnya?
---
Ada dua kelompok: orang yang baru pertama kali bekerja, dan orang yang pernah bekerja sebelumnya. Rata-rata gabungannya, misalnya 1,9 tahun, tidak menggambarkan siapa pun. Tulis: "40% belum pernah bekerja sebelumnya. Dari yang pernah, mediannya 3 tahun." Pastikan juga nol itu benar-benar nol, bukan formulir yang dikosongkan.
:::
