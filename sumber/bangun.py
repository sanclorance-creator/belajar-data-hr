"""Membangun semua halaman HTML dari folder sumber/.

    pip install pandas openpyxl scipy matplotlib markdown pygments
    python sumber/bangun.py

Yang diedit: sumber/konten/*.md|*.html (materi), sumber/kuis/*.json (soal),
sumber/gambar.py (diagram), sumber/sampul.py (gambar modul), sumber/templat.html (kerangka).
Halaman *.html di akar repo adalah HASIL; jangan diedit langsung."""
import re, json, html, hashlib, sqlite3, pathlib, textwrap, sys, warnings
import markdown
from pygments import highlight
from pygments.lexers import SqlLexer, PythonLexer
from pygments.formatters import HtmlFormatter
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import sampul, gambar, jalan_py, buat_db

S = pathlib.Path(__file__).resolve().parent
A = S.parent
E = lambda t: html.escape(str(t), quote=True)

# URUTAN TIDAK BOLEH DIUBAH (dipakai Kunci Progres). Halaman baru: tambah di AKHIR.
HALAMAN = [
 ('00-mulai-di-sini','00','mulai','Panduan belajar',10),
 ('da-01-apa-itu-data-analyst','DA-01','da','Apa itu data analyst',35),
 ('da-02-excel-fondasi','DA-02','da','Fondasi Excel',60),
 ('da-03-excel-rumus-inti','DA-03','da','Rumus inti',75),
 ('da-04-excel-lookup-tanggal-teks','DA-04','da','Lookup, tanggal, teks',75),
 ('da-05-excel-data-cleaning','DA-05','da','Data cleaning',90),
 ('da-06-excel-pivottable','DA-06','da','PivotTable',75),
 ('da-07-excel-visualisasi-dashboard','DA-07','da','Visualisasi & dashboard',90),
 ('da-08-statistik-untuk-analis','DA-08','da','Statistik untuk analis',75),
 ('da-09-langkah-berikutnya','DA-09','da','Langkah berikutnya',40),
 ('hr-01-peta-dunia-hr','HR-01','hr','Peta dunia HR',40),
 ('hr-02-rekrutmen-dan-seleksi','HR-02','hr','Rekrutmen & seleksi',60),
 ('hr-03-onboarding-dan-pengembangan','HR-03','hr','Onboarding & pengembangan',50),
 ('hr-04-manajemen-kinerja','HR-04','hr','Manajemen kinerja',55),
 ('hr-05-kompensasi-dan-aturan-ketenagakerjaan','HR-05','hr','Kompensasi & aturan kerja',70),
 ('hr-06-engagement-dan-hubungan-karyawan','HR-06','hr','Engagement & hubungan karyawan',60),
 ('hr-07-people-analytics','HR-07','hr','People analytics: studi kasus',120),
 ('hr-08-karier-dan-portofolio','HR-08','hr','Karier & portofolio',45),
 ('kunci-jawaban','KJ','ref','Kunci jawaban',0),
 ('sq-01-mengambil-data','SQL-01','sq','Mengambil data',60),
 ('sq-02-meringkas-data','SQL-02','sq','Meringkas data',70),
 ('sq-03-menggabungkan-tabel','SQL-03','sq','Menggabungkan tabel',75),
 ('sq-04-query-bertingkat','SQL-04','sq','Query bertingkat & studi kasus',90),
 ('py-01-dasar-python','PY-01','py','Dasar Python',75),
 ('py-02-pandas','PY-02','py','Mengenal pandas',75),
 ('py-03-meringkas-dan-membersihkan','PY-03','py','Meringkas & membersihkan data',90),
 ('py-04-grafik-dan-statistik','PY-04','py','Grafik, statistik & laporan',90),
]
JALUR = [('mulai','Mulai',''),('da','Data Analyst','Excel dari sel pertama sampai dashboard, lalu statistik terapan.'),
 ('sq','SQL','Mengambil jawaban langsung dari database. Query-nya bisa dijalankan di halaman.'),
 ('py','Python','Mengolah tabel, grafik, dan laporan dengan kode yang bisa diulang.'),
 ('hr','HR','Rekrutmen, kinerja, kompensasi, engagement, sampai people analytics.'),('ref','Referensi','')]
