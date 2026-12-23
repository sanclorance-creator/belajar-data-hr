# Kesehatan SDM

Aplikasi satu halaman yang menjawab tiga pertanyaan direktur: berapa karyawan kita, berapa yang pergi, dan kenapa.

![Tampilan aplikasi](tampilan.png)

## Temuan utama
- Turnover 2026 (sampai 30 November) 14,5 persen, naik dari 11,9 persen di 2025.
- Sales menyumbang 12 dari 25 orang yang keluar, padahal hanya 16 persen dari karyawan.

## Menjalankan sendiri
1. `py -m venv .venv` lalu `.venv\Scripts\activate`
2. `pip install -r requirements.txt`
3. Taruh `kantor.db` di `data/mentah/`
4. `py siapkan.py` lalu `streamlit run app.py`

## Cara kerjanya
`siapkan.py` memeriksa data, membuang kolom pribadi, dan menghitung ringkasan. `app.py` hanya menampilkan. Rumus turnover diuji di `tests/`.

## Batasan
Data fiktif. Alasan keluar berasal dari wawancara keluar, jadi bisa saja tidak sepenuhnya jujur.
