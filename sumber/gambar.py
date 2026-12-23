"""Diagram penjelas konsep (SVG). Dipanggil dari materi dengan {{gambar:nama}}.
Warna ikut tema halaman lewat kelas g-* di buku.css."""
import html
E = html.escape
def T(x, y, s, c="g-t", a="start", extra=""): return f'<text class="{c}" x="{x:g}" y="{y:g}" text-anchor="{a}"{extra}>{E(str(s))}</text>'
def R(x, y, w, h, c, rx=2): return f'<rect class="{c}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}"/>'
def P(d, c="g-pan", panah=True): return f'<path class="{c}" d="{d}"' + (' marker-end="url(#pn)"' if panah else '') + '/>'
DEF = '<defs><marker id="pn" viewBox="0 0 10 10" refX="8.500" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="g-ujung" d="M0 0L10 5L0 10z"/></marker></defs>'

def tabel(x, y, lebar, kepala, baris, pil=(), kol=(), redup=(), t=26, warna=None):
    """pil = indeks baris disorot, kol = indeks kolom disorot, redup = baris dipudarkan, warna = {baris: kelas}"""
    s, cx = '', x
    for i, k in enumerate(kepala):
        s += R(cx, y, lebar[i]-2, t-2, 'g-kep') + T(cx+8, y+t/2+3.5, k, 'g-tk'); cx += lebar[i]
    for j, b in enumerate(baris):
        cx, yy = x, y+t*(j+1)
        for i, v in enumerate(b):
            sorot = j in pil and (not kol or i in kol) or (not pil and i in kol)
            c = 'g-pil' if sorot else (warna or {}).get(j, 'g-sel')
            op = ' g-redup' if j in redup else ''
            s += f'<g class="g{op}">' + R(cx, yy, lebar[i]-2, t-2, c) + (T(cx+8, yy+t/2+3.5, v, 'g-tm') if v is not None else T(cx+8, yy+t/2+3.5, 'NULL', 'g-tn')) + '</g>'; cx += lebar[i]
    return s

_no = 0
def bungkus(w, h, isi, judul, ket):
    global _no; _no += 1; pn = f'pn{_no}'
    isi = isi.replace('url(#pn)', f'url(#{pn})'); DEFS = DEF.replace('id="pn"', f'id="{pn}"')
    return f'<figure class="gambar"><div class="gambar__gulir"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{E(judul, True)}">{DEFS}{isi}</svg></div><figcaption>{ket}</figcaption></figure>'

def sql_select():
    b=[('Agus P.','Operasional','Aktif','6.4 jt'),('Ayu S.','HR','Keluar','7.8 jt'),('Lukman S.','Keuangan','Aktif','7.5 jt'),('Nadia W.','Marketing','Keluar','8.9 jt'),('Andi S.','Marketing','Aktif','15.4 jt')]
    s=T(0,16,'Tabel karyawan','g-tb')+tabel(0,28,[82,98,68,92],['nama','departemen','status','gaji_pokok'],b,pil=(0,2,4),kol=(0,3),redup=(1,3))
    s+=P('M348 106H424')+T(386,92,'query','g-ts','middle')
    s+=T(436,42,'Hasil','g-tb')+tabel(436,54,[96,92],['nama','gaji_pokok'],[(x[0],x[3]) for x in b if x[2]=='Aktif'],pil=(0,1,2))
    s+=P('M43 206V190','g-gar')+P('M303 206V190','g-gar')+P('M43 206H303','g-gar',False)+T(173,224,'SELECT memilih kolom','g-ts','middle')
    s+=T(436,186,'WHERE memilih baris:','g-ts')+T(436,204,"yang status-nya 'Aktif' tetap,",'g-ts')+T(436,222,'sisanya dibuang.','g-ts')
    return bungkus(640,232,s,'Tabel karyawan lima baris. SELECT mengambil kolom nama dan gaji_pokok, WHERE menyisakan tiga baris berstatus Aktif.','SELECT memotong tabel secara tegak (kolom), WHERE memotongnya secara mendatar (baris). Yang tersisa adalah perpotongannya.')

def sql_andor():
    s=''
    for i,(jdl,ket,n) in enumerate([("Tanpa kurung","Sales (aktif maupun keluar), ditambah IT yang aktif",96),("Dengan kurung","Hanya yang aktif, dari Sales atau IT",51)]):
        x=i*325; s+=T(x,16,jdl,'g-tb')
        s+=R(x,30,300,150,'g-sel',4)
        s+=f'<clipPath id="ka{i}"><circle cx="{x+195}" cy="105" r="62"/></clipPath>'
        q=[(75,'Sales'),(225,'IT')]
        if i==0: s+=f'<circle class="g-pil" cx="{x+75}" cy="88" r="46"/><circle class="g-sel2" cx="{x+225}" cy="88" r="46"/><path class="g-pil" d="M{x+179} 88a46 46 0 0 0 92 0z"/>'
        else: s+=''.join(f'<circle class="g-sel2" cx="{x+c}" cy="88" r="46"/><path class="g-pil" d="M{x+c-46} 88a46 46 0 0 0 92 0z"/>' for c,_ in q)
        s+=P(f'M{x+14} 88H{x+286}','g-put',False)
        for c,nm in q: s+=T(x+c,148,nm,'g-tb','middle')
        s+=T(x+150,79,'keluar','g-ts','middle')+T(x+150,104,'aktif','g-ts','middle')
        s+=T(x+150,170,f'{n} baris','g-tb','middle')+T(x,202,ket,'g-ts')
    return bungkus(640,212,s,'Dua diagram: tanpa kurung menghasilkan 96 baris karena semua Sales ikut, dengan kurung menghasilkan 51 baris.','Bagian berwarna adalah baris yang terambil. AND dihitung lebih dulu daripada OR, jadi kurung mengubah hasilnya dari 96 menjadi 51.')

