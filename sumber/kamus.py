"""Halaman Dataset: konteks, kamus kolom, dan pertanyaan tiap file latihan. Jenis dan contoh nilainya dibaca langsung dari filenya."""
import html, pathlib, sqlite3
import pandas as pd
A = pathlib.Path(__file__).resolve().parent.parent; E = lambda t: html.escape(str(t), quote=True)
# id, judul, file, bidang, tingkat, konteks, [(tabel, isi, {kolom: arti})], [pertanyaan], ada di situs jualan?
D = [
 ('karyawan', 'Karyawan PT Kantor Maju Bersama', 'latihan/latihan-people-analytics.xlsx', 'HR', 'Mudah', 'Perusahaan menengah dengan enam departemen. Turnover-nya naik, dan direksi ingin tahu kenapa.',
  [('Karyawan', 'satu baris satu orang, termasuk yang sudah keluar', {}), ('Rekrutmen', 'satu baris satu pelamar tahun 2026', {}), ('Survei', 'jawaban survei engagement, tanpa nama', {}), ('Data_Kotor', '45 baris yang sengaja berantakan, untuk latihan membersihkan', {})],
  ['Departemen mana yang paling banyak ditinggalkan, setelah dihitung per seratus orang?', 'Berapa hari rata-rata dari melamar sampai diterima, dan tahap mana yang paling lama?', 'Apakah departemen dengan skor survei terendah juga yang turnover-nya tertinggi?'], True),
 ('kantor', 'kantor.db', 'latihan/kantor.db', 'HR', 'Mudah', 'Data karyawan yang sama dalam bentuk database. Dipakai di semua kotak query petak SQL.', 'db', ['Siapa atasan yang timnya paling banyak keluar?', 'Kota mana yang gaji rata-ratanya paling tinggi untuk level yang sama?'], True),
 ('toko', 'Toko Maju Online', 'latihan/toko-online.db', 'E-commerce', 'Menengah', 'Toko online dengan 48 produk dan pembeli dari 12 kota, Januari 2025 sampai November 2026. Penjualannya naik terus, tapi beberapa bulan terakhir ada yang aneh.', 'db',
  ['Bulan apa pembatalan mulai naik, dan di wilayah mana?', 'Produk apa yang laku tapi untungnya paling tipis?', 'Dari pembeli yang mendaftar lewat iklan, berapa persen yang kembali membeli dalam 90 hari?'], True),
 ('bisnis', 'Data bisnis Toko Maju Online', 'latihan/latihan-bisnis.xlsx', 'Marketing, sales, keuangan', 'Menengah', 'Toko yang sama dilihat dari meja direksi: iklan, tim penjualan grosir, tagihan, anggaran, sampai neraca.', 'xl',
  ['Omzet Oktober 2026 lebih besar daripada Desember 2025, tapi labanya jauh lebih kecil. Apa saja penyebabnya?', 'Klien mana yang paling banyak menahan uang?', 'Siapa yang pencapaiannya rendah karena wilayahnya, bukan karena kerjanya?'], True),
 ('mentah', 'Toko online versi mentah', 'latihan/toko-online-mentah.zip', 'E-commerce', 'Sulit', 'Data toko yang sama sebelum dibersihkan. Ada baris kembar, tiga gaya tanggal, dan harga yang kelebihan nol. Ini yang paling mirip dengan file dari kantor.', None, ['Berapa baris yang harus dibuang, dan apa alasannya untuk tiap jenis?', 'Setelah dibersihkan, apakah totalnya sama dengan versi rapinya?'], False),
 ('powerbi', 'Toko online untuk Power BI', 'latihan/toko-powerbi.zip', 'E-commerce', 'Menengah', 'Tujuh CSV rapi dari toko yang sama, siap dimuat ke Power BI.', None, ['Bisakah satu layar menjawab "bagaimana bulan ini" dalam lima detik?'], False),
 ('grosir', 'Grosir Maju', 'latihan/latihan-penjualan.xlsx', 'Sales', 'Menengah', 'Jaringan grosir dengan empat cabang. Isinya 5.025 baris nota selama 34 bulan, lengkap dengan soal skenario dan Solver.', 'xl', ['Cabang mana yang menyusut di 2026 sementara yang lain tumbuh, dan barang apa yang hilang?', 'Berapa ramalan bulan depan, dan seberapa sering ramalan seperti itu meleset?'], False),
 ('payroll', 'Payroll dan jabatan', 'latihan/latihan-hr-lanjutan.xlsx', 'HR', 'Sulit', 'Lembur, slip gaji, bobot jabatan, dan rencana tenaga kerja dengan rumus yang hidup.', None, ['Siapa yang lemburnya melewati batas?', 'Jabatan mana yang gajinya tidak sesuai bobotnya?'], False),
 ('pelatihan', 'Eksperimen pelatihan', 'latihan/eksperimen-pelatihan.csv', 'HR, statistik', 'Menengah', '64 karyawan dibagi dua kelompok: ikut pelatihan dan tidak. Keduanya dites sebelum dan sesudah.', 'csv', ['Apakah pelatihannya berhasil, atau kedua kelompok memang sama-sama membaik?'], True),
]
ARTI = {'pesanan_id':'nomor pesanan','pelanggan_id':'nomor pelanggan','produk_id':'nomor produk','waktu':'saat pesanan dibuat','kanal':'tempat beli atau tempat iklan','metode_bayar':'cara membayar','status':'Selesai, Dibatalkan, atau Dikembalikan','ongkir':'ongkos kirim yang dibayar pembeli, rupiah','jumlah':'banyak barang','harga_satuan':'harga saat dibeli, sebelum diskon','diskon_persen':'potongan, 10 berarti 10%','nama':'nama','kategori':'kelompok produk','merek':'merek','harga_modal':'harga beli dari pemasok','harga_jual':'harga normal','gender':'L atau P','tahun_lahir':'tahun lahir','kota':'kota','provinsi':'provinsi','wilayah':'kelompok pulau','tgl_daftar':'tanggal mendaftar','sumber_daftar':'dari mana pertama kali datang','kode_promo':'kode yang dipakai saat mendaftar, kosong kalau tidak ada','tanggal':'tanggal','kampanye':'nama kampanye','biaya':'biaya iklan, rupiah','tayang':'berapa kali iklan tampil','klik':'berapa kali diklik','pesanan':'pesanan yang diakui kanal itu','pendapatan':'penjualan yang diakui kanal itu','sesi_id':'nomor kunjungan','perangkat':'HP atau laptop','sumber':'dari mana kunjungannya','varian':'A atau B, hanya terisi selama uji halaman checkout','lihat_produk':'1 kalau membuka halaman produk','keranjang':'1 kalau memasukkan ke keranjang','checkout':'1 kalau sampai halaman bayar','bayar':'1 kalau membayar',
 'Bulan':'bulan, ditulis 2026-11','Kanal':'tempat iklan','Kampanye':'nama kampanye','Biaya':'biaya iklan','Tayang':'berapa kali tampil','Klik':'berapa kali diklik','Pesanan':'banyak pesanan','Pendapatan':'penjualan yang diakui kanal itu','Pelanggan':'nomor pelanggan','Daftar':'tanggal mendaftar','Sumber':'dari mana datangnya','Beli_Pertama':'pembelian pertama','Beli_Terakhir':'pembelian terakhir','Belanja':'total belanja','Unit':'banyak barang terjual','Penjualan':'nilai penjualan setelah diskon','Modal':'harga beli barang yang terjual','Terjual':'banyak barang terjual','Diretur':'banyak barang yang dikembalikan','Sales':'nama tenaga penjual','Target':'target bulan itu','Realisasi':'penjualan sebenarnya','Peluang':'nomor peluang','Masuk':'tanggal peluang dicatat','Klien':'nama calon klien atau klien','Nilai':'nilai, rupiah','Tahap_Terakhir':'tahap terakhir yang dicapai','Ditutup':'tanggal menang atau kalah, kosong kalau masih terbuka','Pindah_Tahap':'terakhir kali berpindah tahap','Alasan_Kalah':'alasan kalau kalah','Faktur':'nomor tagihan','Tempo_Hari':'jangka waktu bayar','Jatuh_Tempo':'tanggal paling lambat','Dibayar':'tanggal lunas, kosong kalau belum','Akun':'nama pos, kolom berikutnya satu bulan','Unit_Anggaran':'unit yang direncanakan','Harga_Anggaran':'harga rata-rata yang direncanakan','Unit_Realisasi':'unit yang terjual','Harga_Realisasi':'harga rata-rata sebenarnya','Produk':'nama produk','Kategori':'kelompok produk','Wilayah':'wilayah','Status':'keadaan terakhir',
 'Alasan_Keluar':'alasan, kosong kalau masih bekerja','Gaji_Pokok':'gaji per bulan, rupiah','Hari_Absen_2026':'hari tidak masuk selama 2026','Jam_Pelatihan_2026':'jam ikut pelatihan selama 2026','Level':'Staff, Supervisor, atau Manager','Pendidikan':'pendidikan terakhir','Rating_Kinerja':'penilaian atasan, 1 sampai 5','Skor_Engagement':'skor survei, 1 sampai 5','Tanggal_Keluar':'kosong kalau masih bekerja','Tanggal_Lahir':'tanggal lahir','target_headcount':'jumlah orang yang direncanakan','kandidat_id':'nomor pelamar','Jumlah_Hari':'banyak hari dalam bulan itu','Barang':'jumlah barang di pesanan yang selesai','Kotor':'harga semua barang yang dipesan, sebelum potongan','Dibatalkan':'nilai pesanan yang batal','Dikembalikan':'nilai pesanan yang dikembalikan','Bersih':'kotor dikurangi diskon, dibatalkan, dan dikembalikan','Pembeli_Baru':'orang yang pembelian pertamanya di bulan itu','Bersih_Pembeli_Baru':'penjualan bersih dari pembelian pertama mereka','Promo':'kode promo pembeli pertama yang dipakai saat mendaftar','Akhir_Pekan':'1 kalau Sabtu atau Minggu','Bulan_Ke':'bulan ke berapa sejak awal data','Departemen':'departemen','Diskon':'potongan, 0,1 berarti 10%','Gaji':'gaji, rupiah','Harga':'harga per dus','Hari':'nama hari','ID':'nomor karyawan','Kandidat_ID':'nomor pelamar','Kuartal':'triwulan','Laba':'penjualan dikurangi modal','Masa_Kerja':'lama bekerja menurut jawaban','Nota':'nomor nota','Posisi':'posisi yang dilamar','Ramadan':'1 kalau bulan Ramadan','Responden':'nomor jawaban, bukan nama','Skor_Interview_User':'nilai wawancara atasan, 0 sampai 100','Skor_Psikotes':'nilai psikotes, 0 sampai 100','Status_Akhir':'hasil lamaran','Tahun':'tahun','Tanggal_Masuk':'tanggal mulai bekerja','Tgl_Melamar':'tanggal lamaran masuk','Tgl_Mulai_Kerja':'tanggal mulai bekerja, kosong kalau tidak diterima','Tgl_Offer':'tanggal tawaran dikirim','Toko_ID':'nomor toko','Volume':'banyak dus','eNPS_0_10':'seberapa mau merekomendasikan kantor ini, 0 sampai 10','eNPS':'seberapa mau merekomendasikan kantor ini, 0 sampai 10','enps':'seberapa mau merekomendasikan kantor ini, 0 sampai 10','id':'nomor karyawan','kepala_id':'nomor karyawan yang memimpin','kelompok':'ikut pelatihan atau pembanding','peserta':'nomor peserta','pretest':'nilai sebelum','posttest':'nilai sesudah',
 **{f'{q}{i}': 'jawaban 1 sampai 5' for q in 'Qq' for i in range(1, 8)}}
