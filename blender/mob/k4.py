from arac import *
def hastayatagi():
    m=Mob('hastayatak'); K=m.K; [m.C('plastik',(x-.02,y,.06),.06,.04,'x',n=16) for x in(-.85,.85) for y in(-.35,.35)]; [m.T('krom',[(x,y,.08),(x,y,.3)],.018,8) for x in(-.85,.85) for y in(-.35,.35)]; K('beyaz',(-.95,-.38,.3),(.95,.38,.38),.015); K('siyah',(-.3,-.25,.38),(.5,.25,.52),.01); K('beyaz',(-.35,-.42,.52),(1,.42,.57),.012); K('beyaz',(-1.0,-.42,.62),(-.35,.42,.67),.012,don=(0,26,0)); K('maviboya',(-.33,-.4,.57),(.98,.4,.69),.05,seg=3); K('maviboya',(-.98,-.4,.72),(-.33,.4,.84),.05,don=(0,26,0),seg=3); K('beyaz',(-.95,-.27,.93),(-.62,.27,1.03),.045,don=(0,26,0),seg=3); K('beyaz',(.1,-.43,.66),(.9,.43,.715),.025,seg=3)
    for s in(-1,1): [m.T('krom',[(x,s*.45,.55),(x,s*.45,.95)],.01,6) for x in(-.1,.2,.5)]; m.T('krom',[(-.2,s*.45,.55),(-.2,s*.45,.95),(.6,s*.45,.95),(.6,s*.45,.55)],.014,8,yay=.06)
    K('beyaz',(1.0,-.42,.45),(1.04,.42,.95),.03); m.P((-1.05,-.45,0),(1.05,.45,.75))
def serum():
    m=Mob('serum'); [m.T('krom',[(0,0,.12),(.26*math.cos(a),.26*math.sin(a),.05)],.01,8) for a in[i*2*math.pi/5 for i in range(5)]]; [m.S('plastik',(.26*math.cos(a),.26*math.sin(a),.03),.028,n=8) for a in[i*2*math.pi/5 for i in range(5)]]; m.C('krom',(0,0,.1),.012,1.85,n=10); m.T('krom',[(-.14,0,1.98),(-.12,0,1.93),(.12,0,1.93),(.14,0,1.98)],.006,6); m.K('cam',(.07,-.02,1.62),(.17,.02,1.88),.015); m.K('kirmiziboya',(-.17,-.02,1.68),(-.07,.02,1.88),.015); m.T('beyaz',[(.12,0,1.62),(.12,0,1.3),(.05,-.05,1.05),(.2,-.1,.8)],.003,5,yay=.1); m.K('beyaz',(-.08,-.1,1.1),(.08,-.01,1.32),.012); m.K('ekran2',(-.055,-.103,1.22),(.055,-.1,1.29),0)
def monitorarabasi():
    m=Mob('hastamonitor'); K=m.K; [m.S('plastik',(x,y,.04),.04,n=10) for x in(-.22,.22) for y in(-.2,.2)]; [m.C('krom',(x,.18,.05),.014,1.1,n=10) for x in(-.2,.2)]; [K('beyaz',(-.25,-.22,z),(.25,.22,z+.03),.01) for z in(.1,.5,.9)]; K('beyaz',(-.2,-.15,.93),(.2,.12,1.28),.025); m.R('nabiz',(0,-.152,1.12),.34,.25); K('beyaz',(-.18,-.18,.53),(.18,.16,.72),.02); [m.C('siyah',(-.12+i*.08,-.18,.62),.02,-.02,'y',n=12) for i in range(4)]; K('kirmiziboya',(-.15,-.16,.13),(.15,.12,.38),.015); K('beyaz',(-.03,-.163,.2),(.03,-.16,.32),0); K('beyaz',(-.06,-.163,.23),(.06,-.16,.29),0); m.T('siyah',[(.2,-.1,1.0),(.28,-.15,.85),(.27,-.1,.6),(.18,-.15,.65)],.008,6,yay=.08); m.P((-.25,-.22,0),(.25,.22,1.28))
