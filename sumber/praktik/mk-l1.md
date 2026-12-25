Pakai [latihan-bisnis.xlsx](latihan/latihan-bisnis.xlsx), sheet **Iklan**, **Pelanggan**, dan **Produk**. Beberapa soal membawa angkanya sendiri. Rasio selalu dihitung dari jumlahnya, bukan dari rata-rata rasio per baris.

@@ Laporan iklan kuartal tiga
Hitung untuk **Juli sampai September 2026**, semua kampanye digabung.
? CTR | angka:2 | iks(ikl('2026-07','2026-09')).CTR[0] | %
? CPC | angka:0~2 | iks(ikl('2026-07','2026-09')).CPC[0] | rupiah
? CPA | angka:0~20 | iks(ikl('2026-07','2026-09')).CPA[0] | rupiah
! Jumlahkan Biaya, Tayang, Klik, dan Pesanan tiga bulan itu dulu. Baru dibagi.
> `=SUMIFS(D:D,A:A,">=2026-07",A:A,"<=2026-09")` tidak selalu aman untuk teks, jadi cara termudah memakai PivotTable yang disaring tiga bulan, lalu Calculated Field. Hasilnya CTR {{0}}%, CPC Rp{{1}}, dan CPA Rp{{2}}.

@@ Siapa yang paling mahal
Masih Juli sampai September 2026. Kanal mana yang biaya per pesanannya paling mahal, dan berapa?
? Kanal | pilih | TikTok | Meta;Google;Influencer
? CPA-nya | angka:0~20 | iks(ikl('2026-07','2026-09'),'Kanal').CPA.max() | rupiah
? CPC kanal itu | angka:0~2 | iks(ikl('2026-07','2026-09'),'Kanal').CPC['TikTok'] | rupiah
! Klik termurah belum tentu menghasilkan pesanan termurah.
> {{0}} punya klik murah, Rp{{2}}, tapi conversion rate-nya di bawah 1%. Akibatnya satu pesanan menghabiskan Rp{{1}}.

@@ Impas untuk barang elektronik
Sebuah kampanye hanya menjual kategori **Elektronik**. Hitung margin kategori itu dari sheet Produk, lalu ROAS impasnya.
? Margin Elektronik | angka:1 | 100*(1-PRB[PRB.Kategori=='Elektronik'].Modal.sum()/PRB[PRB.Kategori=='Elektronik'].Penjualan.sum()) | %
? ROAS impas | angka:2 | 1/(1-PRB[PRB.Kategori=='Elektronik'].Modal.sum()/PRB[PRB.Kategori=='Elektronik'].Penjualan.sum()) | kali
! Margin = 1 dikurangi modal dibagi penjualan. Pakai jumlah kategorinya, bukan rata-rata margin tiap produk.
> Marginnya {{0}}%, jadi kampanyenya baru impas di ROAS {{1}}. Kategori Pakaian yang marginnya lebih tebal sudah impas di ROAS yang lebih rendah.

@@ Rupiahnya, bukan rasionya
Hitung laba setelah iklan untuk kanal **Meta** dan kampanye **Pencarian merek**, Januari sampai Juni 2026. Pakai margin 41,9%.
? Meta | angka:1 | (ikl('2026-01','2026-06',Kanal='Meta').Pendapatan.sum()*.419-ikl('2026-01','2026-06',Kanal='Meta').Biaya.sum())/1e6 | juta rupiah
? Pencarian merek | angka:1 | (ikl('2026-01','2026-06',Kampanye='Pencarian merek').Pendapatan.sum()*.419-ikl('2026-01','2026-06',Kampanye='Pencarian merek').Biaya.sum())/1e6 | juta rupiah
! Penjualan × margin − biaya. Kalau rugi, tulis dengan tanda minus.
> Meta Rp{{0}} juta, Pencarian merek Rp{{1}} juta. Meta tidak otomatis harus dihentikan. Lihat dulu berapa pembeli baru yang dibawanya dan berapa yang kembali.