# arti yang berbeda dari daftar umum, karena nama kolomnya dipakai beberapa tabel
KHUSUS = {('karyawan','status'):'Aktif atau Keluar',('rekrutmen','sumber'):'dari mana lamarannya datang',('rekrutmen','skor_interview_user'):'nilai wawancara atasan, 1 sampai 5',('bulanan','diskon'):'nilai potongan, rupiah',
 ('iklan_harian','kanal'):'tempat iklan',('pesanan','kanal'):'tempat membeli',('iklan','pesanan'):'pesanan yang diakui kanal itu',('kalender','bulan'):'nama bulan',('kalender','akhir_pekan'):'Ya kalau Sabtu atau Minggu',('kalender','ramadan'):'Ya kalau bulan Ramadan',
 ('faktur','klien'):'nama klien',('faktur','tanggal'):'tanggal tagihan',('faktur','nilai'):'nilai tagihan, rupiah',('pipeline','nilai'):'perkiraan nilai, rupiah',('data_kotor','gender'):'L atau P, ditulis bermacam-macam',('data_kotor','departemen'):'departemen, ditulis bermacam-macam',('data_kotor','kota'):'kota, ditulis bermacam-macam',('data_kotor','tanggal_masuk'):'tanggal mulai bekerja, tiga gaya penulisan',('data_kotor','gaji'):'gaji, sebagian masih berupa teks',
 ('karyawan','nama'):'nama karyawan',('data_kotor','nama'):'nama karyawan',('pelanggan','nama'):'nama pelanggan',('produk','nama'):'nama produk',('departemen','departemen'):'nama departemen',('kota','kota'):'nama kota',('penjualan','tanggal'):'tanggal nota',('iklan_harian','tanggal'):'tanggal iklannya tayang',('sesi','tanggal'):'tanggal kunjungan'}
