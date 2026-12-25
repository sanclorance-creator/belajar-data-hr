Pakai [latihan-bisnis.xlsx](latihan/latihan-bisnis.xlsx), sheet **Tim_Sales**, **Pipeline**, dan **Bulanan**. Anggap hari ini **1 Desember 2026**.

@@ Sampai mana tim ini
Dari sheet Tim_Sales, semua orang, **Januari sampai November 2026**.
? Pencapaian tim | angka:1 | 100*TIM.Realisasi.sum()/TIM.Target.sum() | %
? Bulan dengan pencapaian terendah | teks | (TIM.groupby('Bulan').Realisasi.sum()/TIM.groupby('Bulan').Target.sum()).idxmin() | September;September 2026;Sep 2026
? Pencapaian bulan itu | angka:1 | 100*(TIM.groupby('Bulan').Realisasi.sum()/TIM.groupby('Bulan').Target.sum()).min() | %
! Jumlahkan dulu realisasi dan target semua orang, baru dibagi.
> Tim mencapai {{0}}%. Bulan terburuk {{1}} dengan {{2}}%.

@@ Laju yang dibutuhkan
**Eka Putri** punya target setahun Rp304 juta. Realisasinya sampai November ada di sheet.
? Realisasi sampai November | angka:2 | TIM[TIM.Sales=='Eka Putri'].Realisasi.sum()/1e6 | juta rupiah
? Yang dibutuhkan di bulan Desember | angka:2 | 304-TIM[TIM.Sales=='Eka Putri'].Realisasi.sum()/1e6 | juta rupiah
? Dibanding rata-rata bulanannya, berapa kali lipat | angka:2 | (304-TIM[TIM.Sales=='Eka Putri'].Realisasi.sum()/1e6)/(TIM[TIM.Sales=='Eka Putri'].Realisasi.mean()/1e6) | kali
! Rata-rata bulanan = realisasi ÷ 11.
> Sudah Rp{{0}} juta, kurang Rp{{1}} juta, atau {{2}} kali rata-rata bulanannya. Masih mungkin: di bulan November ia mencapai Rp33 juta.

@@ Kenapa pencapaiannya rendah
Dari sheet Pipeline, hitung untuk **Intan Permata**. Hanya peluang yang sudah menang atau kalah.
? Banyak peluang | angka:0 | ((PP.Sales=='Intan Permata')&(PP.Status!='Terbuka')).sum() | peluang
? Win rate | angka:1 | 100*(PP[(PP.Sales=='Intan Permata')&(PP.Status!='Terbuka')].Status=='Menang').mean() | %
? Dibanding win rate tim 18,7%, yang paling perlu dibantu | pilih | Cara menutup kesepakatannya | Jumlah peluangnya, karena paling sedikit di tim;Nilai tiap peluangnya, karena terlalu kecil;Tidak ada, pencapaiannya sudah di atas target
! COUNTIFS dengan Sales dan Status.
> {{0}} peluang, tidak jauh dari rata-rata orang lain, tapi win rate-nya {{1}}%, separuh dari tim. Dampingi percakapannya di tahap Penawaran dan Negosiasi.

@@ Tahap Penawaran
Hitung untuk semua peluang di sheet Pipeline.
? Peluang yang sampai ke tahap Penawaran atau lebih jauh, dan sudah ada hasilnya di tahap itu | angka:0 | TAHAPAN.iloc[2,0] | peluang
? Persen yang lolos dari Penawaran ke Negosiasi | angka:1 | TAHAPAN.iloc[2,2] | %
? Alasan kalah terbanyak di tahap Penawaran | teks | PP[(PP.Tahap_Terakhir=='Penawaran')&(PP.Status=='Kalah')].Alasan_Kalah.value_counts().idxmax()
! Yang lolos = semua yang Tahap_Terakhir-nya Negosiasi. Yang gugur = Tahap_Terakhir Penawaran dan Status Kalah.
> Dari {{0}} peluang, {{1}}% lolos. Alasan terbanyak {{2}}. Sebelum menurunkan harga, tanyakan ke tiga klien yang kalah: mahal dibanding siapa?

