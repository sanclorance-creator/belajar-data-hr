"""Data mentah -> data bersih -> ringkasan yang dipakai aplikasi.

Pakai: py siapkan.py
"""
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


def headcount(df: pd.DataFrame, tanggal: pd.Timestamp) -> int:
    """Jumlah karyawan pada akhir hari itu."""
    masuk = df["tanggal_masuk"] <= tanggal
    belum_keluar = df["tanggal_keluar"].isna() | (df["tanggal_keluar"] > tanggal)
    return int((masuk & belum_keluar).sum())


def turnover(df: pd.DataFrame, tahun: int, sampai: str | None = None) -> float:
    """Persen yang keluar dibagi rata-rata headcount awal dan akhir."""
    awal = pd.Timestamp(tahun - 1, 12, 31)
    akhir = pd.Timestamp(sampai) if sampai else pd.Timestamp(tahun, 12, 31)
    keluar = df["tanggal_keluar"].between(awal, akhir, inclusive="right").sum()
    rata = (headcount(df, awal) + headcount(df, akhir)) / 2
    return round(float(keluar) / rata * 100, 1) if rata else 0.0


def per_bulan(df: pd.DataFrame, mulai: str, sampai: str) -> pd.DataFrame:
    akhir_bulan = pd.date_range(mulai, sampai, freq="ME")
    bulan = akhir_bulan.to_period("M")
    return pd.DataFrame({
        "bulan": bulan.astype(str),
        "karyawan": [headcount(df, t) for t in akhir_bulan],
        "masuk": [(df["tanggal_masuk"].dt.to_period("M") == b).sum() for b in bulan],
        "keluar": [(df["tanggal_keluar"].dt.to_period("M") == b).sum() for b in bulan],
    })


def utama() -> None:
    df = baca(MENTAH)
    masalah = periksa(df)
    if masalah:
        raise SystemExit("Data ditolak: " + "; ".join(masalah))
    BERSIH.mkdir(parents=True, exist_ok=True)
    kolom = ["id", "gender", "departemen", "level", "kota", "tanggal_masuk",
             "tanggal_keluar", "status", "alasan_keluar", "skor_engagement"]
    df[kolom].to_csv(BERSIH / "karyawan.csv", index=False)      # tanpa nama dan gaji
    print(f"{len(df)} baris siap di {BERSIH}")


if __name__ == "__main__":
    utama()