NAMA = {k:n for k,n,_ in JALUR}
H = [dict(zip(('slug','kode','jalur','judul','menit'),x)) for x in HALAMAN]
URUT = [h for k,_,_ in JALUR for h in H if h['jalur']==k]
KUIS = [h for h in H if h['jalur'] in ('da','hr')] + [h for h in H if h['jalur'] in ('sq','py')]
MOD = [h for h in URUT if h['jalur'] in ('da','sq','py','hr')]
kunci_gbr = lambda h: h['kode'] if h['jalur'] in ('mulai','ref') else h['slug'][:5]
lama = lambda h: f"{h['menit']} menit"

# ---------- potongan kode ----------
FMT = HtmlFormatter(nowrap=True, classprefix='k-')
def warnai(kode, bhs): return highlight(kode, SqlLexer() if bhs=='sql' else PythonLexer(), FMT).rstrip('\n')
def blok(kode, bhs): return f'<pre><code class="language-{bhs}">{warnai(kode,bhs)}</code></pre>'

DB = None
def jalankan_sql(q):
    c = DB.execute(q); return [d[0] for d in c.description], c.fetchall()
def angka(v): return isinstance(v,(int,float)) and not isinstance(v,bool)
def tampil(v): return '<i class="kosong">NULL</i>' if v is None else E(int(v) if isinstance(v,float) and v==int(v) else v)
def tabel_hasil(kol, baris, maks=8):
    t = '<table><thead><tr>'+''.join(f'<th{" class=num" if baris and all(angka(b[i]) or b[i] is None for b in baris) and any(angka(b[i]) for b in baris) else ""}>{E(k)}</th>' for i,k in enumerate(kol))+'</tr></thead><tbody>'
    t += ''.join('<tr>'+''.join(f'<td{" class=num" if angka(v) else ""}>{tampil(v)}</td>' for v in b)+'</tr>' for b in baris[:maks])+'</tbody></table>'
    n = len(baris); return f'<div class="lab__tabel">{t}</div><p class="lab__jumlah">{n} baris'+(f', ditampilkan {maks} teratas' if n>maks else '')+'</p>'

def lab(q, soal=None):
    q = q.strip('\n')
    if soal is None:
        kol, baris = jalankan_sql(q)
        return f'<div class="lab" data-lab="sql"><div class="lab__kode"><pre><code>{warnai(q,"sql")}</code></pre></div><div class="lab__hasil">{tabel_hasil(kol,baris)}</div></div>'
    kol, baris = jalankan_sql(q)
    data = json.dumps({'kolom':kol,'baris':[list(b) for b in baris],'urut':'ORDER BY' in q.upper().split(')')[-1]},ensure_ascii=False).replace('<','\\u003c')
    return f'<div class="lab lab--soal" data-lab="sql" data-soal="{soal}"><div class="lab__kode"><pre><code></code></pre></div><div class="lab__hasil"></div><script type="application/json" class="lab__kunci">{data}</script><noscript><p>Kotak latihan ini butuh JavaScript.</p></noscript></div>'

KUNCI = {}   # jalur -> [(kode, judul, [(nomor, soal_html, jawaban_html)])]
MD = lambda t: markdown.markdown(t, extensions=['tables','sane_lists','attr_list','md_in_html'])
def dari_md(teks, h, G):
    """Markdown + blok khusus -> HTML. Blok disimpan dulu supaya tidak disentuh parser markdown."""
    simpan = []
    def taruh(x): simpan.append(x); return f'\n\nXBLOK{len(simpan)-1}X\n\n'
    py = jalan_py.Sesi(A) if h['jalur']=='py' else None
    soalnya = []
    def fsoal(m):
        no, bhs, badan, jwb = m[1], m[2], m[3].strip(), m[4].strip('\n')
        isi = MD(badan)
        if bhs=='sql':
            soalnya.append((no, isi, f'{blok(jwb,"sql")}<div class="lab__hasil lab__hasil--diam">{tabel_hasil(*jalankan_sql(jwb))}</div>'))
            return taruh(f'<div class="soal" id="soal-{no}"><p class="soal__no">{no}</p><div class="soal__isi">{isi}</div>{lab(jwb,no)}</div>')
        soalnya.append((no, isi, f'{blok(jwb,"python")}{py.html(jwb)}'))
        return taruh(f'<div class="soal" id="soal-{no}"><p class="soal__no">{no}</p><div class="soal__isi">{isi}</div></div>')
    def fkode(m):
        info, kode = m[1].split(), m[2].rstrip('\n')
        if not info: return taruh(f'<pre><code>{E(kode)}</code></pre>')
        if info[0]=='sql': return taruh(lab(kode) if 'run' in info else blok(kode,'sql'))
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
    out = re.sub(r'<p>XBLOK(\d+)X</p>', lambda m: simpan[int(m[1])], out)
    out = re.sub(r'<table>.*?</table>', lambda m: m[0] if False else f'<div class="table-wrap">{m[0]}</div>', out, flags=re.S) if '<table>' in out else out
    # tabel di dalam lab sudah punya pembungkus sendiri
    out = re.sub(r'<div class="lab__tabel"><div class="table-wrap">(.*?</table>)</div>', r'<div class="lab__tabel">\1', out, flags=re.S)
    if soalnya: KUNCI.setdefault(h['jalur'],[]).append((h['kode'],h['judul'],soalnya))
    return out

