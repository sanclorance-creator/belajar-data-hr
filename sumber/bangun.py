"""Membangun dua situs dari folder sumber/ yang sama.

    pip install pandas openpyxl xlsxwriter scipy statsmodels scikit-learn matplotlib requests markdown pygments
    python sumber/bangun.py            # situs lengkap di folder utama, lalu situs jualan di jualan/
    python sumber/bangun.py --demo     # situs jualan saja (file latihannya diambil dari folder utama)
    python sumber/bangun.py sq-05      # satu modul saja, untuk melihat hasilnya cepat

Situs jualan berisi level Beginner dan halaman penawaran. Halaman lain tidak dibuat sama sekali, jadi tidak bisa bocor.
Bagian yang hanya untuk salah satu situs diapit <!--lengkap-->..<!--/lengkap--> atau <!--demo-->..<!--/demo-->.

Yang diedit: sumber/konten/*.md|*.html (materi), sumber/kuis/*.json (soal),
sumber/gambar.py (diagram), sumber/kurikulum.py (urutan dan level), sumber/templat.html (kerangka).
Halaman *.html di akar repo dan seluruh isi jualan/ adalah HASIL; jangan diedit langsung."""
import re, io, json, html, hashlib, math, random, shutil, sqlite3, subprocess, tomllib, urllib.parse, pathlib, sys, zipfile
import markdown
from pygments import highlight
from pygments.lexers import SqlLexer, PythonLexer
from pygments.formatters import HtmlFormatter
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import alamat, gambar, jalan_py, buat_db, buat_data, buat_bisnis, ujian_praktik, proyek, kamus
import kurikulum as K

S = pathlib.Path(__file__).resolve().parent
AKAR = S.parent
DEMO = '--demo' in sys.argv            # situs jualan
A = AKAR/'jualan' if DEMO else AKAR    # tempat hasilnya
LENGKAP = 'index.html#lengkap'         # penawaran di situs jualan
E = lambda t: html.escape(str(t), quote=True)

MOD = K.semua()                       # semua modul, urut belajar
def BUKA(j): return (1 if j in K.GRATIS else 0) if DEMO else len(K.JALUR[j]['level'])   # level yang terbuka penuh, lengkap dengan ujiannya
MULAI = dict(slug='00-mulai-di-sini', jalur='', level=0, nomor=0, kode='Panduan', menit=12, judul='Cara main', bisa=[])
KJ = dict(slug='kunci-jawaban', jalur='', level=0, nomor=0, kode='Kunci', menit=0, judul='Kunci jawaban', bisa=[])
URUT = [MULAI] + MOD + [KJ]
_dari = {('00-mulai-di-sini' if h is MULAI else 'kunci-jawaban' if h is KJ else h['slug'][:5]): h for h in URUT}
H = [_dari[k] for k in K.URUTAN_KODE]  # urutan tetap untuk Kunci Progres
KUIS = [h for h in H if h['jalur'] and h['slug'][:2] in ('da', 'hr') and h['slug'][:5] < {'da': 'da-10', 'hr': 'hr-09'}[h['slug'][:2]]]
KUIS += [h for h in H if h['jalur'] and h not in KUIS]
NAMA = {j: v['nama'] for j, v in K.JALUR.items()}
RUMAH = {j: v['rumah'] for j, v in K.JALUR.items()}   # halaman tiap petak
NL = {j: len(v['level']) for j, v in K.JALUR.items()}
BARU = ('pb', 'st', 'ed', 'mk', 'sl', 'ku')           # materinya memakai hitungan langsung dari data toko
def lv_nama(j, lv): return K.JALUR[j]['level'][lv-1]
def n_soal(h): return K.SOAL_KUIS_BARU if h['slug'][:2] in BARU and h['jalur'] != 'pb' else K.SOAL_KUIS   # banyak soal di bank kuisnya
def buka(h): return not DEMO or not h['jalur'] or h['level'] <= BUKA(h['jalur']) or (h['level'], h['nomor']) == (1, 1)
KATA = dict(enumerate('nol satu dua tiga empat lima enam tujuh delapan sembilan sepuluh sebelas'.split()))
KATA_BESAR = {n: f'{KATA[n-10]} belas'.capitalize() for n in range(12, 20)}

def pilah(t):
    """Menyisakan bagian milik situs yang sedang dibangun, dan mengisi {{alamat:NAMA}} dari alamat.py."""
    buang, simpan = ('lengkap','demo') if DEMO else ('demo','lengkap')
    t = re.sub(rf'^<!--{buang}-->\n.*?^<!--/{buang}-->\n|<!--{buang}-->.*?<!--/{buang}-->', '', t, flags=re.S|re.M)
    t = re.sub(rf'^<!--/?{simpan}-->\n|<!--/?{simpan}-->', '', t, flags=re.M)
    return re.sub(r'\{\{alamat:(\w+)\}\}', lambda m: getattr(alamat, m[1]), t)

# ---------- potongan kode ----------
FMT = HtmlFormatter(nowrap=True, classprefix='k-')
def warnai(kode, bhs): return highlight(kode, SqlLexer() if bhs=='sql' else PythonLexer(), FMT).rstrip('\n')
def blok(kode, bhs): return f'<pre><code class="language-{bhs}">{warnai(kode,bhs)}</code></pre>'

def blok_dax(kode):
    """Pewarnaan DAX sederhana: komentar, teks, fungsi, VAR/RETURN, nama tabel dan kolom, angka."""
    pola = re.compile(r'(?P<c>//[^\n]*|--[^\n]*)|(?P<s>"[^"]*")|(?P<k>\b(?:VAR|RETURN|EVALUATE|DEFINE|MEASURE|ORDER BY|DESC|ASC|TRUE|FALSE|BLANK|IN|NOT)\b)|(?P<f>\b[A-Z][A-Z0-9.]+(?=\s*\())|(?P<o>\[[^\]]+\])|(?P<m>\b\d[\d.]*\b)')
    kelas = dict(c='k-c1', s='k-s1', k='k-k', f='k-nf', o='k-n', m='k-mi'); out, i = '', 0
    for m in pola.finditer(kode): out += E(kode[i:m.start()])+f'<span class="{kelas[m.lastgroup]}">{E(m[0])}</span>'; i = m.end()
    return f'<pre><code class="language-dax">{out+E(kode[i:])}</code></pre>'

def hitung_bonus(isi, G):
    """Materi petak BARU: {{=ekspresi|desimal}}, [[batang ..]], [[garis ..]], [[histo ..]], dan [[tabel ekspresi DataFrame | desimal]] dihitung dari data latihan."""
    G = dict(G)
    def g(m):
        x = [y.strip() for y in m[2].split(' | ')]; n = f'hb{len(G)}'
        if m[1]=='tabel':
            d = eval(x[0], ujian_praktik.ns()); des = [int(y) for y in x[1].split(',')] if len(x)>1 else [0]; des += [des[-1]]*(len(d.columns)-len(des))
            G[n] = f'<div class="table-wrap hasil-pb{" hasil-pb--rapat" if max(len(str(i)) for i in d.index) < 11 else ""}">'+'<table><thead><tr>'+f'<th>{E(d.index.name or "")}</th>'+''.join(f'<th class="num">{E(c)}</th>' for c in d.columns)+'</tr></thead><tbody>'+''.join(f'<tr><td>{E(i)}</td>'+''.join(f'<td class="num">{E(v) if isinstance(v, str) else ujian_praktik.jawab_angka(float(v), 0 if float(v).is_integer() and abs(v) >= 100 else e) if v==v and v is not None else ""}</td>' for v, e in zip(r, des))+'</tr>' for i, r in zip(d.index, d.to_numpy()))+'</tbody></table></div>'
        else: G[n] = {'batang':proyek.batang, 'garis':proyek.garis, 'histo':proyek.histo}[m[1]](*x)
        return f'{{{{gambar:{n}}}}}'
    isi = re.sub(r'\[\[(batang|garis|tabel|histo) (.+)\]\]', g, isi)
    def e(m): a, _, d = m[1].rpartition('|'); return ujian_praktik.jawab_angka(float(ujian_praktik.hitung(a)), int(d))
    return re.sub(r'\{\{=(.+?)\}\}', e, isi), G

DB = None; TOKO = None
def jalankan_sql(q, DB_=None):
    """Satu SELECT dijalankan langsung. Beberapa perintah (CREATE, INSERT, ...) dijalankan di salinan database."""
    bagian, buf = [], ''
    for baris in q.splitlines(True):
        buf += baris
        if sqlite3.complete_statement(buf): bagian.append(buf); buf = ''
    if buf.strip(): bagian.append(buf)
    bagian = [b for b in bagian if re.sub(r'--[^\n]*', '', b).strip(' ;\n')]
    if len(bagian) == 1 and re.match(r'\s*(--[^\n]*\n\s*)*(SELECT|WITH|EXPLAIN|PRAGMA)', bagian[0], re.I):
        c = (DB_ or DB).execute(bagian[0]); return [d[0] for d in c.description], c.fetchall()
    salin = sqlite3.connect(':memory:'); (DB_ or DB).backup(salin); salin.execute('PRAGMA foreign_keys = ON'); hasil = None
    for b in bagian:
        c = salin.execute(b)
        if c.description: hasil = ([d[0] for d in c.description], c.fetchall())
    return hasil
def angka(v): return isinstance(v,(int,float)) and not isinstance(v,bool)
def tampil(v): return '<i class="kosong">NULL</i>' if v is None else E(int(v) if isinstance(v,float) and v==int(v) else v)
def tabel_hasil(kol, baris, maks=12):
    if list(kol) == ['id','parent','notused','detail']: kol, baris = ['rencana kerja'], [(b[3],) for b in baris]
    t = '<table><thead><tr>'+''.join(f'<th{" class=num" if baris and all(angka(b[i]) or b[i] is None for b in baris) and any(angka(b[i]) for b in baris) else ""}>{E(k)}</th>' for i,k in enumerate(kol))+'</tr></thead><tbody>'
    t += ''.join('<tr>'+''.join(f'<td{" class=num" if angka(v) else ""}>{tampil(v)}</td>' for v in b)+'</tr>' for b in baris[:maks])+'</tbody></table>'
    n = len(baris); return f'<div class="lab__tabel">{t}</div><p class="lab__jumlah">{n} baris'+(f', ditampilkan {maks} teratas' if n>maks else '')+'</p>'

def lab(q, soal=None, db=''):
    q = q.strip('\n')
    if soal is None:
        kol, baris = jalankan_sql(q, TOKO if db=='toko' else None)
        return f'<div class="lab" data-lab="sql"{' data-db="toko"' if db=='toko' else ''}><div class="lab__kode"><pre><code>{warnai(q,"sql")}</code></pre></div><div class="lab__hasil">{tabel_hasil(kol,baris)}</div></div>'
    kol, baris = jalankan_sql(q, TOKO if db=='toko' else None)
    data = json.dumps({'kolom':kol,'baris':[list(b) for b in baris],'urut':'ORDER BY' in q.upper().split(')')[-1]},ensure_ascii=False).replace('<','\\u003c')
    return f'<div class="lab lab--soal" data-lab="sql"{' data-db="toko"' if db=='toko' else ''} data-soal="{soal}"><div class="lab__kode"><pre><code></code></pre></div><div class="lab__hasil"></div><script type="application/json" class="lab__kunci">{data}</script><noscript><p>Kotak latihan ini butuh JavaScript.</p></noscript></div>'

