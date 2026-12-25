# Dijalankan di dalam nama-nama ujian_praktik.Data.ns(). Fungsi bantu untuk menghitung kunci.
def hc(k, t):  # headcount tepat sebelum tanggal t
    t = pd.Timestamp(t); return int(((k.Tanggal_Masuk < t) & (k.Tanggal_Keluar.isna() | (k.Tanggal_Keluar >= t))).sum())
def turnover(k):
    keluar = (k.Tanggal_Keluar >= T('2026-01-01')).sum(); return 100*keluar/((hc(k,'2026-01-01') + (k.Status=='Aktif').sum())/2)
_KOTA = {'dki jakarta':'jakarta','jkt':'jakarta','makasar':'makassar','sby':'surabaya','bdg':'bandung'}
def cohen(a, b):
    a, b = np.asarray(a.dropna(), float), np.asarray(b.dropna(), float); n, m = len(a), len(b)
    return (a.mean()-b.mean())/math.sqrt(((n-1)*a.var(ddof=1)+(m-1)*b.var(ddof=1))/(n+m-2))
def bersihX():
    x = X.copy(); x['Gaji'] = x.Gaji.map(lambda v: float(re_.sub(r'\D','',str(v).split(',')[0])) if isinstance(v,str) else v); return x
import re as re_
JP = J.merge(PR, on='Produk_ID').merge(TK, on='Toko_ID'); JP['Laba'] = JP.Bersih - JP.Jumlah*JP.Harga_Modal
def jp(a, b): return JP[(JP.Tanggal >= a) & (JP.Tanggal <= b)]
def ujiz(x1, n1, x2, n2):
    from scipy.stats import norm
    p = (x1+x2)/(n1+n2); z = (x1/n1-x2/n2)/math.sqrt(p*(1-p)*(1/n1+1/n2)); return 2*norm.sf(abs(z))
def solver(modal, vol):
    from scipy.optimize import milp, LinearConstraint, Bounds
    b = pd.read_excel(A/'latihan/latihan-penjualan.xlsx', sheet_name='Belanja_Stok').iloc[:5]; c = b['Laba per dus'].to_numpy(float)
    r = milp(-c, constraints=LinearConstraint(np.array([b['Modal per dus'], b['Volume (m3)']], float), -np.inf, [modal, vol]), bounds=Bounds(b['Minimal'].to_numpy(float), b['Maksimal'].to_numpy(float)), integrality=np.ones(5)); return -r.fun
def mape(k):  # k = berapa bulan ke belakang yang diulang, diuji Mei - Oktober 2026
    y = B.Penjualan.to_numpy(float); i = np.arange(28, 34); return 100*np.mean(np.abs(y[i-k]-y[i])/y[i])
import zipfile as zf_
def pelamar(): 
    z = zf_.ZipFile(A/'latihan/pelamar-per-bulan.zip'); return pd.concat([pd.read_csv(z.open(n), sep=None, engine='python').assign(file=n) for n in z.namelist() if n.endswith('.csv')])
_m = {}
def mentah(n):
    if n not in _m: _m[n] = pd.read_csv(zf_.ZipFile(A/'latihan/toko-online-mentah.zip').open(n), sep=';', encoding='utf-8-sig')
    return _m[n].copy()
DAFTAR = [3, 0, 7, 2, 11, 0, 5, 9, 1, 4, 0, 6, 8, 2, 13, 3, 0, 5]
CATATAN = ["KRY-0012;Sales;5.400.000", "KRY-0044;IT;11.250.000", "KRY-0051;sales ;6.100.000", "KRY-0063;HR;-", "KRY-0070;IT;9.800.000", "KRY-0081; Sales;7.300.000", "KRY-0090;HR;8.150.000"]
def _catat():
    h = {}
    for c in CATATAN:
        _, d, g = c.split(';'); d = d.strip().upper()
        try: h.setdefault(d, []).append(int(g.replace('.','')))
        except ValueError: pass
    return h
CT = _catat()
ITEM = toko("select p.*, i.produk_id, i.jumlah, i.harga_satuan, i.diskon_persen, r.nama as produk, r.kategori, r.merek, r.harga_modal, l.kota, l.kode_promo, l.sumber_daftar, l.tahun_lahir, k.wilayah from pesanan p join item_pesanan i using(pesanan_id) join produk r using(produk_id) join pelanggan l using(pelanggan_id) join kota k using(kota)")
ITEM['waktu'] = pd.to_datetime(ITEM.waktu); ITEM['nilai'] = ITEM.jumlah*ITEM.harga_satuan*(1-ITEM.diskon_persen/100)
OK_ = ITEM[ITEM.status=='Selesai']
SESI = toko('select * from sesi'); IKL = toko('select * from iklan_harian')
def _pelanggan_model():
    p = toko('select * from pesanan'); p['waktu'] = pd.to_datetime(p.waktu); p['tgl'] = p.waktu.dt.normalize(); p = p.sort_values(['pelanggan_id','waktu','pesanan_id'])
    p['ke'] = p.groupby('pelanggan_id').cumcount()+1; a = p[p.ke==1].merge(p[p.ke==2][['pelanggan_id','tgl']].rename(columns={'tgl':'kedua'}), on='pelanggan_id', how='left')
    a = a[(a.tgl>='2026-01-01')&(a.tgl<='2026-08-31')]; a['kembali'] = ((a.kedua-a.tgl).dt.days<=90).astype(int)
    n = ITEM.groupby('pesanan_id').agg(nilai=('nilai','sum'), macam=('produk_id','count')).reset_index()
    l = toko('select pelanggan_id, sumber_daftar, kode_promo, wilayah from pelanggan join kota using(kota)'); l['promo'] = l.kode_promo.notna().astype(int)
    return a.merge(n, on='pesanan_id', validate='one_to_one').merge(l, on='pelanggan_id', validate='many_to_one').sort_values('pelanggan_id').reset_index(drop=True)
