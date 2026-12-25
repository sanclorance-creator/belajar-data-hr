<!--
judul: Biaya dan hasil iklan
ringkas: CAC, ROAS, dan ROAS impas: tiga angka yang menentukan apakah iklan layak diteruskan.
-->
# Biaya dan hasil iklan

**Tujuan modul:** memutuskan iklan mana yang diteruskan, dikurangi, atau dihentikan, dengan memperhitungkan modal barangnya.

"ROAS kampanye ini 1,9. Tiap Rp1 kembali Rp1,9, berarti untung hampir dua kali lipat." Kalimat seperti ini terdengar di banyak rapat, dan salah. Rp1,9 itu omzet. Dari omzet itu, modal barangnya belum dibayar.

## ROAS dan titik impasnya

**ROAS** (*return on ad spend*) = penjualan dari iklan ÷ biaya iklan.

Supaya tidak rugi, laba kotor dari penjualan itu harus menutup biaya iklannya. Karena laba kotor = penjualan × margin, batasnya:

> **ROAS impas = 1 ÷ margin**

Margin toko ini di tahun 2026 adalah {{=marg('2026-01-01','2026-11-30')|1}}%. Jadi ROAS impasnya 1 ÷ 0,419 = **{{=100/marg('2026-01-01','2026-11-30')|2}}**. Di bawah angka itu, tiap pesanan dari iklan membuat toko lebih miskin.

[[batang ROAS 2026 per kampanye. Garis hidup matinya 2,39 | iks(ikl('2026-01'),'Kampanye').ROAS.drop('Buletin mingguan').sort_values() | 2 | Video pendek;Ulasan rumah tangga;Video diskon;Katalog dinamis;Pencarian produk | Yang terang belum menutup modal barangnya. Buletin email tidak digambar karena biayanya sangat kecil.]]

Toko dengan margin 20% butuh ROAS 5 hanya untuk impas. Toko perhiasan dengan margin 70% sudah untung di ROAS 1,5. Karena itu, "ROAS yang bagus itu 3" bukan jawaban yang bisa dipakai siapa saja.

## Laba setelah iklan

ROAS adalah rasio, dan rasio tidak menunjukkan besarnya. Hitung juga rupiahnya:

`laba setelah iklan = penjualan × margin − biaya iklan`

```sql run toko
SELECT kampanye,
       ROUND(SUM(biaya) / 1e6, 1) AS biaya_juta,
       ROUND(1.0 * SUM(pendapatan) / SUM(biaya), 2) AS roas,
       ROUND((SUM(pendapatan) * 0.419 - SUM(biaya)) / 1e6, 1) AS laba_juta
FROM iklan_harian
WHERE tanggal >= '2026-01-01'
GROUP BY kampanye
ORDER BY laba_juta DESC;
```

Dari delapan kampanye, hanya tiga yang menyumbang laba. Pencarian merek menanggung hampir semuanya. Ganti `0.419` dengan `0.30` untuk melihat apa yang terjadi kalau marginnya lebih tipis.

## CAC, biaya mendapat pelanggan baru

**CPA** menghitung biaya per **pesanan**. **CAC** (*customer acquisition cost*) menghitung biaya per **pelanggan baru**. Keduanya sering tertukar, dan bedanya besar:

- Selama 2026, platform iklan mengakui {{=iks(ikl('2026-01')).Pesanan[0]|0}} pesanan.
- Tapi pembeli yang benar-benar baru hanya {{=baru('2026-01-01','2026-11-30')|0}} orang, dan {{=baru('2026-01-01','2026-11-30','Langsung')|0}} di antaranya datang sendiri tanpa iklan.

Sebagian pesanan yang diakui iklan berasal dari pelanggan lama. Mereka mungkin tetap membeli walaupun tidak melihat iklan.

`CAC = biaya iklan ÷ pelanggan baru = Rp{{=ikl('2026-01').Biaya.sum()/1e6|1}} juta ÷ {{=baru('2026-01-01','2026-11-30')|0}} = Rp{{=ikl('2026-01').Biaya.sum()/baru('2026-01-01','2026-11-30')|0}}`

Angka ini disebut *blended CAC*, karena pembeli yang datang sendiri ikut dihitung. Kalau hanya memakai pembeli yang datang lewat iklan, CAC-nya Rp{{=ikl('2026-01').Biaya.sum()/(baru('2026-01-01','2026-11-30')-baru('2026-01-01','2026-11-30','Langsung'))|0}}. Sebutkan selalu mana yang kamu pakai.

> CAC yang lengkap juga memuat gaji tim marketing, biaya desain, dan potongan harga untuk pembeli pertama. Tulis apa saja yang sudah masuk, supaya angkamu bisa dibandingkan dengan angka bulan lalu.

## CAC per kanal

