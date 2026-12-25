"""Proyek tanpa panduan: membaca sumber/proyek/*.md. Semua angka, tabel contoh, dan grafiknya dihitung dari file latihan.

Kepala file: 'kunci: nilai' per baris (judul, tingkat, jam, alat, ringkas, dari). Lalu bagian-bagian '=== NAMA':
  PESAN, SERAHKAN, DATA, CONTOH   markdown
  ANGKA     ? label | angka:1 | ekspresi | satuan      (sama dengan ujian praktik)
  PETUNJUK  beberapa petunjuk, dipisah '---', dari yang paling umum
  RUBRIK    satu baris satu butir
Di CONTOH: {{0}} = jawaban angka kunci ke-0, {{=ekspresi|desimal}} = hitungan lain,
[[batang judul | ekspresi dict/Series | desimal | yang disorot;.. | keterangan]] dan [[garis judul | ekspresi DataFrame | desimal | keterangan]]."""
import re, html, math, pathlib, random
import pandas as pd
import ujian_praktik as U
from gambar import T, R, P, bungkus
S = pathlib.Path(__file__).resolve().parent
angka = lambda v, d: U.jawab_angka(float(v), int(d))

def batang(judul, e, d, sorot, ket):
    v = dict(eval(e, U.ns())); sorot = [x.strip() for x in sorot.split(';')]; assert all(x in v for x in sorot), (sorot, list(v)); m = max(v.values()); kiri = 10+7.4*max(len(k) for k in v); lebar = 620-kiri-70
    s = T(0, 14, judul, 'g-tb')
    for i, (k, x) in enumerate(v.items()):
        y = 32+i*34; w = max(x/m*lebar, 2); s += T(kiri-10, y+16, k, 'g-tm', 'end')+R(kiri, y, w, 23, 'g-sor' if k in sorot else 'g-w3')+T(kiri+w+8, y+16, angka(x, d), 'g-tb' if k in sorot else 'g-tm')
    return bungkus(620, 34+len(v)*34, s, judul+': '+', '.join(f'{k} {angka(x,d)}' for k, x in v.items())+'.', html.escape(ket))

def garis(judul, e, d, ket):
    t = eval(e, U.ns()); m = t.max().max()*1.12; n = len(t); a, b, atas, dasar = 14, 636-7.9*max(map(len, t.columns)), 40, 220; X = lambda i: a+(b-a)*i/(n-1); Y = lambda v: dasar-(dasar-atas)*v/m; s = T(0, 14, judul, 'g-tb')+P(f'M{a-6} {dasar}H{b+6}', 'g-put', False)
    for j, k in enumerate(t.columns):
        y = t[k].tolist(); s += f'<path class="g-grs{"" if j==0 else " g-grs--2"}" d="'+' '.join(f'{"M" if i==0 else "L"}{X(i):.1f} {Y(v):.1f}' for i, v in enumerate(y))+'"/>'
        s += ''.join(f'<circle class="g-ttk{"" if j==0 else " g-ttk--2"}" cx="{X(i):.1f}" cy="{Y(v):.1f}" r="3.4"/>' for i, v in enumerate(y))
        for i in sorted({0, n-1, y.index(max(y)), y.index(min(y))}):
            dekat = any(k2 != k and abs(Y(t[k2].iloc[i])-Y(y[i])) < 22 and (t[k2].iloc[i], -list(t.columns).index(k2)) > (y[i], -j) for k2 in t.columns)   # garis lain persis di atasnya: angkanya ditaruh di bawah
            if dekat and Y(y[i])+20 > dasar-2: continue
            s += T(X(i), Y(y[i])+(20 if dekat else -10), angka(y[i], d), 'g-tm', 'start' if i==0 else 'middle')
    # nama garis di ujungnya, digeser kalau berdekatan
    u = sorted(((Y(t[k].iloc[-1]), j, k) for j, k in enumerate(t.columns)));
    if len(u)==2 and u[1][0]-u[0][0] < 18: u[1] = (u[0][0]+18, *u[1][1:])
    s += ''.join(T(b+14, y+4, k, 'g-tb' if j==0 else 'g-tm') for y, j, k in u)+''.join(T(X(i), dasar+20, k, 'g-tm', 'middle') for i, k in enumerate(t.index))
    return bungkus(660, dasar+28, s, judul+'. '+' '.join(f'{k}: '+', '.join(f'{i} {angka(v,d)}' for i, v in zip(t.index, t[k]))+'.' for k in t.columns), html.escape(ket))

