<!--
judul: Power Query
ringkas: Menggabungkan banyak file, membalik tabel yang melebar, dan memperbarui laporan dengan satu klik.
-->
# Power Query

**Tujuan modul:** berhenti mengulang pekerjaan yang sama tiap bulan. Kamu akan menggabungkan satu folder berisi banyak file, mengubah bentuk tabel, dan menyusun langkah yang bisa dijalankan ulang kapan saja.

**Siapkan:** unduh [pelamar-per-bulan.zip](latihan/pelamar-per-bulan.zip) dan klik kanan > Extract All ke sebuah folder, misalnya `C:\latihan`. Isinya sembilan file CSV, satu untuk tiap bulan. Siapkan juga [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx).

## Kapan memakai Power Query

Rumus menjawab pertanyaan di dalam lembar. Power Query mengurus semua yang terjadi **sebelum** itu: mengambil data dari luar, membersihkan, menggabungkan, lalu menaruhnya dalam bentuk siap pakai. Setiap langkahmu direkam, dan bulan depan cukup menekan Refresh.

| Pekerjaan | Rumus | Power Query |
|---|---|---|
| Menghitung total atau persentase | cocok | bisa, tapi berlebihan |
| Menumpuk 12 file bulanan | menyiksa | cocok |
| Membersihkan ekspor yang formatnya sama tiap bulan | berulang | sekali saja |
| Mengubah tabel melebar jadi memanjang | hampir mustahil | dua klik |
| Data lebih dari satu juta baris | tidak muat | bisa, lewat Data Model |

Di Excel 365 pintunya ada di **Data > Get Data**. Di Excel 2016 namanya **Data > New Query**, di kelompok Get & Transform. Isinya sama.

## Menggabungkan satu folder

{{gambar:da_gabung}}

1. **Data > Get Data > From File > From Folder** (Excel 2016: New Query > From File > From Folder). Pilih folder `pelamar`.
2. Muncul daftar sembilan file. Klik **Combine & Transform Data**. Di Excel 2016 tombolnya bernama **Combine & Edit**, atau berupa ikon dua panah ke bawah di judul kolom Content.
3. Jendela berikutnya menampilkan contoh dari file pertama. Pastikan pemisahnya koma dan huruf-hurufnya terbaca, lalu OK.
4. Editor terbuka. Kolom pertama bernama `Source.Name`, berisi nama file asalnya. Biarkan, karena nanti berguna untuk melacak.
5. Di kanan ada **Applied Steps**, rekaman semua langkahmu. Klik salah satu untuk melihat keadaan data di titik itu.
6. **Home > Close & Load**.

Hasilnya satu tabel berisi **240 baris**. Cocokkan dengan sheet Rekrutmen: jumlahnya juga 240. Kalau bedanya satu file penuh, ada bulan yang tidak terbaca.

Sekarang bagian yang menyenangkan. Salin salah satu file, ganti namanya jadi `pelamar-2026-10.csv`, taruh di folder yang sama, lalu tekan **Data > Refresh All**. Barisnya bertambah tanpa kamu menyentuh apa pun. Hapus lagi salinannya setelah selesai.

## Membaca langkah di balik layar

Setiap langkah ditulis dalam bahasa bernama M. Kamu tidak perlu menghafalnya, tapi membacanya menolong saat ada yang rusak. Buka **View > Advanced Editor**. Versi ringkas dari penggabungan tadi seperti ini:

```
let
    Sumber = Folder.Files("C:\latihan\pelamar"),
    HanyaCsv = Table.SelectRows(Sumber, each [Extension] = ".csv"),
    Baca = Table.AddColumn(HanyaCsv, "Isi",
        each Table.PromoteHeaders(Csv.Document([Content], [Delimiter=",", Encoding=65001]))),
    Pilih = Table.SelectColumns(Baca, {"Name", "Isi"}),
    Buka = Table.ExpandTableColumn(Pilih, "Isi",
        {"kandidat_id", "posisi", "departemen", "sumber",
         "tgl_melamar", "tahap_terakhir", "status_akhir"}),
    Tipe = Table.TransformColumnTypes(Buka, {{"tgl_melamar", type date}})
in
    Tipe
```