def ameliyatlambasi(): # tavandan, z=0 tavan
    m=Mob('ameliyatlamba'); m.C('beyaz',(0,0,-.06),.14,.06,n=24,pah=.01); m.T('beyaz',[(0,0,-.05),(0,0,-.35),(.7,0,-.35),(.7,0,-.75)],.03,12,yay=.08); m.L('beyaz',(.7,0,-.9),[(.05,.16),(.3,.1),(.36,.03),(.35,0),(.33,0)],36); [m.C('isik',(.7+.2*math.cos(a),.2*math.sin(a),-.905),.075,.01,n=18) for a in[i*math.pi/3 for i in range(6)]]; m.C('isik',(.7,0,-.905),.075,.01,n=18); m.T('krom',[(.7,.36,-.88),(.7,.45,-.95),(.7,.45,-1.1)],.012,8)
def cekerocak(): # ceker ocak 1.6 m
    m=Mob('cekerocak'); K=m.K; K('beyaz',(-.8,-.38,0),(.8,.4,.85),.008); K('siyah',(-.82,-.42,.85),(.82,.42,.9),.008); [K('beyaz',(s*.77-.03,-.38,.9),(s*.77+.03,.4,2.3),.008) for s in(-1,1)]; K('beyaz',(-.8,.36,.9),(.8,.4,2.3),0); K('beyaz',(-.8,-.38,1.75),(.8,.4,2.3),.01); K('cam',(-.74,-.34,1.25),(.74,-.33,1.75),0); K('krom',(-.74,-.36,1.23),(.74,-.31,1.26),.004); [K('beyaz',(-.78+i*.785,-.395,.06),(-.01+i*.785,-.38,.82),.006) for i in range(2)]; K('isik',(-.6,-.1,1.742),(.6,.1,1.75),0); m.C('celik',(0,0,2.3),.15,.8,n=24)
    for i in range(5): x=-.5+i*.24; r=random.uniform(.03,.06); m.L('cam',(x,.05*(i%2),.9),[(r,0),(r*1.3,.02),(r*1.2,.07),(r*.35,.15),(r*.35,.22)],18); m.C('boyali',(x,.05*(i%2),.905),r*1.1,.045,n=16,renk=((.05,.5,.3),(.6,.2,.02),(.1,.2,.6))[i%3])
    m.P((-.8,-.4,0),(.8,.4,.9)); m.P((-.8,.3,.9),(.8,.4,2.3))
def ilacdolabi():
    m=Mob('ilacdolabi'); K=m.K; K('beyaz',(-.5,-.2,0),(.5,.2,.8),.008); [K('beyaz',(-.49+i*.495,-.215,.06),(-.005+i*.495,-.2,.76),.006) for i in range(2)]; K('beyaz',(-.5,.17,.8),(.5,.2,2),0); [K('beyaz',(s*.49-.012,-.2,.8),(s*.49+.012,.2,2),.003) for s in(-1,1)]; K('beyaz',(-.5,-.2,1.97),(.5,.2,2.02),.006)
    for z in(.8,1.1,1.4,1.7):
        K('cam',(-.48,-.18,z),(.48,.18,z+.008),0); x=-.44
        while x<.42: w=random.uniform(.04,.09); h=random.uniform(.07,.2); (m.C('boyali',(x+w/2,random.uniform(-.05,.05),z+.01),w/2,h,n=12,renk=random.choice([(.35,.16,.03),(.6,.6,.58),(.1,.25,.4)]),pah=.006) if random.random()<.6 else K('boyali',(x,-.06,z+.01),(x+w,.06,z+.01+h*.7),.003,renk=random.choice([(.65,.65,.63),(.1,.35,.5),(.6,.12,.08)]))); x+=w+random.uniform(.01,.06)
    K('cam',(-.49,-.205,.82),(.49,-.2,1.96),0); m.P((-.5,-.21,0),(.5,.2,2))
def perde(): # hastane perdesi 2 m, ray ustte 2.3
    m=Mob('perde'); bm=bmesh.new(); n=90; H=[]
    for z in(.35,1.0,1.7,2.25): H.append([bm.verts.new((-1+2*i/n,.055*math.sin(i*.72+.4*math.sin(i*.13))*(1.15-.35*z/2.25),z)) for i in range(n+1)])
    for a,b in zip(H,H[1:]): [bm.faces.new((a[i],a[i+1],b[i+1],b[i])) for i in range(n)]
    for f in bm.faces: f.smooth=True
    m.ekle('perdelik',bm,yumusak=True); m.T('krom',[(-1.05,0,2.3),(1.05,0,2.3)],.012,8); [m.C('krom',(x,0,2.3),.008,.7,n=6) for x in(-1,1)]