KUNCI = {}   # jalur -> [(kode, judul, [(nomor, soal_html, jawaban_html)])]
MD = lambda t: markdown.markdown(t, extensions=['tables','sane_lists','attr_list','md_in_html','fenced_code'])
def dari_md(teks, h, G):
    """Markdown + blok khusus -> HTML. Blok disimpan dulu supaya tidak disentuh parser markdown."""
    simpan = []
    def taruh(x): simpan.append(x); return f'\n\nXBLOK{len(simpan)-1}X\n\n'
    py = jalan_py.Sesi(AKAR, A) if re.search(r'^```python run|^:::soal \S+ python', teks, re.M) else None
    soalnya = []
    def fsoal(m):
        no, bhs, badan, jwb = m[1], m[2], m[3].strip(), m[4].strip('\n')
        isi = MD(badan)
        if bhs in ('sql','toko'):
            db = 'toko' if bhs=='toko' else ''
            soalnya.append((no, isi, f'{blok(jwb,"sql")}<div class="lab__hasil lab__hasil--diam">{tabel_hasil(*jalankan_sql(jwb, TOKO if db else None))}</div>'))
            return taruh(f'<div class="soal" id="soal-{no}"><p class="soal__no">Soal {no.split(".")[-1]}</p><div class="soal__isi">{isi}</div>{lab(jwb,no,db)}</div>')
        if bhs=='angka':   # baris '? label | angka:1 | ekspresi | satuan', diperiksa di halamannya
            L = [proyek.isian_baris(x) for x in badan.split('\n') if x.startswith('? ')]; isi = MD('\n'.join(x for x in badan.split('\n') if not x.startswith('? '))); jwb = re.sub(r'\{\{(\d)\}\}', lambda m: L[int(m[1])]['tampil'], jwb)
            jawab = MD(re.sub(r'```dax\n(.*?)\n```', lambda m: taruh(blok_dax(m[1])), jwb, flags=re.S)); soalnya.append((no, isi, jawab))
            return taruh(f'<div class="soal" id="soal-{no}"><p class="soal__no">Soal {no.split(".")[-1]}</p><div class="soal__isi">{isi}{isian(L)}<details><summary>Lihat jawaban</summary>{jawab}</details></div></div>')
        jawab = f'{blok(jwb,"python")}{py.html(jwb)}' if bhs=='python' else MD(jwb)
        soalnya.append((no, isi, jawab))
        return taruh(f'<div class="soal" id="soal-{no}"><p class="soal__no">Soal {no.split(".")[-1]}</p><div class="soal__isi">{isi}<details><summary>Lihat jawaban</summary>{jawab}</details></div></div>')
    def fkode(m):
        info, kode = m[1].split(), m[2].rstrip('\n')
        if not info: return taruh(f'<pre><code>{E(kode)}</code></pre>')
        if info[0]=='sql': return taruh(lab(kode, db='toko' if 'toko' in info else '') if 'run' in info else blok(kode,'sql'))
        if info[0]=='dax': return taruh(blok_dax(kode))
        if info[0]=='python':
            if 'run' not in info: return taruh(blok(kode,'python'))
            return taruh(f'<div class="py">{blok(kode,"python")}{py.html(kode, galat="galat" in info)}</div>')
        return taruh(f'<pre><code>{E(kode)}</code></pre>')
    # urut sesuai posisi, supaya sesi python berjalan berurutan
    pola = re.compile(r'^:::soal (\S+) (\w+)\n(.*?)\n---\n(.*?)\n:::$|^```([^\n]*)\n(.*?)^```$', re.S|re.M)
    class M2:
        def __init__(s,m): s.g=(None,m[5],m[6])
        def __getitem__(s,i): return s.g[i]
    teks = pola.sub(lambda m: fsoal(m) if m[1] else fkode(M2(m)), teks)
    out = MD(teks)
    for _ in range(2): out = re.sub(r'<p>XBLOK(\d+)X</p>', lambda m: simpan[int(m[1])], out)   # dua kali: blok di dalam jawaban
    out = re.sub(r'<table>.*?</table>', lambda m: m[0] if False else f'<div class="table-wrap">{m[0]}</div>', out, flags=re.S) if '<table>' in out else out
    # tabel di dalam lab sudah punya pembungkus sendiri
    out = re.sub(r'<div class="lab__tabel"><div class="table-wrap">(.*?</table>)</div>', r'<div class="lab__tabel">\1', out, flags=re.S)
    soalnya = [(no, a, re.sub(r'<p>XBLOK(\d+)X</p>', lambda m: simpan[int(m[1])], b)) for no, a, b in soalnya]
    if soalnya and h['jalur']: KUNCI.setdefault(h['jalur'],[]).append((h['kode'],h['judul'],soalnya,h['slug'][:5]))
    return out

def idkan(t):
    t = html.unescape(re.sub('<[^>]+>','',t)); t = re.sub(r'^\d+\.\s*','',t).lower()
    return re.sub(r'[^a-z0-9]+','-',t).strip('-')

KODE = {f"{ {'sq':'SQL'}.get(m['slug'][:2], m['slug'][:2].upper()) }-{m['slug'][3:5]}": m for m in MOD}
def tautkan(isi, h):
    """'DA-08' di dalam teks -> tautan bernama 'Statistik untuk analis'. 'bagian 4' -> tautan ke bagian itu."""
    nomor = {}
    for m in re.finditer(r'<h2([^>]*)>\s*(\d+)\.\s+(.*?)</h2>', isi, re.S):
        i = re.search(r'id="([^"]+)"', m[1]); nomor[m[2]] = (i[1] if i else idkan(m[3]), re.sub(r'\s*(?:DA|HR|SQL|PY|PB|ST|ED|MK|SL|KU)-\d\d$', '', re.sub('<[^>]+>', '', m[3])))
    isi = re.sub(r'(<h[23][^>]*>\s*(?:\d+\.\s+)?Latihan) (?:DA|HR|SQL|PY|PB|ST|ED|MK|SL|KU)-\d\d', r'\1', isi)
    out, tumpuk = [], []
    for bag in re.split(r'(<[^>]+>)', isi):
        if bag.startswith('<'):
            t = re.match(r'</?([a-z0-9]+)', bag)
            if t and t[1] in ('a','code','pre','script','h1','h2','h3','svg','textarea','summary'):
                if bag.startswith('</'): tumpuk = tumpuk[:-1]
                elif not bag.endswith('/>'): tumpuk.append(t[1])
            out.append(bag); continue
        polos = bool(tumpuk)
        if 'code' in tumpuk or 'pre' in tumpuk or 'script' in tumpuk: out.append(bag); continue
        def ganti(m):
            x = KODE.get(m[1])
            if not x: return m[0]
            if x is h: return 'modul ini'
            return E(x['judul']) if polos else f'<a href="{x["slug"]}.html">{E(x["judul"])}</a>'
        bag = re.sub(r'\b((?:DA|HR|SQL|PY|PB|ST|ED|MK|SL|KU)-\d\d)\b(?: · [^<.,;]+)?', ganti, bag)
        if not polos: bag = re.sub(r'\bbagian (\d+)\b', lambda m: f'bagian <a href="#{nomor[m[1]][0]}">{nomor[m[1]][1]}</a>' if m[1] in nomor else m[0], bag)
        out.append(bag)
    return ''.join(out)

def siapkan(isi, G):
    isi = re.sub(r'(?:<p>)?\{\{gambar:(\w+)\}\}(?:</p>)?', lambda m: G[m[1]] if m[1] in G else (print('GAMBAR BELUM ADA:', m[1]) or ''), isi)
    isi = re.sub(r'<code class="language-(sql|python)">(?!<span)(.*?)</code>', lambda m: f'<code class="language-{m[1]}">{warnai(html.unescape(m[2]),m[1])}</code>' if '<span' not in m[2] else m[0], isi, flags=re.S)
    dipakai = set()
    def hd(m):
        lv, at, t = m[1], m[2], re.sub(r'^\s*\d+\.\s+', '', m[3])
        i = re.search(r'id="([^"]+)"', at); i = i[1] if i else idkan(t); d, n = i, 2
        while i in dipakai: i = f'{d}-{n}'; n += 1
        dipakai.add(i)
        return f'<h{lv} id="{i}">{t}<a class="heading-anchor" href="#{i}" aria-label="Tautan ke bagian {E(re.sub("<[^>]+>","",t))}">#</a></h{lv}>'
    return re.sub(r'<h([23])([^>]*)>(.*?)</h\1>', lambda m: m[0] if 'class=' in m[2] else hd(m), isi, flags=re.S)

def sisipkan(isi, h, G):
    """Pendalaman untuk materi berformat HTML: sumber/tambahan/<kode>.md berisi potongan '@@ sebelum: Judul', '@@ sesudah: Judul', '@@ ganti: Judul', atau '@@ akhir'."""
    f = S/f'tambahan/{h["slug"][:5]}.md'
    if not f.exists(): return isi
    potong = re.split(r'^@@ (.+)$', pilah(f.read_text('utf8')), flags=re.M)[1:]
    bagian = re.split(r'(?=<h2)', isi)
    def cari(t):
        for i, b in enumerate(bagian):
            m = re.match(r'<h2[^>]*>(.*?)</h2>', b, re.S)
            if m and re.sub(r'^\s*\d+\.\s*', '', html.unescape(re.sub('<[^>]+>','',m[1]))).lower().startswith(t.lower()): return i
        raise KeyError(f'{h["slug"]}: bagian "{t}" tidak ada')
    for cara, teks in zip(potong[::2], potong[1::2]):
        baru = dari_md(teks.strip('\n'), h, G)
        if cara.strip() == 'akhir': bagian.append(baru); continue
        k, t = cara.split(':', 1); i = cari(t.strip())
        if k == 'sebelum': bagian.insert(i, baru)
        elif k == 'sesudah': bagian.insert(i+1, baru)
        elif k == 'ganti': bagian[i] = baru
        else: raise ValueError(cara)
    return ''.join(bagian)

def daftar_isi(isi, ada_kuis):
    L = re.findall(r'<h2 id="([^"]+)">(.*?)<a class="heading-anchor"', isi, re.S)
    if not L: return ''
    li = ''.join(f'<li><a class="toc__link" href="#{i}">{re.sub("<[^>]+>","",t)}</a></li>' for i,t in L)
    if ada_kuis: li += '<li><a class="toc__link" href="#kuis">Kuis</a></li>'
    panah = '<svg class="toc-toggle__chevron" width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M3 5L7 9L11 5" stroke="currentColor" stroke-width="1.6"/></svg>'
    return f'<div class="toc-shell" id="toc-shell"><button type="button" class="toc-toggle" id="toc-toggle" aria-expanded="false" aria-controls="toc-body"><span>Di halaman ini</span>{panah}</button><nav class="toc" id="toc-body" aria-label="Di halaman ini"><p class="toc__title">Di halaman ini</p><ol class="toc__list">{li}</ol></nav></div>'

# ---------- batu ----------
def batu(j, t=0, ukur=720, malas=True, kelas=''):
    b = K.JALUR[j]['batu']; l = ' loading="lazy"' if malas else ''
    return f'<span class="batu{" "+kelas if kelas else ""}" data-batu-untuk="{j}"><img class="batu__siang" src="assets/batu/{b}-{t}.webp" width="{ukur}" height="{ukur}" alt=""{l} decoding="async"><span class="batu__jendela"><img class="batu__senter" src="assets/batu/{b}-{t}-senter.webp" width="{ukur}" height="{ukur}" alt=""{l} decoding="async"></span></span>'
def kecil(j, t): return f'<img src="assets/batu/{K.JALUR[j]["batu"]}-{t}-k.webp" width="240" height="240" alt="" loading="lazy" decoding="async">'

# kurva S: x 60..960 = langkah pertama sampai terakhir, y naik seperti kurva belajar. Rumus yang sama ada di assets/level.js
def ky(x): return 400 - 330/(1+math.exp(-(x-500)/125))
def kurva(j):
    tt = [(x, ky(x)) for x in range(60, 961, 10)]; d = 'M'+'L'.join(f'{x} {y:.1f}' for x,y in tt)
    luas = d+'L960 440L60 440Z'
    tegak = ''.join(f'<path class="kurva__tegak" d="M{x:g} 440V{ky(x):.0f}"/>' for x in (60,285,510,735,960))
    svg = f'<svg viewBox="0 0 1000 440" preserveAspectRatio="none" aria-hidden="true">{tegak}</svg><div class="kurva__tirai"><div><svg viewBox="0 0 1000 440" preserveAspectRatio="none" aria-hidden="true"><path class="kurva__garis" d="{d}"/><g class="kurva__potong"><path class="kurva__luas" d="{luas}"/><path class="kurva__sinar" d="{d}"/><path class="kurva__isi" d="{d}"/></g></svg></div></div>'
    b = ''.join(f'<span class="kurva__batu{" is-punya" if t==0 else ""}" data-tahap="{t}" style="left:{x/10:g}%;top:{(ky(x)-14-46*(400-ky(x))*(ky(x)-70)/330/125)/4.4:.1f}%;--i:{t}">{kecil(j,t)}{K.TAHAP[t][0]}</span>' for t,x in enumerate((60,285,510,735,960)))
    jam = [round(sum(m[1] for m in L)/60) for L in K.MODUL[j]]
    sumbu = ''.join(f'<span data-sumbu="{i+1}"{" class=is-kini" if i==0 else ""}>{n}<small>{jam[i]} jam</small></span>' for i,n in enumerate(K.JALUR[j]['level']))
    return f'<div class="kurva" role="img" aria-label="Kurva belajar {NAMA[j]} dari {lv_nama(j,1)} sampai {lv_nama(j,NL[j])}" data-kurva="{j}"><div class="kurva__bidang">{svg}{b}<i class="kurva__kini"></i></div><div class="kurva__sumbu" style="--n:{NL[j]}">{sumbu}</div></div>'

