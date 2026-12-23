<!--
judul: SQL-03 Menggabungkan tabel
ringkas: JOIN dan LEFT JOIN: menyambungkan tabel lewat kolom kunci tanpa baris hilang atau dobel.
-->
# Menggabungkan tabel dengan JOIN

**Tujuan modul:** menyambungkan dua tabel lewat kolom kunci, tahu kapan memakai `JOIN` dan kapan `LEFT JOIN`, dan mengenali dua jebakan yang diam-diam merusak angka.

## 1. Kenapa datanya dipisah-pisah?

Di database, setiap hal punya tabelnya sendiri. Data karyawan di `karyawan`, data departemen di `departemen`. Kalau nama kepala departemen ditulis di 53 baris karyawan Operasional, lalu kepalanya diganti, ada 53 sel yang harus diubah. Dengan tabel terpisah, cukup satu.

Akibatnya, menjawab pertanyaan sering butuh lebih dari satu tabel. Lihat isi tabel `departemen`:

```sql run
SELECT * FROM departemen;
```

Yang tersimpan hanya **ID** kepala departemen. Namanya ada di tabel `karyawan`.

- **Primary key** adalah kolom yang nilainya unik untuk setiap baris, seperti `id` di tabel `karyawan`.
- **Foreign key** adalah kolom yang menunjuk ke primary key tabel lain, seperti `kepala_id` di tabel `departemen`.

## 2. JOIN pertama

{{gambar:sql_join}}

```sql run
SELECT d.departemen, k.nama AS kepala, k.kota
FROM departemen AS d
JOIN karyawan AS k ON k.id = d.kepala_id;
```

Kalau di Excel, ini sama dengan XLOOKUP dari `kepala_id` ke kolom `id`. Bedanya, sekali `JOIN` semua kolom tabel kedua langsung tersedia.

- `AS d` dan `AS k` adalah nama panggilan supaya query tidak panjang.
- `ON` menyebutkan kolom mana yang harus cocok.
- `k.nama` berarti "kolom nama milik tabel k". Awalan ini wajib kalau nama kolomnya ada di kedua tabel. `departemen` adalah contohnya.

## 3. JOIN atau LEFT JOIN?

Tabel `departemen` punya 7 baris, tapi hasil tadi cuma 5. HR dan Legal hilang karena belum punya kepala, jadi tidak ada baris yang cocok.

{{gambar:sql_innerleft}}

```sql run
SELECT d.departemen, k.nama AS kepala
FROM departemen AS d
LEFT JOIN karyawan AS k ON k.id = d.kepala_id;
```

`LEFT JOIN` mempertahankan semua baris dari tabel yang disebut **pertama** (sebelah kiri). Yang tidak punya pasangan diisi NULL.

Pilih dengan pertanyaan ini: *kalau tidak ada pasangannya, apakah barisnya tetap ingin kulihat?* Kalau ya, pakai `LEFT JOIN`. Untuk laporan "daftar semua departemen dan kepalanya", yang kosong justru yang paling penting.

### Mencari yang tidak punya pasangan

```sql run
SELECT d.departemen
FROM departemen AS d
LEFT JOIN karyawan AS k ON k.id = d.kepala_id
WHERE k.id IS NULL;
```

Pola `LEFT JOIN ... WHERE ... IS NULL` berguna untuk banyak hal: karyawan yang belum ikut pelatihan, lowongan yang belum ada pelamarnya, dan seterusnya.

## 4. Menggabungkan sambil meringkas

Pertanyaan yang nyata: departemen mana yang paling kekurangan orang dibanding targetnya?

```sql run
SELECT d.departemen,
       d.target_headcount                AS target,
       COUNT(k.id)                       AS aktif,
       d.target_headcount - COUNT(k.id)  AS kurang
FROM departemen AS d
LEFT JOIN karyawan AS k
       ON k.departemen = d.departemen
      AND k.status = 'Aktif'
GROUP BY d.departemen
ORDER BY kurang DESC;
```

Sales kurang 7 orang, paling banyak. Dua detail kecil di sini penting:

