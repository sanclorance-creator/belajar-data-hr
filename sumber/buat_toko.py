"""Membuat data toko online fiktif "Maju Online": latihan/toko-online.db (rapi) dan latihan/toko-online-mentah.zip (CSV berantakan).

    python sumber/buat_toko.py

Dijalankan sendiri, tidak ikut bangun.py, karena hasilnya tidak berubah (benihnya tetap).
Data mentahnya bisa dibersihkan sampai sama persis dengan yang rapi, jadi hasil pembersihan bisa dicek.

Cerita yang sengaja ditanam (dipakai di soal praktik dan proyek):
 1. Tiga produk Dapur terlaris kosong 20 Agustus - 31 Oktober 2026.
 2. Ongkir luar Jawa naik 40% mulai 1 September 2026, pembatalan di sana ikut naik.
 3. Pelanggan dengan kode BARU50 jarang belanja lagi.
 4. Satu kampanye Meta kebanjiran klik kosong pada 4 - 17 Mei 2026.
 5. Uji halaman bayar varian B (1 - 28 Oktober 2026) menang di HP, tidak di laptop.
 6. Blender Arunika produksi Juni 2026 ke atas banyak dikembalikan."""
import sqlite3, zipfile, io, pathlib, csv
import numpy as np, pandas as pd

A = pathlib.Path(__file__).resolve().parent.parent
R = np.random.default_rng(20261201)
AWAL, AKHIR = pd.Timestamp('2025-01-01'), pd.Timestamp('2026-11-30')
HARI = pd.date_range(AWAL, AKHIR); N = len(HARI)

KOTA = [('Jakarta','DKI Jakarta','Jawa',.22),('Bandung','Jawa Barat','Jawa',.11),('Bekasi','Jawa Barat','Jawa',.10),('Karawang','Jawa Barat','Jawa',.06),
 ('Semarang','Jawa Tengah','Jawa',.07),('Yogyakarta','DI Yogyakarta','Jawa',.06),('Surabaya','Jawa Timur','Jawa',.12),('Medan','Sumatera Utara','Sumatera',.08),
 ('Palembang','Sumatera Selatan','Sumatera',.05),('Balikpapan','Kalimantan Timur','Kalimantan',.04),('Makassar','Sulawesi Selatan','Sulawesi',.05),('Denpasar','Bali','Bali',.04)]
DASAR_ONGKIR = {'Jakarta':10000,'Bandung':11000,'Bekasi':10000,'Karawang':10000,'Semarang':14000,'Yogyakarta':14000,'Surabaya':16000,'Medan':32000,'Palembang':27000,'Balikpapan':38000,'Makassar':36000,'Denpasar':24000}

