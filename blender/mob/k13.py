# Yakindan gorulen makinelerin ayrintili halleri: eski kurgu (k1..k6) + panel, vida, izgara, yazi, ekran icerigi. Malzeme eslemesi REN ile degisir.
from arac import *
import arac,k1,k2,k3,k5,k6
def eski(f,mod,ad,ren={}): # eski fonksiyonu malzeme eslemesiyle kur, modeli geri ver
    asil=mod.Mob
    class M2(Mob):
        def ekle(s,m,bm,*a,**k): return Mob.ekle(s,ren.get(m,m),bm,*a,**k)
    mod.Mob=M2; f(); mod.Mob=asil; m=arac.MODEL[ad]; m.__class__=Mob; return m
def bul(mod,ad): import inspect; return next(f for f in mod.L if f"Mob('{ad}')" in inspect.getsource(f))
def yaz(m,mm,p,t,b,sol=False,yon=0,yat=False): # kalinliksiz duz yazi; yon = z donusu (0: -y yuzu, 90: +x yuzu)
    c=bpy.data.curves.new('y','FONT'); c.body=t; c.size=b; c.align_x='LEFT' if sol else 'CENTER'; c.align_y='CENTER'; c.resolution_u=1; c.font=bpy.data.fonts.load([os.path.join(KOK,'oyun/yazi',f) for f in sorted(os.listdir(KOK+'/oyun/yazi')) if f.lower().endswith(('.ttf','.otf'))][-1],check_existing=True); o=bpy.data.objects.new('y',c); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); bm=bmesh.new(); bm.from_mesh(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()); bpy.data.objects.remove(o); bmesh.ops.dissolve_limit(bm,angle_limit=.12,verts=bm.verts,edges=bm.edges); bmesh.ops.triangulate(bm,faces=bm.faces)
    m.ekle(mm,bm,yumusak=False,M=Matrix.Translation(Vector(p))@Matrix.Rotation(math.radians(yon),4,'Z')@(Matrix.Identity(4) if yat else Matrix.Rotation(math.pi/2,4,'X')))
def vida(m,x,y,z,r=.007): m.C('krom',(x,y,z),r,-.0035,'y',n=8,pah=.0008); m.K('siyah_',(x-r*.75,y-.0040,z-.0008),(x+r*.75,y-.0034,z+.0008),0,don=(0,(x*911+z*577)%90,0))
def izgara(m,x0,x1,z0,z1,y,g='krem',ad=.026): # dibi koyu, egik kanatli havalandirma
    m.K('siyah_',(x0,y-.0012,z0),(x1,y+.001,z1),0); n=int((z1-z0)/ad)
    for i in range(n): z=z0+(i+.5)*(z1-z0)/n; m.K(g,(x0,y-.010,z-.0085),(x1,y-.0045,z+.0085),.001,don=(-34,0,0),seg=1)
    for a,b in(((x0-.012,z0-.012),(x1+.012,z0)),((x0-.012,z1),(x1+.012,z1+.012)),((x0-.012,z0),(x0,z1)),((x1,z0),(x1+.012,z1))): m.K(g,(a[0],y-.011,a[1]),(b[0],y,b[1]),.002,seg=1)
def yan(m,s,X,y0,y1,z0,z1,ad=.034,g='siyah_'): # yan yuzde damgali yarik (s=+-1, X=yuz)
    for i in range(int((z1-z0)/ad)): z=z0+i*ad; m.K(g,(min(s*X,s*(X+.0015)),y0,z),(max(s*X,s*(X+.0015)),y1,z+.011),0)
def tehlike(m,x,y,z,b=.12): # ucgen gerilim levhasi
    m.K('sari',(x-b*.62,y-.002,z-b*.5),(x+b*.62,y,z+b*.72),.0006,seg=1); bm=bmesh.new(); f=[bm.verts.new((x+a*b,y-.0026,z+c*b)) for a,c in((-.46,-.18),(.46,-.18),(0,.60))]; bm.faces.new(f); m.ekle('siyah_',bm,yumusak=False); bm=bmesh.new(); f=[bm.verts.new((x+a*b,y-.0030,z+c*b)) for a,c in((-.36,-.125),(.36,-.125),(0,.50))]; bm.faces.new(f); m.ekle('sari',bm,yumusak=False); yaz(m,'siyah_',(x,y-.0034,z+b*.055),'!',b*.52); yaz(m,'siyah_',(x,y-.0030,z-b*.33),'400 V',b*.24)
