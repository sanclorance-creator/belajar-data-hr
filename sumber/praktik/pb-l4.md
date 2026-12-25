Level Senior. Empat soal pertama tentang model dan keamanan, empat terakhir adalah proyek kecil dengan [toko-powerbi.zip](latihan/toko-powerbi.zip). Aturan lisensi bisa berubah, jadi periksa halaman resminya sebelum dipakai untuk kantor.

@@ Kolom yang berat
? Kolom yang paling banyak memakan tempat di model | pilih | Yang nilainya hampir semua berbeda, seperti waktu sampai detik | Yang namanya paling panjang;Yang isinya hanya dua macam;Yang diletakkan paling kanan
? Nilai berbeda di `pesanan[waktu]`, sampai menit | angka:0 | PS.waktu.nunique() | nilai
? Nilai berbeda kalau hanya tanggalnya | angka:0 | PS.waktu.dt.normalize().nunique() | nilai
! DISTINCTCOUNT, atau Column distribution di Power Query.
> Dari {{1}} jadi {{2}}. Kalau jamnya dibutuhkan, pecah jadi dua kolom: tanggal dan jam.

@@ Laporan yang lambat
Performance analyzer menunjukkan satu tabel berisi 40.000 baris butuh 9 detik, visual lain di bawah 0,3 detik.
? Yang dikerjakan lebih dulu | pilih | Tabel itu: ringkas, atau pindahkan ke halaman rincian yang tersaring | Semua visual lain dioptimalkan dulu;Beli laptop baru;Ganti warna tema
? Setelah mengubah sebuah measure supaya cepat, yang wajib diperiksa | pilih | Angkanya masih sama dengan sebelumnya | Ukuran hurufnya;Nama filenya;Jumlah halamannya
? Dua belas measure Tahun Lalu untuk dua belas ukuran, lebih ringkas dengan | pilih | Calculation group | Dua belas bookmark;Dua belas file;Kolom hitungan
! Ukur dulu, ubah satu hal, ukur lagi.
> Mengoptimalkan yang sudah cepat tidak terasa oleh siapa pun.

@@ Siapa boleh melihat apa
Buat peran yang hanya melihat **Sulawesi**, lalu uji dengan View as. Tahun 2026.
? Penjualan yang ia lihat | angka:1 | rentang(OK_,'2026-01-01','2026-11-30').query("wilayah=='Sulawesi'").nilai.sum()/1e6 | juta rupiah
? Pesanan Selesai yang ia lihat | angka:0 | rentang(OK_,'2026-01-01','2026-11-30').query("wilayah=='Sulawesi'").pesanan_id.nunique() | pesanan
? Ia diberi peran Contributor di workspace. Akibatnya | pilih | Ia melihat semua wilayah, aturan baris tidak berlaku | Ia tetap hanya melihat Sulawesi;Ia tidak bisa membuka apa pun;Laporannya terhapus
! Aturan barisnya di tabel `kota`. Saringannya mengalir sampai ke item_pesanan.
> Rp{{0}} juta dari {{1}} pesanan. Aturan baris hanya berlaku untuk Viewer, jadi pembaca cukup diberi app.

@@ Membagikan dengan aman
? Laporan berisi data gaji sungguhan ingin ditaruh di portofolio | pilih | Jangan. Buat ulang dengan data fiktif | Publish to web dengan nama orang disamarkan sebagian;Kirim file .pbix ke perekrut;Beri kata sandi di judulnya
? Sumber datanya file di server kantor, laporannya sudah di-publish | pilih | Pasang gateway dan atur scheduled refresh | Buka laptopmu tiap pagi dan publish ulang;Pindahkan ke My workspace;Matikan RLS
? Manajer wilayah meminta file .pbix yang datanya semua wilayah | pilih | Tolak, tawarkan app dengan perannya, atau file yang datanya sudah disaring | Kirim, karena RLS melindunginya;Kirim lewat email pribadi;Kirim dengan nama file yang samar
! Di file Desktop, semua data tetap ada dan bisa dibuka.
> Keamanan yang sebenarnya ada di apa yang dimuat ke dalam file, bukan di apa yang disembunyikan di halamannya.

