<!--
judul: Model yang cepat
ringkas: Menemukan yang lambat dengan Performance Analyzer, mengecilkan model, dan mengurangi measure kembar.
-->
# Model yang cepat

**Tujuan modul:** membuat laporan yang terbuka dalam dua detik, dan model yang masih bisa dirawat orang lain setahun kemudian.

**Siapkan:** laporan dari modul [Satu layar, lima detik](pb-09-satu-layar-lima-detik.html).

## Ukur dulu, baru perbaiki

Buka ribbon **Optimize > Performance analyzer > Start recording**, lalu **Refresh visuals**. Tiap visual menunjukkan waktunya:

| Bagian | Artinya | Kalau besar |
|---|---|---|
| DAX query | menghitung angkanya | perbaiki measure atau modelnya |
| Visual display | menggambar di layar | kurangi titik atau baris yang ditampilkan |
| Other | menunggu giliran | kurangi jumlah visual di halaman |

Kebanyakan halaman lambat bukan karena rumusnya, tapi karena ada 25 visual yang saling menunggu. Hapus atau pindahkan dulu, baru ukur lagi. Ubah **satu** hal tiap kali, supaya kamu tahu mana yang menolong.

## Melihat dari dekat

Di hasil perekaman, ada pilihan untuk menyalin query atau membukanya di **DAX query view**. Tampilan ini juga tempat terbaik untuk menguji measure tanpa membuat visual:

```dax
EVALUATE
SUMMARIZECOLUMNS(
    produk[kategori],
    TREATAS({2026}, Kalender[Tahun]),
    "Penjualan", [Penjualan],
    "Margin", [Margin]
)
ORDER BY [Penjualan] DESC
```

Hasilnya harus sama dengan tabel di modul [Measure pertama](pb-05-measure-pertama.html): Dapur Rp{{=_tab('kategori')['Penjualan (juta)']['Dapur']|1}} juta di baris teratas. Simpan beberapa query seperti ini. Tiap kali modelnya diubah, jalankan lagi dan pastikan angkanya tetap.

## Kenapa kolom tertentu berat

Power BI menyimpan data per kolom, dan yang menentukan ukurannya adalah **berapa banyak nilai yang berbeda**, bukan berapa barisnya.

| Kolom | Nilai berbeda |
|---|---|
| `pesanan[waktu]`, sampai menit | {{=PS.waktu.nunique()|0}} |
| `pesanan[tanggal]` | {{=PS.waktu.dt.date.nunique()|0}} |
| `pesanan[jam]` | {{=PS.waktu.dt.hour.nunique()|0}} |
| `pesanan[status]` | {{=PS.status.nunique()|0}} |

Kolom `waktu` hampir unik di tiap baris, jadi tidak bisa dipadatkan. Setelah dipecah jadi `tanggal` dan `jam` di modul kedua, kolom aslinya boleh dibuang.

Urutan yang paling banyak hasilnya:

1. **Buang kolom yang tidak dipakai** di Power Query. Nama pelanggan, misalnya, tidak dibutuhkan di dashboard direksi, dan membuangnya sekaligus menjaga data pribadi.
2. **Buang baris yang tidak dibutuhkan.** Kalau laporannya hanya dua tahun, jangan memuat sepuluh.
3. **Matikan Auto date/time.**
4. **Ringkas di sumbernya** kalau rinciannya tidak pernah dilihat. Kunjungan per hari per perangkat jauh lebih kecil daripada satu baris per kunjungan.
5. Ganti kolom hitungan yang hanya dipakai menjumlahkan jadi measure.

## Measure kembar

Sepuluh measure, masing-masing butuh versi tahun lalu, pertumbuhan, dan akumulasi. Itu 40 measure yang hampir sama. **Calculation group** menggantikannya:

1. Buka tampilan Model, pilih **Calculation group** di ribbon.
2. Power BI meminta menyalakan *Discourage implicit measures*. Pilih **Yes**.
3. Beri nama grupnya `Waktu`, lalu isi itemnya:

```dax
Nilai = SELECTEDMEASURE()

Tahun lalu =
CALCULATE(
    SELECTEDMEASURE(),
    CALCULATETABLE(
        SAMEPERIODLASTYEAR(Kalender[Tanggal]),
        Kalender[Ada Data] = TRUE
    )
)

Pertumbuhan =
VAR Kini = SELECTEDMEASURE()
VAR Lalu =
    CALCULATE(
        SELECTEDMEASURE(),
        CALCULATETABLE(
            SAMEPERIODLASTYEAR(Kalender[Tanggal]),
            Kalender[Ada Data] = TRUE
        )
    )
RETURN DIVIDE(Kini - Lalu, Lalu)
```

`SELECTEDMEASURE()` berarti "measure apa pun yang sedang dipakai". Taruh kolom grupnya di Columns sebuah Matrix, dan `[Penjualan]`, `[Laba]`, `[Pembatalan]` semuanya mendapat ketiga versi itu. Untuk item Pertumbuhan, nyalakan **Dynamic format string** dan isi `"0.0%"`, supaya tampil sebagai persen.

## Memilih ukuran lewat slicer

**Field parameter** membuat pembaca memilih sendiri apa yang ditampilkan: **Modeling > New parameter > Fields**, lalu masukkan Penjualan, Laba, dan Jumlah Pesanan. Satu grafik melayani tiga pertanyaan. Pakai secukupnya: satu parameter per halaman sudah membuat orang berpikir.

## Catatan untuk penerusmu

- Isi **Description** tiap measure (tampilan Model, panel Properties). Penjelasannya muncul saat kursor diarahkan ke namanya.
- Kelompokkan measure ke **Display folder**: Penjualan, Pelanggan, Iklan.
- Tulis satu halaman tersembunyi bernama `Catatan`: sumber data, kapan diperbarui, definisi tiap angka, dan siapa pemiliknya.

## Kesalahan yang paling sering

- Mengoptimalkan rumus 5 milidetik, sementara halamannya berisi 30 visual.
- Mengubah lima hal sekaligus, lalu tidak tahu mana yang merusak angka.
- Tidak punya angka pembanding untuk membuktikan bahwa hasilnya masih sama.

## Latihan

:::soal 10.1 angka
Jalankan `EVALUATE` di atas dengan `kota[wilayah]` sebagai pengganti kategori.

? Penjualan Sumatera 2026 | angka:1 | _tab('wilayah')['Penjualan (juta)']['Sumatera'] | juta rupiah
? Margin Sumatera 2026 | angka:1 | _tab('wilayah')['Margin %']['Sumatera'] | %
---
Rp{{0}} juta dengan margin {{1}} persen. Kalau angkanya sama dengan di Matrix, measure-mu tidak bergantung pada visual tertentu.
:::

:::soal 10.2 angka
Hitung banyaknya nilai yang berbeda memakai `DISTINCTCOUNT`.

? Nilai berbeda di `item_pesanan[harga_satuan]` | angka:0 | int(ITEM.harga_satuan.nunique()) | nilai
? Nilai berbeda di `pesanan[ongkir]` | angka:0 | int(PS.ongkir.nunique()) | nilai
---
{{0}} dan {{1}}. Keduanya kecil, jadi mudah dipadatkan walaupun barisnya puluhan ribu.
:::

:::soal 10.3 teks
Rekam halaman utamamu dengan Performance analyzer. Sebutkan visual paling lambat, bagian mana yang paling besar, dan satu perubahan yang kamu coba. Apakah waktunya turun?
---
Yang dicari: satu perubahan pada satu waktu, waktu sebelum dan sesudah, dan bukti bahwa angkanya tidak berubah. Di laptopmu semuanya mungkin sudah di bawah satu detik, dan itu tidak apa-apa. Kebiasaan mengukurnya yang dilatih.
:::
