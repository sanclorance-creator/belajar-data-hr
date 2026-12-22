"""Gambar sampul tiap modul: bidang datar 120x120, digambar dari benda yang dibahas modulnya.
Kelas warna diatur di buku.css: p = kertas, s = bayangan sampul, a = aksen."""
import math

def r(x, y, w, h, c, rx=0, extra=""): return f'<rect class="{c}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"' + (f' rx="{rx:g}"' if rx else '') + f'{extra}/>'
def o(x, y, q, c): return f'<circle class="{c}" cx="{x:g}" cy="{y:g}" r="{q:g}"/>'
def path(d, c, w=None): return f'<path class="{c}" d="{d}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def orang(x, y, k, c):  # kepala + bahu
    return o(x, y, 7*k, c) + path(f'M{x-12*k:g} {y+25*k:g}a{12*k:g} {15*k:g} 0 0 1 {24*k:g} 0z', c)

def mulai():
    return path('M18 102C18 70 60 92 60 62S102 50 102 20', 'gp', 5) + o(18,102,9,'t-da') + o(54,79,9,'t-sq') + o(72,46,9,'t-py') + o(102,20,9,'t-hr')
def da01():
    return ''.join(r(16+i*15, 92-h, 11, h, 's') for i,h in enumerate([22,38,30,56,46,68])) + o(66,52,25,'gp6') + ''.join(r(x,y,11,h,'p') for x,y,h in [(46,62,8),(61,40,34),(76,47,20)]) + path('M85 71l19 19','gp',9)
def da02():
    s=''.join(r(14+i*19,14+j*19,17,17,'p' if j==0 or i==0 else 's') for i in range(5) for j in range(5))
    return s + r(51,51,19,19,'a') + '<rect class="ga" x="51" y="51" width="19" height="19" style="stroke-width:4"/>' + r(67,67,8,8,'p')
def da03():
    s=''.join(r(20,14+i*15,34,12,'p') for i in range(5)) + path('M60 20h12v60h-12','gp',4)+ path('M72 50h12','gp',4)
    return s + r(14,96,92,12,'s') + r(84,36,22,28,'a')
def da04():
    s=''.join(r(14,16+i*18,32,13,'a' if i==3 else 's') for i in range(5))+''.join(r(74,16+i*18,32,13,'a' if i==1 else 's') for i in range(5))
    return s + path('M46 76.500C62 76.500 58 40.500 74 40.500','gp',4)+o(46,76.5,4.5,'p')+o(74,40.5,4.5,'p')
def da05():
    s=''.join(f'<rect class="s" x="{x}" y="{y}" width="17" height="17" transform="rotate({a} {x+8} {y+8})"/>' for x,y,a in [(12,16,18),(33,30,-24),(14,46,40),(36,60,12),(10,76,-15),(34,88,30)])
    return s+''.join(r(68+i*21,18+j*21,18,18,'p' if (i+j) else 'a') for i in range(2) for j in range(4))
def da06():
    s=r(14,14,24,18,'s')+''.join(r(42+i*22,14,19,18,'p') for i in range(3))+''.join(r(14,36+j*24,24,20,'p') for j in range(3))
    q=[[4,7,3],[9,5,8],[3,10,6]]
    return s+''.join(o(51.5+i*22,46+j*24,q[j][i],'a' if q[j][i]==10 else 's2') for i in range(3) for j in range(3))
def da07():
    h=[30,46,38,60,52]
    return ''.join(r(16+i*18,100-v,13,v,'s') for i,v in enumerate(h))+path('M22 58L40 44L58 52L76 26L94 32','gp',5)+o(76,26,7,'a')+r(12,102,96,4,'p')
def da08():
    h=[6,14,28,50,66,58,38,22,12,6]
    return ''.join(r(13+i*9.6,98-v,8,v,'a' if i==4 else 'p') for i,v in enumerate(h))+r(12,100,96,4,'s')
def da09():
    return ''.join(r(14+i*19,94-i*16,19,12+i*16,'p' if i%2==0 else 's') for i in range(5))+path('M99 30V8','gp',4)+path('M99 8h-22l6 7-6 7h22z','a')
def sq01():
    s=r(16,16,88,13,'s')
    for j in range(5):
        pilih=j in(1,3)
        s+=''.join(r(16+i*30,33+j*15,28,12,'a' if pilih and i==0 else 'p' if pilih else 's') for i in range(3))
    return s
def sq02():
    s=''
    for g,(n,c) in enumerate([(5,'p'),(3,'a'),(4,'p')]):
        s+=''.join(r(15+g*32,84-i*14,26,11,c) for i in range(n))+r(15+g*32,99,26,5,'s')
    return s
