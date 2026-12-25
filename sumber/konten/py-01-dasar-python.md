<!--
judul: PY-01 Dasar Python
ringkas: Variabel, list, dict, if, for, dan fungsi: bekal Python secukupnya untuk mengolah data.
-->
# Dasar Python secukupnya

**Tujuan modul:** menjalankan Python tanpa memasang apa pun, dan menguasai enam hal yang benar-benar dipakai saat mengolah data: variabel, tipe data, list, dict, if dan for, serta fungsi.

Kamu tidak perlu jadi programmer. Untuk analisis data, sebagian besar pekerjaan berat dikerjakan oleh library bernama pandas (PY-02). Modul ini memberi bekal supaya kode pandas terbaca, bukan sekadar disalin.

## 1. Tempat menulis kode

Pakai **Google Colab**: gratis, berjalan di browser, cukup dengan akun Google.

1. Unduh [notebook Python Beginner](latihan/python-1-beginner.ipynb). Isinya semua contoh kode di level ini. Tiap level punya notebook sendiri di halaman [Unduhan](unduhan.html).
2. Buka [colab.research.google.com](https://colab.research.google.com), pilih **Upload**, lalu masukkan file itu.
3. Klik sebuah kotak kode (namanya **sel**) lalu tekan `Shift + Enter` untuk menjalankannya.

Jalankan sel dari atas ke bawah. Sel di bawah sering memakai hasil sel di atasnya. Kalau urutannya sudah kacau, pilih **Runtime > Restart session and run all**.

Di halaman ini, kotak kode diikuti hasilnya, seperti di notebook.

## 2. Variabel: memberi nama pada nilai

```python run
departemen = "Sales"
headcount = 28
rata_engagement = 3.44

print(departemen, headcount, rata_engagement)
```

Tanda `=` di sini berarti *simpan*, bukan *sama dengan*. Nilai di kanan disimpan dengan nama di kiri. Nama variabel tidak boleh memakai spasi, jadi gunakan garis bawah.

| Tipe | Isinya | Contoh |
|---|---|---|
| `str` | teks, diapit kutip | `"Sales"` |
| `int` | bilangan bulat | `28` |
| `float` | bilangan desimal, pakai titik | `3.44` |
| `bool` | benar atau salah | `True`, `False` |

Tipe menentukan apa yang terjadi. Ini jebakan yang sama dengan "angka tersimpan sebagai teks" di Excel:

```python run
print(28 + 2)
print("28" + "2")
```

Yang kedua menempelkan teks. Untuk mengubah teks jadi angka, pakai `int("28")` atau `float("3.44")`.

### Menyisipkan nilai ke kalimat

Huruf `f` di depan kutip membuat isi kurung kurawal dihitung dulu:

```python run
keluar = 12
awal = 32
akhir = 28
turnover = keluar / ((awal + akhir) / 2) * 100

print(f"Turnover {departemen} tahun 2026: {turnover:.1f}%")
print(f"Gaji tertinggi: Rp {42750000:,}")
```

`:.1f` artinya satu angka desimal, dan `:,` menambahkan pemisah ribuan.

## 3. List: deretan nilai

{{gambar:py_list}}

```python run
dept = ["Sales", "IT", "HR", "Keuangan", "Marketing"]

print(dept[0])
print(dept[-1])
print(dept[1:3])
print(len(dept))
```

List bisa ditambah dengan `append`, dan angka di dalamnya bisa langsung diringkas:

```python run
dept.append("Operasional")
absen = [1, 4, 2, 0, 3]

print(len(dept))
print(sum(absen) / len(absen), max(absen), sorted(absen))
```

## 4. Dict: pasangan nama dan nilai

Kalau list dipanggil dengan nomor, dict dipanggil dengan nama. Bayangkan tabel dua kolom: kodenya di kiri, artinya di kanan.

```python run
baku = {
    "Mkt": "Marketing",
    "Finance": "Keuangan",
    "Human Resources": "HR",
}

print(baku["Mkt"])
print(baku.get("Sales", "Sales"))
```

`baku["Sales"]` akan error karena kuncinya tidak ada. `get` lebih aman: kalau tidak ketemu, yang dipakai nilai kedua.

## 5. if dan for

`if` menjalankan kode hanya kalau syaratnya terpenuhi. Perhatikan titik dua di akhir baris dan **isi yang menjorok ke dalam**. Di Python, jarak menjorok itu bagian dari aturan, bukan hiasan.

```python run
gaji = 9_500_000

if gaji >= 15_000_000:
    kategori = "Tinggi"
elif gaji >= 8_000_000:
    kategori = "Menengah"
else:
    kategori = "Standar"

print(kategori)
```

Garis bawah di `9_500_000` hanya membantu mata membaca nolnya. Python mengabaikannya.

`for` mengulang kode untuk setiap isi list:

{{gambar:py_loop}}

```python run
total = 0
for g in [5, 7, 6]:
    total = total + g
print(total)
```

Contoh yang lebih berguna, menggabungkan `for` dan `if`:

```python run
turnover_dept = {"Sales": 40.0, "Marketing": 15.4, "Keuangan": 10.0, "IT": 4.9}

for nama, persen in turnover_dept.items():
    if persen > 14.5:
        print(f"{nama} di atas rata-rata perusahaan ({persen}%)")
```

## 6. Fungsi: resep yang bisa dipakai ulang

```python run
def hitung_turnover(keluar, awal, akhir):
    """Turnover dalam persen, satu desimal."""
    rata = (awal + akhir) / 2
    return round(keluar / rata * 100, 1)

print(hitung_turnover(12, 32, 28))
print(hitung_turnover(5, 31, 34))
```

- `def` memulai fungsi, diikuti nama dan **parameter** di dalam kurung.
- `return` menentukan hasil yang dikembalikan. Tanpa `return`, hasilnya `None`.

Kalau kamu menyalin blok kode yang sama untuk ketiga kalinya, itu tanda untuk membuat fungsi.

## Mengolah teks

Teks punya banyak perintah bawaan. Yang di bawah ini mencakup hampir semua kebutuhan membersihkan data:

```python run
nama = "  budi SANTOSO "

print(nama.strip())            # buang spasi di ujung
print(nama.strip().title())    # huruf besar di awal kata
print("SQL, Excel".split(", "))
print("Rp 8.500.000".replace("Rp ", "").replace(".", ""))
print("santoso" in nama.lower())
```

Perintah teks tidak mengubah aslinya. Hasilnya harus disimpan lagi: `nama = nama.strip()`.

Potongan teks diambil dengan kurung siku, seperti list:

```python run
kode = "KRY-0226"
print(kode[:3], kode[4:], int(kode[4:]))
```

## Angka dan pembulatan

```python run
print(17 / 5, 17 // 5, 17 % 5)
print(round(2.5), round(3.5), round(10 / 3, 2))
print(0.1 + 0.2)
```

Tiga hal yang mengejutkan pemula:

- `//` membuang pecahan dan `%` memberi sisa bagi. Berguna untuk "berapa kardus penuh, dan sisanya berapa".
- `round(2.5)` menghasilkan 2, bukan 3. Python membulatkan angka yang tepat di tengah ke bilangan genap terdekat.
- `0.1 + 0.2` tidak persis 0,3. Untuk uang, hitung dalam rupiah bulat, dan bulatkan hanya saat ditampilkan.

## List berisi dict: tabel kecil

Inilah bentuk data yang paling sering kamu temui sebelum memakai pandas. Setiap dict adalah satu baris:

```python run
tim = [
    {"nama": "Rina", "dept": "Sales", "skor": 3.1},
    {"nama": "Bagas", "dept": "IT", "skor": 4.4},
    {"nama": "Ayu", "dept": "Sales", "skor": 4.0},
]

total = {}
for orang in tim:
    d = orang["dept"]
    total[d] = total.get(d, 0) + 1
print(total)

sales = [o["skor"] for o in tim if o["dept"] == "Sales"]
print(round(sum(sales) / len(sales), 2))
```

Baris `total.get(d, 0) + 1` layak dihafal. Artinya: ambil hitungan sebelumnya, atau 0 kalau belum ada, lalu tambah satu. Itu `COUNTIFS` buatan sendiri. Baris terakhir memakai bentuk ringkas yang dibahas di modul berikutnya.

## 7. Membaca pesan error

Pesan error Python terlihat panjang, tapi biasanya cukup baca **baris terakhir**.

```python run galat
print(headcont)
```

`NameError` berarti nama itu belum dikenal. Di sini salah ketik: seharusnya `headcount`.

| Error | Artinya | Periksa |
|---|---|---|
| `NameError` | nama tidak dikenal | salah ketik, atau sel sebelumnya belum dijalankan |
| `SyntaxError` | tata tulis salah | kurung, kutip, atau titik dua yang kurang |
| `IndentationError` | jarak menjorok tidak rapi | spasi di awal baris |
| `TypeError` | tipenya tidak cocok | teks dicampur angka, misalnya `"28" + 2` |
| `KeyError` | kunci dict atau kolom tidak ada | ejaan dan huruf besar-kecil |

## 8. Latihan PY-01

Kerjakan di Colab. Jawabannya ada di [Kunci jawaban](kunci-jawaban.html).

:::soal P1.1 python
Buat variabel `diterima = 26` dan `ditolak = 7`. Hitung offer acceptance rate (diterima dibagi jumlah keduanya) dan cetak sebagai kalimat dengan satu desimal. Cocokkan dengan jawaban R.3.
---
diterima = 26
ditolak = 7
rate = diterima / (diterima + ditolak) * 100
print(f"Offer acceptance rate: {rate:.1f}%")
:::

:::soal P1.2 python
Dari list `skor = [3.8, 2.4, 4.6, 3.1, 2.9, 4.0]`, buat list baru `rendah` yang isinya hanya skor di bawah 3.5. Pakai `for`, `if`, dan `append`.
---
skor = [3.8, 2.4, 4.6, 3.1, 2.9, 4.0]
rendah = []
for s in skor:
    if s < 3.5:
        rendah.append(s)
print(rendah)
:::

:::soal P1.3 python
Tulis fungsi `kategori_enps(skor)` yang mengembalikan `"promoter"` untuk 9 dan 10, `"passive"` untuk 7 dan 8, dan `"detractor"` untuk sisanya. Coba dengan 10, 7, dan 3.
---
def kategori_enps(skor):
    if skor >= 9:
        return "promoter"
    elif skor >= 7:
        return "passive"
    else:
        return "detractor"

for s in [10, 7, 3]:
    print(s, kategori_enps(s))
:::

:::soal P1.4 python
Dari `daftar = ["  rina S ", "BAGAS p", "Rina s"]`, rapikan setiap nama jadi huruf besar di awal kata tanpa spasi berlebih, lalu hitung berapa nama yang berbeda. Petunjuk: `set`.
---
daftar = ["  rina S ", "BAGAS p", "Rina s"]
rapi = []
for n in daftar:
    rapi.append(n.strip().title())
print(rapi)
print(len(set(rapi)), "nama berbeda")
:::

Lanjut ke **[PY-02 Mengenal pandas](py-02-pandas.html)**.