Bacanya dari atas ke bawah. Setiap baris mengambil hasil baris sebelumnya, mengubahnya sedikit, lalu memberinya nama. `each` artinya "untuk setiap baris". `Encoding=65001` adalah UTF-8, supaya huruf seperti é tidak rusak.

Kamu bisa menempelkan kode ini ke query kosong (**Get Data > From Other Sources > Blank Query**, lalu Advanced Editor), ganti alamat foldernya, dan hasilnya sama.

## Dari melebar ke memanjang

Sheet Survei punya satu kolom untuk tiap pertanyaan, Q1 sampai Q7. Bentuk itu enak diisi tapi sulit diringkas. PivotTable butuh satu kolom berisi nama soal dan satu kolom berisi skornya.

1. Klik di dalam data Survei, lalu **Data > From Table/Range**.
2. Tahan Ctrl, pilih kolom yang **tetap**: Responden, Departemen, Masa_Kerja, dan eNPS_0_10.
3. Klik kanan > **Unpivot Other Columns**.
4. Ganti nama kolom Attribute jadi `Soal` dan Value jadi `Skor`.
5. **Close & Load**.

Pilih **Unpivot Other Columns**, bukan Unpivot Columns. Kalau tahun depan ada Q8, ia ikut terbalik otomatis karena yang kamu sebut adalah kolom yang tetap, bukan kolom yang dibalik.

Hasilnya **1.714 baris**, bukan 250 x 7 = 1.750. Selisih 36 itu sel yang tidak dijawab. Power Query membuang sel kosong saat unpivot, tanpa memberi tahu. Untuk rata-rata, itu benar. Untuk menghitung tingkat jawaban, kamu perlu tahu bahwa mereka hilang.

## Append dan Merge

Dua istilah ini sering tertukar.

| | Append | Merge |
|---|---|---|
| Artinya | menumpuk baris ke bawah | menempel kolom ke samping |
| Kapan | data yang sama dari periode atau cabang berbeda | data berbeda tentang hal yang sama |
| Kembarannya di SQL | `UNION ALL` | `JOIN` |

Merge menawarkan enam jenis. Tiga yang paling sering dipakai:

- **Left Outer**: semua baris tabel pertama tetap, yang tidak punya pasangan berisi null. Ini pengganti VLOOKUP.
- **Inner**: hanya yang ada di keduanya.
- **Left Anti**: hanya yang **tidak** punya pasangan. Alat terbaik untuk mencari data yang hilang.

Coba yang terakhir: muat sheet Karyawan dan Data_Kotor, lalu **Home > Merge Queries as New**, pilih kolom ID di keduanya, jenis Left Anti. Yang tersisa adalah karyawan yang tidak ada di Data_Kotor. Jumlahnya 260, yaitu 300 dikurangi 40 ID yang berbeda.

Perhatikan satu hal: Merge juga bisa melipatgandakan baris kalau kunci di tabel kedua tidak unik. Data_Kotor punya lima ID kembar. Hapus duplikatnya dulu.

## Meringkas tanpa PivotTable

**Transform > Group By** bekerja seperti `GROUP BY` di SQL. Pilih mode Advanced untuk beberapa hitungan sekaligus. Dari data pelamar, kelompokkan menurut `sumber`, hitung jumlah barisnya, dan jumlah yang diterima:

```
= Table.Group(Tipe, {"sumber"}, {
    {"pelamar", each Table.RowCount(_), Int64.Type},
    {"diterima", each Table.RowCount(
        Table.SelectRows(_, each [status_akhir] = "Diterima")), Int64.Type}})
```

Hasil yang benar: Referral 29 pelamar dan 8 diterima, Jobstreet 73 dan 8, LinkedIn 71 dan 6, Kampus 35 dan 3, Website 32 dan 1.

Pakai Group By kalau ringkasannya akan diolah lagi. Kalau hanya untuk dibaca, PivotTable lebih luwes.

## Kolom tambahan dengan logika

**Add Column > Conditional Column** membuat `IF` bertingkat lewat menu. **Add Column > Custom Column** untuk rumus sendiri. Bahasanya sedikit berbeda dari Excel:

