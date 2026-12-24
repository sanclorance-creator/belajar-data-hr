<!--
judul: Proyek akhir: aplikasi data
ringkas: Membangun alur data dari mentah sampai aplikasi yang bisa dibuka orang lain, lengkap dengan README untuk portofolio.
-->
# Proyek akhir: aplikasi data

**Tujuan modul:** menyatukan semua yang sudah kamu pelajari jadi satu karya yang bisa dibuka siapa pun lewat tautan. Bukan latihan lagi, melainkan proyek pertama di portofoliomu.

![Aplikasi jadi: tiga angka utama di atas, grafik masuk dan keluar per bulan, dan tabel alasan keluar](assets/foto/aplikasi-sdm.webp){width=1280 height=760 loading=lazy class=foto}

Hasil akhirnya seperti gambar di atas. Semua kodenya ada di halaman ini, dan versi lengkapnya bisa kamu unduh: [proyek-sdm.zip](latihan/proyek-sdm.zip).

## Mulai dari pembacanya

Sebelum membuka VS Code, jawab lima hal ini dalam satu halaman:

1. **Siapa yang akan membuka aplikasi ini?** Direktur, lima menit sebelum rapat.
2. **Tiga pertanyaan apa yang ingin ia jawab?** Berapa karyawan kita, berapa yang pergi, dan kenapa.
3. **Keputusan apa yang bisa berubah karenanya?** Anggaran rekrutmen dan prioritas perbaikan.
4. **Data apa yang dibutuhkan, dan mana yang tidak boleh ikut?** Tanpa nama dan gaji.
5. **Apa yang sengaja tidak dibuat?** Prediksi dan peringkat per orang.

Jawaban nomor lima yang paling sering dilupakan. Proyek yang selesai dan kecil jauh lebih berharga daripada proyek besar yang berhenti di tengah.

## Susunan proyeknya

{{gambar:py_proyek}}

Perhatikan pembagian tugasnya. `siapkan.py` membaca, memeriksa, dan menghitung. `app.py` hanya menampilkan. Kalau rumus turnover berubah, kamu mengubah satu file, dan tesnya langsung memberi tahu kalau ada yang rusak.

## Langkah 1: menyiapkan data

```python
from pathlib import Path
import sqlite3
import pandas as pd

MENTAH = Path("data/mentah/kantor.db")
BERSIH = Path("data/bersih")


def baca(alamat: Path) -> pd.DataFrame:
    with sqlite3.connect(alamat) as con:
        return pd.read_sql("SELECT * FROM karyawan", con,
                           parse_dates=["tanggal_masuk", "tanggal_keluar"])


def periksa(df: pd.DataFrame) -> list[str]:
    """Daftar masalah. Kosong berarti aman."""
    masalah = []
    if df["id"].duplicated().any():
        masalah.append("ada id kembar")
    if (df["tanggal_keluar"] < df["tanggal_masuk"]).any():
        masalah.append("ada tanggal keluar sebelum tanggal masuk")
    if ((df["status"] == "Aktif") != df["tanggal_keluar"].isna()).any():
        masalah.append("status dan tanggal keluar tidak cocok")
    return masalah
```

Fungsi `utama()` di bawahnya memanggil keduanya, menolak bekerja kalau ada masalah, lalu menyimpan kolom yang diperlukan saja. Nama dan gaji tidak pernah keluar dari folder `mentah`, jadi tidak mungkin ikut terunggah.

## Langkah 2: rumus yang bisa dites

```python run
import sqlite3
import pandas as pd

with sqlite3.connect("kantor.db") as con:
    df = pd.read_sql("SELECT * FROM karyawan", con,
                     parse_dates=["tanggal_masuk", "tanggal_keluar"])


def headcount(df, tanggal):
    """Jumlah karyawan pada akhir hari itu."""
    masuk = df["tanggal_masuk"] <= tanggal
    belum_keluar = df["tanggal_keluar"].isna() | (df["tanggal_keluar"] > tanggal)
    return int((masuk & belum_keluar).sum())


def turnover(df, tahun, sampai=None):
    """Persen yang keluar dibagi rata-rata headcount awal dan akhir."""
    awal = pd.Timestamp(tahun - 1, 12, 31)
    akhir = pd.Timestamp(sampai) if sampai else pd.Timestamp(tahun, 12, 31)
    keluar = df["tanggal_keluar"].between(awal, akhir, inclusive="right").sum()
    rata = (headcount(df, awal) + headcount(df, akhir)) / 2
    return round(float(keluar) / rata * 100, 1) if rata else 0.0


print("headcount 31 Des 2025:", headcount(df, pd.Timestamp("2025-12-31")))
print("turnover 2025:", turnover(df, 2025))
print("turnover 2026:", turnover(df, 2026, "2026-11-30"))
```