def slug_praktik(j, lv): return f'praktik-{RUMAH[j]}-{lv}'
def isi_level(j, lv):
    L = [m for m in MOD if m['jalur']==j and m['level']==lv]; n = lv_nama(j, lv); s = ''
    for m in L:
        if not buka(m): s += f'<article class="modul modul--kunci"><h3>{E(m["judul"])}</h3><p class="modul__menit">{lama(m)}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in m["bisa"])}</ul></article>'; continue
        s += f'<article class="modul" data-modul="{m["slug"]}"><h3><a href="{m["slug"]}.html">{E(m["judul"])}</a></h3><p class="modul__menit">{lama(m)}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in m["bisa"])}</ul><p class="modul__status"><span class="cek" data-cek="baca">Dibaca</span><span class="cek" data-cek="kuis">Kuis minimal {K.AMBANG_KUIS}</span></p></article>'
    if lv > BUKA(j):
        sisa = sum(not buka(m) for m in L)
        return s + f'<article class="modul modul--ujian"><h3>{"Sisanya" if sisa < len(L) else n} terbuka dengan batu {NAMA[j]}</h3><p>{KATA[sisa].capitalize()} modul ini, kuisnya, ujian teori, dan ujian praktiknya. Satu batu membuka semua level {NAMA[j]}, dan progresmu di sini bisa dibawa.</p><p class="ujian__aksi"><a class="btn btn--primary btn--sm" href="index.html?batu={j}#lengkap">Beli batu {NAMA[j]}, {rp(isi_penawaran()[2][1])}</a></p></article>'
    naik = f'naik ke {lv_nama(j, lv+1)}' if lv < NL[j] else 'menjadikan batunya cincin'
    s += f'<article class="modul modul--ujian" data-ujian="{j}-l{lv}"><h3>Ujian {n}</h3><p>Teori sepuluh soal, benar minimal {K.AMBANG_UJIAN}. Praktik delapan soal dengan data seukuran kerja, benar minimal {K.AMBANG_PRAKTIK}. Lulus keduanya dan kuasai {KATA[len(L)]} modulnya untuk {naik}.</p><p class="ujian__aksi"><a class="btn btn--primary btn--sm" href="ujian.html?level={j}-l{lv}">Teori</a><a class="btn btn--primary btn--sm" href="{slug_praktik(j,lv)}.html">Praktik</a></p><p class="modul__status"><span class="cek" data-cek="ujian">Teori</span><span class="cek" data-cek="praktik">Praktik</span></p></article>'
    return s

def lama(h):
    j, m = divmod(h['menit'], 60)
    return f'{h["menit"]} menit' if h['menit']<=60 else f'{j} jam'+(f' {m} menit' if m else '')

GEMBOK = '<span class="gembok" aria-hidden="true"></span><span class="sr-only">, versi lengkap</span>'
# tiap petak punya halaman sendiri; beranda hanya menunjukkan petaknya
DEKAT = {'st': ('ed','da','py'), 'ed': ('st','sl','pb')}
PEMBUKA = {}   # petak -> catatan sebelum mulai, dari sumber/petak/<jalur>.md
def kotak(j):
    v = K.JALUR[j]
    tab = ''.join(f'<button type="button" role="tab" id="tab-{j}-{i+1}" aria-controls="lv-{j}-{i+1}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"} data-level="{i+1}">{n} {f'<span class="tab__hitung" data-hitung="{j}-{i+1}">0/{len(K.MODUL[j][i])}</span>' if i < max(BUKA(j), 1) else GEMBOK}</button>' for i,n in enumerate(v['level']))
    panel = ''.join(f'<div class="isi-level" role="tabpanel" id="lv-{j}-{i+1}" aria-labelledby="tab-{j}-{i+1}"{"" if i==0 else " hidden"}>{isi_level(j,i+1)}</div>' for i in range(NL[j]))
    M = [m for m in MOD if m['jalur']==j]
    lain = ''.join(f'<a data-jalur="{k}" href="{RUMAH[k]}.html">{batu(k)}<span><b>{w["nama"]}</b>{w["kekuatan"]}</span></a>' for k in DEKAT.get(j) or [x for x in K.JALUR if x!=j and K.JALUR[x]['kelompok']==v['kelompok']] for w in [K.JALUR[k]])
    f = S/f'petak/{j}.md'; buka_ = f'<div class="wadah kotak__catat">{MD(pilah(f.read_text("utf8")))}</div>' if f.exists() else ''
    return f"""<section class="kotak" data-jalur="{j}" aria-labelledby="jdl-{j}">
<div class="kotak__atas"><div class="kotak__judul"><nav class="jejak" aria-label="Posisi"><a href="index.html">Beranda</a><span>{v['nama']}</span></nav><h1 id="jdl-{j}">{v['nama']}</h1><p>{v['kekuatan']} {v['desk']}</p>{batu(j, malas=False)}<p class="kotak__asal"><b>{v['nama_batu']}</b>, {v['asal']}</p></div>{kurva(j)}</div>
<div class="posisi" data-posisi="{j}"><div><h2>Posisimu</h2><p class="posisi__besar" data-isi="level">{lv_nama(j,1)}</p><p class="posisi__ket" data-isi="ket">Batunya masih bongkahan. Belum ada langkah yang selesai.</p></div><div class="posisi__bisa kosong"><h2 data-isi="judul-bisa">Yang sudah kamu bisa</h2><div data-isi="bisa"><p class="posisi__ket">Belum ada. Kemampuan pertamamu muncul di sini setelah satu modul selesai dibaca dan kuisnya lulus.</p></div></div><div><h2 data-isi="judul-lanjut">Supaya naik ke {lv_nama(j,2)}</h2><p class="posisi__ket" data-isi="lanjut">Mulai dari {E(M[0]['judul'])}.</p><a class="btn btn--primary" data-isi="tombol" href="{M[0]['slug']}.html">Buka modul pertama</a></div></div>
{buka_}<div class="jangkar" aria-hidden="true">{"".join(f'<i id="lv-{i+1}"></i>' for i in range(NL[j]))}</div><div class="tab" role="tablist" aria-label="Level {v['nama']}" style="--n:{NL[j]}">{tab}</div><div class="lembar">{panel}</div></section>
<nav class="saudara wadah" aria-label="Petak lain">{lain}</nav>"""

def beranda():
    """Petak menurut kelompoknya. Dipakai di beranda situs lengkap dan di halaman penawaran."""
    s = ''
    for k, nama, ket in K.KELOMPOK:
        P = [(j, v) for j, v in K.JALUR.items() if v['kelompok']==k]
        slot = ''.join(f'<a class="slot" data-jalur="{j}" href="{RUMAH[j]}.html">{batu(j, malas=k!="alat")}<span class="slot__isi"><span class="slot__nama">{v["nama"]}</span><span class="slot__kuat">{v["kekuatan"]}</span><span class="ukur" data-ukur="{j}" role="img" aria-label="Kemajuan {v["nama"]}: 0 persen"><i></i></span></span></a>' for j, v in P)
        s += f'<section class="kelompok kelompok--{k}" aria-labelledby="kl-{k}"><div class="kelompok__nama"><h2 id="kl-{k}">{nama}</h2><p>{ket}</p></div><div class="nampan" style="--n:{len(P)}">{slot}</div></section>'
    return s
def pilih_ujian():
    def baris(j, i, l):
        if i >= BUKA(j): return f'<li class="is-kunci"><b>{l}</b>{GEMBOK}</li>'
        return f'<li data-pilih="{j}-l{i+1}"><b>{l}</b><a class="pilih-ujian__modul" href="{RUMAH[j]}.html"><small data-nilai="modul">0/{len(K.MODUL[j][i])} modul</small></a><a href="ujian.html?level={j}-l{i+1}">Teori<small data-nilai="teori">Belum</small></a><a href="{slug_praktik(j,i+1)}.html">Praktik<small data-nilai="praktik">Belum</small></a></li>'
    return ''.join(f'<h3 class="pilih-ujian__kelompok">{nama}</h3><div class="pilih-ujian" style="--n:{sum(v["kelompok"]==k for v in K.JALUR.values())}">'+''.join(f'<div data-jalur="{j}"><h4>{v["nama"]}</h4><ul>{"".join(baris(j, i, l) for i, l in enumerate(v["level"]))}</ul></div>' for j, v in K.JALUR.items() if v['kelompok']==k)+'</div>' for k, nama, _ in K.KELOMPOK)
def peta_belajar():
    """Langkah tiap peta dari kurikulum.py. Tanda selesainya diisi page.js."""
    s = ''
    for x in K.PETA:
        li = ''
        for j, lv, ket in x['langkah']:
            L = [m for m in MOD if m['jalur']==j and m['level']==lv]; terbuka = buka(L[0]); jam = round(sum(m['menit'] for m in L)/60)
            nama = f'{NAMA[j]} {lv_nama(j, lv)}'; judul = f'<a href="{RUMAH[j]}.html#lv-{lv}">{nama}</a>' if terbuka else f'{nama}{GEMBOK}'
            li += f'<li class="jalan" data-jalur="{j}" data-jalan="{j}-l{lv}">{kecil(j, lv if NL[j]==4 else lv*2)}<div><h3>{judul}</h3><p>{ket}</p><p class="jalan__isi">{KATA[len(L)].capitalize()} modul, {jam} jam. <span data-jalan-status></span></p></div></li>'
        jam = round(sum(m['menit'] for j, lv, _ in x['langkah'] for m in MOD if m['jalur']==j and m['level']==lv)/60)
        s += f'<section class="peta-jalan" aria-labelledby="pj-{x["id"]}"><div class="peta-jalan__nama"><h2 id="pj-{x["id"]}">{x["judul"]}</h2><p>{x["ket"]}</p><p class="peta-jalan__jam">{len(x["langkah"])} langkah, sekitar {jam} jam.</p><p><a class="btn btn--primary" data-peta-lanjut="{x["id"]}" href="{RUMAH[x["langkah"][0][0]]}.html">Mulai</a></p></div><ol class="peta-jalan__baris">{li}</ol></section>'
    return s
def tes_ulang():
    return ''.join(f'<li data-jalur="{j}"><b>{v["nama"]}</b><span>'+''.join(f'<a href="ujian.html?level={j}-l{i+1}">{l}</a>' if i < BUKA(j) else f'<span class="terkunci">{l}{GEMBOK}</span>' for i, l in enumerate(v['level']))+'</span></li>' for j, v in K.JALUR.items())

def tabel_petak():
    """Dipasang di halaman Cara main: sepuluh petak menurut kelompoknya, dengan level dan lamanya."""
    s = '<div class="table-wrap"><table class="tabel-petak"><thead><tr><th>Petak</th><th>Kekuatannya</th><th class="num">Level</th><th class="num">Lama belajar</th></tr></thead><tbody>'
    for k, nama, ket in K.KELOMPOK:
        s += f'<tr class="tabel-petak__kelompok"><th colspan="4" scope="colgroup">{nama}</th></tr>'
        for j, v in K.JALUR.items():
            if v['kelompok'] == k: s += f'<tr data-jalur="{j}"><td><a href="{v["rumah"]}.html">{v["nama"]}</a></td><td>{v["kekuatan"]}</td><td class="num">{NL[j]}</td><td class="num">{round(sum(m["menit"] for m in MOD if m["jalur"]==j)/60)} jam</td></tr>'
    return s+'</tbody></table></div>'

def navigasi(slug):
    def link(h, no):
        c = ' is-current" aria-current="page' if h['slug']==slug else ''
        return f'<li><a class="side-nav__link{c}" href="{h["slug"]}.html" data-slug="{h["slug"]}"><span class="side-nav__code">{no}</span><span class="side-nav__label">{E(h["judul"])}</span></a></li>'
    s = '<nav class="side-nav" aria-label="Daftar materi"><ul class="side-nav__list">'+link(MULAI,'')+link(KJ,'')+'</ul>'
    for k, nama, _ in K.KELOMPOK:
        s += f'<p class="side-nav__kelompok">{nama}</p>'
        for j, v in K.JALUR.items():
            if v['kelompok'] != k: continue
            L = [m for m in MOD if m['jalur']==j and buka(m)]; terbuka = ' open' if any(m['slug']==slug for m in L) or slug==RUMAH[j] or slug.startswith(f'praktik-{RUMAH[j]}-') else ''
            s += f'<details class="side-nav__petak" data-jalur="{j}"{terbuka}><summary class="side-nav__group"><span class="side-nav__group-name">{NAMA[j]}</span><span class="side-nav__count" data-count-for="{j}">0/{len(L)}</span></summary><ul class="side-nav__list"><li><a class="side-nav__link side-nav__link--rumah" href="{RUMAH[j]}.html"><span class="side-nav__code"></span><span class="side-nav__label">Buka petak {NAMA[j]}</span></a></li>'+''.join(link(m, f'{m["level"]}.{m["nomor"]}') for m in L)+'</ul></details>'
    if DEMO: s += f'<p class="side-nav__lagi">{sum(not buka(m) for m in MOD)} modul lagi terbuka dengan <a href="{LENGKAP}">membeli batunya</a>, mulai {rp(isi_penawaran()[2][1])}.</p>'
    return s+'</nav>'