# nama, kategori, merek, modal, jual, bobot laku
PRODUK = [
 ('Panci serbaguna 24 cm','Dapur','Sembada',98000,149000,9.5),('Wajan anti lengket 26 cm','Dapur','Sembada',84000,129000,9.0),('Pisau dapur set isi 3','Dapur','Tirta',41000,69000,7.5),
 ('Blender 1,2 liter','Dapur','Arunika',215000,329000,5.0),('Rice cooker 1,8 liter','Dapur','Arunika',248000,359000,3.6),('Kotak makan sekat','Dapur','Lumbung',19000,35000,6.5),('Botol minum 1 liter','Dapur','Lumbung',24000,45000,6.8),
 ('Talenan kayu','Dapur','Tirta',27000,49000,3.2),('Kompor gas 2 tungku','Dapur','Arunika',262000,389000,2.2),('Regulator gas','Dapur','Arunika',58000,89000,1.4),('Toples kaca isi 6','Dapur','Lumbung',47000,79000,2.6),
 ('Kipas angin meja','Elektronik','Arunika',132000,199000,3.8),('Lampu LED 12 watt isi 4','Elektronik','Pelita',39000,65000,6.0),('Stopkontak 5 lubang','Elektronik','Pelita',33000,59000,4.8),('Setrika','Elektronik','Arunika',118000,179000,2.7),
 ('Pengisi daya 33 watt','Elektronik','Pelita',62000,109000,5.2),('Kabel data 1 meter','Elektronik','Pelita',14000,29000,6.1),('Speaker bluetooth','Elektronik','Pelita',121000,199000,2.5),('Timbangan digital','Elektronik','Tirta',54000,89000,2.0),
 ('Kaus polos','Pakaian','Wastra',36000,69000,6.6),('Celana jogger','Pakaian','Wastra',71000,129000,4.0),('Kemeja lengan panjang','Pakaian','Wastra',92000,169000,3.0),('Kerudung segi empat','Pakaian','Kinasih',22000,45000,6.9),
 ('Daster batik','Pakaian','Kinasih',44000,85000,4.4),('Kaus kaki isi 6','Pakaian','Wastra',26000,49000,3.6),('Jaket hujan','Pakaian','Wastra',88000,149000,1.8),('Mukena bepergian','Pakaian','Kinasih',97000,165000,1.9),
 ('Sabun mandi cair 900 ml','Perawatan','Kinasih',27000,42000,6.3),('Sampo 340 ml','Perawatan','Kinasih',24000,39000,5.8),('Pelembap wajah 50 ml','Perawatan','Kinasih',38000,72000,5.4),('Tabir surya 40 ml','Perawatan','Kinasih',35000,69000,6.4),
 ('Sikat gigi isi 4','Perawatan','Tirta',15000,28000,3.9),('Handuk mandi','Perawatan','Wastra',41000,75000,2.8),('Minyak telon 100 ml','Perawatan','Kinasih',26000,41000,3.1),('Lip balm','Perawatan','Kinasih',13000,28000,3.7),
 ('Rak serbaguna 4 susun','Rumah','Sembada',109000,175000,2.4),('Sprei 160 x 200','Rumah','Wastra',92000,159000,3.3),('Bantal tidur','Rumah','Wastra',39000,69000,3.0),('Keset antislip','Rumah','Lumbung',16000,32000,3.4),
 ('Gantungan baju isi 12','Rumah','Lumbung',21000,39000,3.5),('Tempat sampah 12 liter','Rumah','Lumbung',33000,59000,2.1),('Alat pel putar','Rumah','Sembada',88000,145000,2.7),('Kotak penyimpanan 30 liter','Rumah','Lumbung',49000,85000,3.0),
 ('Buku tulis isi 10','Alat tulis','Nagari',24000,39000,3.6),('Pulpen gel isi 12','Alat tulis','Nagari',17000,32000,3.8),('Tas sekolah','Alat tulis','Nagari',96000,169000,2.0),('Kotak pensil','Alat tulis','Nagari',14000,29000,1.9),('Papan tulis kecil','Alat tulis','Nagari',31000,55000,1.0)]
KOSONG = (0, 1, 3)          # panci, wajan, blender: terlaris menurut nilai penjualan kategori Dapur
KOSONG_DARI, KOSONG_SAMPAI = pd.Timestamp('2026-08-20'), pd.Timestamp('2026-10-31')
BLENDER, KOMPOR, REGULATOR = 3, 8, 9
KEMBAR = {'2025-09-09':3.0,'2025-10-10':3.4,'2025-11-11':4.2,'2025-12-12':4.6,'2026-09-09':3.0,'2026-10-10':3.3,'2026-11-11':4.3,'2025-08-17':1.7,'2026-08-17':1.7}

def musim():
    w = np.ones(N)
    for i, h in enumerate(HARI):
        w[i] *= {5:1.22, 6:1.28, 4:1.05}.get(h.dayofweek, 1.0)
        if h.day >= 25 or h.day <= 2: w[i] *= 1.25
        if pd.Timestamp('2025-03-08') <= h <= pd.Timestamp('2025-03-26') or pd.Timestamp('2026-02-26') <= h <= pd.Timestamp('2026-03-15'): w[i] *= 1.75
        if pd.Timestamp('2025-03-29') <= h <= pd.Timestamp('2025-04-04') or pd.Timestamp('2026-03-19') <= h <= pd.Timestamp('2026-03-25'): w[i] *= 0.45
        w[i] *= KEMBAR.get(str(h.date()), 1.0)
    return w
