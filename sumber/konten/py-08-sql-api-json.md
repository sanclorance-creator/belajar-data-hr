<!--
judul: SQL, API, dan JSON dari Python
ringkas: Mengambil data langsung dari database dan dari internet, lalu meratakannya jadi tabel.
-->
# SQL, API, dan JSON dari Python

**Tujuan modul:** berhenti mengunduh file satu per satu. Kamu akan menarik data langsung dari database dan dari API, menangani kegagalan jaringan, dan mengubah JSON yang bersarang jadi tabel.

## Menjalankan SQL dari Python

Database `kantor.db` yang kamu pakai di jalur SQL bisa dibuka dari Python tanpa memasang apa pun:

```python run
import sqlite3
import pandas as pd

con = sqlite3.connect("kantor.db")

q = """
SELECT departemen, COUNT(*) AS aktif, ROUND(AVG(skor_engagement), 2) AS engagement
FROM karyawan
WHERE status = 'Aktif'
GROUP BY departemen
ORDER BY aktif DESC
"""
pd.read_sql(q, con)
```

Pembagian kerjanya enak: SQL menyaring dan meringkas di tempat datanya berada, pandas melanjutkan untuk statistik dan grafik. Jangan `SELECT *` satu juta baris lalu menyaringnya di pandas.

Untuk PostgreSQL atau MySQL, yang berubah hanya cara menyambungnya. pandas memakai SQLAlchemy:

```python
from sqlalchemy import create_engine
import os

mesin = create_engine(os.environ["DATABASE_URL"])
df = pd.read_sql(q, mesin)
```

## Menyisipkan nilai dengan aman

Nama departemennya datang dari pengguna. Jangan menempelkannya dengan f-string:

```python run
masukan = "Sales' OR '1'='1"
buruk = f"SELECT COUNT(*) FROM karyawan WHERE departemen = '{masukan}'"
print(buruk)
print("jumlah baris:", con.execute(buruk).fetchone()[0])
```

Tanda kutip di masukan itu mengubah arti query, dan semua karyawan ikut terbaca. Serangan ini bernama *SQL injection*. Obatnya memakai tanda tanya, dan nilainya diserahkan terpisah:

```python run
baik = "SELECT COUNT(*) FROM karyawan WHERE departemen = ?"
print(con.execute(baik, [masukan]).fetchone()[0])
print(con.execute(baik, ["Sales"]).fetchone()[0])
```

Sekarang masukan itu dianggap teks biasa, dan tidak ada departemen bernama aneh seperti itu. Kebiasaan ini juga menyelamatkanmu dari nama yang memang mengandung kutip, seperti O'Neil.

## Menyimpan hasil ke database

```python run
ringkas = pd.read_sql("""
    SELECT strftime('%Y', tanggal_keluar) AS tahun, COUNT(*) AS keluar
    FROM karyawan WHERE tanggal_keluar IS NOT NULL GROUP BY tahun""", con)

ringkas.to_sql("ringkasan_keluar", con, if_exists="replace", index=False)
cek = "SELECT * FROM ringkasan_keluar ORDER BY tahun DESC LIMIT 2"
print(con.execute(cek).fetchall())
```

`if_exists` menentukan nasib tabel lama: `"fail"` menolak, `"replace"` mengganti, `"append"` menambah di belakang. Untuk skrip harian, `"append"` tanpa pemeriksaan akan membuat data dobel saat skripnya terpaksa dijalankan ulang.

## Apa itu API

API adalah alamat web yang dibuat untuk program, bukan untuk mata manusia. Kamu meminta sebuah alamat, dan yang datang bukan halaman, melainkan data. Kurs mata uang, cuaca, data BPS, isi Google Sheets, semuanya punya API.

Situs ini menyediakan API kecil untuk latihan:

```python run
import requests

ALAMAT = "https://sanclorance-creator.github.io/belajar-data-hr/latihan/api/"

r = requests.get(ALAMAT + "karyawan-1.json", timeout=20)
print(r.status_code)
print(r.headers["Content-Type"])

isi = r.json()
print(isi.keys())
print(isi["halaman"], "dari", isi["total_halaman"], "| total", isi["total_data"])
print(isi["data"][0])
```

