<!--
judul: Berbagi dan mengamankan
ringkas: Membatasi siapa melihat apa, memilih cara berbagi, dan menjadwalkan pembaruan data.
-->
# Berbagi dan mengamankan

**Tujuan modul:** mengirim laporan ke orang yang tepat, dengan baris yang memang boleh mereka lihat, dan data yang diperbarui sendiri.

**Siapkan:** laporan yang sudah jadi. Bagian service boleh dibaca saja kalau kamu belum punya akun kantor atau kampus.

## Yang perlu diketahui soal akun

Power BI Desktop bebas dipakai. Yang butuh akun adalah **Power BI service**, tempat laporan dibuka lewat browser. Aturan pentingnya:

- Pendaftaran butuh email **kantor atau kampus**. Gmail, Outlook.com, dan Hotmail tidak diterima.
- Lisensi **Free** hanya untuk ruang pribadimu, *My workspace*. Untuk membagikan ke orang lain dibutuhkan **Pro** (pengirim dan pembacanya), atau kapasitas khusus milik perusahaan.
- Kalau kampusmu tidak menyediakan Microsoft 365, ada jalan lewat uji coba Microsoft 365, yang membuatkan alamat kerja baru. Baca syarat dan tanggal penagihannya dulu sebelum memasukkan kartu.

Untuk belajar dan portofolio, semua itu tidak wajib. Yang selalu bisa tanpa akun: kirim file `.pbix`, ekspor ke PDF (**File > Export > Export to PDF**), atau rekam layarmu satu menit sambil menjelaskan temuannya.

## Publish to web: hati-hati

Di service ada pilihan **Publish to web**. Namanya terdengar pas untuk portofolio, dan memang bisa dipakai untuk itu, **hanya dengan data fiktif**. Tautannya terbuka untuk siapa saja di internet, tanpa masuk, dan bisa ditemukan mesin pencari. Jangan pernah memakainya untuk data perusahaan, sekecil apa pun.

## Workspace dan app

| Tempat | Untuk | Siapa yang masuk |
|---|---|---|
| My workspace | coba-coba | kamu saja |
| Workspace | tim yang mengerjakan | beberapa orang, dengan peran |
| App | pembaca | sebanyak yang dibutuhkan |

Empat peran di workspace, dari yang paling kuat: **Admin**, **Member**, **Contributor**, **Viewer**. Beri yang paling rendah yang masih cukup. Pembaca biasa tidak perlu masuk workspace, cukup diberi app.

## Row-level security

Manajer Jawa hanya boleh melihat Jawa. Membuat lima file untuk lima wilayah berarti lima kali kerja dan lima kemungkinan salah. Cukup satu file dengan aturan baris.

{{gambar:pb_rls}}

1. **Modeling > Manage roles > New**. Beri nama `Manajer Jawa`.
2. Pilih tabel `kota`, dan buat aturan `wilayah` sama dengan `Jawa`.
3. **Modeling > View as**, centang peran itu. Laporanmu sekarang tampil seperti yang dilihat manajer Jawa.
4. Setelah di-publish, di service buka pengaturan **Security** pada semantic model-nya, lalu masukkan email orangnya ke peran itu.

Kalau wilayahnya banyak, satu peran cukup untuk semua. Buat tabel `akses` berisi email dan wilayah, lalu tulis aturannya di editor DAX pada tabel `kota`:

```dax
kota[wilayah] =
LOOKUPVALUE(akses[wilayah], akses[email], USERPRINCIPALNAME())
```

`USERPRINCIPALNAME()` berisi email orang yang sedang membuka. Orang baru cukup ditambahkan di tabel, tanpa menyentuh laporannya. Uji dengan **View as > Other user**.

Dua hal yang sering terlewat:

- Aturan baris hanya berlaku untuk **Viewer**. Admin, Member, dan Contributor di workspace tetap melihat semuanya.
- Periksa measure yang tidak ikut tersaring. `iklan_harian` tidak punya wilayah, jadi manajer Jawa melihat biaya iklan **seluruh** toko di samping penjualan Jawa saja. ROAS-nya terlihat lebih buruk daripada kenyataannya. Sembunyikan kartunya, atau beri keterangan.

## Data yang diperbarui sendiri

Setelah di-publish, service perlu mengambil data dari sumbernya:

- **Sumber di internet** (SharePoint, database cloud): bisa langsung.
- **Sumber di laptop atau server kantor**: butuh **gateway**, program kecil yang dipasang di komputer yang selalu menyala dan bisa mencapai datanya.

Jadwalnya diatur di **Scheduled refresh**: dengan Pro sampai 8 kali sehari. Isi juga email yang diberi tahu kalau gagal, dan jangan hanya emailmu.

Untuk tabel yang sangat besar, ada **incremental refresh**: hanya data terbaru yang diambil ulang. Caranya membuat dua parameter bernama persis `RangeStart` dan `RangeEnd` bertipe Date/Time, menyaring kolom tanggal dengan keduanya, lalu mengatur kebijakannya di tabel itu. Huruf besar kecilnya harus tepat.

## Kesalahan yang paling sering

- Mengirim file `.pbix` ke manajer wilayah dan merasa aman karena RLS sudah dibuat. Di file Desktop, semua data tetap ada dan bisa dibuka.
- Menguji RLS dengan akun sendiri sebagai Admin, lalu mengira aturannya rusak.
- Menjadwalkan refresh jam 8 pagi, tepat saat semua orang membuka laporannya. Pilih jam 5.

## Latihan

:::soal 11.1 angka
Buat peran `Manajer Sumatera`, lalu lihat dengan **View as**. Saring tahun 2026.

? Penjualan yang ia lihat | angka:1 | _tab('wilayah')['Penjualan (juta)']['Sumatera'] | juta rupiah
? Biaya iklan yang ia lihat | angka:1 | IKS.biaya.sum()/1e6 | juta rupiah
---
Penjualan Rp{{0}} juta, tapi biaya iklannya Rp{{1}} juta, milik seluruh toko. Tabel iklan tidak punya hubungan dengan `kota`, jadi tidak ikut tersaring.
:::

:::soal 11.2 angka
Pilih jawaban yang tepat.

? Kamu punya Gmail dan ingin membuat laporan untuk belajar | pilih | Cukup Power BI Desktop, tanpa akun | Harus membeli lisensi Pro dulu;Tidak bisa sama sekali;Harus memasang gateway
? Dua puluh pembaca, perusahaan tanpa kapasitas khusus | pilih | Pengirim dan pembaca sama-sama butuh Pro | Cukup pengirimnya yang Pro;Semua boleh memakai Free;Pakai Publish to web
? Sumber data ada di server kantor | pilih | Pasang gateway | Pindahkan ke My workspace;Matikan RLS;Ubah jadi CSV tiap pagi
? Portofolio dengan data fiktif | pilih | Publish to web boleh dipakai | Kirim kata sandi akunmu;Bagikan workspace kantor;Unggah data pelanggan asli
---
Lisensi dan harga berubah dari waktu ke waktu. Sebelum memutuskan untuk perusahaan, periksa halaman resminya.
:::

:::soal 11.3 teks
Kepala cabang meminta file `.pbix` supaya bisa "mengutak-atik sendiri". Di dalamnya ada data semua cabang. Apa jawabanmu?
---
Jelaskan bahwa file itu memuat seluruh data, dan aturan baris tidak melindunginya di Desktop. Tawarkan dua pilihan: akses Viewer lewat app dengan peran cabangnya, dan fitur personalisasi visual supaya ia tetap bisa mencoba. Kalau ia benar-benar butuh file, buatkan versi yang datanya sudah disaring di Power Query hanya untuk cabangnya.
:::
