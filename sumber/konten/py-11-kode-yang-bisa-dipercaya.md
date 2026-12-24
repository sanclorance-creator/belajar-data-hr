<!--
judul: Kode yang bisa dipercaya
ringkas: Menata proyek, memisahkan lingkungan Python, menulis tes otomatis, dan menyimpan riwayat kerja dengan Git.
-->
# Kode yang bisa dipercaya

**Tujuan modul:** membuat kode yang masih bisa kamu jalankan enam bulan lagi, yang bisa dilanjutkan orang lain, dan yang memberi tahu kamu begitu ada rumus yang rusak.

Modul ini dikerjakan di laptop, bukan di Colab. Pasang Python, VS Code, dan Git lebih dulu dari [halaman unduhan](unduhan.html).

## Kapan notebook tidak cukup lagi

Notebook bagus untuk menjelajah data. Ia mulai menyulitkan ketika:

- sel dijalankan tidak berurutan, lalu hasilnya tidak bisa diulang,
- rumus yang sama tersalin di lima notebook dan satu di antaranya beda,
- orang lain perlu menjalankannya setiap minggu.

Polanya: jelajahi di notebook, lalu pindahkan rumus yang sudah pasti ke file `.py`. Notebook tinggal mengimpornya.

## Susunan folder

```
laporan-sdm/
    README.md            apa ini, dan cara menjalankannya
    requirements.txt     library yang dibutuhkan
    .gitignore           yang tidak boleh ikut ke Git
    sdm.py               rumus dan fungsi
    laporan.py           skrip yang dijalankan
    tests/
        test_sdm.py      tes untuk sdm.py
    data/
        mentah/          asli dari sumbernya, tidak pernah diubah
        bersih/          hasil olahan, boleh dihapus kapan saja
```

Satu aturan yang paling berharga: **folder `mentah` hanya dibaca.** Semua perubahan ditulis ke `bersih`. Selama aturan itu dijaga, kamu selalu bisa mengulang dari nol.

## Satu proyek, satu lingkungan

Proyek A butuh pandas versi 2, proyek B butuh versi 3. Kalau semuanya dipasang di satu tempat, memperbaiki yang satu merusak yang lain. *Virtual environment* memberi tiap proyek laci sendiri. Jalankan di Command Prompt, di dalam folder proyeknya:

```
py -m venv .venv
.venv\Scripts\activate.bat
pip install pandas openpyxl pytest
pip freeze > requirements.txt
```

Tanda `(.venv)` muncul di awal baris kalau lingkungannya aktif. `requirements.txt` mencatat semua versi yang terpasang, sehingga di komputer lain cukup:

```
py -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

Di VS Code, tekan `Ctrl+Shift+P`, pilih **Python: Select Interpreter**, lalu pilih yang berada di folder `.venv`.

## Fungsi yang mudah dites

Fungsi yang baik menerima semua yang ia butuhkan lewat parameter, lalu mengembalikan hasil. Ia tidak membaca file, tidak mencetak, dan tidak mengubah apa pun di luar dirinya.

```python run
def turnover(keluar: int, awal: int, akhir: int) -> float:
    """Persen karyawan keluar dibagi rata-rata headcount.

    >>> turnover(12, 32, 28)
    40.0
    """
    if min(keluar, awal, akhir) < 0:
        raise ValueError("jumlah orang tidak boleh negatif")
    rata = (awal + akhir) / 2
    return round(keluar / rata * 100, 1) if rata else 0.0


def kategori_enps(skor: int) -> str:
    if skor >= 9:
        return "promoter"
    if skor >= 7:
        return "passive"
    return "detractor"


print(turnover(12, 32, 28), kategori_enps(7))
```

`keluar: int` dan `-> float` adalah *type hint*. Python tidak memaksanya, tapi VS Code memakainya untuk memberi peringatan saat kamu salah memasukkan jenis data. Bagi pembaca, itu dokumentasi yang tidak pernah basi.

## Tes otomatis dengan pytest

Tes adalah contoh yang jawabannya sudah kamu ketahui. Simpan sebagai `tests/test_sdm.py`:

```python
import pytest
from sdm import kategori_enps, turnover


def test_turnover_sales():
    assert turnover(12, 32, 28) == 40.0