PM = _pelanggan_model()
def _ml():
    from sklearn.model_selection import train_test_split; from sklearn.pipeline import make_pipeline; from sklearn.compose import make_column_transformer
    from sklearn.preprocessing import OneHotEncoder, StandardScaler; from sklearn.linear_model import LogisticRegression; from sklearn.metrics import roc_auc_score, recall_score, precision_score
    an, ka = ['nilai','macam','promo'], ['sumber_daftar','wilayah','kanal','metode_bayar']; X_, y_ = PM[an+ka], PM.kembali
    a, b, c, d_ = train_test_split(X_, y_, test_size=.3, stratify=y_, random_state=7)
    m = make_pipeline(make_column_transformer((StandardScaler(), an), (OneHotEncoder(handle_unknown='ignore'), ka)), LogisticRegression(class_weight='balanced', max_iter=1000)).fit(a, c)
    s = m.predict_proba(b)[:,1]; t = m.predict(b); u = np.argsort(-s, kind='stable')[:int(len(s)*.2)]
    return dict(uji=len(b), dasar=d_.mean(), auc=roc_auc_score(d_, s), recall=recall_score(d_, t), presisi=precision_score(d_, t), atas=d_.to_numpy()[u].mean(), latih=len(a))
ML = _ml()
def _regresi():
    import statsmodels.formula.api as smf
    return smf.ols('Gaji_Pokok ~ C(Level) + C(Gender) + C(Departemen) + masa', data=AK.assign(masa=(HARI_INI-AK.Tanggal_Masuk).dt.days/365.25)).fit()
RG = _regresi()
def _ancova():
    import statsmodels.formula.api as smf
    return smf.ols('posttest ~ pretest + C(kelompok, Treatment("kontrol"))', data=EX).fit()
AN = _ancova()
import json as js_
API = pd.concat([pd.DataFrame(js_.loads((A/f'latihan/api/karyawan-{i}.json').read_text('utf8'))['data']) for i in range(1,5)])
PL = js_.loads((A/'latihan/api/pelamar.json').read_text('utf8'))['pelamar']
def peramalan():
    h = OK_[OK_.waktu>='2025-01-01'].set_index('waktu').nilai.resample('MS').sum(); return h
def pesangon(tahun):
    return min(int(tahun)+1, 9)
def upmk(tahun):
    return next((b for a, b in ((24,10),(21,8),(18,7),(15,6),(12,5),(9,4),(6,3),(3,2)) if tahun >= a), 0)
def lembur_libur(j): return 2*min(j,8)+3*max(min(j,9)-8,0)+4*max(j-9,0)
_TA = pd.read_excel(A/'latihan/latihan-hr-lanjutan.xlsx', sheet_name='TER', header=None).iloc[1:]
def ter(kat, bruto):
    k = {'A':0,'B':3,'C':6}[kat]; t = _TA[[k,k+1]].dropna().astype(float); return float(t[t[k] <= bruto][k+1].iloc[-1])
def bersihin(gaji, tunj, lain, kat):
    d = gaji+tunj; kotor = d+lain; kena = min(d,12e6)*.04+d*(.0024+.003); br = kotor+kena; p = round(br*ter(kat,br)); pot = round(min(d,12e6)*.01)+round(d*.02)+round(min(d,11086300)*.01)
    return dict(bruto=br, tarif=ter(kat,br), pph=p, bersih=kotor-p-pot, potongan=pot)
_TH = ['Screening CV','Psikotes','Interview HR','Interview User','Offering']
R['ke'] = R.Tahap_Terakhir.map({x:i+1 for i,x in enumerate(_TH)})
SV = S.copy(); SV['Eng'] = SV[['Q1','Q2','Q3']].mean(axis=1)
# ---------- proyek tanpa panduan ----------
def rentang(d, a, b): return d[(d.waktu >= a) & (d.waktu < T(b)+pd.Timedelta(days=1))]
def jual(a, b, d=None): return rentang(OK_ if d is None else d, a, b).nilai.sum()
def porsi(a, b, kat): x = rentang(OK_, a, b); return 100*x[x.kategori==kat].nilai.sum()/x.nilai.sum()
HABIS = sorted(set(rentang(OK_,'2026-07-01','2026-07-31').produk) - set(rentang(OK_,'2026-09-01','2026-09-30').produk))
OH = OK_[OK_.produk.isin(HABIS)]; OL = OK_[~OK_.produk.isin(HABIS)]
IK = IKL.assign(t=pd.to_datetime(IKL.tanggal)); IK26 = IK[IK.t >= '2026-01-01']; IKS = IK26.groupby('kampanye')[['biaya','klik','pesanan','pendapatan']].sum(); ROAS = IKS.pendapatan/IKS.biaya
MG26 = 1 - (rentang(OK_,'2026-01-01','2026-11-30').eval('jumlah*harga_modal').sum())/jual('2026-01-01','2026-11-30')
KDM = IK26[(IK26.kampanye=='Katalog dinamis') & (IK26.t >= '2026-05-04') & (IK26.t <= '2026-05-17')]; KDN = IK26[(IK26.kampanye=='Katalog dinamis') & ~((IK26.t >= '2026-05-04') & (IK26.t <= '2026-05-17'))]
UJ = SESI[SESI.varian.notna()]
def konv(v, alat=None): x = UJ[(UJ.varian==v) & ((UJ.perangkat==alat) if alat else True)]; return 100*x.bayar.mean()
def ujip(alat=None):
    x = UJ if not alat else UJ[UJ.perangkat==alat]; a, b = x[x.varian=='A'].bayar, x[x.varian=='B'].bayar; return ujiz(a.sum(), len(a), b.sum(), len(b))
PS = toko('select p.*, l.kode_promo, l.sumber_daftar, l.kota, k.wilayah from pesanan p join pelanggan l using(pelanggan_id) join kota k using(kota)'); PS['waktu'] = pd.to_datetime(PS.waktu)
PS = PS.sort_values(['pelanggan_id','waktu','pesanan_id']); PS['ke'] = PS.groupby('pelanggan_id').cumcount()+1
PS = PS.merge(ITEM.assign(laba=ITEM.nilai-ITEM.jumlah*ITEM.harga_modal).groupby('pesanan_id')[['nilai','laba']].sum().reset_index(), on='pesanan_id', validate='one_to_one')
def _kohort():
    a = PS[PS.ke==1].set_index('pelanggan_id').waktu.dt.normalize(); q = PS.assign(awal=PS.pelanggan_id.map(a)); q['h'] = (q.waktu.dt.normalize()-q.awal).dt.days
    q = q[(q.awal >= '2026-01-01') & (q.awal <= '2026-08-31') & (q.h <= 90)]; g = q.groupby('pelanggan_id'); d = pd.DataFrame(dict(promo=g.kode_promo.first().notna(), sumber=g.sumber_daftar.first(), kembali=g.size() > 1)); d['laba'] = q[q.status=='Selesai'].groupby('pelanggan_id').laba.sum(); return d.fillna({'laba':0})