def arti(nm, k): return KHUSUS.get((nm.lower(), k.lower())) or ARTI.get(k) or ARTI.get(k.lower()) or ARTI.get('_'.join(w.capitalize() for w in k.split('_'))) or ''
def jenis(s):
    if pd.api.types.is_datetime64_any_dtype(s): return 'tanggal'
    if pd.api.types.is_numeric_dtype(s): return 'angka'
    x = s.dropna().astype(str)
    return 'tanggal' if len(x) and x.str.match(r'^\d{4}-\d\d(-\d\d.*)?$').all() else 'teks'
def contoh(s):
    x = s.dropna(); 
    if not len(x): return ''
    if jenis(s) == 'teks' and x.nunique() <= 6: return ', '.join(sorted(map(str, x.unique())))
    v = x.iloc[0]
    if isinstance(v, pd.Timestamp): return v.strftime('%Y-%m-%d')
    return f'{v:,.0f}'.replace(',', '.') if isinstance(v, float) and v.is_integer() and abs(v) >= 1000 else str(v)
def tabel(nm, ket, d):
    lebar = str(d.columns[0]) == 'Akun'
    if lebar: ket += '. Kolom lainnya satu untuk tiap bulan'; n = len(d); d = d.iloc[:, :1]
    kosong = lambda s: f'{100*s.isna().mean():.0f}%' if s.isna().any() else ''
    b = ''.join(f'<tr><td><code>{E(k)}</code></td><td>{jenis(d[k])}</td><td>{E(arti(nm, k))}</td><td>{E(contoh(d[k]))[:90]}</td><td>{kosong(d[k])}</td></tr>' for k in d.columns)
    n = f'{len(d):,}'.replace(',', '.')
    return f'<details class="lipat"><summary>{E(nm)}, {n} baris</summary>{f"<p>{E(ket)[0].upper()+E(ket)[1:]}.</p>" if ket else ""}<div class="table-wrap"><table><thead><tr><th>Kolom</th><th>Jenis</th><th>Artinya</th><th>Contoh</th><th>Kosong</th></tr></thead><tbody>{b}</tbody></table></div></details>'