def test_departemen_baru_tidak_membagi_nol():
    assert turnover(0, 0, 0) == 0.0


def test_angka_negatif_ditolak():
    with pytest.raises(ValueError):
        turnover(5, -10, 20)


@pytest.mark.parametrize("skor, harapan", [
    (10, "promoter"), (9, "promoter"),
    (8, "passive"), (7, "passive"),
    (6, "detractor"), (0, "detractor"),
])
def test_batas_enps(skor, harapan):
    assert kategori_enps(skor) == harapan
```

Jalankan dari folder proyek dengan `py -m pytest -q`:

```
.........                                                 [100%]
9 passed in 0.02s
```

Titik berarti lulus. Sekarang bayangkan seseorang "merapikan" `>= 7` jadi `> 7`:

```
......F..                                                 [100%]
FAILED tests/test_sdm.py::test_batas_enps[7-passive]
E       AssertionError: assert 'detractor' == 'passive'
1 failed, 8 passed in 0.02s
```

Kesalahan satu karakter yang biasanya baru ketahuan setelah laporan dikirim, sekarang ketahuan dalam kurang dari satu detik.

Yang layak dites lebih dulu: rumus yang dipakai untuk mengambil keputusan, nilai di batas (tepat 7, tepat 9), data kosong, dan setiap kesalahan yang pernah benar-benar terjadi. Setiap kali menemukan bug, tulis tesnya dulu, baru perbaiki. Bug itu tidak akan kembali diam-diam.

## Menguji data, bukan cuma kode

Kode yang benar tetap menghasilkan angka salah kalau datanya rusak. Taruh pemeriksaan di pintu masuk:

```python run
import pandas as pd

def wajib_benar(df):
    assert df["ID"].is_unique, "ada ID kembar"
    assert df["Gaji_Pokok"].between(1e6, 2e8).all(), "gaji di luar kewajaran"
    aneh = df["Tanggal_Keluar"] < df["Tanggal_Masuk"]
    assert not aneh.any(), f"{aneh.sum()} orang keluar sebelum masuk"
    return df

df = wajib_benar(pd.read_excel("latihan-people-analytics.xlsx", sheet_name="Karyawan"))
print("lolos,", len(df), "baris")
```

```python run galat
rusak = df.copy()
rusak.loc[3, "Tanggal_Keluar"] = pd.Timestamp("2001-01-01")
wajib_benar(rusak)
```

## Git: riwayat yang bisa diputar balik

Tanpa Git, folder proyek berakhir penuh dengan `laporan_final.py`, `laporan_final2.py`, dan `laporan_final_beneran.py`. Git menyimpan riwayatnya di satu tempat. Setiap titik simpan disebut *commit*.

{{gambar:py_git}}

```
git init
git add sdm.py tests requirements.txt .gitignore
git commit -m "Tambah rumus turnover dan eNPS beserta tesnya"
git log --oneline
```

Perintah yang dipakai sehari-hari hanya segini:

| Perintah | Gunanya |
|---|---|
| `git status` | apa yang berubah dan belum disimpan |
| `git diff` | melihat perubahannya baris demi baris |
| `git add nama.py` | memilih file untuk commit berikutnya |
| `git commit -m "pesan"` | menyimpan titik |
| `git log --oneline` | daftar titik simpan |
| `git restore nama.py` | membuang perubahan yang belum disimpan |
| `git revert <kode>` | membatalkan satu commit dengan membuat commit baru |
| `git switch -c coba-model` | membuat cabang untuk mencoba-coba |
| `git merge coba-model` | menggabungkan cabang ke yang utama |

Tulis pesan commit sebagai perintah yang menjelaskan **kenapa**, misalnya "Hitung headcount pada akhir hari supaya cocok dengan payroll". Pesan "update" tidak menolong siapa pun, termasuk kamu bulan depan.

## Yang tidak boleh masuk ke Git

```
# isi .gitignore
.venv/
__pycache__/
data/mentah/
.env
*.xlsx
```

Data karyawan, kunci API, dan kata sandi tidak boleh ikut. Menghapusnya di commit berikutnya **tidak cukup**, karena isinya masih ada di riwayat. Kalau sebuah kunci terlanjur terunggah, ganti kuncinya saat itu juga.

## Menaruh di GitHub

1. Buat repositori kosong di github.com, tanpa README.
2. Hubungkan dan kirim:

```
git remote add origin https://github.com/namamu/laporan-sdm.git
git push -u origin main
```

GitHub juga bisa menjalankan tesmu setiap kali ada perubahan. Simpan sebagai `.github/workflows/tes.yml`:

```
name: tes
on: [push, pull_request]
jobs:
  tes:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-python@v6
        with:
          python-version: "3.14"
      - run: pip install -r requirements.txt
      - run: python -m pytest -q
