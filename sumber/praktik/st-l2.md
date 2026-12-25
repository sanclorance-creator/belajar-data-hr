Filenya [latihan-people-analytics.xlsx](latihan/latihan-people-analytics.xlsx), [eksperimen-pelatihan.csv](latihan/eksperimen-pelatihan.csv), dan [toko-online.db](latihan/toko-online.db). Alatnya bebas: Excel, Python, atau JASP. Soal nomor tiga sampai lima paling cepat dengan Python atau JASP.

@@ Absen dan engagement
Apakah karyawan yang jarang bersemangat juga lebih sering absen? Untuk karyawan **aktif**, hitung korelasi Hari_Absen_2026 dengan Skor_Engagement.
? Korelasi | angka:2 | AK[['Hari_Absen_2026','Skor_Engagement']].corr().iloc[0,1] |
? Keragaman absen yang dijelaskan (r kuadrat) | angka:1~0.3 | 100*AK[['Hari_Absen_2026','Skor_Engagement']].corr().iloc[0,1]**2 | %
! Saring yang aktif dan salin ke sheet baru supaya dua kolomnya berdampingan tanpa baris kosong, lalu CORREL. Korelasi bisa minus.
> CORREL menghasilkan {{0}}. Dikuadratkan, engagement hanya menjelaskan sekitar {{1}}% dari naik turunnya absen. Arahnya sesuai dugaan, tapi sisanya dijelaskan hal lain. Kalau dipakai untuk menebak absen satu orang, hasilnya akan sering meleset.

@@ Yang bertahan dan yang pergi
Bandingkan Skor_Engagement karyawan yang masih aktif dengan yang sudah keluar.
? Selisih rata-rata (aktif dikurangi keluar) | angka:2 | AK.Skor_Engagement.mean()-K[K.Status=='Keluar'].Skor_Engagement.mean() | poin
? Cohen's d | angka:2~0.02 | cohen(AK.Skor_Engagement,K[K.Status=='Keluar'].Skor_Engagement) |
! Cohen's d adalah selisih rata-rata dibagi simpangan baku gabungan. Pakai STDEV.S untuk tiap kelompok.
> Selisihnya {{0}} poin dengan d {{1}}. Simpangan baku gabungan dihitung dari `=SQRT(((n1-1)*s1^2+(n2-1)*s2^2)/(n1+n2-2))`. Nilai p hampir pasti kecil karena datanya ratusan, jadi yang perlu dibahas dengan atasan adalah besarnya beda, bukan sekadar signifikan atau tidak.

@@ Apakah pelatihannya berhasil
Dari **eksperimen-pelatihan.csv**, jangan bandingkan posttest begitu saja. Buat model `posttest ~ pretest + kelompok` (ANCOVA) dengan kelompok kontrol sebagai pembanding.
? Pengaruh pelatihan setelah pretest disamakan | angka:2 | AN.params.iloc[1] | poin
? Batas bawah selang kepercayaan 95% | angka:2 | AN.conf_int().iloc[1,0] | poin
? Beda posttest mentah | angka:2 | EX[EX.kelompok=='pelatihan'].posttest.mean()-EX[EX.kelompok=='kontrol'].posttest.mean() | poin
! smf.ols('posttest ~ pretest + C(kelompok, Treatment("kontrol"))', data=df).fit(), lalu lihat params dan conf_int(). Di JASP: ANCOVA dengan pretest sebagai kovariat.
> Setelah pretest disamakan, pengaruhnya {{0}} poin dengan batas bawah {{1}}. Beda mentahnya {{2}} poin. Model ini juga yang dipakai di penelitian dengan pretest, posttest, dan kelompok pembanding.

@@ Gaji, level, atau gender
Orang bertanya apakah ada kesenjangan gaji antara laki-laki dan perempuan. Untuk karyawan **aktif**, hitung beda rata-ratanya. Lalu masukkan level, departemen, dan masa kerja (tahun, per 1 Desember 2026) ke regresi.
? Selisih rata-rata mentah (L dikurangi P) | angka:0~5 | AK[AK.Gender=='L'].Gaji_Pokok.mean()-AK[AK.Gender=='P'].Gaji_Pokok.mean() | rupiah
? Nilai p gender setelah disamakan | angka:2~0.02 | RG.pvalues[[i for i in RG.pvalues.index if 'Gender' in i][0]] |
? R kuadrat model | angka:2~0.01 | RG.rsquared |
! smf.ols("Gaji_Pokok ~ C(Level) + C(Gender) + C(Departemen) + masa", data=aktif).fit(). Selisihnya bisa minus.
> Selisih mentahnya Rp{{0}}. Setelah level, departemen, dan masa kerja disamakan, nilai p untuk gender {{1}}, dan model menjelaskan {{2}} bagian dari naik turunnya gaji. Laporkan keduanya: selisih mentah bisa berarti salah satu kelompok lebih jarang naik level, dan itu masalah yang berbeda dari gaji yang tidak setara untuk pekerjaan yang sama.