MENU = [('home','index.html','Beranda'),('peta-belajar','peta-belajar.html','Peta belajar'),('proyek','proyek.html','Proyek'),('ujian','ujian.html','Ujian'),('dataset','dataset.html','Dataset'),('progres','progres.html','Progres'),('unduhan','unduhan.html','Unduhan')]
if DEMO: MENU = [m for m in MENU if m[0]!='proyek']
def menu(aktif, kelas): return ''.join(f'<a class="{kelas}__link{" is-active" if k==aktif else ""}" data-nav="{k}" href="{u}"{" aria-current=page" if k==aktif else ""}>{n}</a>' for k,u,n in MENU)

ADA = {h['slug'] for h in URUT if buka(h)} | {slug_praktik(j, lv) for j in K.JALUR for lv in range(1, BUKA(j)+1)} | {RUMAH[j] for j in K.JALUR} | {'index','peta-belajar','ujian','dataset','progres','unduhan','lembar-kerja','404'}
def tutup_tautan(t):
    """Situs jualan: tautan ke halaman yang tidak dibuat jadi teks biasa bergembok."""
    def ganti(m):
        if m[1] in ADA: return m[0]
        assert 'btn' not in m[0].split('>')[0], m[0]   # tombol ke halaman terkunci harus dipilah di sumbernya
        return f'<span class="terkunci">{m[2]}{GEMBOK}</span>'
    return re.sub(r'<a\b[^>]*?href="([\w-]+)\.html[^"]*"[^>]*>(.*?)</a>', ganti, t, flags=re.S)

T = pilah((S/'templat.html').read_text('utf8'))
def rakit(slug, judul, ringkas, jalur, utama, menit='', skrip=''):
    halaman = {'index':'home'}.get(slug, slug)
    if DEMO: utama = tutup_tautan(utama)
    utama = re.sub(r'Rp-(?=\d)', '-Rp', utama)   # hasil hitungan yang negatif: -Rp7,45 juta
    # modul yang diimpor skrip halaman ikut diunduh dari awal, supaya tidak antre satu per satu
    ikut = [b for a, b in (('quiz.js','quiz-core.js'), ('praktik.js','periksa.js'), ('proyek.js','periksa.js'), ('latihan.js','periksa.js')) if f'assets/{a}"' in skrip]
    skrip = ''.join(f'<link rel="modulepreload" href="assets/{b}">' for b in dict.fromkeys(ikut)) + skrip
    d = dict(judul=judul, ringkas=ringkas, halaman=halaman, jalur=jalur, menit=f' data-minutes="{menit}"' if menit else '',
             url=alamat.JUALAN+('' if slug=='index' else slug+'.html'), navigasi=navigasi(slug), menu_sisi=menu(halaman,'app-nav'), menu_atas=menu(halaman,'menu'), utama=utama, skrip=skrip)
    (A/f'{slug}.html').write_text(re.sub(r'\{\{(\w+)\}\}', lambda m: d[m[1]] if m[1] in d else m[0], T), 'utf8')

# ---------- kuis ----------
def kuis_ringkas(teks, h, mulai=0):
    """'?? soal', '= benar', '- salah' (3x), '> pembahasan' -> bentuk yang sama dengan sumber/kuis/*.json"""
    i, out = h['slug'][:5], []
    for n, b in enumerate(re.split(r'^\?\? ', teks.strip(), flags=re.M)[1:], mulai):
        L = b.strip().split('\n'); q = L[0].strip()
        benar = [x[2:].strip() for x in L if x.startswith('= ')]; salah = [x[2:].strip() for x in L if x.startswith('- ')]; ket = [x[2:].strip() for x in L if x.startswith('> ')]
        assert len(benar)==1 and len(salah)==3 and len(ket)==1, (h['slug'], q)
        o = benar+salah; random.Random(f'{i}{n}').shuffle(o)
        out.append(dict(id=f'{i}-{n+1:02d}', q=q, options=o, answer=o.index(benar[0]), explain=ket[0]))
    return dict(id=i, title=h['judul'], questions=out)

def nama_modul(t): return re.sub(r'\b(?:modul )?((?:DA|HR|SQL|PY|PB|ST|ED|MK|SL|KU)-\d\d)\b', lambda m: 'modul '+KODE[m[1]]['judul'] if m[1] in KODE else m[0], t)
BANK = {}
TAMBAHAN = {m.split('\n',1)[0].strip(): m.split('\n',1)[1] for f in sorted((S/'bank').glob('*.txt')) for m in re.split(r'^## ', f.read_text('utf8'), flags=re.M)[1:]}
def muat_kuis(h, teks=None):
    q = _muat_kuis(h, teks)
    for x in q['questions']: x['q'], x['explain'], x['options'] = nama_modul(x['q']), nama_modul(x['explain']), [nama_modul(o) for o in x['options']]
    return q
def _muat_kuis(h, teks):
    if h['slug'][:2] in BARU:   # semua soalnya di sumber/bank
        q = kuis_ringkas(TAMBAHAN[h['slug'][:5]], h); assert len(q['questions'])==n_soal(h), (h['slug'], len(q['questions'])); BANK[h['slug'][:5]] = q['questions']; return q
    f = S/f'kuis/{h["slug"][:5]}.json'
    q = kuis_ringkas(teks, h) if teks else json.loads(f.read_text('utf8'))
    assert len(q['questions'])==10, (h['slug'], len(q['questions']))
    q['questions'] += kuis_ringkas(TAMBAHAN[h['slug'][:5]], h, 10)['questions']   # soal 11-30 ada di sumber/bank/*.txt
    assert len(q['questions'])==K.SOAL_KUIS and len({x['id'] for x in q['questions']})==K.SOAL_KUIS, h['slug']
    for x in q['questions']: assert len(x['options'])==4 and len(set(x['options']))==4 and 0<=x['answer']<4 and x['explain'], x['id']
    BANK[h['slug'][:5]] = q['questions']; return q

def kuis_html(h, q):
    data = json.dumps(q, ensure_ascii=False).replace('<','\\u003c')
    return f'<section class="quiz" id="kuis" data-quiz-id="{q["id"]}" data-mode="practice" aria-labelledby="kuis-title"><h2 id="kuis-title" class="quiz__title">Kuis {E(h["judul"])}</h2><div class="quiz__mount"><p>Kuis butuh JavaScript.</p></div><script type="application/json" class="quiz__data">{data}</script></section>'

def pager(h):
    L = [m for m in (MOD if h['jalur'] else URUT) if buka(m) and (m['jalur']==h['jalur'] or not h['jalur'])]; i = L.index(h); s = '<nav class="pager" aria-label="Modul sebelumnya dan berikutnya">'
    for j,k,t in ((i-1,'prev','Sebelumnya'),(i+1,'next','Berikutnya')):
        if 0<=j<len(L):
            x=L[j]; s+=f'<a class="pager__link pager__link--{k}" href="{x["slug"]}.html"><span class="pager__hint">{t}{", "+lv_nama(x["jalur"], x["level"]) if x["level"] else ""}</span><span class="pager__title">{E(x["judul"])}</span></a>'
    if DEMO and h['jalur'] and h is L[-1]:
        u = (f'ujian.html?level={h["jalur"]}-l{h["level"]}', f'Ujian teori {lv_nama(h["jalur"], h["level"])}') if BUKA(h['jalur']) else (f'index.html?batu={h["jalur"]}#lengkap', f'Buka semua level {NAMA[h["jalur"]]}')
        s += f'<a class="pager__link pager__link--next" href="{u[0]}"><span class="pager__hint">Berikutnya</span><span class="pager__title">{u[1]}</span></a>'
    return s+'</nav>'

def halaman_materi(h, G):
    f = S/f'konten/{h["slug"]}.md'; md = f.exists()
    if not md: f = f.with_suffix('.html')
    t = pilah(f.read_text('utf8')); m = re.match(r'<!--\n(.*?)\n-->\n', t, re.S)
    meta = dict(x.split(': ',1) for x in m[1].split('\n')); isi = t[m.end():]; soal = None
    if '\n===KUIS===\n' in isi: isi, soal = isi.split('\n===KUIS===\n')
    if h['slug'][:2] in BARU: isi, G = hitung_bonus(isi, G)
    if md: isi = dari_md(isi, h, G)
    if h is KJ: isi = kunci_semua(isi)
    else: isi = sisipkan(isi, h, G)
    isi = re.sub(r'<h1>.*?</h1>\s*', '', isi, count=1, flags=re.S); judul = E(h['judul'])
    lead = re.search(r'<p><strong>Tujuan modul:</strong>\s*(.*?)</p>\s*', isi, re.S)
    if lead: isi = isi.replace(lead[0],'',1); lead = lead[1]; lead = lead[0].upper()+lead[1:]
    else: lead = E(meta['ringkas'])
    isi = siapkan(tautkan(isi, h), G); j = h['jalur']
    if j:
        q = muat_kuis(h, soal); jejak = f'<nav class="jejak" aria-label="Posisi"><a href="{RUMAH[j]}.html">{NAMA[j]}</a><span>{lv_nama(j, h["level"])}</span><span>Modul {h["nomor"]} dari {h["dari"]}</span></nav>'
        bisa = f'<div class="bab__bisa"><p>Setelah modul ini kamu bisa</p><ul>{"".join(f"<li>{E(x)}</li>" for x in h["bisa"])}</ul></div>'
        sisi = f'<div class="bab__batu">{batu(j, malas=False)}<p><b data-tahap-untuk="{j}">Bongkahan</b><br><span data-langkah-untuk="{j}">0 dari {K.langkah(j)} langkah {NAMA[j]}</span></p></div>'
        info = f'<p class="bab__info">Sekitar {lama(h)}, sudah termasuk latihan dan kuis.</p>'
        selesai = f'<section class="selesai" data-selesai><h2>Sudah selesai membaca?</h2><p>Tandai dulu, lalu kerjakan kuisnya. Modul ini dihitung kamu kuasai kalau nilai kuisnya minimal {K.AMBANG_KUIS} dari 10.</p><div class="selesai__aksi"><button type="button" id="mark-done" class="btn btn--primary" aria-pressed="false">Tandai selesai</button><a class="btn btn--ghost" href="#kuis">Kerjakan kuis</a></div></section>'
        ekor = selesai + kuis_html(h, q)
    else:
        jejak = bisa = info = ''; sisi = '' if h is KJ else '<div class="bab__batu bab__sepuluh">'+''.join(f'<a data-jalur="{k}" href="{RUMAH[k]}.html">{kecil(k, 0)}{NAMA[k]}</a>' for k in K.JALUR)+'</div>'; ekor = '' if h is KJ else '<section class="selesai"><h2>Siap mulai?</h2><p>Pilih satu petak, atau ikuti peta belajar kalau bingung mulai dari mana.</p><div class="selesai__aksi"><button type="button" id="mark-done" class="btn btn--primary" aria-pressed="false">Tandai selesai</button><a class="btn btn--ghost" href="peta-belajar.html">Buka peta belajar</a></div></section>'
    utama = f"""<header class="bab"><div class="wadah bab__isi"><div>{jejak}<h1>{judul}</h1><p class="bab__lead">{lead}</p>{bisa}{info}</div>{sisi}</div></header>
<div class="lembar baca"><div class="baca__kisi"><aside aria-label="Daftar isi">{daftar_isi(isi, bool(j))}</aside><div><article class="prose">{isi}</article>{ekor}{pager(h)}</div></div></div>"""
    skrip = ('<script type="module" src="assets/quiz.js" blocking="render"></script>' if j else '')+('<script type="module" src="assets/lab.js"></script>' if 'data-lab=' in isi else '')+('<script type="module" src="assets/latihan.js"></script>' if 'class="isian"' in isi else '')
    rakit(h['slug'], f'{judul} | {NAMA[j] if j else "Belajar Data &amp; HR"}', E(html.unescape(re.sub('<[^>]+>','',meta['ringkas']))), j, utama, h['menit'] or '', skrip)

