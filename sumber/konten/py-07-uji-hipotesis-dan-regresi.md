<!--
judul: Uji hipotesis dan regresi
ringkas: Memilih uji yang tepat, melaporkan selang kepercayaan dan effect size, lalu membaca hasil regresi tanpa salah tafsir.
-->
# Uji hipotesis dan regresi

**Tujuan modul:** menjawab "apakah bedanya nyata, seberapa besar, dan apakah masih ada setelah faktor lain diperhitungkan". Kamu sudah mengenal uji-t dan korelasi. Di sini kita lengkapi dengan uji lain yang sering dipakai, desain eksperimen, dan regresi.

> **Belum bisa Python?** Kerjakan dulu [Python Beginner](python.html), atau baca saja penjelasannya: semua kode di sini sudah ada hasilnya. Kuis modul ini menanyakan cara membaca hasil, dan ujian praktiknya bisa dikerjakan di Excel atau JASP. Yang ingin menjalankan kodenya bisa membuka [notebook Statistik](latihan/python-statistik.ipynb) di Google Colab.

```python run
import pandas as pd
import numpy as np
from scipy import stats
import statsmodels.formula.api as smf

FILE = "latihan-people-analytics.xlsx"
df = pd.read_excel(FILE, sheet_name="Karyawan")
aktif = df[df["Status"] == "Aktif"].copy()
```

## Memilih uji

Mulai dari pertanyaan dan jenis datanya, bukan dari nama uji yang kamu ingat.

| Pertanyaan | Data | Uji | Fungsinya |
|---|---|---|---|
| Rata-rata dua kelompok beda? | angka, dua kelompok | Welch t | `stats.ttest_ind(a, b, equal_var=False)` |
| Sebelum dan sesudah beda? | angka, orang yang sama | t berpasangan | `stats.ttest_rel(a, b)` |
| Datanya miring atau berupa peringkat? | dua kelompok | Mann-Whitney | `stats.mannwhitneyu(a, b)` |
| Rata-rata tiga kelompok atau lebih beda? | angka, banyak kelompok | ANOVA | `stats.f_oneway(a, b, c)` |
| Dua kategori saling berhubungan? | jumlah orang | chi-square | `stats.chi2_contingency(tabel)` |
| Dua angka naik turun bersama? | dua kolom angka | korelasi | `stats.pearsonr(x, y)` |
| Angka dipengaruhi beberapa hal sekaligus? | banyak kolom | regresi | `smf.ols("y ~ x1 + x2", data)` |

## Tiga angka yang harus selalu dilaporkan

P-value menjawab satu pertanyaan sempit: kalau sebenarnya tidak ada beda, seberapa jarang data seperti ini muncul? Ia tidak menjawab seberapa besar bedanya, dan tidak menjawab apakah bedanya penting. Karena itu laporkan tiga hal:

1. **Besarnya beda** dalam satuan aslinya, misalnya "0,55 poin pada skala 5".
2. **Selang kepercayaan 95 persen**, rentang nilai yang masih masuk akal menurut datamu.
3. **P-value**, sebagai pelengkap.

```python run
sales = aktif.loc[aktif["Departemen"] == "Sales", "Skor_Engagement"]
keu = aktif.loc[aktif["Departemen"] == "Keuangan", "Skor_Engagement"]

uji = stats.ttest_ind(keu, sales, equal_var=False)
ci = uji.confidence_interval()

print(f"selisih = {keu.mean() - sales.mean():.2f}")
print(f"CI 95%  = {ci.low:.2f} sampai {ci.high:.2f}")
print(f"t({uji.df:.1f}) = {uji.statistic:.2f}, p = {uji.pvalue:.4f}")
```

Dibaca: engagement Keuangan lebih tinggi 0,55 poin daripada Sales, dan beda sebenarnya kemungkinan antara 0,21 dan 0,89 poin. Selang itu tidak melewati nol, jadi arah bedanya cukup meyakinkan. Lebarnya mengingatkan bahwa besarnya belum pasti, karena orangnya hanya 21 dan 28.

## Dua kategori: chi-square

Dari 165 orang yang masih bekerja di awal 2026, siapa yang akhirnya keluar tahun itu? Kita bandingkan yang engagement-nya di bawah 3,5 dengan yang di atasnya.

