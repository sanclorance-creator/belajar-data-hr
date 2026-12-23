"""Membuat latihan/latihan-penjualan.xlsx: data grosir fiktif untuk Power Query, model data, skenario, dan peramalan."""
import random, pathlib, subprocess, tempfile, datetime as dt
import openpyxl, xlsxwriter
A = pathlib.Path(__file__).resolve().parent.parent
D = dt.date

TOKO = [('T01', 'Karawang Pusat', 'Karawang', 220, D(2018, 3, 1)), ('T02', 'Cikampek', 'Karawang', 160, D(2020, 7, 1)),
        ('T03', 'Bekasi Timur', 'Bekasi', 180, D(2023, 9, 1)), ('T04', 'Purwakarta', 'Purwakarta', 140, D(2021, 2, 1))]
PRODUK = [('P01', 'Kopi bubuk 165 g', 'Minuman', 16000, 13200, 22), ('P02', 'Teh celup isi 25', 'Minuman', 7500, 5900, 24),
          ('P03', 'Air mineral 1,5 L', 'Minuman', 6000, 4300, 40), ('P04', 'Susu UHT 1 L', 'Minuman', 19500, 16700, 18),
          ('P05', 'Beras 5 kg', 'Sembako', 76000, 70500, 12), ('P06', 'Minyak goreng 2 L', 'Sembako', 38500, 35200, 15),
          ('P07', 'Gula pasir 1 kg', 'Sembako', 18000, 16300, 20), ('P08', 'Mi instan isi 5', 'Makanan', 15500, 13100, 26),
          ('P09', 'Biskuit kaleng', 'Makanan', 52000, 41500, 6), ('P10', 'Sirup 460 ml', 'Minuman', 24000, 18600, 9),
          ('P11', 'Sabun cuci 800 g', 'Rumah tangga', 21000, 16900, 14), ('P12', 'Pasta gigi 190 g', 'Rumah tangga', 17500, 13600, 12)]
LEBARAN = [D(2024, 4, 10), D(2025, 3, 31), D(2026, 3, 20)]
RAMADAN = [(D(2024, 3, 12), D(2024, 4, 9)), (D(2025, 3, 1), D(2025, 3, 30)), (D(2026, 2, 19), D(2026, 3, 19)), (D(2027, 2, 8), D(2027, 3, 9))]   # 2027 perkiraan
MULAI, AKHIR = D(2024, 1, 1), D(2026, 10, 31)

def musim(t, p):
    f = 1.0
    for a, b in RAMADAN:
        if a <= t <= b: f *= {'P10': 2.3, 'P09': 1.7}.get(p, 1.22)
    for l in LEBARAN:
        s = (l - t).days
        if 0 < s <= 12: f *= {'P09': 2.2, 'P10': 1.4}.get(p, 1.2)
        if -9 <= s <= 0: f *= .62
    if t.month == 12 and t.day > 14: f *= 1.15
    if t.month == 7 and t.day < 21: f *= 1.08
    return f

def baris():
    r = random.Random(411); R = []; hari = (AKHIR - MULAI).days + 1; no = 0
    for i in range(hari):
        t = MULAI + dt.timedelta(i); bl = (t.year - 2024)*12 + t.month - 1
        if t.weekday() == 6: continue
        for k, (tid, *_x) in enumerate(TOKO):
            naik = [1 + .007*bl, 1 + .005*bl, .62 + .022*bl, 1 + .006*min(bl, 18) - .021*max(0, bl - 18)][k]
            nota = r.random() < .62*[1.1, .95, 1, .8][k]*min(1.35, musim(t, 'P05'))
            if not nota: continue
            no += 1
            for p in r.sample(PRODUK, r.choices([1, 2, 3, 4], [2, 4, 3, 1])[0]):
                q = max(1, round(p[5]*[1.12, .95, 1.0, .82][k]*naik*musim(t, p[0])*r.lognormvariate(0, .32)))
                h = p[3] if t < D(2025, 1, 1) else round(p[3]*(1.035 if t < D(2026, 1, 1) else 1.075)/500)*500
                dis = r.choices([0, .03, .05, .1], [70, 14, 11, 5])[0]
                R.append((f'N{no:05d}', t, tid, p[0], q, h, dis))
    return R

BULAN = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember']
HARI = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']

