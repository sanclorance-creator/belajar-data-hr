<!--
judul: Tanggal, teks, dan bentuk tabel
ringkas: Mengolah tanggal dengan pandas, mencari pola teks dengan regex, dan mengubah tabel melebar jadi memanjang.
-->
# Tanggal, teks, dan bentuk tabel

**Tujuan modul:** menguasai tiga pekerjaan yang paling sering memakan waktu analis: menghitung dengan tanggal, mengambil informasi yang tersembunyi di dalam teks, dan mengubah bentuk tabel supaya bisa diringkas.

```python run
import pandas as pd

FILE = "latihan-people-analytics.xlsx"
df = pd.read_excel(FILE, sheet_name="Karyawan")
rek = pd.read_excel(FILE, sheet_name="Rekrutmen")
hari_ini = pd.Timestamp("2026-12-01")
```

## Mengambil bagian dari tanggal

Kolom bertipe tanggal punya pintu khusus bernama `.dt`:

```python run
masuk = df["Tanggal_Masuk"]
contoh = pd.DataFrame({
    "masuk": masuk,
    "tahun": masuk.dt.year,
    "bulan": masuk.dt.month,
    "kuartal": masuk.dt.quarter,
    "hari_ke": masuk.dt.dayofweek,
    "periode": masuk.dt.to_period("M"),
})
contoh.head(4)
```

`dayofweek` dimulai dari 0 untuk Senin. `to_period("M")` menghasilkan bulan sebagai satu kesatuan, bukan tanggal satu. Itu yang paling enak dipakai untuk mengelompokkan.

Periksa dulu tipenya sebelum mulai. Kalau `df["Tanggal_Masuk"].dtype` menampilkan `object` atau `str`, isinya masih teks dan `.dt` akan menolak. Ubah dengan `pd.to_datetime`.

## Membaca tanggal yang ditulis macam-macam

```python run
teks = pd.Series(["31/12/2026", "05/01/2027", "2027-02-10"])
print(pd.to_datetime(teks, format="%d/%m/%Y", errors="coerce").tolist())
```

`format` menyebut susunannya dengan pasti: `%d` hari, `%m` bulan, `%Y` tahun empat angka. Selalu sebutkan. Tanpa format, `05/01/2027` bisa dibaca 1 Mei, dan kamu baru sadar setelah laporannya terkirim.

`errors="coerce"` mengubah yang tidak cocok jadi kosong. Hitung berapa yang kosong setiap kali memakainya.

## Selisih dan masa kerja

```python run
aktif = df[df["Status"] == "Aktif"].copy()
aktif["Masa_Kerja"] = (hari_ini - aktif["Tanggal_Masuk"]).dt.days / 365.25

kelompok = pd.cut(aktif["Masa_Kerja"], bins=[0, 1, 3, 5, 100],
                  labels=["< 1 tahun", "1-3 tahun", "3-5 tahun", "> 5 tahun"])
per_umur = aktif.groupby(kelompok, observed=True)["Skor_Engagement"]
per_umur.agg(["count", "mean"]).round(2)
```

Mengurangkan dua tanggal menghasilkan *Timedelta*. `.dt.days` mengambil jumlah harinya.

Untuk menambah bulan, jangan menambah 30 hari. Pakai `DateOffset`, yang tahu panjang tiap bulan:

```python run
mulai = pd.Timestamp("2026-07-01")
print(mulai + pd.DateOffset(months=3))     # akhir masa percobaan
print(mulai + pd.Timedelta(days=90))
```

Bedanya dua hari, dan di surat kontrak itu penting.

## Hari kerja

Berapa hari kerja dari pelamar masuk sampai menerima offer? Hari Sabtu dan Minggu jangan dihitung, begitu juga tanggal merah.

```python run
import numpy as np

libur = ["2026-03-20", "2026-03-21", "2026-05-01", "2026-08-17"]
offer = rek.dropna(subset=["Tgl_Offer"]).copy()

offer["hari"] = (offer["Tgl_Offer"] - offer["Tgl_Melamar"]).dt.days
offer["hari_kerja"] = np.busday_count(
    offer["Tgl_Melamar"].to_numpy().astype("datetime64[D]"),
    offer["Tgl_Offer"].to_numpy().astype("datetime64[D]"),
    holidays=libur)

offer[["hari", "hari_kerja"]].agg(["median", "min", "max"])
```