[[batang Biaya untuk satu pembeli baru, 2026 (ribu rupiah) | {k: ikl('2026-01',Kanal=k).Biaya.sum()/baru('2026-01-01','2026-11-30',k)/1e3 for k in ('Email','Influencer','TikTok','Meta','Google')} | 0 | Google;Meta;TikTok | Dihitung dari sumber saat pelanggan mendaftar.]]

Menarik: ROAS Google paling tinggi di antara tiga kanal besar, tapi CAC-nya juga paling mahal. Dua-duanya benar. Sebagian besar pesanan Google berasal dari kampanye Pencarian merek, yaitu orang yang mengetik nama tokonya. Banyak dari mereka pelanggan lama. Google hebat dalam menyelesaikan pembelian, bukan dalam menemukan orang baru.

## Kampanye kecil jangan dihakimi

Email punya ROAS {{=iks(ikl('2026-01',Kanal='Email')).ROAS[0]|1}}. Bukan berarti anggarannya dikali sepuluh dan hasilnya ikut dikali sepuluh. Email dikirim ke orang yang sudah terdaftar, jadi jumlah penerimanya terbatas.

Yang menentukan pembagian anggaran adalah hasil dari **rupiah berikutnya**, bukan rata-rata rupiah yang sudah dibelanjakan. Biasanya hasilnya makin menurun: seratus juta pertama mengenai orang yang paling berminat, seratus juta berikutnya mengenai orang yang kurang berminat.

## Kesalahan yang paling sering

- Menganggap ROAS di atas 1 berarti untung.
- Memakai margin rata-rata toko untuk kampanye yang khusus menjual barang bermargin tipis.
- Menjumlahkan pendapatan dari laporan semua platform. Satu pesanan bisa diakui Meta dan Google sekaligus.
- Menghentikan kampanye yang ROAS-nya rendah tanpa memeriksa apakah ia membawa pembeli baru. Lanjutannya di MK-03.

## Latihan

:::soal 2.1 angka
Margin sebuah toko elektronik 18%.

? ROAS impas | angka:2 | 1/.18 | kali
? Laba setelah iklan kalau biaya Rp40 juta dan ROAS 6 | angka:1 | 40*6*.18-40 | juta rupiah
? Biaya iklan maksimal per pesanan supaya impas, kalau nilai pesanannya Rp750.000 | angka:0~1 | 750000*.18 | rupiah
---
ROAS impasnya {{0}}. Dengan ROAS 6, laba setelah iklan Rp{{1}} juta. Tiap pesanan hanya sanggup menanggung iklan Rp{{2}}.
:::

:::soal 2.2 angka
Hitung untuk kampanye **Siaran langsung**, seluruh 2026, dengan margin 41,9%.

? ROAS | angka:2 | iks(ikl('2026-01',Kampanye='Siaran langsung')).ROAS[0] | kali
? Laba setelah iklan | angka:2 | (ikl('2026-01',Kampanye='Siaran langsung').Pendapatan.sum()*.419-ikl('2026-01',Kampanye='Siaran langsung').Biaya.sum())/1e6 | juta rupiah
---
ROAS-nya {{0}}, sedikit di atas impas, dan labanya hanya Rp{{1}} juta dari biaya lebih dari Rp60 juta. Praktis impas. Kampanye seperti ini diputuskan dari hal lain: apakah pembelinya baru, dan apakah mereka kembali.
:::

:::soal 2.3 toko
Dari `iklan_harian` tahun 2026, tampilkan bulan (7 huruf pertama dari `tanggal`) sebagai `bulan`, total biaya sebagai `biaya`, dan ROAS dua desimal sebagai `roas`. Urutkan menurut bulan.
---
SELECT SUBSTR(tanggal, 1, 7) AS bulan,
       SUM(biaya) AS biaya,
       ROUND(1.0 * SUM(pendapatan) / SUM(biaya), 2) AS roas
FROM iklan_harian
WHERE tanggal >= '2026-01-01'
GROUP BY bulan
ORDER BY bulan;
:::

:::soal 2.4 teks
Di hasil soal sebelumnya, ROAS Mei lebih rendah daripada bulan lain sementara biayanya tinggi. Sebutkan dua langkah untuk mencari penyebabnya.
---
1. Pecah per kampanye untuk Mei saja. Satu kampanye akan menonjol: **Katalog dinamis**, dengan tayangan melonjak pada 4 sampai 17 Mei.
2. Pecah kampanye itu per hari, lalu lihat langkah mana yang berubah. Tayangan dan klik naik tajam, pesanan tidak ikut. Itu ciri klik yang bukan dari calon pembeli, misalnya penempatan iklan yang salah atau klik tidak sah. Ajukan pemeriksaan ke platformnya, dan keluarkan dua minggu itu saat menilai kampanye.
:::
