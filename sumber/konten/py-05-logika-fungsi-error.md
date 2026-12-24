<!--
judul: Logika, fungsi, dan error
ringkas: List comprehension, set, membaca dan menulis file, menangani error, dan fungsi yang enak dipakai ulang.
-->
# Logika, fungsi, dan error

**Tujuan modul:** menulis kode yang lebih pendek tapi tetap terbaca, membuka file teks tanpa bantuan pandas, dan membuat program yang tidak mati hanya karena satu baris data rusak.

Semua contoh di sini memakai Python bawaan. Tidak ada library yang perlu dipasang.

## Menyaring list dalam satu baris

Di modul Dasar Python kamu menyaring list dengan `for`, `if`, dan `append`. Python punya bentuk ringkasnya, namanya *list comprehension*:

```python run
skor = [3.8, 2.4, 4.6, 3.1, 2.9, 4.0]

rendah = [s for s in skor if s < 3.5]
persen = [round(s / 5 * 100) for s in skor]

print(rendah)
print(persen)
```

Bacanya dari tengah: untuk setiap `s` di `skor`, kalau `s < 3.5`, ambil `s`. Bagian paling depan menentukan bentuk hasilnya, jadi di baris kedua setiap skor diubah jadi persen.

Dict bisa dibuat dengan cara yang sama:

```python run
headcount = {"Sales": 28, "IT": 23, "HR": 20, "Operasional": 53}

besar = {nama: n for nama, n in headcount.items() if n >= 25}
print(besar)
```

Kalau isinya sudah butuh dua `if` dan dua `for`, kembali ke bentuk panjang. Kode dibaca jauh lebih sering daripada ditulis.

## Mengurutkan dengan kunci

`sorted` mengurutkan apa saja asal kamu memberi tahu dasarnya lewat `key`:

```python run
karyawan = [
    {"nama": "Rina", "dept": "Sales", "skor": 3.1},
    {"nama": "Bagas", "dept": "IT", "skor": 4.4},
    {"nama": "Ayu", "dept": "Sales", "skor": 4.0},
]

urut = sorted(karyawan, key=lambda k: k["skor"], reverse=True)
print([k["nama"] for k in urut])
print(max(karyawan, key=lambda k: k["skor"])["nama"])
```

`lambda k: k["skor"]` adalah fungsi kecil tanpa nama. Artinya: untuk setiap orang, pakai skornya sebagai dasar urutan.

## Dua alat kecil: enumerate dan zip

```python run
for nomor, k in enumerate(urut, start=1):
    print(nomor, k["nama"], k["skor"])

bulan = ["Jan", "Feb", "Mar"]
masuk = [6, 5, 4]
for b, m in zip(bulan, masuk):
    print(b, "#" * m, m)
```

`enumerate` memberi nomor urut. `zip` menjalankan dua list berdampingan. Keduanya menggantikan kebiasaan menulis `range(len(...))` yang mudah salah hitung.

## Set: membandingkan dua daftar

Siapa yang ada di daftar gaji tapi tidak ada di daftar absen? Dengan `set`, pertanyaan seperti ini selesai satu baris.

```python run
gaji = {"KRY-01", "KRY-02", "KRY-03", "KRY-05"}
absen = {"KRY-01", "KRY-03", "KRY-04", "KRY-05"}

print("digaji tapi tidak absen :", gaji - absen)
print("absen tapi tidak digaji :", absen - gaji)
print("ada di keduanya         :", sorted(gaji & absen))
```

`set` otomatis membuang yang kembar, jadi `len(set(daftar))` juga cara tercepat menghitung nilai unik.

## Membaca dan menulis file

Kita buat dulu file kecil berisi absensi, lengkap dengan kesalahan yang biasa muncul di dunia nyata:

```python run
from pathlib import Path

isi = """id,tanggal,masuk,pulang
KRY-0003,2026-11-02,08:01,17:05
KRY-0004,2026-11-02,08:17,17:02
KRY-0005,2026-11-02,,17:00
KRY-0006,2026-11-02,7.55,17:01
KRY-0003,2026-11-03,08:00,19:30
KRY-0004,2026-11-03,08:40,17:00
"""
Path("absensi.csv").write_text(isi, encoding="utf-8")

with open("absensi.csv", encoding="utf-8") as f:
    baris = f.readlines()

print(len(baris), "baris")
print(baris[1].strip().split(","))
```

`with` menutup file otomatis setelah selesai, juga kalau terjadi error di tengahnya. `encoding="utf-8"` mencegah huruf aneh di Windows. Biasakan menulis keduanya.

Untuk CSV, modul bawaan `csv` lebih aman daripada `split(",")`, karena ia mengerti teks berisi koma seperti `"Jakarta, Selatan"`:

```python run
import csv

with open("absensi.csv", encoding="utf-8", newline="") as f:
    data = list(csv.DictReader(f))

print(len(data))
print(data[0])
```

Setiap baris jadi dict dengan nama kolom sebagai kuncinya.

## Menangani error

Kita ingin menghitung lama kerja tiap orang. Percobaan pertama langsung mati:

```python run galat
from datetime import datetime

def lama_kerja(masuk, pulang):
    a = datetime.strptime(masuk, "%H:%M")
    b = datetime.strptime(pulang, "%H:%M")
    return (b - a).seconds / 3600

for d in data:
    lama_kerja(d["masuk"], d["pulang"])
```

Pesannya jelas: teks kosong tidak bisa dibaca sebagai jam. Satu baris rusak menghentikan seluruh pekerjaan. `try` dan `except` membuat program mencatat masalahnya lalu lanjut:

```python run
def lama_kerja(masuk, pulang):
    a = datetime.strptime(masuk, "%H:%M")
    b = datetime.strptime(pulang, "%H:%M")
    return round((b - a).seconds / 3600, 2)

hasil, masalah = [], []
for d in data:
    try:
        jam = lama_kerja(d["masuk"], d["pulang"])
    except ValueError as e:
        masalah.append((d["id"], d["tanggal"], str(e)))
    else:
        hasil.append((d["id"], jam))

print("berhasil:", hasil)
for m in masalah:
    print("periksa :", m)
```

Empat baris terhitung, dua dilaporkan. Tiga aturan yang membuat `try` berguna, bukan berbahaya:

1. **Tangkap error yang kamu perkirakan**, di sini `ValueError`. `except:` tanpa nama menelan semuanya, termasuk salah ketikmu sendiri.
2. **Catat yang gagal.** Error yang ditangkap lalu didiamkan jauh lebih buruk daripada program yang berhenti.
3. **Isi `try` sesedikit mungkin**, supaya jelas baris mana yang bisa gagal.

| Bagian | Dijalankan kapan |
|---|---|
| `try` | selalu, sampai ada error |
| `except` | hanya kalau error yang disebut terjadi |
| `else` | hanya kalau tidak ada error |
| `finally` | selalu, berhasil atau gagal |

## Menolak lebih awal dengan raise

Kebalikan dari menangkap error adalah sengaja membuatnya. Kalau fungsimu diberi data yang mustahil, lebih baik ia menolak daripada menghasilkan angka yang salah.

```python run
def turnover(keluar, awal, akhir):
    """Persen karyawan yang keluar, dibagi rata-rata headcount."""
    if awal < 0 or akhir < 0 or keluar < 0:
        raise ValueError("jumlah orang tidak boleh negatif")
    rata = (awal + akhir) / 2
    if rata == 0:
        return 0.0
    return round(keluar / rata * 100, 1)

print(turnover(12, 32, 28))
print(turnover(0, 0, 0))
```

```python run galat
turnover(5, -10, 20)
```

## Fungsi yang enak dipakai

Nilai bawaan membuat fungsi pendek saat dipanggil, tapi tetap bisa disetel:

```python run
def ringkas(angka, desimal=1, satuan=""):
    """Kembalikan jumlah data, rata-rata, terkecil, dan terbesar."""
    if not angka:
        return 0, None, None, None
    rata = round(sum(angka) / len(angka), desimal)
    print(f"n={len(angka)}  rata-rata={rata}{satuan}")
    return len(angka), rata, min(angka), max(angka)

jam = [j for _, j in hasil]
n, rata, kecil, besar_ = ringkas(jam, desimal=2, satuan=" jam")
print(kecil, besar_)
```

- `desimal=1` adalah nilai bawaan. Kalau tidak disebut, itulah yang dipakai.
- Memanggil dengan nama, `satuan=" jam"`, membuat kodenya terbaca tanpa membuka fungsinya.
- Satu fungsi boleh mengembalikan beberapa nilai. Python membungkusnya jadi *tuple*, dan kamu bisa langsung membaginya ke beberapa nama.
- `_` dipakai untuk nilai yang sengaja diabaikan.

Satu jebakan terkenal: jangan memakai list atau dict sebagai nilai bawaan, misalnya `def tambah(x, daftar=[])`. List itu dibuat sekali saja, lalu dipakai bersama oleh semua pemanggilan. Tulis `daftar=None`, lalu buat list barunya di dalam fungsi.

## while dan break

`for` dipakai kalau jumlah putarannya diketahui. `while` dipakai kalau kamu mengulang sampai sesuatu tercapai. Contoh: berapa bulan sampai tabungan cukup untuk laptop?

