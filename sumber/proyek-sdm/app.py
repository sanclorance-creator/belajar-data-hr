"""Aplikasi kesehatan SDM. Jalankan: streamlit run app.py"""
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