@@ Pipeline yang jujur
Ada 24 peluang terbuka. Pakai kemungkinan menang ini: Kontak awal 20%, Kebutuhan 28%, Penawaran 44%, Negosiasi 71%.
? Total nilai peluang terbuka | angka:1 | PP[PP.Status=='Terbuka'].Nilai.sum()/1e6 | juta rupiah
? Nilai tertimbang | angka:1~0.2 | (PP[PP.Status=='Terbuka'].Nilai*PP[PP.Status=='Terbuka'].Tahap_Terakhir.map({'Kontak awal':.2,'Kebutuhan':.28,'Penawaran':.44,'Negosiasi':.71})).sum()/1e6 | juta rupiah
? Tahap yang menyumbang nilai tertimbang terbesar | teks | (PP[PP.Status=='Terbuka'].Nilai*PP[PP.Status=='Terbuka'].Tahap_Terakhir.map({'Kontak awal':.2,'Kebutuhan':.28,'Penawaran':.44,'Negosiasi':.71})).groupby(PP[PP.Status=='Terbuka'].Tahap_Terakhir).sum().idxmax()
! SUMIFS nilai per tahap dulu, lalu kalikan.
> Dari Rp{{0}} juta, yang masuk akal diharapkan Rp{{1}} juta. Paling banyak dari tahap {{2}}, jadi di situlah tenaga minggu ini sebaiknya dipakai.

@@ Asal yang berbeda
Bandingkan peluang dari **Pameran** dan **Telepon**, yang sudah menang atau kalah.
? Win rate Pameran | angka:1 | 100*(PP[(PP.Sumber=='Pameran')&(PP.Status!='Terbuka')].Status=='Menang').mean() | %
? Win rate Telepon | angka:1 | 100*(PP[(PP.Sumber=='Telepon')&(PP.Status!='Terbuka')].Status=='Menang').mean() | %
? Kalau 40 peluang Telepon diganti 40 peluang Pameran, tambahan yang menang kira-kira | angka:0 | 40*((PP[(PP.Sumber=='Pameran')&(PP.Status!='Terbuka')].Status=='Menang').mean()-(PP[(PP.Sumber=='Telepon')&(PP.Status!='Terbuka')].Status=='Menang').mean()) | kesepakatan
! 40 × selisih win rate-nya.
> Pameran {{0}}%, Telepon {{1}}%. Tambahannya sekitar {{2}} kesepakatan, atau sekitar Rp120 juta. Bandingkan dengan biaya ikut pameran sebelum memutuskan.

@@ Mengadu dua ramalan
Ramal **September, Oktober, dan November 2026** dengan dua cara dari sheet Bulanan: naif (bulan sebelumnya) dan rata-rata tiga bulan sebelumnya.
? MAPE naif | angka:1 | 100*((RAMAL['Naif']-RAMAL['Yang terjadi']).abs()/RAMAL['Yang terjadi']).iloc[3:].mean() | %
? MAPE rata-rata tiga bulan | angka:1 | 100*((RAMAL['Rata-rata 3 bulan']-RAMAL['Yang terjadi']).abs()/RAMAL['Yang terjadi']).iloc[3:].mean() | %
? Ramalan naif untuk Desember 2026 | angka:1 | bln('2026-11')/1e6 | juta rupiah
! Kesalahan tiap bulan = |ramalan − kenyataan| ÷ kenyataan. Lalu dirata-ratakan.
> Keduanya nyaris seri: {{0}}% dan {{1}}%. Kalau hasilnya setara, pilih yang lebih mudah dijelaskan. Ramalan naif untuk Desember Rp{{2}} juta.

@@ Lebaran 2027
Hari biasa diperkirakan Rp21 juta. Hari puncak 1,7 kali, minggu Lebaran 0,5 kali. **Februari 2027** berisi 14 hari biasa dan 14 hari puncak.
? Ramalan Februari 2027 | angka:1 | 14*21+14*21*1.7 | juta rupiah
? Selisih dengan ramalan yang mengabaikan Lebaran | angka:1 | 14*21*.7 | juta rupiah
? Yang harus dilakukan bagian gudang | pilih | Memesan barang untuk puncak mulai pertengahan Januari | Menunggu Maret, karena tahun lalu puncaknya di bulan Maret;Memesan seperti Februari tahun lalu;Mengurangi stok karena Februari bulan pendek
! 1,7 × Rp21 juta untuk tiap hari puncak.
> Februari Rp{{0}} juta, Rp{{1}} juta lebih tinggi daripada hari biasa. Tahun lalu puncaknya memang di bulan Maret. Tahun depan dimulai pertengahan Februari, jadi barangnya harus sudah ada sebelum itu.