- **`COUNT(k.id)`, bukan `COUNT(*)`.** Legal belum punya karyawan, tapi `LEFT JOIN` tetap memberinya satu baris berisi NULL. `COUNT(*)` akan menghitung baris kosong itu sebagai 1 orang.
- **Syarat `k.status = 'Aktif'` ditaruh di `ON`, bukan di `WHERE`.** Lihat jebakan berikut.

### Jebakan 1: WHERE membatalkan LEFT JOIN

```sql run
SELECT d.departemen, COUNT(k.id) AS aktif
FROM departemen AS d
LEFT JOIN karyawan AS k ON k.departemen = d.departemen
WHERE k.status = 'Aktif'
GROUP BY d.departemen;
```

Legal hilang lagi. Untuk Legal, `k.status` bernilai NULL, dan NULL tidak sama dengan `'Aktif'`, jadi barisnya dibuang oleh `WHERE`. Aturannya: syarat untuk tabel **kanan** ditulis di `ON`, syarat untuk tabel **kiri** ditulis di `WHERE`.

### Jebakan 2: baris berlipat ganda

{{gambar:sql_fanout}}

Misalnya kamu ingin jumlah karyawan dan jumlah pelamar per departemen, lalu langsung menggabungkan keduanya:

```sql run
SELECT k.departemen, COUNT(*) AS jumlah
FROM karyawan AS k
JOIN rekrutmen AS r ON r.departemen = k.departemen
WHERE k.status = 'Aktif'
GROUP BY k.departemen;
```

HR muncul dengan 460, padahal karyawan aktifnya 20 dan pelamarnya 23. Setiap karyawan bertemu setiap pelamar: 20 × 23 = 460. Query ini berjalan tanpa error, jadi yang bisa menyelamatkanmu hanya kebiasaan mengecek.

Obatnya: ringkas dulu masing-masing tabel sampai satu baris per departemen, baru gabungkan. Caranya ada di SQL-04.

**Kebiasaan aman:** sebelum dan sesudah `JOIN`, hitung barisnya dengan `COUNT(*)`. Kalau bertambah tanpa kamu harapkan, kuncinya tidak unik.

## Tiga tabel dalam satu query

`JOIN` bisa disambung terus. Setiap `JOIN` menempelkan satu tabel ke hasil sebelumnya. Contoh: nama kepala tiap departemen, targetnya, dan jumlah pelamarnya tahun ini.

```sql run
SELECT d.departemen,
       COALESCE(k.nama, 'belum ada') AS kepala,
       d.target_headcount            AS target,
       COUNT(r.kandidat_id)          AS pelamar
FROM departemen AS d
LEFT JOIN karyawan  AS k ON k.id = d.kepala_id
LEFT JOIN rekrutmen AS r ON r.departemen = d.departemen
GROUP BY d.departemen, k.nama, d.target_headcount
ORDER BY d.departemen;
```

Dua kali `LEFT JOIN` menjaga ketujuh departemen tetap muncul. Kalau yang pertama diganti `JOIN`, HR dan Legal hilang karena belum punya kepala.

Ini aman karena `karyawan` hanya menyumbang satu baris per departemen (satu kepala). Begitu ada dua tabel yang sama-sama bisa menyumbang banyak baris, kembali ke jebakan baris berlipat: ringkas dulu masing-masing.

## Menggabungkan dengan rentang

Syarat setelah `ON` tidak harus tanda sama dengan. Misalnya tabel golongan gaji, yang mencocokkan setiap orang ke dalam sebuah rentang:

```sql run
WITH golongan (nama_gol, bawah, atas) AS (
  VALUES ('A', 0, 7499999), ('B', 7500000, 11999999), ('C', 12000000, 999999999)
)
SELECT g.nama_gol, COUNT(*) AS orang, MIN(k.gaji_pokok) AS terendah, MAX(k.gaji_pokok) AS tertinggi
FROM karyawan AS k
JOIN golongan AS g ON k.gaji_pokok BETWEEN g.bawah AND g.atas
WHERE k.status = 'Aktif'
GROUP BY g.nama_gol;
```

Bandingkan dengan `CASE WHEN`. Hasilnya sama, tapi di sini batasnya tersimpan sebagai data. Kalau tahun depan golongannya berubah, kamu mengubah isi tabel, bukan mengubah lima query. Pastikan rentangnya tidak tumpang tindih, supaya satu orang tidak masuk dua golongan.