def bangun(tujuan, nilai):
    R = baris(); b = xlsxwriter.Workbook(str(tujuan)); b.set_properties({'title': 'Latihan penjualan (fiktif)', 'created': dt.datetime(2026, 12, 1)})
    F = lambda **k: b.add_format({'font_name': 'Calibri', 'font_size': 11, **k})
    fm = {f: F(num_format=f) for f in ('dd/mm/yyyy', '#,##0', '0%', 'mmm yyyy', '0.0%', '0', '0.0', '0.00', '0.000')}; tebal, jud = F(bold=True), F(bold=True, font_size=14)
    kun = {f: F(num_format=f, bg_color='#FFF4C2') for f in ('#,##0', '0.0%', '0')}
    w = b.add_worksheet('Baca_Dulu'); w.set_column(0, 0, 112)
    for i, x in enumerate(['FILE LATIHAN: Grosir Maju (perusahaan FIKTIF)', 'Semua angka dibuat oleh komputer. Dipakai di jalur Excel level Intermediate dan Senior.', '',
              'Penjualan: satu baris = satu produk di satu nota. Harga adalah harga jual saat itu, Diskon berupa persen.',
              'Produk, Toko, Kalender: tabel keterangan (dimensi). Hubungkan lewat Produk_ID, Toko_ID, dan Tanggal. Tanggal Ramadan 2027 masih perkiraan.',
              'Bulanan: penjualan bersih per bulan, dipakai untuk peramalan. Angkanya sama dengan jumlah dari sheet Penjualan.',
              'Toko_Baru: hitungan untung rugi membuka toko kelima. Sel berlatar kuning boleh diubah.', 'Belanja_Stok: soal Solver, berapa dus tiap produk yang sebaiknya dibeli.', '',
              'Anggap "hari ini" = 1 November 2026.']): w.write(i, 0, x, jud if i == 0 else None)
    def tabel(nama, kol, isi, lebar, fmt={}):
        w = b.add_worksheet(nama); w.freeze_panes(1, 0)
        w.add_table(0, 0, len(isi), len(kol)-1, {'name': nama, 'style': 'Table Style Medium 7', 'columns': [{'header': k} for k in kol]})
        for c, l in enumerate(lebar): w.set_column(c, c, l)
        for r, x in enumerate(isi, 1):
            for c, v in enumerate(x):
                f = fm.get(fmt.get(c))
                w.write_datetime(r, c, dt.datetime(v.year, v.month, v.day), f) if isinstance(v, dt.date) else w.write(r, c, v, f)
    tabel('Penjualan', ['Nota', 'Tanggal', 'Toko_ID', 'Produk_ID', 'Jumlah', 'Harga', 'Diskon'], R, [10, 13, 10, 11, 9, 11, 9], {1: 'dd/mm/yyyy', 5: '#,##0', 6: '0%'})
    tabel('Produk', ['Produk_ID', 'Nama', 'Kategori', 'Harga_Modal'], [(p[0], p[1], p[2], p[4]) for p in PRODUK], [11, 22, 15, 13], {3: '#,##0'})
    tabel('Toko', ['Toko_ID', 'Nama_Toko', 'Kabupaten', 'Luas_M2', 'Buka_Sejak'], TOKO, [10, 18, 14, 10, 13], {4: 'dd/mm/yyyy'})
    kal = []; t = D(2024, 1, 1)
    while t <= D(2027, 12, 31):
        kal.append((t, t.year, t.month, BULAN[t.month-1], f'K{(t.month+2)//3}', HARI[t.weekday()], 'Ya' if t.weekday() > 4 else 'Tidak', 'Ya' if any(a <= t <= z for a, z in RAMADAN) else 'Tidak')); t += dt.timedelta(1)
    tabel('Kalender', ['Tanggal', 'Tahun', 'Bulan_Ke', 'Bulan', 'Kuartal', 'Hari', 'Akhir_Pekan', 'Ramadan'], kal, [13, 8, 10, 12, 9, 10, 13, 10], {0: 'dd/mm/yyyy'})
    bl = {}
    for n, t, tk, p, q, h, d in R: bl[t.replace(day=1)] = bl.get(t.replace(day=1), 0) + q*h*(1-d)
    tabel('Bulanan', ['Bulan', 'Penjualan'], [(k, round(v)) for k, v in sorted(bl.items())], [13, 16], {0: 'mmm yyyy', 1: '#,##0'})
    # untung rugi toko kelima
    w = b.add_worksheet('Toko_Baru'); w.set_column(0, 0, 26); w.set_column(1, 1, 16); r = lambda w, sel, f, m=None: w.write_formula(sel, f, m, nilai.get((w.name, sel), 0))
    w.write('A1', 'Asumsi', tebal); w.write('A11', 'Hasil', tebal)
    for i, (a, v, f) in enumerate([('Pelanggan per hari', 180, '#,##0'), ('Belanja rata-rata', 42000, '#,##0'), ('Margin kotor', .145, '0.0%'), ('Hari buka per bulan', 30, '0'), ('Sewa per bulan', 12000000, '#,##0'), ('Gaji 3 orang', 16800000, '#,##0'), ('Listrik dan lain-lain', 3500000, '#,##0'), ('Modal awal', 250000000, '#,##0')], 2): w.write(f'A{i}', a); w.write(f'B{i}', v, kun[f])
    for i, (a, f) in enumerate([('Omzet per bulan', '=B2*B3*B5'), ('Laba kotor', '=B12*B4'), ('Biaya tetap', '=SUM(B6:B8)'), ('Laba bersih per bulan', '=B13-B14'), ('Balik modal (bulan)', '=IF(B15>0,B9/B15,"tidak pernah")')], 12): w.write(f'A{i}', a, tebal if i == 15 else None); r(w, f'B{i}', f, F(num_format='#,##0', bold=i == 15))
    # soal solver
    w = b.add_worksheet('Belanja_Stok')
    for c, l in enumerate([17, 13, 14, 12, 9, 10, 11, 14, 14, 10]): w.set_column(c, c, l)
    for c, x in enumerate(['Produk', 'Laba per dus', 'Modal per dus', 'Volume (m3)', 'Minimal', 'Maksimal', 'Beli (dus)', 'Laba', 'Modal', 'Volume']): w.write(0, c, x, tebal)
    for i, (n, l, m, v, lo, hi) in enumerate([('Kopi bubuk', 67200, 316800, .030, 20, 120), ('Beras', 22000, 282000, .036, 40, 160), ('Minyak goreng', 19800, 211200, .022, 30, 150), ('Mi instan', 28800, 157200, .045, 40, 200), ('Biskuit kaleng', 63000, 249000, .052, 10, 80)], 2):
        w.write(f'A{i}', n); w.write(f'B{i}', l, fm['#,##0']); w.write(f'C{i}', m, fm['#,##0']); w.write(f'D{i}', v, fm['0.000']); w.write(f'E{i}', lo); w.write(f'F{i}', hi); w.write(f'G{i}', lo, kun['0'])
        r(w, f'H{i}', f'=G{i}*B{i}', fm['#,##0']); r(w, f'I{i}', f'=G{i}*C{i}', fm['#,##0']); r(w, f'J{i}', f'=G{i}*D{i}', fm['0.00'])
    w.write('A7', 'Total', tebal); w.write('A8', 'Batas')
    for c, f in zip('GHIJ', ('0', '#,##0', '#,##0', '0.00')): r(w, f'{c}7', f'=SUM({c}2:{c}6)', F(bold=True, num_format=f))
    w.write('I8', 100000000, kun['#,##0']); w.write('J8', 14, kun['0']); b.close(); return len(R)

def buat():
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t); bangun(t/'a.xlsx', {}); w = openpyxl.load_workbook(t/'a.xlsx')
        for n in w.sheetnames:
            if n not in ('Toko_Baru', 'Belanja_Stok'): del w[n]
        w.save(t/'a.xlsx'); (t/'o').mkdir()
        subprocess.run(['soffice', '--headless', f'-env:UserInstallation=file://{t}/p', '--convert-to', 'xlsx', '--outdir', str(t/'o'), str(t/'a.xlsx')], check=True, capture_output=True)
        w = openpyxl.load_workbook(t/'o/a.xlsx', data_only=True); nilai = {(s.title, c.coordinate): c.value for s in w for x in s.iter_rows() for c in x if c.value is not None}
    return bangun(A/'latihan/latihan-penjualan.xlsx', nilai)

if __name__ == '__main__': print(buat())