```

Tanda centang hijau di repositori memberi tahu perekrut bahwa kodenya benar-benar berjalan.

## Merapikan tanpa berdebat

Alat bernama `ruff` merapikan spasi, mengurutkan impor, dan menunjukkan variabel yang tidak dipakai:

```
pip install ruff
ruff check .
ruff format .
```

Contoh temuannya: `F841 Local variable y is assigned to but never used`. Sering kali itu bukan soal kerapian, melainkan bug: kamu menghitung sesuatu lalu lupa memakainya.

## Memeriksa kode dari AI

Meminta AI menulis kode itu wajar. Menyalinnya tanpa membaca yang berbahaya. Perlakukan seperti kode dari rekan kerja yang pintar tapi belum mengenal datamu:

- **Baca setiap barisnya.** Yang tidak kamu mengerti, minta dijelaskan, atau ganti.
- **Uji dengan jawaban yang sudah kamu tahu.** Turnover Sales harus 40,0. Kalau hasilnya lain, berhenti.
- **Periksa asumsinya.** Apakah baris kosong dibuang diam-diam? Apakah persentasenya memakai penyebut yang benar?
- **Jangan menempelkan data pribadi** ke dalam percakapan. Cukup nama kolom dan contoh baris fiktif.

Yang bertanggung jawab atas angkanya tetap kamu, bukan alatnya.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| `ModuleNotFoundError` padahal sudah dipasang | lingkungannya beda | aktifkan `.venv`, periksa interpreter di VS Code |
| `No module named 'sdm'` saat tes | dijalankan dari folder `tests` | jalankan `py -m pytest` dari folder proyek |
| `git push` ditolak | ada perubahan baru di GitHub | `git pull`, selesaikan bentroknya, lalu kirim lagi |
| Repositori berukuran ratusan MB | data ikut disimpan | `.gitignore` sejak hari pertama |
| Tes lulus semua, hasil tetap salah | yang dites bukan bagian yang rawan | tambahkan nilai di batas dan data kosong |

## Latihan PY-11

:::soal 11.1 python
Fungsi ini punya bug di batasnya. Temukan dengan tiga `assert`, lalu perbaiki. Aturannya: masa kerja 1 tahun ke atas dapat cuti 12 hari, di bawahnya 0.

`def cuti(tahun): return 12 if tahun > 1 else 0`
---
def cuti(tahun):
    return 12 if tahun >= 1 else 0

assert cuti(0.5) == 0
assert cuti(1) == 12       # versi lama gagal di sini
assert cuti(3) == 12
print("lulus")
:::

:::soal 11.2 python
Tulis fungsi murni `rata_tertimbang(nilai, bobot)` beserta pemeriksaannya: panjang keduanya harus sama, dan jumlah bobot tidak boleh nol. Uji dengan nilai `[80, 90]` dan bobot `[1, 3]`.
---
def rata_tertimbang(nilai, bobot):
    if len(nilai) != len(bobot):
        raise ValueError("panjang nilai dan bobot harus sama")
    if sum(bobot) == 0:
        raise ValueError("jumlah bobot nol")
    return sum(n * b for n, b in zip(nilai, bobot)) / sum(bobot)

assert rata_tertimbang([80, 90], [1, 3]) == 87.5
print(rata_tertimbang([80, 90], [1, 3]))
:::

:::soal 11.3 teks
Rekanmu mengunggah file `.env` berisi kata sandi database ke GitHub, lalu menghapusnya lima menit kemudian. Apa yang harus dilakukan, dan dengan urutan apa?
---
Pertama, ganti kata sandinya sekarang juga, karena isinya masih bisa dibaca di riwayat dan robot pemindai bekerja dalam hitungan menit. Kedua, periksa catatan akses database untuk melihat apakah ada yang masuk. Ketiga, tambahkan `.env` ke `.gitignore`. Membersihkan riwayat Git boleh dilakukan, tapi bukan pengganti langkah pertama.
:::

**11.4 (praktik)** Ambil satu notebook lamamu. Pindahkan dua rumusnya ke `rumus.py`, tulis masing-masing dua tes, simpan dengan Git, lalu kirim ke GitHub. Ini langkah pertama untuk proyek akhir.
===KUIS===
?? Kenapa setiap proyek sebaiknya punya *virtual environment* sendiri?
= Versi library satu proyek tidak merusak proyek lain
- Python berjalan lebih cepat di dalamnya
- Kodenya otomatis tersimpan di GitHub
- Tes hanya bisa dijalankan di dalamnya
> Setiap proyek mengunci versi library-nya sendiri lewat `requirements.txt`.
?? Apa isi folder `data/mentah`?
= Data asli dari sumbernya, yang tidak pernah diubah
- Data yang sudah dibersihkan
- Data yang gagal diproses
- Salinan harian dari hasil akhir yang sudah dirapikan
> Selama data mentah utuh, semua langkah berikutnya bisa diulang dari nol.
?? Fungsi mana yang paling mudah dites?
= Yang menerima angka dan mengembalikan angka
- Yang membaca Excel lalu mencetak hasilnya
- Yang mengubah variabel di luar dirinya
- Yang mengirim email setelah menghitung
> Tidak ada persiapan, tidak ada efek samping. Masukkan nilai, bandingkan hasilnya.
?? Nilai mana yang paling penting dites untuk aturan "7 ke atas adalah passive"?
= Tepat 7, dan 6 di bawahnya
- 1 dan 10
- 7,5 dan 8,5
- Nilai acak sebanyak seratus
> Kesalahan hampir selalu bersembunyi di batas: `>` atau `>=`.
?? Kamu menemukan bug di rumus. Urutan yang paling baik?
= Tulis tes yang menunjukkan bug itu, lalu perbaiki
- Perbaiki, lalu lanjut bekerja
- Hapus fungsinya dan tulis ulang dari awal
- Catat di README bahwa rumusnya kadang memang salah
> Tes itu menjaga supaya bug yang sama tidak kembali.
?? Apa gunanya `requirements.txt`?
= Mencatat library dan versinya supaya bisa dipasang ulang
- Mencatat kebutuhan pengguna terhadap aplikasi yang akan dibuat
- Mencatat ukuran minimum komputer
- Mencatat hasil tes terakhir
> `pip install -r requirements.txt` membangun lingkungan yang sama.
?? Kata sandi terlanjur masuk ke commit yang sudah dikirim. Langkah pertama?
= Mengganti kata sandinya
- Menghapus filenya di commit berikutnya
- Mengubah repositori jadi privat
- Menambahkan nama filenya ke `.gitignore`
> Riwayat Git menyimpan isinya. Hanya kata sandi yang sudah diganti yang tidak berbahaya lagi.
?? Perintah untuk membatalkan perubahan di satu file yang belum di-commit?
= `git restore nama.py`
- `git push nama.py`
- `git log nama.py`
- `git merge nama.py`
> Perubahan yang belum disimpan hilang permanen, jadi lihat `git diff` dulu.
?? Pesan commit mana yang paling berguna?
= Hitung headcount pada akhir hari supaya cocok dengan payroll
- Update
- Perbaikan kecil lagi di beberapa tempat yang tadi terlewat semua
- Final beneran
> Pesan yang baik menjelaskan alasannya, bukan sekadar mengatakan ada perubahan.
?? AI menulis fungsi turnover untukmu. Pemeriksaan pertama yang paling berguna?
= Menjalankannya dengan angka yang jawabannya sudah kamu tahu
- Memastikan kodenya panjang dan lengkap
- Meminta AI yang sama menilai kodenya sendiri
- Mengecek apakah komentar dan nama variabelnya berbahasa Inggris
> Satu contoh dengan jawaban pasti langsung menunjukkan apakah rumusnya sesuai definisi yang kamu pakai.
