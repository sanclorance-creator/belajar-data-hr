Level ini menggabungkan statistik, SQL, API, dan otomatisasi. Filenya: [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx), [eksperimen-pelatihan.csv](latihan/eksperimen-pelatihan.csv), [toko-online.db](latihan/toko-online.db), dan API latihan dari modul SQL, API, dan JSON.

@@ Apakah pelatihannya berhasil
Dari **eksperimen-pelatihan.csv**, jangan bandingkan posttest begitu saja. Buat model `posttest ~ pretest + kelompok` (ANCOVA) dengan kelompok kontrol sebagai pembanding.
? Pengaruh pelatihan setelah pretest disamakan | angka:2 | AN.params.iloc[1] | poin
? Batas bawah selang kepercayaan 95% | angka:2 | AN.conf_int().iloc[1,0] | poin
? Beda posttest mentah | angka:2 | EX[EX.kelompok=='pelatihan'].posttest.mean()-EX[EX.kelompok=='kontrol'].posttest.mean() | poin
! smf.ols('posttest ~ pretest + C(kelompok, Treatment("kontrol"))', data=df).fit(), lalu lihat params dan conf_int().
> Setelah pretest disamakan, pengaruhnya {{0}} poin dengan batas bawah {{1}}. Beda mentahnya {{2}} poin. Model ini persis yang dipakai di penelitian kuasi-eksperimen dengan pretest dan posttest, termasuk skripsi.

@@ Gaji, level, atau gender
Orang bertanya apakah ada kesenjangan gaji antara laki-laki dan perempuan. Untuk karyawan **aktif**, hitung beda rata-ratanya. Lalu masukkan level, departemen, dan masa kerja (tahun, per 1 Desember 2026) ke regresi.
? Selisih rata-rata mentah (L dikurangi P) | angka:0~5 | AK[AK.Gender=='L'].Gaji_Pokok.mean()-AK[AK.Gender=='P'].Gaji_Pokok.mean() | rupiah
? Nilai p gender setelah disamakan | angka:2~0.02 | RG.pvalues[[i for i in RG.pvalues.index if 'Gender' in i][0]] |
? R kuadrat model | angka:2~0.01 | RG.rsquared |
! smf.ols("Gaji_Pokok ~ C(Level) + C(Gender) + C(Departemen) + masa", data=aktif).fit().
> Selisih mentahnya Rp{{0}}. Setelah level, departemen, dan masa kerja disamakan, nilai p untuk gender {{1}}, dan model menjelaskan {{2}} bagian dari naik turunnya gaji. Laporkan keduanya: selisih mentah bisa berarti perempuan lebih jarang naik level, dan itu masalah yang berbeda dari gaji yang tidak setara untuk pekerjaan yang sama.

@@ Alasan keluar dan departemen
Apakah departemen dan status keluar saling berkaitan? Lakukan uji chi-square pada tabel departemen x status untuk **semua** karyawan.
? Derajat bebas | angka:0 | pd.crosstab(K.Departemen,K.Status).shape[0]-1 |
? Chi-square | angka:2~0.05 | __import__('scipy.stats',fromlist=['c']).chi2_contingency(pd.crosstab(K.Departemen,K.Status))[0] |
? Cramér's V | angka:2 | (lambda t:math.sqrt(__import__('scipy.stats',fromlist=['c']).chi2_contingency(t)[0]/(t.values.sum()*(min(t.shape)-1))))(pd.crosstab(K.Departemen,K.Status)) |
! pd.crosstab lalu scipy.stats.chi2_contingency. Cramér's V adalah akar dari chi-square dibagi (jumlah data x (sisi terkecil tabel - 1)).
> Derajat bebasnya {{0}}, chi-square {{1}}, dan Cramér's V {{2}}. V memberi tahu seberapa kuat kaitannya, hal yang tidak dijawab oleh nilai p.

@@ Semua halaman API
Ambil semua halaman `karyawan-1.json` dan seterusnya dari API latihan, mengikuti isi `berikutnya` sampai habis. Alamatnya `https://sanclorance-creator.github.io/belajar-data-hr/latihan/api/`.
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

@@ Satu folder, satu laporan
Tulis skrip yang membaca semua CSV di **pelamar-per-bulan.zip**, menggabungkannya, dan menolak berjalan kalau ada `kandidat_id` kembar. Dari hasil gabungannya:
? Baris gabungan | angka:0 | len(pelamar()) | baris
? Pelamar di file April 2026 | angka:0 | pelamar().file.str.contains('2026-04').sum() | orang
? Kandidat kembar | angka:0 | (lambda d:d.duplicated(d.columns[0]).sum())(pelamar()) | orang
! glob untuk mencari file, pd.concat untuk menggabungkan. Simpan nama filenya sebagai kolom supaya bisa dilacak.
> Gabungannya {{0}} baris, {{1}} di antaranya dari April, dan kembarnya {{2}}. Kolom nama file terasa berlebihan sampai suatu hari ada satu angka aneh dan kamu harus tahu asalnya.

@@ Berapa sampel yang dibutuhkan
Tim produk ingin menguji halaman baru. Konversi sekarang **6%**, dan mereka baru peduli kalau naik minimal jadi **7%**. Dengan alfa 0,05 dua arah dan daya 80%, berapa kunjungan yang dibutuhkan **per kelompok**?
? Kunjungan per kelompok | angka:0~250 | math.ceil((lambda e:__import__('statsmodels.stats.power',fromlist=['N']).NormalIndPower().solve_power(e,alpha=.05,power=.8))(__import__('statsmodels.stats.proportion',fromlist=['p']).proportion_effectsize(.07,.06))) | kunjungan
? Lama uji kalau tiap hari ada 900 kunjungan untuk dua kelompok | angka:0~1 | math.ceil(2*(lambda e:__import__('statsmodels.stats.power',fromlist=['N']).NormalIndPower().solve_power(e,alpha=.05,power=.8))(__import__('statsmodels.stats.proportion',fromlist=['p']).proportion_effectsize(.07,.06))/900) | hari
! proportion_effectsize dari statsmodels, lalu NormalIndPower().solve_power.
> Sekitar {{0}} kunjungan per kelompok, atau {{1}} hari. Hitung ini **sebelum** uji dimulai. Menghentikan uji begitu hasilnya kelihatan bagus adalah cara tercepat menemukan kemenangan yang tidak pernah ada.