def tablo(ad,mt,w,h):
    m=Mob(ad); z=1.65; e=.07; [m.K('pirinc',(-w/2-e,-.05,q-e/2),(w/2+e,0,q+e/2),.014,seg=3) for q in(z-h/2-e/2,z+h/2+e/2)]; [m.K('pirinc',(s*(w/2+e/2)-e/2,-.05,z-h/2),(s*(w/2+e/2)+e/2,0,z+h/2),.014,seg=3) for s in(-1,1)]; m.R(mt,(0,-.02,z),w,h); m.K('etiket',(-.09,-.006,z-h/2-.24),(.09,0,z-h/2-.17),.001)
def tablo0(): tablo('tablo0','resim0',1.5,1.0)
def tablo1(): tablo('tablo1','resim1',1.0,1.4)
def tablo2(): tablo('tablo2','resim2',1.8,1.1)
def tablo3(): tablo('tablo3','resim3',.9,.9)
def kaide(m,h=.95): m.K('beyaz',(-.24,-.24,0),(.24,.24,h),.008); m.P((-.24,-.24,0),(.24,.24,h+.4))
def heykel0():
    m=Mob('heykel0'); kaide(m); P=[]; 
    for i in range(61): a=i/60*2*math.pi; P.append((.2*math.sin(2*a)+.02*math.sin(5*a),.13*math.cos(3*a),1.32+.26*math.sin(3*a+.5)))
    m.C('siyah',(0,0,.95),.09,.03,n=20); m.C('siyah',(0,0,.98),.012,.12,n=8); m.T('pirinc',P,.032,14)
def heykel1():
    m=Mob('heykel1'); kaide(m,.7); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=.3)
    for v in bm.verts: n=noise.noise(v.co*4.2); v.co*=1+.45*n; v.co.z=v.co.z*1.75+1.2
    m.ekle('mermer',bm,yumusak=True)
def heykel2(): # demir plaka kulesi
    m=Mob('heykel2'); m.K('koyumermer',(-.45,-.45,0),(.45,.45,.2),.012); [m.K('siyah',(-.32+.012*i,-.02,.2+i*.17),(.32-.012*i,.02,.4+i*.17),.004,don=(0,14*math.sin(i),i*19)) for i in range(11)]; m.C('siyah',(0,0,.2),.03,2.0,n=12); m.P((-.45,-.45,0),(.45,.45,2.2))
def piyano():
    m=Mob('piyano'); K=m.K; o=[(-.75,-.6),(.75,-.6),(.75,.3),(.7,.75),(.5,1.1),(.2,1.25),(-.05,1.2),(-.2,.95),(-.32,.8),(-.6,.75),(-.75,.7)]; o=[(-x,y) for x,y in o][::-1]; m.F('piyanocila',o,.62,.32,.012); [m.L('piyanocila',(x,y,0),[(.03,0),(.045,.05),(.035,.12),(.06,.5),(.08,.62)],16) for x,y in((-.62,-.4),(.62,-.4),(.1,.95))]
    m.M=Matrix.Translation((.75,0,.95))@Matrix.Rotation(math.radians(32),4,'Y')@Matrix.Translation((-.75,0,0)); m.F('piyanocila',[(x,y) for x,y in o if y>-.35]+[(-.75,-.3),(.75,-.3)] if 0 else [(-.75,-.25),(.75,-.25)]+[(x,y) for x,y in o if y>.2],0,.025,.006); m.M=Matrix.Identity(4); m.T('piyanocila',[(-.55,.1,.94),(-.42,.1,1.62)],.01,6)
    K('beyaz',(-.62,-.72,.7),(.62,-.58,.73),.003); [K('siyah_',(-.61+i*.0238,-.722,.69),(-.6085+i*.0238,-.58,.7305),0) for i in range(52)]; [K('piyanocila',(-.6+i*.0238,-.67,.73),(-.588+i*.0238,-.58,.742),.002,seg=1) for i in range(52) if i%7 not in(2,6)]; K('piyanocila',(-.72,-.76,.6),(.72,-.56,.69),.01); K('piyanocila',(-.4,-.45,.94),(.4,-.43,1.2),.006,don=(-14,0,0)); K('kagit',(-.25,-.47,.97),(.25,-.465,1.2),0,don=(-14,0,0)); K('deri',(-.4,-1.35,.42),(.4,-1.0,.5),.03,seg=3); [m.L('piyanocila',(x,y,0),[(.018,0),(.03,.42)],12) for x in(-.35,.35) for y in(-1.3,-1.05)]; m.T('pirinc',[(0,-.3,.62),(0,-.3,.12),(0,-.42,.08)],.014,8); m.P((-.75,-.75,0),(.75,1.1,1.0)); m.P((-.4,-1.35,0),(.4,-1,.5))