KH = _kohort()
def _rfm():
    s = PS[PS.status=='Selesai'].groupby('pelanggan_id'); return pd.DataFrame(dict(R=(HARI_INI-s.waktu.max().dt.normalize()).dt.days, F=s.size(), M=s.nilai.sum()))
RFM = _rfm(); MENJAUH = RFM[(RFM.F >= 3) & (RFM.R > 120)]
def retur(produk, a, b): x = rentang(ITEM, a, b); x = x[(x.produk==produk) & x.status.isin(['Selesai','Dikembalikan'])]; return 100*(x.status=='Dikembalikan').mean()
def batal(luar, a, b): x = rentang(PS, a, b); x = x[(x.wilayah!='Jawa')==luar]; return 100*(x.status=='Dibatalkan').mean()
def ongkir(luar, a, b): x = rentang(PS, a, b); return x[(x.wilayah!='Jawa')==luar].ongkir.mean()
def bln(m, d=None): t = T(m+'-01'); return jual(str(t.date()), str((t+pd.offsets.MonthEnd(0)).date()), d)
BLN26 = [f'2026-{i:02d}' for i in range(1,12)]
def mape_toko(k): i = pd.period_range('2026-06','2026-11',freq='M'); return 100*np.mean([abs(bln(str(p-k))-bln(str(p)))/bln(str(p)) for p in i])
def retur_tanpa(produk, a, b): x = rentang(PS, a, b); ada = set(ITEM[ITEM.produk==produk].pesanan_id); x = x[~x.pesanan_id.isin(ada) & x.status.isin(['Selesai','Dikembalikan'])]; return 100*(x.status=='Dikembalikan').mean()
def jml_retur(produk, a, b): x = rentang(ITEM, a, b); return int(((x.produk==produk) & (x.status=='Dikembalikan')).sum())
def _ongkir_dampak():
    s = rentang(PS,'2026-09-01','2026-11-30'); s = s[s.wilayah!='Jawa']; jadi = s[s.status=='Selesai']; naik = ongkir(True,'2026-09-01','2026-11-30')-ongkir(True,'2026-06-01','2026-08-31')
    did = (batal(True,'2026-09-01','2026-11-30')-batal(True,'2026-06-01','2026-08-31'))-(batal(False,'2026-09-01','2026-11-30')-batal(False,'2026-06-01','2026-08-31')); n = len(s)*did/100
    d = dict(tambah=len(jadi)*naik, batal=n, hilang=n*s.laba.mean()); d['kata'] = 'masih menguntungkan' if d['tambah'] > d['hilang'] else 'merugikan'; return d
OT = _ongkir_dampak()
def n_nol(): i = mentah('item.csv').merge(mentah('produk.csv')[['produk_id','harga_jual']], on='produk_id'); return int((i.harga_satuan > 5*i.harga_jual).sum())
def _audit():
    p = mentah('pesanan.csv'); i = mentah('item.csv').merge(mentah('produk.csv')[['produk_id','harga_jual']], on='produk_id'); p['s'] = p.status.str.strip().str.lower(); i['harga'] = np.where(i.harga_satuan > 5*i.harga_jual, i.harga_satuan/10, i.harga_satuan)
    for k in ('harga_satuan','harga'): i['n_'+k] = i.jumlah*i[k]*(1-i.diskon_persen/100)
    a = p[p.s=='selesai']; b = a.drop_duplicates(); return dict(mentah=a.merge(i, on='pesanan_id').n_harga_satuan.sum(), kembar=b.merge(i, on='pesanan_id').n_harga_satuan.sum(), harga=b.merge(i, on='pesanan_id').n_harga.sum())
AUD = _audit()
# ---------- Power BI ----------
WIL = OK_.wilayah
def _tab(kolom, a='2026-01-01', b='2026-11-30', d=None):
    x = rentang(OK_ if d is None else d, a, b); g = x.groupby(kolom); r = pd.DataFrame({'Penjualan (juta)': g.nilai.sum()/1e6, 'Laba (juta)': (x.nilai-x.jumlah*x.harga_modal).groupby(x[kolom]).sum()/1e6}); r['Margin %'] = 100*r['Laba (juta)']/r['Penjualan (juta)']; r['Pesanan'] = g.pesanan_id.nunique(); return r.sort_values('Penjualan (juta)', ascending=False)
def laba(a, b, d=None): x = rentang(OK_ if d is None else d, a, b); return (x.nilai-x.jumlah*x.harga_modal).sum()
def npes(a, b): return rentang(OK_, a, b).pesanan_id.nunique()
B2 = ['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agt','Sep','Okt','Nov','Des']

# ---------- petak Marketing, Sales, Keuangan, Statistik, EDA ----------
def jawab_(v, k): s = f'{abs(v):,.{k}f}'.replace(',', '_').replace('.', ',').replace('_', '.'); return ('-' if v < 0 and float(f'{v:.{k}f}') != 0 else '')+s   # angka gaya Indonesia, untuk tabel yang desimalnya beda tiap baris
def ikl(a='2025-01', b='2026-11', **s):  # baris iklan bulanan dalam rentang bulan, disaring kolomnya
    x = IKB[(IKB.Bulan >= a) & (IKB.Bulan <= b)]
    for k, v in s.items(): x = x[x[k] == v]
    return x
def iks(x, *k):  # angka iklan yang sudah dijumlahkan, plus rasionya
    g = x.groupby(list(k))[['Biaya','Tayang','Klik','Pesanan','Pendapatan']].sum() if k else x[['Biaya','Tayang','Klik','Pesanan','Pendapatan']].sum().to_frame().T
    return g.assign(CTR=100*g.Klik/g.Tayang, CPC=g.Biaya/g.Klik, KONV=100*g.Pesanan/g.Klik, CPA=g.Biaya/g.Pesanan, ROAS=g.Pendapatan/g.Biaya)