## Kebiasaan: hitung sebelum dan sesudah

Kesalahan `JOIN` jarang memunculkan pesan error. Hasilnya tetap keluar, hanya jumlahnya yang salah. Jadi periksa jumlah barisnya:

```sql run
SELECT (SELECT COUNT(*) FROM karyawan WHERE status = 'Aktif') AS sebelum,
       (SELECT COUNT(*)
        FROM karyawan AS k
        JOIN departemen AS d ON d.departemen = k.departemen
        WHERE k.status = 'Aktif') AS sesudah;
```

- **Sama**: setiap baris punya tepat satu pasangan. Aman.
- **Berkurang**: ada yang tidak punya pasangan. Cari siapa mereka.
- **Bertambah**: kunci di tabel kedua kembar. Ringkas dulu.

## 5. Ringkasan

| Kamu ingin | Pakai |
|---|---|
| Hanya baris yang cocok di kedua tabel | `JOIN` |
| Semua baris tabel kiri, cocok atau tidak | `LEFT JOIN` |
| Hanya baris tabel kiri yang tidak punya pasangan | `LEFT JOIN` lalu `WHERE kanan.kunci IS NULL` |

Kamu akan menemukan `RIGHT JOIN` dan `FULL JOIN` juga. `RIGHT JOIN` bisa selalu ditulis sebagai `LEFT JOIN` dengan urutan tabel dibalik, jadi kuasai dua yang di atas dulu.

## 6. Latihan SQL-03

:::soal S3.1 sql
Tampilkan `departemen`, nama kepalanya, dan `gaji_pokok` kepalanya. Hanya departemen yang sudah punya kepala.
---
SELECT d.departemen, k.nama, k.gaji_pokok
FROM departemen AS d
JOIN karyawan AS k ON k.id = d.kepala_id;
:::

:::soal S3.2 sql
Tampilkan **semua** departemen beserta jumlah pelamarnya di tabel `rekrutmen`. Departemen tanpa pelamar harus muncul dengan angka 0.
---
SELECT d.departemen, COUNT(r.kandidat_id) AS pelamar
FROM departemen AS d
LEFT JOIN rekrutmen AS r ON r.departemen = d.departemen
GROUP BY d.departemen;
:::

:::soal S3.3 sql
Departemen mana yang tidak punya karyawan aktif sama sekali? Tampilkan `departemen` saja.
---
SELECT d.departemen
FROM departemen AS d
LEFT JOIN karyawan AS k ON k.departemen = d.departemen AND k.status = 'Aktif'
WHERE k.id IS NULL;
:::

:::soal S3.4 sql
Tampilkan `nama` dan `departemen` karyawan aktif yang bekerja di kota yang sama dengan kepala departemennya. Kepalanya sendiri jangan ikut. Petunjuk: tabel `karyawan` dipakai dua kali dengan nama panggilan berbeda.
---
SELECT k.nama, k.departemen
FROM karyawan AS k
JOIN departemen AS d ON d.departemen = k.departemen
JOIN karyawan AS kepala ON kepala.id = d.kepala_id
WHERE k.status = 'Aktif'
  AND k.kota = kepala.kota
  AND k.id <> kepala.id;
:::

:::soal S3.5 sql
Tampilkan departemen yang jumlah karyawan aktifnya masih di bawah target. Kolomnya `departemen`, `target`, `aktif`, dan `kurang`, urut dari kekurangan terbesar. Departemen yang belum punya karyawan harus ikut muncul.
---
SELECT d.departemen, d.target_headcount AS target,
       COUNT(k.id) AS aktif,
       d.target_headcount - COUNT(k.id) AS kurang
FROM departemen AS d
LEFT JOIN karyawan AS k ON k.departemen = d.departemen AND k.status = 'Aktif'
GROUP BY d.departemen, d.target_headcount
HAVING COUNT(k.id) < d.target_headcount
ORDER BY kurang DESC;
:::

Lanjut ke **[SQL-04 Query bertingkat](sq-04-query-bertingkat.html)**.
