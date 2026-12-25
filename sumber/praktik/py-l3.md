Level ini menggabungkan SQL, API, dan otomatisasi. Filenya: [toko-online.db](latihan/toko-online.db), [kantor.db](latihan/kantor.db), [pelamar-per-bulan.zip](latihan/pelamar-per-bulan.zip), dan API latihan dari modul SQL, API, dan JSON.

@@ Semua halaman API
Ambil semua halaman `karyawan-1.json` dan seterusnya dari API latihan, mengikuti isi `berikutnya` sampai habis. Alamatnya `{{alamat:API}}`.
? Jumlah orang yang terkumpul | angka:0 | len(API) | orang
? Orang di Operasional | angka:0 | (API.departemen=='Operasional').sum() | orang
? Tahun masuk paling awal | angka:0 | int(API.tanggal_masuk.min()[:4]) |
! Ulangi dengan while selama berikutnya tidak kosong. Cocokkan jumlah akhirnya dengan total_data.
> Terkumpul {{0}} orang, sama dengan total_data, {{1}} di Operasional, dan yang paling awal masuk tahun {{2}}. Membandingkan dengan total_data adalah cara termurah untuk tahu ada halaman yang terlewat.

@@ JSON bersarang
Dari `pelamar.json` di API yang sama, ratakan isinya. Tiap pelamar punya daftar `tes`.
? Jumlah pelamar | angka:0 | len(PL) | orang
? Rata-rata skor psikotes | angka:1 | np.mean([t['skor'] for p in PL for t in p['tes'] if t['jenis']=='psikotes']) |
? Baris kalau satu baris = satu tes | angka:0 | sum(len(p['tes']) for p in PL) | baris
! pd.json_normalize(data["pelamar"], record_path="tes", meta=["id"]).
> Ada {{0}} pelamar dengan rata-rata psikotes {{1}}. Dengan `record_path="tes"`, hasilnya {{2}} baris karena tiap tes jadi satu baris. Tentukan dulu satu baris mewakili apa, baru ratakan.

@@ SQL dari Python dengan aman
Dengan `pd.read_sql` dan **parameter** (tanda tanya, bukan f-string), ambil pesanan Selesai dari satu kota dalam rentang tanggal. Isi untuk **Karawang**, 1 Januari sampai 30 Juni 2026.
? Jumlah pesanan | angka:0 | toko1("select count(*) from pesanan join pelanggan using(pelanggan_id) where kota='Karawang' and status='Selesai' and waktu>='2026-01-01' and waktu<'2026-07-01'") | pesanan
? Rata-rata ongkir | angka:0~1 | toko1("select avg(ongkir) from pesanan join pelanggan using(pelanggan_id) where kota='Karawang' and status='Selesai' and waktu>='2026-01-01' and waktu<'2026-07-01'") | rupiah
! pd.read_sql("... WHERE kota = ? AND waktu >= ? AND waktu < ?", con, params=[...]). Batas akhirnya lebih kecil dari 1 Juli.
> Ada {{0}} pesanan dengan ongkir rata-rata Rp{{1}}. Menulis `waktu <= '2026-06-30'` akan membuang hampir seluruh pesanan tanggal 30, karena "2026-06-30 09:15" lebih besar daripada "2026-06-30".

@@ SQL lalu pandas
Ambil penjualan Selesai per **kota** dari toko-online.db untuk triwulan 2 dan triwulan 3 tahun 2026 (dua query atau satu), lalu bandingkan di pandas.
? Kota dengan pertumbuhan tertinggi | teks | KOTAQ().idxmax()
? Pertumbuhannya | angka:1 | KOTAQ().max() | %
? Kota yang penjualannya turun | angka:0 | (KOTAQ()<0).sum() | kota
! Satu query dengan CASE WHEN untuk triwulannya, `pd.read_sql`, lalu hitung kolom pertumbuhan.
> {{0}} naik {{1}}%, dan {{2}} kota turun. Biarkan SQL yang meringkas puluhan ribu baris. Pandas cukup menerima dua belas baris.

@@ API bertemu database
Gabungkan data API karyawan dengan tabel **departemen** di [kantor.db](latihan/kantor.db). Hitung berapa karyawan aktif dan berapa target orangnya.
? Departemen yang paling kurang orang | teks | KURANG().idxmax()
? Kekurangannya | angka:0 | KURANG().max() | orang
? Total kekurangan semua departemen | angka:0 | KURANG().clip(lower=0).sum() | orang
! `value_counts()` dari API, lalu `merge` dengan tabel departemen. Kolom targetnya `target_headcount`.
> {{0}} kurang {{1}} orang, dan totalnya {{2}}. Dua sumber yang berbeda baru berguna setelah digabung, dan selalu mulai `merge` dari tabel departemen: Legal belum punya satu orang pun, jadi ia hilang kalau mulai dari API.

@@ Satu folder, satu laporan
Tulis skrip yang membaca semua CSV di **pelamar-per-bulan.zip**, menggabungkannya, dan menolak berjalan kalau ada `kandidat_id` kembar. Dari hasil gabungannya:
? Baris gabungan | angka:0 | len(pelamar()) | baris
? Pelamar di file April 2026 | angka:0 | pelamar().file.str.contains('2026-04').sum() | orang
? Kandidat kembar | angka:0 | (lambda d:d.duplicated(d.columns[0]).sum())(pelamar()) | orang
! glob untuk mencari file, pd.concat untuk menggabungkan. Simpan nama filenya sebagai kolom supaya bisa dilacak.
> Gabungannya {{0}} baris, {{1}} di antaranya dari April, dan kembarnya {{2}}. Kolom nama file terasa berlebihan sampai suatu hari ada satu angka aneh dan kamu harus tahu asalnya.

@@ Laporan yang boleh dipercaya
Skripmu berjalan tiap Senin pukul 07.00 dan mengirim laporan. Pilih tindakan untuk tiap kejadian.
? File minggu ini hanya berisi 12 baris, biasanya sekitar 900 | pilih | Berhenti dan kirim peringatan, jangan kirim laporannya | Kirim saja, karena filenya ada;Pakai file minggu lalu diam-diam;Isi kekurangannya dengan nol
? API menjawab 429 (terlalu banyak permintaan) | pilih | Tunggu lebih lama tiap kali, lalu coba lagi | Coba lagi secepatnya terus-menerus;Hapus halaman itu;Ganti kunci API
? Kunci API sebaiknya disimpan di | pilih | Variabel lingkungan atau file .env yang tidak diunggah | Baris pertama skrip;README di GitHub;Nama filenya
! Laporan yang salah lebih berbahaya daripada laporan yang terlambat.
> Skrip yang baik tahu kapan harus diam. Batas kewajaran, misalnya "minimal 500 baris", cukup satu baris `if`.

@@ Satu berkas, dua belas lembar
Buat `laporan-q3.xlsx` dari toko-online.db: satu sheet per kota berisi pesanan Selesai **Juli sampai September 2026**, ditambah sheet pertama bernama Ringkasan.
? Banyak sheet | angka:0 | 13 | sheet
? Baris data di sheet kota terbanyak | angka:0 | PSQ3().max() | pesanan
? Jumlah semua baris kota, untuk dicocokkan dengan database | angka:0 | PSQ3().sum() | pesanan
! `with pd.ExcelWriter(...) as w:` lalu ulangi `groupby("kota")`. Jangan menghitung baris judul.
> {{0}} sheet, yang terbanyak {{1}} baris, dan totalnya {{2}}. Menuliskan total itu di sheet Ringkasan membuat siapa pun bisa memeriksa bahwa tidak ada kota yang tertinggal.
