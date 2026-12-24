"""Diagram penjelas konsep (SVG). Dipanggil dari materi dengan {{gambar:nama}}.
Warna ikut tema halaman lewat kelas g-* di batu.css."""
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

def kotak(x, y, w, h, judul, ket='', c='g-w1', tengah=False):
    """Kotak berjudul. ket boleh beberapa baris, dipisah \\n."""
    b = [k for k in ket.split('\n') if k]; tx, a = (x+w/2, 'middle') if tengah else (x+12, 'start')
    y0 = y+h/2-len(b)*8.5+5 if tengah else y+21
    return R(x,y,w,h,c,5)+T(tx,y0,judul,'g-tb',a)+''.join(T(tx,y0+18+i*16,k,'g-ts',a) for i,k in enumerate(b))

def py_alur():
    s=''.join(R(4+i*6,40+i*6,86,70,'g-sel2',4) for i in range(2))+R(16,52,86,70,'g-w1',4)+T(59,84,'9 CSV','g-tb','middle')+T(59,102,'satu per bulan','g-ts','middle')
    for i,(j,k,c) in enumerate((('Baca','glob, concat','g-sel'),('Periksa','kosong, dobel','g-pil'),('Hitung','groupby','g-sel'),('Tulis','xlsxwriter','g-sel'))):
        x=140+i*108; s+=kotak(x,56,92,62,j,k,c,True)+(P(f'M{x-14} 87H{x-3}') if i else P('M106 87H137'))
    s+=P('M556 87H574')+R(578,46,62,82,'g-w2',4)+T(609,84,'Excel','g-tb','middle')+T(609,102,'siap kirim','g-ts','middle')
    s+=P('M294 122V152','g-gar')+T(294,170,'ada masalah: berhenti, tulis ke catatan.log','g-ts','middle')+T(330,18,'Task Scheduler menjalankannya tiap tanggal 1','g-ts','middle')+P('M140 28H540','g-gar',False)+P('M140 28V50','g-gar')
    return bungkus(644,180,s,'Alur laporan otomatis: sembilan CSV dibaca, diperiksa, dihitung, lalu ditulis ke Excel. Kalau ada masalah, skrip berhenti dan mencatatnya.','Satu skrip menangani semuanya. Pemeriksaan berada sebelum hitungan, supaya data yang rusak tidak pernah sampai ke laporan.')

def py_latihuji():
    s=T(0,16,'Sekali bagi','g-tb'); w=5.6
    s+=R(0,28,70*w,34,'g-sel2')+T(35*w,50,'data latih 70%','g-t','middle')+R(70*w+3,28,30*w-3,34,'g-pil')+T(85*w,50,'data uji 30%','g-t','middle')
    s+=T(0,96,'Cross-validation, lima lipatan','g-tb')
    for i in range(5):
        for k in range(5): s+=R(k*112,108+i*24,109,20,'g-pil' if k==i else 'g-sel2')
        s+=T(574,122+i*24,f'nilai ke-{i+1}','g-ts')
    return bungkus(640,232,s,'Data dibagi jadi bagian latih dan uji. Pada cross-validation bagian ujinya bergantian lima kali.','Bagian berwarna tidak pernah dilihat model saat belajar. Dengan lima lipatan, setiap orang dapat giliran jadi penguji tepat satu kali.')

def py_matriks():
    s=T(240,16,'Ditebak bertahan','g-ts','middle')+T(420,16,'Ditebak keluar','g-ts','middle')
    for y,t in ((62,'Sebenarnya'),(146,'Sebenarnya')): s+=T(140,y,t,'g-ts','end')
    s+=T(140,80,'bertahan','g-tb','end')+T(140,164,'keluar','g-tb','end')
    for x,y,n,k,c in ((156,28,33,'benar','g-sel2'),(336,28,10,'alarm palsu','g-w1'),(156,112,2,'terlewat','g-w1'),(336,112,5,'tertangkap','g-pil')): s+=R(x,y,168,76,c,5)+f'<text x="{x+84}" y="{y+40}" text-anchor="middle" style="font-size:25px;font-weight:650">{n}</text>'+T(x+84,y+60,k,'g-ts','middle')
    s+=P('M156 200H504','g-grs',False)+T(156,222,'recall = 5 / (5 + 2) = 71%','g-tm')+P('M516 28V188','g-grs',False)+T(528,98,'precision','g-tm')+T(528,116,'5 / (5 + 10)','g-tm')+T(528,134,'= 33%','g-tm')
    return bungkus(640,232,s,'Tabel tebakan: 33 benar bertahan, 10 alarm palsu, 2 terlewat, 5 tertangkap.','Recall membaca baris bawah: dari yang benar-benar keluar, berapa yang tertangkap. Precision membaca kolom kanan: dari yang ditandai, berapa yang benar.')

