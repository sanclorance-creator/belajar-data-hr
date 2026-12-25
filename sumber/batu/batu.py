"""Render batu akik. Pakai: python batu.py <batu> <tahap 0-4> <studio|senter> <ukuran> <spp> <keluar.png> [sudut,sudut,...]"""
import bpy, sys, math, numpy as np
from mathutils import noise, Vector
batu, tahap, mode, ukuran, spp, keluar = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
sudut = [float(x) for x in sys.argv[7].split(',')] if len(sys.argv)>7 else [0.0]; putar = sudut[0]
# warna: inti, gelap, susu (kabut), kepadatan, kerak, cahaya senter
W = {
 'bacan':    dict(inti=(.020,.86,.46), gelap=(.004,.30,.22), susu=(.55,1.0,.80), pd=1.15, kerak=(.17,.125,.085), seed=3.1,  alas=[(.0,(.002,.07,.055)),(.36,(.004,.20,.13)),(.50,(.012,.48,.27)),(.62,(.05,.70,.42)),(.74,(.45,.93,.70)),(.80,(.02,.42,.26))], sk=(1.25,1.0)),
 'spiritus': dict(inti=(.10,.30,1.0), gelap=(.03,.09,.75), susu=(.62,.76,1.0), pd=1.05, kerak=(.20,.19,.19), seed=11.7, alas=[(.0,(.006,.02,.22)),(.34,(.02,.07,.55)),(.50,(.05,.19,.92)),(.63,(.22,.42,1.0)),(.74,(.72,.84,1.0)),(.82,(.08,.24,.92))], sk=(1.1,1.6)),
 'wonogiri': dict(inti=(1.0,.36,.012), gelap=(.95,.13,.004), susu=(1.0,.72,.30), pd=.95, kerak=(.23,.15,.085), seed=23.4, alas=[(.0,(.45,.045,.001)),(.34,(.85,.14,.002)),(.50,(1.0,.33,.008)),(.62,(1.0,.52,.04)),(.73,(1.0,.80,.34)),(.80,(1.0,.36,.012))], sk=(1.0,2.2)),
 'raflesia': dict(inti=(1.0,.040,.018), gelap=(.55,.006,.010), susu=(1.0,.42,.30), pd=1.10, kerak=(.18,.115,.10), seed=37.9, alas=[(.0,(.10,.001,.003)),(.36,(.36,.004,.006)),(.50,(.82,.018,.010)),(.62,(1.0,.10,.03)),(.72,(1.0,.72,.58)),(.79,(.85,.03,.014))], sk=(1.35,1.3)),
 # enam batu untuk petak baru; 'isi' = urutan warna di dalam batu (kalimaya dan pancawarna memang berwarna banyak)
 'belimbing': dict(inti=(1.0,.66,.02), gelap=(.80,.38,.004), susu=(1.0,.93,.55), pd=1.0, kerak=(.21,.17,.09), seed=51.2, alas=[(.0,(.30,.12,.001)),(.34,(.72,.36,.003)),(.50,(1.0,.62,.02)),(.62,(1.0,.80,.12)),(.73,(1.0,.94,.55)),(.80,(.95,.55,.02))], sk=(1.1,1.4)),
 'kecubung': dict(inti=(.42,.10,1.0), gelap=(.13,.012,.52), susu=(.82,.62,1.0), pd=1.0, kerak=(.19,.17,.19), seed=64.5, alas=[(.0,(.05,.004,.20)),(.34,(.16,.016,.55)),(.50,(.38,.08,.95)),(.63,(.60,.28,1.0)),(.74,(.88,.74,1.0)),(.82,(.30,.05,.85))], sk=(1.2,1.2)),
 'kalimaya': dict(inti=(.03,.62,.86), gelap=(.012,.14,.34), susu=(.62,.98,.98), pd=1.05, kerak=(.16,.14,.12), seed=77.3, alas=[(.0,(.004,.05,.11)),(.30,(.01,.26,.42)),(.42,(.02,.62,.80)),(.50,(.05,.85,.55)),(.57,(.30,.35,1.0)),(.65,(.10,.80,.95)),(.74,(.70,1.0,.92)),(.80,(.95,.42,.30)),(.86,(.03,.42,.62))], sk=(1.9,1.9), isi=[(.28,(.012,.14,.34)),(.42,(.03,.62,.86)),(.49,(.06,.90,.52)),(.55,(.22,.32,1.0)),(.62,(.03,.70,.90)),(.70,(.98,.45,.30)),(.78,(.62,.98,.98))]),
 'pancawarna': dict(inti=(1.0,.13,.36), gelap=(.55,.018,.14), susu=(1.0,.66,.74), pd=1.05, kerak=(.19,.14,.12), seed=88.8, alas=[(.0,(.18,.004,.05)),(.32,(.62,.02,.18)),(.46,(1.0,.12,.36)),(.55,(1.0,.42,.52)),(.62,(1.0,.80,.70)),(.68,(1.0,.45,.10)),(.75,(.92,.10,.34)),(.84,(1.0,.72,.82))], sk=(1.35,1.7), isi=[(.28,(.55,.018,.14)),(.46,(1.0,.13,.36)),(.58,(1.0,.20,.42)),(.66,(1.0,.52,.16)),(.74,(1.0,.72,.80))]),
 'solar': dict(inti=(.50,.86,.02), gelap=(.16,.36,.004), susu=(.90,1.0,.50), pd=1.05, kerak=(.17,.15,.08), seed=93.6, alas=[(.0,(.05,.12,.001)),(.34,(.18,.36,.003)),(.50,(.46,.78,.02)),(.62,(.68,.95,.10)),(.73,(.92,1.0,.58)),(.80,(.36,.62,.012))], sk=(1.05,1.6)),
 'es': dict(inti=(.56,.72,1.0), gelap=(.22,.34,.62), susu=(.94,.97,1.0), pd=.72, kerak=(.15,.145,.15), seed=120.7, alas=[(.0,(.05,.08,.16)),(.34,(.16,.24,.42)),(.50,(.42,.56,.82)),(.63,(.66,.78,.98)),(.74,(.93,.97,1.0)),(.82,(.36,.50,.78))], sk=(1.25,1.9)),
}[batu]
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.engine='CYCLES'; C=S.cycles
C.device='CPU'; C.samples=spp; C.use_adaptive_sampling=True; C.adaptive_threshold=.012; C.use_denoising=True
try: C.denoiser='OPENIMAGEDENOISE'
except Exception as e: print('denoiser',e)
C.max_bounces=16; C.transmission_bounces=12; C.transparent_max_bounces=12; C.volume_bounces=5; C.glossy_bounces=6; C.diffuse_bounces=4
C.caustics_reflective=True; C.caustics_refractive=True; C.sample_clamp_indirect=6; C.blur_glossy=.6
S.render.film_transparent=True; S.render.resolution_x=S.render.resolution_y=ukuran; S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.render.image_settings.color_depth='16'
try: S.view_settings.view_transform='Khronos PBR Neutral'
except Exception: S.view_settings.view_transform='Standard'
S.render.threads_mode='AUTO'

