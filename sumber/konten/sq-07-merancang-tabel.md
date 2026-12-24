<!--
judul: Merancang dan mengubah tabel
ringkas: Membuat tabel dengan kunci dan aturan, mengubah isinya dengan aman, dan memecah tabel supaya datanya tidak berulang.
-->
# Merancang dan mengubah tabel

**Tujuan modul:** berpindah dari pembaca data jadi perancang data. Kamu membuat tabel sendiri, memasang aturan supaya data salah ditolak di pintu, mengubah isinya tanpa merusak, dan tahu kapan satu tabel harus dipecah jadi beberapa.

Kotak query di modul ini boleh kamu ubah sesukanya. Setiap kali tombol Jalankan ditekan, perintahnya dikerjakan di salinan database yang baru, jadi tidak ada yang bisa rusak.

## Kenapa tidak cukup satu tabel besar

Bayangkan HR mencatat pelatihan di satu lembar Excel. Setiap baris berisi nama, departemen, nama kursus, dan penyedianya. Awalnya nyaman. Lalu masalah datang satu per satu.

{{gambar:sql_relasi}}

- **Salah ubah.** Penyedia SQL Dasar berganti. Kamu harus mengubah semua baris yang memuatnya. Terlewat satu, datanya jadi dua versi.
- **Salah tambah.** Ada kursus baru tapi belum ada pesertanya. Tidak ada tempat untuk mencatatnya.
- **Salah hapus.** Peserta terakhir sebuah kursus batal, barisnya dihapus, dan informasi tentang kursus itu ikut lenyap.

Obatnya satu kalimat: tulis setiap fakta di satu tempat saja. Fakta tentang orang di tabel orang, fakta tentang kursus di tabel kursus, dan siapa ikut apa di tabel ketiga.

## CREATE TABLE

Membuat tabel berarti menyebut nama kolom, jenis isinya, dan aturannya.

```sql run
CREATE TABLE kursus (
  kursus_id  INTEGER PRIMARY KEY,
  nama       TEXT    NOT NULL UNIQUE,
  penyedia   TEXT    NOT NULL,
  jam        INTEGER NOT NULL CHECK (jam > 0),
  biaya      INTEGER NOT NULL DEFAULT 0
);

INSERT INTO kursus (nama, penyedia, jam, biaya) VALUES
  ('Excel Lanjutan',        'Internal', 12, 0),
  ('SQL Dasar',             'Internal', 16, 0),
  ('Wawancara Terstruktur', 'Vendor A',  8, 1500000);

SELECT * FROM kursus;
```

`kursus_id` terisi sendiri karena ia `INTEGER PRIMARY KEY`. Kamu tidak perlu, dan sebaiknya tidak, mengisinya manual.

| Aturan | Artinya | Contoh pelanggaran yang ditolak |
|---|---|---|
| `PRIMARY KEY` | pengenal baris, unik dan tidak kosong | dua baris dengan id sama |
| `NOT NULL` | wajib diisi | kursus tanpa nama |
| `UNIQUE` | tidak boleh kembar | dua kursus bernama SQL Dasar |
| `CHECK (...)` | isi harus memenuhi syarat | jam pelatihan -5 |
| `DEFAULT x` | nilai kalau tidak diisi | tidak menolak apa pun, hanya mengisi |

Aturan ini kelihatan merepotkan sampai kamu sadar bandingannya: membersihkan data kotor berbulan-bulan kemudian, seperti di modul sebelumnya. Coba buktikan sendiri. Di kotak atas, ganti `16` jadi `-16` lalu jalankan. Database menolak, dan memberi tahu aturan mana yang dilanggar.

## Memilih tipe data

SQLite longgar soal tipe. Database lain ketat, dan pilihanmu berpengaruh pada ukuran, kecepatan, dan ketepatan hitungan.

| Isinya | PostgreSQL | MySQL | SQLite |
|---|---|---|---|
| Bilangan bulat | `integer`, `bigint` | `INT`, `BIGINT` | `INTEGER` |
| Uang | `numeric(14,2)` | `DECIMAL(14,2)` | `INTEGER` dalam rupiah |
| Teks | `text`, `varchar(100)` | `VARCHAR(100)` | `TEXT` |
| Tanggal | `date` | `DATE` | `TEXT` bentuk `2026-12-31` |
| Ya atau tidak | `boolean` | `TINYINT(1)` | `INTEGER` 0 atau 1 |

Uang jangan disimpan sebagai `REAL` atau `FLOAT`. Bilangan pecahan di komputer tidak persis: `0.1 + 0.2` menghasilkan `0.30000000000000004`. Selisih sekecil itu cukup untuk membuat laporan keuangan tidak pernah cocok.