@@ CAC semester pertama
Selama Januari sampai Juni 2026, toko mendapat pembeli baru sebanyak ini: Google 905, Meta 1.002, TikTok 875, Influencer 318, Email 103, dan 604 orang datang sendiri.
? Blended CAC | angka:0~20 | ikl('2026-01','2026-06').Biaya.sum()/baru('2026-01-01','2026-06-30') | rupiah
? CAC TikTok | angka:0~20 | ikl('2026-01','2026-06',Kanal='TikTok').Biaya.sum()/875 | rupiah
? CAC untuk pembeli yang datang lewat iklan saja | angka:0~20 | ikl('2026-01','2026-06').Biaya.sum()/(baru('2026-01-01','2026-06-30')-604) | rupiah
! Blended berarti pembeli yang datang sendiri ikut dihitung.
> Blended Rp{{0}}, TikTok Rp{{1}}, dan tanpa pembeli yang datang sendiri Rp{{2}}. Tiga angka yang semuanya disebut "CAC" di rapat. Selalu tulis definisinya.

@@ Pusat kebugaran
Sebuah pusat kebugaran menarik iuran Rp350.000 per bulan dengan margin 70%. Tiap bulan 7% anggota berhenti. Biaya mendapatkan satu anggota Rp900.000.
? CLV | angka:0~10 | 350000*.7/.07 | rupiah
? CLV dibanding CAC | angka:2 | 350000*.7/.07/900000 | kali
? Waktu balik modal | angka:1 | 900000/(350000*.7) | bulan
! Rata-rata lama bertahan = 1 ÷ tingkat berhenti.
> Laba kotornya Rp245.000 per bulan selama rata-rata 14,3 bulan, jadi CLV Rp{{0}}. Rasionya {{1}} dan modalnya kembali dalam {{2}} bulan. Sehat, tapi pemiliknya harus menalangi hampir empat bulan untuk tiap anggota baru.

@@ Di mana orangnya hilang
Dua bulan terakhir, kunjungan ke sebuah toko mencatat angka ini.

| Langkah | HP | Laptop |
|---|---|---|
| Kunjungan | 44.400 | 15.600 |
| Lihat produk | 30.600 | 11.700 |
| Keranjang | 8.400 | 3.100 |
| Checkout | 4.700 | 2.010 |
| Bayar | 2.520 | 1.360 |

Langkah mana yang bedanya paling jauh antara HP dan laptop, dihitung dari langkah sebelumnya?
? Langkahnya | pilih | Checkout ke bayar | Kunjungan ke lihat produk;Lihat produk ke keranjang;Keranjang ke checkout
? Tingkatnya di HP | angka:1 | 100*2520/4700 | %
? Tambahan pesanan kalau HP menyamai laptop di langkah itu | angka:0~2 | 4700*(1360/2010)-2520 | pesanan
! Bagi tiap langkah dengan langkah tepat sebelumnya, lalu bandingkan kedua kolomnya.
> Di HP {{1}}% yang checkout akhirnya membayar, di laptop 67,7%. Langkah lain hanya beda beberapa poin. Kalau selisih ini hilang, tambahannya sekitar {{2}} pesanan dalam dua bulan.

@@ Rekomendasi untuk rapat
Kampanye **Video pendek** sepanjang 2026: hitung angkanya, lalu pilih kalimat yang paling pantas masuk ke slide.
? ROAS Januari sampai November 2026 | angka:2 | iks(ikl('2026-01',Kampanye='Video pendek')).ROAS[0] | kali
? ROAS sepanjang 2025 | angka:2 | iks(ikl('2025-01','2025-12',Kampanye='Video pendek')).ROAS[0] | kali
? Kalimat yang dipakai | pilih | ROAS turun jauh dari tahun lalu dan di bawah impas. Tahan anggarannya, ganti videonya, ukur lagi enam minggu | ROAS masih di atas 1, jadi kampanyenya untung dan boleh ditambah;Videonya ditonton jutaan orang, jadi anggarannya dipertahankan;ROAS di bawah impas, jadi seluruh iklan TikTok dihentikan mulai besok
! ROAS impas toko ini sekitar 2,4.
> ROAS turun dari {{1}} ke {{0}}. Angka di atas 1 belum berarti untung. Menghentikan semua TikTok terlalu jauh, karena yang diperiksa hanya satu kampanye. Usulan yang baik menyebut apa yang dilakukan dan kapan diukur lagi.
