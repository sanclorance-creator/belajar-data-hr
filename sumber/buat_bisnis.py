"""latihan/latihan-bisnis.xlsx: data untuk petak Marketing, Sales, dan Keuangan.

Penjualan online, modal, dan iklannya dihitung dari toko-online.db, jadi cocok dengan proyek dan Power BI.
Sisanya (divisi grosir, tim penjualan, pipeline, biaya kantor, neraca) dibuat dengan acak yang terkunci. Neracanya seimbang karena kasnya diturunkan dari arus kas."""
import sqlite3, pathlib, hashlib, json
import numpy as np, pandas as pd
A = pathlib.Path(__file__).resolve().parent.parent; F = A/'latihan/latihan-bisnis.xlsx'; CAP = A/'sumber/bisnis.sha'
BLN = [str(p) for p in pd.period_range('2025-01', '2026-11', freq='M')]
HARI = pd.Timestamp('2026-11-30')
TIM = [('Ayu Lestari','Jawa Barat'),('Bayu Saputra','DKI Jakarta'),('Citra Wulandari','Jawa Timur'),('Dimas Pratama','Jawa Tengah'),('Eka Putri','DKI Jakarta'),('Fajar Nugroho','Sumatera Utara'),('Gita Anjani','Bali'),('Hendra Wijaya','Sulawesi Selatan'),('Intan Permata','Kalimantan Timur'),('Joko Susanto','Jawa Barat')]
KLIEN = ['Toko Sinar Abadi','CV Mitra Rumah','Hotel Puri Asri','Warung Berkah','PT Karya Boga','Koperasi Sejahtera','Toko Maju Jaya','Restoran Selera','CV Dapur Kita','Kafe Teras','Hotel Melati','PT Graha Interior','Toko Perabot Indah','Katering Bunda','CV Sumber Rezeki','Kos Harmoni','PT Nusa Ritel','Toko Cahaya','Rumah Makan Sari','Apartemen Vista','CV Anugerah','Toko Lancar','PT Mega Boga','Sekolah Cendekia','Klinik Sehat','Toko Harapan','CV Bintang Timur','Hotel Kencana','Kafe Senja','PT Andalan Prima']

