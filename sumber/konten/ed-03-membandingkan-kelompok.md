<!--
judul: Membandingkan kelompok
ringkas: Kenapa rata-rata dua kelompok bisa menunjuk ke arah yang salah, dan cara membandingkan dengan adil.
-->
# Membandingkan kelompok

**Tujuan modul:** memastikan perbedaan yang kamu temukan bukan akibat dari cara membandingkannya.

Tahun 1973, Universitas California di Berkeley menerima 44% pelamar laki-laki untuk program pascasarjana, dan hanya 35% pelamar perempuan. Kelihatannya jelas ada diskriminasi. Sekelompok ahli statistik lalu memeriksanya per jurusan, dan ceritanya berbalik. Datanya sungguhan, dan sampai sekarang masih dipakai untuk mengajar.

## Rata-rata yang berbalik arah

Ini enam jurusan terbesar:

[[tabel BERK | 0,0,0,0]]

Kalau digabung, laki-laki diterima {{=100*BERKL['p_l']|0}}% dan perempuan {{=100*BERKL['p_p']|0}}%. Sekarang baca per jurusan. Di empat dari enam jurusan, **perempuan** yang lebih sering diterima.

Bagaimana mungkin? Lihat kolom jumlah pelamarnya. Laki-laki ramai-ramai melamar ke jurusan A dan B yang mudah masuknya. Perempuan ramai-ramai melamar ke C sampai F yang ketat. Gabungannya tidak membandingkan laki-laki dan perempuan. Gabungannya membandingkan **jurusan yang mudah dan jurusan yang sulit**.