Nomor telepon, NIK, dan kode pos adalah teks walaupun isinya angka. Patokannya sederhana: kalau tidak masuk akal untuk dijumlahkan, simpan sebagai teks. Nol di depan juga selamat.

## Foreign key: aturan antar tabel

Tabel `pendaftaran` mencatat siapa ikut kursus apa. Ia tidak menyimpan nama orang atau nama kursus, cukup id-nya.

```sql run
CREATE TABLE kursus (
  kursus_id INTEGER PRIMARY KEY,
  nama      TEXT NOT NULL UNIQUE
);
INSERT INTO kursus (nama) VALUES ('Excel Lanjutan'), ('SQL Dasar');

CREATE TABLE pendaftaran (
  karyawan_id TEXT    NOT NULL REFERENCES karyawan (id),
  kursus_id   INTEGER NOT NULL REFERENCES kursus (kursus_id),
  tanggal     TEXT    NOT NULL,
  nilai       INTEGER CHECK (nilai BETWEEN 0 AND 100),
  PRIMARY KEY (karyawan_id, kursus_id)
);
INSERT INTO pendaftaran VALUES
  ('KRY-0250', 1, '2026-09-10', 88),
  ('KRY-0250', 2, '2026-10-02', NULL),
  ('KRY-0090', 2, '2026-10-02', 74);

SELECT k.nama, c.nama AS kursus, p.tanggal, p.nilai
FROM pendaftaran AS p
JOIN karyawan AS k ON k.id = p.karyawan_id
JOIN kursus   AS c ON c.kursus_id = p.kursus_id
ORDER BY k.nama, p.tanggal;
```

Ada tiga hal di sini.

`REFERENCES` membuat database menolak pendaftaran untuk karyawan yang tidak ada. Coba ganti `KRY-0090` jadi `KRY-9999`.

`PRIMARY KEY (karyawan_id, kursus_id)` memakai dua kolom sekaligus. Satu orang boleh ikut banyak kursus, satu kursus boleh diikuti banyak orang, tapi pasangan yang sama hanya boleh sekali.

Tabel penghubung seperti ini jawaban baku untuk hubungan banyak ke banyak. Pelamar dan lowongan, karyawan dan proyek, produk dan pesanan, semuanya memakai pola yang sama.

Satu catatan khusus SQLite: aturan foreign key baru diperiksa setelah `PRAGMA foreign_keys = ON` dijalankan. Kotak di halaman ini sudah menyalakannya. Di DB Browser for SQLite, centangnya ada di Edit Pragmas. PostgreSQL dan MySQL menyalakannya sejak awal.

## UPDATE dan DELETE tanpa penyesalan

Dua perintah ini tidak punya tombol undo. Kebiasaan yang menyelamatkan banyak orang: tulis `SELECT` dulu dengan `WHERE` yang sama, lihat baris mana yang kena, baru ganti jadi `UPDATE` atau `DELETE`.

```sql run
-- langkah 1: lihat dulu siapa yang kena
SELECT id, nama, kota FROM karyawan WHERE kota = 'Makassar' AND status = 'Aktif' AND departemen = 'IT';
```

```sql run
-- langkah 2: syaratnya sama persis, perintahnya diganti
UPDATE karyawan
SET kota = 'Surabaya'
WHERE kota = 'Makassar' AND status = 'Aktif' AND departemen = 'IT';

SELECT kota, COUNT(*) AS n
FROM karyawan
WHERE status = 'Aktif' AND departemen = 'IT'
GROUP BY kota;
```

`UPDATE` tanpa `WHERE` mengubah seluruh tabel. Kalau kamu pernah mendengar cerita orang memindahkan semua karyawan ke satu kota dalam satu detik, itulah sebabnya.

## Transaksi

Kadang dua perubahan harus berhasil bersama atau tidak sama sekali. Contohnya memindahkan anggaran antar departemen: yang satu dikurangi, yang lain ditambah. Kalau listrik mati di tengahnya, uangnya hilang.

```sql run
BEGIN;
UPDATE departemen SET target_headcount = target_headcount - 3 WHERE departemen = 'Operasional';
UPDATE departemen SET target_headcount = target_headcount + 3 WHERE departemen = 'IT';
COMMIT;

SELECT departemen, target_headcount
FROM departemen
WHERE departemen IN ('IT', 'Operasional');
```

`BEGIN` membuka transaksi, `COMMIT` mengesahkan semuanya. Kalau di tengah jalan kamu melihat ada yang salah, tulis `ROLLBACK` dan semua kembali seperti sebelum `BEGIN`. Saat bekerja di database sungguhan, biasakan: `BEGIN`, jalankan perubahan, `SELECT` untuk memeriksa, baru `COMMIT` atau `ROLLBACK`.

## Tiga pertanyaan untuk memecah tabel