```python run
tabungan, bulan_ke = 1_500_000, 0
while tabungan < 9_000_000:
    tabungan += 850_000
    bulan_ke += 1
    if bulan_ke > 60:
        print("terlalu lama, ubah rencananya")
        break

print(bulan_ke, "bulan, terkumpul", f"{tabungan:,}")
```

Selalu siapkan jalan keluar seperti `break` di atas. `while` yang syaratnya tidak pernah terpenuhi akan berputar tanpa henti.

## Modul bawaan yang layak dikenal

| Modul | Gunanya |
|---|---|
| `datetime` | tanggal, jam, dan selisihnya |
| `pathlib` | alamat file dan folder |
| `csv`, `json` | dua format data paling umum |
| `collections` | `Counter` untuk menghitung, `defaultdict` untuk mengelompokkan |
| `statistics` | rata-rata, median, simpangan baku tanpa pandas |
| `random` | mengambil contoh acak |

```python run
from collections import Counter
import json

alasan = ["Gaji", "Karier", "Gaji", "Beban kerja", "Gaji", "Karier"]
hitung = Counter(alasan)
print(hitung.most_common(2))

Path("alasan.json").write_text(json.dumps(hitung, indent=2), encoding="utf-8")
print(json.loads(Path("alasan.json").read_text(encoding="utf-8"))["Gaji"])
```

## Merangkai semuanya

Sekarang satu fungsi yang membaca file absensi, melewati baris rusak dengan catatan, dan menghitung keterlambatan per orang:

```python run
def periksa_absensi(alamat, batas="08:15"):
    """Kembalikan (telat per orang, daftar baris bermasalah)."""
    telat, rusak = Counter(), []
    with open(alamat, encoding="utf-8", newline="") as f:
        for no, d in enumerate(csv.DictReader(f), start=2):
            try:
                masuk = datetime.strptime(d["masuk"], "%H:%M")
            except ValueError:
                rusak.append(f"baris {no}: jam masuk '{d['masuk']}'")
                continue
            if masuk > datetime.strptime(batas, "%H:%M"):
                telat[d["id"]] += 1
    return telat, rusak

telat, rusak = periksa_absensi("absensi.csv")
print("telat:", dict(telat))
print("\n".join(rusak))
```

Nomor barisnya mulai dari 2 karena baris pertama berisi judul kolom. Jadi orang yang membaca laporanmu bisa langsung membuka Excel dan menuju baris itu.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| `FileNotFoundError` | file ada di folder lain | cetak `Path.cwd()` untuk melihat folder sekarang |
| Huruf jadi `Ã©` atau tanda tanya | encoding tidak sama | tambahkan `encoding="utf-8"` |
| `'NoneType' object is not ...` | fungsi lupa `return` | tambahkan `return` |
| Hasil fungsi berubah setiap dipanggil | list sebagai nilai bawaan | pakai `None`, buat list di dalam |
| Program "berhasil" tapi datanya kurang | `except` menelan error diam-diam | catat dan laporkan yang gagal |

## Latihan PY-05

:::soal 5.1 python
Dari dict `gaji = {"Rina": 7.5, "Bagas": 12.0, "Ayu": 9.2, "Wahyu": 6.8}` (dalam juta), buat list nama yang gajinya di atas 8 juta, urut dari gaji terbesar. Pakai satu baris saja.
---
gaji = {"Rina": 7.5, "Bagas": 12.0, "Ayu": 9.2, "Wahyu": 6.8}
print([n for n, g in sorted(gaji.items(), key=lambda x: x[1], reverse=True) if g > 8])
:::

:::soal 5.2 python
Tulis fungsi `ke_angka(teks)` yang mengubah `"Rp 8.500.000"`, `"8500000"`, dan `" 8.500.000 "` jadi `8500000`, tapi mengembalikan `None` untuk teks yang tidak punya angka seperti `"belum ada"`. Uji dengan keempatnya.
---
def ke_angka(teks):
    digit = "".join(h for h in teks if h.isdigit())
    return int(digit) if digit else None

for t in ["Rp 8.500.000", "8500000", " 8.500.000 ", "belum ada"]:
    print(repr(t), ke_angka(t))
:::

:::soal 5.3 python
Dari `data` absensi di atas, siapa yang bekerja lebih dari 9 jam? Pakai `lama_kerja`, dan lewati baris yang jamnya rusak dengan `try`.
---
for d in data:
    try:
        jam = lama_kerja(d["masuk"], d["pulang"])
    except ValueError:
        continue
    if jam > 9:
        print(d["id"], d["tanggal"], jam)
:::