def py_git():
    s=P('M40 60H600','g-grs',False)+P('M200 60C240 60 230 130 270 130H390C430 130 420 60 460 60','g-pan',False)
    for x,t,k,a,kx in ((40,'awal','README','start',30),(200,'rumus','turnover + tes','end',206),(460,'gabung','git merge','start',466),(600,'rilis','git push','end',611)): s+=C(x,60,11,'g-isi')+T(x if a!='start' or x>99 else 30,38,t,'g-tb','middle' if x in(200,460) else a)+T(kx,92,k,'g-ts',a)
    for x,t in ((290,'coba'),(370,'perbaiki')): s+=C(x,130,9,'g-pil')+T(x,158,t,'g-ts','middle')
    s+=T(330,112,'cabang coba-model','g-ts','middle')+T(330,50,'main','g-ts','middle')
    return bungkus(640,170,s,'Garis main berisi titik simpan. Cabang coba-model berpisah lalu digabung kembali.','Setiap titik adalah commit, keadaan yang bisa kamu datangi lagi. Percobaan dikerjakan di cabang, jadi garis utama selalu bisa dipakai.')

def py_proyek():
    s=kotak(0,58,112,62,'data/mentah','kantor.db','g-sel2')+P('M114 89H138')+kotak(142,48,132,82,'siapkan.py','periksa\nhitung','g-pil')+P('M276 89H300')+kotak(304,58,120,62,'data/bersih','tanpa nama, gaji','g-sel2')+P('M426 89H450')+kotak(454,48,96,82,'app.py','tampilkan','g-w1')+P('M552 89H574')
    s+=T(610,84,'pembaca','g-tb','middle')+T(610,102,'di browser','g-ts','middle')+P('M208 170V134','g-gar')+kotak(128,174,160,44,'tests/','','g-w1')+T(178,195,'menjaga rumusnya','g-ts')
    return bungkus(644,222,s,'Data mentah diproses siapkan.py jadi data bersih, lalu ditampilkan app.py. Tes menjaga rumus di siapkan.py.','Satu file untuk menghitung, satu file untuk menampilkan. Data pribadi berhenti di kotak paling kiri.')

def da_gabung():
    s=''
    for i,(b,n) in enumerate((('2026-01',29),('2026-02',26),('2026-03',21))): s+=tabel(0,4+i*72,[92,84],[f'pelamar-{b[5:]}','sumber'],[(f'{n} baris','...')],t=24)
    s+=T(86,226,'dan enam file lagi','g-ts','middle')+P('M190 100H246')+T(218,88,'Combine','g-ts','middle')
    s+=tabel(262,24,[150,110,110],['Source.Name','kandidat_id','sumber'],[('pelamar-2026-01','KDT-126','Referral'),('pelamar-2026-01','KDT-137','Referral'),('pelamar-2026-02','KDT-009','LinkedIn'),('pelamar-2026-03','KDT-132','Jobstreet')],kol=(0,))+T(447,176,'240 baris','g-tb','middle')+T(447,196,'file bulan depan ikut masuk saat Refresh','g-ts','middle')
    return bungkus(640,234,s,'Tiga dari sembilan file ditumpuk jadi satu tabel berisi 240 baris, dengan kolom Source.Name.','Kolom Source.Name mencatat asal tiap baris. Kalau ada angka yang aneh, kamu tahu file mana yang harus dibuka.')

