"""Ujian praktik: membaca sumber/praktik/<jalur>-l<level>.md dan menghitung semua kuncinya dari file latihan.

Format satu soal:
    @@ Judul
    Teks soal (markdown).
    ? Label | angka:1 | ekspresi Python | satuan        jawaban angka, 1 desimal. angka:1~0.3 mengatur sendiri batas selisihnya
    ? Label | teks | ekspresi Python | cara lain;lainnya jawaban teks. Huruf besar kecil dan spasi diabaikan
    ? Label | pilih | jawaban benar | salah;salah    pilihan dari daftar
    ```sql toko            soal SQL: kuncinya query ini, dijalankan di toko-online.db (tanpa 'toko' berarti kantor.db)
    ! Petunjuk
    > Pembahasan (markdown, sampai akhir soal)

Baris sebelum @@ pertama adalah pengantar halaman."""
import re, json, pathlib, sqlite3, math, random, datetime as dt
import numpy as np, pandas as pd
A = pathlib.Path(__file__).resolve().parent.parent
HARI_INI = pd.Timestamp('2026-12-01')

class Data:
    """Nama-nama yang bisa dipakai di ekspresi kunci. Dimuat saat pertama kali dipakai."""
    PA = 'latihan/latihan-people-analytics.xlsx'; PJ = 'latihan/latihan-penjualan.xlsx'; HL = 'latihan/latihan-hr-lanjutan.xlsx'
    def __init__(s): s.c = {}
    def buku(s, f, n, **k):
        if (f, n) not in s.c: s.c[f, n] = pd.read_excel(A/f, sheet_name=n, **k)
        return s.c[f, n].copy()
    def ns(s):
        d = {'A':A,'pd':pd,'np':np,'math':math,'dt':dt,'HARI_INI':HARI_INI,'T':pd.Timestamp}
        d['K'] = s.buku(s.PA,'Karyawan'); d['R'] = s.buku(s.PA,'Rekrutmen'); d['S'] = s.buku(s.PA,'Survei'); d['X'] = s.buku(s.PA,'Data_Kotor')
        d['J'] = s.buku(s.PJ,'Penjualan'); d['PR'] = s.buku(s.PJ,'Produk'); d['TK'] = s.buku(s.PJ,'Toko'); d['B'] = s.buku(s.PJ,'Bulanan')
        d['LB'] = s.buku(s.HL,'Lembur'); d['PAY'] = s.buku(s.HL,'Payroll').iloc[:8]; d['EX'] = pd.read_csv(A/'latihan/eksperimen-pelatihan.csv')
        d['AK'] = d['K'][d['K'].Status=='Aktif']; d['J']['Bersih'] = d['J'].Jumlah*d['J'].Harga*(1-d['J'].Diskon)
        K, AK = d['K'], d['AK']
        def usia(t, pada=HARI_INI): t = pd.to_datetime(t); return pada.year - t.dt.year - ((t.dt.month > pada.month) | ((t.dt.month == pada.month) & (t.dt.day > pada.day))).astype(int)
        d['usia'] = usia
        for n in ('kantor','toko-online'):
            c = sqlite3.connect(f'file:{A}/latihan/{n}.db?mode=ro', uri=True); d[n[:4]] = (lambda c: lambda q: pd.read_sql(q, c))(c); d[n[:4]+'1'] = (lambda c: lambda q: c.execute(q).fetchone()[0])(c)
        for a, n, i in (('IKB','Iklan',0),('PGB','Pelanggan',0),('BUL','Bulanan',0),('PJB','Penjualan',0),('PRB','Produk',0),('TIM','Tim_Sales',0),('PP','Pipeline',0),('FK','Faktur',0),('LR','Laba_Rugi',1),('AGR','Anggaran',1),('AKT','Anggaran_Kategori',0),('NRC','Neraca',1),('KAS','Arus_Kas',1)):
            x = s.buku('latihan/latihan-bisnis.xlsx', n); d[a] = x.set_index('Akun') if i else x
        p = A/'sumber/praktik/bantu.py'
        if p.exists(): exec(compile(p.read_text('utf8'), str(p), 'exec'), d)
        return d
