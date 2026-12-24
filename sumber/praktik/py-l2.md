Mulai level ini datanya besar. Unduh [toko-online.db](latihan/toko-online.db) dan buka dengan pandas:

```python
import sqlite3, pandas as pd
con = sqlite3.connect("toko-online.db")
pesanan = pd.read_sql("SELECT * FROM pesanan", con, parse_dates=["waktu"])
item = pd.read_sql("SELECT * FROM item_pesanan", con)
produk = pd.read_sql("SELECT * FROM produk", con)
pelanggan = pd.read_sql("SELECT * FROM pelanggan", con, parse_dates=["tgl_daftar"])
```

Nilai penjualan = jumlah x harga_satuan x (1 - diskon_persen / 100). Hanya pesanan **Selesai** yang dihitung, kecuali disebut lain. Dua soal terakhir memakai versi mentahnya, [toko-online-mentah.zip](latihan/toko-online-mentah.zip).

@@ Menggabungkan tanpa berlipat
Gabungkan item dengan pesanan dan produk. Lalu hitung penjualan Selesai sepanjang 2026.
? Baris setelah digabung (sebelum disaring) | angka:0 | len(ITEM) | baris
? Penjualan Selesai 2026 | angka:0~5 | OK_[OK_.waktu>='2026-01-01'].nilai.sum() | rupiah
! Mulai dari item, lalu merge ke pesanan dan produk. Jumlah barisnya harus tetap sama dengan item.
> `item.merge(pesanan, on="pesanan_id", validate="many_to_one")`. Kata `validate` membuat pandas berhenti kalau ada pesanan_id kembar. Barisnya tetap {{0}}, dan penjualannya Rp{{1}}.

@@ Merek dan wilayah
Buat pivot_table penjualan Selesai 2026: merek di baris, wilayah di kolom. Merek apa yang terbesar di Sumatera, dan berapa persen penjualan merek itu yang berasal dari Sumatera?
? Merek terbesar di Sumatera | teks | OK_[(OK_.waktu>='2026-01-01')&(OK_.wilayah=='Sumatera')].groupby('merek').nilai.sum().idxmax()
? Bagian Sumatera dari merek itu | angka:1 | (lambda g:100*g['Sumatera'][g['Sumatera'].idxmax()]/g.loc[g['Sumatera'].idxmax()].sum())(OK_[OK_.waktu>='2026-01-01'].pivot_table(index='merek',columns='wilayah',values='nilai',aggfunc='sum')) | %
! Wilayah ada di tabel kota, dan kota ada di tabel pelanggan. Butuh dua merge tambahan.
> `pivot_table(index="merek", columns="wilayah", values="nilai", aggfunc="sum")`. Terbesar di Sumatera adalah {{0}}, dan {{1}}% penjualannya datang dari sana. Bagi tiap baris dengan jumlah barisnya: `p.div(p.sum(axis=1), axis=0)`.

@@ Bagian tiap produk di kategorinya
Dengan `transform`, hitung berapa persen sumbangan tiap produk terhadap penjualan Selesai 2026 di kategorinya sendiri. Produk mana yang paling menguasai kategorinya?
? Produk | teks | (lambda g:(g/g.groupby(level=0).transform('sum')).idxmax()[1])(OK_[OK_.waktu>='2026-01-01'].groupby(['kategori','produk']).nilai.sum())
? Bagiannya | angka:1 | (lambda g:100*(g/g.groupby(level=0).transform('sum')).max())(OK_[OK_.waktu>='2026-01-01'].groupby(['kategori','produk']).nilai.sum()) | %
! Ringkas per kategori dan produk dulu. transform("sum") menempelkan total kategori ke tiap baris produk.
> transform tidak meleburkan baris, jadi pembagiannya bisa langsung per baris. {{0}} menguasai {{1}}% kategorinya. Kalau produk itu kosong seminggu, satu kategori ikut goyah.

@@ Jam ramai
Pada jam berapa pesanan paling banyak masuk (semua status, semua tahun), dan berapa persen pesanan yang masuk pada hari Sabtu dan Minggu?
? Jam tersibuk | angka:0 | (lambda p:p.waktu.dt.hour.value_counts().index[0])(ITEM.drop_duplicates('pesanan_id')) | (0 sampai 23)
? Pesanan di akhir pekan | angka:1 | (lambda p:100*(p.waktu.dt.dayofweek>=5).mean())(ITEM.drop_duplicates('pesanan_id')) | %
! .dt.hour dan .dt.dayofweek. Senin bernilai 0, jadi Sabtu 5 dan Minggu 6.
> Puncaknya jam {{0}}, setelah orang pulang dan makan malam. Akhir pekan menampung {{1}}% pesanan. Kalau setiap hari sama ramainya, angkanya 28,6%, jadi pembandingnya bukan nol.