def sql_groupby():
    b=[('Sales','5 jt'),('IT','9 jt'),('Sales','7 jt'),('HR','8 jt'),('IT','11 jt'),('Sales','6 jt')]
    W={'Sales':'g-w1','IT':'g-w2','HR':'g-w3'}
    s=T(0,16,'1. Baris asli','g-tb')+tabel(0,28,[80,62],['departemen','gaji'],b,warna={i:W[x[0]] for i,x in enumerate(b)})
    s+=P('M150 118H198')
    s+=T(212,16,'2. Ditumpuk per departemen','g-tb'); y=30
    for d in ('Sales','IT','HR'):
        g=[x for x in b if x[0]==d]
        for x in g: s+=R(212,y,140,22,W[d])+T(220,y+15.5,x[0],'g-tm')+T(300,y+15.5,x[1],'g-tm'); y+=24
        y+=12
    s+=P('M362 118H410')
    s+=T(424,16,'3. Satu tumpukan jadi satu baris','g-tb')+tabel(424,28,[88,60,68],['departemen','n','rata_gaji'],[('Sales','3','6 jt'),('IT','2','10 jt'),('HR','1','8 jt')],warna={0:'g-w1',1:'g-w2',2:'g-w3'})
    s+=T(424,162,'COUNT(*) menghitung tinggi tumpukan,','g-ts')+T(424,180,'AVG(gaji) merata-ratakan isinya.','g-ts')
    return bungkus(650,214,s,'Enam baris dikelompokkan menjadi tiga tumpukan menurut departemen, lalu tiap tumpukan diringkas jadi satu baris.','GROUP BY bekerja seperti menyortir kartu ke beberapa tumpukan, lalu menulis satu baris ringkasan untuk tiap tumpukan. Angkanya dikecilkan supaya mudah dicek di kepala.')

def sql_urutan():
    L=[('FROM','ambil tabel','300 baris'),('WHERE','saring baris','179 baris'),('GROUP BY','kelompokkan','6 kelompok'),('HAVING','saring kelompok','3 kelompok'),('SELECT','hitung kolom','3 baris'),('ORDER BY','urutkan','3 baris')]
    s=''; h=[96,66,42,28,28,28]
    for i,(a,b,c) in enumerate(L):
        x=i*110; s+=R(x,120-h[i],92,h[i],'g-pil' if i in(1,3) else 'g-w1',3)
        s+=T(x+46,142,a,'g-tb','middle')+T(x+46,160,b,'g-ts','middle')+T(x+46,178,c,'g-tm','middle')
        if i<5: s+=P(f'M{x+94} 106H{x+107}')
    return bungkus(645,186,s,'Urutan kerja query: FROM 300 baris, WHERE 179 baris, GROUP BY 6 kelompok, HAVING 3 kelompok, SELECT, lalu ORDER BY.','Urutan kamu menulis (SELECT dulu) berbeda dengan urutan database bekerja (FROM dulu). Tinggi balok menggambarkan data yang makin mengerucut di setiap langkah.')

def sql_join():
    s=T(0,16,'departemen (d)','g-tb')+tabel(0,28,[98,86],['departemen','kepala_id'],[('HR',None),('IT','KRY-0250'),('Legal',None),('Sales','KRY-0051')],pil=(1,3),kol=(1,))
    s+=T(430,16,'karyawan (k)','g-tb')+tabel(430,28,[86,120],['id','nama'],[('KRY-0003','Agus Purnomo'),('KRY-0051','Arif Hakim'),('KRY-0250','Bagas Harahap'),('KRY-0251','...')],pil=(1,2),kol=(0,))
    s+=P('M186 93C300 93 310 118 424 118')+P('M186 145C300 145 310 92 424 92')
    s+=T(306,60,'ON k.id = d.kepala_id','g-tm','middle')+T(306,190,'Nilai yang sama saling bertemu.','g-ts','middle')
    return bungkus(640,200,s,'Kolom kepala_id di tabel departemen dihubungkan ke kolom id di tabel karyawan.','JOIN mencocokkan nilai di kolom kunci, seperti XLOOKUP yang mencari ID. HR dan Legal belum punya kepala, jadi tidak ada garis yang keluar dari sana.')

def sql_innerleft():
    d=[('HR',None),('IT','Bagas Harahap'),('Keuangan','Hendra Sembiring'),('Legal',None),('Marketing','Putri Harahap'),('Operasional','Bagas Ramadhan'),('Sales','Arif Hakim')]
    s=T(0,16,'JOIN (INNER)','g-tb')+tabel(0,28,[110,150],['departemen','kepala'],[x for x in d if x[1]])
    s+=T(0,204,'5 baris. Yang tidak punya pasangan hilang.','g-ts')
    s+=T(340,16,'LEFT JOIN','g-tb')+tabel(340,28,[110,150],['departemen','kepala'],d,pil=(0,3))
    s+=T(340,256,'7 baris. Semua dari tabel kiri dipertahankan.','g-ts')
    return bungkus(610,266,s,'INNER JOIN menghasilkan 5 baris, LEFT JOIN menghasilkan 7 baris dengan kepala kosong untuk HR dan Legal.','Baris yang disorot adalah alasan LEFT JOIN ada: departemen tanpa kepala tetap terlihat, dengan NULL di kolom yang tidak menemukan pasangan.')