Istilah resminya normalisasi. Kamu tidak perlu menghafal bentuk normal satu sampai lima. Tiga pertanyaan ini mencakup hampir semua kasus:

1. **Apakah satu sel berisi lebih dari satu nilai?** Kolom `keahlian` berisi `Excel, SQL, Python` harus dipecah jadi tabel sendiri, satu keahlian satu baris.
2. **Apakah ada kolom yang nilainya mengikuti kolom lain, bukan mengikuti kuncinya?** Kalau `penyedia` selalu mengikuti `kursus`, ia milik tabel kursus.
3. **Apakah ada kolom yang bisa dihitung dari kolom lain?** Usia bisa dihitung dari tanggal lahir. Jangan disimpan, karena besok sudah salah.

Pengecualiannya tabel untuk laporan. Di sana data sengaja digabung lagi supaya query analis pendek. Itu dibahas di level Senior.

## Mengubah bentuk tabel

```sql run
ALTER TABLE departemen ADD COLUMN lantai INTEGER;
UPDATE departemen SET lantai = 3 WHERE departemen IN ('IT', 'HR');
SELECT departemen, target_headcount, lantai FROM departemen;
```

Kolom baru terisi `NULL` untuk semua baris lama. Menambah kolom aman. Menghapus atau mengganti nama kolom berbahaya, karena laporan dan aplikasi yang memakainya langsung rusak.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Semua baris berubah | `UPDATE` tanpa `WHERE` | `SELECT` dulu, pakai transaksi |
| Data anak menggantung tanpa induk | foreign key tidak dipasang | `REFERENCES`, dan nyalakan pragma di SQLite |
| Nol di depan nomor telepon hilang | disimpan sebagai angka | simpan sebagai teks |
| Selisih beberapa rupiah | uang disimpan sebagai `REAL` | `INTEGER` atau `numeric` |
| Harus mengubah banyak baris untuk satu fakta | tabel belum dipecah | pindahkan fakta itu ke tabelnya sendiri |

## Latihan SQL-07

:::soal 7.1 sql
Buat tabel `ruang` dengan kolom `ruang_id` (kunci), `nama` (wajib, unik), dan `kapasitas` (wajib, lebih dari 0). Isi dua ruang: `Merapi` untuk 8 orang dan `Bromo` untuk 20 orang. Lalu tampilkan `nama` dan `kapasitas`, urut dari kapasitas terbesar.
---
CREATE TABLE ruang (
  ruang_id  INTEGER PRIMARY KEY,
  nama      TEXT NOT NULL UNIQUE,
  kapasitas INTEGER NOT NULL CHECK (kapasitas > 0)
);
INSERT INTO ruang (nama, kapasitas) VALUES ('Merapi', 8), ('Bromo', 20);
SELECT nama, kapasitas FROM ruang ORDER BY kapasitas DESC;
:::

:::soal 7.2 sql
Naikkan gaji semua Staff IT yang aktif sebesar 5 persen, dibulatkan ke rupiah penuh dengan `CAST(ROUND(...) AS INTEGER)`. Lalu tampilkan `nama` dan `gaji_pokok` mereka, urut dari gaji terbesar.
---
UPDATE karyawan
SET gaji_pokok = CAST(ROUND(gaji_pokok * 1.05) AS INTEGER)
WHERE departemen = 'IT' AND level = 'Staff' AND status = 'Aktif';
SELECT nama, gaji_pokok
FROM karyawan
WHERE departemen = 'IT' AND level = 'Staff' AND status = 'Aktif'
ORDER BY gaji_pokok DESC;
:::

:::soal 7.3 sql
Hapus dari `data_kotor` semua baris yang kotanya kosong, lalu tampilkan sisa barisnya sebagai `sisa`.
---
DELETE FROM data_kotor WHERE kota IS NULL;
SELECT COUNT(*) AS sisa FROM data_kotor;
:::