| Excel | Power Query (M) |
|---|---|
| `IF(A2>=7,"ya","tidak")` | `if [skor] >= 7 then "ya" else "tidak"` |
| `A2&" "&B2` | `[depan] & " " & [belakang]` |
| `LEFT(A2,3)` | `Text.Start([kode], 3)` |
| `TRIM(A2)` | `Text.Trim([nama])` |
| `YEAR(A2)` | `Date.Year([tanggal])` |
| `IFERROR(...,0)` | `try ... otherwise 0` |

M membedakan huruf besar dan kecil. `If` atau `text.trim` langsung ditolak.

## Alamat folder yang tidak dikunci

Kode di atas menyebut `C:\latihan\pelamar`. Di laptop orang lain, alamatnya beda, dan querynya mati. Simpan alamat itu di sel supaya mudah diganti:

1. Di lembar kosong, ketik alamat foldernya di satu sel.
2. Klik sel itu, lalu di **Name Box** (kiri atas, tempat tertulis A1) ketik `alamat_folder` dan tekan Enter.
3. Ganti baris pertama kodenya:

```
    Alamat = Excel.CurrentWorkbook(){[Name="alamat_folder"]}[Content]{0}[Column1],
    Sumber = Folder.Files(Alamat),
```

Siapa pun yang menerima file ini cukup mengganti isi satu sel, lalu Refresh.

## Memuat ke mana

**Close & Load To...** memberi empat pilihan:

- **Table**: hasilnya muncul di lembar. Cocok untuk data kecil.
- **PivotTable Report**: langsung jadi PivotTable.
- **Only Create Connection**: tidak ditampilkan. Pakai untuk query perantara supaya file tidak penuh lembar yang tidak dibaca siapa pun.
- **Add this data to the Data Model**: dimuat ke mesin yang sanggup menampung jutaan baris. Ini pintu masuk modul berikutnya.

Supaya selalu segar, klik kanan query > Properties > centang **Refresh data when opening the file**.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| `The column 'x' of the table wasn't found` | nama kolom di file baru berubah | samakan namanya, atau ubah langkah Changed Type |
| Tanggal jadi `Error` atau hari dan bulan tertukar | formatnya hari/bulan/tahun | Change Type > Using Locale > Indonesian |
| Satu kolom penuh null dari bulan tertentu | judul kolom di file itu berbeda | filter `Source.Name`, periksa filenya |
| `Formula.Firewall` | alamat dari sel digabung dengan sumber luar | File > Options and settings > Query Options > Privacy, setel sama untuk file ini |
| Refresh lambat | terlalu banyak query dimuat ke lembar | jadikan Connection Only |
| Baris berkurang setelah unpivot | sel kosong dibuang | ganti null dengan nilai penanda sebelum unpivot kalau perlu |

Biasakan memeriksa jumlah baris setelah setiap Refresh. Satu `=ROWS(NamaTabel)` di lembar ringkasan sudah cukup untuk mendeteksi bulan yang hilang.

## Latihan DA-10

:::soal 10.1 teks
Gabungkan sembilan file pelamar. Berapa pelamar di bulan Maret 2026, dan berapa yang diterima dari bulan itu?
---
21 pelamar, 5 diterima. Itu bulan dengan persentase diterima tertinggi, 23,8 persen.
:::

:::soal 10.2 teks
Unpivot sheet Survei, lalu buat PivotTable: Departemen di Rows, Soal di Columns, rata-rata Skor di Values. Pertanyaan mana yang paling rendah untuk Sales?
---
Q4, umpan balik atasan, rata-rata 2,31. Q5 bernada negatif, jadi angkanya tidak boleh dibandingkan langsung dengan yang lain.
:::

:::soal 10.3 teks
Bersihkan sheet Data_Kotor sepenuhnya dengan Power Query: duplikat, spasi, departemen, gaji, dan tanggal. Total gajinya harus sama dengan jawaban 5.4 di modul Data cleaning. Berapa langkah yang tercatat di Applied Steps?
---
40 baris, total gaji Rp384.900.000. Jumlah langkahnya bebas, biasanya 10 sampai 15. Beri nama yang jelas dengan klik kanan > Rename, supaya kamu masih mengerti tiga bulan lagi.
:::