W = musim()

DEPAN_P = 'Ayu Dewi Siti Rina Putri Nadia Lestari Wulan Fitri Maya Intan Dian Ratna Sari Citra Nisa Tika Yuni Rara Melati Indah Vina Laras Hana Anisa'.split()
DEPAN_L = 'Budi Agus Rizky Andi Dimas Eko Fajar Hendra Joko Bagas Yoga Arif Reza Galih Ilham Bayu Adit Rudi Wahyu Taufik Gilang Rama Doni Iwan Farhan'.split()
BELAKANG = 'Santoso Wijaya Pratama Saputra Hidayat Kusuma Nugroho Permana Setiawan Gunawan Siregar Nasution Lubis Harahap Purnama Maulana Ramadhan Firmansyah Utami Lestari Handayani Rahmawati Anggraini Susanti Puspita Hartono Suryadi Kurniawan Halim Wibowo'.split()

def pelanggan(n=17600):
    # pendaftaran tumbuh pelan, mengikuti musim
    p = W * np.linspace(1.0, 1.55, N); p /= p.sum()
    hari = np.sort(R.choice(N, n, p=p)); g = R.choice(['P','L'], n, p=[.58,.42])
    nama = [f"{R.choice(DEPAN_P if x=='P' else DEPAN_L)} {R.choice(BELAKANG)}" for x in g]
    kota = R.choice([k[0] for k in KOTA], n, p=[k[3] for k in KOTA])
    sumber = R.choice(['Google','Meta','TikTok','Influencer','Langsung','Email'], n, p=[.24,.26,.22,.09,.16,.03])
    lahir = np.clip(np.round(R.normal(1996, 8.5, n)), 1960, 2008).astype(int)
    promo = np.where(R.random(n) < np.where((hari > 420) & (np.isin(sumber, ['TikTok','Meta'])), .55, .12), 'BARU50', None)
    return pd.DataFrame(dict(pelanggan_id=np.arange(1, n+1), nama=nama, gender=g, tahun_lahir=lahir, kota=kota, tgl_daftar=HARI[hari].strftime('%Y-%m-%d'), sumber_daftar=sumber, kode_promo=promo)), hari

def pesanan(P, hari):
    n = len(P); promo = (P.kode_promo == 'BARU50').to_numpy()
    laju = R.gamma(0.62, 1/0.62, n) * np.where(promo, 0.0030, 0.0128) * np.where(P.sumber_daftar == 'Langsung', 1.35, 1.0)
    pid, hr = [], []
    beli = R.random(n) < np.where(promo, .93, .80)          # daftar lalu belanja pertama
    pertama = np.minimum(hari + np.floor(R.exponential(3.5, n)).astype(int), N-1)
    pid.append(P.pelanggan_id.to_numpy()[beli]); hr.append(pertama[beli])
    maks = W.max(); sisa = N - 1 - pertama
    cal = R.poisson(laju * np.maximum(sisa, 0) * maks)
    ulang = np.repeat(np.arange(n), cal); t = pertama[ulang] + 1 + np.floor(R.random(len(ulang)) * sisa[ulang]).astype(int); t = np.minimum(t, N-1)
    ok = (R.random(len(t)) < W[t]/maks * np.exp(-(t - pertama[ulang])/210)) & beli[ulang]   # makin lama makin jarang
    pid.append(P.pelanggan_id.to_numpy()[ulang[ok]]); hr.append(t[ok])
    pid, hr = np.concatenate(pid), np.concatenate(hr)
    pj = np.array([1,.5,.3,.2,.3,.8,1.5,2.5,3.5,4,4.5,5,5.5,5,4.5,4.5,4.5,4.8,5.5,7,8.5,8,5.5,2.8]); jam = R.choice(24, len(pid), p=pj/pj.sum())
    menit = R.integers(0, 60, len(pid))
    o = pd.DataFrame(dict(pelanggan_id=pid, h=hr, m=jam*60+menit)).sort_values(['h','m','pelanggan_id']).reset_index(drop=True)
    o['pesanan_id'] = np.arange(100001, 100001+len(o))
    return o

