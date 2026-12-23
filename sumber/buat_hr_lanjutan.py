"""Membuat latihan/latihan-hr-lanjutan.xlsx: lembur, payroll, slip gaji, bobot jabatan, dan rencana tenaga kerja.

Rumusnya hidup. Nilainya dihitung LibreOffice lebih dulu supaya tetap tampil di Protected View Excel."""
import pathlib, subprocess, tempfile, datetime as dt, sys
import xlsxwriter, openpyxl
A = pathlib.Path(__file__).resolve().parent.parent; TUJUAN = A/'latihan/latihan-hr-lanjutan.xlsx'
D = dt.date

TER = {'A': [(5.4,0),(5.65,.25),(5.95,.5),(6.3,.75),(6.75,1),(7.5,1.25),(8.55,1.5),(9.65,1.75),(10.05,2),(10.35,2.25),(10.7,2.5),(11.05,3),(11.6,3.5),(12.5,4),(13.75,5),(15.1,6),(16.95,7),(19.75,8),(24.15,9),(26.45,10),(28,11),(30.05,12),(32.4,13),(35.4,14),(39.1,15),(43.85,16),(47.8,17),(51.4,18),(56.3,19),(62.2,20),(68.6,21),(77.5,22),(89,23),(103,24),(125,25),(157,26),(206,27),(337,28),(454,29),(550,30),(695,31),(910,32),(1400,33),(None,34)],
 'B': [(6.2,0),(6.5,.25),(6.85,.5),(7.3,.75),(9.2,1),(10.75,1.5),(11.25,2),(11.6,2.5),(12.6,3),(13.6,4),(14.95,5),(16.4,6),(18.45,7),(21.85,8),(26,9),(27.7,10),(29.35,11),(31.45,12),(33.95,13),(37.1,14),(41.1,15),(45.8,16),(49.5,17),(53.8,18),(58.5,19),(64,20),(71,21),(80,22),(93,23),(109,24),(129,25),(163,26),(211,27),(374,28),(459,29),(555,30),(704,31),(957,32),(1405,33),(None,34)],
 'C': [(6.6,0),(6.95,.25),(7.35,.5),(7.8,.75),(8.85,1),(9.8,1.25),(10.95,1.5),(11.2,1.75),(12.05,2),(12.95,3),(14.15,4),(15.55,5),(17.05,6),(19.5,7),(22.7,8),(26.6,9),(28.1,10),(30.1,11),(32.6,12),(35.4,13),(38.9,14),(43,15),(47.4,16),(51.2,17),(55.8,18),(60.4,19),(66.7,20),(74.5,21),(83.2,22),(95.6,23),(110,24),(134,25),(169,26),(221,27),(390,28),(463,29),(561,30),(709,31),(965,32),(1419,33),(None,34)]}
def kisaran(k):
    bawah, out = 0, []
    for atas, t in TER[k]:
        out.append((bawah, t/100)); bawah = round((atas or 0)*1e6) + 1
    return out

ORANG = [('G01', 'Rina Santoso', 'TK/0', 8000000, 500000, 20), ('G02', 'Bagas Pratama', 'K/1', 9500000, 750000, 21), ('G03', 'Ayu Lestari', 'TK/0', 5700000, 0, 21), ('G04', 'Wahyu Halim', 'K/3', 12500000, 1500000, 20),
         ('G05', 'Putri Harahap', 'K/0', 6200000, 300000, 19), ('G06', 'Dimas Saputra', 'TK/1', 7100000, 250000, 21), ('G07', 'Maya Siregar', 'K/2', 15500000, 2500000, 21), ('G08', 'Yusuf Nugroho', 'K/1', 5800000, 200000, 18)]
