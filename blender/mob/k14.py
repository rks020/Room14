# Denetimin ikinci turu: duz kalan mobilya, yapi ve agir asker zirhi. Dis olculer ve carpisma kutulari eski kurgudan gelir.
from arac import *
import arac,k1,k3,k4,k5,k6,k10
from k13 import yaz,vida,izgara,yan,tehlike,bul
def kur(f,mod,ad,ren={},yeni=None,ince=0): # eski kurgu; yeni = baska adla (baska tohum) cesit, ince = yuvarlaklarda en az kenar
    asil=mod.Mob
    class M2(Mob):
        def __init__(s,a,*k): Mob.__init__(s,yeni or a,*k)
        def ekle(s,m,bm,*a,**k): return Mob.ekle(s,ren.get(m,m),bm,*a,**k)
        def L(s,m,p,prof,n=28,**k): return Mob.L(s,m,p,prof,max(n,ince),**k)
        def S(s,m,p,r,ol=(1,1,1),n=20,**k): return Mob.S(s,m,p,r,ol,max(n,ince),**k)
    mod.Mob=M2; f(); mod.Mob=asil; m=arac.MODEL[yeni or ad]; m.__class__=Mob; return m
class don: # yerel donusum blogu
    def __init__(s,m,X): s.m=m; s.X=X
    def __enter__(s): s.e=s.m.M.copy(); s.m.M=s.e@s.X
    def __exit__(s,*k): s.m.M=s.e
RZ=lambda a:Matrix.Rotation(math.radians(a),4,'Z'); RX=lambda a:Matrix.Rotation(math.radians(a),4,'X'); TR=lambda *p:Matrix.Translation(p)
def cerceve(m,mal,x0,x1,z0,z1,y,k=.012,d=.004): # -y yuzunde ince cerceve
    for a,b in(((x0,z0),(x1,z0+k)),((x0,z1-k),(x1,z1)),((x0,z0),(x0+k,z1)),((x1-k,z0),(x1,z1))): m.K(mal,(a[0],y-d,a[1]),(b[0],y,b[1]),.001,seg=1)
def cizgi(m,x0,x1,z,y,w=.0025,mal='siyah_'): m.K(mal,(x0,y-.0006,z),(x1,y+.0004,z+w),0)
def satirlar(m,x,z,y,g,n,ad=.012): [cizgi(m,x,x+g*(.95-.35*((i*7)%5)/5),z-i*ad,y,.0014) for i in range(n)]
def turnike():
    m=kur(k1.turnike,k1,'turnike'); K=m.K
    for a in(90,-90):
        with don(m,RZ(a)):
            y=-.125; cerceve(m,'celik',-.51,.51,.19,.71,y,.016,.008); izgara(m,-.44,-.12,.25,.40,y); K('celik',(-.06,y-.004,.24),(.44,y,.66),.002); cizgi(m,-.06,.44,.45,y-.004); [vida(m,x,y-.004,z,.006) for x in(-.04,.42) for z in(.26,.64)]
            K('siyah',(.36,y-.010,.52),(.40,y-.003,.60),.003); yaz(m,'siyah_',(.13,y-.0046,.57),'GECIS 1',.055); yaz(m,'siyah_',(.13,y-.0046,.515),'TEK KISI GECER',.020); K('sari',(-.42,y-.0015,.50),(-.16,y,.64),.0005,seg=1); yaz(m,'siyah_',(-.29,y-.002,.595),'DIKKAT',.036); yaz(m,'siyah_',(-.29,y-.002,.540),'KOLLAR DONER',.020)
            for x in(-.60,.60): cizgi(m,x-.055,x+.055,.80,-.12); cizgi(m,x-.055,x+.055,.14,-.12); [vida(m,x+s*.045,-.12,z,.006) for s in(-1,1) for z in(.17,.77)]
    y=-.68; cerceve(m,'cerceve',-.068,.068,.682,.818,y,.018,.014); K('siyah',(-.07,y-.004,.42),(.07,y,.62),.003); yaz(m,'beyaz',(0,y-.0046,.575),'KART',.030); yaz(m,'beyaz',(0,y-.0046,.535),'OKUTUN',.022); [m.T('beyaz',[(.012*r*math.cos(t),y-.005,.462+.012*r*math.sin(t)) for t in(.8,1.2,1.57,1.94,2.34)],.0018,4) for r in(1,2,3)]; K('celik',(-.09,y-.004,.10),(.09,y,.36),.003); [vida(m,s*.075,y-.004,z,.006) for s in(-1,1) for z in(.12,.34)]
    with don(m,RZ(180)): K('celik',(-.09,y-.004,.10),(.09,y,.62),.003); izgara(m,-.06,.06,.15,.30,y-.004); yaz(m,'siyah_',(0,y-.0046,.50),'SERVIS',.028); m.C('krom',(0,y-.004,.42),.010,-.004,'y',n=16,pah=.001); K('siyah_',(-.001,y-.0085,.414),(.001,y-.0075,.426),0)
    yaz(m,'beyaz',(0,-.445,1.0204),'KART',.022,yat=True); K('siyah',(-.06,.10,.970),(.06,.45,.974),.001); yaz(m,'beyaz',(0,.27,.9745),'<',.10,yat=True,yon=90)
    m.C('celik',(.12,0,.78),.088,.012,'x',n=32,pah=.003); [m.C('krom',(.131,.074*math.cos(t),.78+.074*math.sin(t)),.0075,.004,'x',n=6) for t in[i*math.pi/3 for i in range(6)]]; m.C('krom',(.208,0,.78),.034,.012,'x',n=28,pah=.004); m.C('plastik',(.775,0,.78),.0205,.045,'x',n=18,pah=.005); m.C('siyah',(.30,0,.78),.0190,.004,'x',n=18)
    for s in(-1,1): [m.C('krom',(s*.13,y,.06),.009,.005,n=6) for y in(-.64,-.2,.2,.64)]
