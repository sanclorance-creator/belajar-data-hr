<!--
judul: Machine learning untuk analis
ringkas: Melatih model prediksi pertama, menilainya dengan jujur, dan mengenali model yang bocor atau tidak adil.
-->
# Machine learning untuk analis

**Tujuan modul:** melatih model yang memperkirakan siapa yang berisiko keluar, menilai apakah tebakannya lebih baik daripada menebak asal, dan tahu kapan model sebaiknya tidak dipakai.

Machine learning bagi analis bukan soal rumus yang rumit. Bagian sulitnya menyusun pertanyaan, menjaga data tidak bocor, dan membaca hasilnya tanpa membohongi diri sendiri.

## Menyusun pertanyaannya

Kalimat "prediksi karyawan yang resign" belum cukup. Tiga hal harus jelas dulu:

- **Kapan tebakannya dibuat?** Tanggal 1 Januari 2026.
- **Apa yang ditebak?** Keluar atau tidak selama 2026.
- **Informasi apa yang sudah ada saat itu?** Hanya yang diketahui sebelum 1 Januari.

```python run
import pandas as pd
import numpy as np

df = pd.read_excel("latihan-people-analytics.xlsx", sheet_name="Karyawan")
t0 = pd.Timestamp("2026-01-01")

ada = df[(df["Tanggal_Masuk"] < t0)
         & (df["Tanggal_Keluar"].isna() | (df["Tanggal_Keluar"] >= t0))].copy()
ada["keluar"] = ada["Tanggal_Keluar"].notna().astype(int)
ada["usia"] = (t0 - ada["Tanggal_Lahir"]).dt.days / 365.25
ada["masa_kerja"] = (t0 - ada["Tanggal_Masuk"]).dt.days / 365.25
ada["gaji"] = ada["Gaji_Pokok"] / 1e6

print(len(ada), "orang,", ada["keluar"].sum(), "keluar")
print(f"{ada['keluar'].mean():.1%} dari semuanya")
```

Hanya 13 persen yang keluar. Ingat angka ini, karena ia menjebak banyak pemula.

## Garis dasar

Sebelum memakai model apa pun, tanyakan: seberapa bagus tebakan paling malas? Kalau kamu menebak "tidak ada yang keluar", kamu benar 86,7 persen. Model yang akurasinya 87 persen kelihatan hebat padahal belum melakukan apa-apa.

Karena itu akurasi bukan ukuran yang tepat kalau kelompoknya timpang. Kita butuh ukuran yang menghargai kemampuan menemukan yang jarang.

## Membagi data latih dan data uji

{{gambar:py_latihuji}}

Model dinilai dengan data yang belum pernah ia lihat. Kalau tidak, ia bisa menghafal jawabannya dan mendapat nilai sempurna tanpa mengerti apa pun.

```python run
from sklearn.model_selection import train_test_split

angka = ["usia", "masa_kerja", "gaji", "Rating_Kinerja", "Skor_Engagement"]
kategori = ["Departemen", "Level"]
X, y = ada[angka + kategori], ada["keluar"]

X_latih, X_uji, y_latih, y_uji = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=7)

print("latih:", len(X_latih), "| keluar", y_latih.sum())
print("uji  :", len(X_uji), "| keluar", y_uji.sum())
```

`stratify=y` menjaga proporsi yang keluar tetap sama di kedua bagian. `random_state` membuat pembagiannya sama setiap kali dijalankan, supaya hasilmu bisa diulang orang lain.

## Melatih model pertama

Regresi logistik cocok jadi model pertama: cepat, tahan terhadap data kecil, dan alasannya bisa dibaca. Kolom kategori perlu diubah jadi angka, dan kolom angka disamakan skalanya. Semua langkah itu dirangkai dalam *pipeline*:

```python run
from sklearn.pipeline import make_pipeline
from sklearn.compose import make_column_transformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression

siapkan = make_column_transformer(
    (StandardScaler(), angka),
    (OneHotEncoder(handle_unknown="ignore"), kategori))

model = make_pipeline(
    siapkan, LogisticRegression(class_weight="balanced", max_iter=1000))
model.fit(X_latih, y_latih)
print("selesai dilatih")
```

`class_weight="balanced"` membuat model menganggap satu orang yang keluar sepenting beberapa orang yang bertahan. Tanpa itu, model cenderung menebak "bertahan" untuk semua orang.

Pipeline bukan sekadar kerapian. Ia memastikan rata-rata dan skala dihitung dari data latih saja, sehingga data uji tidak ikut membocorkan informasi.

## Membaca hasilnya

```python run
from sklearn.metrics import confusion_matrix

tebakan = model.predict(X_uji)
tabel = pd.DataFrame(confusion_matrix(y_uji, tebakan),
                     index=["sebenarnya bertahan", "sebenarnya keluar"],
                     columns=["ditebak bertahan", "ditebak keluar"])
tabel
```

{{gambar:py_matriks}}

Dari tabel ini lahir dua ukuran yang paling penting:

```python run
from sklearn.metrics import recall_score, precision_score, accuracy_score

print(f"recall    = {recall_score(y_uji, tebakan):.0%}")
print(f"precision = {precision_score(y_uji, tebakan):.0%}")
print(f"akurasi   = {accuracy_score(y_uji, tebakan):.0%}")
```

- **Recall**: dari semua yang benar-benar keluar, berapa persen yang tertangkap? Di sini 5 dari 7.
- **Precision**: dari semua yang ditandai berisiko, berapa persen yang benar keluar? Di sini 5 dari 15.

Akurasinya 76 persen, lebih rendah daripada tebakan malas. Tapi tebakan malas tidak menemukan satu orang pun. Model ini menemukan lima, dengan harga sepuluh alarm palsu.

Mana yang lebih penting tergantung biayanya. Kalau tindak lanjutnya hanya obrolan santai dengan atasan, alarm palsu itu murah, jadi utamakan recall. Kalau tindak lanjutnya bonus puluhan juta, utamakan precision.

## Jangan percaya satu pembagian

Data ujinya hanya berisi tujuh orang yang keluar. Dengan pembagian lain, hasilnya bisa jauh berbeda. *Cross-validation* mengulang prosesnya beberapa kali dengan bagian uji yang bergantian:

```python run
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier

lipat = StratifiedKFold(5, shuffle=True, random_state=42)
hutan = make_pipeline(siapkan, RandomForestClassifier(
    300, min_samples_leaf=4, class_weight="balanced", random_state=0))

calon = {"tebakan malas": DummyClassifier(), "logistik": model, "random forest": hutan}
for nama, m in calon.items():
    auc = cross_val_score(m, X, y, cv=lipat, scoring="roc_auc")
    print(f"{nama:14} rata-rata {auc.mean():.2f}   tiap lipatan {auc.round(2)}")
```

Ukurannya di sini AUC. Bayangkan satu orang yang keluar dan satu yang bertahan dipilih acak. AUC adalah peluang model memberi risiko lebih tinggi kepada yang keluar. Nilai 0,5 sama dengan melempar koin, 1 berarti sempurna.

Modelnya di kisaran 0,70, dan tiap lipatan berayun antara 0,59 dan 0,84. Kesimpulan jujurnya: model ini lebih baik daripada menebak, tapi masih jauh dari bisa diandalkan untuk memutuskan nasib seseorang. Random forest yang lebih canggih pun hanya sedikit lebih baik. Datanya yang terbatas, bukan algoritmanya.

## Memakai peringkat, bukan label

Di dunia nyata, HR hanya sanggup mengobrol dengan sejumlah orang. Jadi urutkan menurut risiko, ambil yang teratas:

```python run
from sklearn.model_selection import cross_val_predict

peluang = cross_val_predict(model, X, y, cv=lipat, method="predict_proba")
ada["risiko"] = peluang[:, 1]

for n in [20, 40]:
    atas = ada.nlargest(n, "risiko")
    print(f"{n} teratas berisi {atas['keluar'].sum()} dari {y.sum()} orang yang keluar "
          f"({atas['keluar'].mean():.0%} tepat)")
print(f"kalau dipilih acak: {y.mean():.0%} tepat")
```

Kalimat ini yang dibawa ke rapat: "Dengan 40 percakapan, kita menemukan dua kali lebih banyak orang yang berisiko daripada memilih acak."

`cross_val_predict` memberi setiap orang nilai risiko dari model yang tidak pernah melihat orang itu, jadi peringkatnya tidak curang.

## Kebocoran data

Kesalahan yang paling sering menipu, termasuk peneliti berpengalaman: model memakai informasi yang baru ada setelah kejadiannya. Lihat contoh yang terang-terangan:

```python run
bocor = X.copy()
bocor["ada_alasan"] = ada["Alasan_Keluar"].notna().astype(int)

siap_bocor = make_column_transformer(
    (StandardScaler(), angka + ["ada_alasan"]), (OneHotEncoder(), kategori))
m_bocor = make_pipeline(siap_bocor, LogisticRegression(max_iter=1000))
auc = cross_val_score(m_bocor, bocor, y, cv=lipat, scoring="roc_auc")
print("AUC =", auc.mean().round(2))
```

Sempurna, dan sama sekali tidak berguna. Alasan keluar baru diisi setelah orangnya keluar. Kebocoran yang halus lebih berbahaya. `Hari_Absen_2026` misalnya: angkanya baru terkumpul sepanjang 2026, padahal tebakannya dibuat 1 Januari.

**Kalau hasilnya terlalu bagus, curigai dulu, rayakan belakangan.** Untuk setiap kolom, tanyakan: apakah angka ini sudah ada di hari tebakan dibuat?

## Melihat apa yang dipakai model

```python run
from sklearn.inspection import permutation_importance

model.fit(X, y)
pi = permutation_importance(
    model, X, y, scoring="roc_auc", n_repeats=30, random_state=0)
pd.Series(pi.importances_mean, X.columns).sort_values(ascending=False).round(3)
```

Caranya sederhana: acak isi satu kolom, lalu lihat seberapa turun nilainya. Kolom yang diacak tapi nilainya tidak turun berarti tidak dipakai. Departemen dan engagement yang paling berpengaruh, cocok dengan temuan di petak Excel dan SQL. Model yang alasannya masuk akal lebih mudah dipercaya, dan lebih mudah ditemukan salahnya.

## Memeriksa keadilan

Model belajar dari keputusan masa lalu, termasuk yang tidak adil. Sebelum dipakai, bandingkan perlakuannya antar kelompok:

```python run
ada["ditandai"] = ada["risiko"] >= ada["risiko"].nlargest(40).min()
adil = ada.groupby("Gender").agg(orang=("ID", "count"),
                                 ditandai=("ditandai", "mean"),
                                 benar_keluar=("keluar", "mean"))
adil.round(2)
```

Di sini perempuan lebih sering ditandai, 30 persen dibanding 19, dan tingkat keluarnya memang lebih tinggi, 17 persen dibanding 10. Perbandingannya serupa, jadi belum ada tanda berat sebelah, walaupun jumlah orangnya terlalu kecil untuk merasa tenang. Kalau satu kelompok jauh lebih sering ditandai padahal tingkat keluarnya sama, berhenti dan cari sebabnya. Menghapus kolom gender saja tidak cukup, karena kolom lain seperti departemen bisa jadi perantaranya.

Tiga batas yang sebaiknya tidak dilanggar:

1. Skor risiko dipakai untuk **membantu** orang, misalnya memperbaiki beban kerja. Bukan untuk menunda promosi atau memutus kontrak.
2. Keputusan tentang seseorang tetap dibuat manusia yang bisa menjelaskan alasannya.
3. Karyawan tahu data apa yang dipakai dan untuk apa. UU Pelindungan Data Pribadi mewajibkan dasar yang sah untuk mengolah data mereka.

## Menebak angka, bukan kategori

Kalau yang ditebak berupa angka, misalnya gaji atau penjualan, polanya sama. Yang berganti hanya model dan ukurannya:

```python run
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

fitur, target = ada[["masa_kerja", "usia", "Level", "Departemen"]], ada["gaji"]
siap = make_column_transformer((StandardScaler(), ["masa_kerja", "usia"]),
                               (OneHotEncoder(), ["Level", "Departemen"]))
a, b, c, d = train_test_split(fitur, target, test_size=0.3, random_state=7)

reg = make_pipeline(siap, LinearRegression()).fit(a, c)
print(f"model meleset rata-rata {mean_absolute_error(d, reg.predict(b)):.1f} juta")
malas = np.full(len(d), c.mean())
print(f"menebak rata-rata terus: {mean_absolute_error(d, malas):.1f} juta")
```

MAE (*mean absolute error*) enak dijelaskan karena satuannya sama dengan yang ditebak.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Akurasi 95 persen, tidak menemukan siapa pun | kelompoknya timpang | lihat recall dan precision |
| Bagus saat dilatih, buruk di dunia nyata | menghafal data latih | cross-validation, model lebih sederhana |
| Nilainya nyaris sempurna | kebocoran data | periksa kapan tiap kolom diketahui |
| Hasil berubah tiap dijalankan | tidak ada `random_state` | tetapkan angkanya |
| Model bagus tapi tidak dipakai | tidak ada tindakan yang menyertainya | mulai dari keputusan yang akan diambil |

## Latihan PY-10

:::soal 10.1 python
Tanpa kolom `Skor_Engagement`, seberapa turun AUC model logistik? Hitung dengan `lipat` yang sama.
---
angka2 = [k for k in angka if k != "Skor_Engagement"]
siap2 = make_column_transformer((StandardScaler(), angka2), (OneHotEncoder(handle_unknown="ignore"), kategori))
m2 = make_pipeline(siap2, LogisticRegression(class_weight="balanced", max_iter=1000))
lama_ = cross_val_score(model, X, y, cv=lipat, scoring="roc_auc").mean()
baru_ = cross_val_score(m2, X[angka2 + kategori], y, cv=lipat, scoring="roc_auc").mean()
print(f"dengan engagement {lama_:.2f}, tanpa {baru_:.2f}")
# Nyaris sama: sebagian besar informasinya sudah terwakili oleh departemen.
# Satu kolom yang penting di grafik belum tentu menambah ketepatan.
:::

:::soal 10.2 python
Kalau batas risikonya diubah dari 0,5 jadi 0,3, apa yang terjadi pada recall dan precision? Pakai kolom `risiko` yang sudah ada.
---
for batas in [0.5, 0.3]:
    t = ada["risiko"] >= batas
    print(f"batas {batas}: recall {recall_score(y, t):.0%}, precision {precision_score(y, t):.0%}, ditandai {t.sum()}")
:::