LEMBUR = [(3, 'G02', 'Kerja', 3), (4, 'G03', 'Kerja', 2), (4, 'G08', 'Kerja', 4), (5, 'G02', 'Kerja', 1), (7, 'G06', 'Libur', 5), (7, 'G08', 'Libur', 9), (10, 'G03', 'Kerja', 3), (11, 'G01', 'Kerja', 2), (12, 'G08', 'Kerja', 3),
          (14, 'G06', 'Libur', 8), (17, 'G02', 'Kerja', 4), (18, 'G05', 'Kerja', 2), (19, 'G03', 'Kerja', 1), (20, 'G08', 'Kerja', 2), (24, 'G01', 'Kerja', 3), (25, 'G06', 'Kerja', 2), (26, 'G05', 'Kerja', 4), (28, 'G03', 'Libur', 10)]
JABATAN = [('Admin HR', 2, 2, 1, 1, 6200000), ('Rekruter', 3, 3, 2, 1, 7800000), ('Analis Data', 4, 4, 2, 1, 9600000), ('Supervisor Gudang', 3, 3, 3, 3, 9100000), ('Operator Gudang', 1, 1, 1, 4, 5700000), ('Supervisor Sales', 3, 4, 4, 2, 13200000), ('Manajer Keuangan', 5, 5, 5, 1, 26500000), ('Staf Pajak', 4, 3, 2, 1, 8300000)]
RENCANA = [('HR', 20, 20, .05, 9500000), ('IT', 23, 26, .10, 11900000), ('Keuangan', 21, 22, .06, 11900000), ('Legal', 0, 3, .05, 12000000), ('Marketing', 34, 34, .14, 12700000), ('Operasional', 53, 55, .09, 9000000), ('Sales', 28, 35, .32, 9700000)]