_ns = None
def ns():
    global _ns
    if _ns is None: _ns = Data().ns()
    return _ns

def hitung(e):
    v = eval(e, ns()); return v.item() if hasattr(v, 'item') else v
def jawab_angka(v, d): return f'{v:,.{d}f}'.replace(',','_').replace('.',',').replace('_','.')

def baca(f, saring=str):
    awal, *potong = re.split(r'^@@ (.+)$', saring(f.read_text('utf8')), flags=re.M); soal = []
    for judul, isi in zip(potong[::2], potong[1::2]):
        s = dict(judul=judul.strip(), isian=[], sql=None, db=None, petunjuk='', bahas='')
        m = re.search(r'^```sql ?(\w*)\n(.*?)^```$', isi, re.S|re.M)
        if m: s['sql'], s['db'] = m[2].strip(), m[1] or 'kantor'; isi = isi.replace(m[0], '')
        if '\n> ' in isi: isi, b = isi.split('\n> ', 1); s['bahas'] = re.sub(r'^> ?', '', b, flags=re.M).strip()
        teks = []
        for L in isi.strip('\n').split('\n'):
            if L.startswith('? '):
                label, jenis, e, *lain = [x.strip() for x in re.split(r' \| ?', L[2:].rstrip())]; ket = lain[0] if lain else ''
                if jenis == 'pilih':   # ? Label | pilih | jawaban benar | salah;salah;salah
                    o = [e]+[x.strip() for x in ket.split(';')]; random.Random(f.stem+judul+label).shuffle(o); s['isian'].append(dict(label=label, t='pilih', k=e, o=o, ket='', tampil=e)); continue
                try: v = hitung(e)
                except Exception as x: raise RuntimeError(f'{f.name}: {judul}: {e}: {x!r}')
                if jenis.startswith('angka'):
                    d, _, tol = jenis[6:].partition('~'); d = int(d or 0); assert v is not None and math.isfinite(float(v)), (f.name, judul, e, v)
                    s['isian'].append(dict(label=label, t='angka', k=round(float(v), 6), tol=float(tol) if tol else .6*10**-d, d=d, ket=ket, tampil=str(int(v)) if label.startswith('Tahun') else jawab_angka(float(v), d)))
                else: s['isian'].append(dict(label=label, t='teks', k=[str(v)]+[x.strip() for x in ket.split(';') if x.strip()], ket='', tampil=str(v)))
            elif L.startswith('! '): s['petunjuk'] = L[2:].strip()
            else: teks.append(L)
        s['teks'] = '\n'.join(teks).strip(); assert s['petunjuk'] and s['bahas'] and (s['isian'] or s['sql']), (f.name, judul)
        # {{0}} di pembahasan diganti jawaban isian ke-0
        s['bahas'] = re.sub(r'\{\{(\d)\}\}', lambda m: s['isian'][int(m[1])]['tampil'], s['bahas']); soal.append(s)
    return awal.strip(), soal

if __name__ == '__main__':
    import sys
    for f in sorted((A/'sumber/praktik').glob('*.md')):
        if sys.argv[1:] and f.stem not in sys.argv[1:]: continue
        _, L = baca(f); print('##', f.stem, len(L))
        for i, s in enumerate(L, 1):
            print(f' {i}. {s["judul"]}:', '; '.join(f'{x["label"]} = {x["tampil"]}' for x in s['isian']) or 'SQL')
            if s['sql']:
                import time; asli = sqlite3.connect(f'file:{A}/latihan/{"toko-online" if s["db"]=="toko" else "kantor"}.db?mode=ro', uri=True); c = sqlite3.connect(':memory:'); asli.backup(c); asli.close(); t = time.time(); q = None
                bagian, buf = [], ''
                for b in s['sql'].splitlines(True):
                    buf += b
                    if sqlite3.complete_statement(buf): bagian.append(buf); buf = ''
                if buf.strip(): bagian.append(buf)
                for b in bagian:
                    r = c.execute(b)
                    if r.description: q = ([x[0] for x in r.description], r.fetchall())
                print('     ', q[0], len(q[1]), 'baris', f'{time.time()-t:.2f}s'); [print('       ', x) for x in q[1][:4]]; c.close()