def isian(L):
    k = json.dumps([{a:b for a,b in x.items() if a in ('t','k','tol')} | ({'persen':1} if x['ket'] in ('%','poin persen') else {}) | ({'u':x['ket']} if re.fullmatch(r'((ribu|juta|miliar) )?rupiah', x['ket'] or '') else {}) for x in L], ensure_ascii=False).replace('<','\\u003c'); s = ''
    for i, x in enumerate(L):
        if x['t']=='pilih': kotak_ = f'<select data-i="{i}"><option value="">Pilih jawaban</option>'+''.join(f'<option>{E(o)}</option>' for o in x['o'])+'</select>'
        else: kotak_ = f'<input data-i="{i}" type="text" autocomplete="off" spellcheck="false"{" inputmode=decimal" if x["t"]=="angka" else ""}>'
        s += f'<label class="isian__baris{" isian__baris--pilih" if x["t"]=="pilih" else ""}"><span>{MD(x["label"])[3:-4]}</span><span class="isian__kotak">{kotak_}{f"<small>{E(x["ket"])}</small>" if x["ket"] else ""}</span></label>'
    return f'<form class="isian">{s}<div class="isian__bar"><button type="submit" class="btn btn--primary btn--sm">Periksa</button><p class="isian__pesan" role="status"></p></div><script type="application/json" class="isian__kunci">{k}</script></form>'

def halaman_praktik(j, lv, G):
    """Ujian praktik satu level. Soalnya dari sumber/praktik/<jalur>-l<level>.md, kuncinya dihitung ulang tiap kali dibangun."""
    awal, L = ujian_praktik.baca(S/f'praktik/{j}-l{lv}.md', pilah); assert len(L)==K.SOAL_PRAKTIK, (j, lv, len(L)); n = lv_nama(j, lv); isi = ''
    for i, s in enumerate(L, 1):
        kotak_ = lab(s['sql'], f'P-{j}-l{lv}.{i}', s['db']) if s['sql'] else isian(s['isian'])
        kunci = f'{blok(s["sql"],"sql")}<div class="lab__hasil lab__hasil--diam">{tabel_hasil(*jalankan_sql(s["sql"], TOKO if s["db"]=="toko" else None))}</div>' if s['sql'] else ''
        isi += f'<section class="tugas" data-tugas="{i}"><h2 id="tugas-{i}">{E(s["judul"])}</h2>{MD(s["teks"])}{kotak_}<div class="tugas__bantu"><button type="button" class="tugas__tombol" data-buka="petunjuk" aria-expanded="false">Petunjuk</button><button type="button" class="tugas__tombol" data-buka="bahas" hidden>Lihat pembahasan, soal ini tidak dihitung</button><button type="button" class="tugas__tombol" data-buka="ulang" hidden>Ulangi soal ini</button></div><div class="tugas__petunjuk" hidden>{MD(s["petunjuk"])}</div><div class="tugas__bahas" hidden><h3 class="tugas__judul">Pembahasan</h3>{kunci}{MD(s["bahas"])}</div></section>'
    isi = re.sub(r'(?<!lab__tabel">)<table>.*?</table>', lambda m: f'<div class="table-wrap">{m[0]}</div>', isi, flags=re.S)
    isi = siapkan(isi, G); toc = daftar_isi(isi, False); naik = f'naik ke {lv_nama(j, lv+1)}' if lv<NL[j] else 'menjadikan batunya cincin'
    utama = f"""<header class="bab"><div class="wadah bab__isi"><div><nav class="jejak" aria-label="Posisi"><a href="{RUMAH[j]}.html">{NAMA[j]}</a><span>{n}</span><span>Ujian praktik</span></nav><h1>Praktik {NAMA[j]} {n}</h1><p class="bab__lead">Delapan soal dengan data seukuran kerja. Benar minimal {K.AMBANG_PRAKTIK}, ditambah lulus teori dan menguasai modulnya, untuk {naik}.</p><p class="bab__info">Tidak ada batas waktu. Jawabanmu tersimpan di browser ini, jadi boleh dicicil.</p></div><div class="bab__batu">{batu(j, malas=False)}<p><b data-tahap-untuk="{j}">Bongkahan</b><br><span data-langkah-untuk="{j}">0 dari {K.langkah(j)} langkah {NAMA[j]}</span></p></div></div></header>
<div class="lembar baca" data-praktik="{j}-l{lv}"><div class="baca__kisi"><aside aria-label="Daftar soal">{toc.replace('Di halaman ini','Daftar soal')}</aside><div><article class="prose">{MD(awal)}{isi}</article>
<section class="selesai" id="nilai" aria-live="polite"><h2 data-nilai-judul>Belum ada yang benar</h2><p data-nilai-ket>Benar minimal {K.AMBANG_PRAKTIK} dari 8 untuk lulus praktik.</p><div class="selesai__aksi"><a class="btn btn--primary" href="{RUMAH[j]}.html" data-nilai-tombol>Kembali ke {NAMA[j]}</a><button type="button" class="btn btn--ghost" id="praktik-ulang">Kosongkan semua jawaban</button></div></section></div></div></div>"""
    rakit(slug_praktik(j,lv), f'Praktik {NAMA[j]} {n} | Belajar Data &amp; HR', f'Ujian praktik {NAMA[j]} level {n}: delapan soal dengan data seukuran kerja.', j, utama, skrip='<script type="module" src="assets/praktik.js" blocking="render"></script>'+('<script type="module" src="assets/lab.js"></script>' if 'data-lab=' in isi else ''))

TABEL_TOKO = [('pesanan','satu baris satu pesanan','pesanan_id, pelanggan_id, waktu, kanal, metode_bayar, status, ongkir'),('item_pesanan','satu baris satu produk di dalam satu pesanan','pesanan_id, produk_id, jumlah, harga_satuan, diskon_persen'),('produk','48 produk','produk_id, nama, kategori, merek, harga_modal, harga_jual'),('pelanggan','satu baris satu pelanggan','pelanggan_id, nama, gender, tahun_lahir, kota, tgl_daftar, sumber_daftar, kode_promo'),('kota','12 kota','kota, provinsi, wilayah'),('iklan_harian','satu baris satu kampanye per hari','tanggal, kanal, kampanye, biaya, tayang, klik, pesanan, pendapatan'),('sesi','satu baris satu kunjungan, Oktober dan November 2026','sesi_id, tanggal, perangkat, sumber, varian, lihat_produk, keranjang, checkout, bayar')]
def kamus_toko(): return '<div class="table-wrap"><table><thead><tr><th>Tabel</th><th>Isinya</th><th>Kolom</th></tr></thead><tbody>'+''.join(f'<tr><td><code>{a}</code></td><td>{b}</td><td>{", ".join(f"<code>{x}</code>" for x in c.split(", "))}</td></tr>' for a,b,c in TABEL_TOKO)+'</tbody></table></div>'
def kotak_bebas(id_): return f'<div class="lab" data-lab="sql" data-db="toko" data-bebas="{id_}"><div class="lab__kode"><pre><code>{warnai("SELECT status, COUNT(*) AS pesanan\nFROM pesanan\nGROUP BY status;","sql")}</code></pre></div><div class="lab__hasil"></div></div>'

def halaman_proyek(p, G):
    """Satu proyek tanpa panduan. Isinya dari sumber/proyek/*.md lewat proyek.py."""
    mentah_ = p['id']=='08'; n = len(p['rubrik'])
    contoh = MD(p['contoh'])
    for i, g in enumerate(p['gambar']): contoh = contoh.replace(f'<p>XGAMBAR{i}X</p>', g)
    unduh = '<a class="btn btn--ghost btn--sm" href="latihan/toko-online-mentah.zip" download>toko-online-mentah.zip</a>'+('' if mentah_ else '<a class="btn btn--ghost btn--sm" href="latihan/toko-online.db" download>toko-online.db</a>')
    data = MD(p['data'])+f'<div class="baris-aksi">{unduh}</div>'+('' if mentah_ else f'<details class="lipat"><summary>Daftar tabel dan kolomnya</summary>{kamus_toko()}</details><details class="lipat"><summary>Tulis query di sini</summary><p>Databasenya sudah siap. Isi kotak ini diingat, jadi boleh ditinggal dan dilanjutkan besok.</p>{kotak_bebas("bebas")}</details>')
    petunjuk = ''.join(f'<div class="petunjuk" hidden><b>Petunjuk {i} dari {len(p["petunjuk"])}</b>{MD(x)}</div>' for i, x in enumerate(p['petunjuk'], 1))
    rubrik = ''.join(f'<li><label><input type="checkbox" data-r="{i}"><span>{E(x)}</span></label></li>' for i, x in enumerate(p['rubrik']))
    isi = f"""<h2 id="pesan">Pesan yang kamu terima</h2><figure class="surat"><figcaption>{E(p['dari'])}</figcaption>{MD(p['pesan'])}</figure>
<h2 id="serahkan">Yang kamu serahkan</h2>{MD(p['serahkan'])}
<h2 id="data">Datanya</h2>{data}
<h2 id="angka">Angka kunci</h2><p>Kalau semua angka ini benar, dasar analisismu sudah benar. Kerjakan laporannya setelah itu.</p>{isian(p['isian'])}
<div class="petunjuk__bar"><button type="button" class="tugas__tombol" id="buka-petunjuk">Mentok? Buka petunjuk pertama</button></div>{petunjuk}
<h2 id="rubrik">Nilai laporanmu sendiri</h2><p>Baca laporanmu seolah kamu yang menerimanya. Centang hanya yang benar-benar ada di sana.</p><ul class="rubrik">{rubrik}</ul><p class="rubrik__jumlah" id="rubrik-jumlah" role="status">0 dari {n}</p>
<h2 id="contoh">Contoh jawaban</h2><div id="contoh-kunci" class="kunci-contoh"><p>Terbuka setelah semua angka kunci benar. Tulis laporanmu dulu, lalu bandingkan. Jawabanmu boleh berbeda selama angkanya sama dan alasannya kuat.</p><button type="button" class="tugas__tombol" id="buka-contoh">Buka sekarang saja</button></div><div id="contoh-isi" hidden>{contoh}</div>"""
    isi = re.sub(r'(?<!lab__tabel">)(?<!table-wrap">)<table>.*?</table>', lambda m: f'<div class="table-wrap">{m[0]}</div>', isi, flags=re.S); isi = siapkan(isi, G)
    toc = daftar_isi(isi, False)
    utama = f"""<header class="kepala kepala--proyek"><div class="wadah"><nav class="jejak" aria-label="Posisi"><a href="proyek.html">Proyek</a><span>{p['tingkat']}</span></nav><h1>{E(p['judul'])}</h1><p>{E(p['ringkas'])}</p><p class="kepala__info">Kira-kira {p['jam']}. {E(p['alat'])}.</p></div></header>
<div class="lembar baca" data-proyek="{p['id']}" data-n="{n}"><div class="baca__kisi"><aside aria-label="Bagian proyek">{toc}</aside><div><article class="prose">{isi}</article>
<section class="selesai" id="nilai" aria-live="polite"><h2 data-proyek-judul>Belum selesai</h2><p data-proyek-ket>Proyek ini selesai kalau semua angka kunci benar dan minimal {n-2} dari {n} butir rubrik terpenuhi.</p><div class="selesai__aksi"><a class="btn btn--primary" href="proyek.html">Semua proyek</a></div></section></div></div></div>"""
    rakit(p['slug'], f'{p["judul"]} | Belajar Data &amp; HR', E(p['ringkas']), '', utama, skrip='<script type="module" src="assets/proyek.js" blocking="render"></script>'+('' if mentah_ else '<script type="module" src="assets/lab.js"></script>'))

def daftar_proyek(L):
    s = ''
    for t in ('Junior','Intermediate','Senior'):
        s += f'<section aria-labelledby="pr-{t.lower()}"><h2 id="pr-{t.lower()}">{t}</h2><ul class="kisi-kartu kisi-kartu--dua">'+''.join(f'<li class="wb-card" data-proyek-kartu="{p["id"]}"><h3 class="wb-card__title"><a href="{p["slug"]}.html">{E(p["judul"])}</a></h3><p class="wb-card__summary">{E(p["ringkas"])}</p><p class="wb-card__meta">{p["jam"]}. {E(p["alat"])}.</p><p class="wb-card__status" data-status>Belum dimulai</p></li>' for p in L if p['tingkat']==t)+'</ul></section>'
    return s