def davlumbaz():
    m=kur(k3.davlumbaz,k3,'davlumbaz'); K=m.K
    for v in m.p['siyah'].verts: v.co.z+=.004
    for i in range(8): # damlaliklı yag filtreleri
        x=-1.4+i*.35; [K('krom',(x+.012+k*.0345,-.485,-.0648),(x+.030+k*.0345,.485,-.0605),.0008,seg=1) for k in range(8)]; K('celik',(x+.12,-.03,-.0650),(x+.18,.03,-.0606),.001,seg=1)
    aci=math.degrees(math.atan2(.55,.35)); L=.652
    with don(m,TR(0,-.6,0)@RX(aci)):
        for x in(-.75,0,.75): K('celik',(x-.014,.015,-.001),(x+.014,L-.01,.007),.003); [m.C('krom',(x+s*.030,.05+j*.09,0),.0045,.003,n=8) for s in(-1,1) for j in range(7)]
        K('celik',(-1.44,.006,-.001),(1.44,.026,.004),.001); K('siyah',(-.60,.16,0),(-.18,.40,.004),.001); [yaz(m,'beyaz',(-.39,a,.0044),t,b,yat=True) for a,t,b in((.34,'FILTRELER',.050),(.275,'HAFTALIK TEMIZLENIR',.030),(.215,'SON BAKIM: 02.03',.030))]
        K('sari',(.20,.18,0),(.56,.38,.002),.0005,seg=1); yaz(m,'siyah_',(.38,.31,.0024),'YANGIN',.050,yat=True); yaz(m,'siyah_',(.38,.235,.0024),'SONDURME HATTI',.027,yat=True)
    for z in(.56,.96,1.36): K('celik',(-.412,-.212,z),(.412,.362,z+.022),.003); [m.C('krom',(x,-.2125,z+.011),.007,-.004,'y',n=6) for x in(-.36,-.12,.12,.36)]
    izgara(m,-.26,.26,.68,.86,-.2); y=-.63; [m.C('siyah',(1.10+i*.09,y,-.030),.016,-.006,'y',n=18,pah=.002) for i in range(4)]; [yaz(m,'siyah_',(1.10+i*.09,y-.0008,-.0545),t,.008) for i,t in enumerate(('ISIK','I','II','III'))]; [vida(m,x,y,-.030,.006) for x in(-1.46,-.75,0,.75,.98)]
    m.T('krom',[(-1.30,-.55,.12),(-1.30,-.66,.02) if 0 else (-1.30,-.56,.14),(-1.18,-.50,.20),(1.18,-.50,.20)],.008,8,yay=.03); [m.L('krom',(x,-.505,.155),[(.012,.04),(.012,.01),(.006,0)],10) for x in(-.9,-.3,.3,.9)]
def klozet():
    m=kur(k1.klozet,k1,'klozet',ince=36); K=m.K; y=.1
    m.C('siyah_',(0,-.05,.3005),.045,.002,n=20); m.C('siyah_',(0,.12,.9095),.016,.002,n=16); [m.C('siyah_',(.030*math.cos(t),.12+.030*math.sin(t),.9095),.004,.002,n=8) for t in[i*math.pi/3 for i in range(6)]]
    cizgi(m,-.186,.186,.60,y); cizgi(m,-.186,.186,.80,y); [vida(m,sx*.172,y,z,.007) for sx in(-1,1) for z in(.10,.58,.63,.77)]
    m.C('siyah',(.115,y,.70),.030,-.004,'y',n=26,pah=.001); m.C('krom',(.115,y-.003,.70),.023,-.012,'y',n=26,pah=.004); m.C('krom',(.06,.12,.958),.016,.018,n=20,pah=.004); m.C('krom',(-.06,.12,.958),.016,.018,n=20,pah=.004)
    K('siyah_',(-.165,y-.0008,.645),(-.035,y+.002,.755),0); cerceve(m,'krom',-.175,-.025,.635,.765,y,.012,.006); m.C('kagit',(-.150,y-.018,.700),.040,.10,'x',n=24,pah=.002); m.C('siyah_',(-.1505,y-.018,.700),.014,.101,'x',n=14); K('kagit',(-.148,y-.0590,.625),(-.052,y-.0575,.700),0)
    m.L('krom',(0,-.05,0),[(.165,0),(.165,.006),(.142,.010)],32); [m.C('krom',(.152*math.cos(t),-.05+.152*math.sin(t),.005),.008,.006,n=6) for t in(-2.6,-1.57,-.54,.5)]; m.T('krom',[(.186*math.cos(t),-.05+.186*math.sin(t),.402) for t in[i*2*math.pi/40 for i in range(41)]],.008,8)
    K('celik',(-.19,.115,.02),(.19,.29,.06),.003); m.C('siyah',(0,y,.80),.0001,.0001,n=3) if 0 else None; yaz(m,'siyah_',(0,y-.0008,.825),'BLOK C / 07',.018)
def ameliyatlamba():
    m=kur(k4.ameliyatlambasi,k4,'ameliyatlamba'); K=m.K; mr=[(.7,0)]+[(.7+.2*math.cos(a),.2*math.sin(a)) for a in[i*math.pi/3 for i in range(6)]]
    for x,y in mr: m.T('krom',[(x+.079*math.cos(t),y+.079*math.sin(t),-.907) for t in[i*2*math.pi/24 for i in range(25)]],.0055,6); [K('siyah',(x-.072,y-.0012,-.9085),(x+.072,y+.0012,-.9055),0,don=(0,0,a)) for a in(0,60,120)]
    m.T('siyah',[(.7+.342*math.cos(t),.342*math.sin(t),-.898) for t in[i*2*math.pi/40 for i in range(41)]],.009,6); m.C('siyah',(.7,0,-.925),.026,.022,n=22,pah=.004); m.L('beyaz',(.7,0,-1.035),[(.010,0),(.017,.006),(.015,.03),(.018,.06),(.015,.09),(.022,.112)],20)
    [m.C('siyah',(p[0],p[1],p[2]),.040,h,'z',n=26,pah=.005) for p,h in(((0,0,-.33),.045),((.7,0,-.38),.045),((.7,0,-.74),.05))]; [m.C('krom',(x,0,-.35),.034,.010,'x',n=24,pah=.002) for x in(.10,.60)]
    K('beyaz',(.14,-.040,-.392),(.56,.040,-.310),.014,seg=3); yaz(m,'maviboya',(.35,-.0406,-.350),'OP-2  AZAMI 38 KG',.026); vida(m,.17,-.040,-.35,.006); vida(m,.53,-.040,-.35,.006)
    for i in range(10): t=i*2*math.pi/10; r=.205; K('siyah_',(.7+r*math.cos(t)-.040,r*math.sin(t)-.004,-.766),(.7+r*math.cos(t)+.040,r*math.sin(t)+.004,-.7625),0,don=(0,20 if 0 else 0,math.degrees(t)))
    [m.C('krom',(.115*math.cos(t),.115*math.sin(t),-.062),.008,.004,n=6) for t in[i*math.pi/3 for i in range(6)]]; m.T('siyah_',[(.04,.03,-.06),(.05,.045,-.30),(.12,.045,-.30),(.60,.045,-.31),(.665,.04,-.42),(.665,.035,-.74)],.005,6,yay=.04)
    m.S('siyah',(.7,.45,-1.09),.016,n=12); m.C('siyah',(.7,.45,-1.085),.013,.09,n=16,pah=.003)