def da_bintang():
    s=R(228,62,184,124,'g-pil',5)+T(320,84,'Penjualan','g-tb','middle')+''.join(T(244,106+i*18,t,'g-tm') for i,t in enumerate(('Tanggal','Toko_ID','Produk_ID','Jumlah, Harga')))
    for x,y,n,k,p,a,b in ((0,8,'Kalender','tahun, bulan, Ramadan','M170 34L226 84',(178,34),(214,66)),(0,170,'Toko','cabang, kabupaten','M170 196L226 150',(178,212),(210,180)),(470,88,'Produk','kategori, harga modal','M470 114L414 122',(456,106),(424,112))): s+=R(x,y,170,52,'g-w1',5)+T(x+12,y+22,n,'g-tb')+T(x+12,y+40,k,'g-ts')+P(p)+T(*a,'1','g-tb','middle')+T(*b,'*','g-tb','middle')
    return bungkus(640,232,s,'Tabel Penjualan di tengah terhubung ke Kalender, Toko, dan Produk.','Sisi 1 ada di tabel keterangan, sisi bintang di tabel penjualan. Memilih satu kategori di Produk otomatis menyaring penjualannya.')

def da_konteks():
    k=['Minuman','Makanan','Sembako']; s=T(0,16,'PivotTable','g-tb')+tabel(0,28,[86,66,66,66],['','2024','2025','2026'],[(k[0],'','','241,9'),(k[1],'','',''),(k[2],'','','')],pil=(0,),kol=(3,),t=30)
    s+=P('M286 74H336')+T(311,62,'melihat','g-ts','middle')+T(352,16,'Penjualan (5.025 baris)','g-tb')
    B=[('Kopi','2024',0),('Sirup','2026',1),('Beras','2026',0),('Teh','2026',1),('Biskuit','2025',0),('Susu','2026',1)]
    s+=tabel(352,28,[90,70,96],['produk','tahun','nilai'],[(a,b,'dihitung' if c else '') for a,b,c in B],pil=(1,3,5),redup=(0,2,4),t=26)
    return bungkus(640,216,s,'Sel Minuman 2026 di PivotTable hanya melihat baris penjualan minuman tahun 2026.','Rumus measure-nya sama untuk semua sel. Yang berbeda adalah baris mana yang terlihat dari sel itu.')

def da_ramadan():
    import json as J
    d=[45.7,46.0,73.8,64.6,48.2,41.1,61.4,49.6,55.0,53.1,55.6,68.8,54.6,48.3,90.7,47.1,67.7,48.2,58.9,54.1,64.2,65.6,71.1,73.0,69.2,91.5,100.5,69.6,53.9,74.4,82.5,78.8,79.8,76.6]; r={2:20,3:9,14:30,25:10,26:19}
    X=lambda i: 34+i*17.6; Y=lambda v: 196-v*1.62; s=''
    for v in (0,50,100): s+=P(f'M34 {Y(v):g}H632','g-put',False)+T(28,Y(v)+4,v,'g-ts','end')
    for i,v in enumerate(d): s+=R(X(i),Y(v),13.4,196-Y(v),'g-isi' if i in r else 'g-sel2',2)
    for i,t in ((0,'2024'),(12,'2025'),(24,'2026')): s+=T(X(i),216,t,'g-tb')+P(f'M{X(i)-3:g} 26V200','g-put',False)
    for i,t in ((2.5,'Mar–Apr'),(14,'Mar'),(25.5,'Feb–Mar')): s+=T(X(i)+6.7,24,t,'g-ts','middle')
    return bungkus(640,222,s,'Penjualan 34 bulan. Puncaknya berpindah dari Maret-April 2024, Maret 2025, ke Februari-Maret 2026.','Penjualan per bulan dalam juta rupiah. Batang berwarna adalah bulan yang berisi hari Ramadan, dan letaknya maju setiap tahun.')