KUNCI_LAMA = {'da-03-rumus-inti-sheet-karyawan': 'da-03', 'da-04-lookup-tanggal-teks': 'da-04', 'da-05-data-cleaning-sheet-data-kotor': 'da-05', 'da-06-pivottable-sheet-karyawan': 'da-06',
 'hr-02-hr-07-rekrutmen-sheet-rekrutmen': 'hr-02', 'hr-06-hr-07-survei-engagement-sheet-survei': 'hr-06', 'da-08-statistik': 'da-08'}
def kunci_semua(isi):
    """Satu bagian per petak. Jawaban modul Excel yang lama ditulis di konten/kunci-jawaban.html, sisanya dikumpulkan dari modulnya."""
    kepala, *P = re.split(r'(?=<h2 id=")', isi); lama = {}
    for p in P: i = re.match(r'<h2 id="([^"]+)">', p)[1]; lama[KUNCI_LAMA[i]] = (i, p.split('</h2>', 1)[1])
    s = kepala
    for j in K.JALUR:
        baru = {m: (kode, judul, L) for kode, judul, L, m in KUNCI.get(j, [])}; t = ''
        for h in MOD:
            m = h['slug'][:5]
            if h['jalur'] != j or m not in lama and m not in baru: continue
            i, badan = lama.get(m, (f'kunci-{m}', '')); L = baru[m][2] if m in baru else []
            t += f'<h3 id="{i}">{E(h["judul"])}</h3>'+badan+''.join(f'<div class="jwb" data-soal="{m} {no}"><p><strong>Soal {no.split(".")[-1]}</strong></p>{q}<details><summary>Lihat jawaban</summary>{a}</details></div>' for no, q, a in L)
        # penandanya dibaca gerbang, supaya pembeli hanya menerima jawaban dari batu miliknya
        if t: s += ('' if DEMO else f'<!--batu:{j}-->')+f'<h2 id="kunci-{j}">{NAMA[j]}</h2>'+t+('' if DEMO else '<!--/batu-->')
    return s

JUDUL = {'index':('Belajar Data &amp; HR: sepuluh petak, sepuluh batu','Excel, SQL, Python, Power BI, Statistik, EDA, HR, Marketing, Sales, dan Keuangan. Tiap petak berdiri sendiri, dari dasar sampai bisa dipakai kerja.'),
 'peta-belajar':('Peta belajar | Belajar Data &amp; HR','Urutan belajar yang disarankan: data analyst dari nol, HR analyst, analis bisnis, dan jalur singkat untuk mengulang.'),
 'dataset':('Dataset | Belajar Data &amp; HR','Semua data latihan, dengan kamus kolom, konteks, dan pertanyaan untuk dijawab.'),
 'lembar-kerja':('Lembar kerja | Belajar Data &amp; HR','File Excel latihan per modul.'),'ujian':('Ujian | Belajar Data &amp; HR','Ujian naik level untuk tiap petak dan ujian akhir campuran.'),
 'proyek':('Proyek | Belajar Data &amp; HR','Sepuluh permintaan yang kabur, data yang besar, dan tidak ada panduan. Dikerjakan seperti di kantor.'),
 'progres':('Progres | Belajar Data &amp; HR','Yang sudah kamu kuasai dan langkah berikutnya.'),'unduhan':('Unduhan | Belajar Data &amp; HR','Tautan resmi untuk Python, SQL, dan Excel, file latihan, dan referensi gratis.')}

def siapkan_demo():
    """jualan/ dibuat dari nol tiap kali, jadi tidak ada sisa dari situs lengkap. Yang disalin hanya tampilan, mesin, dan data latihannya."""
    shutil.rmtree(A, ignore_errors=True); (A/'assets').mkdir(parents=True); (A/'latihan').mkdir()
    for d in ('batu','fonts','sql'): shutil.copytree(AKAR/'assets'/d, A/'assets'/d)
    for f in [*(AKAR/'assets').glob('*.css'), *(AKAR/'assets').glob('*.js'), AKAR/'assets/favicon.svg', *(S/'penawaran').glob('jual.*'), S/'penawaran/og.jpg']:
        if f.name not in ('catalog.js','proyek.js','tamat.js'): shutil.copy(f, A/'assets')
    # file yang diunduh notebook dan API latihan tetap terbuka di sini, karena situs lengkapnya dikunci
    for f in ('toko-online.db', *DATA_PY): shutil.copy(AKAR/'latihan'/f, A/'latihan')
    shutil.copytree(AKAR/'latihan/api', A/'latihan/api')
    shutil.copy(AKAR/'sw.js', A)
def salin_rujukan():
    """File latihan, lembar kerja, dan foto yang benar-benar ditautkan halaman di situs jualan."""
    for f in A.glob('*.html'):
        for r in re.findall(r'(?:href|src)="((?:latihan|lembar-kerja|assets/foto)/[^"?#]+)', f.read_text('utf8')):
            if not (A/r).exists(): (A/r).parent.mkdir(exist_ok=True); shutil.copy(AKAR/r, A/r)

def tautan_lembar():
    """Tiap lembar kerja Excel punya satu tautan ke materinya. Tautannya mengikuti situs yang sedang dibangun."""
    situs = alamat.JUALAN if DEMO else alamat.LENGKAP
    for f in sorted((A/'lembar-kerja').glob('*.xlsx')):
        lama = f.read_bytes(); isi = io.BytesIO()
        with zipfile.ZipFile(f) as z, zipfile.ZipFile(isi, 'w') as b:
            for i in z.infolist():
                x = z.read(i)
                if i.filename.endswith('.rels'): x = re.sub(rb'Target="https://[^"]*/([\w-]+\.html)"', lambda m: f'Target="{situs}{m[1].decode()}"'.encode(), x)
                b.writestr(i, x)
        if isi.getvalue() != lama: f.write_bytes(isi.getvalue())
def periksa_alamat():
    """Situs jualan tidak boleh menyebut alamat situs lama atau situs yang dikunci di tempat yang bisa diklik pengunjung."""
    asing = re.compile(rb'https?://[\w.-]*github\.io[^\s"<]*|https://github\.com/sanclorance[^\s"<]*')
    for f in A.rglob('*'):
        if not f.is_file(): continue
        bagian = {f.name: f.read_bytes()}
        if f.suffix in ('.xlsx', '.zip'):
            with zipfile.ZipFile(f) as z: bagian = {n: z.read(n) for n in z.namelist()}
        for n, b in bagian.items():
            m = [x for x in asing.findall(b) if not x.startswith(alamat.JUALAN.encode())]; assert not m, (str(f.relative_to(A)), n, m[0])

# ---------- halaman penawaran, beranda situs jualan ----------
def jam(L): return round(sum(m['menit'] for m in L)/60)
def ribu(n): return f'{n:,}'.replace(',', '.')
def coba():
    """Satu soal SQL yang bisa langsung dikerjakan. Isi awalnya query yang sudah jalan, tinggal satu kata yang diganti."""
    awal = "SELECT departemen, COUNT(*) AS jumlah\nFROM karyawan\nWHERE status = 'Aktif'\nGROUP BY departemen\nORDER BY jumlah DESC;"
    kol, baris = jalankan_sql(awal.replace('Aktif','Keluar')); kunci = json.dumps({'kolom':kol,'baris':[list(b) for b in baris],'urut':True}, ensure_ascii=False).replace('<','\\u003c')
    return f'<div class="lab lab--soal" data-lab="sql" data-soal="coba"><div class="lab__kode"><pre><code>{warnai(awal,"sql")}</code></pre></div><div class="lab__hasil">{tabel_hasil(*jalankan_sql(awal))}</div><script type="application/json" class="lab__kunci">{kunci}</script></div>'
def peta():
    """Isi semua petak. Yang bisa dibuka di situs jualan berupa tautan."""
    s = ''
    def judul(m): return f'<a href="{m["slug"]}.html">{E(m["judul"])}</a>' if buka(m) else E(m['judul'])
    for k, nama, ket in K.KELOMPOK:
        P = [(j, v) for j, v in K.JALUR.items() if v['kelompok'] == k]
        s += f'<div class="isi-petak" style="--n:{len(P)}"><div class="isi-petak__nama"><h3 id="ip-{k}">{nama}</h3><p>{ket}</p></div><ul class="isi-petak__baris">'
        for j, v in P:
            L = [m for m in MOD if m['jalur']==j]; n = sum(map(buka, L))
            s += f'<li data-jalur="{j}"><div class="isi-petak__kepala">{kecil(j, 4)}<div><h4><a href="{RUMAH[j]}.html">{v["nama"]}</a></h4><p>{len(L)} modul, {jam(L)} jam</p><p class="isi-petak__gratis">{KATA[n].capitalize()} gratis</p></div></div><ul>{"".join(f"<li>{judul(m)}</li>" for m in L)}</ul></li>'
        s += '</ul></div>'
    return s
def rp(n): return 'Rp'+ribu(n)
def isi_penawaran():
    """Harga untuk 1 sampai 10 batu. Yang tertulis di isi.toml dipakai apa adanya, sisanya gabungan paket termurah."""
    isi = tomllib.loads((S/'penawaran/isi.toml').read_text('utf8')); T = {int(k): v for k, v in isi['harga'].items()}; n = len(K.JALUR)
    assert re.fullmatch(r'(62\d{8,13})?', isi['wa']), 'nomor wa harus berawalan 62'; assert {1, n} <= T.keys(), f'harga 1 dan {n} batu wajib diisi'
    H = [0]
    for i in range(1, n+1): H.append(T.get(i) or min(H[i-k]+p for k, p in T.items() if k < i))
    return isi['wa'], T, H
def per_petak():
    """Ukuran tiap petak: modul, jam, soal kuis, soal praktik, lembar kerja, notebook."""
    lk = {f.name[3:8] for f in (AKAR/'lembar-kerja').glob('lk-*.xlsx')}; nb = {'py': 4, 'st': 1}; d = {}
    for j in K.JALUR:
        L = [m for m in MOD if m['jalur']==j]; d[j] = dict(modul=len(L), jam=jam(L), kuis=sum(map(n_soal, L)), praktik=NL[j]*K.SOAL_PRAKTIK, lk=sum(m['slug'][:5] in lk for m in L), nb=nb.get(j, 0))
    assert sum(x['lk'] for x in d.values()) == len(lk) and sum(nb.values()) == len(list((AKAR/'latihan').glob('*.ipynb')))
    return d
def rentang(L, satuan=''):
    L = sorted(set(L)); return (f'{ribu(L[0])} {"atau" if len(L)==2 else "sampai"} {ribu(L[-1])}' if len(L) > 1 else ribu(L[0]))+satuan
def daftar_harga(T):
    n = len(K.JALUR); return '<dl class="harga">'+''.join(f'<div><dt>{"Semua, "+str(k) if k==n else k} batu</dt><dd>{rp(p)}</dd></div>' for k, p in sorted(T.items()))+'</dl>'
def pilih_batu(wa, H, D):
    """Pembeli memilih batunya sendiri. Total dan isi pesannya dihitung jual.js, tanpa JavaScript tombolnya tetap membuka WhatsApp."""
    ubin = ''.join(f'<li><label class="pilih__batu" data-jalur="{j}"><input type="checkbox" name="batu" value="{j}">{kecil(j,4)}<b>{v["nama"]}</b><span>{D[j]["modul"]} modul, {D[j]["jam"]} jam</span></label></li>' for j, v in K.JALUR.items())
    teks = 'Halo, aku mau tanya soal Belajar Data & HR.'
    aksi = f'<a class="btn btn--primary btn--lg" data-kirim href="https://wa.me/{wa}?text={urllib.parse.quote(teks)}" target="_blank" rel="noopener">Tanya lewat WhatsApp</a>' if wa else '<span class="tawar__tunggu">Pemesanan belum dibuka.</span>'
    return f'<form class="pilih" id="pilih-batu" data-harga="{json.dumps(H)}" data-wa="{wa}"><fieldset><legend>Pilih batunya</legend><ul class="pilih__kisi">{ubin}</ul></fieldset><div class="tawar__beli pilih__total"><div role="status"><p class="pilih__judul" data-judul>Mulai dari satu batu</p><p class="tawar__harga" data-total>{rp(H[1])}</p><p class="pilih__lagi" data-lagi>Pilih batu yang kamu butuhkan, totalnya dihitung di sini.</p></div><p class="tawar__aksi">{aksi}<button type="button" class="btn btn--ghost btn--lg" data-semua hidden>Pilih semua</button></p></div></form>'