def sq03():
    s=''.join(r(12,20+i*17,34,13,'p') for i in range(5))+''.join(r(74,28+i*24,34,15,'a' if i<2 else 's') for i in range(3))
    for a,b in [(0,0),(1,1),(2,0),(3,1)]: s+=path(f'M46 {26.5+a*17}C60 {26.5+a*17} 60 {35.5+b*24} 74 {35.5+b*24}','gp',3)
    return s
def sq04():
    s=''.join(r(18,14+i*13,84,9,'s') for i in range(7))+r(12,36,96,41,'jendela')
    return s+''.join(r(18,40+i*13,84-i*22,9,'p' if i else 'a') for i in range(3))+'<rect class="gp" x="12" y="35" width="96" height="44" style="stroke-width:4"/>'
def py01():
    s=r(16,18,52,9,'p')+r(32,35,60,9,'s')+r(48,52,44,9,'a')+r(48,69,30,9,'s')+r(16,90,40,9,'p')
    return s+path('M24 32v41h14','gp',4)+path('M38 67l8 6-8 6z','p')
def py02():
    s=''.join(r(36+i*24,14,21,14,'p') for i in range(3))+''.join(r(14,32+j*15,18,12,'a') for j in range(5))
    return s+''.join(r(36+i*24,32+j*15,21,12,'s') for i in range(3) for j in range(5))
def py03():
    s=''.join(r(12,16+i*32,26,24,c) for i,c in enumerate(['p','a','s']))
    for i in range(3): s+=path(f'M38 {28+i*32}C58 {28+i*32} 56 60 76 60','gp',4)
    return s+r(76,34,30,16,'p')+r(76,52,30,16,'a')+r(76,70,30,16,'s')
def py04():
    pts=[(24,86),(33,72),(38,90),(46,68),(52,78),(60,58),(66,66),(72,46),(80,56),(86,36),(95,44),(98,26)]
    return path('M16 14v90h90','gp',4)+path('M22 92L102 28','ga',5)+''.join(o(x,y,4.6,'s' if i%3 else 'p') for i,(x,y) in enumerate(pts))
def hr01():
    return path('M60 40v18M24 74v-16h72v16M60 58v16','gp',3.5)+orang(60,18,.85,'a')+orang(24,78,.85,'p')+orang(60,78,.85,'p')+orang(96,78,.85,'p')
def hr02():
    s=''
    for j,n in enumerate([7,5,3,1]): s+=''.join(orang(60+(i-(n-1)/2)*15,20+j*24,.5,'a' if n==1 else 'p' if j%2 else 's') for i in range(n))
    return s
def hr03():
    return r(38,86,44,8,'p')+path('M42 94h36l-5 18h-26z','p')+path('M60 86V34','gs',5)+path('M60 62C36 62 30 46 28 34 48 34 60 44 60 62z','p')+path('M60 46C82 46 90 30 92 16 72 16 60 28 60 46z','a')
def hr04():
    return ''.join(r(16+i*30,16+j*30,27,27,'a' if (i,j)==(2,0) else 'p' if i+2-j>=2 and (i,j)!=(2,0) and i-j>=0 else 's') for i in range(3) for j in range(3))
def hr05():
    s=''
    for g,n in enumerate([3,5,8]): s+=''.join(f'<rect class="{"a" if i==n-1 else "p" if i%2 else "s"}" x="{14+g*33}" y="{95-i*10}" width="27" height="8" rx="4"/>' for i in range(n))
    return s
def hr06():
    s=path('M17 21h58v34H39l-11 10V55H17z','p bulat')+path('M49 75h54v24h-8v9l-10-9H49z','a bulat')
    return s+''.join(o(28+i*12,38,3.6,'s') for i in range(4))+path('M58 84h36M58 92h22','gs',3.5)
def hr07():
    s=''
    pergi={(1,2),(3,1),(4,3),(4,1),(3,3)}
    for i in range(5):
        for j in range(4): s+=orang(20+i*20,18+j*25,.55,'a' if (i,j) in pergi else 'p')
    return s
def hr08():
    return r(14,40,92,62,'p')+path('M44 40V26h32v14','gp',6)+r(14,64,92,5,'s')+r(52,58,16,17,'a')
def kj():
    return o(38,60,24,'p')+o(38,60,10,'lubang')+r(60,54,46,12,'p')+r(84,66,9,14,'p')+r(98,66,8,20,'a')

PETA={'00':mulai,'KJ':kj}
for t in ('da','sq','py','hr'):
    for n in range(1,10):
        f=globals().get(f'{t}0{n}')
        if f: PETA[f'{t}-0{n}']=f

def svg(kunci, kelas="sampul-gbr"):
    return f'<svg class="{kelas}" viewBox="0 0 120 120" aria-hidden="true" focusable="false">{PETA[kunci]()}</svg>'
