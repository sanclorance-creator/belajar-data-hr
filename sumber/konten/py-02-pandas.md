<!--
judul: PY-02 Mengenal pandas
ringkas: Membuka file Excel dengan pandas, memilih kolom, menyaring baris, dan membuat kolom baru.
-->
# Mengenal pandas

**Tujuan modul:** membuka file Excel latihan dengan Python, memeriksanya, memilih kolom dan baris, mengurutkan, dan membuat kolom baru. Semuanya hal yang sudah bisa kamu lakukan di Excel, sekarang dalam bentuk kode yang bisa diulang.

## 1. Kenapa repot-repot, kalau Excel sudah bisa?

Untuk pertanyaan sekali jawab, Excel sering lebih cepat. pandas mulai unggul ketika:

- laporan yang sama dibuat **setiap bulan** dengan data baru,
- datanya terlalu besar untuk Excel (batas satu sheet 1.048.576 baris),
- kamu perlu **menunjukkan langkahnya**. Kode adalah catatan lengkap dari data mentah sampai hasil.

## 2. Membuka file

Sel pertama di notebook sudah mengunduh `latihan-people-analytics.xlsx` ke Colab, jadi kamu cukup menulis namanya. pandas biasa dipanggil dengan nama pendek `pd`:

```python run
import pandas as pd

df = pd.read_excel("latihan-people-analytics.xlsx", sheet_name="Karyawan")
df[["ID", "Nama", "Departemen", "Level", "Status", "Gaji_Pokok"]].head()
```

{{gambar:py_dataframe}}

`df` adalah singkatan dari *DataFrame*, sebutan pandas untuk tabel. `head()` menampilkan 5 baris pertama. Untuk file milikmu sendiri, unggah dulu lewat ikon folder di sisi kiri Colab.

## 3. Kenalan dulu dengan datanya

Jangan langsung menghitung. Tiga pertanyaan pertama untuk setiap data baru: seberapa besar, apa saja kolomnya, dan mana yang bolong?

```python run
print(df.shape)
print(df["Status"].value_counts())
```

`shape` memberi jumlah baris dan kolom. `value_counts()` menghitung tiap nilai: 179 aktif dan 121 keluar, sama dengan hasil Excel.

```python run
kosong = df.isna().sum()
kosong[kosong > 0]
```

Tanggal dan alasan keluar kosong untuk 179 orang yang masih bekerja, jadi itu wajar. Di pandas, sel kosong tampil sebagai `NaN` (angka atau teks) atau `NaT` (tanggal).

Untuk ringkasan angka sekaligus, pakai `describe()`:

```python run
df[["Gaji_Pokok", "Rating_Kinerja", "Skor_Engagement"]].describe().round(2)
```

## 4. Memilih kolom

```python run
df["Departemen"].head(3)
```

```python run
df[["Nama", "Kota"]].head(3)
```

Satu kurung siku menghasilkan satu kolom (*Series*). Dua kurung siku menghasilkan tabel, karena yang kamu berikan adalah sebuah **list** nama kolom.

## 5. Menyaring baris

{{gambar:py_mask}}

```python run
aktif = df[df["Status"] == "Aktif"]
len(aktif)
```

Perbandingan memakai **dua** tanda sama dengan. Satu tanda `=` berarti menyimpan.

Untuk beberapa syarat sekaligus, pakai `&` (dan) atau `|` (atau). Setiap syarat **wajib** diapit kurung:

```python run
pilih = aktif[(aktif["Departemen"] == "IT")
              & (aktif["Gaji_Pokok"] >= 15_000_000)]
pilih[["Nama", "Level", "Gaji_Pokok"]]
```

| Keperluan | pandas | SQL |
|---|---|---|
| Salah satu dari daftar | `df["Kota"].isin(["Bandung", "Medan"])` | `kota IN ('Bandung', 'Medan')` |
| Rentang | `df["Rating_Kinerja"].between(4, 5)` | `BETWEEN 4 AND 5` |
| Mengandung teks | `df["Nama"].str.startswith("Ayu")` | `LIKE 'Ayu%'` |
| Kosong | `df["Tanggal_Keluar"].isna()` | `IS NULL` |

## 6. Mengurutkan

```python run
urut = aktif.sort_values("Gaji_Pokok", ascending=False)
urut[["Nama", "Departemen", "Gaji_Pokok"]].head(5)
```

`ascending=False` berarti dari besar ke kecil, sama dengan `DESC` di SQL. Angka di paling kiri adalah index asli, jadi urutannya ikut teracak. Itu normal.

## 7. Membuat kolom baru

Rumus berlaku untuk seluruh kolom sekaligus. Tidak ada yang perlu ditarik ke bawah.

```python run
aktif = aktif.copy()
hari_ini = pd.Timestamp("2026-12-01")

aktif["Masa_Kerja"] = (hari_ini - aktif["Tanggal_Masuk"]).dt.days / 365.25
aktif["Gaji_Juta"] = aktif["Gaji_Pokok"] / 1_000_000

lihat = aktif[["Nama", "Tanggal_Masuk", "Masa_Kerja", "Gaji_Juta"]].head(4)
lihat.round({"Masa_Kerja": 1, "Gaji_Juta": 1})
```

`.copy()` membuat salinan terpisah supaya data asli tidak ikut berubah. Tanpanya, pandas kadang memunculkan peringatan `SettingWithCopyWarning`.

Untuk kategori, `pd.cut` membagi angka ke dalam kotak-kotak:

```python run
batas = [0, 8_000_000, 15_000_000, float("inf")]
nama = ["Standar", "Menengah", "Tinggi"]
aktif["Kategori_Gaji"] = pd.cut(aktif["Gaji_Pokok"], bins=batas,
                                labels=nama, right=False)

aktif["Kategori_Gaji"].value_counts()
```

