"""Menjalankan potongan Python di materi secara berurutan (seperti notebook) dan mengubah hasilnya jadi HTML."""
import ast, shutil, tempfile, io, contextlib, html, traceback, os, warnings, base64, colorsys
import pandas as pd
import requests
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import alamat
E = html.escape
plt.rcParams.update({'figure.dpi':150,'savefig.bbox':'tight','font.size':11})

# Situsnya gelap, jadi grafiknya digelapkan setelah kodenya jalan. Kode yang dibaca pembelajar tidak ikut diubah.
LATAR = '#26251d'   # sama dengan --raised di halaman Python
def _warna(c, garis=False):
    from matplotlib.colors import to_rgba
    r, g, b, a = to_rgba(c)
    if not a: return (r, g, b, a)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if s < 0.16 or (l < 0.25 and s < 0.35): s = min(s, 0.06); l = 0.13 if l > 0.97 else 0.86 if l < 0.35 else 0.42 if l > 0.7 else l   # putih jadi latar, hitam jadi tinta, abu terang jadi abu gelap
    elif l < 0.62: l = min(0.66, l+0.12); s = min(s, 0.78)                                  # warna pekat sedikit diterangkan supaya terbaca
    else: l = l*0.78
    if l == 0.13: return to_rgba(LATAR)
    return (*colorsys.hls_to_rgb(h, l, s), a)
def gelapkan(fig):
    from matplotlib import collections as C, lines, patches, text
    kotak = {ax.patch for ax in fig.axes} | {fig.patch}
    for o in fig.findobj():
        if o in kotak: o.set_facecolor(LATAR)
        elif isinstance(o, text.Text): o.set_color(_warna(o.get_color()))
        elif isinstance(o, lines.Line2D):
            for sifat, v in [(x, getattr(o, 'get_'+x)()) for x in ('color', 'markeredgecolor', 'markerfacecolor')]:
                if not (isinstance(v, str) and v in ('none', 'auto')): getattr(o, 'set_'+sifat)(_warna(v))
        elif isinstance(o, C.Collection):
            o.set_facecolor([_warna(c) for c in o.get_facecolor()]); o.set_edgecolor([_warna(c) for c in o.get_edgecolor()])
        elif isinstance(o, patches.Patch):
            o.set_edgecolor(_warna(o.get_edgecolor())); o.set_facecolor(_warna(o.get_facecolor()))

def ambil_palsu(akar):
    """Pengganti requests.get saat membangun: API latihan dibaca dari folder latihan/api, alamat lain dianggap tidak ada."""
    def get(url, params=None, timeout=None, headers=None):
        r = requests.Response(); r.url = url; r.encoding = 'utf-8'; f = akar/'latihan/api'/url.removeprefix(alamat.API)
        ada = url.startswith(alamat.API) and f.is_file()
        r.status_code, r.reason = (200, 'OK') if ada else (404, 'Not Found')
        r._content = f.read_bytes() if ada else b'Not Found'
        r.headers['Content-Type'] = 'application/json' if url.endswith('.json') else 'text/html'
        return r
    return get

class Sesi:
    nomor = 0
    def __init__(s, akar, keluar=None):
        """akar: tempat file latihan. keluar: tempat grafiknya disimpan."""
        s.ns = {'__name__':'__main__'}; s.keluar = keluar or akar; s.catatan = []
        s.kerja = tempfile.mkdtemp(); requests.get = ambil_palsu(akar)
        for f in ('latihan-people-analytics.xlsx', 'kantor.db', 'pelamar-per-bulan.zip', 'eksperimen-pelatihan.csv'): shutil.copy(akar/'latihan'/f, s.kerja)
    def html(s, kode, galat=False):
        """galat=True: potongan ini memang sengaja error."""
        s.catatan.append(kode)
        pohon = ast.parse(kode); akhir = None
        if pohon.body and isinstance(pohon.body[-1], ast.Expr): akhir = ast.Expression(pohon.body.pop().value)
        buf, nilai, err = io.StringIO(), None, None
        lama = os.getcwd(); os.chdir(s.kerja)
        try:
            with contextlib.redirect_stdout(buf), warnings.catch_warnings():
                warnings.simplefilter('ignore')
                exec(compile(pohon,'<sel>','exec'), s.ns)
                if akhir is not None: nilai = eval(compile(akhir,'<sel>','eval'), s.ns)
        except Exception as e:
            if not galat: raise
            err = f'{type(e).__name__}: {e}'
        finally: os.chdir(lama)
        if galat and err is None: raise AssertionError('seharusnya error: '+kode)
        out = f'<pre class="py__teks">{E(buf.getvalue().rstrip())}</pre>' if buf.getvalue().strip() else ''
        if err: out += f'<pre class="py__teks py__galat">{E(err)}</pre>'
        for n in plt.get_fignums():
            Sesi.nomor += 1; d = s.keluar/'assets/gambar'; d.mkdir(exist_ok=True); f = d/f'grafik-{Sesi.nomor}.png'
            fig = plt.figure(n); w,h = fig.get_size_inches(); alt = fig.axes[0].get_title(loc='left') or fig.axes[0].get_title() or 'Grafik'
            fig.canvas.draw(); gelapkan(fig); fig.savefig(f, facecolor=LATAR, metadata={'Software':None}); plt.close(fig)
            out += f'<img class="py__grafik" src="assets/gambar/{f.name}" width="{int(w*100)}" height="{int(h*100)}" alt="{E(alt)}" loading="lazy">'
            nilai = None
        if isinstance(nilai, pd.DataFrame): out += f'<div class="lab__tabel">{nilai.to_html(border=0, max_rows=14, justify="left")}</div>'
        elif nilai is not None:
            t = repr(nilai) if not isinstance(nilai, pd.Series) else nilai.to_string(max_rows=14)+f'\nName: {nilai.name}, dtype: {nilai.dtype}'.replace('Name: None, ','')
            out += f'<pre class="py__teks">{E(t)}</pre>'
        return f'<div class="py__hasil">{out}</div>' if out else ''