def isi_batu(D):
    """Rincian tiap batu: ukurannya, dan yang bisa dikerjakan setelah tiap level."""
    S2 = []
    for j, v in K.JALUR.items():
        d = D[j]; ikut = [f'{d["kuis"]} soal kuis dengan pembahasan', f'{d["praktik"]} soal ujian praktik']+([f'{d["lk"]} lembar kerja Excel yang memeriksa jawabanmu sendiri'] if d['lk'] else [])+([f'{d["nb"]} notebook Google Colab'] if d['nb'] else [])
        S2.append(f'<details data-jalur="{j}"><summary>{kecil(j,4)}<span><b>{v["nama"]}</b><small>{d["modul"]} modul, {d["jam"]} jam</small></span></summary><div class="isi-batu__isi"><p>{v["desk"]}</p><h4>Setelah selesai, kamu bisa</h4><dl>'+''.join(f'<div><dt>{n}</dt><dd>{E(p)}</dd></div>' for n, p in zip(v['level'], v['posisi']))+f'</dl><h4>Yang ikut di dalamnya</h4><p>{", ".join(ikut)}.</p></div></details>')
    t = (len(S2)+1)//2; return f'<div>{"".join(S2[:t])}</div><div>{"".join(S2[t:])}</div>'   # dua kolom terpisah, jadi membuka satu batu tidak menggeser kolom sebelahnya