def mesh(nama, v, f, halus=True):
    m=bpy.data.meshes.new(nama); m.from_pydata([tuple(map(float,x)) for x in v],[],[tuple(map(int,x)) for x in f]); m.validate(); m.update()
    o=bpy.data.objects.new(nama,m); S.collection.objects.link(o)
    if halus: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    return o
A,B,H,D=1.0,1.27,.66,.20   # setengah lebar, setengah panjang, tinggi kubah, dalam alas
def kisi(prof, nt, skala=lambda t:1.0):
    """permukaan putar oval; prof = [(r,z)...] dari puncak ke pusat alas"""
    v=[(0,0,prof[0][1])]; f=[]; n=2.12
    th=np.linspace(0,2*np.pi,nt,endpoint=False)
    for r,z in prof[1:-1]:
        c,s=np.cos(th),np.sin(th); x=A*np.sign(c)*np.abs(c)**(2/n)*r; y=B*np.sign(s)*np.abs(s)**(2/n)*r
        v+=[(x[i],y[i],z) for i in range(nt)]
    v.append((0,0,prof[-1][1])); k=len(prof)-2
    f+=[(0,1+i,1+(i+1)%nt) for i in range(nt)]
    for j in range(k-1):
        a=1+j*nt; b=a+nt; f+=[(a+i,b+i,b+(i+1)%nt,a+(i+1)%nt) for i in range(nt)]
    a=1+(k-1)*nt; e=len(v)-1; f+=[(a+i,e,a+(i+1)%nt) for i in range(nt)]
    return np.array(v,float),f