def tabel():
    c = sqlite3.connect(f'file:{A}/latihan/toko-online.db?mode=ro', uri=True); q = lambda s: pd.read_sql(s, c); r = np.random.default_rng(20261)
    on = q("select substr(p.waktu,1,7) bulan, sum(i.jumlah*i.harga_satuan*(1-i.diskon_persen/100.0)) jual, sum(i.jumlah*r.harga_modal) modal from pesanan p join item_pesanan i using(pesanan_id) join produk r using(produk_id) where status='Selesai' group by 1").set_index('bulan')
    ik = q("select substr(tanggal,1,7) Bulan, kanal Kanal, kampanye Kampanye, sum(biaya) Biaya, sum(tayang) Tayang, sum(klik) Klik, sum(pesanan) Pesanan, sum(pendapatan) Pendapatan from iklan_harian group by 1,2,3")
    # ---------- grosir: faktur per bulan, target, pembayaran
    n = len(BLN); G = np.where(np.arange(n) < 3, 0, 62e6 + 9.2e6*np.arange(n)) * (1 + r.normal(0, .07, n)); G[14] *= 1.12; G[20] *= .84; G[21] *= .9
    kuat = np.array([1.55, 1.30, 1.18, .92, 1.05, .80, .72, .62, .70, .96]); mulai = np.array([3, 3, 3, 3, 6, 6, 9, 9, 12, 17]); fk = []; no = 1001
    for b in range(3, n):
        ada = [i for i in range(10) if mulai[i] <= b]; w = kuat[ada]*np.array([.45 if b-mulai[i] < 3 else 1 for i in ada])*r.uniform(.75, 1.25, len(ada)); w /= w.sum(); awal = pd.Timestamp(BLN[b]+'-01')
        for i, p in zip(ada, w):
            k = int(r.integers(1, 4)) if p*G[b] > 2.2e7 else int(r.integers(1, 3)); bag = r.dirichlet(np.ones(k)*3)*p*G[b]
            for x in bag:
                kl = KLIEN[int((i*3 + r.integers(0, 5)) % 30)]; tgl = awal + pd.Timedelta(days=int(r.integers(0, awal.days_in_month))); tempo = 45 if kl in ('PT Nusa Ritel','PT Mega Boga','Hotel Kencana') else 30
                telat = r.choice([int(r.integers(-12, 1)), int(r.integers(1, 16)), int(r.integers(16, 50)), int(r.integers(50, 130))], p=[.52, .27, .15, .06])
                if kl == 'PT Nusa Ritel' and b >= 18: telat = 140
                byr = tgl + pd.Timedelta(days=tempo+int(telat)); fk.append((f'F{no}', tgl, kl, TIM[i][0], round(x, -4), tempo, tgl+pd.Timedelta(days=tempo), byr if byr <= HARI else pd.NaT)); no += 1
    fk = pd.DataFrame(fk, columns=['Faktur','Tanggal','Klien','Sales','Nilai','Tempo_Hari','Jatuh_Tempo','Dibayar']); fk = fk.sort_values(['Tanggal','Faktur']).reset_index(drop=True); fk['Faktur'] = [f'F{1001+i}' for i in range(len(fk))]
    gr = fk.groupby(fk.Tanggal.dt.strftime('%Y-%m')).Nilai.sum().reindex(BLN, fill_value=0.)
    piutang = pd.Series({b: fk[(fk.Tanggal <= (e := pd.Period(b).end_time)) & (fk.Dibayar.isna() | (fk.Dibayar > e))].Nilai.sum() for b in BLN})
    B26 = BLN[12:]; ts = []
    for i, (s, w) in enumerate(TIM):
        for b in B26:
            if mulai[i] > BLN.index(b): continue
            jad = fk[(fk.Sales == s) & (fk.Tanggal.dt.strftime('%Y-%m') == b)].Nilai.sum(); rata = gr[B26].mean()/9.2
            t = rata*{0:1.35,1:1.25,2:1.05,3:1.,4:1.,5:.8,6:.8,7:.8,8:.75,9:.9}[i]*(.5 if BLN.index(b)-mulai[i] < 3 else 1)*(1+.012*B26.index(b)); ts.append((s, w, b, round(t, -6), jad))
    ts = pd.DataFrame(ts, columns=['Sales','Wilayah','Bulan','Target','Realisasi'])
    # ---------- pipeline
    TH = ['Kontak awal','Kebutuhan','Penawaran','Negosiasi']; lanjut = {'Kontak awal':.68, 'Kebutuhan':.62, 'Penawaran':.55, 'Negosiasi':.66}; hari = {'Kontak awal':(3,14), 'Kebutuhan':(5,18), 'Penawaran':(7,30), 'Negosiasi':(4,21)}
    pl = []; SB = ['Rujukan','Pameran','Telepon','Situs web']
    for i in range(420):
        t0 = pd.Timestamp('2026-01-02') + pd.Timedelta(days=int(r.integers(0, 330))); s = int(r.choice(10, p=kuat/kuat.sum())); sb = r.choice(SB, p=[.24,.18,.33,.25]); nilai = round(float(np.exp(r.normal(17.0, .62))), -5); t = t0; st = 'Terbuka'; th = TH[0]; al = ''
        for j, h in enumerate(TH):
            th = h; lo, hi = hari[h]; d = int(r.integers(lo, hi+1)*(1.7 if h == 'Penawaran' and nilai > 4e7 else 1)); sel = t + pd.Timedelta(days=d); p = lanjut[h] + {'Rujukan':.12,'Pameran':.0,'Telepon':-.09,'Situs web':.02}[sb] + (.05 if s in (0,1,2) else 0)
            if sel > HARI: break
            t = sel
            if r.random() > p: st = 'Kalah'; al = str(r.choice(['Harga','Pilih pesaing','Tidak ada kabar','Anggaran dipotong'], p=[.34,.2,.32,.14])); break
            if j == 3: st = 'Menang'
        pl.append((t0, KLIEN[int(r.integers(0, 30))] if r.random() < .35 else f'Calon klien {i+1:03d}', TIM[s][0], sb, nilai, th, st, t if st != 'Terbuka' else pd.NaT, t, al))
    pl = pd.DataFrame(pl, columns=['Masuk','Klien','Sales','Sumber','Nilai','Tahap_Terakhir','Status','Ditutup','Pindah_Tahap','Alasan_Kalah']).sort_values('Masuk').reset_index(drop=True); pl.insert(0, 'Peluang', [f'P{i+1:03d}' for i in range(len(pl))])
    # ---------- laba rugi
    i26 = lambda b, x: b >= x; L = {}
    for k, b in enumerate(BLN):
        o, h = on.jual[b], on.modal[b]; g = gr[b]; hg = g*(.775 + .02*np.sin(k)); gaji = 5.0e7 + 1.1e6*k if b < '2026-01' else 8.6e7 if b < '2026-07' else 1.06e8
        v = {'Penjualan online':o, 'Penjualan grosir':g, 'Modal barang online':h, 'Modal barang grosir':hg, 'Iklan':ik[ik.Bulan == b].Biaya.sum(), 'Gaji':gaji, 'Sewa gudang':1.6e7 if b < '2026-05' else 2.7e7,
             'Ongkir ditanggung':o*(.028 if b < '2026-07' else .056), 'Biaya pembayaran dan marketplace':o*.041, 'Perangkat lunak':3.8e6 if b < '2026-01' else 5.6e6, 'Biaya kantor lain':r.uniform(4.5e6, 8.5e6), 'Penyusutan':4.5e6 if b < '2026-05' else 9.0e6}
        v = {a: round(float(x), -3) for a, x in v.items()}; L[b] = v
    lr = pd.DataFrame(L); pinjam = {b: max(0, 3e8 - 1e7*(BLN.index(b)-BLN.index('2026-05'))) if b >= '2026-05' else 0 for b in BLN}
    lr.loc['Bunga pinjaman'] = [round(pinjam[b]*.11/12, -3) for b in BLN]
    lr.loc['Penjualan'] = lr.loc['Penjualan online'] + lr.loc['Penjualan grosir']; lr.loc['Modal barang'] = lr.loc['Modal barang online'] + lr.loc['Modal barang grosir']; lr.loc['Laba kotor'] = lr.loc['Penjualan'] - lr.loc['Modal barang']
    OP = ['Iklan','Gaji','Sewa gudang','Ongkir ditanggung','Biaya pembayaran dan marketplace','Perangkat lunak','Biaya kantor lain','Penyusutan']
    lr.loc['Biaya operasional'] = lr.loc[OP].sum(); lr.loc['Laba usaha'] = lr.loc['Laba kotor'] - lr.loc['Biaya operasional']; sb_ = lr.loc['Laba usaha'] - lr.loc['Bunga pinjaman']; lr.loc['Pajak penghasilan'] = (sb_.clip(lower=0)*.11).round(-3); lr.loc['Laba bersih'] = sb_ - lr.loc['Pajak penghasilan']
    lr = lr.loc[['Penjualan online','Penjualan grosir','Penjualan','Modal barang online','Modal barang grosir','Modal barang','Laba kotor']+OP+['Biaya operasional','Laba usaha','Bunga pinjaman','Pajak penghasilan','Laba bersih']]
    # ---------- anggaran 2026: disusun Desember 2025, sebelum gudang baru dan program gratis ongkir
    dasar = lr[BLN[9:12]].mean(axis=1); ag = pd.DataFrame(index=['Penjualan online','Penjualan grosir','Modal barang online','Modal barang grosir']+OP, columns=B26, dtype=float); mus = [.96,.97,1.28,.99,1.0,1.0,1.01,1.02,1.04,1.06,1.12]
    for k, b in enumerate(B26):
        o = dasar['Penjualan online']*1.06*(1+.012*k)*mus[k]; g = dasar['Penjualan grosir']*(1.10+.045*k)
        x = {'Penjualan online':o,'Penjualan grosir':g,'Modal barang online':o*.60,'Modal barang grosir':g*.77,'Iklan':o*.092,'Gaji':8.6e7 if k < 6 else 9.4e7,'Sewa gudang':1.6e7,'Ongkir ditanggung':o*.028,'Biaya pembayaran dan marketplace':o*.041,'Perangkat lunak':5.0e6,'Biaya kantor lain':6.5e6,'Penyusutan':4.5e6}
        for a, y in x.items(): ag.loc[a, b] = round(y, -5)
    ag.loc['Penjualan'] = ag.loc['Penjualan online'] + ag.loc['Penjualan grosir']; ag.loc['Modal barang'] = ag.loc['Modal barang online'] + ag.loc['Modal barang grosir']; ag.loc['Laba kotor'] = ag.loc['Penjualan'] - ag.loc['Modal barang']; ag.loc['Biaya operasional'] = ag.loc[OP].sum(); ag.loc['Laba usaha'] = ag.loc['Laba kotor'] - ag.loc['Biaya operasional']
    ag = ag.loc[[a for a in lr.index if a in ag.index]]
    kt = q("select r.kategori Kategori, sum(i.jumlah) Unit, sum(i.jumlah*i.harga_satuan*(1-i.diskon_persen/100.0)) Jual from pesanan p join item_pesanan i using(pesanan_id) join produk r using(produk_id) where status='Selesai' and p.waktu>='2026-07-01' and p.waktu<'2026-10-01' group by 1"); mh = [1.04, .97, 1.09, .95, 1.02, 1.05]; mv = [.93, 1.12, 1.18, .90, 1.0, 1.07]
    kt['Unit_Anggaran'] = (kt.Unit*mv).round(-1).astype(int); kt['Harga_Anggaran'] = (kt.Jual/kt.Unit*mh).round(-3).astype(int); kt['Harga_Realisasi'] = (kt.Jual/kt.Unit).round(0).astype(int)
    tj = ag.loc['Penjualan online', ['2026-07','2026-08','2026-09']].sum(); kt['Unit_Anggaran'] = (kt.Unit_Anggaran*tj/(kt.Unit_Anggaran*kt.Harga_Anggaran).sum()).round(-1).astype(int)   # jumlahnya disamakan dengan sheet Anggaran
    i = kt.index[kt.Harga_Anggaran.argmin()]; kt.loc[i, 'Unit_Anggaran'] += int(round((tj-(kt.Unit_Anggaran*kt.Harga_Anggaran).sum())/kt.Harga_Anggaran[i])); kt = kt.rename(columns={'Unit':'Unit_Realisasi'})[['Kategori','Unit_Anggaran','Harga_Anggaran','Unit_Realisasi','Harga_Realisasi']]
    # ---------- neraca dan arus kas
    s = dict(kas=4.6e8, pt=0., ps=1.5e8, at=1.5e8, ut=9.0e7, bk=0., md=6.7e8, ld=0.); N = {}; K = {}
    for k, b in enumerate(BLN):
        v = lr[b]; hpp = v['Modal barang']; ps = round(hpp*(1.05 if b < '2026-04' else 1.05+.09*(BLN.index(b)-14)), -5); beli = hpp + ps - s['ps']; ut = round(beli*.48, -5); cap = 1.9e8 if b == '2026-05' else 0.; bk = float(pinjam[b]); pt = piutang[b]
        kk = {'Laba bersih':v['Laba bersih'],'Penyusutan':v['Penyusutan'],'Kenaikan piutang':-(pt-s['pt']),'Kenaikan persediaan':-(ps-s['ps']),'Kenaikan utang usaha':ut-s['ut']}; kk['Kas dari operasi'] = sum(kk.values()); kk['Pembelian aset'] = -cap; kk['Pinjaman bank'] = bk-s['bk']; kk['Perubahan kas'] = kk['Kas dari operasi']-cap+kk['Pinjaman bank']; kk['Kas awal'] = s['kas']; kk['Kas akhir'] = s['kas']+kk['Perubahan kas']; K[b] = kk
        s = dict(kas=kk['Kas akhir'], pt=pt, ps=ps, at=s['at']+cap-v['Penyusutan'], ut=ut, bk=bk, md=s['md'], ld=s['ld']+v['Laba bersih'])
        N[b] = {'Kas':s['kas'],'Piutang grosir':pt,'Persediaan':ps,'Aset tetap':s['at'],'Total aset':s['kas']+pt+ps+s['at'],'Utang usaha':ut,'Pinjaman bank':bk,'Modal pemilik':s['md'],'Laba ditahan':s['ld'],'Total utang dan modal':ut+bk+s['md']+s['ld']}
    nr, ak = pd.DataFrame(N), pd.DataFrame(K); assert (nr.loc['Total aset']-nr.loc['Total utang dan modal']).abs().max() < 1
    # ---------- dari toko
    pj = q("select substr(p.waktu,1,7) Bulan, r.kategori Kategori, k.wilayah Wilayah, count(distinct p.pesanan_id) Pesanan, sum(i.jumlah) Unit, sum(i.jumlah*i.harga_satuan*(1-i.diskon_persen/100.0)) Penjualan, sum(i.jumlah*r.harga_modal) Modal from pesanan p join item_pesanan i using(pesanan_id) join produk r using(produk_id) join pelanggan l using(pelanggan_id) join kota k using(kota) where status='Selesai' group by 1,2,3")
    pr = q("select r.nama Produk, r.kategori Kategori, sum(case when status='Selesai' then i.jumlah else 0 end) Terjual, sum(case when status='Selesai' then i.jumlah*i.harga_satuan*(1-i.diskon_persen/100.0) else 0 end) Penjualan, sum(case when status='Selesai' then i.jumlah*r.harga_modal else 0 end) Modal, sum(case when status='Dikembalikan' then i.jumlah else 0 end) Diretur from pesanan p join item_pesanan i using(pesanan_id) join produk r using(produk_id) where p.waktu>='2026-01-01' group by r.produk_id order by r.produk_id")
    pg = q("select l.pelanggan_id Pelanggan, l.tgl_daftar Daftar, l.sumber_daftar Sumber, l.kota Kota, min(date(p.waktu)) Beli_Pertama, max(date(p.waktu)) Beli_Terakhir, count(distinct p.pesanan_id) Pesanan, sum(i.jumlah*i.harga_satuan*(1-i.diskon_persen/100.0)) Belanja, coalesce(l.kode_promo,'Tanpa promo') Promo from pelanggan l join pesanan p using(pelanggan_id) join item_pesanan i using(pesanan_id) where status='Selesai' group by 1").sample(2000, random_state=7).sort_values('Pelanggan').reset_index(drop=True)
    for d, k in ((pj, ['Penjualan','Modal']), (pr, ['Penjualan','Modal']), (pg, ['Belanja']), (ik, ['Biaya','Pendapatan'])):
        for a in k: d[a] = d[a].round(0).astype(int)
    for a in ('Daftar','Beli_Pertama','Beli_Terakhir'): pg[a] = pd.to_datetime(pg[a].str[:10])
    it = q("select substr(p.waktu,1,7) Bulan, p.pesanan_id, p.pelanggan_id, p.waktu, p.status, sum(i.jumlah) unit, sum(i.jumlah*i.harga_satuan) kotor, sum(i.jumlah*i.harga_satuan*(1-i.diskon_persen/100.0)) nilai from pesanan p join item_pesanan i using(pesanan_id) group by p.pesanan_id order by p.waktu, p.pesanan_id")
    sl = it[it.status=='Selesai']; ba = sl[~sl.pelanggan_id.duplicated()]; m = lambda d, k: d.groupby('Bulan')[k].sum()
    bu = pd.DataFrame({'Jumlah_Hari':[pd.Period(b).days_in_month for b in BLN]}, index=pd.Index(BLN, name='Bulan')); bu['Pesanan'] = sl.groupby('Bulan').size(); bu['Barang'] = m(sl,'unit'); bu['Kotor'] = m(it,'kotor'); bu['Diskon'] = m(it.assign(d=it.kotor-it.nilai),'d'); bu['Dibatalkan'] = m(it[it.status=='Dibatalkan'],'nilai'); bu['Dikembalikan'] = m(it[it.status=='Dikembalikan'],'nilai'); bu['Bersih'] = m(sl,'nilai'); bu['Pembeli_Baru'] = ba.groupby('Bulan').size(); bu['Bersih_Pembeli_Baru'] = m(ba,'nilai')
    for a in ('Kotor','Diskon','Dibatalkan','Dikembalikan','Bersih_Pembeli_Baru'): bu[a] = bu[a].round(0).astype(int)
    bu['Bersih'] = bu.Kotor-bu.Diskon-bu.Dibatalkan-bu.Dikembalikan; bu = bu.reset_index()
    lebar = lambda d, nm: d.round(0).astype(int).rename_axis(nm).reset_index()
    return {'Iklan':ik, 'Pelanggan':pg, 'Bulanan':bu, 'Penjualan':pj, 'Produk':pr, 'Tim_Sales':ts, 'Pipeline':pl, 'Faktur':fk, 'Laba_Rugi':lebar(lr,'Akun'), 'Anggaran':lebar(ag,'Akun'), 'Anggaran_Kategori':kt, 'Neraca':lebar(nr,'Akun'), 'Arus_Kas':lebar(ak,'Akun')}