`requests.get` meminta datanya, dan `r.json()` mengubah jawabannya jadi dict dan list Python. `timeout=20` membuat program menyerah setelah 20 detik. Tanpa itu, skrip yang dijadwalkan bisa menggantung semalaman.

Angka `status_code` memberi tahu nasib permintaanmu:

| Kode | Artinya | Yang kamu lakukan |
|---|---|---|
| 200 | berhasil | lanjut |
| 401, 403 | tidak punya izin | periksa kunci API |
| 404 | alamatnya tidak ada | periksa ejaannya |
| 429 | terlalu sering meminta | tunggu, lalu coba lagi |
| 500, 503 | servernya bermasalah | coba lagi beberapa saat kemudian |

## Mengambil semua halaman

Hampir semua API memecah jawabannya. Di sini 179 orang dibagi jadi empat halaman, dan setiap jawaban menyebut halaman berikutnya:

```python run
def ambil_semua(alamat, mulai):
    semua, berikut = [], mulai
    while berikut:
        r = requests.get(alamat + berikut, timeout=20)
        r.raise_for_status()
        isi = r.json()
        semua += isi["data"]
        berikut = isi["berikutnya"]
    if len(semua) != isi["total_data"]:
        raise RuntimeError(f"dapat {len(semua)}, seharusnya {isi['total_data']}")
    return pd.DataFrame(semua)

orang = ambil_semua(ALAMAT, "karyawan-1.json")
print(orang.shape)
orang.head(3)
```

Dua baris yang paling berharga di sini bukan yang mengambil data, melainkan yang memeriksanya. `raise_for_status()` menghentikan program kalau kodenya bukan 200. Pembandingan jumlah di akhir memastikan tidak ada halaman yang terlewat diam-diam.

Lihat apa yang terjadi kalau alamatnya salah:

```python run galat
r = requests.get(ALAMAT + "karyawan-99.json", timeout=20)
r.raise_for_status()
```

## Mencoba lagi dengan sabar

Jaringan kadang putus. Program yang baik mencoba lagi beberapa kali dengan jeda yang makin panjang, lalu menyerah dengan pesan yang jelas:

```python run
import time

def minta(url, coba=4):
    for ke in range(1, coba + 1):
        try:
            r = requests.get(url, timeout=20)
            if r.status_code in (429, 500, 502, 503):
                raise requests.HTTPError(f"kode {r.status_code}")
            r.raise_for_status()
            return r.json()
        except (requests.ConnectionError, requests.Timeout, requests.HTTPError) as e:
            tetap = isinstance(e, requests.HTTPError) and "404" in str(e)
            if tetap or ke == coba:
                raise
            time.sleep(2 ** ke)      # 2, 4, 8 detik

print(len(minta(ALAMAT + "karyawan-4.json")["data"]), "orang di halaman terakhir")
```

Kode 404 tidak dicoba ulang, karena alamat yang salah tidak akan jadi benar walaupun ditunggu.

## JSON yang bersarang

Data dari API jarang serapi tabel. Lihat satu pelamar:

```python run
import json

pelamar = minta(ALAMAT + "pelamar.json")["pelamar"]
print(json.dumps(pelamar[0], indent=2, ensure_ascii=False))
```

Ada dict di dalam dict (`posisi`), dan list di dalam dict (`tes`). `json_normalize` meratakan dict dengan nama bertitik:

```python run
rata = pd.json_normalize(pelamar)
rata[["id", "posisi.nama", "posisi.departemen",
      "sumber", "offer.tanggal", "offer.status"]].head(4)
```

Untuk list di dalamnya, sebutkan lewat `record_path`, dan bawa kolom induknya lewat `meta`:

```python run
tes = pd.json_normalize(pelamar, record_path="tes",
                        meta=["id", ["posisi", "departemen"]])
print(len(tes), "baris dari", len(pelamar), "pelamar")

(tes.pivot(index="id", columns="jenis", values="skor")
    .head(4))
```