`right=False` membuat gaji tepat 8 juta masuk ke "Menengah". Hasilnya 88 orang, sama dengan hasil versi Excel di DA-03 dan versi SQL di SQL-02.

## loc: baris dan kolom sekaligus

Kurung siku biasa cukup untuk melihat. Untuk **mengubah**, pakai `.loc[baris, kolom]`:

```python run
aktif.loc[aktif["Kota"] == "Makassar", ["Nama", "Departemen"]].head(3)
```

```python run
aktif["Prioritas"] = "biasa"
rawan = (aktif["Skor_Engagement"] < 3) & (aktif["Rating_Kinerja"] >= 4)
aktif.loc[rawan, "Prioritas"] = "ajak bicara"

aktif["Prioritas"].value_counts()
```

`.iloc` memakai nomor urut, bukan nama: `aktif.iloc[0]` baris pertama, `aktif.iloc[:5, :3]` lima baris dan tiga kolom pertama.

Kalau syaratnya panjang, `query` lebih enak dibaca:

```python run
aktif.query("Departemen == 'IT' and Gaji_Pokok >= 15_000_000")[["Nama", "Level"]]
```

## Membuka CSV gaya Indonesia

File ekspor dari bank atau aplikasi lokal sering memakai titik koma sebagai pemisah, koma untuk desimal, dan titik untuk ribuan. Dibuka begitu saja, semuanya jadi teks:

```python run
from pathlib import Path

Path("mutasi.csv").write_text(
    "tanggal;keterangan;jumlah\n"
    "03/11/2026;Penjualan;1.250.000,50\n"
    "04/11/2026;Listrik;-350.000,00\n", encoding="utf-8")

mutasi = pd.read_csv("mutasi.csv", sep=";", decimal=",", thousands=".",
                     parse_dates=["tanggal"], date_format="%d/%m/%Y")
print(mutasi.dtypes)
mutasi
```

Empat pengaturan itu menyelesaikan sebagian besar masalah file lokal. Kalau hurufnya aneh, tambahkan `encoding="latin-1"`. Kalau kolom kode kehilangan nol di depan, tambahkan `dtype={"kode": str}`.

## Menyimpan hasil

```python run
hasil = aktif[["ID", "Nama", "Departemen", "Prioritas"]]
hasil.to_excel("prioritas.xlsx", index=False)
hasil.to_csv("prioritas.csv", index=False, encoding="utf-8-sig")
print(pd.read_excel("prioritas.xlsx").shape)
```

`index=False` mencegah kolom nomor yang tidak berguna ikut tersimpan. `utf-8-sig` membuat Excel di Windows membaca huruf beraksen dengan benar.

## 8. Kesalahan yang paling sering

| Gejala | Penyebab |
|---|---|
| `KeyError: 'departemen'` | Huruf besar-kecil nama kolom tidak sama. Cek dengan `df.columns` |
| `ValueError: The truth value of a Series is ambiguous` | Memakai `and` atau `or`. Ganti dengan `&` atau `\|`, dan beri kurung |
| Kolom baru tidak muncul | Hasil belum disimpan. `df.sort_values(...)` tidak mengubah `df` kecuali kamu tulis `df = ...` |

## 9. Latihan PY-02

:::soal P2.1 python
Berapa karyawan aktif di Sales, dan berapa rata-rata skor engagement mereka? Cocokkan dengan jawaban 3.5 dan 3.10.
---
sales = aktif[aktif["Departemen"] == "Sales"]
print(len(sales), round(sales["Skor_Engagement"].mean(), 2))
:::

:::soal P2.2 python
Tampilkan `Nama`, `Kota`, dan `Rating_Kinerja` karyawan aktif Marketing di Jakarta dengan rating minimal 4, urut dari rating tertinggi. Soal yang sama ada di SQL-01, kalau kamu mau mencocokkan.
---
hasil = aktif[(aktif["Departemen"] == "Marketing")
              & (aktif["Kota"] == "Jakarta")
              & (aktif["Rating_Kinerja"] >= 4)]
hasil = hasil.sort_values(["Rating_Kinerja", "Nama"], ascending=[False, True])
hasil[["Nama", "Kota", "Rating_Kinerja"]]
:::

:::soal P2.3 python
Buat kolom `Usia` (dalam tahun, per 1 Desember 2026) untuk karyawan aktif. Berapa rata-ratanya? Bandingkan dengan jawaban 4.5 dan jelaskan kenapa bisa sedikit berbeda.
---
aktif["Usia"] = (hari_ini - aktif["Tanggal_Lahir"]).dt.days / 365.25
print(round(aktif["Usia"].mean(), 1))
# DATEDIF di Excel membuang bulan yang belum genap setahun,
# sedangkan di sini usia dihitung dengan pecahan tahunnya.
:::

:::soal P2.4 python
Tandai karyawan aktif yang masa kerjanya di atas 5 tahun dan gajinya di bawah 8 juta dengan kolom `Tinjau_Gaji` bernilai `True`. Berapa orang, dan di departemen mana paling banyak?
---
aktif["Tinjau_Gaji"] = (aktif["Masa_Kerja"] > 5) & (aktif["Gaji_Pokok"] < 8_000_000)
print(aktif["Tinjau_Gaji"].sum(), "orang")
aktif.loc[aktif["Tinjau_Gaji"], "Departemen"].value_counts()
:::

Lanjut ke **[PY-03 Meringkas dan membersihkan data](py-03-meringkas-dan-membersihkan.html)**.