def cekerocak():
    m=kur(k4.cekerocak,k4,'cekerocak'); K=m.K; y=-.395
    for s in(-1,1): x=s*.4; K('krom',(s*.045-.006,y-.024,.52),(s*.045+.006,y-.016,.72),.003); [K('krom',(s*.045-.006,y-.020,z),(s*.045+.006,y,z+.012),.002) for z in(.53,.70)]; [m.C('krom',(s*.775,y+.003,z),.007,.05,n=12) for z in(.12,.70)]; cerceve(m,'karodolap',x-.35,x+.35,.10,.78,y,.02,.004)
    K('sari',(-.62,y-.0015,.34),(-.40,y,.56),.0005,seg=1); yaz(m,'siyah_',(-.51,y-.002,.49),'!',.10); yaz(m,'siyah_',(-.51,y-.002,.405),'ASIT',.048); yaz(m,'siyah_',(-.51,y-.002,.365),'ELDIVEN KULLAN',.018); yaz(m,'maviboya',(.40,y-.0006,.50),'COZUCU',.055)
    y=-.38
    for s,L in((-1,('sari','maviboya','yesilboya')),(1,())): # musluklar solda, kumanda sagda
        for i,c in enumerate(L): z=1.02+i*.10; m.C('krom',(-.77,y,z),.012,-.022,'y',n=16); m.C(c,(-.77,y-.018,z),.020,-.014,'y',n=8,pah=.003); K(c,(-.773,y-.036,z-.018),(-.767,y-.030,z+.018),.001); yaz(m,'siyah_',(-.77,y-.0006,z-.040),('GAZ','SU','HAVA')[i],.014)
    K('plastik',(.745,y-.006,1.00),(.795,y,1.34),.003); K('ekran2',(.750,y-.0072,1.28),(.790,y-.0056,1.325),0); yaz(m,'siyah_',(.770,y-.0076,1.302),'0.5',.018); [m.C(c,(.770,y-.006,z),.010,-.005,'y',n=16,pah=.001) for c,z in(('led_y',1.245),('siyah',1.205),('siyah',1.165),('kirmiziboya',1.115))]; [K('beyaz',(.752,y-.009,z),(.788,y-.005,z+.040),.002) for z in(1.012,1.058)]
    K('celik',(-.55,y-.004,1.90),(.55,y,2.18),.003); izgara(m,.16,.50,1.95,2.13,y-.004); yaz(m,'siyah_',(-.18,y-.0046,2.09),'CEKER OCAK 2',.062); yaz(m,'siyah_',(-.18,y-.0046,2.015),'HAVA HIZI 0.5 m/s  -  KAPAGI INDIRIN',.022); satirlar(m,-.48,1.975,y-.004,.45,2,.016); [vida(m,sx*.53,y-.004,z,.006) for sx in(-1,1) for z in(1.92,2.16)]
    for x in(-.37,0,.37): K('krom',(x-.004,-.342,1.262),(x+.004,-.336,1.75),.001,seg=1)
    K('krom',(-.30,-.385,1.236),(.30,-.360,1.252),.005); K('kirmiziboya',(-.7995,-.3812,1.50),(-.7405,-.3800,1.507),0); [K('siyah_',(-.70,.3585,z),(.70,.3605,z+.022),0) for z in(1.00,1.35,1.70)]; K('karodolap',(-.72,.352,1.04),(.72,.3595,1.32),.002)
    [K('beyaz',(x-.05,.340,1.12),(x+.05,.353,1.22),.004) or [m.C('siyah_',(x+q,.3405,1.17),.007,-.001,'y',n=10) for q in(-.014,.014)] for x in(.35,.52)]; K('celik',(.44,-.22,.899),(.68,.06,.903),.002); K('siyah_',(.46,-.20,.9025),(.66,.04,.9040),0); m.T('krom',[(.57,.12,.90),(.57,.12,1.10),(.57,.0,1.12),(.57,-.04,1.06)],.009,10,yay=.05); K('kagit',(-.28,-.30,.9005),(-.08,-.10,.9025),0,don=(0,0,12)); [m.C('celik',(0,0,z),.156,.02,n=28,pah=.003) for z in(2.34,2.72)]
