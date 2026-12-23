import pandas as pd
import pytest
from siapkan import headcount, periksa, turnover


def orang(*baris):
    df = pd.DataFrame(baris, columns=["id", "tanggal_masuk", "tanggal_keluar"])
    for k in ["tanggal_masuk", "tanggal_keluar"]:
        df[k] = pd.to_datetime(df[k])
    df["status"] = ["Aktif" if pd.isna(t) else "Keluar" for t in df["tanggal_keluar"]]
    return df


CONTOH = orang(("A", "2025-01-10", None),
               ("B", "2025-03-01", "2026-06-15"),
               ("C", "2026-02-01", None),
               ("D", "2024-05-05", "2025-12-31"))


@pytest.mark.parametrize("tanggal, harapan", [
    ("2025-12-31", 2),     # D keluar hari itu, jadi sudah tidak dihitung
    ("2026-06-14", 3),
    ("2026-06-15", 2),
])
def test_headcount(tanggal, harapan):
    assert headcount(CONTOH, pd.Timestamp(tanggal)) == harapan


def test_turnover():
    assert turnover(CONTOH, 2026) == 50.0      # 1 keluar / rata-rata (2 + 2) / 2


def test_turnover_tanpa_karyawan():
    assert turnover(CONTOH.iloc[0:0], 2026) == 0.0


def test_id_kembar_ketahuan():
    dobel = pd.concat([CONTOH, CONTOH.head(1)])
    assert periksa(dobel) == ["ada id kembar"]
