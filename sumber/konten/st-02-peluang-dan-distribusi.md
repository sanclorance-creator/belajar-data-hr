<!--
judul: Peluang dan distribusi
ringkas: Cara menghitung seberapa mungkin sesuatu terjadi, dan kapan sebuah kejadian pantas dicurigai.
-->
# Peluang dan distribusi

**Tujuan modul:** membedakan "ini aneh" dan "ini kebetulan" dengan hitungan, bukan dengan perasaan.

Minggu ini toko menjual 20 blender, dan 5 di antaranya dikembalikan. Biasanya hanya 4% yang kembali. Apakah 5 dari 20 itu sial, atau ada yang salah dengan barangnya? Di akhir modul ini kamu bisa menjawabnya dengan satu rumus Excel.

## Peluang adalah perbandingan

Dari 25.511 pesanan tahun 2026, 1.429 dibatalkan. Kalau satu pesanan diambil acak, peluang ia dibatalkan 1.429 ÷ 25.511 = **5,6%**.

Tiga aturan yang paling sering dipakai:

- **Kebalikannya.** Peluang tidak batal = 1 − 5,6% = 94,4%.
- **Dan**, untuk kejadian yang tidak saling memengaruhi: **kalikan**. Peluang dua pesanan orang yang berbeda sama-sama batal: 5,6% × 5,6% = 0,3%.
- **Setidaknya satu:** 1 − peluang tidak ada sama sekali. Peluang ada minimal satu yang batal dari 20 pesanan: 1 − 0,944<sup>20</sup> = {{=100*(1-.944**20)|0}}%.

Aturan ketiga sering mengejutkan orang. Kejadian yang jarang hampir pasti muncul kalau kesempatannya banyak.

## Peluang bersyarat

Sekarang pilih hanya pesanan yang dibayar di tempat (COD):

| | Dibatalkan | Tidak | Jumlah |
|---|---|---|---|
| COD | 561 | 4.789 | 5.350 |
| Lainnya | 868 | 19.293 | 20.161 |
| Jumlah | 1.429 | 24.082 | 25.511 |

**Peluang batal kalau COD** = 561 ÷ 5.350 = **10,5%**. Hampir dua kali lipat rata-rata.

Sekarang balik pertanyaannya. **Peluang COD kalau batal** = 561 ÷ 1.429 = **39%**. Angkanya jauh berbeda, karena penyebutnya berbeda. Menukar keduanya adalah kesalahan yang sangat umum, bahkan di berita. "39% pembatalan berasal dari COD" bukan berarti "39% pesanan COD dibatalkan".

## Alarm yang sering salah

Sebuah sistem mendeteksi transaksi penipuan. Ia menangkap 90% penipuan, dan hanya salah menandai 5% transaksi yang jujur. Kedengarannya hebat. Sebuah transaksi ditandai. Berapa peluang itu benar-benar penipuan?

Kebanyakan orang menjawab 90%. Hitung dengan 10.000 transaksi, kalau 1% di antaranya penipuan:

- 100 penipuan → 90 tertangkap.
- 9.900 jujur → 5% salah ditandai = 495.
- Total ditandai 585. Yang benar-benar penipuan 90 ÷ 585 = **15%**.

Enam dari tujuh alarm ternyata salah. Bukan karena sistemnya buruk, melainkan karena penipuannya jarang. Pola yang sama berlaku untuk model yang menebak karyawan mana yang akan keluar. Selalu tanyakan dulu: **seberapa sering kejadian ini sebenarnya?**

## Berapa kali dari sekian percobaan

Kembali ke blender. Ada 20 percobaan, tiap percobaan punya peluang 4% untuk kembali. Banyaknya yang kembali mengikuti **distribusi binomial**:

[[histo Dari 20 blender yang terjual, berapa yang kembali kalau peluangnya 4% | pd.Series({k: 100*BINOM(k,20,.04) for k in range(8)}) | x>=5 | Banyak blender yang kembali | Tingginya peluang. Untuk lima atau lebih, batangnya hampir tidak kelihatan.]]

Biasanya nol, satu, atau dua. Peluang mendapat lima **atau lebih**:

```
=1-BINOM.DIST(4,20,4%,TRUE)
```

Hasilnya {{=100*(1-sum(BINOM(k,20,.04) for k in range(5)))|1}}%, sekitar 1 dari 1.000. Sangat sulit disebut sial. Berhenti menjualnya dulu, dan buka satu yang dikembalikan.

Kenapa "lima atau lebih", bukan "tepat lima"? Karena enam atau tujuh yang kembali juga akan membuatmu curiga. Yang dihitung adalah semua hasil yang **sama anehnya atau lebih aneh**. Cara berpikir ini sama persis dengan p-value di DA-08.

Binomial boleh dipakai kalau: jumlah percobaannya tetap, hasilnya hanya dua macam, peluangnya sama tiap kali, dan satu tidak memengaruhi yang lain.

## Lonceng yang terkenal

Banyaknya pesanan per hari dari April sampai Juli 2026:

[[histo Pesanan selesai per hari, April sampai Juli 2026 | HISTH | x>=90 | Pesanan per hari, tiap batang selebar 5 | Rata-rata 65, simpangan baku 12.]]

Bentuknya mendekati **distribusi normal**: ramai di tengah, makin sepi ke dua sisi. Untuk bentuk seperti ini ada patokan yang layak dihafal:

