<!--
judul: Target dan kinerja tim
ringkas: Menghitung laju ke target dan menilai tenaga penjual tanpa menghukum orang karena wilayahnya.
-->
# Target dan kinerja tim

**Tujuan modul:** membaca pencapaian target dengan adil, dan memberi peringatan sebelum terlambat.

Tabel pencapaian adalah tabel yang paling sering dipakai untuk memutuskan bonus, teguran, bahkan pemecatan. Karena itu, salah membacanya merugikan orang sungguhan. Data di modul ini memang fiktif, tapi polanya datang dari dunia nyata.

## Pencapaian dan laju

> **Pencapaian = realisasi ÷ target**

Sheet **Tim_Sales** berisi target dan realisasi sepuluh tenaga penjual grosir. Sampai November 2026, target mereka Rp{{=TIM.Target.sum()/1e6|0}} juta dan realisasinya Rp{{=TIM.Realisasi.sum()/1e6|1}} juta. Pencapaiannya {{=100*TIM.Realisasi.sum()/TIM.Target.sum()|1}}%.

Kedengarannya hampir sampai. Sekarang hitung **laju yang dibutuhkan**. Target Desember Rp260 juta, jadi supaya setahun penuh 100%:

`Rp2.775 juta − Rp2.406,6 juta = Rp{{=2775-TIM.Realisasi.sum()/1e6|1}} juta di bulan Desember`

Bulan terbaik mereka sepanjang tahun adalah November, Rp{{=TIM.groupby('Bulan').Realisasi.sum().max()/1e6|1}} juta. Desember harus {{=100*((2775-TIM.Realisasi.sum()/1e6)/(TIM.groupby('Bulan').Realisasi.sum().max()/1e6)-1)|0}}% lebih tinggi daripada rekor itu. Jadi kabar yang benar bukan "tinggal 4% lagi", melainkan "target tahun ini hampir pasti tidak tercapai, perkiraan akhirnya sekitar 95%". Kabar itu lebih berguna disampaikan hari ini daripada tanggal 31.

Untuk bulan yang sedang berjalan, caranya sama. Kalau sampai tanggal 18 dari 30 hari baru tercapai 50%, laju tersisa harus {{=((100-50)/12)/(50/18)|1}} kali lebih cepat daripada yang sudah dijalani.

## Peringkat yang menyesatkan

Kalau hanya diurutkan menurut pencapaian, hasilnya begini:

[[batang Pencapaian target Januari sampai November 2026 (%) | (100*TIM.groupby('Sales').Realisasi.sum()/TIM.groupby('Sales').Target.sum()).sort_values(ascending=False) | 0 | Hendra Wijaya;Dimas Pratama | Hendra paling rendah. Dimas terlihat baik-baik saja. Keduanya salah dibaca.]]

Sebelum memanggil Hendra, pecah dulu hasil kerjanya. Penjualan baru seorang tenaga penjual adalah perkalian tiga hal:

> **Banyak peluang × win rate × nilai per peluang**

[[tabel TIMT | 0,0,1,1]]

**Hendra** menang {{=TIMT.loc['Hendra Wijaya'].iloc[2]|0}}% dari peluangnya, hampir sama dengan rata-rata tim {{=100*74/396|0}}%, dan nilai per peluangnya di atas rata-rata. Yang sedikit adalah peluangnya, {{=TIMT.loc['Hendra Wijaya'].iloc[1]|0}} sepanjang tahun, paling sedikit di tim. Klien di wilayahnya juga memesan lebih kecil, rata-rata Rp{{=FK[(FK.Tanggal>='2026-01-01')&(FK.Sales=='Hendra Wijaya')].Nilai.mean()/1e6|0}} juta per faktur, sedangkan di Sumatera Utara Rp{{=FK[(FK.Tanggal>='2026-01-01')&(FK.Sales=='Fajar Nugroho')].Nilai.mean()/1e6|0}} juta. Target kedua wilayah itu sama persis. Jadi yang perlu diperiksa lebih dulu adalah targetnya, bukan orangnya.

**Dimas** sebaliknya. Pencapaiannya 90%, aman dari sorotan. Tapi dari 32 peluang baru, **tidak satu pun menang**. Penjualannya datang dari klien lama yang memesan ulang. Apakah hanya sial? Kalau peluang menangnya sama dengan rata-rata tim, kemungkinan kalah 32 kali berturut-turut adalah 0,813<sup>32</sup>, sekitar 1 dari 750. Itu bukan sial. Ada yang salah dengan cara ia mendapat atau menangani calon klien, dan ia butuh bantuan sekarang, sebelum klien lamanya berkurang.

## Orang baru dan bulan yang bergelombang

**Joko** mencapai 103%. Ia mulai bulan Juni dan tiga bulan pertamanya memakai target separuh. Pencapaiannya bagus, tapi tidak bisa dibandingkan begitu saja dengan yang bertarget penuh sejak Januari.

