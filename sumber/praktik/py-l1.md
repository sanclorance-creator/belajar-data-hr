Kerjakan di notebook kosong, di Jupyter, VS Code, atau Google Colab. Tiga soal pertama cukup Python biasa. Sisanya memakai pandas dan [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx). Tulis hasilnya di sini. Yang dicek angkanya, jadi tulis kodemu dengan cara apa pun.

@@ Absen satu tim
Salin daftar hari absen ini:

```python
absen = [3, 0, 7, 2, 11, 0, 5, 9, 1, 4, 0, 6, 8, 2, 13, 3, 0, 5]
```

Berapa orang yang tidak pernah absen, dan berapa rata-rata hari absen dari orang yang **pernah** absen?
? Tidak pernah absen | angka:0 | DAFTAR.count(0) | orang
? Rata-rata yang pernah absen | angka:2 | sum(x for x in DAFTAR if x)/sum(1 for x in DAFTAR if x) | hari
! Buat daftar baru dengan list comprehension yang hanya berisi angka di atas nol.
> `absen.count(0)` menghasilkan {{0}}. Lalu `pernah = [x for x in absen if x > 0]` dan `sum(pernah) / len(pernah)` menghasilkan {{1}}.

@@ Catatan yang tidak rapi
Salin daftar ini. Tiap teks berisi kode, departemen, dan gaji, dipisah titik koma:

```python
catatan = ["KRY-0012;Sales;5.400.000", "KRY-0044;IT;11.250.000", "KRY-0051;sales ;6.100.000",
           "KRY-0063;HR;-", "KRY-0070;IT;9.800.000", "KRY-0081; Sales;7.300.000", "KRY-0090;HR;8.150.000"]
```

Buat dict berisi daftar gaji per departemen. Yang gajinya tidak bisa dibaca dilewati.
? Orang di Sales | angka:0 | len(CT['SALES']) | orang
? Rata-rata gaji Sales | angka:0~1 | np.mean(CT['SALES']) | rupiah
? Catatan yang dilewati | angka:0 | len(CATATAN)-sum(len(v) for v in CT.values()) | catatan
! split(";") memecah tiap teks. strip() dan upper() menyamakan nama departemen. Bungkus perubahan ke angka dengan try dan except ValueError.
> Kuncinya merapikan nama **sebelum** dipakai sebagai kunci dict. Kalau tidak, "Sales", "sales ", dan " Sales" jadi tiga departemen. Hasilnya {{0}} orang dengan rata-rata Rp{{1}}, dan {{2}} catatan dilewati. Selalu laporkan berapa yang dilewati, jangan dibuang diam-diam.

@@ Fungsi upah lembur
Tulis fungsi `upah_lembur(gaji, jam)` untuk lembur **hari kerja**: upah sejam adalah gaji dibagi 173, jam pertama dikali 1,5, jam berikutnya dikali 2. Kalau jamnya nol atau kurang, hasilnya 0. Bulatkan hasil akhirnya.
? upah_lembur(6920000, 3) | angka:0~1 | round(6920000/173*(1.5+2*2)) | rupiah
? upah_lembur(5700000, 1) | angka:0~1 | round(5700000/173*1.5) | rupiah
? Jumlah upah untuk jam [2, 0, 4, 1] dengan gaji 8000000 | angka:0~3 | sum(round(8000000/173*(1.5+2*(j-1))) if j>0 else 0 for j in [2,0,4,1]) | rupiah
! Pengalinya 1.5 + 2 * (jam - 1) kalau jamnya lebih dari nol. Untuk soal ketiga, panggil fungsinya di dalam sum.
> ```python
> def upah_lembur(gaji, jam):
>     if jam <= 0:
>         return 0
>     return round(gaji / 173 * (1.5 + 2 * (jam - 1)))
> ```
> Hasilnya Rp{{0}}, Rp{{1}}, dan Rp{{2}}. Coba juga dengan jam 0 dan jam minus: fungsi yang baik tetap benar di kasus yang aneh.

