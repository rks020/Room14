# Oto-enjektor: oyun/silah/igne.glb (birinci sahis, 2,2 sn 60 fps) ve igne_yer.glb. Model, doku ve hareket burada uretilir; kollar ortak silah kolu (ak.glb).
import bpy,sys,os,math,bmesh,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from kol_nakli import *
from mathutils import Euler
src=open(K+'/blender/ayar/bombalar.py').read(); ns={'__file__':K+'/blender/ayar/bombalar.py','__name__':'b'}; a0=sys.argv; exec(compile(src[:src.index('\nfor ad in A:')],'bombalar','exec'),ns); Yap,mal,yazi_resmi,pisir=ns['Yap'],ns['mal'],ns['yazi_resmi'],ns['pisir']
TS=1/.0088
def model(ad): # metre; igne ucu z=0, dugme yukarida. Doner: {dugum: nesne}
    Y=Yap(); f=yazi_resmi('igne',[('OTO-ENJEKTÖR',.30,.24),('TEK DOZ  -  KAS İÇİ',.125,-.02),('UCU DAYA  -  DÜĞMEYE BAS',.095,-.26)])
    ys=bpy.data.scenes['yazi']; [bpy.data.objects.remove(o) for o in list(ys.objects)]; bpy.data.scenes.remove(ys) # yazi egrileri GLB'ye sizmasin
    gov=mal('gov',(.175,.18,.172),.60,0,(.11,.112,.11),.35,.45,kus=[(.0700,.0765,(.05,.30,.14)),(.1290,.1345,(.05,.30,.14)),(.1352,.1362,(.06,.06,.06))],yazi=(f,.0125,.1020,.064,(.03,.035,.035)),lekeli=.07)
    koyu=mal('koyu',(.045,.048,.050),.50,0,(.12,.12,.12),.4,.4); kap=mal('kap',(.21,.042,.005),.60,0,(.24,.10,.04),.4,.4); dug=mal('dug',(.04,.26,.12),.38,0,(.20,.42,.30),.4,.35); cel=mal('cel',(.62,.63,.64),.22,1,None,0,.1); las=mal('las',(.018,.018,.020),.62,0,None,0,.3)
    n=40
    Y.torna(koyu,[(.0030,.0140),(.0052,.0142),(.0060,.0160),(.0100,.0245),(.0118,.0262),(.0123,.0275),(.0123,.0315),(.0117,.0322),(.0104,.0322)],n,0) # burun
    for i in range(3): a=i*2*pi_/3+.5; Y.kutu(koyu,(.0117*math.cos(a),.0117*math.sin(a),.0500),(.0016,.0042,.0390),.0005,0,(0,0,math.degrees(a)),1) # hazne kafes cubuklari
    Y.torna(gov,[(.0104,.0680),(.0119,.0680),(.0125,.0687),(.0125,.1290),(.0125,.1345),(.0125,.1400),(.0119,.1420),(.0098,.1426),(.0096,.1412)],n,0)
    for i in range(16): a=i*2*pi_/16; Y.kutu(gov,(.0126*math.cos(a),.0126*math.sin(a),.1383),(.0011,.0018,.0050),.0004,0,(0,0,math.degrees(a)),1)
    Y.torna(dug,[(.0092,.1400),(.0092,.1500),(.0086,.1518),(.0060,.1524)],32,3)
    for i in range(3): Y.simit(dug,(0,0,.1521),.0022+.0020*i,.00035,n=20,k=5,grup=3)
    Y.torna(las,[(.0098,.0600),(.0101,.0605),(.0101,.0622),(.0095,.0628),(.0095,.0640),(.0101,.0646),(.0101,.0662),(.0098,.0668)],32,2,M=Matrix.Translation((.2,0,0))) # piston basi, once yanda pisirilir
    Y.torna(koyu,[(.0092,.0667),(.0100,.0672),(.0100,.0980),(.0092,.0986)],32,2,M=Matrix.Translation((.2,0,0)))
    Y.torna(kap,[(.0060,-.0060),(.0095,-.0056),(.0108,-.0040),(.0128,.0235),(.0131,.0245),(.0131,.0270),(.0126,.0274),(.0120,.0262),(.0098,-.0030)],n,1,M=Matrix.Translation((.1,0,0)))
    for i in range(20): a=i*2*pi_/20; Y.kutu(kap,(.1+.0121*math.cos(a),.0121*math.sin(a),.0085),(.0010,.0012,.0210),.0003,1,(0,4.2 if False else 0,math.degrees(a)),1)
    Y.torna(cel,[(.0007,.0005),(.0010,.0025),(.0010,.0160)],10,4,M=Matrix.Translation((.3,0,0)))
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in Y.p]; bpy.context.view_layer.objects.active=Y.p[0]; bpy.ops.object.join(); O=bpy.context.view_layer.objects.active
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=.006,scale_to_bounds=False); bpy.ops.uv.pack_islands(margin=.006,rotate=True); bpy.ops.object.mode_set(mode='OBJECT'); O.data.set_sharp_from_angle(angle=math.radians(40)); w=O.modifiers.new('w','WEIGHTED_NORMAL'); w.keep_sharp=True; bpy.ops.object.modifier_apply(modifier='w')
    R=pisir(O,'igne'); m=bpy.data.materials.new('igne'); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); t={k:N.new('ShaderNodeTexImage') for k in R}
    for k in R: t[k].image=R[k]; R[k].pack()
    s=N.new('ShaderNodeSeparateColor'); L.new(t['renk'].outputs[0],b.inputs['Base Color']); L.new(t['orm'].outputs[0],s.inputs[0]); L.new(s.outputs[1],b.inputs['Roughness']); L.new(s.outputs[2],b.inputs['Metallic']); q=N.new('ShaderNodeNormalMap'); L.new(t['nor'].outputs[0],q.inputs[1]); L.new(q.outputs[0],b.inputs['Normal'])
    gr=[a.value for a in O.data.attributes['grup'].data]; O.data.materials.clear(); O.data.materials.append(m); D={}
    for p in O.data.polygons: p.material_index=0
    for i,isim in enumerate(('govde','kapak','piston','dugme','igne')):
        o=O.copy(); o.data=O.data.copy(); o.name=isim; o.data.name=isim; bpy.context.collection.objects.link(o); bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[k] for k,v in enumerate(gr) if v!=i],context='FACES'); bm.transform(Matrix.Translation((-{1:.1,2:.2,4:.3}.get(i,0),0,0))); bm.to_mesh(o.data); bm.free(); o.data.attributes.remove(o.data.attributes['grup']); D[isim]=o
    bpy.data.objects.remove(O)
    def duz(ad,renk,alfa,pur,isi,prof,nn=32):
        m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Alpha'].default_value=alfa; b.inputs['Roughness'].default_value=pur
        if isi: b.inputs['Emission Color'].default_value=(*renk,1); b.inputs['Emission Strength'].default_value=isi
        bm=bmesh.new(); H=[[bm.verts.new((r*math.cos(i*2*pi_/nn),r*math.sin(i*2*pi_/nn),z)) for i in range(nn)] for r,z in prof]
        for a,c in zip(H,H[1:]):
            for i in range(nn): bm.faces.new((a[i],a[(i+1)%nn],c[(i+1)%nn],c[i])).smooth=True
        if ad=='sivi': bm.faces.new(H[0][::-1]); bm.faces.new(H[-1])
        me=bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new(ad,me); bpy.context.collection.objects.link(o); D[ad]=o
    duz('sivi',(.04,.40,.11),1,.12,.06,[(.0090,.0325),(.0092,.0330),(.0092,.0600),(.0090,.0605)]); duz('hazne',(.36,.46,.42),.20,.08,0,[(.0104,.0318),(.0108,.0322),(.0108,.0682)])
    return D