Daftar libur di atas hanya contoh. Salin tanggal merah yang resmi dari SKB libur nasional setiap tahun, karena tanggalnya berpindah.

## Tren per bulan dengan resample

`resample` adalah `groupby` khusus waktu. Keunggulannya: bulan yang kosong tetap muncul.

```python run
keluar = (df.dropna(subset=["Tanggal_Keluar"])
            .set_index("Tanggal_Keluar").sort_index())

per_bulan = keluar.loc["2025-11":"2026-10"].resample("MS").size()
print("bulan pertama yang muncul:", per_bulan.index[0].date())

semua = pd.date_range("2025-11-01", "2026-10-01", freq="MS")
per_bulan = per_bulan.reindex(semua, fill_value=0)
per_bulan.index = per_bulan.index.strftime("%Y-%m")
per_bulan
```

Februari dan Juni muncul dengan nilai 0 tanpa kamu harus membuat kalender seperti di SQL. Tapi perhatikan November 2025: `resample` hanya mengisi celah di tengah, mulai dari kejadian pertama. Ujung yang kosong harus kamu tambahkan sendiri dengan `reindex`. Tanggalnya harus jadi indeks dan diurutkan dulu dengan `sort_index()`, supaya potongan seperti `.loc["2025-11":"2026-10"]` bekerja. `"MS"` artinya awal bulan. Pilihan lain yang sering dipakai: `"W"` per minggu, `"QS"` per kuartal, `"YS"` per tahun.

Dua teman dekatnya, `rolling` untuk rata-rata bergerak dan `shift` untuk melihat periode sebelumnya:

```python run
tren = pd.DataFrame({"keluar": per_bulan})
tren["rata_3_bulan"] = tren["keluar"].rolling(3).mean().round(2)
tren["bulan_lalu"] = tren["keluar"].shift(1)
tren.tail(6)
```

## Nama bulan dalam bahasa Indonesia

`strftime("%B")` menghasilkan nama Inggris. Cara yang tidak bergantung pada pengaturan komputer adalah membuat daftarnya sendiri:

```python run
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]

def tanggal_id(t):
    return f"{t.day} {BULAN[t.month - 1]} {t.year}"

print(tanggal_id(pd.Timestamp("2026-08-17")))
```

## Mencari pola dengan regex

Regex adalah bahasa kecil untuk menggambarkan bentuk teks. Kelihatannya menakutkan, tapi delapan tanda ini sudah mencakup sebagian besar kebutuhan:

| Tanda | Artinya | Contoh |
|---|---|---|
| `\d` | satu angka | `\d\d` cocok dengan `26` |
| `\w` | huruf, angka, atau garis bawah | |
| `\s` | spasi, tab, baris baru | |
| `+` | satu kali atau lebih | `\d+` cocok dengan `2026` |
| `*` | nol kali atau lebih | |
| `{4}` | tepat empat kali | `\d{4}` |
| `[A-Z]` | satu dari rentang ini | huruf besar |
| `( )` | bagian yang ingin diambil | `KRY-(\d+)` |

Misalkan kamu menerima catatan bebas dari wawancara keluar. Isinya campur aduk, tapi informasinya ada:

```python run
catatan = pd.DataFrame({"isi": [
    "Resign 12/03/2026, dapat tawaran Rp 9.500.000 di perusahaan lain. HP 0812-3456-7890",
    "Kontrak habis. Email: rina.s@contoh.id",
    "Pindah kota ikut suami, efektif 01/07/2026",
    "Gaji ditawari rp12.000.000, mulai 15/08/2026, hubungi bagas@contoh.co.id",
]})

catatan["tanggal"] = catatan["isi"].str.extract(r"(\d{2}/\d{2}/\d{4})", expand=False)
catatan["tawaran"] = catatan["isi"].str.extract(r"[Rr]p\s?([\d.]+\d)", expand=False)
catatan["email"] = catatan["isi"].str.extract(r"([\w.]+@[\w.]+\w)", expand=False)
catatan[["tanggal", "tawaran", "email"]]
```

`str.extract` mengambil bagian di dalam kurung. Yang tidak ketemu jadi kosong. Setelah itu tinggal dirapikan tipenya:

```python run
tanpa_titik = catatan["tawaran"].str.replace(".", "", regex=False)
catatan["tawaran"] = pd.to_numeric(tanpa_titik)
catatan["tanggal"] = pd.to_datetime(catatan["tanggal"], format="%d/%m/%Y")
print(catatan["tawaran"].mean())
menyebut = catatan["isi"].str.contains("tawaran|ditawari", case=False)
print(menyebut.sum(), "orang menyebut tawaran")
```