def rp(akun, a, b=None, d=None): d = LR if d is None else d; return float(d.loc[akun, a:(b or a)].sum())  # jumlah satu akun, bulan a sampai b
def nr(akun, b, d=None): return float((NRC if d is None else d).loc[akun, b])
MARG = 100*(1 - OK_.eval('jumlah*harga_modal').sum()/OK_.nilai.sum())
def marg(a, b): x = rentang(OK_, a, b); return 100*(1 - (x.jumlah*x.harga_modal).sum()/x.nilai.sum())
_beli = PS[PS.status == 'Selesai'].sort_values(['pelanggan_id','waktu','pesanan_id']).copy(); _beli['ke_ok'] = _beli.groupby('pelanggan_id').cumcount() + 1
PERTAMA = _beli[_beli.ke_ok == 1].set_index('pelanggan_id'); _beli['awal'] = _beli.pelanggan_id.map(PERTAMA.waktu); BELI = _beli
def clv(kohort_a, kohort_b, hari, sumber=None):  # laba kotor rata-rata per pembeli dalam 'hari' hari sejak pembelian pertama
    p = PERTAMA[(PERTAMA.waktu >= kohort_a) & (PERTAMA.waktu < T(kohort_b)+pd.Timedelta(days=1))]
    if sumber: p = p[p.sumber_daftar == sumber]
    x = BELI[BELI.pelanggan_id.isin(p.index) & ((BELI.waktu - BELI.awal).dt.days < hari)]; return x.laba.sum()/len(p)
def ulang(a, b, hari, sumber=None):  # % pembeli yang membeli lagi dalam 'hari' hari
    p = PERTAMA[(PERTAMA.waktu >= a) & (PERTAMA.waktu < T(b)+pd.Timedelta(days=1))]
    if sumber: p = p[p.sumber_daftar == sumber]
    x = BELI[BELI.pelanggan_id.isin(p.index) & (BELI.ke_ok == 2) & ((BELI.waktu - BELI.awal).dt.days < hari)]; return 100*x.pelanggan_id.nunique()/len(p)
def baru(a, b, sumber=None):
    p = PERTAMA[(PERTAMA.waktu >= a) & (PERTAMA.waktu < T(b)+pd.Timedelta(days=1))]; return len(p if sumber is None else p[p.sumber_daftar == sumber])
def _seg(r, f): return np.select([(f >= 5) & (r <= 60), f >= 5, (f >= 2) & (r <= 180), (f == 1) & (r <= 60)], ['Setia','Hampir hilang','Berkembang','Baru'], 'Sudah pergi')
SEG = RFM.assign(seg=_seg(RFM.R, RFM.F))
def segp(): return pd.Series(_seg((HARI_INI-pd.to_datetime(PGB.Beli_Terakhir)).dt.days, PGB.Pesanan), index=PGB.index)
def _seguji():
    a = BELI[BELI.waktu < '2026-09-01'].groupby('pelanggan_id'); d = pd.DataFrame(dict(R=(T('2026-09-01')-a.waktu.max().dt.normalize()).dt.days, F=a.size())); d['lagi'] = d.index.isin(BELI[BELI.waktu >= '2026-09-01'].pelanggan_id)
    return (100*d.groupby(_seg(d.R, d.F)).lagi.mean()).sort_values(ascending=False)
SEGUJI = _seguji()
def _akhir(m): return str(pd.Period(m).end_time.date())
def U90(m): return ulang(m+'-01', _akhir(m), 90)
_BI = ['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agt','Sep','Okt','Nov','Des']
BLN90 = [str(p) for p in pd.period_range('2025-09','2026-08',freq='M')]; NM90 = [_BI[int(m[5:])-1]+' '+m[:4] for m in BLN90]
def _kohbul():
    k = BELI.awal.dt.to_period('M'); m = (BELI.waktu.dt.year-BELI.awal.dt.year)*12+BELI.waktu.dt.month-BELI.awal.dt.month; g = BELI.assign(k=k, m=m).groupby(['k','m']).pelanggan_id.nunique().unstack(); o = pd.DataFrame({'Pembeli baru':g[0]}); 
    for i in (1,2,3): o[f'Bulan ke-{i}'] = 100*g[i]/g[0]
    o.index = [_BI[p.month-1]+f' {p.year}' for p in o.index]; return o
KOHORT = _kohbul()
def _promo90():
    p = PERTAMA.assign(promo=PERTAMA.kode_promo.notna()); dua = set(BELI[(BELI.ke_ok == 2) & ((BELI.waktu-BELI.awal).dt.days < 90)].pelanggan_id); p['u'] = p.index.isin(dua); o = {}
    for nm, a, b in (('Sep 2025 sampai Feb 2026','2025-09-01','2026-03-01'), ('Mar sampai Agt 2026','2026-03-01','2026-09-01')):
        x = p[(p.waktu >= a) & (p.waktu < b)]; o[nm] = [100*x[~x.promo].u.mean(), 100*x[x.promo].u.mean(), 100*x.promo.mean(), 100*x.u.mean()]
    return pd.DataFrame(o, index=['Kembali, tanpa promo (%)','Kembali, dengan promo (%)','Porsi pembeli berpromo (%)','Kembali, semua pembeli (%)'])
PROMO90 = _promo90()
def _atrib():
    a = ikl('2026-10','2026-11').groupby('Kanal').Pesanan.sum(); b = SESI[SESI.bayar == 1].sumber.value_counts(); c = rentang(PS,'2026-10-01','2026-11-30').groupby('sumber_daftar').size()
    return pd.DataFrame({'Laporan platform':100*a/a.sum(),'Klik terakhir':100*b/b.sum(),'Asal pelanggan':100*c/c.sum()}).reindex(['Google','Meta','TikTok','Influencer','Email','Langsung'])