```python run
awal = pd.Timestamp("2026-01-01")
ada = df[(df["Tanggal_Masuk"] < awal)
         & (df["Tanggal_Keluar"].isna() | (df["Tanggal_Keluar"] >= awal))].copy()
ada["kelompok"] = np.where(ada["Skor_Engagement"] < 3.5, "rendah", "cukup")
ada["nasib"] = np.where(ada["Tanggal_Keluar"].notna(), "keluar", "bertahan")

tabel = pd.crosstab(ada["kelompok"], ada["nasib"])
tabel["persen_keluar"] = (tabel["keluar"] / tabel.sum(axis=1) * 100).round(1)
tabel
```

```python run
isi = tabel[["bertahan", "keluar"]]
chi = stats.chi2_contingency(isi, correction=False)
rasio = tabel.loc["rendah", "persen_keluar"] / tabel.loc["cukup", "persen_keluar"]

print(f"chi2({chi.dof}) = {chi.statistic:.2f}, p = {chi.pvalue:.3f}")
print(f"risiko keluar {rasio:.1f} kali lipat")
print("harapan terkecil:", chi.expected_freq.min().round(1))
```

22,2 persen dibanding 6,5 persen: risikonya 3,4 kali lipat. Kalimat seperti ini jauh lebih mudah dipahami atasan daripada nilai chi-square.

Chi-square butuh jumlah yang cukup di tiap sel. Patokannya frekuensi harapan minimal 5. Kalau kurang, pakai `stats.fisher_exact`.

## Tiga kelompok atau lebih: ANOVA

Membandingkan enam departemen dengan uji-t satu per satu berarti lima belas uji. Dengan batas 5 persen, peluang menemukan paling tidak satu "beda" palsu lebih dari separuh. ANOVA menguji semuanya sekaligus:

```python run
kelompok = [g["Skor_Engagement"] for _, g in aktif.groupby("Departemen")]
f = stats.f_oneway(*kelompok)
db1, db2 = len(kelompok) - 1, len(aktif) - len(kelompok)
print(f"F({db1}, {db2}) = {f.statistic:.2f}, p = {f.pvalue:.4f}")
```

Ada paling tidak satu departemen yang berbeda. Untuk tahu yang mana, pakai uji lanjutan Tukey yang sudah memperhitungkan banyaknya perbandingan:

```python run
hsd = stats.tukey_hsd(*kelompok)
nama = sorted(aktif["Departemen"].unique())
batas = hsd.confidence_interval()

for i in range(len(nama)):
    for j in range(i + 1, len(nama)):
        if hsd.pvalue[i, j] < 0.05:
            print(f"{nama[i]} - {nama[j]}: {hsd.statistic[i, j]:.2f} "
                  f"[{batas.low[i, j]:.2f}, {batas.high[i, j]:.2f}], p = {hsd.pvalue[i, j]:.3f}")
```

Dari lima belas pasangan, hanya tiga yang bedanya meyakinkan. Sales dan Operasional sama-sama rendah, dan Keuangan yang paling tinggi.

## Pretest dan posttest dengan kelompok kontrol

Ini desain yang sering dipakai untuk menilai apakah sebuah pelatihan berhasil. Tugas akhir juga banyak yang memakainya. File `eksperimen-pelatihan.csv` berisi 64 peserta fiktif: 32 ikut pelatihan, 32 tidak. Semuanya diukur dua kali.

```python run
eks = pd.read_csv("eksperimen-pelatihan.csv")
eks.groupby("kelompok")[["pretest", "posttest"]].agg(["mean", "std"]).round(1)
```

Kelompok pelatihan memulai dari titik yang lebih rendah, 56,8 dibanding 63,4. Itu wajar kalau pesertanya tidak diacak, dan justru di situlah jebakannya. Lihat apa yang terjadi kalau kita hanya membandingkan posttest:

```python run
p = eks[eks["kelompok"] == "pelatihan"]
k = eks[eks["kelompok"] == "kontrol"]
u = stats.ttest_ind(p["posttest"], k["posttest"], equal_var=False)
selisih = p["posttest"].mean() - k["posttest"].mean()
print(f"posttest saja: selisih {selisih:.1f}, p = {u.pvalue:.2f}")
```

Seolah-olah pelatihannya tidak berguna. Padahal kelompok pelatihan mengejar ketertinggalan lalu melewati. ANCOVA memperhitungkan nilai awal tiap orang:

```python run
model = smf.ols("posttest ~ pretest + kelompok", data=eks).fit()
b = model.params["kelompok[T.pelatihan]"]
lo, hi = model.conf_int().loc["kelompok[T.pelatihan]"]
print(f"efek pelatihan = {b:.1f} poin, CI 95% {lo:.1f} sampai {hi:.1f}")
print(f"p = {model.pvalues['kelompok[T.pelatihan]']:.7f}")
```

Pada nilai awal yang sama, peserta pelatihan rata-rata 8 poin lebih tinggi. Kesimpulannya berbalik total hanya karena analisisnya benar.

Dua catatan yang membuat laporanmu jujur. Pertama, kalau pembagian kelompoknya tidak diacak, bisa saja ada perbedaan lain yang tidak terukur, misalnya motivasi. Tulis itu sebagai keterbatasan. Kedua, tentukan analisisnya sebelum melihat data. Mencoba lima cara lalu melaporkan yang signifikan adalah jalan menuju temuan palsu.

## Regresi: beberapa penyebab sekaligus

Apakah karyawan perempuan digaji berbeda? Perbandingan mentahnya:

```python run
aktif["gaji"] = aktif["Gaji_Pokok"] / 1e6
aktif["masa"] = (pd.Timestamp("2026-12-01") - aktif["Tanggal_Masuk"]).dt.days / 365.25
aktif.groupby("Gender")["gaji"].agg(["count", "mean", "median"]).round(2)
```

Rata-ratanya hampir sama. Tapi itu belum menjawab, karena level dan departemen mereka bisa berbeda. Regresi membandingkan orang yang level, departemen, dan masa kerjanya setara:

```python run
rumus = ("gaji ~ C(Level, Treatment('Staff')) + masa "
         "+ C(Departemen, Treatment('Operasional')) + Gender")
m = smf.ols(rumus, data=aktif).fit()

ringkas = pd.DataFrame({"koef": m.params, "bawah": m.conf_int()[0],
                        "atas": m.conf_int()[1], "p": m.pvalues}).round(2)
ringkas.index = (ringkas.index.str.replace(r"C\((\w+), Treatment\('\w+'\)\)", r"\1", regex=True)
                 .str.replace("[T.", " = ", regex=False).str.replace("]", "", regex=False))
print(f"R2 = {m.rsquared:.2f}, n = {int(m.nobs)}")
ringkas
```

Cara membaca kolom `koef`, dalam juta rupiah:

- **Intercept** 5,67: perkiraan gaji untuk titik acuan, yaitu Staff laki-laki di Operasional yang baru masuk.
- **Level = Manager** 21,59: Manager digaji sekitar 21,6 juta lebih tinggi daripada Staff **yang departemen, masa kerja, dan gendernya sama**.
- **masa** 0,25: setiap tambahan satu tahun kerja, gaji naik sekitar 250 ribu, dengan hal lain tetap.
- **Gender = P** 0,46: perempuan sekitar 460 ribu lebih tinggi, tapi selangnya dari -0,23 sampai 1,16 dan melewati nol. Data ini tidak menunjukkan beda gaji menurut gender.

`R2` sebesar 0,87 artinya 87 persen naik turunnya gaji bisa dijelaskan oleh keempat hal itu.

## Memeriksa apakah regresinya layak dipercaya

Selisih antara gaji asli dan tebakan model disebut *residual*. Kalau modelnya cocok, titiknya tersebar acak di sekitar nol.

```python run
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(7, 3.6))
ax.scatter(m.fittedvalues, m.resid, alpha=0.5, color="#E0701B")
ax.axhline(0, color="#333", lw=1)
ax.set_title("Tebakan makin meleset untuk gaji yang tinggi", loc="left", weight="bold")
ax.set_xlabel("Gaji menurut model (juta)")
ax.set_ylabel("Selisih dengan gaji asli")
ax.spines[["top", "right"]].set_visible(False)
plt.show()
```

Sebarannya melebar ke kanan seperti corong. Untuk gaji, itu biasa. Dua obatnya: pakai logaritma gaji sebagai `y`, atau minta statsmodels menghitung galat baku yang tahan terhadap corong dengan `.fit(cov_type="HC3")`.

Empat hal lain yang perlu diperiksa:

- **Dua penyebab yang nyaris sama**, misalnya usia dan masa kerja, membuat koefisien keduanya goyah. Pilih salah satu.
- **Jumlah data.** Sediakan sekitar 10 sampai 20 baris untuk tiap variabel penyebab.
- **Titik yang sangat jauh** bisa menarik seluruh garis. Hitung ulang tanpa titik itu, lalu lihat apakah kesimpulannya berubah.
- **Arah sebab-akibat.** Regresi pada data yang sekadar dikumpulkan tetap menunjukkan hubungan, bukan bukti penyebab.

## Berapa orang yang dibutuhkan

Pertanyaan ini dijawab sebelum mengumpulkan data. Untuk menemukan beda sedang (d = 0,5) dengan peluang berhasil 80 persen:

```python run
from statsmodels.stats.power import TTestIndPower

for d in [0.2, 0.5, 0.8]:
    n = TTestIndPower().solve_power(effect_size=d, power=0.8, alpha=0.05)
    print(f"d = {d}: {np.ceil(n):.0f} orang per kelompok")
```

Beda kecil butuh ratusan orang. Penelitian dengan 15 orang per kelompok hampir pasti melewatkan efek yang sebenarnya ada.

## Kesalahan yang paling sering

| Yang tertulis | Kenapa keliru | Tulis begini |
|---|---|---|
| "p = 0,03 berarti peluang hipotesisnya benar 97 persen" | p-value bukan peluang hipotesis | "data seperti ini jarang muncul kalau tidak ada beda" |
| "Tidak signifikan, jadi tidak ada beda" | bisa jadi datanya terlalu sedikit | laporkan selangnya, lihat apakah masih lebar |
| "Signifikan, jadi penting" | dengan ribuan data, beda kecil pun signifikan | sebutkan besarnya dalam satuan asli |
| "Engagement menyebabkan orang bertahan" | datanya pengamatan, bukan eksperimen | "berkaitan dengan" |

## Latihan PY-07

:::soal 7.1 python
Apakah hari absen 2026 berbeda antara karyawan di Jakarta dan di luar Jakarta? Laporkan selisih, selang 95 persen, dan p-value dari karyawan aktif.
---
j = aktif.loc[aktif["Kota"] == "Jakarta", "Hari_Absen_2026"]
l = aktif.loc[aktif["Kota"] != "Jakarta", "Hari_Absen_2026"]
u = stats.ttest_ind(j, l, equal_var=False)
c = u.confidence_interval()
print(f"Jakarta {j.mean():.2f} (n={len(j)}), luar {l.mean():.2f} (n={len(l)})")
print(f"selisih {j.mean() - l.mean():.2f}, CI {c.low:.2f} sampai {c.high:.2f}, p = {u.pvalue:.2f}")
:::

:::soal 7.2 python
Apakah peluang diterima berkaitan dengan sumber pelamar? Bandingkan Referral dengan semua sumber lain memakai tabel silang dan `fisher_exact`. Sebutkan persentase keduanya.
---
rek = pd.read_excel(FILE, sheet_name="Rekrutmen")
ref = np.where(rek["Sumber"] == "Referral", "Referral", "Lainnya")
hasil = np.where(rek["Status_Akhir"] == "Diterima", "ya", "tidak")
t = pd.crosstab(ref, hasil)
print((t["ya"] / t.sum(axis=1) * 100).round(1))
print("p =", round(stats.fisher_exact(t).pvalue, 4))
:::

:::soal 7.3 python
Buat regresi `Skor_Engagement ~ Jam_Pelatihan_2026 + masa` untuk karyawan aktif. Berapa poin engagement yang berkaitan dengan tambahan 10 jam pelatihan, pada masa kerja yang sama?
---
r = smf.ols("Skor_Engagement ~ Jam_Pelatihan_2026 + masa", data=aktif).fit()
b10 = r.params["Jam_Pelatihan_2026"] * 10
ci10 = r.conf_int().loc["Jam_Pelatihan_2026"] * 10
print(f"{b10:.2f} poin per 10 jam, CI {ci10[0]:.2f} sampai {ci10[1]:.2f}, R2 = {r.rsquared:.2f}")
:::