def hastayatak():
    m=kur(k4.hastayatagi,k4,'hastayatak'); K=m.K
    for s in(-1,1):
        for z in(.592,.668): K('siyah_',(-.29,min(s*.4,s*.4012),z),(.94,max(s*.4,s*.4012),z+.003),0)
        K('beyaz',(-.12,min(s*.455,s*.463),.70),(.52,max(s*.455,s*.463),.80),.004); K('siyah',(.12,min(s*.462,s*.4655),.735),(.28,max(s*.462,s*.4655),.765),.001)
        for x in(-.85,.85): K('kirmiziboya',(x-.02,min(s*.37,s*.425),.115),(x+.05,max(s*.37,s*.425),.128),.003); K('celik',(x-.032,s*.35-.012,.05),(x-.024,s*.35+.012,.14),.002); K('celik',(x+.024,s*.35-.012,.05),(x+.032,s*.35+.012,.14),.002)
    for x in(-.02,.58): # baglama kayislari
        K('deri',(x-.022,-.408,.60),(x+.022,-.402,.70),.001); K('deri',(x-.022,-.408,.690),(x+.022,.408,.7165 if x>.1 else .698),.002); K('deri',(x-.022,.402,.60),(x+.022,.408,.70),.001); cz=.7175 if x>.1 else .699; K('krom',(x-.032,-.10,cz-.003),(x+.032,-.05,cz+.004),.002); K('siyah_',(x-.020,-.093,cz+.0035),(x+.020,-.057,cz+.0048),0)
    with don(m,RZ(90)): # ayak ucu panosu: +x yuzu
        y=-1.04; cerceve(m,'maviboya',-.36,.36,.52,.90,y,.018,.003); K('siyah_',(-.10,y-.0006,.85),(.10,y+.002,.88),0); K('celik',(-.13,y-.006,.56),(.09,y,.82),.002); K('kagit',(-.12,y-.0068,.57),(.08,y-.0055,.80),0); K('krom',(-.06,y-.010,.795),(.02,y-.004,.825),.002); yaz(m,'siyah_',(-.02,y-.0072,.775),'DENEK 14',.026); satirlar(m,-.11,.745,y-.0068,.18,9,.017); yaz(m,'kirmiziboya',(-.02,y-.0074,.600),'UYANDIRMAYIN',.018); K('beyaz',(.17,y-.003,.60),(.31,y,.70),.001); yaz(m,'siyah_',(.24,y-.0036,.65),'Y-07',.036)
    [m.T('krom',[(x0,0,.34),(x1,0,.50)],r,12) for x0,x1,r in((-.62,-.42,.022),(-.62,-.50,.012))]; K('siyah',(-.80,-.09,.30),(-.58,.09,.375),.006); K('plastik',(.58,-.4655,.60),(.66,-.452,.74),.004); [m.C(c,(.605+.030*(i%2),-.4655,.715-.03*(i//2)),.008,-.002,'y',n=12) for i,c in enumerate(('yesilboya','yesilboya','maviboya','maviboya'))]; m.T('siyah_',[(.62,-.456,.60),(.60,-.44,.42),(.35,-.33,.34),(-.55,-.12,.33)],.0045,6,yay=.05)
    [K('siyah_',(.12+i*.10,-.4312,.668),(.121+i*.10,-.4296,.706),0) for i in range(8)]; [K('maviboya',(x,-.431,.7142),(x+.014,.431,.7160),0) for x in(.14,.17)]
def ceset(): # govde bicimi: bas, omuz, gogus, kalca, bacaklar, ayak uclari; daha ince kumas
    KU=[((-.95,-.09,0),(-.74,.09,.20)),((-.72,-.23,0),(-.46,.23,.19)),((-.48,-.18,0),(-.18,.18,.22)),((-.20,-.18,0),(.06,.18,.19)),((.04,-.165,0),(.50,-.02,.155)),((.04,.02,0),(.50,.165,.155)),((.46,-.14,0),(.84,-.03,.115)),((.46,.03,0),(.84,.14,.115)),((.80,-.13,0),(.90,-.04,.235)),((.80,.04,0),(.90,.13,.235)),((-.42,.19,0),(.06,.26,.085))]
    m=Mob('ceset'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
    for a,b in KU: bpy.ops.mesh.primitive_cube_add(size=1,location=[(p+q)/2 for p,q in zip(a,b)]); o=bpy.context.object; o.scale=[abs(q-p) for p,q in zip(a,b)]; bpy.ops.object.transform_apply(scale=True); w=o.modifiers.new('b','BEVEL'); w.width=.045; w.segments=4; o.modifiers.new('c','COLLISION'); o.collision.thickness_outer=.010
    bpy.ops.mesh.primitive_plane_add(size=6); p=bpy.context.object; p.modifiers.new('c','COLLISION'); p.collision.thickness_outer=.008
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=62,y_subdivisions=24,size=1,location=(.035,-.07,.30)); c=bpy.context.object; c.scale=(2.12,.86,1); c.rotation_euler.z=.05; bpy.ops.object.transform_apply(scale=True,rotation=True); k=c.modifiers.new('k','CLOTH'); k.settings.quality=8; k.settings.mass=.35; k.settings.bending_stiffness=.25; k.settings.tension_stiffness=18; k.settings.compression_stiffness=18; k.collision_settings.distance_min=.008; k.point_cache.frame_end=90
    for f in range(1,91): S.frame_set(f)
    me=c.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); bm=bmesh.new(); bm.from_mesh(me); bm.transform(c.matrix_world); bmesh.ops.smooth_vert(bm,verts=bm.verts,factor=.35,use_axis_x=True,use_axis_y=True,use_axis_z=True); u=bm.loops.layers.uv.verify()
    for f in bm.faces:
        for l in f.loops: l[u].uv=l.vert.co.xy
    u=[l[u].uv.copy() for f in bm.faces for l in f.loops]; [bm.loops.layers.uv.remove(q) for q in list(bm.loops.layers.uv.values())]; n=bm.loops.layers.uv.new('UV'); it=iter(u)
    for f in bm.faces:
        for l in f.loops: l[n].uv=next(it)
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects)] # govde kutulari maskeyi golgelemesin
    m.p.clear(); m.ekle('ortu',bm,uv=False,yumusak=True); m.kol=[]; [m.P(a,b) for a,b in(((-.95,-.22,0),(-.15,.22,.24)),((-.2,-.16,0),(.85,.16,.16)),((.75,-.14,0),(.95,.14,.27)))]
    m.K('etiket',(.985,-.200,.012),(1.055,-.155,.0135),0,don=(0,0,18)); yaz(m,'siyah_',(1.020,-.178,.0140),'14',.030,yat=True,yon=18); m.T('siyah_',[(.99,-.185,.013),(.96,-.15,.016),(.93,-.11,.03)],.0012,4)
def serum():
    m=kur(k4.serum,k4,'serum'); K=m.K
    for x0,x1,z0,z1,c,t in((.07,.17,1.62,1.88,'maviboya',('SERUM','%0,9','500 ml')),(-.17,-.07,1.68,1.88,'siyah_',('KAN','0 Rh+','450 ml'))):
        x=(x0+x1)/2; K('etiket',(x0+.012,-.0212,z0+.055),(x1-.012,-.0198,z0+.135),0); [yaz(m,c,(x,-.0218,z0+.118-i*.024),q,.019) for i,q in enumerate(t)]; [cizgi(m,x1-.020,x1-.008,z0+.15+i*.014,-.0205,.0012) for i in range(int((z1-z0-.17)/.014))]; m.T('krom',[(x-.02,0,z1-.004),(x-.01,0,z1+.026),(x+.01,0,z1+.026),(x+.02,0,z1-.004)],.0025,6); m.C('plastik',(x-.014,0,z0-.020),.005,.022,n=10); m.C('kirmiziboya' if x<0 else 'maviboya',(x+.014,0,z0-.016),.006,.018,n=10)
    m.L('cam',(.12,0,1.50),[(.004,0),(.013,.008),(.013,.050),(.005,.060)],14); m.C('su',(.12,0,1.506),.011,.020,n=12); K('maviboya',(.108,-.010,1.37),(.132,.010,1.415),.003); m.C('beyaz',(.12,-.012,1.395),.009,.024,'y',n=14)
    m.T('kirmiziboya',[(-.12,0,1.68),(-.12,0,1.45),(-.05,-.02,1.33)],.003,5,yay=.06); K('siyah',(-.085,-.102,1.205),(.085,-.098,1.305),.001); K('ekran2',(-.055,-.1042,1.22),(.055,-.1018,1.29),0); yaz(m,'siyah_',(-.045,-.1046,1.272),'62 ml/s',.020,sol=True); yaz(m,'siyah_',(-.045,-.1046,1.246),'KALAN 04:12',.013,sol=True); K('siyah_',(-.045,-.1046,1.228),(.020,-.1042,1.234),0); [K('plastik',(-.062+i*.034,-.1035,1.165),(-.036+i*.034,-.099,1.185),.002) for i in range(4)]; m.C('led_y',(-.055,-.100,1.140),.004,-.003,'y',n=10); yaz(m,'maviboya',(.01,-.1008,1.140),'INFUZYON',.014); K('siyah',(-.03,-.012,1.15),(.03,.03,1.27),.005)
    m.C('siyah',(0,0,.98),.020,.05,n=18,pah=.004); m.C('siyah',(0,-.018,1.005),.007,-.028,'y',n=12); m.S('siyah',(0,-.046,1.005),.013,n=12); m.C('siyah',(0,0,.095),.026,.05,n=20,pah=.005); m.T('siyah_',[(.03,.03,1.18),(.05,.05,.9),(.03,.03,.5),(.02,.10,.02),(-.10,.2,.008)],.004,5,yay=.08)
def bufe():
    m=kur(k3.bufe,k3,'bufe'); K=m.K; y=-.4; R=[(.45,.22,.06),(.5,.4,.12),(.12,.25,.06),(.42,.09,.04),(.5,.45,.35)]; q=random.Random(5)
    for i in range(5):
        x=-1.2+i*.6; c=q.choice(R); cerceve(m,'krom',0,0,0,0,0,0,0) if 0 else None
        for j in range(26): # yemek parcalari
            a,b=q.uniform(-.21,.21),q.uniform(-.15,.25); r=q.uniform(.022,.042); f=q.uniform(.55,1.25); m.S('boyali',(x+a,b,.906),r,(1,q.uniform(.6,1.1),.55),8,renk=tuple(min(1,v*f) for v in c))
        K('beyaz',(x-.07,-.262,.90),(x+.07,-.256,.945),.001,don=(-14,0,0)); yaz(m,'siyah_',(x,-.2660,.9225),('GUVEC','PILAV','ISPANAK','KOFTE','PURE')[i],.024)
        K('celik',(x-.27,y-.006,.16),(x+.27,y,.70),.004); K('krom',(x-.10,y-.026,.635),(x+.10,y-.016,.648),.004); [K('krom',(x+s*.095-.006,y-.022,.635),(x+s*.095+.006,y-.004,.648),.002) for s in(-1,1)]; [vida(m,x+s*.245,y-.006,z,.006) for s in(-1,1) for z in(.19,.67)]
        m.C('siyah',(x+.12,y,.78),.024,-.020,'y',n=22,pah=.004); K('beyaz',(x+.1188,y-.0212,.782),(x+.1212,y-.0195,.800),0); m.C('led_k' if i%2 else 'led_y',(x+.19,y,.78),.006,-.004,'y',n=10); yaz(m,'siyah_',(x-.06,y-.0006,.78),('65 C','70 C','65 C','72 C','60 C')[i],.030)
    izgara(m,-.24+.6,.24+.6,.22,.44,y-.006); yaz(m,'siyah_',(0,y-.0068,.42),'GUNUN YEMEGI',.040); y=.05; K('siyah',(-.62,y-.006,1.362),(.62,y,1.398),.001); yaz(m,'beyaz',(0,y-.0066,1.380),'TEPSI ALINIZ   -   BIR KISILIK SERVIS',.020)
    [m.L('beyaz',(1.36,.08,.90+k*.010),[(.05,0),(.115,.012),(.118,.016),(.06,.006)],28) for k in range(9)]; [K('plastik',(-1.53,-.10,.902+k*.012),(-1.49 if 0 else -1.505,.25,.910+k*.012),.002) for k in range(0)]
    for x in(-1.5,1.5): K('krom',(x-.012,-.235,1.10),(x+.012,-.170,1.13),.003)
def danisma():
    m=kur(k1.danisma,k1,'danisma'); K=m.K; R=2.4; P=lambda a,r:(r*math.cos(math.radians(a)),r*math.sin(math.radians(a))+1.6)
    def yer(a,r): x,y=P(a,r); return TR(x,y,0)@RZ(a+90) # yerel -y disari bakar
    for i,h in enumerate('RESEPSİYON'):
        a=270+(i-4.5)*3.8
        with don(m,yer(a,R+.0135)): yaz(m,'pirinc',(0,0,.60),h,.19)
        with don(m,yer(a,R+.004)): yaz(m,'siyah_',(.005,0,.595),h,.19)
    for i in range(29):
        a=202+i*(136/28)
        with don(m,yer(a,R)): K('siyah_',(-.0012,-.0012,.17),(.0012,.002,.915),0) if i%2==0 else None; K('celik',(-.145,-.006,.015),(.145,.004,.095),.001) if i%2 else None
    for a in(236,304): # ic taraf: calisma yerleri, tezgah z=.76, tepe 1.12'yi asmaz
        with don(m,yer(a,1.78)@RZ(180)): # yerel -y iceri (gorevliye) bakar
            K('plastik',(-.24,.10,.80),(.24,.13,1.10),.006); m.R('ekran',(0,.0990,.955),.45,.255); y=.0985; yaz(m,'siyah_',(-.20,y,1.050),'ZIYARETCI KAYDI',.026,sol=True); satirlar(m,-.20,1.015,y,.34,7,.022); K('siyah',(-.07,.06,.76),(.07,.18,.768),.003); K('siyah',(-.02,.115,.765),(.02,.135,.83),.003)
            K('plastik',(-.22,-.10,.762),(.20,.03,.778),.004); [K('siyah',(-.205+k*.031,-.088+j*.027,.778),(-.179+k*.031,-.066+j*.027,.784),.001,seg=1) for k in range(13) for j in range(4)]; K('plastik',(.25,-.06,.762),(.30,.03,.784),.008); K('kagit',(-.50,-.12,.7605),(-.29,.16,.7650),0,don=(0,0,8)); K('siyah',(.36,-.08,.76),(.54,.12,.80),.008); K('siyah',(.37,-.07,.80),(.42,.11,.835),.012); [m.C('beyaz',(.455+i*.026,-.03+j*.03,.80),.009,.004,n=10) for i in range(3) for j in range(4)]
    with don(m,yer(270,1.80)@RZ(180)): m.C('krem',(.05,.05,.76),.038,.09,n=22,pah=.003); [m.C(c,(.05+dx,.05+dy,.80),.004,.11,n=8) for c,dx,dy in(('maviboya',.01,.012),('kirmiziboya',-.014,0),('siyah',.004,-.016))]; K('evrak' if 0 else 'kagit',(-.20,-.10,.7605),(.0,.18,.772),.001,don=(0,0,-6)); K('maviboya',(-.202,-.102,.7722),(.002,.182,.7752),.001,don=(0,0,-6))
def bank():
    m=kur(k1.bank,k1,'bank'); K=m.K
    for i in range(3):
        x=-.76+i*.76; [m.T('siyah_',[(x+sx*.352,-.262,z),(x+sx*.352,.255,z)],.0035,6) for sx in(-1,1) for z in(.498,)]; m.T('siyah_',[(x-.335,-.296,.468),(x+.335,-.296,.468)],.0035,6); [K('siyah_',(x+q-.0012,-.27,.4995),(x+q+.0012,.25,.5012),0) for q in(-.118,.118)]
        with don(m,TR(x,.31,.71)@RX(-9 if 0 else 9)@TR(0,0,0)) if 0 else don(m,TR(x,.31,.71)@Matrix.Rotation(math.radians(-9),4,'X')): [K('siyah_',(q-.0012,-.0512,-.185),(q+.0012,-.0490,.185),0) for q in(-.118,.118)]; [m.S('deri',(q,-.051,z),.010,(1,.5,1),10) for q in(-.236,0,.236) for z in(-.09,.07)]; m.T('siyah_',[(-.335,-.047,.196),(.335,-.047,.196)],.0035,6); K('celik',(-.33,.0495,-.19),(.33,.0535,.17),.002)
        K('celik',(x-.30,-.22,.375),(x+.30,.24,.402),.004)
    for x in(-1.105,-.38,.38,1.105): m.T('krom',[(x,-.22,.40),(x,-.22,.64),(x,.24,.64),(x,.27,.55)],.012,8,yay=.05); K('plastik',(x-.024 if x>-1.1 else x-.012,-.20,.645),(x+.024 if x<1.1 else x+.012,.18,.668),.008)
    m.T('krom',[(-1.05,0,.36),(1.05,0,.36)],.020,10); [m.C('plastik',(s,y,0),.026,.014,n=16,pah=.003) for s in(-.75,0,.75) for y in(-.28,.28)]
    K('siyah_',(.62,-.10,.4998),(.74,.02,.5016),0,don=(0,0,24)); K('sunger',(.635,-.085,.5010),(.725,.005,.5030),.001,don=(0,0,24)); K('kagit',(-.16,-.16,.5015),(.12,.06,.5060),.001,don=(0,0,-14)); K('kagit',(-.13,-.13,.5060),(.11,.05,.5085),.001,don=(0,0,-6)); yaz(m,'siyah_',(-.01,.02,.5090),'SABAH POSTASI',.030,yat=True,yon=-6); [K('siyah_',(-.11+j*.075,-.10+i*.013,.5084),(-.05+j*.075,-.0985+i*.013,.5089),0) for i in range(7) for j in range(3)]
def heykel2():
    m=kur(k4.heykel2,k4,'heykel2'); K=m.K
    for i in range(11): # her plakaya kaynak, civata ve pasli bindirme sac
        with don(m,TR(0,0,.30+i*.17)@Euler((0,math.radians(14*math.sin(i)),math.radians(i*19))).to_matrix().to_4x4()):
            w=.32-.012*i; [m.C('krom',(s*w*.72,-.020,z),.014,-.008,'y',n=6) for s in(-1,1) for z in(-.06,.06)]; K('pas',(-w*.95,-.0235,-.030 if i%2 else -.085),(w*(.1 if i%3 else .6),-.0195,.090 if i%2 else .040),.002); K('pas',(-w*(.2 if i%2 else .7),.0195,-.08),(w*.9,.0235,.05),.002); [K('siyah_',(q-.018,-.0215,-.012),(q+.018,.0215,.012),.004) for q in((.12,) if i%3 else ())]
        m.T('pas',[(.036*math.cos(t),.036*math.sin(t),.385+i*.17) for t in[k*2*math.pi/12 for k in range(13)]],.007,5) if i<10 else None
    K('pirinc',(-.17,-.4535,.05),(.17,-.4495,.15),.001); yaz(m,'siyah_',(0,-.4540,.118),'DIKEY SEHIR',.036); yaz(m,'siyah_',(0,-.4540,.076),'CELIK, 1997',.022); [vida(m,s*.158,-.4535,z,.004) for s in(-1,1) for z in(.06,.14)]
def akustik():
    m=kur(k5.akustik,k5,'akustik'); K=m.K
    for x in(-1,-.004,.992): K('siyah_',(x,-.014,0),(x+.008,-.008,2.4),0)
    for z in(0,.796,1.596,2.392): K('siyah_',(-1,-.014,z),(1,-.008,z+.008),0)
    for x0,x1,z0,z1 in((-1,1,0,.022),(-1,1,2.378,2.4),(-1,-.978,0,2.4),(.978,1,0,2.4)): K('celik',(x0,-.030,z0),(x1,.02,z1),.002)
    [vida(m,x,-.030,z,.006) for x in(-.989,.989) for z in(.12,.8,1.6,2.28)]; [vida(m,x,-.030,z,.006) for x in(-.6,0,.6) for z in(.011,2.389)]; K('etiket',(.80,-.0318,.0005),(.96,-.0300,.0215),0); yaz(m,'siyah_',(.88,-.0322,.011),'A-14  30 dB',.014)
def _kiris(ad,f,mal,z0,z1,yz):
    m=kur(f,k4,ad); K=m.K; zm=(z0+z1)/2
    for x in(-1.93,1.93): K(mal,(x-.05,-.016,z0+.03),(x+.05,.016,z1-.03),.002); [m.C('krom',(x+a,s*.016,z),.011,s*.008,'y',n=6) for a in(-.025,.025) for z in(z0+.07,zm,z1-.07) for s in(-1,1)]
    for x in(-1.2,-.4,.4,1.2):
        [m.C('krom',(x+a,s*.062,z),.010,h,'z',n=6) for a in(-.05,.05) for s in(-1,1) for z,h in((z0+.021,.007),(z1-.021,-.007))]
    for s in(-1,1): K(mal,(-1.9,min(s*.008,s*.020),z0+.022),(1.9,max(s*.008,s*.020),z0+.034),.002)
    with don(m,TR(0,0,0)): yaz(m,'beyaz',(-1.35,-.0086,zm),yz,.085); yaz(m,'beyaz',(1.1,-.0086,zm-.02),'KAT 14',.045)
    with don(m,RZ(180)): yaz(m,'beyaz',(-.95,-.0086,zm),yz,.085)
    return m
def kiris():
    m=_kiris('kiris',k4.celikkiris,'pas',-.012,.274,'IPE 270  /  4000'); [m.K('pas',(x-.006,-.085,.012),(x+.006,.085,.25),.001) for x in(-1.5,0,1.5)]
def acikkiris():
    m=_kiris('acikkiris',k4.tavankiris,'siyah',-.30,0,'HEA 300  /  B2'); m.T('krom',[(-2,-.062,-.075),(2,-.062,-.075)],.012,8); m.T('krom',[(-2,-.062,-.110),(2,-.062,-.110)],.009,8); m.T('kirmiziboya',[(-2,.060,-.10),(2,.060,-.10)],.021,12); [m.K('celik',(x-.012,-.080,-.130),(x+.012,-.008,-.055),.002) for x in(-1.4,-.5,.5,1.4)]; [m.C('siyah',(x-.02,.060,-.10),.027,.04,'x',n=16,pah=.004) for x in(-1,1)]; m.K('celik',(.12,-.092,-.145),(.26,-.040,-.045),.004); m.C('krom',(.19,-.092,-.095),.006,-.004,'y',n=6)
def parmaklik():
    m=kur(k1.parmaklik,k1,'parmaklik'); K=m.K
    for z in(.05,1.1,1.28,2.55): [m.C('siyah',(-.94+i*.1253,0,z-.036),.021,.072,n=10,pah=.004) for i in range(16)]
    K('celik',(.30,-.066,1.105),(.62,-.058,1.275),.003); K('siyah_',(.4555,-.0720,1.155),(.4645,-.0655,1.176),0); m.C('krom',(.46,-.066,1.235),.016,-.004,'y',n=20,pah=.001); [vida(m,x,-.066,z,.006) for x in(.315,.605) for z in(1.12,1.26)]; K('krom',(.54,-.0705,1.165),(.585,-.0655,1.215),.002); K('krom',(.62,-.022,1.172),(.70,.022,1.208),.004)
    for s in(-1,1): K('celik',(s*.965-.055,-.05,0),(s*.965+.055 if s<0 else 1.035,.05,.012),.002); [m.C('krom',(s*.945,y,.012),.009,.008,n=6) for y in(-.034,.034)]
    for z in(.42,1.60,2.30): m.C('celik',(-.955,-.048,z),.014,.11,n=16,pah=.003); K('celik',(-.955,-.050,z+.03),(-.80,-.036,z+.08),.002); [m.C('krom',(x,-.050,z+.055),.006,-.004,'y',n=6) for x in(-.90,-.83)]
    K('celik',(-.17,-.0405,2.50),(.17,-.0345,2.60),.002); yaz(m,'siyah_',(0,-.0411,2.55),'HUCRE 07',.056); K('celik',(-.34,-.052,.90),(.0,-.030,.925),.002); K('celik',(-.34,-.040,.70),(.0,-.030,.715),.002); [K('celik',(x-.006,-.042,.70),(x+.006,-.030,.925),.002) for x in(-.334,-.006)]
def _raf(ad,yeni,no,cam=False):
    f=k3.sunucu_ if ad=='sunucudolap' else k10.sunucudolap2; m=kur(f,k3 if ad=='sunucudolap' else k10,ad,yeni=yeni); K=m.K; w=.3 if ad=='sunucudolap' else .4; T=2.12 if ad=='sunucudolap' else 2.1; y=-.5; q=random.Random(no)
    K('celik',(-w+.03,y-.004,T-.036),(w-.03,y+.002,T-.004),.001); yaz(m,'siyah_',(0,y-.0046,T-.020),f'KABIN {no}   -   U42',.021)
    for i in range(3 if w<.35 else 4): z=.36+q.random()*.1+i*.42; K('etiket',(-w+.075,-.4915 if w>.35 else -.4760,z),(-w+.135,-.4885 if w>.35 else -.4738,z+.016),0); yaz(m,'siyah_',(-w+.105,-.4920 if w>.35 else -.4765,z+.008),f'S{no[-1]}{i+1}',.012)
    for s in(-1,1):
        X=w+(.0 if w>.35 else .001); [K('celik',(min(s*X,s*(X+.003)),a,.12),(max(s*X,s*(X+.003)),b,T-.14),.002) for a,b in((-.45,-.01),(.01,.45))]; yan(m,s,X+.003,-.38,-.08,.20,.52); yan(m,s,X+.003,.08,.38,.20,.52); yan(m,s,X+.003,-.38,-.08,1.55,1.87); yan(m,s,X+.003,.08,.38,1.55,1.87); [m.C('krom',(s*(X+.003),yy,z),.007,s*.003,'x',n=8) for yy in(-.43,-.03,.03,.43) for z in(.15,1.0,T-.17)]
    for yy in(-.22,.22): m.C('siyah_',(0,yy,T-.0005),.105,.002,n=28); [m.T('krom',[(r*math.cos(t),yy+r*math.sin(t),T+.003) for t in[k*2*math.pi/20 for k in range(21)]],.0025,4) for r in(.04,.07,.10)]
    if cam: # delikli kapak yerine buzlu cam kapi, yari acik degil: dolabin ondeki yuzu
        c=y-.012; [K('siyah',a,b,.002) for a,b in(((-w,c-.008,.06),(-w+.03,c+.004,T-.05)),((w-.03,c-.008,.06),(w,c+.004,T-.05)),((-w,c-.008,.06),(w,c+.004,.09)),((-w,c-.008,T-.08),(w,c+.004,T-.05)))]; K('kalkancam',(-w+.03,c-.003,.09),(w-.03,c,T-.08),0); K('krom',(w-.022,c-.022,1.0),(w-.010,c-.010,1.18),.003); K('sari',(-w+.05,c-.0036,1.55),(-w+.17,c-.0028,1.65),0); yaz(m,'siyah_',(-w+.11,c-.0040,1.60),'ARIZALI',.022)
def sunucudolap(): _raf('sunucudolap',None,'11')
def sunucudolap_b(): _raf('sunucudolap','sunucudolap_b','12',True)
def sunucudolap2(): _raf('sunucudolap2',None,'21')
def sunucudolap2_b(): _raf('sunucudolap2','sunucudolap2_b','24')
def kutuyigini_b(): kur(k10.kutuyigini,k10,'kutuyigini',yeni='kutuyigini_b')
# ---- agir asker zirhi: dinlenme durusu uzerinde, eski kabuklar daha yumusak + kayis, percin, kenar
def zkur(f,ad):
    e=k6.kabuk; k6.kabuk=lambda m,mal,sec,sis,pah=.008,aci=16,kes=None:e(m,mal,sec,sis,pah,min(aci,7),kes); m=kur(f,k6,ad,ince=22); k6.kabuk=e; return m
def zirh_gogus():
    m=zkur(k6.gogus,'zirh_gogus'); K=m.K
    for i in range(3):
        z=1.20+i*.075; [K('siyah',(x-.0015,-.2632,z+.004),(x+.0015,-.2605,z+.051),0) for x in(-.075,0,.075)]; K('siyah',(-.146,-.2650,z+.036),(.146,-.2612,z+.048),.001); [m.C('krom',(x,-.2645,z+.024),.0045,-.0025,'y',n=10) for x in(-.112,-.037,.037,.112)]
    for s in(-1,1):
        K('krom',(s*.13-.026,-.2560,1.405),(s*.13+.026,-.2480,1.430),.002); K('siyah_',(s*.13-.016,-.2570,1.411),(s*.13+.016,-.2550,1.424),0); [K('zirh2',(s*.13-.024,-.2545,z),(s*.13+.024,-.2480,z+.012),.002) for z in(1.450,1.480,1.510)]
    K('siyah',(-.115,.262,1.215),(.115,.318,1.425),.010); [K('siyah_',(-.090,.3165,1.24+i*.018),(.090,.3190,1.248+i*.018),0) for i in range(5)]; [m.C('krom',(x,.317,z),.006,.004,'y',n=6) for x in(-.100,.100) for z in(1.23,1.41)]; K('zirh',(-.075,.316,1.345),(.075,.322,1.405),.003)
    with don(m,RZ(180)): yaz(m,'beyaz',(0,-.3226,1.375),'AGIR 14',.030)
def zirh_bel():
    m=zkur(k6.bel,'zirh_bel'); K=m.K; k6.kabuk(m,'siyah',lambda b,t,x,y,z:1.00<z<1.05 and b in('Spine','Pelvis'),.028,.003)
    K('krom',(-.036,-.300,1.000),(.036,-.262,1.052),.004); K('siyah_',(-.024,-.3015,1.010),(.024,-.299,1.042),.001); K('krom',(-.004,-.3035,1.006),(.004,-.3000,1.046),.001)
    with don(m,TR(0,-.25,.86)@RX(-7)): cerceve(m,'siyah',-.128,.128,-.118,.118,-.015,.012,.003); [vida(m,s*.108,-.015,z,.007) for s in(-1,1) for z in(-.095,.095)]; K('zirh',(-.085,-.021,-.070),(.085,-.014,.070),.004); [K('siyah_',(-.070,-.0216,z),(.070,-.0205,z+.004),0) for z in(-.040,-.010,.020)]
    for s in(-1,1):
        with don(m,TR(s*.265,.01,.88)@Matrix.Rotation(math.radians(s*-6),4,'Y')): [K('siyah',(min(s*.017,s*.0205),-.105,z),(max(s*.017,s*.0205),.105,z+.012),.001) for z in(-.110,.098)]; [m.C('krom',(s*.018,y,z),.006,s*.004,'x',n=6) for y in(-.090,.090) for z in(-.08,.08)]
        K('siyah',(s*.265-.012,-.03,.985),(s*.265+.012,.03,1.055),.004)
def _but(y):
    s=1 if y>0 else -1; ad='zirh_but'+('L' if y>0 else 'R')
    def f():
        m=zkur(next(q for q in k6.L if q.__name__==ad[5:]),ad); K=m.K; c=(s*.105,-.01)
        for z in(.625,.755): r=.1195 if z<.7 else .1245; m.L('siyah',(c[0],c[1],z),[(r-.004,0),(r+.0015,.002),(r+.0015,.024),(r-.004,.026)],28); K('krom',(c[0]+s*(r-.004)-.006,-.026,z-.003),(c[0]+s*(r-.004)+.006,.006,z+.029),.002)
        K('zirh2',(c[0]-.058,-.163,.725),(c[0]+.058,-.115,.784),.006); m.C('krom',(c[0],-.163,.738),.006,-.003,'y',n=12); [K('siyah',(c[0]+a-.0015,-.1592,.606),(c[0]+a+.0015,-.1570,.724),0) for a in(-.030,.030)]; [K('zirh',(c[0]+s*.060-.0 if 0 else c[0]+a-.012,.098,.60),(c[0]+a+.012,.1125,.79),.005) for a in(-.040,0,.040)]
        yaz(m,'beyaz',(c[0],-.1596,.655),'14',.040)
    f.__name__=ad; return f
def _kaval(y):
    s=1 if y>0 else -1; ad='zirh_kaval'+('L' if y>0 else 'R')
    def f():
        m=zkur(next(q for q in k6.L if q.__name__==ad[5:]),ad); K=m.K; c=(s*.113,.004); x=s*.109
        for z,r in((.205,.0875),(.345,.0955)): m.L('siyah',(c[0],c[1],z),[(r-.003,0),(r+.002,.002),(r+.002,.020),(r-.003,.022)],26); K('krom',(c[0]+s*(r-.004)-.005,-.012,z-.003),(c[0]+s*(r-.004)+.005,.018,z+.025),.002)
        m.S('zirh',(x,-.082,.478),.058,(.98,.68,1.05),22); [K('zirh2',(x-.036,-.1235,z),(x+.036,-.100,z+.007),.002) for z in(.455,.478,.501)]; [m.C('krom',(x+a,-.103,.478),.0055,-.004,'y',n=8) for a in(-.030,.030)]; K('zirh',(c[0]-.030,-.1165,.20),(c[0]+.030,-.108,.36),.004); [K('siyah',(c[0]-.024,-.1175,z),(c[0]+.024,-.1160,z+.004),0) for z in(.235,.28,.325)]; [vida(m,c[0]+a,-.1165,z,.0045) for a in(-.022,.022) for z in(.212,.348)]
        [m.T('siyah',[(x+a,-.06,.475),(x+a*1.08,0,.468),(x+a*.9,.055,.462)],.008,6) for a in(-.055,.055)]
    f.__name__=ad; return f
def _omuz(y):
    s=1 if y>0 else -1; ad='zirh_omuz'+('L' if y>0 else 'R')
    def f():
        m=Mob(ad); M=TR(s*.255,.022,1.405)@Matrix.Rotation(s*math.radians(38),4,'Y')
        for i,(r,z) in enumerate(((.112,.045),(.102,-.035),(.092,-.105))):
            X=M@TR(s*.012,0,z)@Matrix.Diagonal((.95,1.06,.72,1)); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=26,v_segments=14,radius=r*.985); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-r*.42],context='VERTS'); bm.transform(X); m.ekle('zirh' if i%2==0 else 'zirh2',bm,0,yumusak=True)
            rr=r*.985*math.cos(math.asin(.40)); bm=bmesh.new(); pts=[]
            with don(m,X): m.T('siyah',[(rr*math.cos(t),rr*math.sin(t),-r*.40) for t in[k*2*math.pi/28 for k in range(29)]],.0055,6); [m.C('krom',(rr*1.02*math.cos(t),rr*1.02*math.sin(t),-r*.27),.0055,.004,'z',n=6) for t in[k*math.pi/4+.2 for k in range(8)]] if i!=1 else None
        with don(m,M@TR(s*.012,0,.045)): K=m.K; K('siyah',(-.018,-.112,-.012),(.018,-.100,.030),.003); yaz(m,'beyaz',(0,-.1126,.010),'14',.026)
    f.__name__=ad; return f