def idkan(t):
    t = html.unescape(re.sub('<[^>]+>','',t)); t = re.sub(r'^\d+\.\s*','',t).lower()
    return re.sub(r'[^a-z0-9]+','-',t).strip('-')

def siapkan(isi, G):
    isi = re.sub(r'(?:<p>)?\{\{gambar:(\w+)\}\}(?:</p>)?', lambda m: G[m[1]], isi)
    isi = re.sub(r'<code class="language-(sql|python)">(?!<span)(.*?)</code>', lambda m: f'<code class="language-{m[1]}">{warnai(html.unescape(m[2]),m[1])}</code>' if '<span' not in m[2] else m[0], isi, flags=re.S)
    def hd(m):
        lv, at, t = m[1], m[2], m[3]
        i = re.search(r'id="([^"]+)"',at); i = i[1] if i else idkan(t)
        return f'<h{lv} id="{i}">{t}<a class="heading-anchor" href="#{i}" aria-label="Tautan ke bagian {E(re.sub("<[^>]+>","",t))}">#</a></h{lv}>'
    isi = re.sub(r'<h([23])([^>]*)>(.*?)</h\1>', lambda m: m[0] if 'class=' in m[2] else hd(m), isi, flags=re.S)
    return isi

def daftar_isi(isi, ada_kuis):
    L = re.findall(r'<h2 id="([^"]+)">(.*?)<a class="heading-anchor"', isi, re.S)
    if not L: return ''
    li = ''.join(f'<li><a class="toc__link" href="#{i}">{re.sub("<[^>]+>","",re.sub(r"^[0-9]+[.] ","",t))}</a></li>' for i,t in L)
    if ada_kuis: li += '<li><a class="toc__link toc__link--quiz" href="#kuis">Kuis</a></li>'
    return f'<div class="toc-shell" id="toc-shell"><button type="button" class="toc-toggle" id="toc-toggle" aria-expanded="false" aria-controls="toc-body"><span class="toc-toggle__label">Di halaman ini</span><svg class="toc-toggle__chevron" width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M4 6L8 10L12 6" stroke="currentColor" stroke-width="1.5"/></svg></button><div class="toc-shell__body" id="toc-body"><nav class="toc" aria-labelledby="toc-title"><p class="toc__title" id="toc-title">Di halaman ini</p><ol class="toc__list">{li}</ol></nav></div></div>'

def hitungan(k):
    n = sum(1 for h in H if h['jalur']==k); return f'<span class="side-nav__count" data-count-for="{k}" data-total="{n}" style="--done:0">0/{n}</span>'
def navigasi(slug):
    s = '<nav class="side-nav" aria-label="Daftar materi">'
    for k,n,_ in JALUR:
        s += f'<p class="side-nav__group" data-track="{k}"><span class="side-nav__group-name">{n}</span>{hitungan(k) if k in ("da","sq","py","hr") else ""}</p><ul class="side-nav__list" data-jalur="{k}">'
        for h in H:
            if h['jalur']!=k: continue
            c = ' is-current" aria-current="page' if h['slug']==slug else ''
            s += f'<li><a class="side-nav__link{c}" href="{h["slug"]}.html" data-slug="{h["slug"]}"><span class="side-nav__code">{h["kode"]}</span><span class="side-nav__label">{E(h["judul"])}</span></a></li>'
        s += '</ul>'
    return s+'</nav>'

MENU = [('home','index.html','Beranda'),('lembar-kerja','lembar-kerja.html','Lembar kerja'),('ujian','ujian.html','Ujian akhir'),('progres','progres.html','Progres'),('kunci-jawaban','kunci-jawaban.html','Kunci jawaban')]
def menu(aktif, kelas): return ''.join(f'<a class="{kelas}__link{" is-active" if k==aktif else ""}" data-nav="{k}" href="{u}"{" aria-current=page" if k==aktif else ""}>{n}</a>' for k,u,n in MENU)