def bar(): # bar dolabi
    m=Mob('bar'); K=m.K; K('panelahsap',(-1,-.24,0),(1,.24,1.0),.01); K('koyumermer',(-1.03,-.27,1.0),(1.03,.26,1.04),.01); [K('panelahsap',(-.98+i*.66,-.255,.06),(-.34+i*.66,-.24,.95),.006) for i in range(3)]; [m.S('pirinc',(-.4+i*.66,-.27,.55),.016,n=10) for i in range(3)]; K('panelahsap',(-1,.2,1.04),(1,.24,2.1),0); [K('panelahsap',(x-.02,-.05,1.04),(x+.02,.22,2.1),.004) for x in(-.98,.98)]; [K('cam',(-.96,-.05,z),(.96,.2,z+.012),0) for z in(1.42,1.76)]; K('lamba',(-.95,.185,1.045),(.95,.195,1.06),0); K('panelahsap',(-1,-.06,2.1),(1,.24,2.14),.008)
    for z in(1.04,1.432,1.772):
        for i in range(12):
            x=-.86+i*.155; 
            if random.random()<.16: continue
            c=random.choice([(.3,.11,.02),(.02,.12,.05),(.5,.42,.3),(.15,.03,.02),(.05,.08,.2)]); h=random.uniform(.8,1.05); m.L('sisecam',(x,random.uniform(.02,.12),z),[(.034,0),(.036,.01),(.036,.15*h),(.013,.2*h),(.012,.27*h),(.015,.272*h),(.015,.285*h)],14,renk=c); m.C('boyali',(x,0,0),0.001,.001,n=3,renk=c) if 0 else None
    m.P((-1,-.26,0),(1,.24,2.1))
def kure():
    m=Mob('kure'); [m.T('panelahsap',[(.06*math.cos(a),.06*math.sin(a),.3),(.3*math.cos(a),.3*math.sin(a),0)],.02,8) for a in(0.5,2.6,4.7)]; m.C('panelahsap',(0,0,.28),.03,.25,n=12); m.S('dunya',(0,0,.86),.3,n=40); m.T('pirinc',[(.335*math.cos(a),0,.86+.335*math.sin(a)) for a in[-1.7+i*.16 for i in range(22)]],.012,8); m.T('panelahsap',[(.4*math.cos(a),.4*math.sin(a),.84) for a in[i*math.pi/16 for i in range(33)]],.022,10); m.P((-.3,-.3,0),(.3,.3,1.15))
def akvaryum():
    m=Mob('akvaryum'); m.K('siyah',(-1,-.3,0),(1,.3,.75),.012); m.K('siyah',(-1.01,-.31,1.5),(1.01,.31,1.58),.01); m.K('su',(-.98,-.28,.77),(.98,.28,1.46),0); m.K('cam',(-1,-.3,.75),(1,.3,1.5),.004); m.K('boyali',(-.98,-.28,.75),(.98,.28,.8),.01,renk=(.35,.28,.18)); m.K('led_m',(-.9,-.1,1.485),(.9,.1,1.5),0)
    for i in range(26): x=random.uniform(-.9,.9); y=random.uniform(-.2,.2); h=random.uniform(.15,.55); d=random.uniform(-.08,.08); m.T('boyali',[(x,y,.8),(x+d,y,.8+h*.5),(x-d*.5,y,.8+h)],.009,5,renk=(.04,random.uniform(.18,.35),.06))
    for i in range(9): x,y,z=random.uniform(-.8,.8),random.uniform(-.18,.18),random.uniform(1.0,1.38); m.S('boyali',(x,y,z),.045,(1,.3,.55),12,renk=random.choice([(.8,.25,.03),(.1,.3,.8),(.8,.7,.1)])); 
    m.P((-1,-.3,0),(1,.3,1.58))