Regex juga berguna untuk menyensor data pribadi sebelum file dibagikan:

```python run
aman = (catatan["isi"]
        .str.replace(r"0\d{2,3}[-\s]?\d{3,4}[-\s]?\d{3,4}", "[telepon]", regex=True)
        .str.replace(r"[\w.]+@[\w.]+\w", "[email]", regex=True))
print(aman[0])
print(aman[3])
```

Tulis polanya sedikit demi sedikit, dan uji dengan contoh yang seharusnya tidak cocok. Situs regex101.com menampilkan bagian mana yang tertangkap sambil kamu mengetik.

## Tabel melebar dan memanjang

Hasil survei biasanya datang melebar, satu kolom untuk tiap pertanyaan:

```python run
survei = pd.read_excel(FILE, sheet_name="Survei")
survei[["Responden", "Departemen", "Q1", "Q2", "Q3", "Q4"]].head(3)
```

Enak diisi, sulit dianalisis. Untuk mencari pertanyaan dengan skor terendah di tiap departemen, kamu harus mengulang rumus tujuh kali. `melt` mengubahnya jadi memanjang: satu baris untuk satu jawaban.

```python run
panjang = survei.melt(id_vars=["Responden", "Departemen"],
                      value_vars=[f"Q{i}" for i in range(1, 8)],
                      var_name="soal", value_name="skor")
print(panjang.shape)
panjang.head(3)
```

Dari 250 responden dan 7 pertanyaan jadi 1.750 baris. Sekarang semua pertanyaan bisa dijawab dengan satu `groupby`:

```python run
kamus = pd.read_excel(FILE, sheet_name="Kamus_Survei")
panjang = panjang.merge(kamus, left_on="soal", right_on="Kode", how="left")

rata = panjang.groupby(["Departemen", "Aspek"])["skor"].mean()
rata.unstack("Departemen").round(2)
```

`unstack` memutar kembali jadi melebar untuk dibaca manusia. Polanya selalu begini: **memanjang untuk dihitung, melebar untuk ditampilkan.**

Satu hal yang tidak boleh terlewat: Q5 di kuesioner ini bernada negatif, jadi skor tinggi berarti buruk. Balik dulu sebelum dirata-ratakan dengan pertanyaan lain:

```python run
negatif = panjang["soal"] == "Q5"
panjang.loc[negatif, "skor"] = 6 - panjang.loc[negatif, "skor"]
panjang.groupby("soal")["skor"].mean().round(2)
```

Pada skala 1 sampai 5, `6 - skor` membalik arahnya. Untuk skala 1 sampai 7, pakai `8 - skor`.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| `Can only use .dt accessor with datetimelike values` | kolomnya masih teks | `pd.to_datetime(..., format=...)` |
| Hari dan bulan tertukar | format tidak disebutkan | tulis `format="%d/%m/%Y"` |
| Bulan kosong hilang dari grafik | memakai `groupby` pada teks bulan | pakai `resample` |
| Regex menangkap terlalu banyak | `.*` rakus | sebutkan bentuknya, misalnya `[\d.]+` |
| Skor survei tampak rata semua | item negatif belum dibalik | balik dengan `6 - skor` |

## Latihan PY-06

:::soal 6.1 python
Di hari apa pelamar paling sering mengirim lamaran? Hitung jumlah pelamar per hari dari Senin sampai Minggu, dengan nama hari berbahasa Indonesia.
---
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
per_hari = rek["Tgl_Melamar"].dt.dayofweek.value_counts().sort_index()
per_hari.index = [HARI[i] for i in per_hari.index]
per_hari
:::

:::soal 6.2 python
Buat tabel jumlah karyawan yang masuk per kuartal sejak 2024, termasuk kuartal yang kosong. Tampilkan indeksnya sebagai `2024Q1` dan seterusnya.
---
q = df.set_index("Tanggal_Masuk").sort_index().loc["2024":].resample("QS").size()
q.index = q.index.to_period("Q")
q
:::

:::soal 6.3 python
Dari `kode = pd.Series(["INV/2026/11/0042", "INV/2026/12/0007", "inv-2026-12-8"])`, ambil tahun, bulan, dan nomor urutnya sebagai tiga kolom angka dengan satu pola regex.
---
kode = pd.Series(["INV/2026/11/0042", "INV/2026/12/0007", "inv-2026-12-8"])
hasil = kode.str.extract(r"(?P<tahun>\d{4})[/-](?P<bulan>\d{2})[/-](?P<nomor>\d+)").astype(int)
hasil
:::

