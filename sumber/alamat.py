"""Alamat yang ditulis di dalam materi, notebook, dan situs. Cukup diganti di sini, lalu bangun ulang.

Selama domainnya belum aktif, situs jualan dipasang di GitHub Pages dengan alamat lain:
    ALAMAT_JUALAN=https://sanclorance-creator.github.io/belajar-data-hr/belajar/ python sumber/bangun.py"""
import os

LENGKAP = 'https://kelas.santosaacademy.online/'       # situs lengkap, dikunci kode akses
JUALAN = os.environ.get('ALAMAT_JUALAN', 'https://belajar.santosaacademy.online/')      # situs jualan: level Beginner dan penawarannya

# File dan API latihan harus bisa diunduh Python tanpa login, jadi tempatnya di situs jualan yang terbuka untuk semua orang.
DATA = JUALAN + 'latihan/'
API = DATA + 'api/'
