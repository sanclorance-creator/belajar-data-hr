"""PNG hasil render (hasil/ dan ayun/) -> WebP untuk situs. Jalankan setelah semua.sh."""
import sys, os, glob
from PIL import Image
AK=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(AK,'..','..','assets','batu'); os.makedirs(D,exist_ok=True)
B=sys.argv[1:] or ['bacan','spiritus','wonogiri','raflesia','belimbing','kecubung','kalimaya','pancawarna','solar','es']; n=0; kurang=[]
for b in B:
    for t in range(5):
        for m in ('studio','senter'):
            f=f'{AK}/hasil/{b}-{t}-{m}.png'
            if not os.path.exists(f):
                kurang.append(f'{b}-{t}-{m}'); f=f'{AK}/tes/b-{t}-{m}.png'
            im=Image.open(f).convert('RGBA')
            if im.width!=720: im=im.resize((720,720),Image.LANCZOS)
            a=im.getchannel('A'); a=a.point(lambda v: 0 if v<4 else v); im.putalpha(a)
            nm=f'{D}/{b}-{t}'+('-senter' if m=='senter' else '')
            im.save(nm+'.webp',quality=84 if m=='studio' else 78,alpha_quality=90,method=6); n+=1
            if m=='studio':
                bb=a.point(lambda v: 255 if v>24 else 0).getbbox(); cx,cy=(bb[0]+bb[2])/2,(bb[1]+bb[3])/2; s=max(bb[2]-bb[0],bb[3]-bb[1])/2*1.04; im.crop((int(cx-s),int(cy-s),int(cx+s),int(cy+s))).resize((240,240),Image.LANCZOS).save(nm+'-k.webp',quality=84,alpha_quality=90,method=6)
    P=sorted(glob.glob(f'{AK}/ayun/{b}-*.png'))
    if len(P)==13:
        s=440; L=Image.new('RGBA',(s*4,s*4),(0,0,0,0))
        for i,p in enumerate(P): L.paste(Image.open(p).convert('RGBA'),((i%4)*s,(i//4)*s))
        L.save(f'{D}/ayun-{b}.webp',quality=82,alpha_quality=88,method=6)
print(n,'gambar, pengganti sementara:',len(kurang),' '.join(kurang)[:300]); print(sum(os.path.getsize(x) for x in glob.glob(D+'/*'))//1024,'KB')