@@ Garis tren mingguan
Dengan `resample`, hitung penjualan Selesai per minggu (`"W"`, minggu berakhir hari Minggu) dari 1 Januari sampai 30 November 2026. Minggu mana yang tertinggi?
? Tanggal akhir minggu tertinggi | teks | (lambda s:str(s.idxmax().date()))(OK_[OK_.waktu>='2026-01-01'].set_index('waktu').nilai.resample('W').sum()) | 8/3/2026;08/03/2026;8 Maret 2026;08-03-2026
? Penjualannya | angka:0~5 | OK_[OK_.waktu>='2026-01-01'].set_index('waktu').nilai.resample('W').sum().max() | rupiah
! Jadikan waktu sebagai index, lalu .resample("W")["nilai"].sum(). Tulis tanggalnya dalam format 2026-01-31.
> Minggu yang berakhir {{0}} jatuh di tengah belanja Ramadan, nilainya Rp{{1}}, mengalahkan minggu promo 11.11. Hati-hati dengan minggu pertama dan terakhir di data: sering kali isinya tidak penuh tujuh hari, dan grafiknya tampak seperti turun tajam.

@@ Kode di dalam nama
Dengan regex, ambil angka ukuran dari nama produk yang memuat **liter** (misalnya "Blender 1,2 liter" jadi 1.2).
? Produk yang memuat liter | angka:0 | toko('select nama from produk').nama.str.contains(r'\d liter').sum() | produk
? Jumlah semua ukurannya | angka:1 | toko('select nama from produk').nama.str.extract(r'([\d,]+) liter')[0].dropna().str.replace(',','.').astype(float).sum() | liter
! str.extract(r"([\d,]+) liter"), ganti koma jadi titik, lalu ubah ke float.
> Ada {{0}} produk dengan jumlah ukuran {{1}} liter. Koma desimal harus diganti titik sebelum `astype(float)`, kalau tidak pandas menolak dengan ValueError.

@@ Membersihkan pelanggan
Dari **pelanggan.csv** mentah: buang duplikat, rapikan kota, dan baca tiga gaya tanggalnya.
? Pelanggan unik | angka:0 | toko1('select count(*) from pelanggan') | orang
? Cara menulis Jakarta di file mentah | angka:0 | mentah('pelanggan.csv').kota[mentah('pelanggan.csv').kota.str.lower().str.contains('jakarta')].nunique() | tulisan
? Pelanggan dari Yogyakarta setelah rapi | angka:0 | toko1("select count(*) from pelanggan where kota='Yogyakarta'") | orang
! Pemisahnya titik koma. Setelah strip dan lower, lihat value_counts untuk menemukan singkatan, lalu petakan dengan replace.
> Unik menurut pelanggan_id ada {{0}}. Jakarta saja ditulis {{1}} cara, termasuk yang spasinya kelebihan. Yogyakarta, Jogja, dan Yogya digabung jadi {{2}} orang. Setelah selesai, pastikan hanya tersisa 12 nama kota.

@@ Tanggal tiga gaya
Dari **pesanan.csv** mentah, setelah membuang status TES dan pesanan kembar, hitung pesanan yang dibuat pada **Maret 2026**.
? Pesanan Maret 2026 | angka:0 | toko1("select count(*) from pesanan where waktu like '2026-03%'") | pesanan
? Yang ditulis dengan nama bulan | angka:0 | (lambda p:p[p.status!='TES'].drop_duplicates('pesanan_id').waktu.str.contains('Maret 2026').sum())(mentah('pesanan.csv')) | pesanan
! Pisahkan tiga gaya dengan str.contains, baca masing-masing dengan format yang pasti, lalu gabungkan. Ganti nama bulan Indonesia jadi angka dulu.
> Totalnya {{0}}, dan {{1}} di antaranya ditulis seperti "5 Maret 2026". Jangan serahkan ke `pd.to_datetime` tanpa format: 03/04/2026 bisa dibaca 4 Maret, dan kamu tidak akan mendapat peringatan apa pun.