:::soal 7.4 teks
Dari data pelatihan: posttest saja p = 0,24, ANCOVA p < 0,001. Atasanmu bertanya, "Jadi yang benar yang mana?" Jawab dalam tiga kalimat tanpa istilah statistik.
---
Contoh jawaban: Peserta pelatihan memulai dari nilai yang lebih rendah, jadi membandingkan nilai akhirnya saja tidak adil. Kalau dibandingkan orang dengan nilai awal yang sama, peserta pelatihan sekitar 8 poin lebih tinggi. Karena pesertanya tidak dipilih secara acak, saya sarankan mengulanginya di angkatan berikutnya dengan pembagian acak supaya kita lebih yakin.
:::
===KUIS===
?? Kamu membandingkan pilihan jurusan (kategori) dengan status lulus atau tidak (kategori). Uji yang cocok?
= Chi-square
- Uji-t Welch
- ANOVA
- Korelasi Pearson
> Dua kolom kategori dibandingkan lewat jumlah orang di tiap sel, bukan rata-rata.
?? Selang kepercayaan 95 persen untuk selisih adalah -0,2 sampai 1,1. Artinya?
= Data ini belum cukup untuk memastikan arah bedanya
- Bedanya pasti sebesar 0,45
- Tidak ada beda sama sekali
- 95 persen orang punya selisih yang berada di rentang itu
> Selangnya melewati nol, jadi beda negatif, nol, dan positif semuanya masih masuk akal.
?? Kenapa tidak menguji enam departemen dengan lima belas uji-t?
= Peluang menemukan beda palsu jadi besar
- Uji-t tidak bisa dipakai pada skor
- Hasilnya akan sama persis dengan ANOVA
- scipy membatasi jumlah uji per hari
> Setiap uji punya peluang salah 5 persen. Lima belas kali diulang, peluang salah minimal sekali lebih dari separuh.
?? Kelompok pelatihan memulai dari pretest yang lebih rendah. Analisis yang paling adil?
= ANCOVA dengan pretest sebagai pengontrol
- Uji-t pada posttest saja
- Uji-t pada pretest saja
- Membuang peserta dengan pretest rendah
> ANCOVA membandingkan orang dengan nilai awal yang sama.
?? Di regresi gaji, koefisien masa kerja 0,25 (juta). Cara membacanya?
= Tambah satu tahun kerja, gaji rata-rata naik sekitar 250 ribu
- Masa kerja menjelaskan 25 persen gaji
- Setiap karyawan pasti naik gaji 250 ribu di setiap awal tahun
- Karyawan baru digaji 250 ribu
> Kuncinya "dengan hal lain tetap". Koefisien membandingkan orang yang level dan departemennya sama.
?? `R2 = 0,87` berarti apa?
= Model menjelaskan 87 persen naik turunnya gaji di data ini
- Model benar untuk 87 persen karyawan
- Peluang modelnya benar 87 persen
- Korelasi tiap variabel dengan gaji sama besar, yaitu 0,87
> R2 bicara tentang variasi yang terjelaskan, bukan persentase orang atau peluang benar.
?? p = 0,40 dengan 12 orang per kelompok. Kesimpulan yang paling tepat?
= Belum bisa disimpulkan, datanya terlalu sedikit
- Terbukti tidak ada beda
- Ada beda, tapi kecil
- Uji yang dipakai salah
> Dua belas orang hanya cukup untuk menemukan efek yang sangat besar.
?? Dengan 50.000 data, selisih 0,01 poin menghasilkan p < 0,001. Apa yang perlu kamu tanyakan?
= Apakah selisih sekecil itu penting dalam kenyataan
- Apakah uji-nya perlu diganti ANOVA
- Apakah datanya perlu ditambah lagi
- Apakah p-value-nya perlu dikali seratus supaya jelas
> Data besar membuat beda sekecil apa pun signifikan. Besarnya beda yang menentukan penting tidaknya.
?? Titik residual melebar seperti corong. Itu tanda apa?
= Ketepatan model tidak sama di semua rentang nilai
- Modelnya sempurna untuk karyawan yang nilainya tinggi
- Ada data yang hilang
- Variabelnya harus dihapus semua
> Pertimbangkan logaritma pada `y`, atau galat baku yang tahan terhadap corong.
?? Kapan ukuran sampel sebaiknya dihitung?
= Sebelum data dikumpulkan
- Setelah hasilnya tidak signifikan
- Saat menulis kesimpulan
- Hanya kalau diminta pembimbing
> Menghitungnya di awal memberi tahu apakah penelitianmu punya peluang menemukan efek yang dicari.
