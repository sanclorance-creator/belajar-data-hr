<!--
judul: PY-03 Meringkas dan membersihkan data
ringkas: groupby, pivot_table, merge, dan pembersihan data kotor dengan pandas.
-->
# Meringkas dan membersihkan data

**Tujuan modul:** membuat ringkasan per kelompok dengan `groupby`, menggabungkan tabel dengan `merge`, dan membersihkan sheet Data_Kotor dari awal sampai akhir dengan kode yang bisa dijalankan ulang.

```python run
import pandas as pd

FILE = "latihan-people-analytics.xlsx"
df = pd.read_excel(FILE, sheet_name="Karyawan")
aktif = df[df["Status"] == "Aktif"].copy()
```

## 1. groupby: PivotTable dalam satu baris

{{gambar:py_split}}

```python run
aktif.groupby("Departemen")["Skor_Engagement"].mean().round(2)
```

Bacanya: kelompokkan `aktif` berdasarkan Departemen, ambil kolom Skor_Engagement, hitung rata-ratanya. Untuk beberapa hitungan sekaligus, pakai `agg`:

```python run
ringkas = aktif.groupby("Departemen").agg(
    headcount=("ID", "count"),
    engagement=("Skor_Engagement", "mean"),
    median_gaji=("Gaji_Pokok", "median"),
).round(2)

ringkas.sort_values("headcount", ascending=False)
```

Polanya `nama_kolom_baru=("kolom_asal", "hitungan")`. Hitungan yang sering dipakai: `count`, `sum`, `mean`, `median`, `min`, `max`, `std`, dan `nunique` (jumlah nilai berbeda).

Untuk tabel dua arah, `pivot_table` bekerja persis seperti di Excel:

```python run
aktif.pivot_table(index="Departemen", columns="Level", values="ID",
                  aggfunc="count", fill_value=0)
```

## 2. merge: menggabungkan tabel

`merge` adalah `JOIN` versi pandas. Kita gabungkan turnover 2026 dengan skor atasan dari survei. Karena keduanya harus satu baris per departemen, masing-masing diringkas dulu:

```python run
awal_tahun = pd.Timestamp("2026-01-01")
ada_di_awal = (df["Tanggal_Masuk"] < awal_tahun) & (
    df["Tanggal_Keluar"].isna() | (df["Tanggal_Keluar"] >= awal_tahun))

turnover = pd.DataFrame({
    "hc_awal": df[ada_di_awal].groupby("Departemen").size(),
    "hc_akhir": aktif.groupby("Departemen").size(),
    "keluar": (df[df["Tanggal_Keluar"] >= awal_tahun]
               .groupby("Departemen").size()),
})
rata = (turnover["hc_awal"] + turnover["hc_akhir"]) / 2
turnover["turnover"] = (turnover["keluar"] / rata * 100).round(1)

survei = pd.read_excel(FILE, sheet_name="Survei")
atasan = (survei.groupby("Departemen")["Q4"]
          .mean().round(2).rename("skor_atasan"))

gabung = turnover.merge(atasan, on="Departemen", how="left")
gabung.sort_values("turnover", ascending=False)
```

| pandas | SQL |
|---|---|
| `how="inner"` (bawaan) | `JOIN` |
| `how="left"` | `LEFT JOIN` |

Hati-hati baris yang berlipat: kalau kuncinya kembar di kedua tabel, tiap pasangannya jadi satu baris. Tambahkan `validate="one_to_one"` supaya pandas langsung error kalau kuncinya ternyata tidak unik.

Untuk mencari yang tidak cocok, pakai `indicator=True`. pandas menambahkan kolom `_merge` yang menyebutkan asal tiap baris:

```python run
sudah_isi = pd.DataFrame({"Departemen": ["HR", "IT", "Sales", "Legal"]})
cek = atasan.reset_index().merge(sudah_isi, on="Departemen",
                                 how="outer", indicator=True)
cek["_merge"] = cek["_merge"].map({"left_only": "belum isi",
                                   "right_only": "tidak dikenal",
                                   "both": "cocok"})
cek[["Departemen", "_merge"]]
```

Ini cara tercepat mencocokkan dua daftar yang datang dari orang berbeda.

## transform: ringkasan yang menempel ke barisnya