:::soal 7.4 sql
Buat tabel `mentor` yang menghubungkan karyawan dengan mentornya: `karyawan_id` (kunci, merujuk `karyawan`) dan `mentor_id` (wajib, merujuk `karyawan`), dengan aturan orang tidak boleh jadi mentor dirinya sendiri. Isi satu baris: `KRY-0226` dimentori `KRY-0290`. Tampilkan nama keduanya sebagai `karyawan` dan `mentor`.
---
CREATE TABLE mentor (
  karyawan_id TEXT PRIMARY KEY REFERENCES karyawan (id),
  mentor_id   TEXT NOT NULL REFERENCES karyawan (id),
  CHECK (karyawan_id <> mentor_id)
);
INSERT INTO mentor VALUES ('KRY-0226', 'KRY-0290');
SELECT k.nama AS karyawan, m.nama AS mentor
FROM mentor AS t
JOIN karyawan AS k ON k.id = t.karyawan_id
JOIN karyawan AS m ON m.id = t.mentor_id;
:::
===KUIS===
?? Apa yang dijamin oleh `PRIMARY KEY`?
= Nilainya unik dan mengenali tepat satu baris
- Kolomnya selalu berisi angka yang berurutan
- Tabelnya selalu tersimpan urut menurut kolom itu
- Barisnya tidak bisa dihapus oleh orang lain
> Kunci utama mengenali satu baris. Isinya boleh angka atau teks, yang penting unik dan tidak kosong.
?? Kenapa gaji sebaiknya tidak disimpan sebagai `REAL` atau `FLOAT`?
= Bilangan pecahan di komputer tidak persis, jadi muncul selisih kecil
- Ukurannya dua kali lebih besar daripada teks, jadi tabelnya lambat
- Tidak bisa diurutkan dari yang terbesar
- Tidak bisa menyimpan angka di atas satu juta
> `0.1 + 0.2` tidak persis 0,3 dalam bentuk pecahan biner. Untuk uang pakai `INTEGER` atau `numeric`.
?? Sebelum menjalankan `DELETE ... WHERE ...` di database kerja, langkah aman apa yang dilakukan lebih dulu?
= `SELECT` dengan `WHERE` yang sama untuk melihat baris yang kena
- Menjalankan `DELETE` tanpa `WHERE` di salinannya
- Menghapus indeks supaya prosesnya cepat
- Mengubah nama tabelnya dulu supaya tidak sedang dipakai orang lain
> Lihat dulu baris mana yang akan hilang. Kalau bisa, bungkus dengan `BEGIN` supaya masih bisa `ROLLBACK`.
?? Hubungan karyawan dan kursus: satu orang bisa ikut banyak kursus, satu kursus diikuti banyak orang. Rancangannya?
= Tabel penghubung berisi pasangan `karyawan_id` dan `kursus_id`
- Kolom `kursus_1`, `kursus_2`, `kursus_3` di tabel karyawan
- Kolom `kursus` berisi daftar yang dipisah koma
- Kolom `karyawan_id` di tabel kursus
> Hubungan banyak ke banyak selalu diselesaikan dengan tabel ketiga yang menyimpan pasangannya.
?? Aturan mana yang menolak jam pelatihan bernilai negatif?
= `CHECK (jam > 0)`
- `NOT NULL`
- `DEFAULT 0`
- `UNIQUE (jam, tanggal)`
> `CHECK` memeriksa syarat pada isinya. `NOT NULL` hanya memastikan ada isinya.
?? Kolom mana yang sebaiknya tidak disimpan di tabel karyawan?
= Usia, karena bisa dihitung dari tanggal lahir
- Tanggal masuk, karena jarang berubah
- Id departemen, karena ada di tabel lain
- Nama, karena bisa ada yang kembar
> Nilai yang bisa dihitung akan basi. Simpan tanggal lahirnya, hitung usianya saat dibutuhkan.
?? Apa fungsi `ROLLBACK`?
= Membatalkan semua perubahan sejak `BEGIN`
- Mengembalikan tabel yang dihapus minggu lalu
- Mengulang perintah terakhir yang gagal
- Menyimpan perubahan ke tabel cadangan
> `ROLLBACK` hanya berlaku untuk transaksi yang belum di-`COMMIT`. Setelah `COMMIT`, perubahan sudah sah.
?? Nomor telepon `081234567890` disimpan sebagai apa?
= Teks, supaya nol di depan tidak hilang
- `INTEGER`, karena isinya angka semua
- `REAL`, karena angkanya panjang
- `DATE`, karena panjangnya tetap
> Kalau tidak masuk akal untuk dijumlahkan, simpan sebagai teks.
?? Apa yang terjadi kalau `REFERENCES karyawan (id)` aktif dan kamu mendaftarkan `KRY-9999` yang tidak ada?
= Ditolak, karena induknya tidak ditemukan
- Diterima, dan karyawan baru dibuat otomatis
- Diterima, dengan `karyawan_id` diganti `NULL`
- Ditolak, karena teks tidak boleh jadi kunci
> Itulah gunanya foreign key: tidak ada baris anak yang menunjuk ke induk yang tidak ada.
?? Data pelatihan disimpan di satu tabel besar. Peserta terakhir sebuah kursus dihapus, dan informasi kursusnya ikut hilang. Apa akar masalahnya?
= Fakta tentang kursus menumpang di baris peserta
- Tabelnya tidak punya cukup banyak kolom
- `DELETE` seharusnya diganti dengan `UPDATE`
- Kursusnya tidak punya indeks
> Fakta tentang kursus harus punya tabel sendiri supaya tetap ada walaupun pesertanya kosong.
