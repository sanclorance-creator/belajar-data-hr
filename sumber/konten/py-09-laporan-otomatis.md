<!--
judul: Laporan yang jalan sendiri
ringkas: Mengolah satu folder berisi banyak file, membuat Excel berformat dari Python, dan menjadwalkannya di Windows.
-->
# Laporan yang jalan sendiri

**Tujuan modul:** mengubah pekerjaan rutin tiap bulan jadi satu skrip yang membaca folder, memeriksa datanya, menulis Excel yang siap dikirim, lalu berjalan sendiri sesuai jadwal.

{{gambar:py_alur}}

Bahan latihannya `pelamar-per-bulan.zip`: sembilan file CSV, satu untuk tiap bulan, persis seperti kiriman rutin dari sistem rekrutmen.

## Membaca satu folder sekaligus

```python run
from pathlib import Path
import zipfile
import pandas as pd

with zipfile.ZipFile("pelamar-per-bulan.zip") as z:
    z.extractall("data")

berkas = sorted(Path("data/pelamar").glob("*.csv"))
print(len(berkas), "file, dari", berkas[0].name, "sampai", berkas[-1].name)
```

`glob("*.csv")` mencari semua file yang namanya berakhiran `.csv`. Bulan depan, ketika file ke-10 masuk ke folder, tidak ada kode yang perlu diubah.

Baca semuanya, tempelkan nama filenya sebagai kolom, lalu tumpuk jadi satu tabel:

```python run
bagian = [pd.read_csv(f, parse_dates=["tgl_melamar"]).assign(berkas=f.name)
          for f in berkas]
semua = pd.concat(bagian, ignore_index=True)

print(semua.shape)
semua.head(3)
```

Kolom `berkas` kelihatan sepele, tapi ia yang menjawab pertanyaan "angka aneh ini datang dari file yang mana?".

## Memeriksa sebelum menghitung

Laporan otomatis punya satu kelemahan: tidak ada mata manusia yang melihat datanya. Jadi pemeriksaannya harus ikut ditulis.

```python run
def periksa(df, berkas):
    """Kembalikan daftar masalah. Kosong berarti aman."""
    masalah = []
    wajib = ["kandidat_id", "departemen", "sumber", "tgl_melamar", "status_akhir"]
    for kolom in wajib:
        kosong = df[kolom].isna().sum()
        if kosong:
            masalah.append(f"{kosong} baris kosong di {kolom}")
    dobel = df["kandidat_id"].duplicated().sum()
    if dobel:
        masalah.append(f"{dobel} kandidat tercatat lebih dari sekali")
    bulan_file = df["berkas"].str.extract(r"(\d{4}-\d{2})", expand=False)
    salah = (df["tgl_melamar"].dt.strftime("%Y-%m") != bulan_file).sum()
    if salah:
        masalah.append(f"{salah} baris bulannya tidak cocok dengan nama file")
    if df["berkas"].nunique() != len(berkas):
        masalah.append("ada file yang tidak terbaca atau kosong")
    return masalah

print("masalah:", periksa(semua, berkas))
```

Pastikan pemeriksanya memang bisa menangkap kesalahan. Caranya, rusak datanya dengan sengaja:

```python run
rusak = pd.concat([semua, semua.head(2)], ignore_index=True)
rusak.loc[5, "sumber"] = None
print(periksa(rusak, berkas))
```

## Menyiapkan ringkasan

```python run
semua["bulan"] = semua["tgl_melamar"].dt.strftime("%Y-%m")
semua["diterima"] = semua["status_akhir"].eq("Diterima")

def ringkas(df, kolom):
    r = df.groupby(kolom).agg(pelamar=("kandidat_id", "count"),
                              diterima=("diterima", "sum")).reset_index()
    r["persen"] = r["diterima"] / r["pelamar"]
    return r

per_bulan = ringkas(semua, "bulan")
per_sumber = ringkas(semua, "sumber").sort_values("persen", ascending=False)
per_sumber
```

## Excel yang enak dibaca

`to_excel` biasa menghasilkan tabel polos. Dengan mesin `xlsxwriter`, kamu bisa mengatur huruf, warna, lebar kolom, format angka, sampai grafik.

