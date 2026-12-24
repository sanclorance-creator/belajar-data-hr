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