ATRIB = _atrib()
def _tambah():
    o = {}
    for k in ('Pencarian merek','Siaran langsung','Video diskon','Katalog dinamis','Pencarian produk','Video pendek'):
        a, b = (ikl(f'{y}-07', f'{y}-11', Kampanye=k) for y in (2025, 2026)); d = (b.Biaya.sum()-a.Biaya.sum())/1e6; e = (b.Pendapatan.sum()-a.Pendapatan.sum())/1e6; o[k] = [d, e, b.Pendapatan.sum()/b.Biaya.sum(), e/d]
    return pd.DataFrame(o, index=['Tambahan biaya (juta)','Tambahan penjualan (juta)','ROAS rata-rata 2026','ROAS tambahannya']).T
TAMBAH = _tambah()
def _pecah():
    o = {}
    for nm, m in (('Juli 2026','2026-07'), ('Oktober 2026','2026-10')):
        x = OK_[OK_.waktu.dt.strftime('%Y-%m') == m]; n = x.pesanan_id.nunique(); o[nm] = [x.nilai.sum()/1e6, n, x.nilai.sum()/n, x.jumlah.sum()/n, x.nilai.sum()/x.jumlah.sum()]
    d = pd.DataFrame(o, index=['Penjualan bersih (juta)','Pesanan','Nilai per pesanan (Rp)','Barang per pesanan','Harga per barang (Rp)']); u = 100*(d.iloc[:,1]/d.iloc[:,0]-1); f = lambda v, k: jawab_(v, k); return pd.DataFrame({**{c: [f(v, k) for v, k in zip(d[c], (1,0,0,2,0))] for c in d.columns}, 'Berubah': [('+' if v > 0 else '')+f(v, 1)+'%' for v in u]}, index=d.index)
PECAH = _pecah()
def _abc():
    d = PRB.sort_values('Penjualan', ascending=False); k = 100*d.Penjualan.cumsum()/d.Penjualan.sum(); c = np.select([k <= 80, k <= 95], ['A','B'], 'C'); g = d.assign(l=d.Penjualan-d.Modal).groupby(c)
    return pd.DataFrame({'Barang':g.size(),'Penjualan (juta)':g.Penjualan.sum()/1e6,'Laba kotor (juta)':g.l.sum()/1e6,'Porsi penjualan (%)':100*g.Penjualan.sum()/d.Penjualan.sum()}).rename_axis('Kelas')
ABC = _abc()
MPR = PRB.set_index('Produk').assign(laba=lambda d: d.Penjualan-d.Modal, margin=lambda d: 100*(1-d.Modal/d.Penjualan), retur=lambda d: 100*d.Diretur/(d.Diretur+d.Terjual), penjualan=lambda d: d.Penjualan)
OK26 = rentang(OK_, '2026-01-01', '2026-11-30')
def _wil():
    g = OK26.groupby('wilayah'); p = rentang(PS, '2026-01-01', '2026-11-30'); d = pd.DataFrame({'Penjualan (juta)':g.nilai.sum()/1e6,'Pembeli':g.pelanggan_id.nunique()}); d['Belanja per pembeli (Rp)'] = 1e6*d.iloc[:,0]/d.Pembeli; d['Dibatalkan (%)'] = 100*(p.status == 'Dibatalkan').groupby(p.wilayah).mean(); return d.sort_values('Pembeli', ascending=False).rename_axis('Wilayah')
WIL = _wil()
TUMBUH = 100*(OK26.groupby('kota').nilai.sum()/rentang(OK_, '2025-01-01', '2025-11-30').groupby('kota').nilai.sum()-1)
def NM26(b): return _BI[int(b[5:])-1]
def LAMA(b): x = BUL.set_index('Bulan').loc[b]; return 100*(1-x.Bersih_Pembeli_Baru/x.Bersih)
def _timt():
    c = PP[PP.Status != 'Terbuka'].groupby('Sales'); g = TIM.groupby('Sales')[['Target','Realisasi']].sum(); d = pd.DataFrame({'Pencapaian (%)':100*g.Realisasi/g.Target,'Peluang baru':c.size(),'Win rate (%)':100*c.Status.agg(lambda s: (s == 'Menang').mean()),'Nilai per peluang (juta)':c.Nilai.mean()/1e6}); return d.sort_values('Pencapaian (%)', ascending=False)
TIMT = _timt()
_TH = ['Kontak awal','Kebutuhan','Penawaran','Negosiasi']
def _tahapan():
    i = PP.Tahap_Terakhir.map({k: n for n, k in enumerate(_TH)}); o = []
    for n, k in enumerate(_TH): kalah = ((i == n) & (PP.Status == 'Kalah')).sum(); lanjut = ((i > n) | ((i == n) & (PP.Status == 'Menang'))).sum(); o.append([lanjut+kalah, lanjut, 100*lanjut/(lanjut+kalah)])
    d = pd.DataFrame(o, index=_TH, columns=['Ada hasilnya','Lolos','Lolos (%)']); d['Peluang menang dari sini (%)'] = 100*d['Lolos (%)'].div(100)[::-1].cumprod()[::-1]; return d
TAHAPAN = _tahapan()
def _timbang():
    g = PP[PP.Status == 'Terbuka'].groupby('Tahap_Terakhir').Nilai.agg(['size','sum']).reindex(_TH); d = pd.DataFrame({'Peluang':g['size'],'Nilai (juta)':g['sum']/1e6,'Kemungkinan menang (%)':TAHAPAN.iloc[:,3]}); d['Nilai tertimbang (juta)'] = d.iloc[:,1]*d.iloc[:,2]/100; return d
TIMBANG = _timbang()
def _diam():
    d = PP[PP.Status == 'Terbuka'].assign(d=(HARI_INI-PP.Pindah_Tahap).dt.days, u=(HARI_INI-PP.Masuk).dt.days).sort_values(['d','Nilai'], ascending=False).head(4); return pd.DataFrame({'Nilai (juta)':(d.Nilai/1e6).values,'Umur (hari)':d.u.values,'Diam (hari)':d.d.values}, index=[f'{a}, {b}' for a, b in zip(d.Klien, d.Tahap_Terakhir)])