```python run
def tulis_excel(tujuan, per_bulan, per_sumber, rinci):
    with pd.ExcelWriter(tujuan, engine="xlsxwriter",
                        datetime_format="dd mmm yyyy") as w:
        buku = w.book
        judul = buku.add_format({"bold": True, "font_size": 16})
        kepala = buku.add_format({"bold": True, "font_color": "white",
                                  "bg_color": "#1F4E46", "align": "center"})
        persen = buku.add_format({"num_format": "0.0%"})

        s = buku.add_worksheet("Ringkasan")
        w.sheets["Ringkasan"] = s
        s.hide_gridlines(2)
        s.write("A1", "Laporan rekrutmen 2026", judul)
        s.write("A2", f"{len(rinci)} pelamar, {int(rinci['diterima'].sum())} diterima")

        for awal, tabel in [(0, per_bulan), (5, per_sumber)]:
            tabel.to_excel(w, sheet_name="Ringkasan", startrow=3,
                           startcol=awal, index=False)
            for i, nama in enumerate(tabel.columns):
                s.write(3, awal + i, nama, kepala)
        s.set_column("A:C", 11)
        s.set_column("D:D", 9, persen)
        s.set_column("F:H", 11)
        s.set_column("I:I", 12, persen)
        s.conditional_format(4, 8, 3 + len(per_sumber), 8,
                             {"type": "data_bar", "bar_color": "#8FD3B6",
                              "bar_solid": True})

        n = len(per_bulan)
        g = buku.add_chart({"type": "column"})
        g.add_series({"categories": ["Ringkasan", 4, 0, 3 + n, 0],
                      "values": ["Ringkasan", 4, 1, 3 + n, 1],
                      "fill": {"color": "#2E7D6B"}, "gap": 60})
        g.set_title({"name": "Pelamar per bulan", "name_font": {"size": 12}})
        g.set_legend({"none": True})
        g.set_y_axis({"major_gridlines": {"visible": False}})
        g.set_size({"width": 700, "height": 250})
        s.insert_chart("A16", g)
        s.set_landscape()
        s.fit_to_pages(1, 1)

        rinci.to_excel(w, sheet_name="Rincian", index=False)
        r = w.sheets["Rincian"]
        r.freeze_panes(1, 0)
        r.autofilter(0, 0, len(rinci), rinci.shape[1] - 1)
        r.autofit()

tulis_excel("laporan-rekrutmen.xlsx", per_bulan, per_sumber, semua)
print(Path("laporan-rekrutmen.xlsx").stat().st_size // 1024, "KB")
```

![Hasil laporan Excel: dua tabel ringkasan di atas dan grafik batang pelamar per bulan di bawahnya](assets/foto/laporan-excel.webp){width=1096 height=820 loading=lazy class=foto}

Gambar di atas digelapkan supaya nyaman dilihat. Di Excel, latarnya tetap putih.

Kodenya panjang karena mengatur tampilan memang banyak detailnya. Untungnya cukup ditulis sekali. Tiga pilihan yang paling terasa manfaatnya: `freeze_panes` supaya judul kolom tetap terlihat, `autofilter` supaya penerima bisa menyaring sendiri, dan format persen supaya tidak ada yang membaca 0,2758.

## Dari notebook ke skrip

Notebook cocok untuk mencoba-coba. Untuk dijadwalkan, pindahkan ke file `.py` yang punya pintu masuk jelas:

```python
"""Laporan rekrutmen bulanan.

Pakai:  py laporan.py data/pelamar --keluar hasil
"""
import argparse
import logging
import sys
from datetime import date
from pathlib import Path

import pandas as pd

def utama():
    a = argparse.ArgumentParser(description="Laporan rekrutmen bulanan")
    a.add_argument("folder", type=Path)
    a.add_argument("--keluar", type=Path, default=Path("hasil"))
    arg = a.parse_args()

    arg.keluar.mkdir(exist_ok=True)
    logging.basicConfig(filename=arg.keluar / "catatan.log", level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s")
    logging.info("mulai, folder %s", arg.folder)
    try:
        berkas = sorted(arg.folder.glob("*.csv"))
        if not berkas:
            raise FileNotFoundError(f"tidak ada CSV di {arg.folder}")
        semua = baca(berkas)
        masalah = periksa(semua, berkas)
        if masalah:
            raise ValueError("; ".join(masalah))
        tujuan = arg.keluar / f"laporan-{date.today():%Y-%m}.xlsx"
        tulis_excel(tujuan, ringkas(semua, "bulan"), ringkas(semua, "sumber"), semua)
        logging.info("selesai, %s baris, %s", len(semua), tujuan)
    except Exception:
        logging.exception("GAGAL")
        sys.exit(1)

if __name__ == "__main__":
    utama()
```

Yang baru di sini:

- `argparse` membaca pilihan dari baris perintah, jadi skrip yang sama bisa dipakai untuk folder lain.
- `logging` menulis catatan ke file. Skrip terjadwal tidak punya layar, jadi `print` tidak akan terlihat siapa pun.
- `sys.exit(1)` memberi tahu Windows bahwa tugasnya gagal. Angka 0 berarti berhasil.
- `if __name__ == "__main__":` artinya jalankan `utama()` hanya kalau file ini dipanggil langsung. Kalau fungsinya diimpor file lain, misalnya untuk dites, tidak ada yang ikut berjalan.

## Menjadwalkan di Windows

Buat file `jalankan.bat` di folder yang sama. Isinya dua baris, dan alamat foldernya sesuaikan dengan milikmu:

```
cd /d C:\Users\nama\laporan-rekrutmen
py laporan.py data\pelamar --keluar hasil
```

Klik dua kali untuk memastikan ia berjalan. Setelah itu jadwalkan lewat **Task Scheduler**:

1. Tekan tombol Windows, ketik `Task Scheduler`, lalu buka.
2. Pilih **Create Basic Task**, beri nama `Laporan rekrutmen`.
3. Pilih **Monthly**, tentukan bulan, tanggal, dan jamnya.
4. Pilih **Start a program**, arahkan ke `jalankan.bat`.
5. Klik kanan tugasnya, pilih **Run** untuk mengetes, lalu buka `hasil\catatan.log`.

Bisa juga dengan satu perintah di Command Prompt:

```
schtasks /Create /TN "Laporan rekrutmen" /SC MONTHLY /D 1 /ST 08:00 /TR "C:\Users\nama\laporan-rekrutmen\jalankan.bat"
```

Laptopnya harus menyala saat jadwalnya tiba. Di Properties tugasnya, centang **Run task as soon as possible after a scheduled start is missed** supaya jadwal yang terlewat dijalankan begitu laptop dinyalakan.

## Kalau dijalankan dua kali

Skrip terjadwal suatu hari akan berjalan dua kali di hari yang sama. Supaya aman:

- Tulis ke nama file yang mengandung periodenya, `laporan-2026-12.xlsx`. Dijalankan ulang, filenya tertimpa, bukan bertambah.
- Hitung ulang dari data mentah setiap kali. Jangan menambahkan ke hasil kemarin.
- Jangan mengubah atau memindahkan file sumber sebelum semuanya selesai.

## Kapan sebaiknya tidak diotomatiskan

Hitung dulu. Kalau pekerjaannya 10 menit sebulan dan skripnya butuh 6 jam, kamu baru untung setelah tiga tahun. Otomatisasi layak kalau pekerjaannya sering, langkahnya tetap, dan kesalahannya mahal. Yang paling berharga sering bukan waktu yang dihemat, melainkan hasil yang selalu sama.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Jalan saat diklik, gagal saat dijadwalkan | folder kerjanya berbeda | `cd /d` di file `.bat`, atau alamat lengkap |
| `'py' is not recognized` | Python belum terpasang untuk pengguna itu | pasang ulang, atau tulis alamat lengkap `python.exe` |
| `PermissionError` pada Excel | filenya sedang dibuka | tutup, atau tulis ke nama baru |
| Laporannya jadi, isinya data bulan lalu | file baru belum masuk ke folder | periksa bulan terbaru sebelum menulis |
| Tidak ada yang sadar skripnya mati | tidak ada pemberitahuan | periksa log tiap awal bulan, atau kirim pesan otomatis saat gagal |

## Latihan PY-09

:::soal 9.1 python
Tambahkan pemeriksaan "file terbaru sudah lebih dari 45 hari" ke dalam sebuah fungsi `segar(berkas, hari_ini)`. Bulannya diambil dari nama file. Uji dengan tanggal 1 Oktober dan 1 Desember 2026.
---
def segar(berkas, hari_ini):
    bulan = pd.Timestamp(max(f.stem[-7:] for f in berkas) + "-01")
    akhir = bulan + pd.offsets.MonthEnd(0)
    umur = (pd.Timestamp(hari_ini) - akhir).days
    return umur <= 45, umur

print(segar(berkas, "2026-10-01"))
print(segar(berkas, "2026-12-01"))
:::

:::soal 9.2 python
Buat satu file Excel dengan satu sheet untuk tiap departemen, berisi pelamar departemen itu. Cetak nama sheet dan jumlah barisnya.
---
with pd.ExcelWriter("per-departemen.xlsx", engine="xlsxwriter") as w:
    for dep, bagian_dep in semua.groupby("departemen"):
        bagian_dep.to_excel(w, sheet_name=dep, index=False)
        w.sheets[dep].autofit()
        print(dep, len(bagian_dep))
:::