def sql_fanout():
    s=T(0,16,'karyawan','g-tb')+tabel(0,28,[86,70],['nama','dept'],[('Dina','HR'),('Raka','HR')],warna={0:'g-w1',1:'g-w2'})
    s+=T(196,16,'rekrutmen','g-tb')+tabel(196,28,[86,70],['kandidat','dept'],[('A','HR'),('B','HR'),('C','HR')])
    s+=P('M362 80H414')+T(426,16,'JOIN lewat dept','g-tb')
    s+=tabel(426,28,[86,86],['nama','kandidat'],[(n,k) for n in('Dina','Raka') for k in 'ABC'],warna={i:'g-w1' if i<3 else 'g-w2' for i in range(6)})
    s+=T(0,150,'2 orang bertemu 3 pelamar','g-ts')+T(0,168,'menjadi 6 baris. COUNT(*)','g-ts')+T(0,186,'akan bilang HR punya 6 orang.','g-ts')
    return bungkus(610,216,s,'Dua karyawan digabung dengan tiga kandidat lewat departemen menghasilkan enam baris.','Kalau kunci di kedua tabel sama-sama berulang, setiap pasangan yang mungkin akan muncul. Ringkas dulu tiap tabel jadi satu baris per departemen, baru gabungkan.')

def sql_cte():
    s=''
    for i,(j,k,c) in enumerate([('awal','headcount 1 Jan 2026','g-w1'),('akhir','headcount 1 Des 2026','g-w2'),('keluar','yang keluar di 2026','g-w3')]):
        y=12+i*66; s+=R(170,y,170,50,c,3)+T(184,y+21,j,'g-tb')+T(184,y+39,k,'g-ts')
        s+=P(f'M112 103C140 103 136 {y+25} 164 {y+25}')+P(f'M342 {y+25}C372 {y+25} 368 103 396 103')
    s+=R(0,74,110,58,'g-sel2',3)+T(55,99,'karyawan','g-tb','middle')+T(55,117,'300 baris','g-ts','middle')
    s+=R(402,68,208,70,'g-pil',3)+T(506,94,'SELECT terakhir','g-tb','middle')+T(506,114,'gabungkan, hitung turnover','g-ts','middle')
    return bungkus(612,206,s,'Tabel karyawan dipakai membuat tiga tabel sementara awal, akhir, dan keluar, lalu digabung di SELECT terakhir.','WITH memberi nama pada tabel sementara. Soal yang rumit dipecah jadi tiga soal gampang, lalu disatukan di langkah terakhir.')

def sql_window():
    b=[('HR','Laras','19 jt'),('HR','Agus','16 jt'),('HR','Wulan','12 jt'),('IT','Bagas','26 jt'),('IT','Rara','17 jt')]
    w={0:'g-w1',1:'g-w1',2:'g-w1',3:'g-w2',4:'g-w2'}
    s=T(0,16,'GROUP BY','g-tb')+tabel(0,28,[60,80],['dept','MAX(gaji)'],[('HR','19 jt'),('IT','26 jt')],warna={0:'g-w1',1:'g-w2'})
    s+=T(0,130,'Barisnya melebur.','g-ts')+T(0,148,'Nama orangnya hilang.','g-ts')
    s+=T(220,16,'RANK() OVER (PARTITION BY dept ORDER BY gaji DESC)','g-tb')
    s+=tabel(220,28,[60,86,70,76],['dept','nama','gaji','urutan'],[x+(str(n),) for x,n in zip(b,[1,2,3,1,2])],warna=w)
    s+=P('M526 56V128','g-gar')+T(536,96,'hitung ulang','g-ts')+P('M526 136V178','g-gar')+T(536,162,'mulai dari 1','g-ts')
    s+=T(220,206,'Semua baris tetap ada, dan tiap baris dapat satu angka tambahan.','g-ts')
    return bungkus(640,216,s,'GROUP BY melebur baris menjadi dua, sedangkan window function mempertahankan lima baris dan menambah kolom urutan.','Window function menghitung "sambil melirik" baris lain di kelompoknya, tanpa meleburkan barisnya.')

def py_list():
    n=['Sales','IT','HR','Keuangan','Marketing']; s=T(0,16,"dept = ['Sales', 'IT', 'HR', 'Keuangan', 'Marketing']",'g-tm')
    for i,v in enumerate(n):
        x=i*122; c='g-pil' if i in(1,2) else 'g-sel2'
        s+=R(x,52,112,46,c,3)+T(x+56,80,v,'g-tb','middle')+T(x+56,44,i,'g-tm','middle')+T(x+56,118,i-5,'g-tm','middle')
    s+=T(612,44,'dari depan','g-ts')+T(612,118,'dari belakang','g-ts')
    s+=P('M122 132V140H356V132','g-gar',False)+T(239,160,'dept[1:3] mengambil indeks 1 dan 2, berhenti sebelum 3','g-ts','middle')
    return bungkus(700,170,s,'Lima kotak list dengan indeks 0 sampai 4 dari depan dan minus 5 sampai minus 1 dari belakang.','Python mulai menghitung dari 0. Indeks negatif menghitung dari belakang, jadi dept[-1] selalu berarti elemen terakhir.')

def py_loop():
    s=T(0,16,'Kode','g-tb')
    for i,(t,ind,c) in enumerate([('total = 0',0,'g-sel2'),('for g in [5, 7, 6]:',0,'g-w1'),('total = total + g',26,'g-pil'),('print(total)',0,'g-sel2')]):
        s+=R(ind,28+i*32,210-ind,28,c)+T(ind+10,47+i*32,t,'g-tm')
    s+=P('M216 106C250 106 250 74 218 74','g-gar')
    s+=T(290,16,'Yang terjadi di setiap putaran','g-tb')+tabel(290,28,[84,60,130,84],['putaran','g','total = total + g','total'],[('1','5','0 + 5','5'),('2','7','5 + 7','12'),('3','6','12 + 6','18')],pil=(0,1,2),kol=(3,),t=30)
    s+=T(290,168,'Setelah daftar habis, Python lanjut ke print(total): 18.','g-ts')
    return bungkus(652,178,s,'Kode for menjumlahkan 5, 7, dan 6. Tabel menunjukkan total berubah 5, 12, lalu 18.','Baris yang menjorok ke dalam adalah isi perulangan. Baris itu dijalankan sekali untuk setiap elemen.')

