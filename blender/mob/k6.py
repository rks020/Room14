from arac import *
# Dusman donanimi: asker modelinin dinlenme durusu uzerine oturtulur; kokeni modelin kokeniyle ayni (oyunda kemige tersinir)
_P=None
def beden():
    global _P
    if _P: return _P
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=KOK+'/oyun/karakter/operator.glb'); _P=[]
    for o in [q for q in bpy.data.objects if q not in a]:
        if o.type=='MESH' and o.vertex_groups:
            mt={}
            for f in o.data.polygons:
                for v in f.vertices: mt[v]=o.data.materials[f.material_index].name
            for v in o.data.vertices:
                if v.groups: g=max(v.groups,key=lambda g:g.weight); _P.append((o.vertex_groups[g.group].name.replace('Bip01 ',''),mt.get(v.index,''),tuple(o.matrix_world@v.co)))
    for o in [q for q in bpy.data.objects if q not in a]: bpy.data.objects.remove(o)
    return _P
def kabuk(m,mal,sec,sis,pah=.008,aci=16,kes=None):
    p=[Vector(c) for b,t,c in beden() if sec(b,t,*c)]; bm=bmesh.new(); [bm.verts.new(q) for q in p]; bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.012); r=bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    bmesh.ops.dissolve_limit(bm,angle_limit=math.radians(aci),verts=bm.verts,edges=bm.edges); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.normal_update(); n=[(v,v.normal.copy()) for v in bm.verts]
    for v,k in n: v.co+=k*sis
    for a,b in(kes or []): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=a,plane_no=b,clear_outer=True); e=[x for x in bm.edges if x.is_boundary]; e and bmesh.ops.edgeloop_fill(bm,edges=e); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    m.ekle(mal,bm,pah)
def gogus():
    m=Mob('zirh_gogus'); kabuk(m,'zirh',lambda b,t,x,y,z:1.17<z<1.47 and abs(x)<.21 and b in('Spine','Spine1','Spine2','L Clavicle','R Clavicle'),.030)
    kabuk(m,'zirh2',lambda b,t,x,y,z:1.40<z<1.56 and abs(x)<.15 and b in('Spine1','Spine2','Neck','L Clavicle','R Clavicle'),.030)
    for i in range(3): m.K('zirh2',(-.15,-.262,1.20+i*.075),(.15,-.232,1.255+i*.075),.007)
    [m.C('celik',(s*.165,-.245,z),.012,-.018,'y',n=10,pah=.002) for s in(-1,1) for z in(1.20,1.42)]; [m.K('siyah',(s*.13-.022,-.25,1.40),(s*.13+.022,.10,1.545),.006) for s in(-1,1)]
def bel():
    m=Mob('zirh_bel'); kabuk(m,'zirh2',lambda b,t,x,y,z:.93<z<1.13 and b in('Spine','Pelvis'),.022); m.K('zirh',(-.13,-.265,.74),(.13,-.235,.98),.01,don=(-7,0,0)); [m.K('zirh',(s*.265-.018,-.10,.76),(s*.265+.018,.12,1.0),.008,don=(0,s*-6,0)) for s in(-1,1)]
def omuz(y):
    def f():
        m=Mob('zirh_omuz'+('L' if y>0 else 'R')); M=Matrix.Translation((y*.255,.022,1.405))@Matrix.Rotation(y*math.radians(38),4,'Y')
        for i,(r,z) in enumerate(((.112,.045),(.102,-.035),(.092,-.105))): bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=r); bm.transform(M@Matrix.Translation((y*.012,0,z))@Matrix.Diagonal((.95,1.06,.72,1))); m.ekle('zirh' if i%2==0 else 'zirh2',bm,0,yumusak=False)
    f.__name__='omuz'+('L' if y>0 else 'R'); return f
def but(y):
    def f(): m=Mob('zirh_but'+('L' if y>0 else 'R')); m.L('zirh',(y*.105,-.01,.545),[(.06,0),(.104,.02),(.122,.16),(.118,.27),(.07,.29)],9); m.K('zirh2',(y*.105-.055,-.158,.60),(y*.105+.055,-.118,.78),.01); m.K('siyah',(y*.105-.125,-.03,.67),(y*.105+.125,.02,.70),.004)
    f.__name__='but'+('L' if y>0 else 'R'); return f
def kaval(y):
    def f(): m=Mob('zirh_kaval'+('L' if y>0 else 'R')); m.L('zirh',(y*.113,.004,.14),[(.055,0),(.082,.02),(.095,.18),(.090,.28),(.05,.30)],9); m.S('zirh2',(y*.109,-.075,.475),.062,(1,.62,1.15),12); m.K('zirh2',(y*.113-.04,-.112,.18),(y*.113+.04,-.082,.38),.008)
    f.__name__='kaval'+('L' if y>0 else 'R'); return f
def kask():
    m=Mob('zirh_kask'); kabuk(m,'zirh',lambda b,t,x,y,z:b=='Head' and t in('helmet','face') and z>1.60,.020,.01,14); kabuk(m,'zirh2',lambda b,t,x,y,z:b=='Head' and t in('mask','face') and z<1.70 and y<.03,.022,.008,12)
    m.K('siyah_',(-.078,-.196,1.672),(.078,-.120,1.722),.006); [m.K('led_k',(s*.036-.020,-.199,1.692),(s*.036+.020,-.192,1.700),.001) for s in(-1,1)]; [m.C('siyah',(s*.05,-.165,1.60),.022,-.030,'y',n=14,pah=.003) for s in(-1,1)];