def lengkapi(o, P):
    k = P.set_index('pelanggan_id').kota.reindex(o.pelanggan_id).to_numpy(); wil = {a:c for a,_,c,_ in KOTA}; w = np.array([wil[x] for x in k]); luar = w != 'Jawa'
    n = len(o); t = HARI[o.h]
    kanal_p = np.where((np.asarray(o.h) > 330)[:,None], np.array([.52,.20,.28]), np.array([.38,.27,.35]))
    u = R.random(n); kanal = np.where(u < kanal_p[:,0], 'Aplikasi', np.where(u < kanal_p[:,0]+kanal_p[:,1], 'Situs web', 'Marketplace'))
    bayar = R.choice(['Transfer bank','Dompet digital','COD','Kartu kredit'], n, p=[.29,.41,.21,.09])
    naik = np.asarray(t >= pd.Timestamp('2026-09-01'))
    ongkir = np.array([DASAR_ONGKIR[x] for x in k]) * np.where(naik & luar, 1.4, 1.0) + R.integers(0, 5, n)*500
    batal = .035 + .062*(bayar=='COD') + .115*(naik & luar)
    status = np.where(R.random(n) < batal, 'Dibatalkan', 'Selesai')
    o['waktu'] = (t + pd.to_timedelta(o.m.to_numpy(), unit='min')).strftime('%Y-%m-%d %H:%M'); o['kanal'] = kanal; o['metode_bayar'] = bayar; o['status'] = status; o['ongkir'] = ongkir.astype(int); o['t'] = t
    return o

def item(o):
    bobot = np.array([p[5] for p in PRODUK]); kat = np.array([p[1] for p in PRODUK]); jual = np.array([p[4] for p in PRODUK]); n = len(o); T = o.t.to_numpy(); bulan = pd.DatetimeIndex(T).month.to_numpy()
    kosong = (T >= np.datetime64(KOSONG_DARI)) & (T <= np.datetime64(KOSONG_SAMPAI))
    ramadan = np.isin(pd.DatetimeIndex(T).strftime('%Y-%m'), ['2025-03','2026-02','2026-03'])
    sekolah = np.isin(bulan, [6,7])
    baris = np.repeat(np.arange(n), 1 + R.poisson(1.42, n)); L = np.log(bobot)
    skor = R.gumbel(size=(len(baris), len(bobot))) + L
    skor[:, kat=='Pakaian'] += np.where(ramadan[baris], .75, 0)[:,None]
    skor[:, kat=='Alat tulis'] += np.where(sekolah[baris], .95, 0)[:,None]
    pr = skor.argmax(1)
    # barang kosong: sebagian besar pembeli batal menambah, sisanya memilih barang lain
    cari = kosong[baris] & np.isin(pr, KOSONG); skor[np.ix_(cari, KOSONG)] = -np.inf; pr = skor.argmax(1)
    pergi = cari & (R.random(len(pr)) < .85); baris, pr = baris[~pergi], pr[~pergi]
    # yang beli kompor sering sekalian beli regulator
    ada = baris[pr == KOMPOR]; tambah = ada[R.random(len(ada)) < .46]
    baris = np.concatenate([baris, tambah]); pr = np.concatenate([pr, np.full(len(tambah), REGULATOR)])
    ada = np.zeros(n, bool); ada[baris] = True                      # pesanan yang jadi kosong tidak pernah dibuat
    D = pd.DataFrame(dict(b=baris, p=pr)).drop_duplicates().sort_values(['b','p']).reset_index(drop=True)
    b, p = D.b.to_numpy(), D.p.to_numpy(); m = len(D); murah = jual[p] < 50000
    jumlah = 1 + R.poisson(np.where(murah, .62, .12))
    naik26 = np.where(pd.DatetimeIndex(T[b]).year == 2026, 1.05, 1.0)
    harga = (np.round(jual[p]*naik26/500)*500).astype(int)
    kembar = np.isin(pd.DatetimeIndex(T[b]).strftime('%Y-%m-%d'), list(KEMBAR))
    diskon = np.where(kembar, R.choice([10,15,20,25], m, p=[.3,.3,.3,.1]), R.choice([0,5,10], m, p=[.72,.16,.12]))
    I = pd.DataFrame(dict(pesanan_id=o.pesanan_id.to_numpy()[b], produk_id=p+1, jumlah=jumlah, harga_satuan=harga, diskon_persen=diskon))
    # pengembalian ditentukan per pesanan, dipicu isi pesanannya
    cacat = (p == BLENDER) & (T[b] >= np.datetime64('2026-06-10'))
    peluang = np.where(cacat, .24, np.where(kat[p]=='Pakaian', .026, .009))
    kembali = np.unique(b[R.random(m) < peluang]); s = o.status.to_numpy().copy(); s[kembali] = np.where(s[kembali]=='Selesai', 'Dikembalikan', s[kembali]); o['status'] = s
    o.drop(index=np.flatnonzero(~ada), inplace=True); baru = dict(zip(o.pesanan_id, range(100001, 100001+len(o))))
    I['pesanan_id'] = I.pesanan_id.map(baru); o['pesanan_id'] = o.pesanan_id.map(baru); return I