BACA = [('Iklan','satu baris satu kampanye per bulan'),('Pelanggan','2.000 pelanggan acak dari toko online, sampai 30 November 2026'),('Bulanan','penjualan online per bulan, dari kotor sampai bersih, dan porsi pembeli baru'),('Penjualan','penjualan online per bulan, kategori, dan wilayah. Hanya pesanan Selesai. Jangan menjumlahkan kolom Pesanan antarkategori, karena satu pesanan bisa berisi beberapa kategori'),('Produk','48 produk, Januari sampai November 2026'),('Tim_Sales','target dan realisasi sepuluh tenaga penjual grosir, 2026'),('Pipeline','420 peluang penjualan grosir yang masuk tahun 2026'),('Faktur','semua tagihan grosir. Dibayar kosong berarti belum lunas'),('Laba_Rugi','dalam rupiah, Januari 2025 sampai November 2026'),('Anggaran','anggaran 2026, disusun Desember 2025'),('Anggaran_Kategori','anggaran dan realisasi penjualan online triwulan 3 2026'),('Neraca','posisi akhir tiap bulan'),('Arus_Kas','metode tidak langsung')]
def buat():
    T = tabel(); cap = hashlib.sha256(''.join(k+d.to_csv(index=False) for k, d in T.items()).encode()+pathlib.Path(__file__).read_bytes()).hexdigest()
    if F.exists() and CAP.exists() and CAP.read_text() == cap: return
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter as hr_
    wb = Workbook(); w = wb.active; w.title = 'Baca dulu'; w.append(['Toko Maju Online: data latihan bisnis']); w.append(['Semua nama, perusahaan, dan angkanya fiktif. Anggap hari ini 1 Desember 2026.']); w.append([]); w.append(['Sheet','Isinya'])
    for x in BACA: w.append(list(x))
    w['A1'].font = Font(bold=True, size=14); w['A4'].font = w['B4'].font = Font(bold=True); w.column_dimensions['A'].width = 22; w.column_dimensions['B'].width = 90
    tebal = {'Penjualan','Modal barang','Laba kotor','Biaya operasional','Laba usaha','Laba bersih','Total aset','Total utang dan modal','Kas dari operasi','Perubahan kas','Kas akhir'}
    for n, d in T.items():
        s = wb.create_sheet(n); s.append(list(d.columns)); s.freeze_panes = 'B2'
        for b in d.itertuples(index=False): s.append([None if pd.isna(x) else x.to_pydatetime() if isinstance(x, pd.Timestamp) else x.item() if hasattr(x, 'item') else x for x in b])
        for i, k in enumerate(d.columns, 1):
            c = s.cell(1, i); c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='2F4A43'); c.alignment = Alignment(vertical='center')
            tg = pd.api.types.is_datetime64_any_dtype(d[k]); ag = pd.api.types.is_numeric_dtype(d[k]); s.column_dimensions[hr_(i)].width = 34 if k == 'Akun' else 12 if tg else 15 if ag else min(32, max(10, int(d[k].astype(str).str.len().max())+2))
            if tg or (ag and k not in ('Pelanggan','Tempo_Hari')):
                for r_ in range(2, len(d)+2): s.cell(r_, i).number_format = 'dd/mm/yyyy' if tg else '#,##0'
        if 'Akun' in d.columns:
            for r_, a in enumerate(d.Akun, 2):
                if a in tebal:
                    for i in range(1, len(d.columns)+1): s.cell(r_, i).font = Font(bold=True)
    wb.save(F); CAP.write_text(cap)
if __name__ == '__main__':
    T = tabel(); pd.set_option('display.width', 250); pd.set_option('display.max_columns', 40)
    for n, d in T.items(): print(n, d.shape)
    k = ['Akun','2025-03','2025-11','2025-12','2026-03','2026-05','2026-06','2026-07','2026-09','2026-10','2026-11']
    for n in ('Laba_Rugi','Neraca','Arus_Kas'): x = T[n][k].set_index('Akun')/1e6; print(x.round(1))
    print(T['Pipeline'].Status.value_counts(), T['Tim_Sales'].groupby('Sales')[['Target','Realisasi']].sum().eval('p=Realisasi/Target')); print(T['Faktur'].tail(3)); print(T['Anggaran_Kategori'])
    buat(); print(F.stat().st_size)
