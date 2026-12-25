<!--
judul: PY-04 Grafik, statistik, dan laporan
ringkas: Membuat grafik dengan matplotlib, uji korelasi dan uji-t dengan scipy, lalu laporan Excel otomatis.
-->
# Grafik, statistik, dan laporan otomatis

**Tujuan modul:** membuat empat grafik yang paling sering dipakai analis, menjalankan korelasi dan uji-t, lalu merangkai semuanya jadi laporan yang bisa dibuat ulang dengan sekali jalan.

```python run
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

FILE = "latihan-people-analytics.xlsx"
df = pd.read_excel(FILE, sheet_name="Karyawan")
aktif = df[df["Status"] == "Aktif"].copy()
keluar = df[df["Status"] == "Keluar"].copy()
```

## 1. Pilih grafik dari pertanyaannya

{{gambar:py_pilihgrafik}}

## 2. Grafik batang

```python run
awal_tahun = pd.Timestamp("2026-01-01")
ada_di_awal = (df["Tanggal_Masuk"] < awal_tahun) & (
    df["Tanggal_Keluar"].isna() | (df["Tanggal_Keluar"] >= awal_tahun))
hc_awal = df[ada_di_awal].groupby("Departemen").size()
hc_akhir = aktif.groupby("Departemen").size()
pergi = (df[df["Tanggal_Keluar"] >= awal_tahun]
         .groupby("Departemen").size())
turnover = (pergi / ((hc_awal + hc_akhir) / 2) * 100).sort_values()

warna = ["#D23B62" if d == "Sales" else "#C9CBD6"
         for d in turnover.index]

fig, ax = plt.subplots(figsize=(7, 3.6))
ax.barh(turnover.index, turnover, color=warna)
ax.bar_label(ax.containers[0], fmt="%.1f%%", padding=4)
ax.set_title("Turnover Sales jauh di atas departemen lain",
             loc="left", weight="bold")
ax.spines[["top", "right", "bottom"]].set_visible(False)
ax.set_xticks([])
plt.show()
```

Di halaman ini semua grafik digelapkan supaya nyaman di mata. Di Colab latarnya putih, karena itu bawaannya. Kalau mau sama-sama gelap, jalankan `plt.style.use("dark_background")` sekali sebelum grafik pertama.

Bagian-bagiannya:

- `plt.subplots()` menyiapkan kertas (`fig`) dan bidang gambar (`ax`). Hampir semua perintah berikutnya ditujukan ke `ax`.
- `barh` membuat batang mendatar, yang lebih enak kalau nama kategorinya panjang.
- **Judulnya berisi kesimpulan**, bukan sekadar "Turnover per Departemen".
- Hanya Sales yang diberi warna. Kalau semua batang berwarna, tidak ada yang menonjol.

## 3. Histogram

```python run
fig, ax = plt.subplots(figsize=(7, 3.4))
gaji = aktif["Gaji_Pokok"] / 1e6      # dalam juta
ax.hist(gaji, bins=20, color="#2F4FD0", edgecolor="white")
ax.axvline(gaji.median(), color="#1C1B29", ls="--")
ax.axvline(gaji.mean(), color="#D23B62", ls="--")
ax.text(8.5, 48, "median 8.9", ha="right")
ax.text(11, 48, "rata-rata 10.6", color="#D23B62")
ax.set_xlim(0, 45)
ax.set_ylim(0, 54)
ax.set_title("Sebagian kecil gaji tinggi menarik rata-rata ke kanan",
             loc="left", weight="bold")
ax.set_xlabel("Gaji pokok (juta rupiah)")
ax.set_ylabel("Jumlah karyawan")
ax.spines[["top", "right"]].set_visible(False)
plt.show()
```

`bins` menentukan jumlah kotak. Terlalu sedikit menyembunyikan bentuknya, terlalu banyak membuatnya bergerigi. Coba 10 dan 40, lalu bandingkan.

## 4. Scatter dan korelasi