def py_dataframe():
    b=[('Ayu Santoso','HR','7800000'),('Nadia Wijaya','Marketing','8850000'),('Agus Purnomo','Operasional','6400000'),('Bayu Purnomo','Operasional','4450000')]
    s=T(150,16,'df','g-tb')
    for j in range(4): s+=R(150,54+j*26,30,24,'g-w3')+T(165,70+j*26,j,'g-tm','middle')
    s+=tabel(184,28,[116,106,96],['Nama','Departemen','Gaji_Pokok'],b,kol=(1,))
    s+=T(0,98,'index','g-tb')+T(0,116,'nomor baris,','g-ts')+T(0,132,'mulai dari 0','g-ts')+P('M84 104H142')
    s+=T(526,42,'nama kolom','g-tb')+P('M518 40H506')
    s+=T(526,98,"df['Departemen']",'g-tm')+T(526,116,'satu kolom = Series','g-ts')
    s+=P('M353 184V164','g-gar')+P('M353 184H560V126','g-gar',False)
    return bungkus(650,196,s,'DataFrame berisi index 0 sampai 3 dan tiga kolom. Kolom Departemen disorot sebagai Series.','DataFrame adalah tabel seperti satu sheet Excel. Bedanya, kolom dipanggil dengan namanya, bukan dengan huruf A, B, C.')

def py_mask():
    b=[('Ayu','Keluar'),('Agus','Aktif'),('Lukman','Aktif'),('Reza','Keluar')]
    s=T(0,16,'df','g-tb')+tabel(0,28,[80,76],['Nama','Status'],b)
    s+=P('M164 92H222')+T(234,16,"df['Status'] == 'Aktif'",'g-tm')
    for j,x in enumerate(b): v=x[1]=='Aktif'; s+=R(234,54+j*26,90,24,'g-pil' if v else 'g-sel')+T(279,70+j*26,v,'g-tm','middle')
    s+=P('M334 92H438')+T(450,16,"df[df['Status'] == 'Aktif']",'g-tm')+tabel(450,28,[80,76],['Nama','Status'],[x for x in b if x[1]=='Aktif'],pil=(0,1))
    s+=T(450,130,'Hanya baris True yang lolos.','g-ts')
    return bungkus(650,166,s,'Kolom Status dibandingkan dengan Aktif menghasilkan True dan False, lalu hanya baris True yang diambil.','Menyaring di pandas selalu dua langkah: buat deretan True/False, lalu pakai deretan itu sebagai saringan.')

def py_split():
    s=''; y=10
    for nm,isi,h,c in [('Sales','28 orang','3.44','g-w1'),('Keuangan','21 orang','3.99','g-w2'),('Operasional','53 orang','3.45','g-w3')]:
        s+=R(170,y,150,46,c,3)+T(184,y+20,nm,'g-tb')+T(184,y+37,isi,'g-ts')+P(f'M326 {y+23}H388')+T(357,y+15,'mean','g-tm','middle')
        s+=R(394,y,64,46,c,3)+T(426,y+28,h,'g-tb','middle')
        s+=P(f'M114 83C142 83 138 {y+23} 164 {y+23}')+P(f'M460 {y+23}C486 {y+23} 482 83 508 83'); y+=60
    s+=R(0,54,112,58,'g-sel2',3)+T(56,79,'karyawan','g-tb','middle')+T(56,97,'aktif','g-ts','middle')
    s+=R(514,46,112,74,'g-pil',3)+T(570,80,'satu tabel','g-tb','middle')+T(570,98,'ringkasan','g-ts','middle')
    for x,t in[(245,'split: dipisah'),(426,'apply: dihitung'),(570,'combine: disatukan')]: s+=T(x,206,t,'g-ts','middle')
    return bungkus(630,214,s,'Data karyawan dipisah per departemen, dihitung rata-ratanya, lalu disatukan jadi satu tabel.','Pola groupby: split, apply, combine. Sama persis dengan yang dilakukan PivotTable dan GROUP BY, hanya namanya yang berbeda.')

def py_bersih():
    a=['  Kevin Tanjung','AYU WIJAYA','tari gunawan ']; b=['Kevin Tanjung','Ayu Wijaya','Tari Gunawan']; c=[8250000,'Rp 13.450.000','9500000']; d=['8250000','13450000','9500000']; e=['operasional','Mkt','Finance']; f=['Operasional','Marketing','Keuangan']
    s=T(0,16,'Sebelum','g-tb')+tabel(0,28,[120,96,106],['Nama','Departemen','Gaji'],[(x.replace(' ','\u00b7') if x!=x.strip() else x,y,z) for x,y,z in zip(a,e,c)])
    s+=P('M328 80H366')+T(376,16,'Sesudah','g-tb')+tabel(376,28,[108,98,82],['Nama','Departemen','Gaji'],list(zip(b,f,d)),pil=(0,1,2))
    for x,t in[(0,'.str.strip().str.title()'),(376,'.replace(peta)')]: pass
    s+=T(0,156,'titik tengah = spasi yang tidak kelihatan','g-ts')+T(376,156,'strip + title, replace, lalu to_numeric','g-ts')
    return bungkus(664,166,s,'Contoh tiga baris data kotor sebelum dan sesudah dibersihkan.','Tiga masalah, tiga alat: spasi dan huruf besar-kecil, singkatan, dan angka yang tersimpan sebagai teks.')