def da_pohon():
    s=kotak(0,92,128,54,'Penjualan','-17,5%','g-pil')
    for y,j,k,c in ((28,'Jumlah nota','-5%','g-sel2'),(156,'Nilai per nota','-13%','g-pil')): s+=kotak(176,y,130,54,j,k,c)+P(f'M130 119C156 119 150 {y+27} 173 {y+27}')
    for y,j,c,a in ((0,'Pelanggan baru','g-sel2',55),(56,'Seberapa sering datang','g-sel2',55),(128,'Minuman dan makanan','g-pil',183),(184,'Sembako','g-sel2',183),(240,'Harga dan diskon','g-sel2',183)): s+=R(358,y,182,40,c,5)+T(370,y+25,j,'g-t')+P(f'M308 {a}C334 {a} 328 {y+20} 355 {y+20}')
    s+=T(552,142,'82% dari','g-ts')+T(552,158,'penurunan','g-ts')
    return bungkus(640,284,s,'Pohon pertanyaan: penjualan dipecah jadi jumlah nota dan nilai per nota, lalu dipecah lagi.','Setiap tingkat dipecah dengan hitungan, jadi tidak ada penyebab yang terlewat. Ikuti cabang yang turunnya paling besar.')

def hr_jabatan():
    s=R(228,84,184,56,'g-pil',5)+T(320,108,'Analisis jabatan','g-tb','middle')+T(320,126,'apa pekerjaannya sebenarnya','g-ts','middle')
    for x,y,j,k,p in ((0,8,'Rekrutmen','syarat yang memang perlu','M250 82L190 46'),(450,8,'Kinerja','KPI sesuai tugasnya','M390 82L450 46'),(0,168,'Pelatihan','yang belum dikuasai','M250 142L190 180'),(450,168,'Upah','sepadan dengan bobotnya','M390 142L450 180')): s+=kotak(x,y,190,50,j,k)+P(p)
    return bungkus(640,224,s,'Analisis jabatan menjadi dasar rekrutmen, kinerja, pelatihan, dan upah.','Satu pekerjaan di tengah memberi bahan untuk empat pekerjaan HR lainnya. Kalau yang di tengah salah, keempatnya ikut salah.')

def hr_payroll():
    s=''
    for i,(j,k,c) in enumerate((('Absensi','hadir, lembur','g-sel2'),('Kotor','pokok, tunjangan,\nlembur','g-w1'),('Potongan','PPh 21, BPJS','g-sel2'),('Periksa','orang lain\nyang mengecek','g-pil'),('Transfer','dan slip','g-w1'))):
        x=i*131; s+=kotak(x,24,113,82,j,k,c,True)+(P(f'M{x-16} 65H{x-3}') if i else '')
    s+=P('M449 110V140C449 152 440 156 430 156H200C190 156 187 150 187 142V112','g-gar')+T(318,176,'ada yang tidak cocok: kembali ke hitungan','g-ts','middle')
    return bungkus(640,186,s,'Alur payroll: absensi, hitung kotor, potongan, periksa, transfer.','Uang baru keluar setelah diperiksa orang yang berbeda. Memperbaiki sebelum transfer butuh menit, sesudahnya butuh minggu.')

def hr_aliran():
    s=R(216,8,208,112,'g-pil',6)+T(320,60,'179 orang','g-tb','middle')+T(320,80,'1 Desember 2026','g-ts','middle')
    s+=P('M44 38H212')+T(44,28,'+40 direkrut','g-tb')+T(44,58,'iklan, referral, kampus','g-ts')+P('M428 90H600')+T(600,80,'-24 keluar','g-tb','end')+T(600,110,'resign, kontrak habis','g-ts','end')
    s+=T(320,152,'Akhir 2027: 179 + 40 - 24 = 195 orang','g-tb','middle')
    return bungkus(640,162,s,'Karyawan bertambah lewat rekrutmen dan berkurang lewat yang keluar: 179 + 40 - 24 = 195.','Untuk bertambah 16 orang, perusahaan harus merekrut 40. Sisanya hanya mengganti yang pergi.')