Polanya sama dengan merancang tabel di SQL: satu orang punya banyak tes, jadi tes adalah tabelnya sendiri dengan `id` sebagai penghubung.

## Simpan yang mentah dulu

Kebiasaan yang akan kamu syukuri suatu hari nanti: simpan jawaban asli dari API sebelum diolah.

```python run
from pathlib import Path

folder = Path("mentah")
folder.mkdir(exist_ok=True)
tujuan = folder / "pelamar-2026-12-01.json"
tujuan.write_text(json.dumps(pelamar, ensure_ascii=False), encoding="utf-8")
print(tujuan, tujuan.stat().st_size, "byte")
```

Kalau besok kamu menemukan kesalahan di langkah pembersihan, kamu tidak perlu meminta ulang datanya. Data dari API juga bisa berubah, dan salinan mentah adalah satu-satunya bukti isinya hari itu.

## Kunci API dan sopan santun

Banyak API meminta kunci. Kunci adalah kata sandi. **Jangan pernah menulisnya di dalam kode**, karena kode biasanya berakhir di GitHub.

```python
import os
kunci = os.environ["API_KEY"]
r = requests.get(url, headers={"Authorization": f"Bearer {kunci}"}, timeout=20)
```

Di Colab, simpan di menu bergambar kunci (Secrets), lalu ambil dengan `userdata.get("API_KEY")`.

Aturan mainnya sederhana. Baca syarat pemakaiannya. Beri jeda antar permintaan. Jangan mengambil data pribadi orang tanpa dasar yang sah, walaupun datanya bisa dibuka. Kalau sebuah situs melarang pengambilan otomatis, cari sumber lain.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| `JSONDecodeError` | jawabannya halaman error, bukan JSON | periksa `status_code` dulu |
| Data hanya 50 atau 100 baris | baru mengambil halaman pertama | ikuti halaman berikutnya |
| `KeyError` pada sebagian data | ada kunci yang tidak selalu muncul | `d.get("offer")` |
| `database is locked` | file sedang ditulis program lain | tutup DB Browser, atau `con.close()` |
| Kunci API ikut terunggah | ditulis di dalam kode | ganti kuncinya sekarang juga, lalu pakai variabel lingkungan |

## Latihan PY-08

:::soal 8.1 python
Tulis fungsi `karyawan_di(kota)` yang mengembalikan DataFrame berisi `nama` dan `departemen` karyawan aktif di kota itu, diambil dari `kantor.db` dengan cara yang aman. Coba untuk Medan, lalu cetak jumlahnya.
---
def karyawan_di(kota):
    return pd.read_sql("SELECT nama, departemen FROM karyawan WHERE status = 'Aktif' AND kota = ? ORDER BY nama",
                       con, params=[kota])

medan = karyawan_di("Medan")
print(len(medan))
medan.head(3)
:::

:::soal 8.2 python
Dari `orang` yang diambil lewat API, hitung jumlah karyawan per departemen, lalu cocokkan dengan hasil SQL di awal modul. Cetak `True` kalau semuanya sama.
---
dari_api = orang["departemen"].value_counts().sort_index()
dari_sql = pd.read_sql("SELECT departemen, COUNT(*) AS n FROM karyawan WHERE status = 'Aktif' GROUP BY departemen ORDER BY departemen",
                       con, index_col="departemen")["n"]
print((dari_api == dari_sql).all())
:::

:::soal 8.3 python
Dari `pelamar`, buat tabel berisi `id`, departemen, skor psikotes, skor wawancara, dan status offer (`belum ada` kalau kosong). Berapa rata-rata skor wawancara mereka yang diterima?
---
skor = tes.pivot(index="id", columns="jenis", values="skor").reset_index()
info = rata[["id", "posisi.departemen", "offer.status"]].rename(
    columns={"posisi.departemen": "departemen", "offer.status": "offer"})