def py_pilihgrafik():
    s=''
    D=[('Bandingkan','antar kelompok','batang'),('Lihat sebaran','satu angka','histogram'),('Lihat hubungan','dua angka','scatter'),('Lihat perubahan','dari waktu ke waktu','garis')]
    for i,(a,b,c) in enumerate(D):
        x=i*162; s+=R(x,0,150,104,'g-sel',3)
        if i==0: s+=''.join(R(x+22+j*28,88-h,20,h,'g-pil' if j==0 else 'g-w1') for j,h in enumerate([70,52,38,24]))
        if i==1: s+=''.join(R(x+16+j*17,88-h,15,h,'g-w1') for j,h in enumerate([14,40,68,52,30,16,8]))
        if i==2: s+=''.join(f'<circle class="g-titik" cx="{x+px}" cy="{py}" r="4.500"/>' for px,py in[(22,82),(34,70),(48,76),(58,58),(72,64),(84,44),(98,50),(112,30),(126,34)])
        if i==3: s+=f'<path class="g-grs" d="M{x+16} 76L{x+44} 62L{x+72} 68L{x+100} 38L{x+132} 22"/>'
        s+=T(x,126,a,'g-tb')+T(x,144,b,'g-ts')+T(x,164,'grafik '+c if c!='scatter' and c!='histogram' else c,'g-tm')
    return bungkus(636,172,s,'Empat jenis grafik dan pertanyaan yang dijawabnya: batang, histogram, scatter, dan garis.','Pilih grafik dari pertanyaannya, bukan dari mana yang paling keren.')

# ---- gambar tambahan untuk modul lama ----
def da_siklus():
    L=[('Tanya','Kenapa banyak','yang resign?'),('Siapkan','HRIS, survei,','exit interview'),('Bersihkan','duplikat, salah','ketik, kosong'),('Analisis','turnover per','departemen'),('Sampaikan','1 halaman,','3 grafik'),('Tindak lanjut','coaching,','ukur ulang')]
    s=''
    for i,(a,b,c) in enumerate(L):
        x=i*110; s+=f'<circle class="{"g-pil" if i==2 else "g-w1"}" cx="{x+46}" cy="36" r="24"/>'+T(x+46,42,i+1,'g-tb','middle')
        s+=T(x+46,82,a,'g-tb','middle')+T(x+46,101,b,'g-ts','middle')+T(x+46,117,c,'g-ts','middle')
        if i<5: s+=P(f'M{x+74} 36H{x+126}')
    s+=P('M596 128V146H46V128','g-gar')+T(321,166,'hasilnya sering memunculkan pertanyaan baru','g-ts','middle')
    return bungkus(645,174,s,'Enam langkah kerja data analyst, dari Tanya sampai Tindak lanjut, lalu kembali ke awal.','Enam langkah kerja analis. Langkah 3 disorot karena di pekerjaan nyata biasanya paling banyak makan waktu.')

def da_layar():
    s=R(0,0,640,250,'g-sel',4)
    s+=R(14,14,64,24,'g-pil')+T(24,30.5,'M2','g-tm')+R(84,14,542,24,'g-sel2')+T(94,30.5,'7800000','g-tm')
    x=14
    kol=[('',34),('A',96),('B',128),('F',110),('M',110),('N',80)]
    isi=[('ID','Nama','Departemen','Gaji_Pokok','Rating'),('KRY-0001','Ayu Santoso','HR','7,800,000','4'),('KRY-0002','Nadia Wijaya','Marketing','8,850,000','3'),('KRY-0003','Agus Purnomo','Operasional','6,400,000','3')]
    for i,(k,w) in enumerate(kol):
        s+=R(x,48,w-2,20,'g-kep')+T(x+w/2-1,62,k,'g-tk','middle')
        for j in range(4):
            y=70+j*24
            if i==0: s+=R(x,y,w-2,22,'g-kep')+T(x+w/2-1,y+15.5,j+1,'g-tk','middle')
            else: s+=R(x,y,w-2,22,'g-sel2')+T(x+(w-10 if i>3 and j else 8),y+15.5,isi[j][i-1],'g-tb' if j==0 else 'g-tm','end' if i>3 and j else 'start')
        if k=='M': s+=f'<rect class="g-bingkai" x="{x-1}" y="93" width="110" height="24"/>'+R(x+104,112,8,8,'g-titik',0); mx=x
        x+=w
    s+=R(14,172,74,22,'g-pil')+T(24,187.5,'Karyawan','g-ts')+R(92,172,78,22,'g-sel2')+T(102,187.5,'Rekrutmen','g-ts')+R(174,172,56,22,'g-sel2')+T(184,187.5,'Survei','g-ts')
    s+=T(24,236,'Name box: alamat sel','g-ts')+P('M8 230H6V26H12','g-gar')+T(200,236,'Tab sheet','g-ts')+P('M222 222V198','g-gar')
    s+=T(300,236,'Sel aktif M2 dan fill handle di pojoknya','g-ts')+P('M500 222V126','g-gar')
    return bungkus(640,250,s,'Sketsa layar Excel: name box berisi M2, formula bar berisi 7800000, sel M2 terpilih dengan fill handle, dan tab sheet di bawah.','Sel M2 menampilkan 7,800,000, tapi formula bar memperlihatkan isi aslinya: 7800000. Format hanya "baju".')

def da_kotor():
    s=T(0,16,'Isi kolom Departemen di Data_Kotor','g-tb')
    G=[(['Sales','sales','SALES','·Sales·'],'Sales','11 orang'),(['Marketing','marketing','Mkt'],'Marketing',None),(['Keuangan','keuangan','Finance'],'Keuangan',None),(['HR','Human Resources'],'HR',None)]
    y=30
    for k,(v,b,_) in enumerate(G):
        x=0; c=['g-w1','g-w2','g-w3','g-sel2'][k]
        for t in v:
            w=len(t)*7.6+18; s+=R(x,y,w,26,c)+T(x+9,y+17.5,t,'g-tm'); x+=w+8
        s+=P(f'M{max(x+6,0):g} {y+13}H440')+R(450,y,130,26,c)+T(462,y+17.5,b,'g-tb'); y+=38
    s+=T(450,16,'Nama baku','g-tb')
    return bungkus(590,186,s,'Berbagai penulisan departemen dipetakan ke satu nama baku.','Bagi manusia, "Sales" dan "SALES" sama. Bagi PivotTable dan SQL, spasi atau singkatan sudah cukup untuk membuatnya jadi kelompok lain. Titik tengah menandai spasi.')