T = (S/'templat.html').read_text('utf8')
def rakit(slug, judul, ringkas, jalur, utama, menit='', skrip=''):
    halaman = {'index':'home'}.get(slug, slug)
    d = dict(judul=judul, ringkas=ringkas, halaman=halaman, jalur=jalur, menit=f' data-minutes="{menit}"' if menit else '', jenis='materi' if jalur else 'umum',
             navigasi=navigasi(slug), menu_sisi=menu(halaman,'app-nav'), menu_atas=menu(halaman,'menu'), utama=utama, skrip=skrip)
    out = re.sub(r'\{\{(\w+)\}\}', lambda m: d[m[1]] if m[1] in d else m[0], T)
    if not jalur or 'id="kuis"' not in utama: out = re.sub(r'\s*<a class="topbar__action" id="topbar-quiz-link".*?</a>','',out)
    (A/f'{slug}.html').write_text(out, 'utf8')

def kuis_html(h):
    q = json.loads((S/f'kuis/{h["slug"][:5]}.json').read_text('utf8'))
    assert len(q['questions'])==10, h['kode']
    for x in q['questions']: assert len(x['options'])==4 and len(set(x['options']))==4 and 0<=x['answer']<4 and x['explain'], x['id']
    return f'<section class="quiz" id="kuis" data-quiz-id="{q["id"]}" data-mode="practice" aria-labelledby="kuis-title"><h2 id="kuis-title" class="quiz__title">Kuis: cek pemahamanmu</h2><div class="quiz__mount"><p class="quiz__noscript">Kuis butuh JavaScript.</p></div><script type="application/json" class="quiz__data">{json.dumps(q,ensure_ascii=False).replace("<","\\u003c")}</script></section>'

def pager(h):
    i = URUT.index(h); s = '<nav class="pager" aria-label="Halaman sebelumnya dan berikutnya">'
    for j,k,t in ((i-1,'prev','Sebelumnya'),(i+1,'next','Berikutnya')):
        if 0<=j<len(URUT):
            x=URUT[j]; s+=f'<a class="pager__link pager__link--{k}" data-jalur="{x["jalur"]}" href="{x["slug"]}.html"><span class="pager__gbr">{sampul.svg(kunci_gbr(x))}</span><span><span class="pager__hint">{t}</span><span class="pager__title">{x["kode"]+" " if x["jalur"] not in ("mulai","ref") else ""}{E(x["judul"])}</span></span></a>'
    return s+'</nav>'

def halaman_materi(h, G):
    f = S/f'konten/{h["slug"]}.md'; md = f.exists()
    if not md: f = f.with_suffix('.html')
    t = f.read_text('utf8'); m = re.match(r'<!--\n(.*?)\n-->\n', t, re.S)
    meta = dict(x.split(': ',1) for x in m[1].split('\n')); isi = t[m.end():]
    if md: isi = dari_md(isi, h, G)
    if h['slug']=='kunci-jawaban': isi += kunci_baru()
    j = re.search(r'<h1>(.*?)</h1>\s*', isi, re.S); judul = j[1] if j else E(h['judul'])
    if j: isi = isi.replace(j[0],'',1)
    judul = re.sub(r'^\w+-\d+ · ','',judul)
    lead = re.search(r'<p><strong>Tujuan modul:</strong>\s*(.*?)</p>\s*', isi, re.S)
    if lead: isi = isi.replace(lead[0],'',1); lead = lead[1]; lead = lead[0].upper()+lead[1:]
    else: lead = E(meta['ringkas']) if md else ''
    isi = siapkan(isi, G); ada = h in KUIS
    info = [lama(h)+' belajar'] if h['menit'] else []
    if ada: info.append('10 soal kuis')
    kode = f'<p class="bab__kode">{h["kode"]} <span>dari jalur {NAMA[h["jalur"]]}</span></p>' if ada else ''
    utama = f'''<header class="bab"><div class="bab__dalam"><div class="bab__teks">{kode}<h1>{judul}</h1>{f'<p class="bab__lead">{lead}</p>' if lead else ''}{'<ul class="bab__info">'+''.join(f'<li>{x}</li>' for x in info)+'</ul>' if info else ''}</div><div class="bab__gbr">{sampul.svg(kunci_gbr(h))}</div></div></header>
<div class="lesson-main"><div class="lesson-grid"><aside class="lesson-rail" aria-label="Daftar isi">{daftar_isi(isi,ada)}</aside><div class="lesson-article-col"><article class="prose">{isi}</article>
<div class="lesson-done"><button type="button" id="mark-done" class="btn btn--ghost btn--lg" aria-pressed="false">Tandai selesai</button><p class="lesson-done__hint">Tersimpan otomatis di perangkat ini.</p></div>
{kuis_html(h) if ada else ''}{pager(h)}</div></div></div>'''
    skrip = ('<script type="module" src="assets/quiz.js"></script>' if ada else '')+('<script type="module" src="assets/lab.js"></script>' if 'data-lab=' in isi else '')
    nm = f'{h["kode"]} {judul}' if ada else judul
    rakit(h['slug'], f'{nm} | Belajar Data &amp; HR', E(html.unescape(re.sub('<[^>]+>','',meta['ringkas']))), h['jalur'], utama, h['menit'] or '', skrip)