def kumasli(ad,kur,pay=.75): # gercek kumas benzetimi: ortulu esya
    m=Mob(ad); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; bxs=kur; 
    for a,b in bxs: bpy.ops.mesh.primitive_cube_add(size=1,location=[(p+q)/2 for p,q in zip(a,b)]); o=bpy.context.object; o.scale=[abs(q-p) for p,q in zip(a,b)]; bpy.ops.object.transform_apply(scale=True); o.modifiers.new('b','BEVEL').width=.05; o.modifiers.new('c','COLLISION'); o.collision.thickness_outer=.015
    bpy.ops.mesh.primitive_plane_add(size=6,location=(0,0,0)); p=bpy.context.object; p.modifiers.new('c','COLLISION'); p.collision.thickness_outer=.01; X=max(abs(v) for a,b in bxs for v in(a[0],b[0]))+pay; Y=max(abs(v) for a,b in bxs for v in(a[1],b[1]))+pay; Z=max(b[2] for a,b in bxs); bpy.ops.mesh.primitive_grid_add(x_subdivisions=int(X*2/.055),y_subdivisions=int(Y*2/.055),size=1,location=(.03,.05,Z+.06)); c=bpy.context.object; c.scale=(X*2,Y*2,1); c.rotation_euler.z=.09; bpy.ops.object.transform_apply(scale=True,rotation=True); k=c.modifiers.new('k','CLOTH'); k.settings.quality=6; k.settings.mass=.35; k.settings.bending_stiffness=.6; k.settings.tension_stiffness=18; k.settings.compression_stiffness=18; k.collision_settings.distance_min=.012; k.point_cache.frame_end=75
    for f in range(1,76): S.frame_set(f)
    me=c.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); bm=bmesh.new(); bm.from_mesh(me); bm.transform(c.matrix_world); [bmesh.ops.smooth_vert(bm,verts=bm.verts,factor=.4,use_axis_x=True,use_axis_y=True,use_axis_z=True) for _ in range(2)]; u=bm.loops.layers.uv.verify()
    for f in bm.faces:
        for l in f.loops: l[u].uv=l.vert.co.xy
    while bm.loops.layers.uv.keys()!=['UV']:
        q=[x for x in bm.loops.layers.uv.values() if x.name!='UV']; bm.loops.layers.uv.remove(q[0]) if q else None
        if not bm.loops.layers.uv.keys(): bm.loops.layers.uv.new('UV')
    m.p.clear(); m.ekle('ortu',bm,yumusak=True); m.kol=[]; [m.P((a[0],a[1],0),b) for a,b in bxs]; return m
def ortu0(): kumasli('ortulukoltuk',[((-.95,-.4,0),(.95,.35,.45)),((-.95,.2,.4),(.95,.45,.85)),((-1.0,-.4,0),(-.8,.4,.62)),((.8,-.4,0),(1.0,.4,.62))])
def ortu1(): kumasli('ortulumasa',[((-.7,-.4,0),(.7,.4,.78)),((-.35,-.2,.7),(.15,.2,1.15))])
def ortu2(): kumasli('ortuluheykel',[((-.28,-.28,0),(.28,.28,.9)),((-.14,-.12,.8),(.14,.12,1.6)),((-.09,-.09,1.5),(.09,.09,1.85))])
def ortu3(): kumasli('ceset',[((-.95,-.22,0),(-.15,.22,.24)),((-.2,-.16,0),(.85,.16,.16)),((.75,-.14,0),(.95,.14,.27))],.16) # ortulu beden
def manken():
    m=Mob('manken'); m.C('krom',(0,0,0),.17,.015,n=28,pah=.004); m.C('krom',(.0,.03,.01),.012,.95,n=8); prof=[(.0,.86),(.13,.9),(.165,.97),(.155,1.05),(.12,1.14),(.125,1.22),(.15,1.32),(.165,1.4),(.14,1.46),(.06,1.5),(.045,1.53),(.045,1.58)]
    bm=bmesh.new(); n=28; H=[[bm.verts.new((r*math.cos(i*2*math.pi/n)*1.15,r*math.sin(i*2*math.pi/n)*.72,z)) for i in range(n)] for r,z in((max(.002,r),z) for r,z in prof)]; [bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i])) for a,b in zip(H,H[1:]) for i in range(n)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); m.ekle('manken',bm,yumusak=True); m.S('manken',(0,-.005,1.68),.088,(.88,1,1.25),24)
    for s in(-1,1): m.S('manken',(s*.19,0,1.42),.052,n=14); m.T('manken',[(s*.19,0,1.42),(s*.225,.01,1.28),(s*.24,.0,1.15),(s*.24,-.04,1.0),(s*.235,-.08,.88)],.034,12,yay=.05); m.S('manken',(s*.235,-.09,.84),.036,(.7,1,1.5),12); m.T('manken',[(s*.085,0,.95),(s*.095,-.01,.72),(s*.095,-.015,.48),(s*.1,.01,.26),(s*.1,.015,.08)],.055,14,yay=.08); m.S('manken',(s*.1,-.045,.05),.05,(.8,1.9,.8),12)
    m.P((-.2,-.12,0),(.2,.12,1.75))