KAMPANYE = [('Google','Pencarian merek',128000,1.0),('Google','Pencarian produk',245000,1.0),('Meta','Katalog dinamis',232000,1.0),('Meta','Video diskon',165000,.8),('TikTok','Video pendek',210000,.9),('TikTok','Siaran langsung',120000,.7),('Influencer','Ulasan rumah tangga',190000,.35),('Email','Buletin mingguan',60000,.28)]
SIFAT = {'Pencarian merek':(1500,.052,.080),'Pencarian produk':(2600,.031,.034),'Katalog dinamis':(1850,.017,.026),'Video diskon':(1250,.013,.017),'Video pendek':(640,.019,.0082),'Siaran langsung':(900,.026,.0150),'Ulasan rumah tangga':(1100,.021,.0120),'Buletin mingguan':(260,.060,.021)}  # biaya per klik, klik per tayang, pesanan per klik
def iklan():
    L = []
    for kanal, nama, anggaran, aktif in KAMPANYE:
        cpc, ctr, cvr = SIFAT[nama]
        for i, h in enumerate(HARI):
            if nama == 'Buletin mingguan' and h.dayofweek != 1: continue
            if nama == 'Siaran langsung' and h < pd.Timestamp('2025-07-01'): continue
            if nama == 'Ulasan rumah tangga' and h.dayofweek not in (3,5): continue
            besar = (1 + .55*i/N) * (1 + .28*(W[i]-1)) * R.normal(1, .08)
            biaya = anggaran*besar; harga_klik = cpc*(1+.22*i/N)*R.normal(1,.06); klik = biaya/harga_klik; konv = cvr*(1 + .10*(W[i]-1))
            if nama == 'Video pendek' and h.year == 2026: konv *= .72                       # makin jenuh
            pes = R.poisson(max(klik*konv, 0))
            if nama == 'Katalog dinamis' and pd.Timestamp('2026-05-04') <= h <= pd.Timestamp('2026-05-17'):
                klik *= R.uniform(4.5, 6.5); biaya *= 1.9                                    # klik kosong
            klik = int(round(klik)); tayang = int(round(klik/(ctr*R.normal(1,.07)))); nilai = R.normal(165000, 9000) * (1.12 if kanal in ('Google','Email') else 1.0)
            L.append((str(h.date()), kanal, nama, int(round(biaya/1000)*1000), tayang, klik, int(pes), int(round(pes*nilai/1000)*1000)))
    return pd.DataFrame(L, columns=['tanggal','kanal','kampanye','biaya','tayang','klik','pesanan','pendapatan']).sort_values(['tanggal','kanal','kampanye']).reset_index(drop=True)