@@ Status keluar dan departemen
Apakah departemen dan status keluar saling berkaitan? Lakukan uji chi-square pada tabel departemen × status untuk **semua** karyawan.
? Derajat bebas | angka:0 | pd.crosstab(K.Departemen,K.Status).shape[0]-1 |
? Chi-square | angka:2~0.05 | __import__('scipy.stats',fromlist=['c']).chi2_contingency(pd.crosstab(K.Departemen,K.Status))[0] |
? Cramér's V | angka:2 | (lambda t:math.sqrt(__import__('scipy.stats',fromlist=['c']).chi2_contingency(t)[0]/(t.values.sum()*(min(t.shape)-1))))(pd.crosstab(K.Departemen,K.Status)) |
! pd.crosstab lalu scipy.stats.chi2_contingency. Cramér's V adalah akar dari chi-square dibagi (jumlah data × (sisi terkecil tabel − 1)).
> Derajat bebasnya {{0}}, chi-square {{1}}, dan Cramér's V {{2}}. V memberi tahu seberapa kuat kaitannya, hal yang tidak dijawab oleh nilai p.

@@ Checkout baru di HP
Dari tabel **sesi** di toko-online.db, 1 sampai 28 Oktober 2026, **pengguna HP saja**. Bandingkan persen kunjungan yang membayar di varian A dan B.
? Selisih B dikurangi A | angka:2 | UJIAB('HP')['d'] | poin
? Batas bawah selang 95% | angka:2 | UJIAB('HP')['lo'] | poin
? Kesimpulannya | pilih | B lebih baik di HP, kira-kira antara 0,2 dan 1,5 poin | Belum bisa disimpulkan;B lebih baik di semua perangkat;A lebih baik di HP
! Galat baku selisih = √(pA(1−pA)/nA + pB(1−pB)/nB). Baris dengan varian kosong tidak ikut.
> Selisihnya {{0}} poin dengan batas bawah {{1}}, jadi tidak melewati nol. Hasil ini hanya berlaku untuk HP. Di laptop arahnya justru terbalik.

@@ Berapa sampel yang dibutuhkan
Tim produk ingin menguji halaman baru. Konversi sekarang **6%**, dan mereka baru peduli kalau naik minimal **1 poin**. Pakai rumus cepat 16 × p × (1 − p) ÷ d² dengan p = 6,5%, rata-rata keduanya.
? Kunjungan per kelompok | angka:0~200 | 16*.065*.935/.01**2 | kunjungan
? Lama uji kalau tiap hari ada 900 kunjungan untuk dua kelompok | angka:0~1 | math.ceil(2*16*.065*.935/.01**2/900) | hari
? Tim hanya punya waktu 7 hari. Saran terbaik | pilih | Uji perubahan yang lebih besar, atau tunggu sampai waktunya cukup | Jalankan 7 hari lalu berhenti saat angkanya bagus;Kurangi batas kesalahannya jadi 50%;Pasang saja tanpa diuji
! Hitung ini sebelum uji dimulai.
> Sekitar {{0}} kunjungan per kelompok, atau {{1}} hari. Menghentikan uji begitu hasilnya kelihatan bagus adalah cara tercepat menemukan kemenangan yang tidak pernah ada.

@@ Percobaan yang mencurigakan
Sebuah uji A/B membagi pengunjung 50:50. Hasilnya: A 52.300 orang dengan konversi 4,1%, B 50.900 orang dengan konversi 4,6%.
? (Selisih jumlah orang)² ÷ jumlah keduanya | angka:1 | 1400**2/103200 |
? Artinya | pilih | Pembagiannya bermasalah, hasilnya belum boleh dipakai | Pembagiannya wajar, B menang;Pembagiannya wajar, tapi orangnya kurang;B menang karena orangnya lebih sedikit
? Yang diperiksa berikutnya | pilih | Apakah halaman B gagal dimuat untuk sebagian orang | Apakah warna B lebih menarik;Apakah konversi 4,6% bisa dinaikkan lagi;Apakah laporannya sudah dikirim
! Bandingkan hasil hitungannya dengan 11.
> Hasilnya {{0}}, di atas 11. Orang yang hilang dari B mungkin justru yang internetnya lambat dan jarang membeli, sehingga konversi B terlihat lebih bagus daripada sebenarnya.