**Bayu** 66% di bulan Januari, 128% di bulan Maret, 79% di bulan Juli. Kinerjanya tidak naik turun seliar itu. Satu faktur grosir bisa bernilai Rp15 juta, separuh target bulanannya. Kalau satu klien memesan tanggal 1 alih-alih tanggal 30, dua bulan langsung berubah. Untuk penjualan yang nilainya besar dan jarang, nilailah **tiga bulan sekaligus**.

## Menyusun target yang masuk akal

Dua cara, dan sebaiknya dikerjakan dua-duanya:

- **Dari atas:** perusahaan butuh tumbuh 15%, jadi target tahun depan sekian, lalu dibagi.
- **Dari bawah:** tiap orang dihitung dari peluang × win rate × nilai, ditambah pesanan ulang klien lama.

Kalau hasil dari bawah hanya Rp2,6 miliar padahal dari atas Rp3 miliar, selisih Rp400 juta itulah bahan rapatnya. Dari mana tambahan peluangnya? Siapa yang mengerjakan? Kalau tidak ada jawabannya, target itu hanya harapan yang diketik di Excel.

Periksa juga targetnya setelah berjalan. Kalau semua orang di atas 130%, targetnya terlalu mudah. Kalau hampir semua di bawah 70%, orang berhenti mencoba.

## Kesalahan yang paling sering

- Merata-ratakan persentase pencapaian tiap orang. Hitung dari jumlah realisasi dibagi jumlah target.
- Memakai target yang sama untuk wilayah yang ukurannya berbeda.
- Menilai orang dari satu bulan.
- Hanya melihat hasil akhir. Banyak peluang dan win rate memberi tahu apa yang harus dibantu.

## Latihan

:::soal 4.1 angka
Pakai sheet **Tim_Sales**.

? Pencapaian tim Juli sampai September 2026 | angka:1 | 100*TIM[TIM.Bulan.between('2026-07','2026-09')].Realisasi.sum()/TIM[TIM.Bulan.between('2026-07','2026-09')].Target.sum() | %
? Tenaga penjual dengan pencapaian terendah di tiga bulan itu | teks | (TIM[TIM.Bulan.between('2026-07','2026-09')].groupby('Sales').Realisasi.sum()/TIM[TIM.Bulan.between('2026-07','2026-09')].groupby('Sales').Target.sum()).idxmin()
? Pencapaiannya | angka:1 | 100*(TIM[TIM.Bulan.between('2026-07','2026-09')].groupby('Sales').Realisasi.sum()/TIM[TIM.Bulan.between('2026-07','2026-09')].groupby('Sales').Target.sum()).min() | %
---
Tim mencapai {{0}}%. Yang terendah {{1}}, {{2}}%. Sekarang kamu tahu pertanyaan berikutnya: rendah karena peluangnya, win rate-nya, atau nilainya?
:::

:::soal 4.2 angka
Tanggal 20 dari bulan yang berisi 30 hari. Target Rp450 juta, realisasi Rp252 juta.

? Pencapaian sejauh ini | angka:0 | 100*252/450 | %
? Yang seharusnya sudah tercapai kalau rata tiap hari | angka:1 | 100*20/30 | %
? Penjualan per hari yang dibutuhkan sampai akhir bulan | angka:1 | (450-252)/10 | juta rupiah
? Perkiraan akhir bulan kalau lajunya tetap | angka:0 | 252/20*30 | juta rupiah
---
Baru {{0}}%, padahal seharusnya {{1}}%. Dibutuhkan Rp{{2}} juta per hari, sedangkan rata-rata sejauh ini Rp12,6 juta. Kalau tidak ada yang berubah, bulan ini berakhir di Rp{{3}} juta.
:::

:::soal 4.3 angka
Seorang tenaga penjual menargetkan Rp600 juta setahun dari klien baru. Win rate-nya 20% dan nilai rata-rata satu kesepakatan Rp25 juta.

? Kesepakatan yang harus dimenangkan | angka:0 | 600/25 | kesepakatan
? Peluang yang harus dikerjakan | angka:0 | 600/25/.2 | peluang
? Peluang per bulan | angka:0 | 600/25/.2/12 | peluang
? Kalau win rate naik jadi 25%, peluang per bulan | angka:0 | 600/25/.25/12 | peluang
---
{{0}} kesepakatan butuh {{1}} peluang, atau {{2}} per bulan. Dengan win rate 25%, cukup {{3}} per bulan. Target jadi terasa nyata setelah diterjemahkan ke pekerjaan mingguan.
:::

:::soal 4.4 teks
Direktur ingin memecat dua orang dengan pencapaian terendah tiap tahun. Dari data ini, itu berarti Hendra dan Gita. Tulis tanggapanmu.
---
Contoh: "Sebelum memutuskan, tolong lihat tabel kedua. Hendra dan Gita memegang Sulawesi Selatan dan Bali dengan target yang sama seperti Sumatera Utara, padahal peluang yang masuk ke sana termasuk yang paling sedikit dan pesanan kliennya lebih kecil. Win rate Hendra setara rata-rata tim. Mengganti orangnya tidak menambah calon klien di wilayah itu. Usulku: sesuaikan targetnya dengan jumlah peluang, dan dahulukan pendampingan untuk Dimas, yang belum memenangkan satu pun klien baru tahun ini."
:::