Angkanya sama dengan hasil SQL di modul Kohort, funnel, dan tren. Mencocokkan hasil dari dua alat yang berbeda adalah pemeriksaan termurah yang bisa kamu lakukan.

Untuk tesnya, jangan pakai data asli. Buat empat orang rekaan yang jawabannya bisa dihitung dengan jari:

```python run
def orang(*baris):
    d = pd.DataFrame(baris, columns=["id", "tanggal_masuk", "tanggal_keluar"])
    for k in ["tanggal_masuk", "tanggal_keluar"]:
        d[k] = pd.to_datetime(d[k])
    return d

CONTOH = orang(("A", "2025-01-10", None),
               ("B", "2025-03-01", "2026-06-15"),
               ("C", "2026-02-01", None),
               ("D", "2024-05-05", "2025-12-31"))

assert headcount(CONTOH, pd.Timestamp("2025-12-31")) == 2
assert headcount(CONTOH, pd.Timestamp("2026-06-14")) == 3
assert headcount(CONTOH, pd.Timestamp("2026-06-15")) == 2
assert turnover(CONTOH, 2026) == 50.0
print("semua lulus")
```

Orang D keluar tepat 31 Desember. Apakah ia dihitung pada headcount hari itu? Di sini tidak. Tidak ada jawaban yang mutlak benar, yang penting tertulis dan dites, supaya semua laporan sepakat.

## Langkah 3: aplikasinya