def bangun(tujuan, nilai):
    b = xlsxwriter.Workbook(str(tujuan)); b.set_properties({'title': 'Latihan HR lanjutan (fiktif)', 'created': dt.datetime(2026, 12, 1)})
    F = lambda **k: b.add_format({'font_name': 'Calibri', 'font_size': 11, **k})
    kep = F(bold=True, bg_color='#7A1F2B', font_color='white', text_wrap=True, valign='vcenter', border=1, border_color='#D9D9D9'); rp = F(num_format='#,##0'); ps = F(num_format='0.0%'); ps2 = F(num_format='0.00%'); tg = F(num_format='dd/mm/yyyy'); d1 = F(num_format='0.0'); d2 = F(num_format='0.00')
    kun = F(bg_color='#FFF4C2'); kunrp = F(bg_color='#FFF4C2', num_format='#,##0'); kunps = F(bg_color='#FFF4C2', num_format='0%'); teb = F(bold=True); tebrp = F(bold=True, num_format='#,##0', top=1); jud = F(bold=True, font_size=14); ket = F(font_color='#666666', italic=True)
    class L:
        def __init__(s, nama, lebar): s.n = nama; s.w = b.add_worksheet(nama); [s.w.set_column(i, i, l) for i, l in enumerate(lebar)]
        def t(s, sel, v, f=None): s.w.write(sel, v, f)
        def tg(s, sel, v): s.w.write_datetime(sel, dt.datetime(v.year, v.month, v.day), tg)
        def r(s, sel, rumus, f=None): s.w.write_formula(sel, rumus, f, nilai.get((s.n, sel), 0))
        def kepala(s, baris, judul):
            s.w.set_row(baris-1, 32)
            for i, j in enumerate(judul): s.w.write(baris-1, i, j, kep)
    s = L('Baca_Dulu', [112])
    for i, x in enumerate(['LATIHAN HR LANJUTAN: PT Kantor Maju Bersama (FIKTIF)', '', 'Lembur: catatan lembur November 2026. Kolom Pengali sudah berisi rumus.', 'Payroll: hitungan gaji delapan orang, dari gaji pokok sampai yang ditransfer.', 'TER: tarif efektif bulanan PPh 21 menurut PP 58/2023, kategori A, B, dan C.',
        'Slip: ganti kode di sel kuning, slipnya berubah.', 'Bobot_Jabatan: menilai jabatan dengan sistem poin.', 'Rencana_Orang: kebutuhan perekrutan dan anggaran 2027.', '', 'Sel berlatar kuning boleh diubah. Sisanya rumus.',
        'Tarif iuran dan pajak sesuai aturan yang berlaku per Desember 2026. Periksa lagi sebelum dipakai untuk payroll sungguhan.']): s.t(f'A{i+1}', x, jud if i == 0 else None)
    # lembur
    s = L('Lembur', [13, 10, 12, 8, 10]); s.kepala(1, ['Tanggal', 'Kode', 'Hari', 'Jam', 'Pengali']); s.w.freeze_panes(1, 0)
    for i, (h, k, j, jam) in enumerate(LEMBUR, 2):
        s.tg(f'A{i}', D(2026, 11, h)); s.t(f'B{i}', k); s.t(f'C{i}', j); s.t(f'D{i}', jam, kun)
        s.r(f'E{i}', f'=IF(C{i}="Kerja",1.5*MIN(D{i},1)+2*MAX(D{i}-1,0),2*MIN(D{i},8)+3*MAX(MIN(D{i},9)-8,0)+4*MAX(D{i}-9,0))', d1)
    n = len(LEMBUR) + 1
    # ter
    s = L('TER', [15, 9, 3, 15, 9, 3, 15, 9]); s.w.freeze_panes(1, 0)
    for c, k in zip((0, 3, 6), 'ABC'):
        s.w.write(0, c, f'{k}: bruto mulai', kep); s.w.write(0, c+1, 'Tarif', kep)
        for i, (bw, t) in enumerate(kisaran(k), 1): s.w.write(i, c, bw, rp); s.w.write(i, c+1, t, ps2)
    # payroll
    K = ['Kode', 'Nama', 'Status', 'Kategori TER', 'Gaji pokok', 'Tunjangan tetap', 'Hari hadir', 'Uang makan & transport', 'Pengali lembur', 'Upah lembur', 'Dibayar kotor', 'Iuran perusahaan yang kena pajak', 'Bruto pajak', 'Tarif TER', 'PPh 21', 'BPJS Kes 1%', 'JHT 2%', 'JP 1%', 'Jumlah potongan', 'Diterima', 'Biaya perusahaan']
    s = L('Payroll', [7, 17, 8, 9, 12, 12, 8, 13, 9, 12, 13, 14, 13, 8, 11, 10, 10, 10, 12, 13, 14]); s.kepala(1, K); s.w.set_row(0, 48); s.w.freeze_panes(1, 2)
    for i, (k, nm, st, gp, tt, hd) in enumerate(ORANG, 2):
        s.t(f'A{i}', k); s.t(f'B{i}', nm); s.t(f'C{i}', st, kun); s.r(f'D{i}', f'=IF(OR(C{i}="TK/0",C{i}="TK/1",C{i}="K/0"),"A",IF(C{i}="K/3","C","B"))')
        s.t(f'E{i}', gp, kunrp); s.t(f'F{i}', tt, kunrp); s.t(f'G{i}', hd, kun); s.r(f'H{i}', f'=G{i}*45000', rp)
        s.r(f'I{i}', f'=SUMIFS(Lembur!$E$2:$E${n},Lembur!$B$2:$B${n},A{i})', d1); s.r(f'J{i}', f'=ROUND((E{i}+F{i})/173*I{i},0)', rp); s.r(f'K{i}', f'=E{i}+F{i}+H{i}+J{i}', rp)
        s.r(f'L{i}', f'=ROUND(MIN(E{i}+F{i},12000000)*4%+(E{i}+F{i})*(0.24%+0.3%),0)', rp); s.r(f'M{i}', f'=K{i}+L{i}', rp)
        s.r(f'N{i}', f'=IF(D{i}="A",LOOKUP(M{i},TER!$A$2:$A$45,TER!$B$2:$B$45),IF(D{i}="B",LOOKUP(M{i},TER!$D$2:$D$41,TER!$E$2:$E$41),LOOKUP(M{i},TER!$G$2:$G$42,TER!$H$2:$H$42)))', ps2)
        s.r(f'O{i}', f'=ROUNDDOWN(M{i}*N{i},0)', rp); s.r(f'P{i}', f'=MIN(E{i}+F{i},12000000)*1%', rp); s.r(f'Q{i}', f'=(E{i}+F{i})*2%', rp); s.r(f'R{i}', f'=MIN(E{i}+F{i},11086300)*1%', rp)
        s.r(f'S{i}', f'=SUM(O{i}:R{i})', rp); s.r(f'T{i}', f'=K{i}-S{i}', rp); s.r(f'U{i}', f'=K{i}+L{i}+(E{i}+F{i})*3.7%+MIN(E{i}+F{i},11086300)*2%', rp)
    z = len(ORANG) + 1; s.t(f'B{z+1}', 'Total', teb)
    for c in 'EFHJKLMOPQRSTU': s.r(f'{c}{z+1}', f'=SUM({c}2:{c}{z})', tebrp)
    # slip
    s = L('Slip', [30, 16, 4, 26, 16]); s.t('A1', 'PT Kantor Maju Bersama', jud); s.t('A2', 'Slip gaji November 2026', ket); s.t('A4', 'Kode karyawan', teb); s.t('B4', 'G01', F(bg_color='#FFF4C2', bold=True, align='center'))
    g = lambda c: f'=INDEX(Payroll!${c}$2:${c}${z},MATCH($B$4,Payroll!$A$2:$A${z},0))'
    s.t('A5', 'Nama'); s.r('B5', g('B')); s.t('A6', 'Status pajak'); s.r('B6', g('C'))
    s.t('A8', 'Diterima', kep); s.t('B8', '', kep); s.t('D8', 'Dipotong', kep); s.t('E8', '', kep)
    for i, (t, c) in enumerate([('Gaji pokok', 'E'), ('Tunjangan tetap', 'F'), ('Uang makan & transport', 'H'), ('Upah lembur', 'J')], 9): s.t(f'A{i}', t); s.r(f'B{i}', g(c), rp)
    for i, (t, c) in enumerate([('PPh 21', 'O'), ('BPJS Kesehatan', 'P'), ('Jaminan Hari Tua', 'Q'), ('Jaminan Pensiun', 'R')], 9): s.t(f'D{i}', t); s.r(f'E{i}', g(c), rp)
    s.t('A13', 'Jumlah', teb); s.r('B13', '=SUM(B9:B12)', tebrp); s.t('D13', 'Jumlah', teb); s.r('E13', '=SUM(E9:E12)', tebrp); s.t('A15', 'Ditransfer', jud); s.r('B15', '=B13-E13', F(bold=True, font_size=14, num_format='#,##0')); s.t('A17', 'Rahasia. Hanya untuk karyawan yang bersangkutan.', ket)
    s.w.data_validation('B4', {'validate': 'list', 'source': f'=Payroll!$A$2:$A${z}'})
    # bobot jabatan
    s = L('Bobot_Jabatan', [21, 13, 13, 13, 13, 9, 9, 13, 14, 11]); s.t('A1', 'Bobot faktor', teb)
    for c, t, v in zip('BCDE', ['Pengetahuan', 'Masalah', 'Tanggung jawab', 'Kondisi kerja'], [.35, .25, .30, .10]): s.t(f'{c}1', t, kep); s.t(f'{c}2', v, kunps)
    s.t('A2', 'Persen (jumlah harus 100%)'); s.r('F2', '=SUM(B2:E2)', ps); s.kepala(4, ['Jabatan', 'Pengetahuan', 'Masalah', 'Tanggung jawab', 'Kondisi kerja', 'Poin', 'Grade', 'Gaji sekarang', 'Gaji menurut garis', 'Selisih'])
    for i, (j, *f, gj) in enumerate(JABATAN, 5):
        s.t(f'A{i}', j)
        for c, v in zip('BCDE', f): s.t(f'{c}{i}', v, kun)
        s.r(f'F{i}', f'=ROUND(SUMPRODUCT($B$2:$E$2,B{i}:E{i})*200,0)', rp); s.r(f'G{i}', f'=IF(F{i}<400,1,IF(F{i}<600,2,IF(F{i}<800,3,4)))'); s.t(f'H{i}', gj, kunrp)
        q = len(JABATAN) + 4; s.r(f'I{i}', f'=ROUND(EXP(INTERCEPT(LN($H$5:$H${q}),$F$5:$F${q})+SLOPE(LN($H$5:$H${q}),$F$5:$F${q})*F{i}),-4)', rp); s.r(f'J{i}', f'=H{i}/I{i}-1', ps)
    s.t(f'A{q+2}', 'Nilai tiap faktor 1 (rendah) sampai 5 (tinggi). Poin = nilai tertimbang x 200, jadi rentangnya 200 sampai 1.000.', ket)
    # rencana orang
    s = L('Rencana_Orang', [15, 11, 11, 11, 11, 11, 13, 15, 16]); s.t('A1', 'Asumsi', teb)
    for i, (t, v, f) in enumerate([('Beban di luar gaji pokok', .23, kunps), ('Biaya merekrut per orang', 6500000, kunrp), ('Kenaikan gaji 2027', .06, kunps), ('Rata-rata bulan terisi untuk orang baru', 6, kun)], 2): s.t(f'A{i}', t); s.w.write(f'D{i}', v, f)
    s.kepala(7, ['Departemen', 'Orang sekarang', 'Target akhir 2027', 'Turnover diperkirakan', 'Akan keluar', 'Perlu direkrut', 'Rata-rata gaji', 'Biaya gaji 2027', 'Biaya merekrut'])
    for i, (dp, now, tar, to, gj) in enumerate(RENCANA, 8):
        s.t(f'A{i}', dp); s.t(f'B{i}', now, kun); s.t(f'C{i}', tar, kun); s.w.write(f'D{i}', to, kunps); s.r(f'E{i}', f'=ROUND(D{i}*(B{i}+C{i})/2,0)'); s.r(f'F{i}', f'=MAX(C{i}-B{i}+E{i},0)'); s.t(f'G{i}', gj, kunrp)
        s.r(f'H{i}', f'=((B{i}-E{i}/2)*12+(F{i}*$D$5))*G{i}*(1+$D$4)*(1+$D$2)', rp); s.r(f'I{i}', f'=F{i}*$D$3', rp)
    e = len(RENCANA) + 7; s.t(f'A{e+1}', 'Total', teb)
    for c in 'BCEFHI': s.r(f'{c}{e+1}', f'=SUM({c}8:{c}{e})', tebrp)
    b.close()

def buat():
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t); bangun(t/'a.xlsx', {}); openpyxl.load_workbook(t/'a.xlsx').save(t/'a.xlsx'); (t/'o').mkdir()   # openpyxl membuang nilai lama supaya dihitung ulang
        subprocess.run(['soffice', '--headless', f'-env:UserInstallation=file://{t}/p', '--convert-to', 'xlsx', '--outdir', str(t/'o'), str(t/'a.xlsx')], check=True, capture_output=True)
        w = openpyxl.load_workbook(t/'o/a.xlsx', data_only=True); nilai = {(s.title, c.coordinate): c.value for s in w for r in s.iter_rows() for c in r if c.value is not None}
    bangun(TUJUAN, nilai); return nilai

if __name__ == '__main__':
    v = buat()
    for s, r, c in (('Payroll', range(1, 11), 'BCDIJKLMNOSTU'), ('Slip', range(4, 16), 'ABDE'), ('Bobot_Jabatan', range(4, 13), 'AFGHIJ'), ('Rencana_Orang', range(7, 16), 'ABCDEFGHI'), ('Lembur', range(1, 20), 'BCDE')):
        print('==', s)
        for i in r: print(' | '.join(str(v.get((s, f'{k}{i}'), '')) for k in c))