Ini disebut **paradoks Simpson**. Datanya bisa dibaca di [penjelasan dataset UCBAdmissions](https://search.r-project.org/R/refmans/datasets/html/UCBAdmissions.html), dan ikut terpasang di aplikasi R.

> Sebelum membandingkan dua rata-rata, tanyakan: **apa lagi yang berbeda di antara kedua kelompok ini?** Lalu pecah menurut itu.

## Bertahan atau hilang

Memecah tidak selalu membalikkan cerita. Kadang justru menguatkannya. Di toko ini, pesanan COD dibatalkan 10,5%, pembayaran lain 4,3%. Apakah karena COD lebih banyak dipakai di luar Jawa, yang ongkirnya mahal?

[[tabel CODW | 1,1]]

Perbedaannya **bertahan** di kedua wilayah. Jadi COD memang berhubungan dengan pembatalan, di mana pun pembelinya. Temuan ini jauh lebih kuat daripada sebelumnya, karena satu penjelasan lain sudah disingkirkan.

Ada tiga kemungkinan setelah memecah data:

- **Bertahan:** temuanmu makin kuat.
- **Mengecil atau hilang:** yang sebenarnya berpengaruh adalah pemecahnya.
- **Berbalik:** hampir saja kamu salah lapor.

## Pembanding yang adil

| Yang dibandingkan | Yang membuatnya tidak adil | Perbaikannya |
|---|---|---|
| Total penjualan dua cabang | jumlah pembelinya beda | bagi dengan jumlah pembeli |
| Karyawan baru dan lama | lama bekerjanya beda | bandingkan pada bulan ke-6 masing-masing |
| Sebelum dan sesudah pelatihan | hal lain juga berubah | tambah kelompok yang tidak dilatih |
| Yang ikut dan tidak ikut program | yang ikut memang lebih rajin | undi siapa yang ikut dulu |
| Kita dan pesaing | definisinya beda | samakan definisinya, atau jangan dibandingkan |

## Yang terburuk selalu membaik

Tiap bulan, ambil tiga tenaga penjual dengan pencapaian terendah. Tidak ada pelatihan, tidak ada teguran. Lihat saja bulan berikutnya:

[[batang Pencapaian target tiga terendah dan tiga tertinggi, lalu bulan berikutnya (%) | REGR | 0 | Tiga terendah;Terendah, bulan berikutnya | Rata-rata sepuluh pasang bulan di sheet Tim_Sales.]]

Yang terendah naik dari {{=REGR.iloc[0]|0}}% ke {{=REGR.iloc[1]|0}}%. Yang tertinggi turun dari {{=REGR.iloc[2]|0}}% ke {{=REGR.iloc[3]|0}}%. Tanpa sebab apa pun. Bulan yang sangat buruk biasanya sebagian memang karena sial, dan kesialan itu tidak ikut terbawa ke bulan berikutnya.

Namanya **regresi ke rata-rata**. Akibatnya di kantor serius: orang yang ditegur setelah bulan terburuknya hampir pasti membaik, dan manajernya yakin tegurannya manjur. Orang yang dipuji setelah bulan terbaiknya hampir pasti menurun, dan manajernya menyimpulkan pujian itu merusak. Dua-duanya salah.

Kalau sebuah program dijalankan untuk yang terburuk, selalu bandingkan dengan yang **sama buruknya** tapi tidak ikut program.

## Hubungan belum tentu sebab

Karyawan yang jam pelatihannya lebih banyak punya engagement lebih tinggi. Ada empat penjelasan yang sama-sama masuk akal:

1. Pelatihan membuat orang lebih bersemangat.
2. Orang yang bersemangat lebih sering mendaftar pelatihan.
3. Departemen yang anggarannya besar memberi keduanya.
4. Kebetulan.

Data yang sama cocok dengan keempatnya. Yang bisa kamu lakukan: singkirkan nomor 4 dengan uji statistik, periksa nomor 3 dengan memecah per departemen, periksa nomor 2 dengan melihat mana yang terjadi lebih dulu. Untuk memastikan nomor 1, undi siapa yang dilatih lebih dulu.

Di laporan, pilih katanya dengan hati-hati. "Berhubungan dengan" dan "lebih sering pada" selalu aman. "Menyebabkan", "meningkatkan", dan "karena" butuh percobaan.

## Berapa banyak di tiap kelompok

"Kota dengan retensi terbaik adalah Balikpapan." Berapa orang? Kelompok kecil selalu mengisi **kedua** ujung peringkat, terbaik dan terburuk, karena angkanya mudah terlempar. Tiap tabel perbandingan wajib punya kolom banyaknya data. Kalau di bawah 30, beri tanda.

## Kesalahan yang paling sering

- Membandingkan rata-rata gabungan tanpa melihat isinya.
- Memecah ke puluhan kelompok lalu melaporkan yang paling mencolok.
- Membandingkan kelompok yang memilih sendiri untuk ikut.
- Menampilkan persentase tanpa jumlah orangnya.

## Latihan

:::soal 3.1 angka
Rumah sakit A menyembuhkan 90% dari 800 pasien ringan dan 40% dari 200 pasien berat. Rumah sakit B menyembuhkan 95% dari 200 pasien ringan dan 50% dari 800 pasien berat.

? Kesembuhan total A | angka:0 | (720+80)/10 | %
? Kesembuhan total B | angka:0 | (190+400)/10 | %
? Yang lebih baik untuk pasien ringan maupun berat | pilih | B | A;Sama saja
---
A {{0}}%, B {{1}}%. Tapi {{2}} lebih baik di kedua jenis pasien. B terlihat buruk hanya karena menerima lebih banyak pasien berat.
:::

:::soal 3.2 angka
Pakai karyawan **aktif** di [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx).

? Rata-rata gaji Marketing | angka:2 | AK[AK.Departemen=='Marketing'].Gaji_Pokok.mean()/1e6 | juta rupiah
? Rata-rata gaji Operasional | angka:2 | AK[AK.Departemen=='Operasional'].Gaji_Pokok.mean()/1e6 | juta rupiah
? Rata-rata gaji Staff Marketing | angka:2 | AK[(AK.Departemen=='Marketing')&(AK.Level=='Staff')].Gaji_Pokok.mean()/1e6 | juta rupiah
? Rata-rata gaji Staff Operasional | angka:2 | AK[(AK.Departemen=='Operasional')&(AK.Level=='Staff')].Gaji_Pokok.mean()/1e6 | juta rupiah
---
Secara keseluruhan Rp{{0}} juta dan Rp{{1}} juta. Di level Staff Rp{{2}} juta dan Rp{{3}} juta. Selisihnya menyusut, karena sebagian jarak tadi berasal dari Marketing yang punya lebih banyak Supervisor dan Manager.
:::

:::soal 3.3 toko
Periksa apakah pembatalan COD bertahan di tiap **kanal**. Untuk pesanan tahun 2026, tampilkan `kanal`, `cod` (persen batal untuk COD), dan `lainnya` (persen batal untuk yang bukan COD), satu desimal. Urutkan menurut `kanal`.
---
SELECT kanal,
       ROUND(100.0 * AVG(CASE WHEN metode_bayar = 'COD' THEN status = 'Dibatalkan' END), 1) AS cod,
       ROUND(100.0 * AVG(CASE WHEN metode_bayar <> 'COD' THEN status = 'Dibatalkan' END), 1) AS lainnya
FROM pesanan
WHERE waktu >= '2026-01-01'
GROUP BY kanal
ORDER BY kanal;
:::

:::soal 3.4 teks
Karyawan yang ikut kelas yoga kantor absen 30% lebih sedikit. HR ingin mewajibkan yoga untuk semua orang. Apa tanggapanmu?
---
Yang ikut yoga memilih sendiri untuk ikut. Bisa jadi mereka memang lebih sehat, lebih peduli kesehatan, atau pekerjaannya lebih longgar sehingga sempat ikut. Bandingkan dulu absen mereka **sebelum** ikut yoga dengan yang tidak ikut. Kalau dari dulu sudah lebih rendah, yoganya bukan penyebab. Kalau kelasnya penuh dan pesertanya diundi, bandingkan yang terundi dan yang tidak. Itu percobaan yang sudah jadi tanpa biaya tambahan.
:::
