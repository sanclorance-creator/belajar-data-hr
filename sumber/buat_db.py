"""Membuat latihan/kantor.db (SQLite) dari latihan-people-analytics.xlsx.
Dipakai oleh lab SQL di halaman dan bisa dibuka di DB Browser for SQLite."""
import sqlite3, pathlib
import pandas as pd

AKAR = pathlib.Path(__file__).resolve().parent.parent
XLSX = AKAR / "latihan/latihan-people-analytics.xlsx"
DB = AKAR / "latihan/kantor.db"

def rapikan(df):
    df = df.rename(columns={k: k.lower() for k in df.columns})
    for k in df.columns:
        if str(df[k].dtype).startswith("datetime"):
            df[k] = df[k].dt.strftime("%Y-%m-%d")
    return df.astype(object).where(df.notna(), None)

def buat():
    DB.unlink(missing_ok=True)
    x = pd.read_excel(XLSX, sheet_name=None)
    con = sqlite3.connect(DB)
    con.executescript("""
    CREATE TABLE karyawan (
      id TEXT PRIMARY KEY, nama TEXT, gender TEXT, tanggal_lahir TEXT, pendidikan TEXT,
      departemen TEXT, level TEXT, kota TEXT, tanggal_masuk TEXT, tanggal_keluar TEXT,
      status TEXT, alasan_keluar TEXT, gaji_pokok INTEGER, rating_kinerja INTEGER,
      skor_engagement REAL, hari_absen_2026 INTEGER, jam_pelatihan_2026 INTEGER);
    CREATE TABLE departemen (
      departemen TEXT PRIMARY KEY, kepala_id TEXT, target_headcount INTEGER);
    CREATE TABLE rekrutmen (
      kandidat_id TEXT PRIMARY KEY, posisi TEXT, departemen TEXT, sumber TEXT, tgl_melamar TEXT,
      tahap_terakhir TEXT, skor_psikotes INTEGER, skor_interview_user REAL, tgl_offer TEXT,
      status_akhir TEXT, tgl_mulai_kerja TEXT);
    CREATE TABLE survei (
      responden TEXT PRIMARY KEY, departemen TEXT, masa_kerja TEXT,
      q1 INTEGER, q2 INTEGER, q3 INTEGER, q4 INTEGER, q5 INTEGER, q6 INTEGER, q7 INTEGER, enps INTEGER);
    CREATE TABLE data_kotor (
      id TEXT, nama TEXT, gender TEXT, departemen TEXT, kota TEXT, tanggal_masuk TEXT, gaji TEXT);
    """)
    for sheet, tabel in [("Karyawan", "karyawan"), ("Rekrutmen", "rekrutmen"), ("Survei", "survei")]:
        df = rapikan(x[sheet]).rename(columns={"enps_0_10": "enps"})
        con.executemany(f"INSERT INTO {tabel} VALUES ({','.join('?' * len(df.columns))})", df.values.tolist())
    kotor = rapikan(pd.read_excel(XLSX, sheet_name="Data_Kotor", dtype=str))
    con.executemany("INSERT INTO data_kotor VALUES (?,?,?,?,?,?,?)", kotor.values.tolist())
    # Tabel tambahan khusus jalur SQL (fiktif). HR belum punya kepala; Legal baru dibentuk dan belum ada orangnya.
    con.executemany("INSERT INTO departemen VALUES (?,?,?)", [
        ("HR", None, 20), ("IT", "KRY-0250", 26), ("Keuangan", "KRY-0090", 22), ("Legal", None, 3),
        ("Marketing", "KRY-0290", 34), ("Operasional", "KRY-0155", 55), ("Sales", "KRY-0051", 35)])
    con.commit(); con.execute("VACUUM"); con.close()

if __name__ == "__main__":
    buat(); print("ok", DB, DB.stat().st_size)