def sesi(n=60000):
    d = pd.date_range('2026-10-01', '2026-11-30'); w = W[[HARI.get_loc(x) for x in d]]**.6; w = w/w.sum()
    t = np.sort(R.choice(len(d), n, p=w)); alat = R.choice(['HP','Laptop'], n, p=[.74,.26]); sumber = R.choice(['Google','Meta','TikTok','Influencer','Langsung','Email'], n, p=[.25,.22,.25,.06,.19,.03])
    uji = t < 28; varian = np.where(uji, R.choice(['A','B'], n), None)
    lihat = R.random(n) < np.where(alat=='HP', .69, .75)
    ker = lihat & (R.random(n) < np.where(np.isin(sumber, ['TikTok','Influencer']), .19, .31))
    cek = ker & (R.random(n) < np.where(alat=='HP', .56, .66))
    pb = np.where(alat=='HP', .50, .67) + np.where((varian=='B') & (alat=='HP'), .115, 0) - np.where((varian=='B') & (alat=='Laptop'), .02, 0)
    bay = cek & (R.random(n) < pb)
    return pd.DataFrame(dict(sesi_id=np.arange(1,n+1), tanggal=d[t].strftime('%Y-%m-%d'), perangkat=alat, sumber=sumber, varian=varian, lihat_produk=lihat.astype(int), keranjang=ker.astype(int), checkout=cek.astype(int), bayar=bay.astype(int)))

def simpan(T):
    f = A/'latihan/toko-online.db'; f.unlink(missing_ok=True); c = sqlite3.connect(f); c.execute('PRAGMA page_size=4096')
    c.executescript("""
CREATE TABLE kota (kota TEXT PRIMARY KEY, provinsi TEXT NOT NULL, wilayah TEXT NOT NULL) WITHOUT ROWID;
CREATE TABLE pelanggan (pelanggan_id INTEGER PRIMARY KEY, nama TEXT, gender TEXT, tahun_lahir INTEGER, kota TEXT REFERENCES kota(kota), tgl_daftar TEXT, sumber_daftar TEXT, kode_promo TEXT);
CREATE TABLE produk (produk_id INTEGER PRIMARY KEY, nama TEXT, kategori TEXT, merek TEXT, harga_modal INTEGER, harga_jual INTEGER);
CREATE TABLE pesanan (pesanan_id INTEGER PRIMARY KEY, pelanggan_id INTEGER REFERENCES pelanggan(pelanggan_id), waktu TEXT, kanal TEXT, metode_bayar TEXT, status TEXT, ongkir INTEGER);
CREATE TABLE item_pesanan (pesanan_id INTEGER REFERENCES pesanan(pesanan_id), produk_id INTEGER REFERENCES produk(produk_id), jumlah INTEGER, harga_satuan INTEGER, diskon_persen INTEGER, PRIMARY KEY (pesanan_id, produk_id)) WITHOUT ROWID;
CREATE TABLE iklan_harian (tanggal TEXT, kanal TEXT, kampanye TEXT, biaya INTEGER, tayang INTEGER, klik INTEGER, pesanan INTEGER, pendapatan INTEGER);
CREATE TABLE sesi (sesi_id INTEGER PRIMARY KEY, tanggal TEXT, perangkat TEXT, sumber TEXT, varian TEXT, lihat_produk INTEGER, keranjang INTEGER, checkout INTEGER, bayar INTEGER);
CREATE INDEX ix_pesanan_pelanggan ON pesanan(pelanggan_id);""")
    for n, d in T.items(): d.to_sql(n, c, if_exists='append', index=False)
    c.commit(); c.execute('VACUUM'); c.close(); return f

