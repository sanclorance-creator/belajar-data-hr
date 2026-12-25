<!--
judul: Pipeline penjualan
ringkas: Membaca calon penjualan yang belum jadi: seberapa besar, seberapa mungkin, dan di mana macetnya.
-->
# Pipeline penjualan

**Tujuan modul:** memperkirakan penjualan yang belum terjadi, dan tahu tahap mana yang perlu dibantu.

Penjualan grosir tidak terjadi dalam satu klik. Ada telepon pertama, obrolan tentang kebutuhan, penawaran, tawar-menawar, lalu tanda tangan. Rata-ratanya {{=(PP[PP.Status=='Menang'].Ditutup-PP[PP.Status=='Menang'].Masuk).dt.days.mean()|0}} hari dari awal sampai menang. Kumpulan calon penjualan yang sedang berjalan ini disebut **pipeline**.

Sheet **Pipeline** berisi {{=len(PP)|0}} peluang yang masuk sepanjang 2026: {{=(PP.Status=='Menang').sum()|0}} menang, {{=(PP.Status=='Kalah').sum()|0}} kalah, dan {{=(PP.Status=='Terbuka').sum()|0}} masih terbuka.

## Win rate

> **Win rate = menang ÷ (menang + kalah)**

74 ÷ 396 = {{=100*74/396|1}}%. Yang masih terbuka tidak ikut dihitung, karena belum ada hasilnya.

Dari mana peluang datang sangat menentukan:

[[batang Win rate menurut asal peluang (%) | (100*(PP[PP.Status!='Terbuka'].Status=='Menang').groupby(PP.Sumber).mean()).sort_values(ascending=False) | 0 | Rujukan;Telepon | Rujukan artinya dikenalkan oleh klien yang sudah ada.]]

Tim menghabiskan paling banyak peluang di **Telepon**, {{=(PP.Sumber=='Telepon').sum()|0}} buah, dan hanya {{=100*(PP[(PP.Sumber=='Telepon')&(PP.Status!='Terbuka')].Status=='Menang').mean()|0}}% yang menang. Satu rujukan nilainya setara lima sampai enam telepon dingin. Pertanyaan untuk rapat berikutnya: apakah klien yang puas pernah diminta mengenalkan temannya?

## Tahap mana yang paling bocor

Hitung berapa persen yang lolos dari tiap tahap ke tahap berikutnya:

[[tabel TAHAPAN | 0,0,0,0]]

Tidak ada satu tahap yang bocornya luar biasa. Tiap tahap kehilangan sekitar sepertiga. Dikalikan bersama, hanya satu dari lima yang sampai akhir.

Itu juga berarti perbaikan kecil di tiap tahap berlipat hasilnya. Kalau keempat tahap naik 5 poin saja, peluang menang dari kontak awal naik dari {{=100*np.prod([x/100 for x in TAHAPAN.iloc[:,2]])|0}}% jadi {{=100*np.prod([x/100+.05 for x in TAHAPAN.iloc[:,2]])|0}}%.

## Menimbang pipeline

Ada {{=(PP.Status=='Terbuka').sum()|0}} peluang terbuka senilai total Rp{{=PP[PP.Status=='Terbuka'].Nilai.sum()/1e6|0}} juta. Berapa yang kira-kira jadi uang? Bukan semuanya. Kalikan nilainya dengan kemungkinan menang dari tahapnya sekarang:

[[tabel TIMBANG | 0,0,0,0]]

Perkiraan yang masuk akal: **sekitar Rp{{=TIMBANG.iloc[:,3].sum()|0}} juta**, sepertiga dari angka yang biasanya dipamerkan. Ini rata-rata, bukan janji. Dengan hanya 24 peluang, hasil sebenarnya bisa jauh di atas atau di bawahnya.

Di Excel: buat tabel kecil berisi kemungkinan tiap tahap, lalu `=SUMPRODUCT` antara nilai dan hasil lookup-nya.

## Yang diam terlalu lama

Peluang tidak mati tiba-tiba. Biasanya didiamkan. Hitung hari sejak **Pindah_Tahap**:

[[tabel DIAM | 1,0,0]]

Tahap Penawaran biasanya selesai dalam satu sampai empat minggu. Peluang senilai Rp45 juta yang sudah {{=DIAM.iloc[0,2]|0}} hari tidak bergerak perlu ditelepon hari ini. Kalau setelah dua kali dihubungi tetap diam, tutup sebagai kalah. Pipeline yang penuh peluang mati membuat semua perkiraan terlalu tinggi.

## Jebakan kuartal berjalan

Hitung win rate menurut kapan peluangnya **masuk**:

[[tabel WINQ | 0,1]]