DIAM = _diam()
def _winq(): c = PP[PP.Status != 'Terbuka']; g = c.groupby('Kuartal '+c.Masuk.dt.quarter.astype(str)).Status; return pd.DataFrame({'Sudah ada hasilnya':g.size(),'Win rate (%)':100*g.agg(lambda s: (s == 'Menang').mean())})
WINQ = _winq()
def _ramal():
    P = lambda m, k: bln(str(pd.Period(m, 'M')-k))/1e6; o = {}
    for m in ('2026-06','2026-07','2026-08','2026-09','2026-10','2026-11'): o[_BI[int(m[5:])-1]] = [P(m,0), P(m,1), (P(m,1)+P(m,2)+P(m,3))/3, P(m,12), P(m,12)*P(m,1)/P(m,13)]
    return pd.DataFrame(o, index=['Yang terjadi','Naif','Rata-rata 3 bulan','Tahun lalu','Tahun lalu × tumbuh']).T
RAMAL = _ramal()
MAPER = pd.Series({k: 100*((RAMAL[k]-RAMAL['Yang terjadi']).abs()/RAMAL['Yang terjadi']).mean() for k in RAMAL.columns[1:]})
def _harian(): h = PS[PS.status == 'Selesai'].groupby(PS.waktu.dt.normalize()).nilai.sum()/1e6; return pd.Series({'1 sampai 25 Feb':h['2026-02-01':'2026-02-25'].mean(),'26 Feb sampai 18 Mar':h['2026-02-26':'2026-03-18'].mean(),'19 sampai 25 Mar':h['2026-03-19':'2026-03-25'].mean(),'26 Mar sampai 30 Apr':h['2026-03-26':'2026-04-30'].mean()})
HARIAN = _harian()
def _persenlr():
    a, b = ('2025-12','2026-10'); k = ['Modal barang','Laba kotor','Iklan','Gaji','Sewa gudang','Ongkir ditanggung','Biaya pembayaran dan marketplace','Laba usaha','Laba bersih']; d = pd.DataFrame({'Desember 2025 (%)':100*LR.loc[k, a]/LR.loc['Penjualan', a], 'Oktober 2026 (%)':100*LR.loc[k, b]/LR.loc['Penjualan', b]}); d['Berubah (poin)'] = d.iloc[:,1]-d.iloc[:,0]; return d.rename_axis('Dari Rp100 penjualan')
PERSENLR = _persenlr()
def IMP(m):  # titik impas satu bulan, dalam juta
    x = LR[m]/1e6; v = x['Modal barang']+x['Ongkir ditanggung']+x['Biaya pembayaran dan marketplace']; t = x['Biaya operasional']-x['Ongkir ditanggung']-x['Biaya pembayaran dan marketplace']; k = 1-v/x['Penjualan']; return dict(variabel=v, tetap=t, kontribusi=100*k, impas=t/k, aman=100*(1-t/k/x['Penjualan']))
BLN12 = [str(p) for p in pd.period_range('2025-12','2026-11',freq='M')]
def _selq3():
    q = ('2026-07','2026-09'); k = ['Penjualan online','Penjualan grosir','Modal barang online','Modal barang grosir','Laba kotor','Iklan','Gaji','Sewa gudang','Ongkir ditanggung','Biaya pembayaran dan marketplace','Penyusutan','Laba usaha']; o = {}
    for a in k: r, g = rp(a, *q)/1e6, rp(a, *q, AGR)/1e6; o[a] = [g, r, r-g, 100*(r/g-1), 'U' if (r > g) == (a.startswith(('Penjualan','Laba'))) else 'R']
    d = pd.DataFrame(o, index=['Anggaran (juta)','Realisasi (juta)','Selisih (juta)','Selisih (%)','Akibatnya']).T; return d.rename_axis('Triwulan 3, 2026')
SELQ3 = _selq3()
def _selkat():
    d = AKT.set_index('Kategori'); o = pd.DataFrame({'Karena volume (juta)':(d.Unit_Realisasi-d.Unit_Anggaran)*d.Harga_Anggaran/1e6,'Karena harga (juta)':(d.Harga_Realisasi-d.Harga_Anggaran)*d.Unit_Realisasi/1e6}); o['Total selisih (juta)'] = o.sum(axis=1); o.loc['Jumlah'] = o.sum(); return o.rename_axis('Kategori')
SELKAT = _selkat()
def _neraca():
    d = NRC[['2026-05','2026-11']]/1e6; d = d.loc[['Kas','Piutang grosir','Persediaan','Aset tetap','Total aset','Utang usaha','Pinjaman bank','Modal pemilik','Laba ditahan','Total utang dan modal']]; d.columns = ['Akhir Mei 2026 (juta)','Akhir November 2026 (juta)']; d['Berubah (juta)'] = d.iloc[:,1]-d.iloc[:,0]; return d.rename_axis('Neraca')
NERACA = _neraca()
KAS6 = KAS.loc[:, '2026-06':'2026-11'].sum(axis=1)/1e6
_AKHIR = T('2026-11-30')
def _tung(): f = FK[(FK.Tanggal <= _AKHIR) & (FK.Dibayar.isna() | (FK.Dibayar > _AKHIR))].copy(); f['telat'] = (_AKHIR-f.Jatuh_Tempo).dt.days; return f
TUNG = _tung()
def _umur():
    k = pd.cut(TUNG.telat, [-999,0,30,60,90,9999], labels=['Belum jatuh tempo','1 sampai 30 hari','31 sampai 60 hari','61 sampai 90 hari','Lebih dari 90 hari']).astype(str); g = TUNG.groupby(k).Nilai.agg(['size','sum']).reindex(['Belum jatuh tempo','1 sampai 30 hari','31 sampai 60 hari','61 sampai 90 hari','Lebih dari 90 hari']); return pd.DataFrame({'Faktur':g['size'],'Nilai (juta)':g['sum']/1e6,'Porsi (%)':100*g['sum']/g['sum'].sum()}).rename_axis('Lewat jatuh tempo')