BULAN = 'Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember'.split()
def mentah(T):
    """CSV yang kotor tapi bisa dipulihkan persis. Tiap jenis kotoran punya aturan yang bisa ditemukan dari datanya sendiri."""
    r = np.random.default_rng(77); P, O, I = T['pelanggan'].copy(), T['pesanan'].copy(), T['item_pesanan'].copy()
    def tgl(s):   # tiga gaya tulis, tanggalnya tetap bisa dibaca tanpa menebak
        x = pd.to_datetime(s); g = r.choice(3, len(x), p=[.62,.25,.13]); jam = x.dt.strftime(' %H:%M') if ':' in str(s.iloc[0]) else ''
        a = x.dt.strftime('%Y-%m-%d') + jam; b = x.dt.strftime('%d/%m/%Y') + jam; c = x.dt.day.astype(str) + ' ' + x.dt.month.map(lambda m: BULAN[m-1]) + ' ' + x.dt.year.astype(str) + jam
        return np.where(g==0, a, np.where(g==1, b, c))
    ejaan = {'Jakarta':['Jakarta','JAKARTA','DKI Jakarta','jakarta '],'Bandung':['Bandung','bandung','Bdg'],'Bekasi':['Bekasi','BEKASI',' Bekasi'],'Karawang':['Karawang','karawang','Krawang'],'Semarang':['Semarang','semarang'],'Yogyakarta':['Yogyakarta','Jogja','YOGYAKARTA','Yogya'],'Surabaya':['Surabaya','surabaya','Sby'],'Medan':['Medan','MEDAN '],'Palembang':['Palembang','palembang'],'Balikpapan':['Balikpapan','Balik Papan'],'Makassar':['Makassar','Makasar','makassar'],'Denpasar':['Denpasar','denpasar']}
    P['kota'] = [k if r.random() < .8 else r.choice(ejaan[k]) for k in P.kota]
    P['nama'] = [n if (u:=r.random()) < .86 else n.upper() if u < .92 else '  '+n if u < .96 else n+' ' for n in P.nama]
    P['gender'] = [g if (u:=r.random()) < .9 else {'P':'Perempuan','L':'Laki-laki'}[g] if u < .97 else {'P':'p','L':'l'}[g] for g in P.gender]
    P['tgl_daftar'] = tgl(P.tgl_daftar); P['kode_promo'] = P.kode_promo.fillna('')
    ganda = P.sample(190, random_state=5); P = pd.concat([P, ganda]).sample(frac=1, random_state=6)
    O['waktu'] = tgl(O.waktu); O['status'] = [s if (u:=r.random()) < .88 else s.upper() if u < .94 else s.lower()+' ' for s in O.status]
    O['metode_bayar'] = [m if r.random() < .9 else {'COD':'Bayar di tempat','Dompet digital':'E-wallet','Transfer bank':'Transfer','Kartu kredit':'Kartu Kredit'}[m] for m in O.metode_bayar]
    O['ongkir'] = ['Rp '+f'{x:,}'.replace(',','.') if r.random() < .08 else str(x) for x in O.ongkir]
    tes = pd.DataFrame(dict(pesanan_id=np.arange(900001,900038), pelanggan_id=0, waktu=r.choice(O.waktu.to_numpy(), 37), kanal='Situs web', metode_bayar='Transfer bank', status='TES', ongkir='0'))
    O = pd.concat([O, O.sample(610, random_state=8), tes]).sample(frac=1, random_state=9)
    salah = r.choice(len(I), 140, replace=False); h = I.harga_satuan.to_numpy().copy(); h[salah] *= 10; I['harga_satuan'] = h   # nol kelebihan satu
    ti = pd.DataFrame(dict(pesanan_id=tes.pesanan_id, produk_id=1, jumlah=1, harga_satuan=1, diskon_persen=0)); I = pd.concat([I, ti])
    f = A/'latihan/toko-online-mentah.zip'; f.unlink(missing_ok=True)
    baca = """TOKO MAJU ONLINE (perusahaan FIKTIF), data mentah 1 Januari 2025 - 30 November 2026

Semua nama dan angka dibuat komputer. Anggap hari ini 1 Desember 2026.

pelanggan.csv   satu baris = satu pelanggan
pesanan.csv     satu baris = satu pesanan
item.csv        satu baris = satu produk di dalam satu pesanan
produk.csv      daftar produk, sudah rapi
iklan.csv       pengeluaran dan hasil iklan per hari, sudah rapi
sesi.csv        kunjungan ke toko, Oktober - November 2026, sudah rapi

Tiga file pertama langsung dari sistem, belum dibersihkan siapa pun.
Pemisah kolomnya titik koma. Nilai penjualan = jumlah x harga_satuan x (1 - diskon_persen/100).
"""
    with zipfile.ZipFile(f, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        def tulis(n, isi):
            i = zipfile.ZipInfo(n, (2026,12,1,8,0,0)); i.compress_type = zipfile.ZIP_DEFLATED; z.writestr(i, isi)
        tulis('BACA-DULU.txt', baca)
        for n, d in {'pelanggan.csv':P,'pesanan.csv':O,'item.csv':I,'produk.csv':T['produk'],'iklan.csv':T['iklan_harian'],'sesi.csv':T['sesi']}.items(): tulis(n, d.to_csv(index=False, sep=';', lineterminator='\n').encode('utf-8-sig'))
    return f

def untuk_powerbi():
    """Tujuh CSV yang sudah bersih, diambil dari toko-online.db. Power BI Desktop tidak membuka file .db secara langsung."""
    c = sqlite3.connect(f'file:{A}/latihan/toko-online.db?mode=ro', uri=True); f = A/'latihan/toko-powerbi.zip'; f.unlink(missing_ok=True)
    baca = """TOKO MAJU ONLINE (perusahaan FIKTIF), data bersih 1 Januari 2025 - 30 November 2026

Dipakai di jalur Power BI. Semua nama dan angka dibuat komputer. Anggap hari ini 1 Desember 2026.
Pemisah kolom koma, tanggal berformat tahun-bulan-hari, huruf UTF-8.

pesanan.csv        satu baris = satu pesanan
item_pesanan.csv   satu baris = satu produk di dalam satu pesanan
produk.csv         daftar produk
pelanggan.csv      satu baris = satu pelanggan
kota.csv           12 kota beserta wilayahnya
iklan_harian.csv   satu baris = satu kampanye per hari
sesi.csv           kunjungan ke toko, Oktober - November 2026

Nilai penjualan = jumlah x harga_satuan x (1 - diskon_persen/100), hanya pesanan berstatus Selesai, tanpa ongkir.
"""
    with zipfile.ZipFile(f, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        def tulis(n, isi): i = zipfile.ZipInfo(n, (2026,12,1,8,0,0)); i.compress_type = zipfile.ZIP_DEFLATED; z.writestr(i, isi)
        tulis('BACA-DULU.txt', baca)
        for n in ('pesanan','item_pesanan','produk','pelanggan','kota','iklan_harian','sesi'): tulis(n+'.csv', pd.read_sql(f'select * from {n}', c).to_csv(index=False, lineterminator='\n').encode('utf-8'))
    return f

def buat():
    P, hari = pelanggan(); o = lengkapi(pesanan(P, hari), P); I = item(o)
    T = dict(kota=pd.DataFrame([k[:3] for k in KOTA], columns=['kota','provinsi','wilayah']), pelanggan=P,
             produk=pd.DataFrame([(i+1,)+p[:5] for i,p in enumerate(PRODUK)], columns=['produk_id','nama','kategori','merek','harga_modal','harga_jual']),
             pesanan=o[['pesanan_id','pelanggan_id','waktu','kanal','metode_bayar','status','ongkir']], item_pesanan=I, iklan_harian=iklan(), sesi=sesi())
    for n, d in T.items(): print(n, len(d))
    for f in (simpan(T), mentah(T), untuk_powerbi()): print(f.name, round(f.stat().st_size/1e6, 2), 'MB')

if __name__ == '__main__': buat() if 'powerbi' not in __import__('sys').argv else print(untuk_powerbi())