def hr_struktur():
    def org(x,j,atas,cab,ket):
        g=T(x+92,16,j,'g-tb','middle')+R(x+52,28,80,26,'g-pil')+T(x+92,46,atas,'g-t','middle')
        for i,c in enumerate(cab): a=x+i*62; g+=R(a,84,59,26,'g-w1')+T(a+29.5,101,c,'g-ts','middle')+P(f'M{x+92} 54V69H{a+29.5}V84','g-put',False)
        return g+T(x+92,140,ket[0],'g-ts','middle')+T(x+92,157,ket[1],'g-ts','middle')
    s=org(0,'Fungsional','Direktur',('Keu','Sales','Gudang'),('menurut keahlian','satu atasan'))+org(228,'Divisional','Direktur',('Jakarta','Medan','Bali'),('menurut wilayah','satu atasan'))
    x=456; s+=T(x+92,16,'Matriks','g-tb','middle')
    for i in range(3): s+=T(x+66+i*46,40,('Keu','Sales','IT')[i],'g-ts','middle')+P(f'M{x+66+i*46} 46V118','g-put',False)
    for j in range(2): s+=T(x+34,75+j*36,f'Proyek {"AB"[j]}','g-ts','end')+P(f'M{x+40} {71+j*36}H{x+182}','g-put',False)+''.join(C(x+66+i*46,71+j*36,8,'g-isi') for i in range(3))
    s+=T(x+92,140,'keahlian dan proyek','g-ts','middle')+T(x+92,157,'dua atasan','g-ts','middle')
    return bungkus(646,166,s,'Tiga bentuk struktur: fungsional, divisional, dan matriks.','Semakin ke kanan, semakin luwes sekaligus semakin banyak koordinasinya. Pilih yang paling sederhana yang masih sanggup menjalankan strateginya.')

# ---------- Power BI: denah dan bagan buatan sendiri, bukan tangkapan layar ----------
def pb_ikon():
    s=R(0,0,336,212,'g-sel2',10)+R(14,14,96,44,'g-w1',5)+R(120,14,96,44,'g-w1',5)+R(226,14,96,44,'g-pil',5)
    s+=''.join(R(24,24+0*i,40,6,'g-w3',2) for i in (0,))+R(24,38,58,10,'g-kep',3)+R(130,24,40,6,'g-w3',2)+R(130,38,50,10,'g-kep',3)+R(236,24,40,6,'g-w3',2)+R(236,38,64,10,'g-kep',3)
    s+=R(14,70,202,128,'g-sel',5)+f'<path class="g-grs" d="M30 172L62 150L94 156L126 118L158 126L200 90"/>'+R(226,70,96,128,'g-sel',5)
    for i,w in enumerate((72,54,40,30,18)): s+=R(236,84+i*22,w,12,'g-pil' if i==0 else 'g-w1',3)
    return f'<svg viewBox="0 0 336 212" role="img" aria-label="Sketsa satu layar dashboard: tiga kartu, satu grafik garis, dan satu grafik batang.">{s}</svg>'

def pb_layar():
    s=R(0,0,700,372,'g-sel2',8)+R(8,8,684,42,'g-kep',5)+T(22,34,'Ribbon: Home, Insert, Modeling, View, Optimize, Help','g-tb')
    s+=R(8,58,44,306,'g-sel',5)
    for i,n in enumerate(('1','2','3','4','5')): s+=R(16,68+i*36,28,28,'g-pil' if i==0 else 'g-w1',4)+T(30,87+i*36,n,'g-tm','middle')
    s+=R(60,58,300,270,'g-sel',5)+T(210,180,'Kanvas','g-tb','middle')+T(210,199,'tempat visual ditaruh','g-ts','middle')+R(60,336,300,28,'g-w1',4)+T(74,355,'Halaman 1','g-ts')+T(158,355,'Halaman 2','g-ts')+T(244,355,'+','g-tb')
    for x,w,n,k in ((368,96,'Filters','saringan satu\nvisual, satu\nhalaman, atau\nsemuanya'),(472,108,'Visualizations','jenis visual,\nisi kolomnya,\ndan formatnya'),(588,104,'Data','daftar tabel,\nkolom, dan\nmeasure')):
        s+=R(x,58,w,306,'g-w1',5)+T(x+10,80,n,'g-tb')+''.join(T(x+10,102+i*17,b,'g-ts') for i,b in enumerate(k.split('\n')))
    return bungkus(700,372,s,'Denah layar Power BI Desktop: ribbon di atas, lima tombol tampilan di kiri, kanvas di tengah, dan panel Filters, Visualizations, dan Data di kanan.','Denah sederhana, bukan tangkapan layar. Tombol di kiri dari atas: 1 Report, 2 Table, 3 Model, 4 DAX query, 5 TMDL. Microsoft memperbarui tampilannya tiap bulan, jadi letak kecilnya bisa sedikit berbeda.')