pi_=math.pi
def yer():
    bpy.ops.wm.read_factory_settings(use_empty=True); D=model('yer'); [setattr(o,'location',(0,0,0)) for o in D.values()]
    # yerde yatik: eksen x, orta nokta orijin, taban z=0
    M=Matrix.Translation((0,0,.0131))@Matrix.Rotation(pi_/2,4,'Y')@Matrix.Translation((0,0,-.073))
    for o in D.values(): o.data.transform(M)
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=K+'/oyun/silah/igne_yer.glb',export_animations=False,export_image_format='JPEG',export_jpeg_quality=90); print('YER ucgen',sum(len(p.vertices)-2 for o in D.values() for p in o.data.polygons))
V=Vector
def ks(t,k): # k: [(t,deger)], yumusak gecis
    if t<=k[0][0]: return k[0][1]
    for (a,x),(b,y) in zip(k,k[1:]):
        if t<=b: u=(t-a)/(b-a); u=u*u*(3-2*u); return x+(y-x)*u if not isinstance(x,Vector) else x.lerp(y,u)
    return k[-1][1]
def ana():
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=60; D=model('fps'); kok=bpy.data.objects.new('igne_kok',None); S.collection.objects.link(kok); kok.rotation_mode='QUATERNION'
    for o in D.values(): o.data.transform(Matrix.Scale(TS,4)); o.parent=kok
    y=yukle(K+'/oyun/silah/ak.glb'); A=next(o for o in y if o.type=='ARMATURE'); kol=next(o for o in y if o.type=='MESH' and any(m.type=='ARMATURE' for m in o.modifiers)); S.frame_set(0); bpy.context.view_layer.update(); mw=A.matrix_world.copy(); kw=kol.matrix_world.copy(); A.parent=None; A.animation_data_clear(); A.matrix_world=mw; kol.parent=A; kol.matrix_world=kw
    for o in y:
        if o not in(A,kol): bpy.data.objects.remove(o)
    for a in list(bpy.data.actions): bpy.data.actions.remove(a)
    H=harita(A); P,F=cerceve(A,H); RN={k:(mw@A.data.bones[n].matrix_local).to_quaternion().to_matrix() for k,n in H.items()}; ters={n:k for k,n in H.items()}; mwi=mw.inverted()
    for b in A.pose.bones: b.rotation_mode='QUATERNION'
    EL={}
    for s in 'LR': # el eksenleri (dinlenme): d parmak yonu, k serceden isarete, n avuc ici yonu
        d=(P[s+'_middle1']-P[s+'_wrist']).normalized(); k=(P[s+'_point1']-P[s+'_pink1']); k=(k-d*k.dot(d)).normalized(); n=d.cross(k); c=P[s+'_middle3']-P[s+'_middle1']; i=1 if n.dot(c)>0 else -1; EL[s]=(d,k,n*i,i)
    print('OLCU avuc',round((P['R_point1']-P['R_pink1']).length,2),'onkol',round((P['L_wrist']-P['L_elbow']).length,2))
    B3=lambda x,y,z:Matrix((x,y,z)).transposed()
    def eldon(s,d,k=None,n=None): # hedef eksenlerden el donusu
        d0,k0,n0,i=EL[s]; d=d.normalized()
        if k is not None: k=(k-d*k.dot(d)).normalized(); n=d.cross(k)*i
        else: n=(n-d*n.dot(d)).normalized(); k=n.cross(d)*i
        return B3(d,k,n)@B3(d0,k0,n0).transposed(),d,k,n
    def poz(f,s,W,Q,d,k,n,dirF,dirU,kiv,bas=None): # W bilek konumu, Q el donusu; kiv parmak bukumleri
        G={}; el=Q@RN[s+'_wrist']; G[s+'_wrist']=el
        if s+'_palm' in H: G[s+'_palm']=Q@RN[s+'_palm']
        def hiz(ad,yon,ref): F0=F[ad]; x=yon.normalized(); y=(ref-x*ref.dot(x)).normalized(); return B3(x,y,x.cross(y))@F0.transposed()@RN[ad]
        ref=k; G[s+'_elbow']=hiz(s+'_elbow',dirF,ref); G[s+'_arm']=hiz(s+'_arm',dirU,ref)
        ek=k if (k.cross(d)).dot(n)>0 else -k
        for g,(a,b,c,yan) in kiv.items():
            t=0
            for i,q in enumerate((a,b,c)): t+=q; G[f'{s}_{g}{i+1}']=Matrix.Rotation(math.radians(t),3,ek)@Matrix.Rotation(math.radians(yan if i==0 else yan),3,n)@Q@RN[f'{s}_{g}{i+1}']
        lf=(P[s+'_wrist']-P[s+'_elbow']).length; lu=(P[s+'_elbow']-P[s+'_arm']).length; om=W-dirF.normalized()*lf-dirU.normalized()*lu
        if bas is not None: # basparmak uc noktasi hedefe
            p=W+Q@(P[s+'_thumb1']-P[s+'_wrist']); hed=[bas+k*1.5+(p-bas)*.30,bas+k*.9,bas]
            for i in range(3):
                ad=f'{s}_thumb{i+1}'; v0=Q@((P[f'{s}_thumb{i+2}']-P[ad]) if i<2 else (P[ad]-P[f'{s}_thumb2'])); q=v0.rotation_difference(hed[i]-p); G[ad]=q.to_matrix()@Q@RN[ad]; p=p+q@v0
        return G,om
    N=132; T=lambda f:f/60
    # --- zaman cizelgesi (sn) ---
    W0=V((3.0,-41,-12.6)); dF=V((-.74,-.52,.34)).normalized(); d_=V((-.80,-.58,.10)).normalized(); nav=V((-.12,.42,.90))
    son={}
    for f in range(N+1):
        t=T(f); S.frame_set(f); inis=V((10,14,-30))
        kay=ks(t,[(0,inis),(.34,V((0,0,0))),(1.66,V((0,0,0))),(2.19,inis)]); sars=ks(t,[(.70,V((0,0,0))),(.76,V((.3,.2,-.9))),(.95,V((0,0,-.25))),(1.42,V((0,0,-.25))),(1.50,V((-.1,0,.35))),(1.64,V((0,0,0)))])
        don=ks(t,[(0,-85.),(.20,-70.),(.46,0.),(1.66,0.),(2.1,-50.)]); nn=nav.normalized(); dL=d_; nL=(Matrix.Rotation(math.radians(don),3,dL)@nn); nL=(nL-dL*nL.dot(dL)).normalized()
        W=W0+kay+sars+V((0,0,.12*math.sin(t*5))); QL,dl,kl,nl=eldon('L',dL,n=nL); yum=ks(t,[(0,.35),(.45,.12),(.66,.15),(.76,.75),(1.3,.55),(1.48,.70),(1.7,.35)])
        kL={g:(8+48*yum+e,14+52*yum+e,8+30*yum,y_) for g,e,y_ in(('point',-3,3),('middle',0,0),('ring',3,-1),('pink',6,-4))}; GL,oL=poz(f,'L',W,QL,dl,kl,nl,dF,V((-.45,-.62,.55)),kL)
        Wt=W0+sars; nT=(nn-dF*nn.dot(dF)).normalized(); deri=Wt-dF*6.5+nT*3.0 # iginenin girdigi nokta
        eks=(nT*.90+V((-.52,.10,0))+dF*.10).normalized() # enjektor ekseni (dugme yonu)
        # enjektor ucu: gelis, kapak atma, dayama, bekleme, cekme, inis
        uz=ks(t,[(.0,30.),(.36,13.),(.60,8.5),(.70,-1.45),(.78,-1.55),(1.42,-1.55),(1.54,5.5),(1.70,8.),(2.19,28.)]); yanR=ks(t,[(0,V((-17,16,-34))),(.34,V((-6,2,-3))),(.58,V((0,0,0))),(1.52,V((0,0,0))),(1.72,V((-4,1,-3))),(2.19,V((-20,16,-46)))])
        eg=ks(t,[(0,-50.),(.36,-22.),(.44,-6.),(.50,-26.),(.64,0.),(1.52,0.),(1.75,-18.),(2.1,-55.)]); a=Matrix.Rotation(math.radians(eg),3,V((0,1,0)))@eks; uc=deri+eks*uz+yanR
        xr=V((.86,-.50,0)); xr=(xr-a*xr.dot(a)).normalized(); QR,dr,kr,nr=eldon('R',xr,k=a); zc=.1045*TS; ort=(P['R_middle1']+P['R_ring1'])/2; ort_=P['R_point1']*.5+P['R_pink1']*.5
        mer=uc+a*zc; W_R=mer-(QR@(ort_-P['R_wrist']))-nr*2.35-dr*.9; bask=ks(t,[(.70,0.),(.80,1.),(1.42,1.),(1.6,0.)]); dug=uc+a*((.1524*TS)-bask*.55+ks(t,[(.40,1.6),(.62,.9),(.70,.05),(1.44,.05),(1.7,1.0)]))
        kR={'point':(62,72,38,0),'middle':(66,74,40,0),'ring':(68,74,40,0),'pink':(70,72,38,0)}; ER=V((-31,-8,-22)); dirR=(W_R-ER); GR,oR=poz(f,'R',W_R,QR,dr,kr,nr,(dirR.normalized()*.55+dr*.45),V((.05,-.6,.5)),kR,dug)
        G={**GL,**GR}; om={'L_arm':oL,'R_arm':oR}
        for b in A.data.bones:
            n_=b.name; k=ters.get(n_); r=(son[b.parent.name]@(b.parent.matrix_local.inverted()@b.matrix_local)) if b.parent else b.matrix_local.copy(); M=r
            if k in G: M=Matrix.Translation(mwi@om[k] if k in om else r.translation)@(mwi.to_quaternion()@G[k].to_quaternion()).to_matrix().to_4x4()
            son[n_]=M; Lm=(r if b.parent else b.matrix_local).inverted()@M; q=Lm.to_quaternion(); pb=A.pose.bones[n_]
            if f and pb.rotation_quaternion.dot(q)<0: q=-q
            pb.location=Lm.translation; pb.rotation_quaternion=q
            if k: pb.keyframe_insert('rotation_quaternion',frame=f)
            if k in om: pb.keyframe_insert('location',frame=f)
        x=nr; yv=a.cross(x); q=B3(x,yv,a).to_quaternion()
        if f and kok.rotation_quaternion.dot(q)<0: q=-q
        kok.location=uc; kok.rotation_quaternion=q; kok.keyframe_insert('location',frame=f); kok.keyframe_insert('rotation_quaternion',frame=f)
        def par(ad,z,xy=(0,0)): D[ad].location=(xy[0],xy[1],z*TS); D[ad].keyframe_insert('location',frame=f)
        ins=ks(t,[(.80,0.),(1.30,1.)]); par('piston',-.0275*ins); par('dugme',-.0048*bask); par('igne',ks(t,[(1.46,0.),(1.60,.0155)])); 
        u=max(0,t-.46); k_=D['kapak']; k_.rotation_mode='QUATERNION'; u=min(u,.9); k_.location=(-u*26,u*8,-(min(u,.08)/.08)*2.2-u*22-60*u*u); k_.rotation_quaternion=Euler((u*9,u*5,0)).to_quaternion(); k_.keyframe_insert('location',frame=f); k_.keyframe_insert('rotation_quaternion',frame=f)
    S.frame_start=0; S.frame_end=N; A.name='Kollar_iskelet'; kol.name='Kollar'; S.frame_set(0)
    tri=sum(len(p.vertices)-2 for o in list(D.values())+[kol] for p in o.data.polygons); cikar(K+'/oyun/silah/igne.glb'); print('IGNE ucgen',tri)
if a0[-1] in('ana','hepsi'): ana()
if a0[-1] in('yer','hepsi'): yer()