def kunci_baru():
    s=''
    for k in ('sq','py'):
        for kode,judul,L in KUNCI.get(k,[]):
            s += f'<h2>{kode} · {E(judul)}</h2>' + ''.join(f'<div class="jwb"><p><strong>{no}</strong></p>{q}<details><summary>Lihat jawaban</summary>{a}</details></div>' for no,q,a in L)
    return s

def beranda():
    s=''
    for k,n,desk in JALUR:
        if k in ('mulai','ref'): continue
        M=[h for h in H if h['jalur']==k]
        kartu=''.join(f'<li class="module-card" data-slug="{h["slug"]}"><a class="module-card__link" href="{h["slug"]}.html"><span class="module-card__gbr">{sampul.svg(kunci_gbr(h))}</span><span class="module-card__title">{E(h["judul"])}</span><span class="module-card__meta">{h["kode"]}, {lama(h)}</span><span class="module-card__status" data-status-for="{h["slug"]}"></span></a></li>' for h in M)
        s+=f'<section class="buku" data-jalur="{k}" aria-labelledby="buku-{k}"><div class="buku__sampul"><h2 id="buku-{k}">{n}</h2><p>{desk}</p><p class="buku__maju"><span data-count-for="{k}" data-total="{len(M)}" style="--done:0">0/{len(M)}</span> modul selesai</p></div><ol class="buku__isi">{kartu}</ol></section>'
    return s

def bangun():
    global DB
    buat_db.buat(); DB = sqlite3.connect(A/'latihan/kantor.db')
    G = gambar.semua()
    for h in [x for x in H if x['slug']!='kunci-jawaban']+[x for x in H if x['slug']=='kunci-jawaban']: halaman_materi(h, G)
    bank=[]
    for h in KUIS:
        i=h['slug'][:5]; bank+=[dict(q,quiz=i) for q in json.loads((S/f'kuis/{i}.json').read_text('utf8'))['questions']]
    ju={'index':('Belajar Data &amp; HR','Belajar Excel, SQL, Python, statistik, dan HR dengan data karyawan yang sama. Ada kuis, ujian, dan lab SQL di halaman.'),'lembar-kerja':('Lembar kerja | Belajar Data &amp; HR','File latihan per modul.'),'ujian':('Ujian akhir | Belajar Data &amp; HR','30 soal acak dari semua modul.'),'progres':('Progres | Belajar Data &amp; HR','Ringkasan progres dan Kunci Progres.')}
    for s,(j,r) in ju.items():
        u=(S/f'halaman/{s}.html').read_text('utf8')
        u=u.replace('{{buku}}',beranda()).replace('{{gbr_mulai}}',sampul.svg('00')).replace('{{jml_halaman}}',str(len(H))).replace('{{jml_soal}}',str(len(bank)))
        u=u.replace('{{bank_ujian}}',json.dumps({'id':'ujian','title':'Ujian akhir','questions':bank},ensure_ascii=False).replace('<','\\u003c'))
        rakit(s,j,r,'',u,skrip='<script type="module" src="assets/quiz.js"></script>' if s=='ujian' else '')
    notebook(); katalog(); sw(); print('selesai:',len(H),'halaman materi,',len(bank),'soal')