def elektrikpano():
    m=eski(k3.pano_,k3,'elektrikpano'); K=m.K
    for i in range(3):
        x=-.6+i*.6; tehlike(m,x,-.2685,.94,.15); izgara(m,x-.19,x+.19,.22,.44,-.265); izgara(m,x-.19,x+.19,1.955+.012,2.03,-.265)
        for k in range(4): m.C('krom',(x-.18+k*.12,-.2655,1.9),.024,-.005,'y',n=18,pah=.001)
        [yaz(m,'siyah_',(x-.18+k*.12,-.2658,1.862),t,.013) for k,t in enumerate(('L1','L2','L3','HAZIR'))]
        for j,t in enumerate((('398 V','62 A','50.0 Hz'),('401 V','38 A','50.0 Hz'),('396 V','71 A','49.9 Hz'))[i]): yaz(m,'siyah_',(x-.138,-.2696,1.715-j*.042),t,.030,sol=True)
        for j in range(4): m.C('plastik',(x+.075+.055*(j%2),-.267,1.715-.055*(j//2)),.014,-.006,'y',n=14,pah=.0015)
        K('celik',(x-.09,-.2675,1.44),(x+.09,-.265,1.50),.0006,seg=1); yaz(m,'siyah_',(x,-.2680,1.470),('PANO 1 / ANA','PANO 2 / KAT','PANO 3 / ACIL')[i],.021); [vida(m,x+s*.082,-.2675,1.47,.003) for s in(-1,1)]
        K('krom',(x+.150,-.272,.93),(x+.210,-.265,1.07),.004); K('siyah',(x+.168,-.300,.90),(x+.192,-.287,1.045),.005); m.C('krom',(x+.18,-.272,1.10),.010,-.005,'y',n=16,pah=.001); K('siyah_',(x+.1785,-.2778,1.094),(x+.1815,-.2765,1.106),0)
        for z in(.30,.75,1.20,1.55,1.92): m.C('celik',(x-.283,-.262,z-.035),.008,.07,'z',n=12,pah=.001)
        for sx in(-1,1): [vida(m,x+sx*.245,-.265,z) for z in(.165,1.325,1.425,2.025)]
        K('etiket',(x-.235,-.2665,1.12),(x-.105,-.265,1.30),0); yaz(m,'siyah_',(x-.17,-.2668,1.283),'DEVRE LISTESI',.012); [K('siyah_',(x-.225,-.2669,1.262-q*.014),(x-.225+(.10,.075,.11,.06,.095,.08,.105,.05,.09)[q],-.2664,1.2632-q*.014),0) for q in range(9)]
        m.C('siyah',(x-.12,.0,2.1),.055,.03,n=20,pah=.004); m.C('siyah',(x+.12,.0,2.1),.055,.03,n=20,pah=.004)
def sanayidolap():
    m=eski(k3.buzdolabi,k3,'sanayidolap'); K=m.K
    K('siyah_',(-.012,-.417,.17),(.012,-.40,1.74),0)
    for s in(-1,1):
        x=s*.35
        for a,b in(((-.30,.22),(.30,.226)),((-.30,1.684),(.30,1.690)),((-.30,.22),(-.294,1.69)),((.294,.22),(.30,1.69))): K('krom',(x+a[0],-.4225,a[1]),(x+b[0],-.4195,b[1]),.001,seg=1)
        K('krom',(x-.325,-.4235,.165),(x+.325,-.4195,.36),.002,seg=1); [vida(m,x+a,-.4235,z,.006) for a in(-.31,.31) for z in(.18,.345)]
        for z in(.80,1.25): m.C('krom',(s*.06,-.420,z),.024,-.006,'y',n=20,pah=.002)
        for z in(.22,1.69): K('siyah',(s*.665-.028,-.432,z-.045),(s*.665+.028,-.405,z+.045),.005)
    izgara(m,-.63,-.05,1.835,1.965,-.4,'siyah',.022); K('siyah_',(.385,-.4035,1.855),(.565,-.4005,1.945),.002); yaz(m,'siyah_',(.475,-.4036,1.90),'-18.4 C',.036); [m.C('krom',(.10+i*.065,-.4,1.90),.015,-.007,'y',n=16,pah=.002) for i in range(4)]; [yaz(m,'beyaz',(.10+i*.065,-.4006,1.866),t,.011) for i,t in enumerate(('AC','AYAR','+','-'))]
    for q in(('led_y',.335,1.92),('led_k',.335,1.88)): m.S(q[0],(q[1],-.4025,q[2]),.006,n=10)
    K('etiket',(.42,-.4215,1.30),(.60,-.4200,1.54),0,don=(0,2,0)); yaz(m,'siyah_',(.51,-.4222,1.505),'SICAKLIK KAYDI',.017); [K('siyah_',(.437,-.4222,1.470-i*.022),(.437+w,-.4214,1.4712-i*.022),0) for i,w in enumerate((.14,.14,.10,.14,.12,.14,.07))]
    K('sari',(-.60,-.4215,1.42),(-.44,-.4200,1.54),0); yaz(m,'siyah_',(-.52,-.4222,1.50),'KAPIYI KAPALI',.018); yaz(m,'siyah_',(-.52,-.4222,1.465),'TUTUN',.026); K('celik',(-.10,-.4030,2.012),(.10,-.3800,2.040),.001); yaz(m,'siyah_',(0,-.4034,2.026),'DONDURUCU 2',.017)
    for s in(-1,1): yan(m,s,.70,-.25,.25,.20,.50); [m.C('krom',(s*.70,y,z),.007,s*.004,'x',n=8) for y in(-.34,.36) for z in(.16,1.0,1.98)]
def makarabant():
    m=eski(bul(k5,'makarabant'),k5,'makarabant',{'siyah':'krem'}); K=m.K
    for x in(-.18,.18):
        for a in range(3): t=a*2*math.pi/3+x*3; m.C('siyah_',(x+.082*math.cos(t),-.3465,1.55+.082*math.sin(t)),.030,-.0012,'y',n=20); 
        m.C('krom',(x,-.345,1.55),.045,-.006,'y',n=24,pah=.002); m.C('siyah',(x,-.350,1.55),.016,-.022,'y',n=18,pah=.003); [K('siyah_',(x-.003,-.3525,1.55+.022),(x+.003,-.3508,1.55+.040),0) for _ in(0,)]
    m.T('plastik',[(-.295,-.338,1.55),(-.24,-.338,1.36),(-.10,-.338,1.325),(.10,-.338,1.325),(.24,-.338,1.36),(.255,-.338,1.55)],.0035,6); K('siyah',(-.075,-.372,1.300),(.075,-.320,1.362),.006); [K('krom',(-.055+i*.040,-.375,1.312),(-.030+i*.040,-.371,1.350),.002) for i in range(3)]; [m.C('krom',(x,-.32,z),.013,-.030,'y',n=16,pah=.002) for x,z in((-.24,1.36),(.24,1.36))]
    for x,t in((-.2,'SOL'),(.2,'SAG')):
        K('siyah',(x-.082,-.329,1.04),(x+.082,-.3195,1.05),.001); K('siyah',(x-.082,-.329,1.15),(x+.082,-.3195,1.16),.001); K('siyah',(x-.082,-.329,1.04),(x-.070,-.3195,1.16),.001); K('siyah',(x+.070,-.329,1.04),(x+.082,-.3195,1.16),.001)
        for i in range(9): a=math.radians(140-i*12.5); r0,r1=.062,.072+.004*(i%4==0); K('siyah_',(x+.066*math.cos(a)-.0008,-.3238,1.062+.066*math.sin(a)-.005),(x+.066*math.cos(a)+.0008,-.3230,1.062+.066*math.sin(a)+.005),0,don=(0,90-math.degrees(a),0))
        K('kirmiziboya',(x-.012,-.3245,1.056),(x-.0105,-.3240,1.122),0,don=(0,-22,0)); yaz(m,'siyah_',(x,-.3240,1.076),'VU',.016); yaz(m,'siyah_',(x,-.3206,1.026),t,.015)
    for i,t in enumerate(('GIRIS','CIKIS','BAS','TIZ')): x=(-.12,-.04,.04,.12)[i]; yaz(m,'siyah_',(x,-.3206,1.218),t,.012); K('siyah_',(x-.0012,-.3612,1.250),(x+.0012,-.3598,1.268),0)
    for i,t in enumerate(('<<','OYNAT','DUR','>>','KAYIT','DUR.','HIZ','GUC')): yaz(m,'siyah_',(-.28+i*.08,-.3206,.940),t,.011)
    [vida(m,sx*.352,-.32,z) for sx in(-1,1) for z in(.92,1.22,1.52,1.83)]; K('celik',(-.10,-.3215,1.795),(.10,-.3198,1.835),.0005); yaz(m,'siyah_',(0,-.3219,1.815),'KAYIT ODASI  14',.020)
    izgara(m,-.32,.32,.24,.62,-.33); K('krem',(-.33,-.336,.66),(.33,-.329,.83),.003); K('siyah',(-.08,-.352,.735),(.08,-.340,.760),.004); [K('siyah',(s*.075-.006,-.350,.735),(s*.075+.006,-.334,.760),.002) for s in(-1,1)]; K('etiket',(-.30,-.3372,.71),(-.14,-.3358,.79),0); yaz(m,'siyah_',(-.22,-.3376,.765),'BANT 14/03',.020); yaz(m,'siyah_',(-.22,-.3376,.735),'DENEK SES KAYDI',.012)
    for s in(-1,1): yan(m,s,.40,-.20,.20,1.35,1.75); K('siyah',(min(s*.40,s*.425),-.06,1.02),(max(s*.40,s*.425),.06,1.06),.006)
def otomat_(ad,icecek):
    m=eski(lambda:k3.otomat(ad,icecek),k3,ad,{} if icecek else {'siyah':'krem'}); K=m.K; g='kirmiziboya' if icecek else 'krem'; yz='beyaz' if icecek else 'siyah_'
    yaz(m,yz,(-.13,-.3904,1.905),'SOGUK ICECEK' if icecek else 'ATISTIRMALIK',.058); K(yz,(-.44,-.3904,1.868),(.18,-.3896,1.873),0)
    n=6 if icecek else 5; d=.1 if icecek else .125
    for j in range(5):
        z=.56+j*.255; K('siyah',(-.425,-.362,z-.030),(.195,-.352,z+.004),.002)
        for i in range(n): x=-.37+i*d; K('etiket',(x-.026,-.3632,z-.025),(x+.026,-.3618,z-.002),0); yaz(m,'siyah_',(x,-.3636,z-.0135),f'{"ABCDE"[4-j]}{i+1}  {(4,5,6,5,8,7)[(i+j)%6]} TL',.0125)
        for i in range(n):
            x=-.37+i*d
            if icecek: m.C('krom',(x,-.335,z+.128),.026,.006,n=14,pah=.002); m.C('beyaz',(x,-.335,z+.045),.0326,.012,n=14)
            else: K('beyaz',(x-.040,-.3535,z+.085),(x+.040,-.3495,z+.128),.002,seg=1); m.T('krom',[(x+.047*math.cos(t*.9),-.362+.0009*t,z+.055+.047*math.sin(t*.9)) for t in range(8)],.0022,5)
    K('siyah',(.245,-.3965,1.385),(.435,-.390,1.515),.003); K('ekran2',(.26,-.3985,1.4),(.42,-.3960,1.5),0); yaz(m,'siyah_',(.34,-.3989,1.470),'KREDI',.022); yaz(m,'siyah_',(.34,-.3989,1.430),'0.00 TL',.030)
    [yaz(m,'siyah_',(.29+i*.05,-.3974,1.17+j*.05),('*','0','#','7','8','9','4','5','6','1','2','3')[j*3+i],.024) for i in range(3) for j in range(4)]
    K('krom',(.27,-.396,1.045),(.41,-.390,1.105),.003); K('siyah_',(.285,-.3968,1.068),(.395,-.3955,1.082),0); yaz(m,yz,(.34,-.3904,1.120),'KAGIT PARA',.013); K('krom',(.36,-.396,.975),(.42,-.390,1.03),.003); K('siyah_',(.388,-.3968,.985),(.392,-.3955,1.02),0); yaz(m,yz,(.315,-.3904,1.002),'BOZUK',.013); m.C('krom',(.34,-.390,.775),.018,-.006,'y',n=20,pah=.002); K('siyah_',(.338,-.3968,.765),(.342,-.3958,.785),0)
    K('siyah',(-.355,-.402,.385),(.105,-.390,.405),.003); K('plastik',(-.345,-.3985,.19),(.095,-.3945,.385),.002,don=(3,0,0)); yaz(m,'beyaz',(-.125,-.4055,.29),'ITIN',.045); yaz(m,yz,(-.125,-.3904,.440),'URUNU BURADAN ALIN',.024)
    izgara(m,.235,.445,.16,.42,-.39,g,.024); K('etiket',(.27,-.3915,.52),(.41,-.390,.66),0); yaz(m,'siyah_',(.34,-.3919,.63),'ARIZA HATTI',.017); yaz(m,'siyah_',(.34,-.3919,.595),'DAHILI 114',.021); [K('siyah_',(.285,-.3919,.565-i*.013),(.285+w,-.3913,.5662-i*.013),0) for i,w in enumerate((.11,.09,.10))]
    for s in(-1,1): yan(m,s,.48,-.12,.28,.25,.65); [m.C('krom',(s*.48,y,z),.007,s*.004,'x',n=8) for y in(-.25,.38) for z in(.14,1.0,1.88)]
def otomat(): otomat_('otomat',False)
def otomat2(): otomat_('otomat2',True)
def fotokopi():
    m=eski(k2.fotokopi,k2,'fotokopi'); K=m.K
    for z,t in((.12,'3  A3'),(.3,'2  A4'),(.48,'1  A4')): yaz(m,'siyah_',(.24,-.3525,z+.112),t,.022); K('siyah_',(-.302,-.3405,z-.012),(.302,-.3390,z-.004),0); K('led_y',(-.265,-.3530,z+.108),(-.245,-.3515,z+.116),0); K('siyah',(-.20,-.3526,z+.018),(.20,-.3515,z+.024),0)
    K('siyah_',(-.322,-.20,.655),(-.3195,.20,.86),0); K('karodolap',(-.30,-.3435,.665),(.30,-.339,.90),.004); K('siyah',(-.05,-.350,.68),(.05,-.342,.70),.003); yaz(m,'siyah_',(-.20,-.3440,.865),'KAT 9 / OFIS',.020)
    K('siyah',(-.29,-.3445,.70),(-.18,-.3425,.82),0); [vida(m,sx*.285,-.3435,.885,.005) for sx in(-1,1)]
    X=Matrix.Translation((.225,-.40,.96))@Matrix.Rotation(math.radians(25),4,'X')@Matrix.Translation((-.225,.40,-.96)); e=m.M; m.M=X
    yaz(m,'siyah_',(.215,-.392,.9905),'HAZIR',.026,yat=True); yaz(m,'siyah_',(.215,-.418,.9905),'A4  %100  x1',.014,yat=True); yaz(m,'siyah_',(.215,-.437,.9905),'KAGIT SIKISTI: 2',.011,yat=True); [m.C('zirh',(.140,-.445+i*.022,.989),.0065,.004,n=12) for i in range(4)]; [m.C(c,(.305,-.440+i*.032,.989),.011,.004,n=16) for i,c in enumerate(('yesilboya','kirmiziboya','zirh'))]; m.M=e
    K('beyaz',(-.31,-.32,1.0985),(.31,.05,1.104),.002); K('siyah',(-.10,-.318,1.045),(.10,-.300,1.060),.004); K('siyah_',(-.332,-.302,1.004),(.332,-.299,1.012),0); [m.C('siyah',(x,.352,1.02),.022,.02,'y',n=16) for x in(-.24,.24)]
    for s in(-1,1): yan(m,s,.32,-.05,.22,.16,.42,.028); K('siyah',(min(s*.32,s*.3225),-.18,.50),(max(s*.32,s*.3225),-.06,.53),0)
    for x in(-.26,.26): [m.C('plastik',(x-.012,y,.027),.027,.024,'x',n=18,pah=.003) for y in(-.27,.27)]
    K('sari',(.10,-.3440,.78),(.20,-.3432,.83),0); yaz(m,'siyah_',(.15,-.3445,.805),'SICAK YUZEY',.012)
def terminal():
    m=eski(k6.terminal,k6,'terminal',{'led_y':'siyah_'}); K=m.K; y=.0932
    for a,b in(((-.42,1.0),(.42,1.036)),((-.42,1.464),(.42,1.50)),((-.42,1.0),(-.389,1.50)),((.389,1.0),(.42,1.50))): K('zirh',(a[0],.078,a[1]),(b[0],.102,b[1]),.004)
    for i,t in enumerate(('GOLGE PROTOKOLU  -  UZAK ERISIM','> OTURUM ACIK   KAT 11 / DENETIM','> DOSYA 14/A ............. BULUNDU','> AKTARIM ................ BEKLIYOR','> YETKI: SEVIYE 4 GEREKLI','')): yaz(m,'led_y',(-.365,y,1.425-i*.048),t,.030 if i else .034,sol=True)
    K('led_y',(-.365,y-.0004,1.401),(.365,y,1.4035),0); K('led_y',(-.365,y-.0004,1.085),(.365,y,1.0875),0); K('led_y',(-.365,y-.0004,1.125),(.365,y,1.1275),0); K('led_y',(-.365,y-.0004,1.085),(-.3625,y,1.1275),0); K('led_y',(.3625,y-.0004,1.085),(.365,y,1.1275),0); [K('led_y',(-.355+i*.030,y-.0004,1.094),(-.333+i*.030,y,1.1185),0) for i in range(11)]; yaz(m,'led_y',(-.365,y,1.060),'%46   F ILE DEVAM',.024,sol=True); K('led_y',(-.365,y-.0004,1.172),(-.350,y,1.196),0)
    m.C('led_y',(.36,.0785,1.018),.004,-.002,'y',n=10); [m.C('siyah',(.24+i*.03,.0785,1.018),.006,-.003,'y',n=10) for i in range(3)]; yaz(m,'beyaz',(-.34,.0776,1.018),'TERMINAL 11',.014)
    K('siyah',(-.12,.04,.91),(.12,.26,.922),.004); K('zirh',(.445,-.206,.915),(.555,-.199,1.245),.003); izgara(m,.460,.540,.945,1.05,-.206,'zirh',.018); K('siyah_',(.455,-.2068,1.17),(.545,-.2055,1.20),0); K('krom',(.455,-.2085,1.182),(.545,-.2065,1.187),0); m.C('krom',(.50,-.206,1.125),.010,-.004,'y',n=16,pah=.001); m.S('led_m',(.525,-.207,1.125),.004,n=8); [K('siyah_',(.465+i*.022,-.2068,1.078),(.478+i*.022,-.2055,1.084),0) for i in range(3)]
    K('zirh',(.375,-.23,.91),(.43,-.14,.933),.010); m.T('siyah_',[(.40,-.14,.92),(.41,-.02,.914),(.36,.10,.914),(.10,.18,.914)],.0035,6); m.L('krem',(-.48,-.10,.91),[(.036,0),(.038,.004),(.038,.092),(.034,.092),(.033,.012)],24); m.T('krem',[(-.517,-.10,.985),(-.545,-.10,.975),(-.545,-.10,.940),(-.517,-.10,.928)],.006,8,yay=.012)
    K('kagit',(-.56,-.32,.9102),(-.40,-.18,.9112),0,don=(0,0,9)); yaz(m,'siyah_',(-.48,-.225,.9122),'VARDIYA 03:14',.014,yat=True); [K('siyah_',(-.54,-.245-i*.013,.9115),(-.54+w,-.2438-i*.013,.9119),0) for i,w in enumerate((.11,.09,.12,.07))]
    K('celik',(-.46,.24,.30),(.46,.255,.80),.004); K('celik',(-.46,-.27,.74),(.0,-.24,.855),.004); K('siyah',(-.29,-.285,.79),(-.17,-.270,.805),.003); [vida(m,s*.5,-.26,z) for s in(-1,1) for z in(.14,.80)]
def rontgen():
    m=eski(bul(k1,'rontgen'),k1,'rontgen'); K=m.K
    # on yuz +x tarafinda: sokulebilir panel, dugmeler, uyari
    m2=m.M; m.M=Matrix.Rotation(math.radians(90),4,'Z') # yerel -y -> +x
    y=-.5; 
    for a,b in(((-.52,.18),(-.02,.62)),((.02,.18),(.52,.62))): K('karodolap',(a[0],y-.007,a[1]),(b[0],y+.002,b[1]),.004); [vida(m,x,y-.007,z) for x in(a[0]+.03,b[0]-.03) for z in(a[1]+.03,b[1]-.03)]
    izgara(m,-.44,-.10,.26,.52,y-.007,'karodolap'); K('siyah',(.24,y-.013,.40),(.32,y-.006,.43),.003); tehlike(m,.27,y-.007,.52,.09)
    K('celik',(-.52,y-.004,.76),(.52,y+.002,1.18),.003); yaz(m,'siyah_',(0,y-.0045,1.13),'ELINIZI TUNELE SOKMAYIN',.036); yaz(m,'siyah_',(0,y-.0045,1.085),'BAGAJ TARAMA  /  GIRIS 1',.026)
    m.C('sari',(-.36,y-.004,.92),.055,-.008,'y',n=28,pah=.002); m.C('kirmiziboya',(-.36,y-.012,.92),.036,-.024,'y',n=28,pah=.005); yaz(m,'siyah_',(-.36,y-.0045,.845),'ACIL DURDUR',.018); [m.C(c,(-.16+i*.10,y-.004,.92),.021,-.010,'y',n=20,pah=.002) for i,c in enumerate(('led_y','siyah','siyah','kirmiziboya'))]; [yaz(m,'siyah_',(-.16+i*.10,y-.0045,.878),t,.016) for i,t in enumerate(('GUC','ILERI','GERI','DUR'))]; m.C('krom',(.30,y-.004,.92),.018,-.008,'y',n=20,pah=.002); K('siyah_',(.298,y-.0130,.912),(.302,y-.0115,.928),0); yaz(m,'siyah_',(.30,y-.0045,.878),'ANAHTAR',.014)
    K('siyah_',(-.29,y-.0055,1.257),(.29,y-.0045,1.263),0); K('siyah_',(-.29,y-.0055,1.337),(.29,y-.0045,1.343),0); yaz(m,'siyah_',(0,y-.0056,1.30),'DIKKAT  X ISINI',.050); m.M=m2
    # ekran icerigi ve cerceve; tunel agzi cercevesi; bant tamburlari
    for t,x,z,b in(('TARAMA 0417',-.25,1.945,.026),('SONUC: TEMIZ',-.25,1.70,.024)): yaz(m,'siyah_',(x,-.0530,z),t,b,sol=True)
    K('siyah_',(-.16,-.0530,1.76),(.10,-.0526,1.87),0); K('siyah_',(-.08,-.0530,1.87),(-.07,-.0526,1.895),0); K('siyah_',(.01,-.0530,1.87),(.02,-.0526,1.895),0); K('siyah_',(-.08,-.0530,1.89),(.02,-.0526,1.898),0); [K('siyah_',(.15,-.0530,1.88-i*.028),(.15+w,-.0526,1.884-i*.028),0) for i,w in enumerate((.09,.06,.08,.05))]
    for s in(-1,1):
        yy=s*.605
        for a,b in(((-.40,1.19),(.40,1.25)),((-.40,.70),(-.345,1.25)),((.345,.70),(.40,1.25))): K('celik',(a[0],min(yy,yy+s*.020),a[1]),(b[0],max(yy,yy+s*.020),b[1]),.004)
    for y in[i*.10 for i in range(-15,16) if abs(i)>6]: K('siyah_',(-.33,y-.002,.7000),(.33,y+.002,.7012),0)
    for s in(-1,1): K('celik',(s*.385-.015,-1.6,.66),(s*.385+.015,-.62,.715),.004); K('celik',(s*.385-.015,.62,.66),(s*.385+.015,1.6,.715),.004)
def silahdolabi(): # govde askeri yesil, ic arka acik gri: silahlar siluet olarak okunsun
    m=eski(bul(k1,'silahdolabi'),k1,'silahdolabi'); K=m.K
    b=m.p['siyah']; b.faces.ensure_lookup_table(); y0=[f for f in b.faces]; gor=set(); ayr=[] # govde levhalari (genis parcalar) yesile
    for f in y0:
        if f in gor: continue
        L_=[f]; gor.add(f)
        for q in L_:
            for e in q.edges:
                for r in e.link_faces:
                    if r not in gor: gor.add(r); L_.append(r)
        v=[x.co for q in L_ for x in q.verts]; d=[max(c[i] for c in v)-min(c[i] for c in v) for i in range(3)]
        if max(d)>1: ayr+=L_
    c=b.copy(); c.faces.ensure_lookup_table(); b.faces.index_update(); ix={f.index for f in ayr}; bmesh.ops.delete(c,geom=[f for f in c.faces if f.index not in ix],context='FACES'); bmesh.ops.delete(b,geom=ayr,context='FACES'); m.p['yesilboya_']=c; m.p['yesilboya']=m._bm('yesilboya'); me=bpy.data.meshes.new('t'); c.to_mesh(me); m.p['yesilboya'].from_mesh(me); c.free(); del m.p['yesilboya_']
    K('karodolap',(-.865,.178,.585),(.865,.191,1.345),.001); K('karodolap',(-.865,.178,1.385),(.865,.191,1.965),.001); [K('siyah_',(-.85,.1765,z),(.85,.1785,z+.012),0) for z in(.70,.90,1.10,1.50,1.62,1.74,1.86)]
    for i in range(6): x=-.72+i*.29; K('etiket',(x-.045,-.0225,1.3525),(x+.045,-.0195,1.3775),0); yaz(m,'siyah_',(x,-.0230,1.365),f'S-{i+1:02d}',.017); K('siyah',(x-.05,.10,1.055),(x-.028,.18,1.085),.003); K('siyah',(x+.028,.10,1.055),(x+.05,.18,1.085),.003)
    for i in range(4): x=-.62+i*.40; m.C('siyah',(x,.06,1.44),.045,.03,n=20,pah=.004); K('sari',(x-.11,.02,1.38),(x+.11,.15,1.50),.006); K('siyah',(x-.03,.015,1.43),(x+.03,.022,1.46),.002); yaz(m,'siyah_',(x,.0195,1.405),('9 MM','5.56','12 GA','.45')[i],.030)
    K('beyaz',(-.30,-.2035,1.978),(.30,-.199,2.012),.0006); yaz(m,'siyah_',(0,-.2040,1.995),'SILAH DOLABI  /  YETKILI PERSONEL',.024); [yaz(m,'beyaz',(-.66+i*.33,-.1215,.19),('MUHIMMAT','YEDEK','MUHIMMAT','TEMIZLIK','YEDEK')[i],.032) for i in range(5)]
    for sx in(-1,1): [vida(m,sx*.885,-.2005 if sx>0 else -.2255,z,.007) for z in(.18,.7,1.2,1.9)]
def konsol(): # orta ekran: gecis kaydi; on panel: ray, izgara, yazi
    m=eski(k1.konsol,k1,'konsol'); K=m.K; m.M=Matrix.Translation((0,.35,1.2))@Matrix.Rotation(math.radians(-6),4,'X'); y=-.0022
    K('siyah_',(-.325,y-.0004,.150),(.325,y,.1525),0); yaz(m,'siyah_',(-.315,y,.170),'GECIS KAYDI',.026,sol=True); yaz(m,'siyah_',(.23,y,.170),'03:14:07',.022)
    for i,t in enumerate(('02:51  ASANSOR B     KAT 14','02:58  KAPI 11-C     ZORLANDI','03:02  KAMERA 07     SINYAL YOK','03:09  MERDIVEN 2    HAREKET','03:12  LAB 3         KILITLI')): yaz(m,'siyah_',(-.315,y,.120-i*.046),t,.023,sol=True)
    K('siyah_',(-.325,y-.0004,-.120),(.325,y,-.1185),0); yaz(m,'siyah_',(-.315,y,-.150),'ALARM: 2',.026,sol=True); m.M=Matrix.Identity(4)
    for x in(-1.07,0,1.07):
        K('zirh',(x-.50,-.008,.08),(x+.50,.002,.66),.004); izgara(m,x-.36,x+.36,.16,.36,-.008,'zirh'); [vida(m,x+sx*.47,-.008,z) for sx in(-1,1) for z in(.11,.63)]; K('krom',(x-.10,-.030,.55),(x+.10,-.018,.565),.004); [K('krom',(x+q*.095-.006,-.026,.55),(x+q*.095+.006,-.006,.565),.002) for q in(-1,1)]
    for i,t in enumerate(('KAMERA 1-8','KAPI KONTROL','KAMERA 9-16')): x=-1.05+i*1.05; K('celik',(x-.11,-.06,.7385),(x+.11,-.02,.7415),.0004); yaz(m,'siyah_',(x,-.04,.7422),t,.022,yat=True)
def ekranduvar(): # iki bos ekrana icerik + cerceve vidalari
    m=eski(k1.ekranduvar,k1,'ekranduvar'); K=m.K; y=-.1438
    X,Z=-1.53,1.42+.86; yaz(m,'siyah_',(X,Z+.28,.0) if 0 else (X,y,Z+.29),'KAT PLANI  14',.062); K('siyah_',(X-.42,y-.0004,Z+.235),(X+.42,y,Z+.240),0)
    for a,b in(((-.40,.17),(.40,.18)),((-.40,-.30),(.40,-.29)),((-.40,-.30),(-.39,.18)),((.39,-.30),(.40,.18)),((-.40,-.02),(-.12,-.01)),((-.02,-.02),(.40,-.01)),((-.13,-.02),(-.12,.10)),((.10,-.30),(.11,-.12)),((.10,-.05),(.11,.18)),((-.22,-.30),(-.21,-.10))): K('siyah_',(X+a[0],y-.0004,Z+a[1]),(X+b[0],y,Z+b[1]),0)
    [K('siyah_',(X+a-.018,y-.0004,Z+b-.018),(X+a+.018,y,Z+b+.018),0) for a,b in((-.28,.08),(.26,.09),(-.05,-.18),(.27,-.20))]; [yaz(m,'siyah_',(X+a,y,Z+b),t,.030) for a,b,t in((-.27,.03,'LAB 1'),(.26,.03,'LAB 3'),(-.05,-.24,'KORIDOR'),(.27,-.25,'ARSIV'))]
    X,Z=1.02-.51,1.42+.86
    yaz(m,'siyah_',(X,y,Z+.29),'SISTEM DURUMU',.055); K('siyah_',(X-.42,y-.0004,Z+.235),(X+.42,y,Z+.240),0)
    for i,(t,w) in enumerate((('KAMERA',.62),('KAPILAR',.40),('ASANSOR',.18),('JENERATOR',.75),('HAVA',.30))): z=Z+.17-i*.095; yaz(m,'siyah_',(X-.41,y,z),t,.042,sol=True); K('siyah_',(X-.06,y-.0004,z-.020),(X-.06+.46*w,y,z+.020),0); K('siyah_',(X-.06,y-.0004,z-.028),(X+.40,y,z-.025),0)
    for i in range(4):
        for j in range(2): x,z=-1.53+i*1.02,1.42+j*.86; [vida(m,x+a*.476,-.14,z+b*.385,.005) for a in(-1,1) for b in(-1,1)]; yaz(m,'beyaz',(x,-.1404,z-.383),f'M{j*4+i+1}',.018)
L=[konsol,ekranduvar,silahdolabi,elektrikpano,sanayidolap,makarabant,otomat,otomat2,fotokopi,terminal,rontgen]