def da_pivot():
    s=T(0,16,'Panel PivotTable Fields','g-tb')
    for x,y,a,b in[(0,28,'Filters','Status'),(124,28,'Columns',''),(0,104,'Rows','Kota'),(124,104,'Values','Count of ID')]:
        s+=R(x,y,118,70,'g-sel',3)+T(x+10,y+20,a,'g-ts')
        if b: s+=R(x+8,y+32,102,26,{'Filters':'g-w3','Rows':'g-w1','Values':'g-pil'}[a])+T(x+17,y+49,b,'g-tm')
    s+=P('M250 100H306')+T(320,16,'Hasil di sheet','g-tb')
    s+=R(320,28,98,24,'g-w3')+T(328,44,'Status','g-tm')+R(420,28,98,24,'g-w3')+T(428,44,'Aktif','g-tm')
    D=[('Bandung',22),('Jakarta',84),('Makassar',17),('Medan',20),('Surabaya',36)]
    for j,(a,b) in enumerate(D): s+=R(320,62+j*24,98,22,'g-w1')+T(328,77.5+j*24,a,'g-tm')+R(420,62+j*24,98,22,'g-pil')+T(508,77.5+j*24,b,'g-tm','end')
    s+=R(320,184,98,22,'g-kep')+T(328,199,'Grand Total','g-tk')+R(420,184,98,22,'g-kep')+T(508,199,179,'g-tk','end')
    return bungkus(530,212,s,'Field Kota di Rows, Count of ID di Values, dan Status di Filters menghasilkan tabel karyawan aktif per kota dengan total 179.','Warna yang sama menunjukkan field mana menjadi bagian mana di hasilnya. Ini PivotTable dari contoh di bawah.')

def da_hist(data):
    n=max(data.values()); s=''; D=40
    for i,(k,v) in enumerate(sorted(data.items())):
        h=v/n*130; s+=R(40+i*62,150+D-h,54,h,'g-pil' if k==2 else 'g-w1')+T(67+i*62,144+D-h,v,'g-tm','middle')+T(67+i*62,168+D,k,'g-tm','middle')
    s+=P(f'M36 {151+D}H606','g-put',False)+T(320,188+D,'hari absen sepanjang 2026','g-ts','middle')
    X=lambda v:67+v*62
    s+=P(f'M{X(2.58):g} 6V{150+D}','g-gar',False)+T(X(2.58)+8,18,'mean 2.58','g-tb')+T(X(2)+10,18,'median 2','g-tb','end')
    return bungkus(620,196+D,s,'Histogram hari absen karyawan aktif, dengan median 2 dan mean 2.58.','179 karyawan aktif. Ekor panjang di kanan menarik mean ke 2.58, sedangkan median tetap di 2. Angka di atas balok adalah jumlah orang.')

def da_scatter(titik, m, c):
    X=lambda v:50+v/30*550; Y=lambda v:215-(v-2)/3*200
    s=''.join(P(f'M50 {Y(v):g}H600','g-put',False)+T(42,Y(v)+4,v,'g-tm','end') for v in(2,3,4,5))+''.join(T(X(v),234,v,'g-tm','middle') for v in(0,10,20,30))
    s+=''.join(f'<circle class="g-titik g-tr" cx="{X(a):.1f}" cy="{Y(b):.1f}" r="4"/>' for a,b in titik)+f'<path class="g-grs" d="M{X(0):g} {Y(c):.1f}L{X(29):g} {Y(c+m*29):.1f}"/>'
    s+=T(325,254,'jam pelatihan 2026','g-ts','middle')+T(50,8,'skor engagement','g-ts')
    return bungkus(620,262,s,'Diagram pencar jam pelatihan dan skor engagement dengan garis tren naik.','Satu titik = satu karyawan aktif (n = 179), r = .40. Trennya naik, tapi titiknya menyebar lebar: jam pelatihan saja tidak bisa menebak skor seseorang.')

def hr_306090():
    s=P('M10 96H620')
    for i,(h,f,a,b,t) in enumerate([('Hari 1–30','Belajar','kenal alur dan orang,','dampingi 10 wawancara',26),('Hari 31–60','Berkontribusi','pegang 5 lowongan','dengan supervisi',46),('Hari 61–90','Mandiri','pegang 10 lowongan,','usul 1 perbaikan',70)]):
        x=20+i*200; s+=R(x,92-t,180,t,['g-w1','g-w2','g-pil'][i])+T(x+90,82,h,'g-tm','middle')+T(x,122,f,'g-tb')+T(x,141,a,'g-ts')+T(x,158,b,'g-ts')
    return bungkus(630,168,s,'Tiga fase onboarding: belajar, berkontribusi, mandiri, dengan tanggung jawab yang makin tinggi.','Contoh rencana 30-60-90 hari untuk recruiter baru. Tinggi balok menggambarkan tanggung jawab yang bertambah.')