[Streamlit](https://streamlit.io) mengubah skrip Python jadi halaman web. Pasang dengan `pip install streamlit`. Setiap perintah `st.` menambah satu bagian ke halaman, dari atas ke bawah.

```python
import pandas as pd
import streamlit as st
from siapkan import headcount, per_bulan, turnover

HARI_INI = pd.Timestamp("2026-11-30")
st.set_page_config(page_title="Kesehatan SDM", layout="wide")


@st.cache_data
def muat():
    return pd.read_csv("data/bersih/karyawan.csv",
                       parse_dates=["tanggal_masuk", "tanggal_keluar"])


df = muat()
st.title("Kesehatan SDM PT Kantor Maju Bersama")

pilihan = ["Semua"] + sorted(df["departemen"].unique())
dep = st.sidebar.selectbox("Departemen", pilihan)
tahun = st.sidebar.radio("Tahun", [2026, 2025, 2024], horizontal=True)
data = df if dep == "Semua" else df[df["departemen"] == dep]

akhir = min(HARI_INI, pd.Timestamp(tahun, 12, 31))
kini = headcount(data, akhir)
lalu = headcount(data, pd.Timestamp(tahun - 1, 12, 31))
t_kini = turnover(data, tahun, str(akhir.date()))
t_lalu = turnover(data, tahun - 1)
aktif = data[data["status"] == "Aktif"]

a, b, c = st.columns(3)
a.metric("Karyawan", kini, f"{kini - lalu:+d} dari awal tahun")
b.metric("Turnover", f"{t_kini}%", f"{t_kini - t_lalu:+.1f} poin dari {tahun - 1}",
         delta_color="inverse")
c.metric("Engagement (skala 5)", f"{aktif['skor_engagement'].mean():.2f}")

tren = per_bulan(data, f"{tahun}-01-01", str(akhir.date())).set_index("bulan")
kiri, kanan = st.columns([3, 2])
with kiri:
    st.subheader("Masuk dan keluar tiap bulan")
    st.bar_chart(tren[["masuk", "keluar"]], stack=False,
                 color=["#2E9E7A", "#E0701B"], height=320)
with kanan:
    st.subheader("Alasan keluar")
    keluar = data[data["tanggal_keluar"].dt.year == tahun]
    if keluar.empty:
        st.info("Tidak ada yang keluar di tahun ini.")
    else:
        alasan = keluar["alasan_keluar"].value_counts().rename("orang")
        st.dataframe(alasan, width="stretch")

st.caption("Turnover = jumlah yang keluar dibagi rata-rata karyawan awal dan akhir "
           "periode. Data fiktif, tanpa nama dan gaji.")
```

Cara kerjanya mengejutkan di awal: setiap kali pengguna mengubah pilihan, **seluruh skrip dijalankan ulang dari atas**. Karena itu pembacaan file dibungkus `@st.cache_data`, supaya hanya dikerjakan sekali.

`delta_color="inverse"` membalik warnanya, karena turnover yang naik adalah kabar buruk. Detail seperti ini membedakan aplikasi yang dipikirkan dari yang sekadar jalan.

Jalankan di laptopmu:

```
py siapkan.py
streamlit run app.py
```

Browser terbuka sendiri di `http://localhost:8501`. Ubah satu baris, simpan, dan halamannya ikut berubah.

## Langkah 4: menaruhnya di internet

Streamlit Community Cloud menampung aplikasi dari repositori GitHub publik secara gratis:

1. Kirim proyekmu ke GitHub, termasuk `requirements.txt` dan `data/bersih`. Pastikan `data/mentah` ada di `.gitignore`.
2. Masuk ke [share.streamlit.io](https://share.streamlit.io) dengan akun GitHub.
3. Pilih repositori, cabang `main`, dan file `app.py`.
4. Tunggu beberapa menit, lalu buka tautannya dari HP dan dari mode penyamaran.

Hanya data fiktif atau data terbuka yang boleh ditaruh di sini. Data karyawan sungguhan tidak pernah, walaupun namanya sudah dihapus. Gabungan departemen, level, dan tanggal masuk sering cukup untuk menebak orangnya.

## Langkah 5: README yang dibaca

Perekrut membuka repositorimu sekitar satu menit. Susun README supaya satu menit itu cukup:

```
# Kesehatan SDM
Satu kalimat: aplikasi ini menjawab apa, untuk siapa.

(gambar tampilan aplikasi dan tautannya)

## Temuan utama
- Turnover 2026 (sampai 30 November) 14,5 persen, naik dari 11,9 persen di 2025.
- Sales menyumbang 12 dari 25 orang yang keluar, padahal hanya 16 persen karyawan.

## Menjalankan sendiri
Empat baris perintah, sudah dicoba di komputer lain.

## Cara kerjanya
Dua atau tiga kalimat, dan di mana rumusnya dites.

## Batasan
Apa yang tidak bisa disimpulkan dari data ini.
```

Temuan ditaruh di atas, bukan daftar library. Bagian Batasan menunjukkan kedewasaan, dan hampir tidak ada pemula yang menulisnya.

## Memeriksa hasil sendiri

Beri nilai 0, 1, atau 2 untuk tiap baris. Proyek yang layak dipamerkan bernilai minimal 16 dari 20.

| Yang diperiksa | 2 kalau |
|---|---|
| Pertanyaan | ada pembaca dan keputusan yang jelas |
| Data | ada pemeriksaan, dan yang rusak ditolak |
| Rumus | definisinya tertulis dan punya tes |
| Cocok silang | satu angka sudah dicocokkan dengan alat lain |
| Tampilan | tiga angka utama terbaca dalam lima detik |
| Privasi | tidak ada nama, gaji, atau data sungguhan |
| Bisa diulang | orang lain bisa menjalankannya dari README |
| Riwayat | commit-nya bertahap dengan pesan yang jelas |
| Batasan | ditulis dengan jujur |
| Bahasa | teman yang bukan analis mengerti isinya |

## Pilih proyekmu sendiri

Setelah berhasil mengikuti contoh ini, buat satu yang benar-benar milikmu. Beberapa ide, urut dari yang paling mudah:

1. **Arus kas warung.** Catat penjualan sebulan, tampilkan hari paling ramai, barang paling untung, dan kapan uang kas menipis.
2. **Pengeluaran pribadi.** Impor mutasi rekeningmu di laptop, jangan diunggah. Yang dipamerkan versi dengan angka rekaan.
3. **Survei kampus.** Kumpulkan 100 jawaban, balik item negatifnya, lalu tampilkan per angkatan.
4. **Lowongan kerja.** Kumpulkan 200 iklan data analyst secara manual, lalu hitung keahlian yang paling sering diminta.
5. **Harga pangan.** Ambil data terbuka dari BPS atau panel harga pangan pemerintah, bandingkan antar kota, dan ramal bulan depan.

Nomor empat sekaligus menjawab pertanyaanmu sendiri tentang apa yang harus dipelajari berikutnya.

## Memperlihatkannya dalam tiga menit

- **Menit pertama:** masalahnya, dan siapa yang punya masalah itu. Belum membuka kode.
- **Menit kedua:** tunjukkan aplikasinya, jawab satu pertanyaan dari awal sampai ketemu.
- **Menit ketiga:** satu keputusan sulit yang kamu ambil dan alasannya, lalu satu batasan.

Rekam latihanmu dengan HP. Rasanya canggung, dan perbaikannya cepat sekali terasa.

## Latihan PY-12

:::soal 12.1 python
Tulis `kontribusi(df, tahun)` yang menampilkan, untuk tiap departemen, jumlah yang keluar dan persennya dari semua yang keluar di tahun itu, urut dari yang terbesar. Coba untuk 2026.
---
def kontribusi(df, tahun):
    k = df[df["tanggal_keluar"].dt.year == tahun]["departemen"].value_counts()
    return pd.DataFrame({"keluar": k, "persen": (k / k.sum() * 100).round(1)})

kontribusi(df, 2026)
:::

:::soal 12.2 python
Direktur bertanya, "Kalau Sales tidak dihitung, berapa turnover kita di 2026?" Jawab dengan fungsi yang sudah ada.
---
tanpa_sales = df[df["departemen"] != "Sales"]
print(turnover(tanpa_sales, 2026, "2026-11-30"), "persen, dibanding", turnover(df, 2026, "2026-11-30"))
:::

**12.3 (proyek)** Selesaikan satu proyek pilihanmu sampai bisa dibuka lewat tautan. Nilai dengan tabel di atas, lalu minta satu orang yang bukan analis membukanya tanpa penjelasan darimu. Catat di mana ia bingung, dan perbaiki bagian itu.
===KUIS===
?? Pertanyaan mana yang dijawab paling awal dalam sebuah proyek data?
= Siapa pembacanya dan keputusan apa yang ia ambil
- Library mana yang paling baru
- Warna apa yang cocok untuk grafiknya
- Berapa banyak data yang bisa dikumpulkan
> Tanpa pembaca dan keputusan, sulit menentukan apa yang perlu dan tidak perlu dibuat.
?? Kenapa rumus dipisah dari tampilan (`siapkan.py` dan `app.py`)?
= Supaya rumusnya bisa dites dan dipakai di tempat lain
- Supaya aplikasinya terlihat lebih besar
- Karena Streamlit melarang menulis fungsi sendiri di `app.py`
- Supaya datanya tidak perlu dibersihkan
> Rumus yang terpisah bisa diuji tanpa membuka aplikasi.
?? Apa yang terjadi di Streamlit saat pengguna mengubah pilihan?
= Seluruh skrip dijalankan ulang dari atas
- Hanya grafiknya yang digambar ulang
- Halamannya harus dimuat ulang manual
- Datanya dikirim ke server Streamlit
> Itu alasan `@st.cache_data` dipakai untuk pekerjaan yang berat.
?? Kenapa tes memakai empat orang rekaan, bukan data asli?
= Jawabannya bisa dihitung dengan jari dan tidak akan berubah
- Data asli selalu terlalu besar untuk bisa dibaca oleh pytest
- Data asli tidak boleh dibaca Python
- Supaya tesnya selalu lulus
> Tes yang baik punya jawaban yang kamu yakini kebenarannya.
?? Data mana yang boleh ikut diunggah ke aplikasi publik?
= Data fiktif atau data terbuka
- Data karyawan yang namanya dihapus
- Data karyawan yang gajinya dibulatkan
- Data karyawan dari perusahaan lama
> Gabungan departemen, level, dan tanggal masuk sering cukup untuk mengenali seseorang.
?? Bagian mana yang sebaiknya ada di awal README?
= Apa yang dijawab aplikasi ini dan temuan utamanya
- Daftar library beserta versinya, diurutkan menurut abjad
- Riwayat belajar pembuatnya
- Penjelasan lengkap tiap fungsi
> Perekrut memberi waktu sekitar satu menit. Taruh yang paling penting di sana.
?? Turnover yang naik ditampilkan hijau oleh Streamlit. Kenapa itu masalah?
= Untuk ukuran ini, naik berarti memburuk
- Hijau sulit dibaca di layar terang
- Streamlit hanya boleh memakai merah
- Warna tidak boleh dipakai di dashboard
> Pakai `delta_color="inverse"` supaya warnanya sesuai artinya.
?? Kamu menghitung turnover 11,9 persen di Python. Pemeriksaan termurah berikutnya?
= Menghitungnya lagi dengan SQL atau Excel
- Menjalankan skrip yang sama sekali lagi
- Membulatkannya jadi 12 persen
- Menambah angka di belakang koma
> Alat yang berbeda jarang salah dengan cara yang sama.
?? Bagian Batasan di README gunanya apa?
= Menunjukkan apa yang tidak bisa disimpulkan dari datanya
- Meminta maaf atas kekurangan proyek
- Membatasi siapa yang boleh memakainya
- Menjelaskan harga aplikasinya
> Menyebut batas dengan jujur membuat bagian lainnya lebih dipercaya.
?? Waktumu dua minggu. Rencana mana yang paling mungkin jadi portofolio?
= Satu pertanyaan, tiga angka, satu grafik, sudah online
- Dua belas halaman dashboard dengan prediksi, selesai semuanya
- Aplikasi dengan login, chat, dan notifikasi
- Lima proyek yang masing-masing separuh jadi
> Yang selesai dan bisa dibuka selalu mengalahkan yang besar tapi belum jadi.