UMUR = _umur()
def _tagih(): t = TUNG[TUNG.telat > 0].assign(b=lambda d: d.Nilai*d.telat/1e6); g = t.groupby('Klien').agg(n=('Nilai','sum'), b=('b','sum')).sort_values('b', ascending=False).head(5); return pd.DataFrame({'Sudah lewat (juta)':g.n/1e6,'Nilai × hari telat':g.b}).rename_axis('Klien')
TAGIH = _tagih()
def SIK(m): q = [str(pd.Period(m,'M')-i) for i in range(3)]; n = sum(pd.Period(x).days_in_month for x in q); g, h = LR.loc['Penjualan grosir', q].sum(), LR.loc['Modal barang', q].sum(); a, b, c = n*nr('Piutang grosir', m)/g, n*nr('Persediaan', m)/h, n*nr('Utang usaha', m)/h; return [a, b, c, a+b-c]
SIKLUS = pd.DataFrame({'Des 2025':SIK('2025-12'),'Jun 2026':SIK('2026-06'),'Sep 2026':SIK('2026-09'),'Nov 2026':SIK('2026-11')}, index=['DSO','DIO','DPO','Siklus kas']).rename_axis('Hari')
def NPVX(r, k): return sum(x/(1+r)**i for i, x in enumerate(k))
def IRRX(k):
    a, b = -.9, 5.
    for _ in range(200): c = (a+b)/2; a, b = (c, b) if NPVX(c, k) > 0 else (a, c)
    return (a+b)/2
def SOLV(): # penghematan per bulan yang membuat NPV mesin kemas nol
    a, b = 0., 20.
    for _ in range(100): c = (a+b)/2; a, b = (a, c) if NPVX(.14, [-240]+[12*c]*3+[12*c+40]) > 0 else (c, b)
    return (a+b)/2
NPVT = pd.DataFrame({'Uang masuk atau keluar (juta)':[-240,90,90,90,130],'Nilai hari ini, bunga 14% (juta)':[x/1.14**i for i, x in enumerate([-240,90,90,90,130])]}, index=['Sekarang','Tahun 1','Tahun 2','Tahun 3','Tahun 4 (dengan nilai sisa)']).rename_axis('Kapan')
def _proy(potong=0):
    k, o = nr('Kas','2026-11')/1e6, []
    for i, (on, gr, pm, thr) in enumerate([(640,230,640,0),(600,240,570,0),(760,250,640,0),(640,240,600,106)]): k += on*.903+gr-pm+(potong if i else 0)-106-thr-97-12; o.append(k)
    return o
PROYEKSI = pd.DataFrame({'Diteruskan':_proy(),'Pesanan dikurangi':_proy(60)}, index=['Des','Jan','Feb','Mar'])
OK26P = PS[(PS.status == 'Selesai') & (PS.waktu >= '2026-01-01')].nilai   # nilai tiap pesanan selesai 2026
HISTP = pd.cut(OK26P/1000, list(range(0,1001,50))+[9999], right=False, labels=list(range(0,1000,50))+['1000+']).value_counts().sort_index(); HISTP.index = [k if isinstance(k, str) else int(k) for k in HISTP.index]
def _gajid(): g = AK.groupby('Departemen').Gaji_Pokok; return pd.DataFrame({'Orang':g.size(),'Rata-rata (juta)':g.mean()/1e6,'Median (juta)':g.median()/1e6,'SD (juta)':g.std()/1e6})
GAJID = _gajid()
def BINOM(k, n, p): return math.comb(n, k)*p**k*(1-p)**(n-k)
def PHI(z): return .5*(1+math.erf(z/math.sqrt(2)))
def _histh(): h = PS[(PS.status == 'Selesai') & (PS.waktu >= '2026-04-01') & (PS.waktu < '2026-08-01')].groupby(PS.waktu.dt.normalize()).size(); s = pd.cut(h, list(range(40,111,5)), right=False, labels=list(range(40,110,5))).value_counts().sort_index(); s.index = [int(k) for k in s.index]; return s.loc[40:100]
HISTH = _histh()
def _simm():
    r = np.random.default_rng(7); b = RFM.M.values; m = np.array([r.choice(b, 100, replace=False).mean() for _ in range(2000)])/1000; s = pd.cut(m, list(range(450,1201,50)), right=False, labels=list(range(450,1200,50))); s = pd.Series(s).value_counts().sort_index(); s.index = [int(k) for k in s.index]; return s
SIMM = _simm()
def _nsamp():
    o = {}
    for e in (.10,.05,.03,.02,.01): n = 1.96**2*.25/e**2; o[f'±{e*100:.0f}%'] = [math.ceil(n-1e-9), math.ceil(n/(1+(n-1)/800)-1e-9)]
    return pd.DataFrame(o, index=['Populasi besar','Populasi 800 orang']).T.rename_axis('Boleh meleset')
NSAMP = _nsamp()
def UJIAB(alat=None):
    x = UJ if not alat else UJ[UJ.perangkat == alat]; a, b = x[x.varian == 'A'].bayar, x[x.varian == 'B'].bayar; p, q = a.mean(), b.mean(); se = (p*(1-p)/len(a)+q*(1-q)/len(b))**.5; return dict(a=100*p, b=100*q, d=100*(q-p), se=100*se, lo=100*(q-p-1.96*se), hi=100*(q-p+1.96*se), p=2*(1-PHI(abs(q-p)/se)))
ABALAT = pd.DataFrame({k: [UJIAB(k)[i] for i in ('a','b','d','lo','hi')] for k in ('HP','Laptop')}, index=['Lama (%)','Baru (%)','Selisih (poin)','Batas bawah','Batas atas']).T.rename_axis('Perangkat')
NAB = pd.DataFrame({'Orang per kelompok':{f'{d:.2f} poin'.replace('.', ','): 16*.065*.935/(d/100)**2 for d in (2,1.3,.65,.33)}}).rename_axis('Beda yang ingin ditemukan, dari 6,5%')
def _profil():
    l = mentah('pelanggan.csv'); J = dict(pelanggan_id='angka', tahun_lahir='angka'); C = dict(pelanggan_id='255', nama='Eko Susanti', gender='L', tahun_lahir='1999', kota='Yogyakarta', tgl_daftar='2025-01-13', sumber_daftar='Influencer', kode_promo='BARU50'); f = lambda v: jawab_(v, 0)
    return pd.DataFrame({'Terbaca sebagai':{c: J.get(c, 'teks') for c in l}, 'Kosong':{c: f(int(l[c].isna().sum())) for c in l}, 'Nilai berbeda':{c: f(l[c].nunique()) for c in l}, 'Contoh':C}).rename_axis('Kolom')