:::soal 6.4 python
Pertanyaan mana yang skornya paling rendah di Sales? Pakai tabel `panjang` yang Q5-nya sudah dibalik. Tampilkan `Pernyataan` dan rata-ratanya, tiga terendah.
---
sales = panjang[panjang["Departemen"] == "Sales"]
terendah = sales.groupby("Pernyataan")["skor"].mean().nsmallest(3).round(2)
for kalimat, skor in terendah.items():
    print(skor, kalimat)
:::
===KUIS===
?? Kolom tanggal bertipe teks. Langkah pertama sebelum memakai `.dt`?
= Mengubahnya dengan `pd.to_datetime` dan menyebut `format`
- Mengurutkan kolomnya dari yang terlama
- Memecah teksnya dengan `split("/")`
- Mengganti garis miringnya dengan tanda hubung satu per satu
> `.dt` hanya bekerja pada kolom bertipe tanggal. Menyebut `format` mencegah hari dan bulan tertukar.
?? Kenapa menambah tiga bulan sebaiknya memakai `pd.DateOffset(months=3)`, bukan 90 hari?
= Panjang bulan berbeda-beda, jadi 90 hari bisa meleset
- `Timedelta` hanya bisa menambah jam
- `DateOffset` berjalan lebih cepat
- 90 hari akan menghasilkan teks, bukan tanggal
> Untuk tanggal kontrak atau masa percobaan, selisih satu dua hari itu penting.
?? Apa kelebihan `resample("MS").size()` dibanding `groupby` pada teks bulan?
= Bulan yang tidak punya data tetap muncul dengan nilai 0
- Hasilnya otomatis jadi grafik
- Bisa dipakai pada kolom teks apa pun, termasuk nama orang
- Tidak perlu tanggal sebagai indeks
> `resample` mengenal kalender, jadi celahnya terlihat.
?? Pola `\d{4}` cocok dengan apa?
= Empat angka berturut-turut
- Angka 4 satu kali
- Empat huruf apa pun
- Bilangan lebih dari empat
> `\d` satu angka, `{4}` tepat empat kali.
?? `str.extract(r"KRY-(\d+)")` pada `KRY-0226` menghasilkan apa?
= `0226`
- `KRY-0226`
- `226` sebagai angka
- `True`
> Yang diambil hanya bagian di dalam kurung, dan hasilnya masih teks.
?? Tabel survei punya 250 baris dan 7 kolom pertanyaan. Setelah `melt` pada ketujuh kolom itu, berapa barisnya?
= 1.750
- 250
- 257
- 7
> Setiap jawaban jadi satu baris: 250 dikali 7.
?? Kapan bentuk memanjang lebih berguna daripada melebar?
= Saat datanya akan dikelompokkan dan dihitung
- Saat tabelnya akan dicetak untuk rapat
- Saat datanya diisi manual lewat formulir
- Saat jumlah kolomnya kurang dari tiga
> Memanjang untuk dihitung, melebar untuk ditampilkan.
?? Skala 1 sampai 5. Pertanyaan negatif dibalik dengan rumus apa?
= `6 - skor`
- `5 - skor`
- `skor * -1`
- `1 / skor`
> Skor 1 jadi 5 dan skor 5 jadi 1. Rumus umumnya: terendah ditambah tertinggi dikurangi skor.
?? `rolling(3).mean()` menghasilkan kosong di dua baris pertama. Artinya?
= Belum ada tiga periode untuk dirata-ratakan
- Datanya mengandung nilai negatif
- Kolomnya belum diurutkan
- Fungsinya gagal dan harus diulang sekali lagi
> Itu perilaku yang jujur. Kalau tetap ingin angka, isi `min_periods=1`, dan sebutkan di laporannya.
?? Sebelum membagikan catatan wawancara keluar ke tim lain, apa yang sebaiknya dilakukan?
= Menyensor telepon, email, dan identitas lain
- Mengubah semua hurufnya jadi kecil dan rapi
- Mengubah tabelnya jadi memanjang
- Menghapus kolom tanggalnya saja
> Data pribadi hanya dibagikan seperlunya. Regex bisa menyensor polanya sekaligus.