def zirh_kask():
    m=zkur(k6.kask,'zirh_kask'); K=m.K; k6.kabuk(m,'siyah',lambda b,t,x,y,z:b=='Head' and t in('helmet',) and 1.735<z<1.760,.0235,.002)
    cerceve(m,'siyah',-.082,.082,1.668,1.726,-.193,.007,.005); K('siyah',(-.006,-.1995,1.672),(.006,-.190,1.722),.001); [vida(m,s*.071,-.196,1.697,.0045) for s in(-1,1)]
    for s in(-1,1):
        [m.T('krom',[(s*.05+.0225*math.cos(t),y,1.60+.0225*math.sin(t)) for t in[k*2*math.pi/16 for k in range(17)]],.0016,4) for y in(-.172,-.180,-.188)]; [K('siyah_',(s*.05-.014,-.1962,1.600+a),(s*.05+.014,-.1948,1.6025+a),0) for a in(-.010,-.001,.008)]
        m.T('siyah',[(s*.055,-.150,1.605),(s*.095,-.10,1.600),(s*.112,-.02,1.615),(s*.100,.05,1.64)],.009,8,yay=.03)
    K('siyah',(-.030,-.182,1.775),(.030,-.120,1.812),.004); K('krom',(-.012,-.1845,1.784),(.012,-.1800,1.803),.001); K('siyah',(.108,.005,1.685),(.148 if 0 else .143,.055,1.745),.008)
L=[turnike,davlumbaz,klozet,ameliyatlamba,cekerocak,hastayatak,ceset,serum,bufe,danisma,bank,heykel2,akustik,acikkiris,kiris,parmaklik,sunucudolap,sunucudolap_b,sunucudolap2,sunucudolap2_b,kutuyigini_b,zirh_gogus,zirh_bel,_omuz(1),_omuz(-1),_but(1),_but(-1),_kaval(1),_kaval(-1),zirh_kask]