@@ Proyek: kesehatan toko
Direktur bertanya, "Apa yang berubah sejak September?" Bandingkan **September sampai November 2026** dengan **Juni sampai Agustus 2026**.
? Perubahan penjualan | angka:1 | 100*(jual('2026-09-01','2026-11-30')/jual('2026-06-01','2026-08-31')-1) | %
? Perubahan jumlah pesanan Selesai | angka:1 | 100*(npes('2026-09-01','2026-11-30')/npes('2026-06-01','2026-08-31')-1) | %
? Perubahan nilai per pesanan | angka:1 | 100*((jual('2026-09-01','2026-11-30')/npes('2026-09-01','2026-11-30'))/(jual('2026-06-01','2026-08-31')/npes('2026-06-01','2026-08-31'))-1) | %
! Satu slicer periode, tiga measure. Turun ditulis minus.
> Penjualan {{0}}%, pesanan {{1}}%, nilai per pesanan {{2}}%. Penjualan yang hampir datar menyembunyikan dua perubahan yang berlawanan.

@@ Proyek: dua temuan
Masih periode yang sama, semua status dihitung.
? Pembatalan luar Jawa, September sampai November | angka:1 | batal(True,'2026-09-01','2026-11-30') | %
? Pembatalan luar Jawa, Juni sampai Agustus | angka:1 | batal(True,'2026-06-01','2026-08-31') | %
? Ongkir rata-rata luar Jawa, September sampai November | angka:0~5 | ongkir(True,'2026-09-01','2026-11-30') | rupiah
! Tambahkan kolom atau grup "Jawa / Luar Jawa" di tabel kota.
> Dari {{1}}% jadi {{0}}%, saat ongkirnya naik jadi Rp{{2}}. Ini kandidat judul halaman pertamamu.

@@ Proyek: judul halaman
? Judul halaman utama yang paling kuat | pilih | Pesanan naik, tapi pembatalan luar Jawa naik lebih dari tiga kali sejak ongkir berubah | Dashboard Penjualan Toko Maju Online 2026;Ringkasan Kinerja Bisnis Terintegrasi;Penjualan, Pesanan, Pembatalan, Ongkir
? Halaman kedua sebaiknya berisi | pilih | Pembatalan per wilayah dan per bulan, dengan ongkirnya | Biodata pembuatnya;Semua kolom yang ada di data;Grafik yang tidak muat di halaman pertama
? Di dokumentasinya wajib ada | pilih | Definisi tiap ukuran dan apa yang tidak dihitung | Riwayat semua warna yang pernah dicoba;Kode sumber Power BI;Nama semua teman yang membantu
! Halaman utama menjawab "apa yang berubah", halaman berikutnya "di mana dan kenapa".
> Pembaca menelusuri dari atas ke bawah. Dokumentasi satu halaman membuat orang lain bisa meneruskan pekerjaanmu.

@@ Wawancara
? "Angka di dashboard-mu beda dengan laporan keuangan." Jawaban terbaik | pilih | Tanyakan definisi mereka, cocokkan satu bulan, lalu telusuri selisihnya | Dashboard saya pasti benar karena otomatis;Saya ganti angkanya supaya sama;Itu urusan bagian keuangan
? "Kapan kamu tidak memakai Power BI?" | pilih | Untuk satu angka sekali pakai, atau analisis yang butuh uji statistik | Tidak pernah, Power BI selalu paling tepat;Saat datanya lebih dari seribu baris;Saat diminta direktur
? "Kenapa margin tidak dibuat sebagai kolom?" | pilih | Margin tiap baris tidak bisa dijumlahkan atau dirata-ratakan dengan benar | Karena kolom tidak bisa berisi desimal;Karena measure lebih mudah diketik;Karena kolom tidak bisa diberi nama
! Pewawancara mencari cara berpikir, bukan hafalan.
> Jawaban yang baik menyebut apa yang kamu periksa lebih dulu dan kenapa.