:::soal 9.3 python
Manajer hanya mau dua kalimat di badan email. Tulis fungsi `kalimat(per_bulan)` yang membandingkan bulan terakhir dengan bulan sebelumnya, lalu cetak hasilnya.
---
def kalimat(t):
    lalu, kini = t.iloc[-2], t.iloc[-1]
    beda = kini["pelamar"] - lalu["pelamar"]
    arah = "naik" if beda > 0 else "turun" if beda < 0 else "tetap"
    return (f"Pelamar {kini['bulan']} ada {kini['pelamar']}, {arah} {abs(beda)} dari bulan sebelumnya. "
            f"Yang diterima {kini['diterima']} orang ({kini['persen']:.1%}).")

print(kalimat(per_bulan))
:::
===KUIS===
?? Apa keuntungan `Path(folder).glob("*.csv")` dibanding menulis nama file satu per satu?
= File baru ikut terbaca tanpa mengubah kode
- File dibaca dua kali lebih cepat
- File yang rusak otomatis dilewati
- Kolomnya otomatis disamakan
> Skripnya mengikuti isi folder, jadi bulan depan tidak ada yang perlu diedit.
?? Kenapa nama file ditempelkan sebagai kolom saat digabung?
= Supaya baris yang bermasalah bisa dilacak ke sumbernya
- Supaya jumlah kolomnya sama
- Supaya pandas tahu urutan bulannya
- Supaya datanya tidak dianggap kembar saat file digabungkan
> Pertanyaan "ini dari mana" pasti muncul. Lebih murah menyimpan jawabannya sejak awal.
?? Kenapa skrip terjadwal memakai `logging`, bukan `print`?
= Tidak ada layar yang bisa dibaca saat ia berjalan
- `print` tidak bisa dipakai di dalam file berakhiran `.py`
- `logging` membuat skrip lebih cepat
- Windows melarang `print`
> Catatan di file bisa dibuka kapan saja, lengkap dengan waktu dan pesan errornya.
?? Skrip berjalan lancar saat diklik, tapi gagal dari Task Scheduler karena file tidak ditemukan. Penyebab paling mungkin?
= Folder kerjanya berbeda
- Python-nya versi lama
- Filenya terlalu besar
- Jadwalnya terlalu pagi
> Tambahkan `cd /d` di file `.bat`, atau pakai alamat lengkap.
?? Apa arti `sys.exit(1)`?
= Memberi tahu sistem bahwa skripnya gagal
- Menjalankan skripnya satu kali lagi dari awal
- Menutup satu file yang terbuka
- Berhenti selama satu detik
> Kode 0 berarti berhasil, selain itu gagal. Task Scheduler menampilkan kode ini.
?? Bagaimana membuat skrip aman dijalankan dua kali di bulan yang sama?
= Menulis ke nama file per periode dan menghitung dari data mentah
- Menambahkan hasil baru di bawah hasil lama
- Menghapus data mentah setelah dibaca
- Menunggu sampai bulan berikutnya sebelum menjalankannya sekali lagi
> Dijalankan ulang, hasilnya tertimpa dengan isi yang sama.
?? Pemeriksa datamu selalu melaporkan "aman". Apa yang perlu dilakukan sebelum mempercayainya?
= Memberinya data yang sengaja dirusak
- Menjalankannya setiap jam
- Menambah lebih banyak kolom
- Menghapusnya supaya skrip lebih cepat
> Pemeriksa yang tidak pernah terbukti menangkap kesalahan belum tentu bekerja.
?? Apa gunanya `if __name__ == "__main__":`?
= Bagian itu hanya berjalan kalau filenya dipanggil langsung
- Bagian itu berjalan lebih dulu daripada yang lain
- Bagian itu hanya berjalan di Windows
- Bagian itu melindungi file dari perubahan
> Fungsi di file yang sama tetap bisa diimpor untuk dites tanpa ikut membuat laporan.
?? Penerima laporan sering bingung melihat 0,2758. Perbaikan yang tepat?
= Memberi format persen di Excel, nilainya tetap angka
- Mengubahnya jadi teks "27,6%"
- Mengalikannya 100 lalu menulis "persen" di judul
- Membulatkannya jadi 0,3
> Dengan format angka, tampilannya enak dibaca dan masih bisa dihitung.
?? Pekerjaan 10 menit yang dilakukan sekali setahun. Sebaiknya diotomatiskan?
= Tidak, waktunya tidak akan kembali
- Ya, semua pekerjaan rutin harus otomatis
- Ya, asal memakai Python
- Tidak, karena Python tidak bisa dijadwalkan tahunan
> Utamakan pekerjaan yang sering, langkahnya tetap, dan mahal kalau salah.