Kuartal empat terlihat anjlok. Jangan panik dulu. Peluang yang kalah rata-rata ditutup dalam {{=(PP[PP.Status=='Kalah'].Ditutup-PP[PP.Status=='Kalah'].Masuk).dt.days.mean()|0}} hari, yang menang butuh {{=(PP[PP.Status=='Menang'].Ditutup-PP[PP.Status=='Menang'].Masuk).dt.days.mean()|0}} hari. Jadi dari peluang yang masuk bulan Oktober dan November, yang sudah ada hasilnya kebanyakan yang kalah cepat. Yang akan menang masih berjalan.

Win rate periode terbaru **selalu** terlihat lebih buruk daripada yang sebenarnya. Tunggu sampai umurnya cukup, atau bandingkan pada umur yang sama.

## Kecepatan pipeline

Satu angka yang merangkum semuanya:

> **Penjualan per hari = peluang × win rate × nilai rata-rata ÷ lama siklus**

Dengan 24 peluang terbuka, win rate {{=100*74/396|0}}%, nilai menang rata-rata Rp30 juta, dan siklus 53 hari: 24 × 0,187 × 30 ÷ 53 = **Rp{{=24*74/396*30/53|1}} juta per hari**. Angkanya sendiri tidak terlalu penting. Yang berguna adalah tahu bahwa hanya ada empat tuas, dan memilih mana yang paling mudah digerakkan bulan ini.

## Kesalahan yang paling sering

- Melaporkan total nilai pipeline sebagai perkiraan penjualan.
- Memasukkan peluang terbuka ke penyebut win rate.
- Menilai win rate bulan berjalan.
- Percaya begitu saja pada alasan "harga". Itu alasan yang paling mudah diketik. Tanyakan ke beberapa klien yang kalah.

## Latihan

:::soal 5.1 angka
Pakai sheet **Pipeline**.

? Win rate Rujukan | angka:1 | 100*(PP[(PP.Sumber=='Rujukan')&(PP.Status!='Terbuka')].Status=='Menang').mean() | %
? Alasan kalah yang paling sering | teks | PP.Alasan_Kalah.value_counts().idxmax()
? Porsinya dari semua yang kalah | angka:1 | 100*PP.Alasan_Kalah.value_counts().max()/(PP.Status=='Kalah').sum() | %
? Nilai rata-rata peluang yang menang | angka:2 | PP[PP.Status=='Menang'].Nilai.mean()/1e6 | juta rupiah
---
Rujukan menang {{0}}%. Alasan terbanyak {{1}}, {{2}}%. Nilai rata-rata yang menang Rp{{3}} juta.
:::

:::soal 5.2 angka
Tim lain punya pipeline ini: Kontak awal Rp800 juta (peluang menang 10%), Penawaran Rp500 juta (40%), Negosiasi Rp200 juta (70%).

? Total nilai pipeline | angka:0 | 1500 | juta rupiah
? Nilai tertimbang | angka:0 | 800*.1+500*.4+200*.7 | juta rupiah
? Kalau target kuartal Rp600 juta, kekurangannya | angka:0 | 600-420 | juta rupiah
---
Total Rp{{0}} juta terlihat dua setengah kali target. Tertimbang hanya Rp{{1}} juta, jadi masih kurang Rp{{2}} juta. Itu harus datang dari peluang yang belum ada hari ini.
:::

:::soal 5.3 angka
Bandingkan peluang besar dan kecil. Hanya yang sudah menang atau kalah.

? Win rate untuk nilai di atas Rp60 juta | angka:1 | 100*(PP[(PP.Status!='Terbuka')&(PP.Nilai>60e6)].Status=='Menang').mean() | %
? Banyaknya peluang itu | angka:0 | ((PP.Status!='Terbuka')&(PP.Nilai>60e6)).sum() | peluang
? Win rate untuk nilai sampai Rp60 juta | angka:1 | 100*(PP[(PP.Status!='Terbuka')&(PP.Nilai<=60e6)].Status=='Menang').mean() | %
---
Yang besar {{0}}%, yang lain {{2}}%. Kelihatannya peluang besar lebih mudah dimenangkan. Tapi hanya ada {{1}} buah. Satu kemenangan lebih sedikit saja sudah menghapus bedanya, jadi jangan mengubah strategi karena angka ini.
:::

:::soal 5.4 teks
Seorang tenaga penjual punya 15 peluang yang sudah 90 hari lebih tidak bergerak. Ia menolak menutupnya karena "siapa tahu jadi". Bagaimana kamu menjelaskannya?
---
Di data ini, peluang yang menang selesai rata-rata dalam 53 hari, dan yang paling lama 88 hari. Tidak ada satu pun yang menang setelah 90 hari. Menutupnya bukan berarti menghapus kliennya. Pindahkan ke daftar "hubungi lagi dalam tiga bulan". Yang didapat: perkiraan penjualan yang jujur, dan waktu untuk peluang yang masih hidup.
:::