:::soal 10.3 teks
Vendor menawarkan aplikasi seleksi yang "memprediksi kinerja kandidat dengan akurasi 94 persen". Tulis empat pertanyaan yang akan kamu ajukan sebelum membelinya.
---
Contoh jawaban: (1) Berapa persen kandidat yang memang berkinerja baik di data ujinya? Kalau 94 persen, tebakan malas pun dapat nilai itu. (2) Diuji pada orang yang belum pernah dilihat model, di perusahaan seperti kami? (3) Kolom apa saja yang dipakai, dan apakah semuanya sudah ada saat orang melamar? (4) Bagaimana hasilnya untuk laki-laki dan perempuan, serta kelompok usia yang berbeda, dan siapa yang bertanggung jawab kalau keputusannya digugat?
:::
===KUIS===
?? Hanya 5 persen transaksi yang curang. Model menebak "tidak curang" untuk semuanya. Akurasinya?
= 95 persen, tapi modelnya tidak berguna
- 5 persen, karena semua yang curang terlewat
- 50 persen, seperti melempar koin
- 100 persen, karena tidak ada alarm palsu
> Itu sebabnya akurasi menyesatkan untuk kelompok yang timpang. Recall-nya nol.
?? Recall menjawab pertanyaan apa?
= Dari yang benar-benar positif, berapa yang tertangkap
- Dari yang ditandai, berapa yang benar
- Berapa persen dari semua tebakan yang ternyata benar
- Seberapa cepat model membuat tebakan
> Pertanyaan pilihan kedua adalah precision.
?? Kenapa model harus dinilai dengan data yang belum pernah ia lihat?
= Supaya ketahuan apakah ia belajar pola atau sekadar menghafal
- Supaya pelatihannya lebih cepat
- Supaya jumlah datanya lebih banyak
- Supaya hasilnya selalu lebih tinggi daripada di data latihnya
> Nilai di data latih hampir selalu terlalu optimis.
?? Kolom mana yang bocor kalau tebakan dibuat pada 1 Januari 2026?
= Jumlah hari absen sepanjang 2026
- Usia pada 1 Januari 2026
- Departemen pada akhir 2025
- Rating kinerja tahun 2025
> Angkanya belum ada di hari tebakan dibuat.
?? AUC sebesar 0,5 berarti apa?
= Model tidak lebih baik daripada melempar koin
- Model benar di separuh kelompok
- Separuh datanya hilang
- Model sudah cukup baik untuk dipakai sehari-hari
> 0,5 adalah garis dasar, 1 berarti sempurna.
?? Tindak lanjutnya murah, hanya obrolan singkat dengan atasan. Ukuran mana yang diutamakan?
= Recall, supaya sedikit yang terlewat
- Precision, supaya tidak ada alarm palsu
- Akurasi, karena paling mudah dijelaskan
- Jumlah kolom yang dipakai model
> Kalau alarm palsu murah, lebih baik menangkap sebanyak mungkin.
?? Nilai cross-validation di lima lipatan: 0,84, 0,60, 0,59, 0,74, 0,74. Cara melaporkannya?
= Rata-rata sekitar 0,70 dengan ayunan yang lebar
- 0,84, karena itu yang terbaik
- 0,59, karena yang terburuk pasti yang benar
- Tidak dilaporkan karena tidak konsisten
> Ayunannya sendiri adalah informasi: datanya sedikit, jadi kepastiannya rendah.
?? Apa gunanya pipeline selain kerapian?
= Mencegah informasi dari data uji ikut terpakai
- Membuat model bisa dijalankan tanpa Python sama sekali
- Menghapus kolom yang tidak penting
- Menambah jumlah data latih
> Rata-rata dan skala dihitung dari data latih saja, lalu diterapkan ke data uji.
?? Model menandai perempuan dua kali lebih sering, padahal tingkat keluarnya sama. Langkah pertama?
= Berhenti memakainya dan mencari kolom penyebabnya
- Menghapus kolom gender, lalu langsung memakainya lagi
- Menurunkan skor semua perempuan
- Mengabaikannya karena akurasinya tinggi
> Kolom lain bisa jadi perantara, jadi menghapus gender saja belum tentu menyelesaikan masalah.
?? Pertanyaan pertama sebelum membuat model prediksi adalah apa?
= Keputusan apa yang akan berubah karena tebakannya
- Algoritma mana yang paling baru
- Berapa lapisan jaringan yang dibutuhkan
- Bahasa pemrograman apa yang dipakai
> Model tanpa tindakan yang menyertainya hanya jadi angka di laci.