_isi = {}
def isi(x):
    f, t = x[2], x[6]
    if f in _isi: return _isi[f]
    if t is None: r = []
    elif t == 'db':
        c = sqlite3.connect(f'file:{A/f}?mode=ro', uri=True); r = [(n, '', pd.read_sql(f'select * from "{n}"', c)) for n, in c.execute("select name from sqlite_master where type='table' and name not like 'sqlite%' order by rowid")]
    elif t == 'csv': r = [(pathlib.Path(f).name, '', pd.read_csv(A/f))]
    elif t == 'xl':
        b = pd.read_excel(A/f, sheet_name=None); ket = {}
        if 'Baca dulu' in b: k = b.pop('Baca dulu'); ket = {str(r_.iloc[0]): str(r_.iloc[1]) for _, r_ in k.iterrows()}
        r = [(n, ket.get(n, ''), d) for n, d in b.items() if len(d) > 4 and n != 'Belanja_Stok' and not any(str(c).startswith(('Unnamed', 'FILE')) for c in d.columns) and len(d.columns) > 2]
    else: r = [(n, k, pd.read_excel(A/f, sheet_name=n)) for n, k, _ in t]
    _isi[f] = r; return r
def halaman(demo):
    s = ''
    for x in D:
        id_, judul, f, bidang, tingkat, konteks, t, tanya, ada = x
        if demo and not ada: continue
        b = (A/f).stat().st_size; uk = f'{b/1048576:.1f} MB'.replace('.', ',') if b >= 1048576 else f'{b/1024:.0f} KB' if b >= 1024 else f'{b} byte'
        s += f'<section class="data-kartu" aria-labelledby="ds-{id_}"><div><h2 id="ds-{id_}">{E(judul)}</h2><p class="data-kartu__meta">{E(bidang)}. Tingkat: {tingkat.lower()}. {uk}.</p><p>{E(konteks)}</p><p><a class="btn btn--primary btn--sm" href="{f}" download>Unduh {pathlib.Path(f).name}</a></p></div><div><h3>Coba jawab</h3><ol>{"".join(f"<li>{E(q)}</li>" for q in tanya)}</ol>{"".join(tabel(*r) for r in isi(x))}</div></section>'
    if demo: s += '<p>Lima dataset lagi ada di <a href="index.html#lengkap">versi lengkap</a>: data mentah, data untuk Power BI, penjualan grosir, dan payroll.</p>'.replace('Lima', 'Empat')
    return s