def profil_kabokon(h=H,d=D,n1=60):
    u=np.linspace(0,1,n1); r=np.sin(u*np.pi/2); p=[(r[i], h*(max(0,1-r[i]**2.35))**(1/2.05)) for i in range(n1)]
    u=np.linspace(0,1,26)[1:]; p+=[(np.cos(a*np.pi/2)**.55, -d*np.sin(a*np.pi/2)**.8) for a in u[:-1]]+[(0,-d)]
    return p
def nz(p,s,o=0): return noise.noise(Vector((p[0]*s+W['seed']+o,p[1]*s-o*1.7,p[2]*s+o*.6)))

if tahap==0:      # bongkahan mentah: batu pecah bersudut dengan kulit lapuk
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7,radius=1); st=bpy.context.object
    co=np.array([x.co for x in st.data.vertices]); rng=np.random.default_rng(int(W['seed']*10))
    nn=rng.normal(size=(15,3)); nn/=np.linalg.norm(nn,axis=1)[:,None]; dd=rng.uniform(.74,1.02,15)
    nn[0]=(.10,-.05,.99); nn[0]/=np.linalg.norm(nn[0]); dd[0]=.79    # jendela intip
    jarak=co@nn.T; t=np.min(np.where(jarak>.05,dd/np.maximum(jarak,.05),9),axis=1); t=np.minimum(t,1.14)
    t2=-np.log(np.exp(-22*np.where(jarak>.05,dd/np.maximum(jarak,.05),9)).sum(1)+np.exp(-22*1.14))/22
    co=co*t2[:,None]
    jd=(co@nn[0]>dd[0]-.045)
    for i,p in enumerate(co):
        a=.050*nz(p,2.6)+.026*nz(p,6.5,5)+.011*nz(p,17,9)
        if jd[i]: a*=.10
        co[i]=p*(1+a)
    co*=np.array([1.10,1.30,.92]); st.data.vertices.foreach_set('co',co.ravel()); st.data.update()
    at=st.data.attributes.new('jendela','FLOAT','POINT'); at.data.foreach_set('value',jd.astype(np.float32))
    st.data.polygons.foreach_set('use_smooth',[True]*len(st.data.polygons))
elif tahap==1:    # dipotong: balok bersegi dengan bekas gergaji, sedikit kulit tersisa
    k=12; th=(np.arange(k)+.5)/k*2*np.pi; rr=np.array([1.04,1.0,1.06,1.03,1.0,1.05,1.02,1.05,1.0,1.03,1.06,1.01])
    ox=1.05*np.cos(th)*rr; oy=1.32*np.sin(th)*rr; v=[];f=[]
    for s,z in ((.80,.62),(.99,.40),(1.03,.02),(.97,-.30)): v+=[(ox[i]*s,oy[i]*s,z+.02*math.sin(i*2.1)) for i in range(k)]
    f.append(tuple(range(k))); 
    for j in range(3): f+=[(j*k+i,(j+1)*k+i,(j+1)*k+(i+1)%k,j*k+(i+1)%k) for i in range(k)]
    f.append(tuple(3*k+i for i in range(k))[::-1]); st=mesh('st',v,f,False)
    b=st.modifiers.new('b','BEVEL'); b.width=.035; b.segments=3; b.limit_method='ANGLE'; b.angle_limit=.2
else:
    v,f=kisi(profil_kabokon(),220); st=mesh('st',v,f)
    if tahap==2:
        for i,p in enumerate(v): v[i]=p*(1+.020*nz(p,1.9)+.008*nz(p,5.5,3))
        st.data.vertices.foreach_set('co',(v*1.03).ravel()); st.data.update()
    if tahap==3: st.data.vertices.foreach_set('co',(v*1.01).ravel()); st.data.update()