def histo(judul, e, sorot, sumbu, ket):
    """Batang tegak yang berdempetan. e = Series atau dict {label: nilai}, sorot = syarat memakai x (labelnya) atau '-', sumbu = keterangan sumbu datar."""
    v = pd.Series(eval(e, U.ns())); n = len(v); m = v.max(); w = 592/n; s = T(0, 14, judul, 'g-tb'); langkah = max(1, math.ceil(n/14)); lebar = max(len(str(k)) for k in v.index)*7.4 > w-2; langkah = max(langkah, 2 if lebar else 1)
    for i, (k, y) in enumerate(v.items()):
        h = max(158*y/m, 1 if y > 0 else 0); s += R(round(14+i*w, 1), round(200-h, 1), round(w-2, 1), round(h, 1), 'g-sor' if sorot != '-' and eval(sorot, {'x': k}) else 'g-w3')
        if i % langkah == 0: s += T(round(14+(i+.5)*w, 1), 219, k, 'g-tm', 'middle')
    return bungkus(620, 244, s+P('M8 200H612', 'g-put', False)+T(310, 240, sumbu, 'g-tm', 'middle'), judul+'. '+sumbu, html.escape(ket))

def isian_baris(x):
    label, jenis, e, *lain = [y.strip() for y in re.split(r' \| ?', x[2:].rstrip())]; ket = lain[0] if lain else ''
    if jenis=='pilih': o = [e]+[y.strip() for y in ket.split(';')]; random.Random(label+e).shuffle(o); return dict(label=label, t='pilih', k=e, o=o, ket='', tampil=e)
    v = U.hitung(e)
    if jenis=='teks': return dict(label=label, t='teks', k=[str(v)]+[y.strip() for y in ket.split(';') if y.strip()], ket='', tampil=str(v))
    d, _, tol = jenis[6:].partition('~'); return dict(label=label, t='angka', k=round(float(v), 6), tol=float(tol) if tol else .6*10**-int(d), ket=ket, tampil=angka(v, d))

def baca(f):
    awal, *b = re.split(r'^=== (\w+)$', f.read_text('utf8'), flags=re.M); h = dict(x.split(': ', 1) for x in awal.strip().split('\n')); b = dict(zip(b[::2], (x.strip() for x in b[1::2])))
    assert list(b)==['PESAN','SERAHKAN','DATA','ANGKA','PETUNJUK','RUBRIK','CONTOH'], (f.name, list(b)); L = []
    L = [isian_baris(x) for x in b['ANGKA'].split('\n')]
    gambar = []
    def g(m):
        jenis, isi = m[1], [x.strip() for x in m[2].split(' | ')]; gambar.append((batang if jenis=='batang' else garis)(*isi)); return f'\n\nXGAMBAR{len(gambar)-1}X\n\n'
    c = re.sub(r'\[\[(batang|garis) (.+)\]\]', g, b['CONTOH']); c = re.sub(r'\{\{(\d)\}\}', lambda m: L[int(m[1])]['tampil'], c)
    def h_(m): e, _, d = m[1].rpartition('|'); v = U.hitung(e); return angka(v, d)
    c = re.sub(r'\{\{=OT\[\'kata\'\]\}\}', U.ns()['OT']['kata'], c); c = re.sub(r'\{\{=(.+?)\}\}', h_, c); assert '{{' not in c, (f.name, re.findall(r'\{\{.{40}', c))
    return h | dict(slug='proyek-'+f.stem[3:], id=f.stem[:2], isian=L, pesan=b['PESAN'], serahkan=b['SERAHKAN'], data=b['DATA'], petunjuk=[x.strip() for x in b['PETUNJUK'].split('\n---\n')], rubrik=b['RUBRIK'].split('\n'), contoh=c, gambar=gambar)

URUT = ['01','02','06','08','03','04','05','07','09','10']   # dari yang paling mudah
def semua(): return sorted((baca(f) for f in sorted((S/'proyek').glob('*.md'))), key=lambda p: URUT.index(p['id']))

if __name__ == '__main__':
    for p in semua():
        print('##', p['id'], p['judul'], '|', p['tingkat'], len(p['rubrik']), 'rubrik')
        for x in p['isian']: print('   ', x['label'], '=', x['tampil'], x['ket'], x.get('tol',''))
        print(re.sub(r'XGAMBAR\d+X', '[grafik]', p['contoh'])[:6000])
