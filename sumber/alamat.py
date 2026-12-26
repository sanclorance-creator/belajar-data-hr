"""Alamat yang ditulis di dalam materi, notebook, dan situs. Cukup diganti di sini, lalu bangun ulang.

Situs jualan ada di halaman depan santosaacademy.online (repo SantosaAcademy). Untuk mencobanya di alamat lain:
    ALAMAT_JUALAN=https://contoh.com/ python sumber/bangun.py"""
import os

LENGKAP = 'https://kelas.santosaacademy.online/'       # situs lengkap, dikunci kode akses
JUALAN = os.environ.get('ALAMAT_JUALAN', 'https://santosaacademy.online/')      # situs jualan: level Beginner dan penawarannya

# File dan API latihan harus bisa diunduh Python tanpa login, jadi tempatnya di situs jualan yang terbuka untuk semua orang.
DATA = JUALAN + 'latihan/'
API = DATA + 'api/'