lengkap = info.merge(skor, on="id")
lengkap["offer"] = lengkap["offer"].fillna("belum ada")
print(lengkap.groupby("offer")["wawancara"].agg(["count", "mean"]).round(2))
:::
===KUIS===
?? Kenapa nilai dari pengguna tidak boleh ditempel ke query dengan f-string?
= Isinya bisa mengubah arti query
- f-string lebih lambat daripada tanda tanya
- pandas tidak mengenali f-string
- Hasilnya selalu berupa teks
> Itulah *SQL injection*. Serahkan nilainya terpisah lewat `?` dan daftar parameter.
?? API menjawab dengan kode 429. Apa yang sebaiknya dilakukan?
= Menunggu sebentar, lalu mencoba lagi dengan jeda lebih panjang
- Langsung mengulang sepuluh kali tanpa jeda sampai salah satunya berhasil
- Mengganti alamatnya
- Menganggap datanya memang kosong
> 429 berarti terlalu sering meminta. Jeda yang makin panjang memberi server waktu.
?? Kenapa `timeout` perlu disebutkan?
= Supaya program tidak menunggu tanpa batas
- Supaya datanya datang lebih cepat dari biasanya
- Supaya servernya tidak menolak
- Supaya jawabannya berbentuk JSON
> Tanpa batas waktu, skrip terjadwal bisa menggantung sampai ada yang mematikannya.
?? Hasil dari API persis 100 baris. Apa yang perlu dicurigai?
= Baru halaman pertama yang terambil
- Datanya memang selalu kelipatan 100
- Koneksinya terputus
- JSON-nya rusak
> Angka bulat adalah tanda khas batas per halaman. Periksa jumlah total dan halaman berikutnya.
?? Apa gunanya `raise_for_status()`?
= Menghentikan program dengan jelas kalau permintaannya gagal
- Mengulang permintaan secara otomatis
- Mengubah jawaban jadi DataFrame
- Menyembunyikan kode error supaya pengguna tidak merasa khawatir
> Lebih baik berhenti di sini daripada mengolah halaman error sebagai data.
?? Di mana kunci API sebaiknya disimpan?
= Di variabel lingkungan atau penyimpanan rahasia
- Di baris pertama skrip supaya mudah dicari
- Di README repositori
- Di nama file datanya
> Kode sering berakhir di GitHub. Kunci yang terlanjur terunggah harus segera diganti.
?? `json_normalize(pelamar, record_path="tes", meta=["id"])` menghasilkan apa?
= Satu baris untuk setiap tes, dengan id pelamarnya
- Satu baris untuk setiap pelamar
- Satu kolom untuk setiap pelamar
- Hanya tes yang nilainya tertinggi dari tiap pelamar
> `record_path` membuka list di dalamnya, `meta` membawa kolom dari induknya.
?? Skrip harian memakai `to_sql(..., if_exists="append")` lalu dijalankan dua kali. Risikonya?
= Datanya tercatat dobel
- Tabelnya terhapus
- Databasenya terkunci selamanya
- Nama kolomnya berubah
> Hapus dulu data periode itu, atau pakai kunci unik, supaya menjalankan ulang tetap aman.
?? Kenapa jawaban mentah dari API sebaiknya disimpan dulu?
= Supaya bisa diolah ulang tanpa meminta lagi
- Supaya ukuran datanya lebih kecil
- Supaya API-nya tidak perlu kunci
- Supaya pandas membacanya jauh lebih cepat
> Data di sumbernya bisa berubah atau hilang. Salinan mentah membuat pekerjaanmu bisa diperiksa.
?? Datanya sejuta baris di database, kamu butuh rata-rata per kota. Cara yang paling efisien?
= Meringkas dengan SQL, lalu mengambil hasilnya ke pandas
- Mengambil semua baris dengan `SELECT *`, lalu `groupby`
- Mengunduhnya jadi CSV lewat browser
- Mengambil 1.000 baris pertama sebagai perwakilan
> Biarkan database mengerjakan bagian beratnya. Yang dikirim lewat jaringan cukup beberapa baris.