def tas(m,mt,p,r,ol=(1,1,1),t=0):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r); o=Vector((t*3.1,t*1.7,t))
    for v in bm.verts: c=v.co/r; q=max(abs(c.x),abs(c.y),abs(c.z)); v.co=(c/q*.5+c*.45)*r*(1+.35*noise.noise(c*1.3+o)); v.co=Vector((v.co.x*ol[0],v.co.y*ol[1],v.co.z*ol[2]))
    m.ekle(mt,bm,yumusak=False,M=Matrix.Translation(p)@Euler((t,t*2,t*3)).to_matrix().to_4x4())
def moloz():
    m=Mob('moloz'); 
    for i in range(95): a=random.uniform(0,6.28); d=random.random()**.8; r=random.uniform(.05,.26)*(1.15-d*.7); tas(m,random.choice(['beton2','beton2','beton','siva2']),Vector((1.5*d*math.cos(a),1.1*d*math.sin(a),max(.02,.55*(1-d)-.03))),r,(1,random.uniform(.6,1.2),random.uniform(.4,.9)),i*1.37)
    for i in range(9): a=random.uniform(0,6.28); m.T('pas',[(.4*math.cos(a),.4*math.sin(a),.2),(.8*math.cos(a),.8*math.sin(a),.55),(1.1*math.cos(a+.3),1.1*math.sin(a+.3),.6+random.uniform(0,.4))],.009,6,yay=.12)
    m.P((-.8,-.6,0),(.8,.6,.4))
def dosemeparca(): # kirik doseme plakasi 2.4x3 (rampa/tavan), z=0 ust
    m=Mob('dosemeparca'); o=[]; n=26
    for i in range(n): a=2*math.pi*i/n; c,s=math.cos(a),math.sin(a); q=max(abs(c)/1.2,abs(s)/1.5); r=1/q*random.uniform(.86,1.03); o.append((r*c,r*s))
    m.F('beton2',o,-.22,.22,.02); [m.T('pas',[(x*.8,y*.8,-.1),(x*1.02,y*1.02,-.1),(x*1.16,y*1.16,-.1-random.uniform(0,.22))],.008,6,yay=.05) for x,y in o]
def celikkiris(): # 4 m I kiris
    m=Mob('kiris'); m.K('pas',(-2,-.09,-.012),(2,.09,.012),.003); m.K('pas',(-2,-.008,0),(2,.008,.26),0); m.K('pas',(-2,-.09,.25),(2,.09,.274),.003)
def tavankiris(): # acik tavan: 4 m kiris + kanal; ust z=0
    m=Mob('acikkiris'); m.K('siyah',(-2,-.1,-.02),(2,.1,0),.003); m.K('siyah',(-2,-.008,-.28),(2,.008,0),0); m.K('siyah',(-2,-.1,-.3),(2,.1,-.28),.003); [m.K('siyah',(x-.006,-.09,-.28),(x+.006,.09,-.02),0) for x in(-1.6,-.8,0,.8,1.6)]
def kanal(): # yuvarlak havalandirma kanali 3 m, eksen x, merkez z=0
    m=Mob('kanal'); m.C('celik',(-1.5,0,0),.26,3,'x',n=30); [m.C('celik',(x-.02,0,0),.28,.04,'x',n=30,pah=.005) for x in(-1.48,-.5,.5,1.48)]; m.K('celik',(-.2,-.2,-.3),(.2,.2,-.24),.006); [m.K('siyah_',(-.17+i*.05,-.17,-.303),(-.14+i*.05,.17,-.3),0) for i in range(7)]
L=[hastayatagi,serum,monitorarabasi,ameliyatlambasi,cekerocak,ilacdolabi,perde,tablo0,tablo1,tablo2,tablo3,heykel0,heykel1,heykel2,piyano,bar,kure,akvaryum,manken,moloz,dosemeparca,celikkiris,tavankiris,kanal]
O=[ortu0,ortu1,ortu2,ortu3]