`groupby` meleburkan baris. `transform` menghitung ringkasan yang sama, tapi mengembalikannya ke setiap orang. Pasangannya di SQL adalah window function.

```python run
rata_dept = aktif.groupby("Departemen")["Gaji_Pokok"].transform("mean")
aktif["rasio"] = (aktif["Gaji_Pokok"] / rata_dept).round(2)

(aktif[aktif["Level"] == "Staff"]
    .nlargest(4, "rasio")[["Nama", "Departemen", "Gaji_Pokok", "rasio"]])
```

Empat staf ini bergaji di atas rata-rata departemennya, padahal rata-rata itu sudah termasuk supervisor dan manager. Layak ditanyakan.

## Persentase dalam kelompok

`crosstab` menghitung dua kategori sekaligus, dan `normalize="index"` mengubahnya jadi persen per baris:

```python run
(pd.crosstab(aktif["Departemen"], aktif["Level"], normalize="index") * 100).round(1)
```

Marketing punya porsi atasan paling besar, sekitar 38 persen. Bandingkan persentase, bukan jumlah, kalau ukuran kelompoknya berbeda.

## 3. Membersihkan Data_Kotor

Di petak Excel data ini dibersihkan dengan rumus dan Power Query. Di sini dengan kode.

```python run
kotor = pd.read_excel(FILE, sheet_name="Data_Kotor")
print(kotor.shape)
kotor.head(5)
```

{{gambar:py_bersih}}

### Langkah 1: duplikat

```python run
print("duplikat persis:", kotor.duplicated().sum())
bersih = kotor.drop_duplicates().copy()
print("sisa baris:", len(bersih))
```

Lima duplikat, sisa 40 baris. Sama dengan jawaban 5.2.

### Langkah 2: spasi dan huruf besar-kecil

Lewat `.str`, fungsi teks berlaku untuk seluruh kolom:

```python run
bersih["Nama"] = (bersih["Nama"]
                  .str.strip()    # buang spasi di ujung
                  .str.replace(r"\s+", " ", regex=True)  # spasi ganda jadi satu
                  .str.title())   # Huruf Besar Di Awal Kata
bersih["Nama"].head(5).tolist()
```

`\s+` adalah pola *regex* yang artinya "satu spasi atau lebih".

### Langkah 3: singkatan dan sinonim

Kecilkan dulu semua hurufnya supaya variasinya berkurang, lalu petakan dengan dict:

```python run
peta_dept = {"mkt": "Marketing", "marketing": "Marketing",
             "finance": "Keuangan", "keuangan": "Keuangan",
             "human resources": "HR", "hr": "HR",
             "it": "IT", "sales": "Sales", "operasional": "Operasional"}

kunci = bersih["Departemen"].str.strip().str.lower()
bersih["Departemen"] = kunci.map(peta_dept)

print("tidak terpetakan:", bersih["Departemen"].isna().sum())
bersih["Departemen"].value_counts()
```

Pemeriksaan "tidak terpetakan" itu penting. `map` mengubah nilai yang tidak ada di dict menjadi kosong tanpa memberi tahu. Kalau bulan depan muncul singkatan baru, baris ini yang akan menangkapnya.

### Langkah 4: gaji berupa teks

```python run
teks = (bersih["Gaji"].astype(str)
        .str.replace(r"[^0-9]", "", regex=True))
bersih["Gaji"] = pd.to_numeric(teks)
print(f"total gaji: Rp {bersih['Gaji'].sum():,}")
```

`[^0-9]` artinya "semua yang bukan angka", jadi `Rp`, titik, dan spasi terhapus. Totalnya Rp 384,900,000, sama dengan jawaban 5.4. Hati-hati, cara ini hanya aman kalau gajinya tidak punya desimal. `8500000.0` akan berubah jadi `85000000`.

### Langkah 5: tanggal dengan tiga format

Nama bulannya bahasa Indonesia, jadi diganti angka dulu. Lalu tiap format dicoba bergantian, dan yang gagal diisi oleh percobaan berikutnya:

```python run
bulan = {"Jan": "01", "Feb": "02", "Mar": "03", "Apr": "04",
         "Mei": "05", "Jun": "06", "Jul": "07", "Agu": "08",
         "Sep": "09", "Okt": "10", "Nov": "11", "Des": "12"}

tgl = bersih["Tanggal_Masuk"].astype(str)
for nama, angka in bulan.items():
    tgl = tgl.str.replace(nama, angka)

hasil = pd.to_datetime(tgl, format="%Y-%m-%d", errors="coerce")
for pola in ["%d/%m/%Y", "%d %m %Y"]:
    coba = pd.to_datetime(tgl, format=pola, errors="coerce")
    hasil = hasil.fillna(coba)

bersih["Tanggal_Masuk"] = hasil
print("gagal dibaca:", bersih["Tanggal_Masuk"].isna().sum())
bersih.head(5)
```

`errors="coerce"` mengubah tanggal yang tidak terbaca menjadi kosong, bukan menghentikan program. Karena itu jumlah yang gagal harus selalu dicetak.

### Langkah 6: pastikan hasilnya benar

Sheet Karyawan berisi data aslinya, jadi hasil pembersihan bisa diuji:

```python run
asli = df[["ID", "Nama", "Departemen", "Gaji_Pokok", "Tanggal_Masuk"]]
cek = bersih.merge(asli, on="ID", suffixes=("", "_asli"))
print("baris yang dicek:", len(cek))
print("nama cocok      :", sum(cek["Nama"] == cek["Nama_asli"]))
print("departemen cocok:", sum(cek["Departemen"] == cek["Departemen_asli"]))
print("gaji cocok      :", sum(cek["Gaji"] == cek["Gaji_Pokok"]))
print("tanggal cocok   :", sum(cek["Tanggal_Masuk"] == cek["Tanggal_Masuk_asli"]))
```

Di pekerjaan nyata kamu jarang punya kunci seperti ini. Gantinya: bandingkan jumlah baris, total, dan beberapa baris acak dengan sumbernya.

## 4. Latihan PY-03

:::soal P3.1 python
Buat ringkasan per `Kota` untuk karyawan aktif: jumlah orang dan rata-rata engagement, urut dari yang terbanyak. Cocokkan dengan soal 2 di SQL-02.
---
(aktif.groupby("Kota")
      .agg(jumlah=("ID", "count"), engagement=("Skor_Engagement", "mean"))
      .round(2)
      .sort_values("jumlah", ascending=False))
:::

:::soal P3.2 python
Rapikan kolom `Kota` di `bersih` (JKT, DKI Jakarta, dan jakarta menjadi Jakarta, dan seterusnya). Berapa orang di Jakarta? Cocokkan dengan jawaban 5.6.
---
peta_kota = {"jkt": "Jakarta", "dki jakarta": "Jakarta", "jakarta": "Jakarta",
             "sby": "Surabaya", "surabaya": "Surabaya", "bdg": "Bandung", "bandung": "Bandung",
             "makasar": "Makassar", "makassar": "Makassar", "medan": "Medan"}
bersih["Kota"] = bersih["Kota"].str.strip().str.lower().map(peta_kota)
print("kosong:", bersih["Kota"].isna().sum())
bersih["Kota"].value_counts()
:::

:::soal P3.3 python
Dari sheet `Rekrutmen`, hitung jumlah pelamar, jumlah yang diterima, dan persentasenya untuk tiap `Sumber`. Petunjuk: buat dulu kolom True/False untuk "Diterima". Rata-rata kolom True/False adalah proporsinya.
---
rek = pd.read_excel(FILE, sheet_name="Rekrutmen")
rek["diterima"] = rek["Status_Akhir"] == "Diterima"
sumber = (rek.groupby("Sumber")["diterima"]
             .agg(pelamar="count", diterima="sum", persen="mean"))
sumber["persen"] = (sumber["persen"] * 100).round(1)
sumber.sort_values("persen", ascending=False)
:::

:::soal P3.4 python
Untuk tiap departemen, siapa staf aktif dengan `Skor_Engagement` terendah? Pakai `groupby(...).idxmin()`, lalu tampilkan nama, departemen, dan skornya.
---
staf = aktif[aktif["Level"] == "Staff"]
staf.loc[staf.groupby("Departemen")["Skor_Engagement"].idxmin(),
         ["Nama", "Departemen", "Skor_Engagement"]]
:::

Lanjut ke **[PY-04 Grafik, statistik, dan laporan](py-04-grafik-dan-statistik.html)**.