def maske():
    m=Mob('maske'); kabuk(m,'maskebeyaz',lambda b,t,x,y,z:b=='Head' and t in('mask','face','eyes') and y<-.02,.016,.004,9)
    [m.K('siyah_',(s*.036-.022,-.172,1.677),(s*.036+.022,-.118,1.700),.004,don=(0,s*-14,0)) for s in(-1,1)]; [m.S('led_k',(s*.036,-.168,1.688),.0065,n=10) for s in(-1,1)]; m.K('kirmiziboya',(-.004,-.176,1.575),(.004,-.10,1.665),.001); [m.K('siyah_',(x-.0015,-.170,1.598),(x+.0015,-.12,1.626),0) for x in(-.03,-.018,-.006,.006,.018,.03)]
def pala(): # kokeni kabza ortasi, agiz +z yonunde (oyunda ileri)
    m=Mob('pala'); m.K('siyah',(-.013,-.018,-.065),(.013,.018,.065),.006); m.K('celik',(-.016,-.03,.065),(.016,.03,.078),.003); m.F('celik',[(-.0022,-.026),(.0022,-.026),(.0022,.022),(0,.032),(-.0022,.022)],.075,.40,0)
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bm.transform(Matrix.Translation((0,-.004,.50))@Matrix.Rotation(math.radians(16),4,'X')@Matrix.Diagonal((.0042,.052,.10,1))); m.ekle('celik',bm,0)
def kalkan(): # one (-y) bombeli balistik kalkan, kokeni orta
    m=Mob('kalkan'); R=.62
    def yay(mal,x0,x1,z0,z1,ka,on=0,pah=.004,N=9):
        X=[x0+(x1-x0)*i/N for i in range(N+1)]; F=lambda x,d:(x*(1+d/R),-(math.sqrt(R*R-x*x)-R+.10)-d); m.F(mal,[F(x,on) for x in X]+[F(x,on-ka) for x in X[::-1]],z0,z1-z0,pah)
    yay('zirh',-.31,.31,-.62,.22,.016); yay('zirh',-.31,-.19,.22,.46,.016,N=3); yay('zirh',.19,.31,.22,.46,.016,N=3); yay('zirh',-.31,.31,.46,.60,.016); yay('kalkancam',-.195,.195,.215,.465,.022,.002,.002)
    yay('siyah',-.335,-.30,-.64,.62,.03,.008,N=2); yay('siyah',.30,.335,-.64,.62,.03,.008,N=2); yay('siyah',-.32,.32,.59,.63,.03,.008); yay('siyah',-.32,.32,-.65,-.61,.03,.008); [yay('siyah',-.20,.20,z,z+.02,.012,.010) for z in(.205,.455)]
    [m.C('celik',(x,-.112-(.02 if abs(x)<.2 else -.03),z),.013,-.012,'y',n=10,pah=.002) for x in(-.26,.26) for z in(-.5,-.2,.1,.52)]; m.K('siyah',(-.09,.02,-.03),(.09,.045,.0),.006); [m.K('siyah',(s*.09-.012,-.09,-.03),(s*.09+.012,.045,0),.004) for s in(-1,1)]; yay('kalkanyazi',-.17,.17,-.10,-.02,.004,.0045,0)
def koltesisat(): # 8. kat: buyuk devre salteri (kol ayri)
    m=Mob('salter'); K=m.K; K('sari',(-.30,-.17,0),(.30,.0,1.75),.012); K('siyah',(-.25,-.185,.95),(.25,-.165,1.55),.006); K('siyah',(-.07,-.21,1.02),(.07,-.18,1.48),.006); [m.C('celik',(x,-.17,z),.012,-.012,'y',n=10,pah=.002) for x in(-.26,.26) for z in(.06,1.69)]; K('kirmiziboya',(-.2,-.18,.62),(.2,-.168,.80),.004); [m.C('boru',(x,-.085,1.75),.035,2.2,n=14) for x in(-.15,.15)]; [K('siyah',(-.2,-.176,.15+i*.05),(.2,-.168,.17+i*.05),0) for i in range(6)]
    m.P((-.3,-.17,0),(.3,0,1.75))
def salterkol():
    m=Mob('salterkol'); [m.K('celik',(s*.045-.008,-.012,-.02),(s*.045+.008,.012,.24),.003) for s in(-1,1)]; m.C('kirmiziboya',(-.075,0,.24),.019,.15,'x',n=16,pah=.004); m.C('celik',(-.06,0,0),.022,.12,'x',n=14,pah=.003)
def terminal():
    m=Mob('terminal'); K=m.K; K('siyah',(-.55,-.32,0),(.55,.30,.08),.01); [K('celik',(s*.5-.04,-.26,.08),(s*.5+.04,.26,.86),.006) for s in(-1,1)]; K('celik',(-.60,-.36,.86),(.60,.32,.91),.008); K('siyah',(-.34,-.26,.91),(.34,-.06,.935),.006); [K('plastik',(-.32+i*.044,-.245+j*.042,.935),(-.285+i*.044,-.212+j*.042,.944),.003,seg=1) for i in range(15) for j in range(4)]; K('plastik',(-.42,.10,1.0),(.42,.15,1.50),.012); K('led_y',(-.39,.094,1.035),(.39,.1,1.465),0); K('siyah',(-.05,.12,.91),(.05,.17,1.02),.006); K('siyah',(.44,-.2,.91),(.56,.2,1.25),.008); [K('led_m',(.435,-.15+i*.07,1.12),(.44,-.12+i*.07,1.15),0) for i in range(5)]; m.T('siyah_',[(-.5,.2,.9),(-.62,.32,.5),(-.5,.42,.02),(-.2,.6,.012)],.012,8,yay=.12)
    m.P((-.6,-.36,0),(.6,.32,.95))
L=[gogus,bel,omuz(1),omuz(-1),but(1),but(-1),kaval(1),kaval(-1),kask,maske,kalkan,koltesisat,salterkol,terminal]