# ---------- bahan batu
M=bpy.data.materials.new('batu'); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; N.clear()
def nd(t,**k):
    n=N.new(t)
    for a,b in k.items():
        if a in n.inputs: n.inputs[a].default_value=b
        else: setattr(n,a,b)
    return n
out=nd('ShaderNodeOutputMaterial'); tc=nd('ShaderNodeTexCoord'); mp=nd('ShaderNodeMapping'); L.new(tc.outputs['Object'],mp.inputs['Vector']); mp.inputs['Location'].default_value=(W['seed'],W['seed']*.7,-W['seed']*.3)
def ns(sc,de=5,ro=.55,di=0.0,src=None):
    n=nd('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=de; n.inputs['Roughness'].default_value=ro; n.inputs['Distortion'].default_value=di; L.new((src or mp).outputs[0],n.inputs['Vector']); return n
def ramp(src,titik):
    r=nd('ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)>1: e.remove(e[0])
    e[0].position=titik[0][0]; e[0].color=(*titik[0][1],1)
    for p,c in titik[1:]: x=e.new(p); x.color=(*c,1)
    L.new(src,r.inputs[0]); return r
kas={0:.34,1:.46,2:.42,3:.17,4:.018}[tahap]
g=nd('ShaderNodeBsdfPrincipled'); g.inputs['Base Color'].default_value=(1,1,1,1); g.inputs['Transmission Weight'].default_value=1; g.inputs['IOR'].default_value=1.54; g.inputs['Roughness'].default_value=kas
vol=nd('ShaderNodeVolumePrincipled')
n1=ns(1.15,6,.6,1.1); r1=ramp(n1.outputs[0],W.get('isi') or [(.30,W['gelap']),(.50,W['inti']),(.66,W['inti']),(.80,W['susu'])])
L.new(r1.outputs[0],vol.inputs['Color']); vol.inputs['Anisotropy'].default_value=.35
jern={0:1.35,1:1.7,2:1.45,3:1.1,4:.82}[tahap]
n2=ns(1.7,5,.6,.8); m2=nd('ShaderNodeMapRange'); m2.inputs[1].default_value=.32; m2.inputs[2].default_value=.72; m2.inputs[3].default_value=W['pd']*.45*jern; m2.inputs[4].default_value=W['pd']*1.9*jern; L.new(n2.outputs[0],m2.inputs[0]); L.new(m2.outputs[0],vol.inputs['Density'])
ab=tuple(min(1,x**.5) for x in W['inti']); vol.inputs['Absorption Color'].default_value=(*ab,1)
L.new(vol.outputs[0],out.inputs['Volume'])
if tahap<=2:     # permukaan kasar: goresan + butiran
    bp=nd('ShaderNodeBump'); bp.inputs['Strength'].default_value={0:.35,1:.5,2:.30}[tahap]; bp.inputs['Distance'].default_value=.02
    if tahap==1:
        wv=nd('ShaderNodeTexWave'); wv.bands_direction='Y'; wv.inputs['Scale'].default_value=9; wv.inputs['Distortion'].default_value=1.2; wv.inputs['Detail'].default_value=3; L.new(tc.outputs['Object'],wv.inputs['Vector']); L.new(wv.outputs[1],bp.inputs['Height'])
    else: nb=ns(38,3,.7); L.new(nb.outputs[0],bp.inputs['Height'])
    L.new(bp.outputs[0],g.inputs['Normal'])
if tahap in(0,1): # kulit lapuk
    kr=nd('ShaderNodeBsdfPrincipled'); kr.inputs['Roughness'].default_value=.88
    k=W['kerak']; nk=ns(3.6,9,.68,.4); rk=ramp(nk.outputs[0],[(.28,tuple(x*.30 for x in k)),(.50,k),(.70,tuple(min(1,x*1.9) for x in k))]); L.new(rk.outputs[0],kr.inputs['Base Color'])
    bk=nd('ShaderNodeBump'); bk.inputs['Strength'].default_value=.9; bk.inputs['Distance'].default_value=.05; nk2=ns(11,8,.72); L.new(nk2.outputs[0],bk.inputs['Height']); L.new(bk.outputs[0],kr.inputs['Normal'])
    mx=nd('ShaderNodeMixShader'); L.new(kr.outputs[0],mx.inputs[1]); L.new(g.outputs[0],mx.inputs[2])
    nm=ns(2.1,5,.6,.6)
    if tahap==0:
        at=nd('ShaderNodeAttribute'); at.attribute_name='jendela'
        a1=nd('ShaderNodeMapRange'); a1.inputs[1].default_value=.585; a1.inputs[2].default_value=.62; L.new(nm.outputs[0],a1.inputs[0])
        a2=nd('ShaderNodeMath'); a2.operation='MAXIMUM'; L.new(at.outputs['Fac'],a2.inputs[0]); L.new(a1.outputs[0],a2.inputs[1]); L.new(a2.outputs[0],mx.inputs[0])
    else:
        sp=nd('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sp.inputs[0]); ad=nd('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.55; L.new(nm.outputs[0],ad.inputs[0])
        s2=nd('ShaderNodeMath'); s2.operation='SUBTRACT'; L.new(sp.outputs[0],s2.inputs[0]); L.new(sp.outputs[2],s2.inputs[1]); L.new(s2.outputs[0],ad.inputs[2])
        a1=nd('ShaderNodeMapRange'); a1.inputs[1].default_value=-.62; a1.inputs[2].default_value=-.52; L.new(ad.outputs[0],a1.inputs[0]); L.new(a1.outputs[0],mx.inputs[0])
    L.new(mx.outputs[0],out.inputs['Surface'])
else: L.new(g.outputs[0],out.inputs['Surface'])
st.data.materials.clear(); st.data.materials.append(M)
grup=[st]
if tahap>=1:
    ua=np.linspace(0,2*np.pi,160,endpoint=False); v=[(0,0,-.075 if tahap>1 else -.2)]; f=[]
    kr_=[.2,.4,.6,.8,.925] if tahap>1 else [.2,.45,.7,.86]
    for r_ in kr_:
        c_,s_=np.cos(ua),np.sin(ua); v+=[(A*np.sign(c_[i])*abs(c_[i])**(2/2.12)*r_, B*np.sign(s_[i])*abs(s_[i])**(2/2.12)*r_, (-.075 if tahap>1 else -.2)+.05*r_*r_) for i in range(160)]
    f+=[(0,1+i,1+(i+1)%160) for i in range(160)]
    for j in range(len(kr_)-1): f+=[(1+j*160+i,1+(j+1)*160+i,1+(j+1)*160+(i+1)%160,1+j*160+(i+1)%160) for i in range(160)]
    al=mesh('alas',v,f); MA=bpy.data.materials.new('alas'); MA.use_nodes=True; N=MA.node_tree.nodes; L=MA.node_tree.links; N.clear()
    ou=nd('ShaderNodeOutputMaterial'); tc=nd('ShaderNodeTexCoord'); mp=nd('ShaderNodeMapping'); L.new(tc.outputs['Object'],mp.inputs['Vector']); mp.inputs['Location'].default_value=(W['seed']*.9,W['seed']*.4,W['seed'])
    q1=ns(W['sk'][0],8,.62,W['sk'][1])
    # pita akik: kontur halus dari noise yang sama
    pt=nd('ShaderNodeMath'); pt.operation='MULTIPLY'; pt.inputs[1].default_value=46; L.new(q1.outputs[0],pt.inputs[0]); sn=nd('ShaderNodeMath'); sn.operation='SINE'; L.new(pt.outputs[0],sn.inputs[0])
    kc=nd('ShaderNodeMath'); kc.operation='MULTIPLY_ADD'; kc.inputs[1].default_value=.028; L.new(sn.outputs[0],kc.inputs[0]); L.new(q1.outputs[0],kc.inputs[2])
    rr_=ramp(kc.outputs[0],W['alas'])
    df=nd('ShaderNodeBsdfDiffuse'); tl=nd('ShaderNodeBsdfTranslucent'); L.new(rr_.outputs[0],df.inputs[0]); L.new(rr_.outputs[0],tl.inputs[0]); mm=nd('ShaderNodeMixShader'); mm.inputs[0].default_value=.55; L.new(df.outputs[0],mm.inputs[1]); L.new(tl.outputs[0],mm.inputs[2]); L.new(mm.outputs[0],ou.inputs[0])
    al.data.materials.append(MA); grup.append(al)

if tahap==4:      # cincin perak
    P=bpy.data.materials.new('perak'); P.use_nodes=True; p=P.node_tree.nodes['Principled BSDF']; p.inputs['Metallic'].default_value=1; p.inputs['Base Color'].default_value=(.90,.90,.91,1); p.inputs['Roughness'].default_value=.13
    nt=260; th=np.linspace(0,2*np.pi,nt,endpoint=False); n=2.12
    c,s=np.cos(th),np.sin(th); ux=A*np.sign(c)*np.abs(c)**(2/n); uy=B*np.sign(s)*np.abs(s)**(2/n)
    nx=ux/A**2; ny=uy/B**2; q=np.hypot(nx,ny); nx/=q; ny/=q
    # dinding emban (penampang tertutup)
    pen=[(-.055,.115),(-.01,.15),(.05,.145),(.085,.105),(.10,.03),(.105,-.10),(.15,-.16),(.155,-.25),(.10,-.30),(-.10,-.31),(-.16,-.26),(-.02,-.05)]
    v=[];f=[]
    for o,z in pen: v+=[(ux[i]+nx[i]*o,uy[i]+ny[i]*o,z) for i in range(nt)]
    k=len(pen)
    for j in range(k):
        a=j*nt; b=((j+1)%k)*nt; f+=[(a+i,a+(i+1)%nt,b+(i+1)%nt,b+i) for i in range(nt)]
    e=mesh('emban',v,f); e.data.materials.append(P); grup.append(e)
    m=e.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=1
    # butir perak keliling
    nb=64; tt=np.linspace(0,2*np.pi,4000,endpoint=False); cc,ss=np.cos(tt),np.sin(tt); px=A*np.sign(cc)*np.abs(cc)**(2/n); py=B*np.sign(ss)*np.abs(ss)**(2/n)
    dl=np.r_[0,np.cumsum(np.hypot(np.diff(px),np.diff(py)))]; ix=np.searchsorted(dl,np.linspace(0,dl[-1],nb,endpoint=False))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=.043); bola=bpy.context.object; bola.data.polygons.foreach_set('use_smooth',[True]*len(bola.data.polygons)); bola.data.materials.append(P)
    for t_,i in enumerate(ix):
        i=min(i,3999); gx,gy=px[i]/A**2,py[i]/B**2; q=math.hypot(gx,gy); o=bola if t_==0 else bpy.data.objects.new('b',bola.data)
        if t_: S.collection.objects.link(o)
        o.location=(px[i]+gx/q*.118,py[i]+gy/q*.118,-.045); grup.append(o)
    # badan cincin
    R=1.36; cz=-.52-R; nu=200; nw=28; v=[];f=[]
    for iu in range(nu):
        a=2*np.pi*iu/nu; naik=max(0,math.cos(a)); lb=.30+.62*naik**2.2; tb=.13+.13*naik**3
        for iw in range(nw):
            w=2*np.pi*iw/nw; y=lb*np.sign(math.cos(w))*abs(math.cos(w))**.75; rr=R+tb*(.5+.5*np.sign(math.sin(w))*abs(math.sin(w))**.75)
            alur=.018*(abs(abs(y)-lb*.52)<.05)*(math.sin(w)>0)
            v.append(((rr-alur)*math.sin(a),y,cz+(rr-alur)*math.cos(a)))
    for iu in range(nu):
        for iw in range(nw):
            a=iu*nw; b=((iu+1)%nu)*nw; f.append((a+iw,b+iw,b+(iw+1)%nw,a+(iw+1)%nw))
    r=mesh('cincin',v,f); r.data.materials.append(P); grup.append(r)

pv=bpy.data.objects.new('pv',None); S.collection.objects.link(pv)
for o in grup: o.parent=pv
miring={0:58,1:52,2:55,3:55,4:52}[tahap]
pv.rotation_mode='XYZ'; pv.rotation_euler=(math.radians(miring),0,math.radians(0))
gz=bpy.data.objects.new('gz',None); S.collection.objects.link(gz); pv.parent=gz; gz.rotation_euler=(0,math.radians(0),math.radians(-24+putar))
if tahap==4: gz.location=(-.16,0,.62)
cam=bpy.data.cameras.new('c'); cam.lens=85; co_=bpy.data.objects.new('c',cam); S.collection.objects.link(co_); jar={0:8.4,1:8.2,2:7.7,3:7.6,4:9.9}[tahap]
co_.location=(0,-jar,.0); co_.rotation_euler=(math.radians(90),0,0); S.camera=co_
def lampu(nama,loc,ukur,daya,warna=(1,1,1),ke=(0,0,0)):
    l=bpy.data.lights.new(nama,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=ukur; l.energy=daya; l.color=warna; o=bpy.data.objects.new(nama,l); S.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(ke)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
kt=1.0 if mode=='studio' else .10
lampu('kotak',(-2.6,-3.4,4.6),(2.6,1.7),520*kt); lampu('garis',(3.9,-1.6,2.0),(.55,3.6),230*kt); lampu('tepi',(-.6,4.2,3.4),(4.0,.8),420*kt); lampu('bawah',(-3.2,-1.4,-2.4),(2.2,.7),(170 if tahap==4 else 70)*kt)
sin_=tuple(min(1,.25+.75*x) for x in W['susu'])
def senter(jrk,rad,daya):
    l=bpy.data.lights.new('sn','AREA'); l.shape='DISK'; l.size=rad; l.energy=daya; l.color=(1,.97,.92); l.spread=math.radians(150); o=bpy.data.objects.new('sn',l); S.collection.objects.link(o); o.parent=pv; o.location=(.10,-.18,-jrk); o.rotation_euler=(math.pi,0,0); o.visible_camera=False; return o
def bohlam(loc,rad,daya):
    l=bpy.data.lights.new('bo','POINT'); l.shadow_soft_size=rad; l.energy=daya; l.color=(1,.97,.92); o=bpy.data.objects.new('bo',l); S.collection.objects.link(o); o.parent=pv; o.location=loc; o.visible_camera=False; o.visible_transmission=False; o.visible_glossy=False
if tahap==0:
    bohlam((.05,-.05,.02),.30,85 if mode=='senter' else 9)
    if mode=='senter': bohlam((.35,-.45,.10),.15,26)
elif mode=='senter': senter({1:.62,2:.46,3:.46,4:.225}[tahap],{1:.8,2:.75,3:.75,4:1.0}[tahap],{1:420,2:360,3:320,4:150}[tahap])
else: senter({1:.62,2:.46,3:.46,4:.225}[tahap],.9 if tahap<4 else 1.3,{1:16,2:20,3:34,4:20}[tahap])
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; bg=N['Background']; tcw=nd('ShaderNodeTexCoord'); spw=nd('ShaderNodeSeparateXYZ'); L.new(tcw.outputs['Generated'],spw.inputs[0]); mrw=nd('ShaderNodeMapRange'); mrw.inputs[1].default_value=-1; mrw.inputs[2].default_value=1; L.new(spw.outputs[2],mrw.inputs[0])
rw=ramp(mrw.outputs[0],[(0,(.02,.02,.025)),(.42,(.05,.055,.07)),(.505,(.75,.80,.90)),(.56,(.10,.11,.14)),(.72,(.16,.17,.20)),(1,(.07,.075,.09))]); L.new(rw.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=(.52 if tahap==4 else .34)*kt
if '%' in keluar:
    import os
    for i,a in enumerate(sudut):
        if os.path.exists(keluar%i): continue
        gz.rotation_euler=(0,0,math.radians(-24+a)); S.render.filepath=keluar%i; bpy.ops.render.render(write_still=True)
else:
    S.render.filepath=keluar; bpy.ops.render.render(write_still=True)