:::soal 10.4 teks
(Tantangan) Buat query yang menampilkan hanya bulan yang jumlah pelamarnya turun dibanding bulan sebelumnya. Petunjuk: Group By per bulan, tambah Index Column mulai dari 0 dan satu lagi mulai dari 1, lalu Merge query itu dengan dirinya sendiri.
---
Lima bulan: Februari (29 ke 26), Maret (26 ke 21), Mei (32 ke 22), Agustus (32 ke 31), dan September (31 ke 23).
:::
===KUIS===
?? Laporan yang sama dibuat dari ekspor baru setiap bulan. Alat Excel mana yang paling menghemat waktu?
= Power Query, karena langkahnya direkam dan bisa di-Refresh
- Conditional Formatting, karena otomatis memberi warna
- Flash Fill, karena menebak polanya
- Goal Seek, karena mencari nilai yang cocok
> Power Query mengulang semua langkah pada data baru. Flash Fill menghasilkan nilai mati yang harus diulang manual.
?? Dua belas file bulanan dengan kolom yang sama ditumpuk jadi satu. Itu disebut apa?
= Append
- Merge
- Pivot
- Group By
> Append menumpuk baris ke bawah. Merge menempel kolom ke samping.
?? Kenapa memilih Unpivot Other Columns, bukan Unpivot Columns?
= Kolom baru di masa depan ikut terbalik otomatis
- Hasilnya lebih cepat dimuat
- Sel kosong tidak ikut dibuang
- Nama kolomnya otomatis berbahasa Indonesia
> Yang disebut adalah kolom yang tetap. Semua sisanya dibalik, termasuk yang belum ada hari ini.
?? Survei 250 responden dengan 7 soal menghasilkan 1.714 baris setelah unpivot. Ke mana 36 lainnya?
= Sel yang tidak dijawab dibuang oleh Power Query
- Ada responden yang tercatat dua kali
- Power Query hanya memuat sebagian contoh dari datanya
- Soal Q7 tidak ikut dibalik
> Unpivot membuang null tanpa pemberitahuan. Ingat ini kalau menghitung tingkat jawaban.
?? Kamu ingin tahu karyawan mana yang belum ada di daftar pelatihan. Jenis Merge yang paling tepat?
= Left Anti
- Left Outer
- Inner
- Full Outer
> Left Anti menyisakan baris tabel pertama yang tidak punya pasangan.
?? Setelah Refresh, muncul pesan kolom `Sumber` tidak ditemukan. Penyebab paling mungkin?
= Judul kolom di file baru berbeda
- Filenya terlalu besar
- Excel perlu dimulai ulang sekali
- Query-nya belum disimpan
> Langkah Changed Type menyebut nama kolom. Kalau satu file mengubahnya, langkah itu gagal.
?? Fungsi M mana yang benar untuk membuang spasi di ujung teks?
= `Text.Trim([nama])`
- `text.trim([nama])`
- `TRIM([nama])`
- `Trim.Text([nama])`
> M membedakan huruf besar dan kecil, dan nama fungsinya selalu diawali kelompoknya.
?? Kapan memakai Only Create Connection?
= Untuk query perantara yang hasilnya tidak perlu ditampilkan
- Untuk data rahasia yang hanya boleh dibuka oleh satu orang saja
- Untuk file yang tidak punya judul kolom
- Untuk menghubungkan dua komputer
> File jadi lebih ringan dan pembaca tidak bingung melihat lembar setengah jadi.
?? Kolom tanggal berisi `05/03/2026` yang artinya 5 Maret. Cara aman mengubah tipenya?
= Change Type > Using Locale, pilih Indonesian
- Change Type > Date
- Replace Values garis miring jadi tanda hubung
- Biarkan sebagai teks
> Tanpa locale, Excel berpengaturan Amerika membacanya 3 Mei.
?? Pemeriksaan paling sederhana setelah setiap Refresh?
= Membandingkan jumlah baris dengan yang seharusnya
- Memeriksa warna tabelnya
- Membuka Advanced Editor
- Mengurutkan ulang kolom pertama
> Bulan yang hilang atau data yang berlipat langsung kelihatan dari jumlah barisnya.