def pb_alur():
    s=''
    for i,(a,b,c) in enumerate((('File atau\ndatabase','CSV, Excel, SQL','g-sel'),('Power Query','bersihkan','g-w1'),('Model','relasi, DAX','g-w1'),('Laporan','visual, halaman','g-pil'),('Power BI\nservice','bagikan, jadwal','g-sel'))):
        x=4+i*140; s+=R(x,34,116,78,c,6)+''.join(T(x+58,(62 if '\n' in a else 70)+j*17-(0 if '\n' in a else 0),k,'g-tb','middle') for j,k in enumerate(a.split('\n')))+T(x+58,102 if '\n' in a else 90,b,'g-ts','middle')
        if i: s+=P(f'M{x-22} 73H{x-4}')
    s+=P('M144 22H540','g-gar',False)+T(342,14,'semuanya di dalam Power BI Desktop, gratis','g-ts','middle')
    return bungkus(686,124,s,'Alur kerja Power BI: sumber data, Power Query, model, laporan, lalu Power BI service untuk berbagi.','Tiga langkah di tengah dikerjakan di laptopmu. Langkah terakhir butuh akun kantor atau kampus, dan dibahas di level Senior.')

def pb_model():
    K=[(0,8,'kota','kota (kunci)\nwilayah'),(0,150,'Kalender','Tanggal (kunci)\nTahun, Bulan'),(196,8,'pelanggan','pelanggan_id (kunci)\nkota, kode_promo'),(392,78,'pesanan','pesanan_id (kunci)\npelanggan_id, tanggal\nstatus, ongkir'),(566,8,'produk','produk_id (kunci)\nkategori, harga_modal'),(566,150,'item_pesanan','pesanan_id, produk_id\njumlah, harga_satuan'),(196,214,'iklan_harian','tanggal, kampanye\nbiaya, pesanan')]
    s=''
    for x,y,n,k in K: s+=kotak(x,y,154,56+16*k.count('\n')-8,n,k,'g-pil' if n in ('item_pesanan','pesanan','iklan_harian') else 'g-w1')
    for d,a,b in (('M154 36H192',(160,30,'1'),(184,30,'*')),('M350 40L390 92',(356,36,'1'),(376,92,'*')),('M154 176L390 122',(160,168,'1'),(376,140,'*')),('M154 200L192 236',(166,202,'1'),(178,246,'*')),('M546 126L564 164',(550,122,'1'),(550,170,'*')),('M642 72V146',(648,86,'1'),(648,142,'*'))):
        s+=P(d)+T(a[0],a[1],a[2],'g-tb')+T(b[0],b[1],b[2],'g-tb')
    return bungkus(724,286,s,'Model toko online: kota ke pelanggan ke pesanan ke item pesanan, produk ke item pesanan, Kalender ke pesanan dan ke iklan harian. Semua panah dari sisi satu ke sisi banyak.','Panah menunjukkan arah saringan, dari sisi 1 ke sisi *. Kotak yang lebih terang adalah tabel kejadian, sisanya tabel keterangan.')

def pb_konteks():
    s=T(0,14,'[Penjualan] di satu sel matriks','g-tb')
    for i,(a,b) in enumerate((('Slicer','Tahun = 2026'),('Baris','kategori = Dapur'),('Kolom','wilayah = Jawa'),('Filters','kanal = Aplikasi'))): s+=R(0,28+i*40,196,32,'g-w1',5)+T(12,48+i*40,a,'g-ts')+T(70,48+i*40,b,'g-tm')+P(f'M200 {44+i*40}L262 {92+i*8}','g-pan')
    s+=R(268,64,150,84,'g-pil',6)+T(343,98,'baris yang','g-tb','middle')+T(343,116,'masih tersisa','g-tb','middle')+P('M422 106H458')+R(464,64,150,84,'g-sel',6)+T(539,98,'rumusnya','g-tb','middle')+T(539,116,'dihitung di sini','g-tb','middle')
    return bungkus(620,192,s,'Slicer, baris, kolom, dan panel Filters menyaring tabel dulu. Rumus measure baru dihitung dari baris yang tersisa.','Konteks saringan: semua saringan yang sedang berlaku di satu sel. CALCULATE mengubahnya dari dalam rumus.')