def hr_turnover(data):
    s=T(130,14,'Turnover 2026','g-tb'); 
    for j,(d,v) in enumerate(data):
        y=26+j*30; s+=T(118,y+16,d,'g-tm','end')+R(130,y,v/40*380,22,'g-pil' if j==0 else 'g-w1')+T(130+max(v,14.5 if 9<v<14.5 else v)/40*380+8,y+16,f'{v:.1f}%','g-tb' if j==0 else 'g-tm')
    x=130+14.5/40*380; s+=P(f'M{x:g} 20V212','g-gar',False)+T(x+8,220,'seluruh perusahaan 14.5%','g-ts')
    return bungkus(600,226,s,'Grafik batang turnover 2026 per departemen. Sales 40 persen, jauh di atas rata-rata perusahaan 14,5 persen.','Dua belas dari 25 orang yang keluar di 2026 berasal dari Sales. Satu grafik ini sudah menjawab pertanyaan "di mana?".')

def C(x, y, r, c, t='', k='g-tb'): return f'<circle class="{c}" cx="{x:g}" cy="{y:g}" r="{r:g}"/>'+(T(x,y+4.5,t,k,'middle') if t!='' else '')

def sql_himpunan():
    s=''; L=[('UNION ALL','semua, yang kembar tetap dua kali',5),('INTERSECT','hanya yang ada di keduanya',1),('EXCEPT','ada di kiri, tidak di kanan',2)]
    s+=T(0,14,'Peserta diundang','g-tb')+''.join(R(0,24+i*26,110,22,'g-w1')+T(8,39+i*26,n,'g-tm') for i,n in enumerate(('Ayu','Budi','Citra')))
    s+=T(0,124,'Peserta hadir','g-tb')+''.join(R(0,134+i*26,110,22,'g-w3')+T(8,149+i*26,n,'g-tm') for i,n in enumerate(('Citra','Dani')))
    isi=[[('Ayu','g-w1'),('Budi','g-w1'),('Citra','g-w1'),('Citra','g-w3'),('Dani','g-w3')],[('Citra','g-pil')],[('Ayu','g-w1'),('Budi','g-w1')]]
    for j,(n,k,_) in enumerate(L):
        x=175+j*158; s+=T(x,14,n,'g-tb')+''.join(R(x,24+i*26,120,22,c)+T(x+8,39+i*26,v,'g-tm') for i,(v,c) in enumerate(isi[j]))
        a=k.split(', '); y=24+len(isi[j])*26+16
        s+=''.join(T(x,y+q*16,b,'g-ts') for q,b in enumerate(a))
    s+=P('M118 94H164')
    return bungkus(640,204,s,'Dua daftar nama digabung dengan tiga cara. UNION ALL menghasilkan lima baris, INTERSECT satu baris, EXCEPT dua baris.','Ketiganya bekerja ke bawah, bukan ke samping: kolomnya tetap, yang berubah adalah baris mana yang ikut.')

def sql_relasi():
    s=T(0,14,'Sebelum: semua dalam satu tabel','g-tb')+tabel(0,24,[78,92,104,86],['nama','departemen','kursus','penyedia'],[('Ayu','HR','Excel Lanjutan','Rakamin'),('Ayu','HR','SQL Dasar','Rakamin'),('Budi','IT','SQL Dasar','Rakamin'),('Citra','IT','SQL Dasar','Rakamin')],pil=(1,2,3),kol=(2,3))
    s+=T(0,172,'"SQL Dasar" dan "Rakamin" ditulis berulang.','g-ts')+T(0,189,'Salah ketik sekali, datanya jadi dua versi.','g-ts')
    s+=P('M374 86H404')
    s+=T(418,14,'karyawan','g-tb')+tabel(418,24,[44,66],['id','nama'],[('K1','Ayu'),('K2','Budi'),('K3','Citra')],t=24)
    s+=T(560,14,'kursus','g-tb')+tabel(560,24,[42,98],['id','nama'],[('C1','Excel Lanjutan'),('C2','SQL Dasar')],t=24)
    s+=T(478,140,'pendaftaran','g-tb')+tabel(478,150,[88,74],['karyawan_id','kursus_id'],[('K1','C1'),('K1','C2'),('K2','C2'),('K3','C2')],t=24)
    s+=P('M500 148V122','g-pan')+P('M604 148V100','g-pan')
    return bungkus(704,274,s,'Satu tabel besar dengan data berulang dipecah menjadi tabel karyawan, kursus, dan pendaftaran yang saling merujuk lewat id.','Setiap fakta ditulis di satu tempat saja. Tabel pendaftaran hanya menyimpan pasangan id.')

def sql_frame():
    b=[('Jan',6),('Feb',5),('Mar',4),('Apr',3),('Mei',2),('Jun',7)]; s=T(0,14,'masuk per bulan','g-tb')
    for i,(n,v) in enumerate(b): s+=R(0,24+i*28,150,24,'g-pil' if 1<=i<=3 else 'g-sel')+T(10,41+i*28,n,'g-tm')+T(136,41+i*28,v,'g-tm','end')
    s+=f'<rect class="g-bingkai" x="-3" y="49" width="156" height="86" rx="4"/>'+P('M160 92H196')
    s+=T(208,76,'ROWS BETWEEN 2 PRECEDING','g-tm')+T(208,94,'AND CURRENT ROW','g-tm')+T(208,116,'Untuk baris Apr, jendelanya Feb, Mar, Apr.','g-ts')+T(208,134,'(5 + 4 + 3) / 3 = 4,0','g-tb')
    s+=T(208,170,'Baris berikutnya, jendela turun satu langkah.','g-ts')+T(208,188,'Tidak ada baris yang hilang.','g-ts')
    return bungkus(520,200,s,'Jendela tiga baris bergerak turun satu baris setiap kali, dan rata-ratanya dihitung dari baris di dalam jendela.','Window function menghitung dari sekumpulan baris di sekitar baris sekarang, lalu hasilnya ditempel di baris itu.')