:::soal 5.4 python
Dua kiriman daftar peserta pelatihan tidak sama: `minggu_lalu = ["Rina", "Bagas", "Ayu"]` dan `sekarang = ["Bagas", "Ayu", "Wahyu", "Ayu"]`. Cetak siapa yang batal, siapa yang baru, dan nama yang tercatat dua kali.
---
minggu_lalu = ["Rina", "Bagas", "Ayu"]
sekarang = ["Bagas", "Ayu", "Wahyu", "Ayu"]
print("batal :", set(minggu_lalu) - set(sekarang))
print("baru  :", set(sekarang) - set(minggu_lalu))
print("dobel :", [n for n, x in Counter(sekarang).items() if x > 1])
:::
===KUIS===
?? Apa isi `[x * 2 for x in [1, 2, 3, 4] if x % 2 == 0]`?
= `[4, 8]`
- `[2, 4, 6, 8]`
- `[2, 4]`
- `[1, 4, 3, 8]`
> Saring dulu yang genap, yaitu 2 dan 4, lalu masing-masing dikali 2.
?? Kenapa `except:` tanpa nama error sebaiknya dihindari?
= Ia menelan semua error, termasuk kesalahan yang tidak kamu duga
- Ia membuat program berjalan lebih lambat
- Ia hanya bekerja di dalam fungsi
- Ia sudah tidak dikenali lagi oleh Python versi baru di Windows
> Salah ketik nama variabel pun ikut tertangkap, dan kamu tidak akan pernah tahu. Sebut error yang kamu perkirakan.
?? Kapan blok `else` pada `try` dijalankan?
= Kalau tidak ada error di blok `try`
- Kalau error yang terjadi tidak dikenali
- Selalu, setelah `except` selesai
- Kalau blok `finally` tidak ditulis
> `else` tempat yang tepat untuk pekerjaan lanjutan yang hanya masuk akal kalau `try` berhasil.
?? Cara tercepat mengetahui siapa yang ada di daftar A tapi tidak ada di daftar B?
= `set(A) - set(B)`
- `set(A) & set(B)`
- `A.remove(B)`
- `sorted(A) - sorted(B)`
> Pengurangan set menyisakan anggota yang hanya ada di sebelah kiri. `&` menghasilkan yang ada di keduanya.
?? Apa gunanya `with open(...) as f`?
= File ditutup otomatis, juga kalau terjadi error
- File dibuka lebih cepat karena disimpan di memori
- File tidak bisa diubah oleh program lain
- File dibuat otomatis kalau belum ada
> Tanpa `with`, kamu harus ingat memanggil `f.close()` di semua jalan keluar, dan biasanya ada yang terlewat.
?? Fungsi `def tambah(x, daftar=[])` menghasilkan list yang terus memanjang setiap dipanggil. Kenapa?
= List bawaannya dibuat sekali dan dipakai bersama semua pemanggilan
- `append` tidak boleh dipakai di dalam fungsi
- Nama `daftar` sudah dipakai Python
- Fungsi tanpa `return` selalu menyimpan hasil pemanggilan sebelumnya
> Pakai `daftar=None`, lalu tulis `daftar = [] if daftar is None else daftar` di dalamnya.
?? Data berisi `Jakarta, Selatan` di satu kolom. Kenapa `split(",")` bermasalah?
= Koma di dalam teks ikut dianggap pemisah kolom
- `split` hanya bisa memisah berdasarkan spasi
- Tanda kutip membuat file tidak bisa dibuka
- `split` membuang semua huruf besar
> Modul `csv` mengerti teks yang diapit kutip, jadi koma di dalamnya tidak memecah kolom.
?? Fungsi menghitung rata-rata menerima jumlah orang negatif. Sikap yang paling tepat?
= Menolak dengan `raise ValueError` dan pesan yang jelas
- Mengubahnya jadi positif tanpa memberi tahu
- Mengembalikan 0 supaya programnya tetap jalan sampai akhir
- Mencetak peringatan lalu tetap menghitung
> Angka yang mustahil berarti ada yang salah di hulu. Berhenti lebih awal lebih murah daripada laporan yang salah.
?? `for no, d in enumerate(data, start=2)` memberi apa?
= Nomor mulai dari 2 beserta isinya
- Dua data sekaligus setiap putaran
- Data mulai dari baris kedua
- Nomor genap saja
> `start` hanya mengubah nomor pertamanya. Semua data tetap dilalui.
?? Program memproses 1.000 baris, 40 di antaranya rusak. Laporan yang paling berguna?
= 960 berhasil, 40 gagal, beserta nomor barisnya
- Selesai tanpa error
- Ada beberapa baris yang tidak bisa dibaca
- Program berhenti di baris rusak pertama
> Pembaca perlu tahu berapa yang hilang dan di mana mencarinya.