def pb_tata():
    s=R(0,0,640,336,'g-sel2',8)
    s+=T(18,28,'Penjualan pulih setelah stok kembali, pembatalan masih tinggi','g-tb')+T(622,28,'data sampai 30 Nov','g-ts','end')
    for i,(n,k) in enumerate((('Penjualan','lalu: tahun lalu'),('Margin','lalu: bulan lalu'),('Pembatalan','batas: 5%'),('Retur','batas: 5%'))): s+=kotak(16+i*153,44,146,62,n,k,'g-pil' if i==2 else 'g-w1')
    s+=R(16,118,376,204,'g-sel',5)+T(30,142,'Tren utama','g-tb')+f'<path class="g-grs" d="M34 286L94 262L154 268L214 226L274 240L334 206L378 186"/>'
    s+=R(404,118,220,96,'g-sel',5)+T(418,142,'Di mana terjadinya','g-tb')+R(418,156,150,12,'g-pil',3)+R(418,174,96,12,'g-w1',3)+R(418,192,64,12,'g-w1',3)
    s+=R(404,226,220,96,'g-sel',5)+T(418,250,'Siapa yang ditelepon','g-tb')+T(418,274,'Pembatalan: Mbak Sinta','g-ts')+T(418,292,'Retur: Pak Hadi','g-ts')
    return bungkus(640,336,s,'Tata letak satu layar: judul berisi temuan, empat kartu, grafik tren di kiri bawah, dan rincian di kanan bawah.','Dibaca dari kiri atas ke kanan bawah: kabar utama, angka kunci, lalu rinciannya. Satu kartu disorot karena melewati batasnya.')

def pb_rls():
    s=T(0,14,'Satu laporan, tiga orang','g-tb')
    for i,(n,k,b,c) in enumerate((('Bu Ratna','direksi, tanpa peran',(1,1,1,1,1),'g-w1'),('Manajer Jawa','wilayah = Jawa',(1,1,0,0,0),'g-w1'),('Manajer Sumatera','wilayah = Sumatera',(0,0,1,1,0),'g-w1'))):
        x=i*212; s+=kotak(x,28,196,52,n,k,c)+P(f'M{x+98} 82V100')
        for j,(w,a) in enumerate(zip(('Jawa','Jawa','Sumatera','Sumatera','Bali'),b)): s+=f'<g class="g{"" if a else " g-redup"}">'+R(x,104+j*28,196,24,'g-pil' if a else 'g-sel')+T(x+12,120+j*28,w if a else 'tidak terlihat','g-tm')+'</g>'
    return bungkus(620,248,s,'Tiga orang membuka laporan yang sama. Direktur melihat semua baris, manajer hanya melihat baris wilayahnya.','Row-level security menyaring baris sebelum measure dihitung. Laporannya tetap satu file.')

def semua():
    import pandas as pd, numpy as np, pathlib
    k=pd.read_excel(pathlib.Path(__file__).resolve().parent.parent/'latihan/latihan-people-analytics.xlsx',sheet_name='Karyawan'); a=k[k.Status=='Aktif']
    m,c=np.polyfit(a.Jam_Pelatihan_2026,a.Skor_Engagement,1)
    aw=k[(k.Tanggal_Masuk<'2026-01-01')&(k.Tanggal_Keluar.isna()|(k.Tanggal_Keluar>='2026-01-01'))].groupby('Departemen').size()
    t=(k[k.Tanggal_Keluar>='2026-01-01'].groupby('Departemen').size()/((aw+a.groupby('Departemen').size())/2)*100).sort_values(ascending=False)
    khusus={'da_hist':lambda:da_hist({int(x):int(y) for x,y in a.Hari_Absen_2026.value_counts().items()}),'da_scatter':lambda:da_scatter(list(zip(a.Jam_Pelatihan_2026,a.Skor_Engagement)),m,c),'hr_turnover':lambda:hr_turnover(list(t.items()))}
    out={}
    for n,f in list(globals().items()):
        if n.split('_')[0] in('sql','py','da','hr','pb') and callable(f): out[n]=khusus.get(n,f)()
    return out