def sql_funnel():
    L=[('Screening CV',240),('Psikotes',144),('Interview HR',88),('Interview User',56),('Offering',33),('Diterima',26)]; s=''
    for i,(n,v) in enumerate(L):
        w=v/240*400; y=8+i*36; s+=T(108,y+18,n,'g-tm','end')+R(120,y,w,27,'g-pil' if n=='Diterima' else 'g-w1')+T(120+w+8,y+18,v,'g-tb')
        if i: s+=T(604,y+4,f'{L[i][1]/L[i-1][1]*100:.0f}% lanjut'.replace('.',','),'g-ts','end')
    return bungkus(610,226,s,'Corong rekrutmen: 240 pelamar, 144 psikotes, 88 interview HR, 56 interview user, 33 offering, 26 diterima.','Dua angka yang dibaca bersama: panjang batang (berapa yang tersisa) dan persentase lanjut (di tahap mana paling banyak yang gugur).')

def sql_indeks():
    s=T(0,14,'SCAN: dibaca satu per satu','g-tb')
    for i in range(60): s+=R((i%12)*20,26+(i//12)*20,16,16,'g-pil' if i==46 else 'g-w1' if i<46 else 'g-sel2')
    s+=T(0,146,'200.000 baris dibuka untuk menemukan 667.','g-ts')
    x=300; s+=T(x,14,'SEARCH: lewat indeks','g-tb')+R(x+120,28,100,24,'g-kep')+T(x+170,44,'0001 ... 0300','g-tk','middle')
    for i,(a,c) in enumerate((('0001-0099','g-sel2'),('0100-0199','g-pil'),('0200-0300','g-sel2'))): s+=R(x+i*115,72,104,24,c)+T(x+52+i*115,88,a,'g-tm','middle')+P(f'M{x+170} 53L{x+52+i*115} 70','g-pan' if i==1 else 'g-gar',i==1)
    for i in range(5): s+=R(x+115+i*21,116,17,17,'g-pil' if i==0 else 'g-w1')
    s+=P(f'M{x+150} 97L{x+124} 114')+T(x,158,'Tiga lompatan, lalu langsung ke barisnya.','g-ts')
    return bungkus(650,168,s,'Kiri: membaca semua kotak sampai ketemu. Kanan: turun lewat pohon indeks langsung ke kotak yang dicari.','Indeks bekerja seperti daftar isi di belakang buku. Kamu tidak membaca seluruh buku untuk mencari satu kata.')

def sql_bintang():
    s=R(235,70,170,104,'g-pil',5)+T(320,92,'fakta_headcount','g-tb','middle')+''.join(T(250,114+i*17,t,'g-tm') for i,t in enumerate(('bulan_id','karyawan_id','departemen_id','gaji, aktif')))
    for x,y,n,k,p in ((0,0,'dim_tanggal','bulan, kuartal, tahun','M150 44L234 88'),(0,158,'dim_karyawan','nama, level, gender','M150 178L234 146'),(480,0,'dim_departemen','nama, kepala','M480 44L406 88'),(480,158,'dim_level','urutan, golongan','M480 178L406 146')): s+=R(x,y,160,50,'g-w1',5)+T(x+12,y+21,n,'g-tb')+T(x+12,y+39,k,'g-ts')+P(p,'g-pan')
    return bungkus(640,212,s,'Tabel fakta di tengah dikelilingi empat tabel dimensi.','Skema bintang. Tabel fakta menyimpan kejadian dan angka, tabel dimensi menyimpan keterangan untuk menyaring dan mengelompokkan.')

def sql_pulau():
    B=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']; ada=[0,2,3,4,6,7,8,9,10]; s=T(0,14,'Bulan yang ada karyawan keluar (2026)','g-tb'); w={0:'g-w1',2:'g-w2',6:'g-pil'}; k='g-w1'
    for i,b in enumerate(B):
        if i in ada and i-1 not in ada: k=w[i]
        s+=R(i*52,26,46,30,k if i in ada else 'g-sel2')+T(i*52+23,45,b,'g-tm','middle')
    s+=T(-2,82,'','g-ts')
    n=0
    for i in ada: n+=1; s+=T(i*52+23,80,n,'g-tm','middle')+T(i*52+23,102,i+1-n,'g-tb','middle')
    s+=T(630,80,'nomor urut','g-ts')+T(630,102,'bulan dikurangi nomor','g-ts')
    return bungkus(760,112,s,'Bulan berurutan dengan nomor urut di bawahnya. Selisih bulan dan nomor urut sama untuk bulan yang berurutan.','Bulan yang berurutan punya selisih yang sama (0, 1, 2). Angka selisih itu yang dipakai untuk mengelompokkan.')

def semua():
    import pandas as pd, numpy as np, pathlib
    k=pd.read_excel(pathlib.Path(__file__).resolve().parent.parent/'latihan/latihan-people-analytics.xlsx',sheet_name='Karyawan'); a=k[k.Status=='Aktif']
    m,c=np.polyfit(a.Jam_Pelatihan_2026,a.Skor_Engagement,1)
    aw=k[(k.Tanggal_Masuk<'2026-01-01')&(k.Tanggal_Keluar.isna()|(k.Tanggal_Keluar>='2026-01-01'))].groupby('Departemen').size()
    t=(k[k.Tanggal_Keluar>='2026-01-01'].groupby('Departemen').size()/((aw+a.groupby('Departemen').size())/2)*100).sort_values(ascending=False)
    khusus={'da_hist':lambda:da_hist({int(x):int(y) for x,y in a.Hari_Absen_2026.value_counts().items()}),'da_scatter':lambda:da_scatter(list(zip(a.Jam_Pelatihan_2026,a.Skor_Engagement)),m,c),'hr_turnover':lambda:hr_turnover(list(t.items()))}
    out={}
    for n,f in list(globals().items()):
        if n.split('_')[0] in('sql','py','da','hr') and callable(f): out[n]=khusus.get(n,f)()
    return out