@@ Membuka dan mengenal data
Buka sheet **Karyawan** dengan pandas. Sebelum menganalisis apa pun, kenali dulu isinya.
? Jumlah baris | angka:0 | len(K) |
? Jumlah kolom | angka:0 | K.shape[1] |
? Sel kosong di Alasan_Keluar | angka:0 | K.Alasan_Keluar.isna().sum() | sel
! pd.read_excel(nama_file, sheet_name="Karyawan"), lalu shape dan isna().sum().
> `df.shape` memberi ({{0}}, {{1}}). `df["Alasan_Keluar"].isna().sum()` memberi {{2}}, sama dengan jumlah karyawan aktif. Cocok, karena yang masih bekerja memang belum punya alasan keluar. Memeriksa hal kecil seperti ini menyelamatkan analisis berikutnya.

@@ Menyaring dengan banyak syarat
Berapa karyawan **aktif** di departemen **IT atau Keuangan** yang ber-level **selain Staff**, dan berapa gaji tertinggi di antara mereka?
? Jumlah orang | angka:0 | len(AK[AK.Departemen.isin(['IT','Keuangan'])&(AK.Level!='Staff')]) | orang
? Gaji tertinggi | angka:0 | AK[AK.Departemen.isin(['IT','Keuangan'])&(AK.Level!='Staff')].Gaji_Pokok.max() | rupiah
! Tiap syarat dibungkus kurung dan digabung dengan tanda &. Untuk dua departemen, pakai isin.
> `df[(df["Status"] == "Aktif") & df["Departemen"].isin(["IT", "Keuangan"]) & (df["Level"] != "Staff")]`. Hasilnya {{0}} orang, gaji tertinggi Rp{{1}}. Tanpa kurung, pandas akan membaca urutannya berbeda dan memberi pesan error yang membingungkan.

@@ Kolom baru
Buat kolom `Gaji_Setahun` untuk karyawan **aktif**: 13 kali gaji pokok, karena termasuk THR. Lalu kelompokkan jadi "di atas 150 juta" dan sisanya.
? Total setahun semua karyawan aktif | angka:0~5 | 13*AK.Gaji_Pokok.sum() | rupiah
? Orang di atas 150 juta | angka:0 | (13*AK.Gaji_Pokok>150e6).sum() | orang
! df["Kolom_Baru"] = df["Gaji_Pokok"] * 13. Syarat bernilai True atau False, dan sum() menghitung yang True.
> Totalnya Rp{{0}}, dan {{1}} orang berada di atas 150 juta. Buat salinan dengan `.copy()` setelah menyaring supaya tidak muncul SettingWithCopyWarning.

@@ Lima gaji teratas
Dari karyawan **aktif** perempuan, siapa yang gajinya tertinggi dan berapa selisihnya dengan urutan kelima?
? Nama yang tertinggi | teks | AK[AK.Gender=='P'].sort_values('Gaji_Pokok',ascending=False).Nama.iloc[0]
? Selisih dengan urutan kelima | angka:0 | (lambda s:s.iloc[0]-s.iloc[4])(AK[AK.Gender=='P'].Gaji_Pokok.sort_values(ascending=False)) | rupiah
! sort_values dengan ascending=False, lalu iloc[0] dan iloc[4]. Ingat, hitungannya mulai dari nol.
> `iloc[4]` adalah baris **kelima**. Yang tertinggi {{0}}, selisihnya Rp{{1}}.

@@ Menyimpan hasil
Simpan karyawan **aktif di Jakarta** ke file CSV dengan tiga kolom saja: ID, Nama, Departemen, tanpa nomor indeks. Lalu buka lagi file itu.
? Baris di file baru | angka:0 | (AK.Kota=='Jakarta').sum() | baris
? Kolom di file baru | angka:0 | 3 | kolom
? Orang di departemen yang paling banyak | angka:0 | AK[AK.Kota=='Jakarta'].Departemen.value_counts().max() | orang
! to_csv("nama.csv", index=False). Tanpa index=False, akan muncul satu kolom tambahan saat dibuka lagi.
> Kalau hasil bukaanmu {{0}} baris tapi empat kolom, nomor indeksnya ikut tersimpan. Setelah benar kolomnya {{1}}. `value_counts()` menunjukkan departemen terbanyak berisi {{2}} orang.