Di DA-08, korelasi engagement dan jam pelatihan butuh beberapa langkah di Excel. Dengan scipy cukup satu baris, lengkap dengan p-value. Kalau istilah itu masih asing, baca dulu [penjelasan singkatnya](da-08-statistik-untuk-analis.html#istilah-yang-dipakai-di-modul-ini).

```python run
r, p = stats.pearsonr(aktif["Jam_Pelatihan_2026"],
                      aktif["Skor_Engagement"])
print(f"r = {r:.2f}, p = {p:.2g}, n = {len(aktif)}")
```

`4e-08` berarti 0,00000004, jadi ditulis p < .001. Sekarang gambarnya:

```python run
import numpy as np

x, y = aktif["Jam_Pelatihan_2026"], aktif["Skor_Engagement"]
kemiringan, titik_awal = np.polyfit(x, y, 1)
garis = np.array([x.min(), x.max()])

fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(x, y, alpha=0.45, color="#2F4FD0")
ax.plot(garis, titik_awal + kemiringan * garis, color="#D23B62", lw=3)
ax.set_title(f"Makin banyak pelatihan, engagement cenderung naik (r = {r:.2f})",
             loc="left", weight="bold")
ax.set_xlabel("Jam pelatihan 2026")
ax.set_ylabel("Skor engagement")
ax.spines[["top", "right"]].set_visible(False)
plt.show()
```

`alpha` membuat titik agak tembus pandang, sehingga titik yang bertumpuk terlihat lebih gelap. Dan seperti biasa: hubungan ini tidak membuktikan pelatihan yang menaikkan engagement. Bisa jadi orang yang sudah semangat lebih rajin mendaftar pelatihan.

## Beberapa grafik dalam satu gambar

Membandingkan kelompok sering lebih jelas dengan beberapa grafik kecil yang sumbunya sama, daripada satu grafik yang berjejalan:

```python run
urut = (aktif.groupby("Departemen")["Skor_Engagement"]
             .median().sort_values(ascending=False).index)

fig, axs = plt.subplots(2, 3, figsize=(8, 4.2), sharex=True, sharey=True)
for ax, dep in zip(axs.flat, urut):
    isi = aktif.loc[aktif["Departemen"] == dep, "Skor_Engagement"]
    ax.hist(isi, bins=np.arange(1.5, 5.3, 0.5), color="#E0701B", edgecolor="white")
    ax.axvline(isi.median(), color="#333", lw=1.5)
    ax.set_title(f"{dep}, median {isi.median():.1f}", loc="left", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
fig.suptitle("Engagement Sales dan Operasional bergeser ke kiri",
             x=0.01, ha="left", weight="bold")
fig.tight_layout()
plt.show()
```

`sharex` dan `sharey` wajib di sini. Tanpa itu, tiap kotak memilih skalanya sendiri dan perbandingannya menipu.

## Menunjuk yang penting

Pembaca melihat grafik sekitar lima detik. Tunjukkan ke mana ia harus melihat:

```python run
per_tahun = keluar["Tanggal_Keluar"].dt.year.value_counts().sort_index()

fig, ax = plt.subplots(figsize=(7, 3.4))
ax.plot(per_tahun.index, per_tahun, color="#9AA0A6", lw=2.5)
ax.scatter([2023, 2026], per_tahun[[2023, 2026]], color="#D23B62", zorder=3)
ax.annotate("20 orang di 2023,\nlebih dari dua kali 2022", xy=(2023, 20),
            xytext=(2019.4, 22), arrowprops={"arrowstyle": "->", "color": "#D23B62"},
            color="#D23B62")
ax.set_title("Sejak 2023, yang keluar tidak pernah di bawah 17 orang",
             loc="left", weight="bold")
ax.set_ylim(0, 28)
ax.spines[["top", "right"]].set_visible(False)
plt.show()
```

Garisnya abu-abu, dua titiknya berwarna, dan satu kalimat menjelaskan kenapa. Itu sudah cukup.

## Menyimpan untuk laporan

```python
fig.savefig("turnover.png", dpi=200, bbox_inches="tight")   # Word dan PowerPoint
fig.savefig("turnover.svg", bbox_inches="tight")            # web, tetap tajam
```

Kalau semua grafikmu ingin bergaya sama, atur sekali di awal:

```python
plt.rcParams.update({"font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "figure.figsize": (7, 3.6)})
```

Tiga pemeriksaan sebelum dibagikan: judulnya menyampaikan temuan, sumbu batang mulai dari nol, dan teksnya masih terbaca saat gambarnya dikecilkan separuh.

## 5. Uji beda dua kelompok

Apakah engagement orang yang keluar lebih rendah daripada yang bertahan?

```python run
a, k = aktif["Skor_Engagement"], keluar["Skor_Engagement"]
uji = stats.ttest_ind(a, k, equal_var=False)
n1, n2 = len(a), len(k)
sd_gabungan = np.sqrt(((n1 - 1) * a.std()**2 + (n2 - 1) * k.std()**2)
                      / (n1 + n2 - 2))
d = (a.mean() - k.mean()) / sd_gabungan

print(f"Aktif : M = {a.mean():.2f}, SD = {a.std():.2f}, n = {len(a)}")
print(f"Keluar: M = {k.mean():.2f}, SD = {k.std():.2f}, n = {len(k)}")
print(f"Welch t({uji.df:.1f}) = {uji.statistic:.2f}, "
      f"p = {uji.pvalue:.2g}, d = {d:.2f}")
```

`equal_var=False` memilih uji Welch, sama dengan argumen `3` di `T.TEST` Excel. Hasilnya cocok dengan ringkasan APA di kunci DA-08: t(249.3) = 5.97, p < .001, d = 0.71.

```python run
fig, ax = plt.subplots(figsize=(7, 3))
kotak = ax.boxplot([k, a], orientation="horizontal", widths=0.55,
                   patch_artist=True,
                   medianprops={"color": "#1C1B29", "lw": 2})
for bagian, w in zip(kotak["boxes"], ["#F2A9BC", "#A9D8C1"]):
    bagian.set_facecolor(w)
ax.set_yticks([1, 2], ["Keluar", "Aktif"])
ax.set_xlabel("Skor engagement")
ax.set_title("Yang keluar cenderung kurang engaged, tapi sebarannya tumpang tindih",
             loc="left", weight="bold", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
plt.show()
```

Kotak berisi separuh data yang di tengah, dan garis di dalamnya adalah median. Bedanya nyata, tapi kedua kotak masih bertumpuk. Artinya skor seseorang tidak cukup untuk menebak apakah dia akan resign.

> Di Colab dengan matplotlib versi lama, ganti `orientation="horizontal"` dengan `vert=False`.

## 6. Proyek mini: laporan bulanan sekali jalan

Ini alasan utama orang belajar Python setelah Excel. Fungsi berikut membaca data, membuat tiga ringkasan, dan menyimpannya ke satu file Excel dengan tiga sheet:

```python run
def buat_laporan(sumber, tujuan):
    data = pd.read_excel(sumber, sheet_name="Karyawan")
    akt = data[data["Status"] == "Aktif"]
    klr = data[data["Tanggal_Keluar"] >= "2026-01-01"]

    per_dept = akt.groupby("Departemen").agg(
        headcount=("ID", "count"),
        engagement=("Skor_Engagement", "mean"),
        rata_gaji=("Gaji_Pokok", "mean")).round(2)
    alasan = klr["Alasan_Keluar"].value_counts().rename("jumlah")
    rawan = (akt["Skor_Engagement"] < 3) & (akt["Rating_Kinerja"] >= 4)
    kolom = ["ID", "Nama", "Departemen", "Skor_Engagement", "Rating_Kinerja"]
    perhatian = akt[rawan][kolom]

    with pd.ExcelWriter(tujuan) as w:
        per_dept.to_excel(w, sheet_name="Per_Departemen")
        alasan.to_excel(w, sheet_name="Alasan_Keluar")
        perhatian.to_excel(w, sheet_name="Perlu_Perhatian", index=False)
    return perhatian

buat_laporan(FILE, "laporan-sdm.xlsx")
```

Di Colab, file hasilnya muncul di ikon folder sebelah kiri. Klik titik tiganya untuk mengunduh.

Bulan depan, cukup ganti filenya dan jalankan lagi. Sheet terakhir berisi karyawan berkinerja bagus yang engagement-nya rendah: orang yang paling sayang kalau sampai pergi.

Daftar bernama seperti itu data sensitif. Berikan hanya ke orang yang memang berwenang, dan pakai untuk memulai percakapan, bukan untuk memberi cap. HR-07 membahas etikanya.

## 7. Latihan PY-04

:::soal P4.1 python
Buat grafik garis jumlah karyawan yang keluar per tahun dari 2017 sampai 2026. Beri judul yang berisi kesimpulan.
---
per_tahun = keluar["Tanggal_Keluar"].dt.year.value_counts().sort_index()
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.plot(per_tahun.index, per_tahun, marker="o", lw=3, color="#D23B62")
ax.set_title("Jumlah yang keluar di 2026 paling tinggi dalam sepuluh tahun",
             loc="left", weight="bold")
ax.set_xticks(per_tahun.index)
ax.set_ylim(0)
ax.spines[["top", "right"]].set_visible(False)
plt.show()
:::

:::soal P4.2 python
Hitung korelasi `Skor_Engagement` dan `Hari_Absen_2026` untuk karyawan aktif, lengkap dengan p-value. Cocokkan dengan jawaban T.2, lalu tulis artinya dalam satu kalimat.
---
r, p = stats.pearsonr(aktif["Skor_Engagement"], aktif["Hari_Absen_2026"])
print(f"r = {r:.3f}, p = {p:.2g}")
# Karyawan yang lebih engaged cenderung lebih jarang absen; hubungannya sedang.
:::

:::soal P4.3 python
Bandingkan rata-rata skor engagement karyawan aktif Sales dengan karyawan aktif departemen lain memakai uji Welch. Seberapa besar selisihnya?
---
s = aktif[aktif["Departemen"] == "Sales"]["Skor_Engagement"]
lain = aktif[aktif["Departemen"] != "Sales"]["Skor_Engagement"]
uji = stats.ttest_ind(s, lain, equal_var=False)
print(f"Sales   {s.mean():.2f} (n = {len(s)})")
print(f"Lainnya {lain.mean():.2f} (n = {len(lain)})")
print(f"selisih {s.mean() - lain.mean():.2f}, t({uji.df:.1f}) = {uji.statistic:.2f}, "
      f"p = {uji.pvalue:.3f}")
:::

## 8. Setelah ini

Kerjakan ulang studi kasus HR-07 dari awal sampai akhir dalam satu notebook, dengan penjelasan di antara sel-selnya, lalu simpan di GitHub. Di level berikutnya kamu akan menguji dugaan dengan lebih teliti, menarik data dari database dan internet, dan membuat laporan yang berjalan sendiri.