def notebook():
    """Semua kode jalur Python jadi satu notebook Colab. Soal jadi sel kosong untuk diisi."""
    sel=[]
    def tambah(jenis,isi):
        c={'cell_type':jenis,'id':f'sel-{len(sel):03d}','metadata':{},'source':isi.strip('\n').splitlines(True)}
        if jenis=='code': c.update(execution_count=None,outputs=[])
        sel.append(c)
    situs='https://sanclorance-creator.github.io/belajar-data-hr/'
    tambah('markdown','# Python untuk people analytics\nNotebook pendamping jalur Python di ['+situs+']('+situs+'). Jalankan sel dari atas ke bawah dengan `Shift + Enter`. Penjelasan tiap kode ada di halaman materinya.')
    tambah('code','# Jalankan sel ini dulu: mengunduh file latihan kalau belum ada.\nimport os, urllib.request\n\nNAMA = "latihan-people-analytics.xlsx"\nif not os.path.exists(NAMA):\n    urllib.request.urlretrieve("https://raw.githubusercontent.com/sanclorance-creator/belajar-data-hr/main/latihan/" + NAMA, NAMA)\nprint("siap:", os.path.getsize(NAMA), "byte")')
    pola=re.compile(r'^(## .*?|### .*?)$|^:::soal (\S+) python\n(.*?)\n---\n.*?^:::$|^```python run( galat)?\n(.*?)^```$',re.S|re.M)
    for h in H:
        if h['jalur']!='py': continue
        t=(S/f'konten/{h["slug"]}.md').read_text('utf8'); tambah('markdown',f'# {h["kode"]} {h["judul"]}\n[Buka materinya]({situs}{h["slug"]}.html)'); tunda=''
        for m in pola.finditer(t):
            if m[1]: tunda=m[1]; continue
            if tunda: tambah('markdown',tunda); tunda=''
            if m[2]: tambah('markdown',f'**{m[2]}** '+m[3].strip()); tambah('code','# tulis jawabanmu di sini')
            else: tambah('code','# Hapus tanda pagar di bawah untuk melihat pesan errornya.\n# '+m[5] if m[4] else m[5])
    nb={'cells':sel,'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}},'nbformat':4,'nbformat_minor':5}
    (A/'latihan/python-people-analytics.ipynb').write_text(json.dumps(nb,ensure_ascii=False,indent=1),'utf8')

def katalog():
    p=',\n'.join('  '+json.dumps({'slug':h['slug'],'code':h['kode'],'track':h['jalur'],'title':h['judul'],'minutes':h['menit']},ensure_ascii=False) for h in H)
    q=',\n'.join('  '+json.dumps({'id':h['slug'][:5],'slug':h['slug'],'code':h['kode'],'title':h['judul']},ensure_ascii=False) for h in KUIS)
    (A/'assets/catalog.js').write_text(f'''// Dibuat otomatis oleh sumber/bangun.py. Jangan diedit langsung.
// Urutan PAGES dan QUIZZES dipakai Kunci Progres: isi baru hanya boleh ditambah di akhir.
export const PAGES = [\n{p}\n];
export const QUIZZES = [\n{q}\n];
// Jumlah halaman & kuis pada Kunci Progres versi 1 (24 karakter), supaya kode lama tetap terbaca.
export const V1 = {{ pages: 19, quizzes: 17 }};
export const TRACKS = {json.dumps({k:n for k,n,_ in JALUR},ensure_ascii=False)};
export const DISPLAY_ORDER = {json.dumps([h['slug'] for h in URUT])};
export const QUESTIONS_PER_QUIZ = 10;
export const EXAM_QUESTION_COUNT = 30;
export const STORAGE_KEY = 'bdh:progress:v1';
''','utf8')

def sw():
    f=sorted(str(x.relative_to(A)) for g in ('*.html','assets/**/*','latihan/*') for x in A.glob(g) if x.is_file() and not x.name.endswith('.txt'))
    logika=re.sub(r"const nameCache = '.*?'",'',(A/'sw.js').read_text(encoding='utf-8'),count=1).encode()
    x=hashlib.sha256(b''.join((A/i).read_bytes() for i in f)+logika).hexdigest()[:10]
    t=(A/'sw.js').read_text('utf8')
    t=re.sub(r"const nameCache = '.*?'",f"const nameCache = 'bdh-{x}'",t,count=1); t=re.sub(r'const paths = \[.*?\]\n','const paths = '+json.dumps(['./']+f,separators=(',',':'))+'\n',t,count=1,flags=re.S)
    (A/'sw.js').write_text(t,'utf8')

if __name__=='__main__': bangun()