- sekitar **68%** hari berada dalam 1 SD dari rata-rata (53 sampai 77),
- sekitar **95%** dalam 2 SD (41 sampai 89),
- hampir semuanya, **99,7%**, dalam 3 SD (29 sampai 101).

Hari dengan 102 pesanan berjarak (102 − 65) ÷ 12 = 3,1 SD. Angka 3,1 ini disebut **skor z**. Di atas 3 berarti sangat jarang. Pantas diperiksa: apakah ada promo, liburan, atau pesanan yang tercatat dua kali?

`=NORM.DIST(90,65,12,TRUE)` memberi peluang sebuah hari berisi 90 pesanan atau kurang. Sebaliknya, `=NORM.INV(0.95,65,12)` menghasilkan {{=65+1.6449*12|0}}: kalau kamu menyiapkan tenaga untuk 85 pesanan sehari, 95 dari 100 hari akan tertangani.

## Jangan memaksakan lonceng

Nilai pesanan di ST-01 miring ke kanan. Kalau dipaksakan normal, dengan rata-rata 264 ribu dan SD 193 ribu, sekitar 9% pesanan "seharusnya" bernilai di bawah nol. Tentu tidak ada.

Sebelum memakai patokan 68 dan 95, gambar dulu histogramnya. Untuk data miring, pakai kuartil dan persentil.

## Aneh di antara banyak

Toko ini punya 48 barang. Misalkan tiap minggu kamu memeriksa semuanya dan menandai barang yang pengembaliannya "hanya mungkin terjadi 1 dari 100 kali". Peluang ada **setidaknya satu** barang yang tertandai hanya karena kebetulan: 1 − 0,99<sup>48</sup> = {{=100*(1-.99**48)|0}}%.

Makin banyak yang diperiksa, makin pasti ada yang terlihat aneh. Karena itu, saat memeriksa banyak hal sekaligus, naikkan batas curiganya. Untuk 48 barang, tandai yang peluangnya di bawah 1 dari 1.000. Blender tadi tetap tertandai.

## Kesalahan yang paling sering

- Mengira kejadian yang "sudah lama tidak muncul" pasti segera muncul. Koin tidak punya ingatan.
- Mengalikan peluang yang saling memengaruhi. Hujan hari ini dan hujan besok bukan dua hal yang terpisah.
- Menukar "peluang batal kalau COD" dan "peluang COD kalau batal".
- Menemukan satu keanehan dari seratus pemeriksaan, lalu bercerita seolah-olah hanya memeriksa satu.

## Latihan

:::soal 2.1 angka
Sebuah toko mengirim 300 paket. 3% paket rusak di jalan.

? Rata-rata paket rusak | angka:0 | 9 | paket
? Peluang 15 paket atau lebih yang rusak | angka:1 | 100*(1-sum(BINOM(k,300,.03) for k in range(15))) | %
? Peluang tidak ada satu pun yang rusak dari 20 paket | angka:0 | 100*.97**20 | %
---
Biasanya {{0}}. Lima belas atau lebih peluangnya hanya {{1}}% (`=1-BINOM.DIST(14,300,3%,TRUE)`). Dari 20 paket, peluang semuanya selamat {{2}}% (`=BINOM.DIST(0,20,3%,FALSE)`).
:::

:::soal 2.2 angka
Mesin absensi wajah menangkap 95% titip absen, dan salah menandai 2% absen yang jujur. Dari 5.000 absen hari ini, 0,5% benar-benar titipan.

? Titip absen yang tertangkap | angka:0~1 | 5000*.005*.95 | absen
? Absen jujur yang salah ditandai | angka:0~1 | 5000*.995*.02 | absen
? Dari yang ditandai, yang benar-benar titipan | angka:0~1 | 100*(23.75/(23.75+99.5)) | %
---
Sekitar {{0}} tertangkap dan {{1}} salah ditandai. Jadi hanya {{2}}% dari yang ditandai benar-benar titipan. Memberi surat peringatan hanya dari tanda mesin berarti salah empat dari lima kali.
:::

:::soal 2.3 angka
Lama pengiriman sebuah kurir mendekati normal, rata-rata 52 jam dan SD 6 jam.

? Skor z untuk paket yang tiba dalam 64 jam | angka:1 | 2 |
? Peluang paket tiba lebih dari 64 jam | angka:1~0.3 | 100*(1-PHI(2)) | %
? Janji waktu supaya 95 dari 100 paket tepat waktu | angka:0~0.6 | 52+1.6449*6 | jam
---
z = {{0}}, jadi hanya sekitar {{1}}% yang lebih lama. Untuk janji 95%, pakai {{2}} jam (`=NORM.INV(0.95,52,6)`), bukan rata-ratanya. Menjanjikan 52 jam berarti ingkar pada separuh pembeli.
:::

:::soal 2.4 teks
Atasanmu berkata, "Tiga pelanggan besar batal minggu ini. Tidak mungkin kebetulan, pasti ada yang menjelek-jelekkan kita." Bagaimana kamu memeriksanya?
---
Hitung dulu seberapa biasa hal itu. Kalau ada 60 pelanggan besar dan tiap minggu 3% dari mereka biasanya batal, rata-ratanya 1,8. Peluang tiga atau lebih dalam satu minggu tertentu `=1-BINOM.DIST(2,60,3%,TRUE)`, sekitar 27%. Artinya kira-kira sebulan sekali kejadian seperti ini muncul dengan sendirinya. Baru setelah itu telepon ketiganya dan tanyakan alasannya. Kalau alasannya sama, barulah ada cerita.
:::