def banding(H, D):
    P = [m for m in MOD if buka(m)]; nu = sum(BUKA(j) for j in K.JALUR); U = sum(NL.values()); soal = lambda L: sum(map(n_soal, L)); V = D.values()
    R = [('Modul', len(P), rentang(x['modul'] for x in V), len(MOD)), ('Lama belajar', f'{jam(P)} jam', rentang((x['jam'] for x in V), ' jam'), f'{jam(MOD)} jam'), ('Soal kuis', ribu(soal(P)), rentang(x['kuis'] for x in V), ribu(soal(MOD))),
         ('Ujian naik level', 2*nu, rentang(2*n for n in NL.values()), 2*U), ('Soal ujian praktik', nu*K.SOAL_PRAKTIK, rentang(x['praktik'] for x in V), U*K.SOAL_PRAKTIK),
         ('Proyek tanpa panduan', 'Tidak ada', 'Tidak ada', len(PROYEK)), ('Ujian akhir gabungan', 'Tidak ada', 'Tidak ada', 'Ada'), ('Harga', 'Gratis', rp(H[1]), rp(H[-1]))]
    return ''.join(f'<tr><th scope="row">{a}</th>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for a, *r in R)
def halaman_penawaran():
    wa, T, H = isi_penawaran(); D = per_petak()
    proyeknya = ''.join(f'<li><b>{E(p["judul"])}</b><span>{p["tingkat"]}, {p["jam"]}</span></li>' for t in ('Junior','Intermediate','Senior') for p in PROYEK if p['tingkat']==t)
    d = dict(slot=beranda(), coba=coba(), peta=peta(), n_modul=str(len(MOD)), n_gratis_kata=KATA_BESAR[sum(map(buka, MOD))], dari=E(PROYEK[0]['dari']), pesan=MD(PROYEK[0]['pesan']), proyek=proyeknya, harga=daftar_harga(T), pilih=pilih_batu(wa, H, D), isi_batu=isi_batu(D), banding=banding(H, D), harga_satu=rp(H[1]))
    u = pilah((S/'penawaran/index.html').read_text('utf8')); u = re.sub(r'\{\{(\w+)\}\}', lambda m: d[m[1]], u)
    rakit('index', 'Belajar Data &amp; HR: sepuluh petak dari Excel sampai Keuangan', 'Materi belajar mandiri berbahasa Indonesia dengan latihan yang langsung diperiksa. Tiap petak bisa dicoba gratis, tanpa daftar.', '', u, skrip='<script type="module" src="assets/lab.js"></script><script type="module" src="assets/jual.js"></script>')

def awan():
    """Pengaturan untuk Cloudflare Pages. Tanpa _redirects, tiap alamat berakhiran .html dialihkan dulu ke alamat tanpa akhiran."""
    L = sorted(f.stem for f in A.glob('*.html') if f.stem != 'index')
    (A/'_redirects').write_text('/index.html / 200\n'+''.join(f'/{x}.html /{x} 200\n' for x in L), 'utf8')
    (A/'_headers').write_text('/*\n  X-Frame-Options: SAMEORIGIN\n/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/batu/*\n  Cache-Control: public, max-age=2592000\n', 'utf8')
    if not DEMO: return
    (A/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {alamat.JUALAN}sitemap.xml\n', 'utf8')
    (A/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{alamat.JUALAN}{x}</loc></url>\n' for x in ['']+[f'{x}.html' for x in L if x not in ('404','progres')])+'</urlset>\n', 'utf8')
    # GitHub Pages menampilkan 404.html untuk alamat sedalam apa pun, jadi semua tautannya harus dihitung dari akar situs.
    f = A/'404.html'; akar = '/'+alamat.JUALAN.split('/', 3)[3]; t = f.read_text('utf8')
    f.write_text(re.sub(r'\b(href|src)="(?!https?:|[#/]|data:|mailto:)', rf'\1="{akar}', t), 'utf8')
    ada = {f.stem for f in A.glob('*.html')}; assert ada == ADA, ada ^ ADA   # tidak boleh ada halaman lain di situs jualan

PROYEK = []
def bangun(hanya=None):
    global DB, TOKO
    if DEMO: siapkan_demo()
    else: buat_db.buat(); buat_data.api(); buat_data.bulanan(); buat_data.proyek(); buat_bisnis.buat()
    DB = sqlite3.connect(AKAR/'latihan/kantor.db'); TOKO = sqlite3.connect(f'file:{AKAR}/latihan/toko-online.db?mode=ro', uri=True); G = gambar.semua() | dict(tabel_petak=tabel_petak(), jam_total=str(round(sum(m['menit'] for m in MOD)/60)), bulan_total=KATA[round(sum(m['menit'] for m in MOD)/60/5/4.35)])
    kurang = [h['slug'] for h in MOD if not any((S/f'konten/{h["slug"]}{x}').exists() for x in ('.md','.html'))]
    for j in K.JALUR:
        for lv in range(1,BUKA(j)+1):
            if not (S/f'praktik/{j}-l{lv}.md').exists(): kurang.append(f'{j}-l{lv}'); continue
            if not hanya or f'{j}-l{lv}' in hanya: halaman_praktik(j, lv, G)
    for h in MOD:
        if not buka(h) or h['slug'] in kurang or (hanya and h['slug'][:5] not in hanya): continue
        halaman_materi(h, G)
    if hanya: return print('sebagian:', hanya)
    for h in (MULAI, KJ): halaman_materi(h, G)
    PROYEK[:] = proyek.semua(); n = sum(map(len, BANK.values()))
    for s,(ju,r) in JUDUL.items():
        if DEMO and s in ('index','proyek'): continue
        u = pilah((S/f'halaman/{s}.html').read_text('utf8'))
        for a,b in dict(slot=beranda(), pilih=pilih_ujian(), jalan=peta_belajar(), tes=tes_ulang(), dataset=kamus.halaman(DEMO), jml_modul=str(len(MOD)), jml_petak=str(len(K.JALUR)), proyek=daftar_proyek(PROYEK), kamus_toko=kamus_toko(), jml_soal=f"{n:,}".replace(",","."), jam=str(sum(m['menit'] for m in MOD)//60)).items(): u = u.replace('{{'+a+'}}', b)
        u = re.sub(r'\{\{ukuran:([^}]+)\}\}', lambda m: (lambda b: f'{b/1048576:.1f} MB'.replace('.',',') if b >= 1048576 else f'{b/1024:.0f} KB' if b >= 1024 else f'{b} byte')((AKAR/m[1]).stat().st_size), u)
        rakit(s, ju, r, '', u, skrip='<script type="module" src="assets/quiz.js" blocking="render"></script>' if s=='ujian' else '')
    rakit('404', 'Halaman tidak ada | Belajar Data &amp; HR', 'Halaman yang kamu buka tidak ada.', '', pilah((S/'halaman/404.html').read_text('utf8')))
    if DEMO: halaman_penawaran()
    for p in [] if DEMO else PROYEK: halaman_proyek(p, G)
    for j,s in RUMAH.items(): rakit(s, f'{NAMA[j]} | Belajar Data &amp; HR', E(K.JALUR[j]['kekuatan']+' '+K.JALUR[j]['desk']), j, kotak(j))
    # satu bank per petak: ujian satu petak lebih ringan, dan pembeli satu batu tidak ikut memuat soal batu lain
    (A/'assets/bank.json').unlink(missing_ok=True)
    for j in K.JALUR: (A/f'assets/bank-{j}.json').write_text(json.dumps({m['slug'][:5]: BANK[m['slug'][:5]] for m in MOD if m['jalur']==j and m['slug'][:5] in BANK}, ensure_ascii=False, separators=(',',':')), 'utf8')
    notebook()
    if DEMO: salin_rujukan()
    katalog(); untuk_hp()
    tautan_lembar()
    if DEMO: nama_simpanan(); periksa_alamat()
    versi(); awan(); sw(); print('selesai', 'situs jualan:' if DEMO else 'situs lengkap:', len(BANK), 'modul,', sum(map(len,BANK.values())), 'soal', 'BELUM ADA: '+' '.join(x[:5] for x in kurang) if kurang else '')
    if not DEMO and not kurang: subprocess.run([sys.executable, __file__, '--demo'], check=True)

DATA_PY = ('latihan-people-analytics.xlsx','kantor.db','pelamar-per-bulan.zip','eksperimen-pelatihan.csv')   # yang dipakai jalur Python
NB = ['latihan/python-1-beginner.ipynb','latihan/python-2-junior.ipynb','latihan/python-3-intermediate.ipynb','latihan/python-4-senior.ipynb','latihan/python-statistik.ipynb']
def notebook():
    """Kode jalur Python jadi satu notebook per level. Soal jadi sel kosong untuk diisi."""
    situs=alamat.JUALAN if DEMO else alamat.LENGKAP
    pola=re.compile(r'^(## .*?|### .*?)$|^:::soal (\S+) python\n(.*?)\n---\n.*?^:::$|^```python run( galat)?\n(.*?)^```$',re.S|re.M)
    for lv, berkas_nb in enumerate(NB[:1] if DEMO else NB):
        # empat notebook petak Python, lalu satu untuk kode di petak Statistik
        M_ = [h for h in MOD if (h['jalur']=='py' and h['level']==lv+1 if lv<4 else h['jalur']=='st') and (S/f'konten/{h["slug"]}.md').exists() and pola.search(pilah((S/f'konten/{h["slug"]}.md').read_text('utf8')))]
        sel=[]; isinya=''.join((S/f'konten/{h["slug"]}.md').read_text('utf8') for h in M_)
        berkas=json.dumps([x for x in DATA_PY if x in isinya])
        def tambah(jenis,isi):
            c={'cell_type':jenis,'id':f'sel-{len(sel):03d}','metadata':{},'source':isi.strip('\n').splitlines(True)}
            if jenis=='code': c.update(execution_count=None,outputs=[])
            sel.append(c)
        tambah('markdown',f'# Python {K.LEVEL[lv] if lv<4 else "untuk Statistik"}\nNotebook pendamping [{situs}]({situs}). Jalankan sel dari atas ke bawah dengan `Shift + Enter`. Penjelasan tiap kode ada di halaman materinya.')
        tambah('code','# Jalankan sel ini dulu: mengunduh file latihan kalau belum ada.\nimport os, urllib.request\n\nSUMBER = "'+alamat.DATA+'"\nfor nama in '+berkas+':\n    if not os.path.exists(nama):\n        minta = urllib.request.Request(SUMBER + nama, headers={"User-Agent": "notebook-latihan"})\n        isi = urllib.request.urlopen(minta, timeout=60).read()\n        with open(nama, "wb") as berkas:\n            berkas.write(isi)\nprint("siap")')
        for h in M_:
            f=S/f'konten/{h["slug"]}.md'
            t=pilah(f.read_text('utf8')).split('\n===KUIS===\n')[0]; tambah('markdown',f'# {h["judul"]}\n[Buka materinya]({situs}{h["slug"]}.html)'); tunda=''
            for m in pola.finditer(t):
                if m[1]: tunda=m[1]; continue
                if tunda: tambah('markdown',tunda); tunda=''
                if m[2]: tambah('markdown',f'**Soal {m[2].split(".")[-1]}.** '+m[3].strip()); tambah('code','# tulis jawabanmu di sini')
                else: tambah('code','# Hapus tanda pagar di bawah untuk melihat pesan errornya.\n'+''.join(('' if re.match(r'(import|from) ',x) else '# ')+x+'\n' for x in m[5].rstrip().split('\n')) if m[4] else m[5])
        nb={'cells':sel,'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}},'nbformat':4,'nbformat_minor':5}
        (A/NB[lv]).write_text(json.dumps(nb,ensure_ascii=False,indent=1),'utf8')

DATA_BERCAP = (*(f'assets/bank-{j}.json' for j in K.JALUR),'assets/sql/pekerja.js','latihan/kantor.db','latihan/toko-online.db')
def katalog():
    J=lambda x: json.dumps(x, ensure_ascii=False)
    p=',\n'.join('  '+J({'slug':h['slug'],'jalur':h['jalur'],'level':h['level'],'nomor':h['nomor'],'code':h['kode'],'title':h['judul'],'minutes':h['menit'],'bisa':h['bisa']}) for h in H)
    q=',\n'.join('  '+J({'id':h['slug'][:5],'slug':h['slug'],'code':h['kode'],'title':h['judul'],'soal':n_soal(h)}) for h in KUIS)
    (A/'assets/catalog.js').write_text(f"""// Dibuat otomatis oleh sumber/bangun.py dari sumber/kurikulum.py. Jangan diedit langsung.
// Urutan PAGES, QUIZZES, dan UJIAN dipakai Kunci Progres: isi baru hanya boleh ditambah di akhir.
export const PAGES = [\n{p}\n];
export const QUIZZES = [\n{q}\n];
export const UJIAN = {J(K.UJIAN)};
// Jumlah halaman dan kuis pada Kunci Progres versi lama, supaya kodenya tetap terbaca.
export const V1 = {J(K.V1)};
export const V2 = {J(K.V2)};
export const V3 = {J(K.V3)};
export const BERKAS = {J({f: cap(f) for f in DATA_BERCAP})};
export const DEMO = {J(DEMO)};
// alamat situs jualan, untuk batu yang belum dibeli
export const JUALAN = {J('' if DEMO else alamat.JUALAN)};
// Banyak level yang terbuka penuh di tiap petak. Di situs jualan 1 atau 0.
export const BUKA = {J({j: BUKA(j) for j in K.JALUR})};
// Halaman yang tidak ada di situs ini.
export const TERKUNCI = {J([m['slug'] for m in MOD if not buka(m)])};
export const PETA = {J({x['id']: [f'{j}-l{lv}' for j, lv, _ in x['langkah']] for x in K.PETA})};
export const TAHAP = {J([list(t) for t in K.TAHAP])};
export const JALUR = {json.dumps({j:{k:v[k] for k in ('nama','kelompok','rumah','level','batu','nama_batu','asal','kekuatan','posisi')} for j,v in K.JALUR.items()}, ensure_ascii=False, indent=1)};
export const DISPLAY_ORDER = {J([h['slug'] for h in URUT])};
export const PRAKTIK = {J({f'{j}-l{i}': slug_praktik(j,i)+'.html' for j in K.JALUR for i in range(1,NL[j]+1)})};
export const PROYEK = {J([{'id':p['id'],'slug':p['slug'],'judul':p['judul'],'tingkat':p['tingkat'],'angka':len(p['isian']),'rubrik':len(p['rubrik'])} for p in sorted(PROYEK, key=lambda p: p['id'])])};
export const AMBANG = {J({'kuis':K.AMBANG_KUIS,'ujian':K.AMBANG_UJIAN,'praktik':K.AMBANG_PRAKTIK})};
export const SOAL_PRAKTIK = {K.SOAL_PRAKTIK};
export const EXAM_QUESTION_COUNT = 30;
export const STORAGE_KEY = 'bdh:progress:v1';
""",'utf8')

def cap(f): return f'{f}?v={hashlib.sha256((A/f).read_bytes()).hexdigest()[:8]}'
BERCAP = re.compile(r'assets/(?:[\w-]+\.(?:css|js|svg)|(?:gambar|foto)/[\w-]+\.\w+)')
def polos(t): return html.unescape(re.sub(r'<[^>]+>', '', t)).strip()
def lebar_kata(sel):
    """Perkiraan lebar (px) bagian terpanjang yang tidak boleh dipotong di satu sel, di layar HP."""
    kode = [len(polos(k)) for k in re.findall(r'<code[^>]*>(.*?)</code>', sel, re.S)]
    kata = [len(w) for w in polos(re.sub(r'<code[^>]*>.*?</code>', ' ', sel, flags=re.S)).split()]
    return max([8.6*min(k, 22)+8 for k in kode] + [7.6*k for k in kata] + [0])
def tabel_hp(m):
    """Tabel yang terlalu lebar untuk HP diberi label per sel, lalu di layar kecil tampil sebagai kartu (kelas .tumpuk)."""
    t = m[1]
    if 'colspan' in t or 'rowspan' in t or '<thead' not in t: return m[0]
    judul = [polos(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', re.search(r'<thead.*?</thead>', t, re.S)[0], re.S)]
    badan = re.search(r'<tbody.*?</tbody>', t, re.S)
    if not badan or len(judul) < 3: return m[0]
    baris = [re.findall(r'<(t[dh])([^>]*)>(.*?)</\1>', r, re.S) for r in re.findall(r'<tr[^>]*>(.*?)</tr>', badan[0], re.S)]
    if any(len(b) != len(judul) for b in baris): return m[0]
    kol = list(zip(*[[c[2] for c in b] for b in baris])); n = len(judul)
    perlu = sum(max([lebar_kata(c) for c in k]+[7.6*max([len(w) for w in j.split()]+[0])]) for k, j in zip(kol, judul)) + 14*(n-1)
    panjang = sum(sum(len(polos(c)) for c in k)/len(k) > 20 for k in kol)
    angka_semua = all(re.fullmatch(r'[-+]?(?:Rp)?[\d.,\s]*(?:%|x|jt|juta|poin|hari|orang|jam)?|[-–]?', polos(c)) for k in kol[1:] for c in k)
    if n > 6: return m[0].replace('table-wrap', 'table-wrap lebar', 1)   # terlalu banyak kolom untuk kartu, digeser saja
    if angka_semua or (perlu <= 345 and (panjang == 0 or (panjang == 1 and n == 3))): return m[0]
    def isi(r):
        i = iter(range(n))
        def sel(c):
            k = next(i); return f'<{c[1]}{c[2]}' + (f' data-k="{html.escape(judul[k])}"' if k else '') + f'><span class="sel">{c[3]}</span></{c[1]}>'
        return re.sub(r'<(t[dh])([^>]*)>(.*?)</\1>', sel, r[0], flags=re.S)
    baru = re.sub(r'<tr[^>]*>.*?</tr>', isi, badan[0], flags=re.S)
    return '<div class="table-wrap tumpuk">' + t.replace(badan[0], baru) + '</div>'
def untuk_hp():
    n = 0
    for f in A.glob('*.html'):
        t = re.sub(r'<th([^>]*)>\s*</th>', r'<td\1></td>', f.read_text('utf8')); a = re.search(r'<article class="prose">.*?</article>', t, re.S) # pojok tabel yang kosong bukan judul kolom
        if not a: f.write_text(t, 'utf8'); continue
        b = re.sub(r'<div class="table-wrap">\s*(<table.*?</table>)\s*</div>', tabel_hp, a[0], flags=re.S)
        # rumus dan teks biasa boleh turun baris, kecuali yang disusun berkolom dengan spasi
        def pre(m):
            x = polos(m[2]); return m[0] if re.search(r'\S {3,}\S|[│├└─┌┐]', x) else f'<pre class="lunak"{m[1]}>{m[2]}</pre>'
        simpan = []
        b = re.sub(r'<div class="(?:py|lab)[ "].*?(?=<(?:h2|h3|p|ul|ol|figure|section|blockquote|div class="(?:soal|table-wrap|py|lab))\b)', lambda m: simpan.append(m[0]) or f'\x00{len(simpan)-1}\x00', b, flags=re.S)
        b = re.sub(r'<pre(?! class)([^>]*)>(.*?)</pre>', pre, b, flags=re.S)
        b = re.sub('\x00(\\d+)\x00', lambda m: simpan[int(m[1])], b)
        b = re.sub(r'(?<!>)<code>([^<\n]{1,22})</code>|(?<=[^e]>)<code>([^<\n]{1,22})</code>', lambda m: f'<code class="utuh">{m[1] or m[2]}</code>', b)
        # rumus panjang: utamakan turun baris setelah koma atau kurung buka, bukan di tengah kata
        b = re.sub(r'(?<!>)<code>([^<\n]{23,})</code>|(?<=[^e]>)<code>([^<\n]{23,})</code>', lambda m: '<code>'+re.sub(r'([,(|])(?=\S)(?<!\d,(?=\d))', r'\1<wbr>', m[1] or m[2])+'</code>', b)
        n += b.count('table-wrap tumpuk'); f.write_text(t.replace(a[0], b), 'utf8')
    print('tabel yang jadi kartu di HP:', n)

def nama_simpanan():
    """Nama simpanan browser di situs jualan dibuat beda. Demo hanya mengenal 12 modul, jadi kalau kedua situs sempat dibuka
    di satu alamat (misalnya GitHub Pages), progres situs lengkap akan tertimpa kalau namanya sama."""
    for f in [*A.glob('*.html'), *(A/'assets').glob('*.js'), A/'sw.js']:
        t = f.read_text('utf8'); b = re.sub(r'(?<![\w-])bdh:', 'coba-bdh:', t).replace("startsWith('bdh-')", "startsWith('coba-bdh-')")
        if b != t: f.write_text(b, 'utf8')

def versi():
    """Tiap CSS, JS, dan gambar materi diberi cap isi (?v=...). Pembaca lama yang masih memegang simpanan offline tidak pernah mendapat halaman baru dengan skrip lama."""
    peta = json.dumps({'imports': {f'./assets/{x.name}': './'+cap(f'assets/{x.name}') for x in sorted((A/'assets').glob('*.js'))}}, separators=(',',':'))
    for f in A.glob('*.html'):
        t = f.read_text('utf8'); t = re.sub(r'(src|href)="('+BERCAP.pattern+')"', lambda m: f'{m[1]}="{cap(m[2])}"', t)
        f.write_text(t.replace('</title>', f'</title>\n  <script type="importmap">{peta}</script>', 1), 'utf8')

def sw():
    f=sorted(str(x.relative_to(A)) for g in ('*.html','assets/**/*','latihan/*') for x in A.glob(g) if x.is_file() and not x.name.endswith('.txt') and not x.name.startswith(('ayun-','toko-','og.')))
    logika=re.sub(r"const nameCache = '.*?'",'',(A/'sw.js').read_text(encoding='utf-8'),count=1).encode()
    x=hashlib.sha256(b''.join((A/i).read_bytes() for i in f)+logika).hexdigest()[:10]
    t=(A/'sw.js').read_text('utf8')
    t=re.sub(r"const nameCache = '.*?'",f"const nameCache = '{'coba-' if DEMO else ''}bdh-{x}'",t,count=1); t=re.sub(r'const paths = \[.*?\]\n','const paths = '+json.dumps(['./']+[cap(i) if BERCAP.fullmatch(i) or i in DATA_BERCAP else i for i in f],separators=(',',':'))+'\n',t,count=1,flags=re.S)
    if DEMO: assert t.count('const adaGerbang = true')==1; t=t.replace('const adaGerbang = true','const adaGerbang = false')
    (A/'sw.js').write_text(t,'utf8')

_p = dict(re.findall(r"'([a-z]{2}-\d\d)': '([a-z]{2})'", (AKAR/'assets/pindah.js').read_text('utf8')))
_g = (AKAR/'functions/_middleware.js').read_text('utf8'); assert json.dumps(list(K.JALUR)).replace('"',"'") in _g and all(f"{j}: '{v['nama']}'" in _g and re.search(rf"'?{v['rumah']}'?: '{j}'", _g) for j, v in K.JALUR.items()) and all(f"'{a}': '{b}'" in _g for a, b in _p.items()), 'daftar petak di functions/_middleware.js tidak cocok dengan kurikulum'
assert _p == {m['slug'][:5]: m['jalur'] for m in K.semua() if m['jalur'] != m['slug'][:2]}, ('PINDAHAN di assets/pindah.js tidak cocok dengan kurikulum', _p)

if __name__=='__main__': bangun({x for x in sys.argv[1:] if not x.startswith('--')} or None)