PROFILP = _profil()
def _histl(): s = toko('select tahun_lahir t, count(*) n from pelanggan group by 1').set_index('t').n; s = s.reindex(range(1975, 2009), fill_value=0); s.index = [int(k) for k in s.index]; return s
HISTL = _histl()
_o = PS[PS.waktu >= '2026-01-01']; ONGK, ONGL = _o.ongkir, _o.wilayah
def _hist(v, a, b, w): s = pd.cut(v, list(np.arange(a, b+w, w)), right=False, labels=[int(k) for k in np.arange(a, b, w)]).value_counts().sort_index(); s.index = [int(k) for k in s.index]; return s
HISTO, HISTO20 = _hist(ONGK/1000, 8, 58, 2), _hist(ONGK/1000, 0, 60, 20)
PAGAR = OK26P.quantile(.75)+1.5*(OK26P.quantile(.75)-OK26P.quantile(.25))
_B = {'A':(825,512,108,89),'B':(560,353,25,17),'C':(325,120,593,202),'D':(417,138,375,131),'E':(191,53,393,94),'F':(373,22,341,24)}   # UCBAdmissions, enam jurusan terbesar, 1973
BERK = pd.DataFrame({k: [a, 100*b/a, c, 100*d/c] for k, (a, b, c, d) in _B.items()}, index=['Pelamar laki-laki','Diterima (%)','Pelamar perempuan','Diterima (%) ']).T.rename_axis('Jurusan')
BERKL = dict(p_l=sum(v[1] for v in _B.values())/sum(v[0] for v in _B.values()), p_p=sum(v[3] for v in _B.values())/sum(v[2] for v in _B.values()))
def _codw(): p = rentang(PS, '2026-01-01', '2026-11-30'); return pd.DataFrame({n: {w: 100*(x[(x.wilayah == 'Jawa') == j].status == 'Dibatalkan').mean() for w, j in (('Jawa', True), ('Luar Jawa', False))} for n, x in (('COD (% batal)', p[p.metode_bayar == 'COD']), ('Lainnya (% batal)', p[p.metode_bayar != 'COD']))}).rename_axis('Pembeli di')
CODW = _codw()
def _regr():
    w = TIM.assign(p=100*TIM.Realisasi/TIM.Target).pivot(index='Sales', columns='Bulan', values='p'); B = list(w.columns); r = []
    for a, b in zip(B, B[1:]): x = w[[a, b]].dropna(); lo, hi = x.nsmallest(3, a), x.nlargest(3, a); r.append((lo[a].mean(), lo[b].mean(), hi[a].mean(), hi[b].mean()))
    return pd.Series(np.mean(r, axis=0), index=['Tiga terendah','Terendah, bulan berikutnya','Tiga tertinggi','Tertinggi, bulan berikutnya'])
REGR = _regr()
def _harian7(): d = PS[PS.status == 'Selesai'].groupby(PS.waktu.dt.normalize()).size(); g = 100*d.groupby(d.index.dayofweek).mean()/d.mean(); g.index = ['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu']; return g
HARIAN7 = _harian7()
def _aneh():
    h = PS.groupby(PS.waktu.dt.normalize()).size(); m = h.rolling(29, center=True, min_periods=15).median(); d = h-m; z = d/(1.4826*d.abs().rolling(59, center=True, min_periods=20).median()); k = z[z.abs() > 4]
    return pd.DataFrame({'Pesanan':h[k.index].values,'Biasanya':m[k.index].values,'Skor':k.values}, index=[f'{t.day} {_BI[t.month-1]} {t.year}' for t in k.index]).rename_axis('Tanggal')
ANEH = _aneh()
def _telusur():
    a = PS[PS.waktu.dt.normalize() == '2026-11-30']; b = PS[(PS.waktu >= '2026-11-01') & (PS.waktu < '2026-11-30') & (PS.waktu.dt.day != 11)]; f = lambda d: [len(d), (d.kanal == 'Aplikasi').sum(), (d.metode_bayar == 'COD').sum(), (d.wilayah != 'Jawa').sum(), (d.ke == 1).sum(), (d.ke > 1).sum()]
    return pd.DataFrame({'30 November':f(a),'Hari biasa di bulan itu':[x/28 for x in f(b)]}, index=['Semua pesanan','Lewat aplikasi','COD','Dari luar Jawa','Pembelian pertama','Pembeli lama'])
TELUSUR = _telusur()
def _klikm(): q = toko("select tanggal, klik from iklan_harian where kampanye='Katalog dinamis' and tanggal between '2026-04-28' and '2026-05-24' order by 1"); return pd.Series(q.klik.values, index=[f'{int(t[8:])}/{int(t[5:7])}' for t in q.tanggal])
KLIKM = _klikm()
def REG3(b): w = TIM.assign(p=100*TIM.Realisasi/TIM.Target).pivot(index='Sales', columns='Bulan', values='p'); n = str(pd.Period(b, 'M')+1); x = w[[b, n]].dropna().nsmallest(3, b); return x[b].mean(), x[n].mean()
def MPJ():  # ramalan "bulan yang sama tahun lalu", latihan-penjualan.xlsx
    s = B.set_index(pd.to_datetime(B.Bulan).dt.to_period('M')).Penjualan; k = pd.period_range('2026-05', '2026-10', freq='M'); a = s[k].values; f = s[k-12].values; e = 100*np.abs(f-a)/a; i = int(e.argmax()); return e.mean(), {5:'Mei',6:'Juni',7:'Juli',8:'Agustus',9:'September',10:'Oktober'}[k[i].month], (f-a).mean()/1e6
def KOTAQ(): f = lambda a, b: rentang(OK_, a, b).groupby('kota').nilai.sum(); x, y = f('2026-04-01','2026-06-30'), f('2026-07-01','2026-09-30'); return 100*(y/x-1)
def KURANG(): d = kant('select * from departemen'); k = 'departemen' if 'departemen' in d else d.columns[0]; return d.set_index(k).target_headcount-API.departemen.value_counts().reindex(d[k]).fillna(0).values
def PSQ3(): return rentang(PS[PS.status == 'Selesai'], '2026-07-01', '2026-09-30').groupby('kota').size()
