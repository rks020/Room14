from arac import *
def servismerdiveni(): # duvar merdiveni 6.6 m, duvar +y tarafinda
    m=Mob('servismerdiven'); [m.K('sari',(s*.24-.012,-.03,0),(s*.24+.012,.03,6.6),.004) for s in(-1,1)]; [m.T('celik',[(-.24,0,.25+i*.3),(.24,0,.25+i*.3)],.014,10) for i in range(21)]; [m.K('siyah',(s*.24-.015,.02,z),(s*.24+.015,.24,z+.05),.004) for s in(-1,1) for z in(.4,1.9,3.4,4.9,6.2)]
def kafes(): # merdiven bas korkulugu (delik ustu)
    m=Mob('merdivenust'); [m.T('sari',[(s*.3,0,-1.2),(s*.3,0,1.0),(s*.3,-.35,1.1),(s*.3,-.7,1.0),(s*.3,-.7,0)],.022,10,yay=.15) for s in(-1,1)]; [m.T('celik',[(-.3,0,-1.05+i*.3),(.3,0,-1.05+i*.3)],.014,8) for i in range(4)]
def gondol(): # cephe asansoru 3.6 x 1.3, zemin ust yuzeyi z=0
    m=Mob('gondol'); K=m.K; K('celik',(-1.8,-.65,-.08),(1.8,.65,0),.008); [K('sari',(-1.8,s*.65-.03,-.12),(1.8,s*.65+.03,.12),.006) for s in(-1,1)]; [K('sari',(s*1.8-.03,-.65,-.12),(s*1.8+.03,.65,.12),.006) for s in(-1,1)]
    [m.C('celik',(x,-.65,0),.02,1.1,n=10) for x in(-1.75,-.9,0,.9,1.75)]; [m.T('celik',[(-1.78,-.65,z),(1.78,-.65,z)],.022,10) for z in(.55,1.1)]; [m.T('celik',[(s*1.78,-.65,z),(s*1.78,.65,z)],.022,10) for s in(-1,1) for z in(.55,1.1)]; [m.C('celik',(s*1.78,.65,0),.02,1.1,n=10) for s in(-1,1)]
    for s in(-1,1): K('maviboya',(s*1.62-.14,-.2,.55),(s*1.62+.14,.2,1.15),.03); m.C('siyah',(s*1.62,-.24,.85),.11,.08,'y',n=20,pah=.01); m.T('siyah_',[(s*1.62,0,1.1),(s*1.62,0,14)],.011,6); m.T('siyah_',[(s*1.55,0.05,1.1),(s*1.55,.05,14)],.007,6)
    K('sari',(.2,-.73,.7),(.55,-.62,1.05),.01); m.C('kirmiziboya',(.3,-.735,.9),.03,-.03,'y',n=14); m.C('led_y',(.45,-.735,.9),.02,-.02,'y',n=14); m.L('plastik',(-.9,.2,0),[(.12,0),(.15,.3),(.14,.3),(.11,.02)],20); m.T('ahsap',[(-1.0,.3,.05),(-1.3,.55,1.3)],.014,8)
def avize():
    m=Mob('avize'); m.C('siyah_',(0,0,-1.1),.02,1.1,n=8); m.L('pirinc',(0,0,-1.7),[(.02,0),(.09,.05),(.05,.14),(.12,.3),(.04,.45),(.03,.62)],24)
    for t,(R,n,z) in enumerate(((.95,12,-1.55),(.55,8,-1.25))):
        m.T('pirinc',[(R*math.cos(i*math.pi/18),R*math.sin(i*math.pi/18),z) for i in range(37)],.02,8)
        for i in range(n):
            a=2*math.pi*i/n; c,s=math.cos(a),math.sin(a); m.T('pirinc',[(0,0,z+.05),(R*.5*c,R*.5*s,z-.12),(R*c,R*s,z)],.012,8,yay=.2); m.L('pirinc',(R*c,R*s,z),[(.02,0),(.05,.03),(.05,.04),(.015,.05)],14); m.C('beyaz',(R*c,R*s,z+.05),.014,.11,n=10); m.S('lamba',(R*c,R*s,z+.19),.024,(1,1,1.7),10); [m.S('cam',(R*c,R*s,z-.05-k*.05),.016-.003*k,n=8) for k in range(3)]
def sarkankablo():
    m=Mob('sarkankablo')
    for i in range(7): x,y=random.uniform(-.7,.7),random.uniform(-.5,.5); L=random.uniform(.5,1.7); m.T('siyah_',[(x,y,0),(x+.05,y,-L*.5),(x+random.uniform(-.25,.25),y+random.uniform(-.2,.2),-L)],random.uniform(.007,.014),6,yay=.3)
    m.K('celik',(-.9,-.02,-.62),(.35,.02,-.58),.003,don=(0,24,0)); m.K('tavanp',(-.1,-.3,-.95),(.5,.3,-.93),0,don=(30,38,0))
def mikrofon():
    m=Mob('mikrofon'); m.C('siyah',(0,0,0),.15,.03,n=26,pah=.008); m.C('krom',(0,0,.03),.012,1.35,n=10); m.T('krom',[(.12,0,1.3),(-.5,0,1.62)],.01,8); m.C('siyah',(-.62,0,1.55),.035,.16,n=20,pah=.01); m.C('siyah',(-.62,-.14,1.63),.1,.012,'y',n=28); m.T('siyah',[(-.54,-.13,1.63),(-.5,-.05,1.55),(-.5,0,1.6)],.006,6)
def bant_(): # makarali kayit cihazi rafi
    m=Mob('makarabant'); K=m.K; K('siyah',(-.4,-.3,0),(.4,.3,1.9),.012); K('celik',(-.37,-.32,.9),(.37,-.3,1.85),.006); K('siyah',(-.37,-.33,.2),(.37,-.3,.85),.006)
    for x in(-.18,.18):
        m.C('krom',(x,-.32,1.55),.16,-.012,'y',n=36); m.C('boyali',(x,-.333,1.55),.115 if x<0 else .075,-.012,'y',n=36,renk=(.09,.05,.03)); m.C('siyah',(x,-.34,1.55),.03,-.02,'y',n=16); [m.C('siyah_',(x+.105*math.cos(a),-.3325,1.55+.105*math.sin(a)),.0,.001,'y',n=6) for a in()]
    [m.C('krom',(x,-.32,1.25),.02,-.04,'y',n=14) for x in(-.12,-.04,.04,.12)]; [K('ekran2',(x-.07,-.323,1.05),(x+.07,-.32,1.15),0) for x in(-.2,.2)]; [m.C('plastik',(-.28+i*.08,-.33,.97),.014,-.02,'y',n=12) for i in range(8)]
    [K('siyah_',(-.33,-.332,.25+i*.09),(.33,-.33,.31+i*.09),0) for i in range(6)]; m.P((-.4,-.33,0),(.4,.3,1.9))
def akustik(): # ses yalitim paneli 2 x 2.4
    m=Mob('akustik'); m.K('siyah',(-1,-.01,0),(1,.02,2.4),0)
    for i in range(10):
        for j in range(12):
            x,z=-.9+i*.2,.1+j*.2; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=False,segments=4,radius1=.139,radius2=.012,depth=.09); m.ekle('sunger',bm,M=Matrix.Translation((x,-.055,z))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.pi/4,4,'Z'),yumusak=False)
def sutun(): # yivli klasik sutun 4.2 m
    m=Mob('sutun'); n=48; m.K('mermer',(-.42,-.42,0),(.42,.42,.18),.015); m.L('mermer',(0,0,.18),[(.4,0),(.42,.06),(.36,.12),(.34,.16)],40); bm=bmesh.new(); H=[]
    for z,k in((.32,1),(1.6,.985),(2.8,.95),(3.75,.88)): H.append([bm.verts.new(((.32-.022*(i%4 in(1,2)))*k*math.cos(2*math.pi*i/96),(.32-.022*(i%4 in(1,2)))*k*math.sin(2*math.pi*i/96),z)) for i in range(96)])
    [bm.faces.new((a[i],a[(i+1)%96],b[(i+1)%96],b[i])) for a,b in zip(H,H[1:]) for i in range(96)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); m.ekle('mermer',bm); m.L('mermer',(0,0,3.75),[(.28,0),(.31,.05),(.31,.09),(.42,.24)],40); m.K('mermer',(-.46,-.46,3.99),(.46,.46,4.2),.012); m.P((-.36,-.36,0),(.36,.36,4.2))
def babalar(): # mermer korkuluk 2 m
    m=Mob('babalar'); m.K('mermer',(-1,-.13,0),(1,.13,.1),.01); m.K('mermer',(-1,-.14,.86),(1,.14,.96),.015); [m.L('mermer',(-.87+i*.248,0,.1),[(.06,0),(.06,.05),(.035,.1),(.085,.28),(.06,.42),(.035,.58),(.06,.68),(.06,.76)],18) for i in range(8)]; m.P((-1,-.13,0),(1,.13,.96))
def kapak(): # zemin kapagi: 1.6 x 1.5 bosluk, 3.4 m saft; mentese +x
    m=Mob('kapak'); K=m.K; X,Y,D=.8,.75,3.4
    for s in(-1,1): # beton saft, kalip izleri
        for k in range(4): z0=-.06-k*.835; K('beton2',(s*X-(0 if s>0 else .12),-Y-.12,z0-.825),(s*X+(.12 if s>0 else 0),Y+.12,z0),.006); K('beton2',(-X,s*Y-(0 if s>0 else .12),z0-.825),(X,s*Y+(.12 if s>0 else 0),z0),.006)
    K('beton2',(-X-.1,-Y-.1,-D-.1),(X+.1,Y+.1,-D),0); K('izgara',(-.35,-.3,-D),(.45,.4,-D+.03),.004)
    for s in(-1,1): # kosebent cerceve
        K('sari',(-X-.09,s*Y-(.0 if s>0 else .09),0),(X+.09,s*Y+(.09 if s>0 else 0),.012),.003); K('sari',(s*X-(0 if s>0 else .09),-Y,0),(s*X+(.09 if s>0 else 0),Y,.012),.003)
        K('sari',(-X-.012,s*Y-(0 if s>0 else .012),-.07),(X+.012,s*Y+(.012 if s>0 else 0),.075),.003); K('sari',(s*X-(0 if s>0 else .012),-Y,-.07),(s*X+(.012 if s>0 else 0),Y,.075),.003)
        K('siyah',(-X,s*(Y-.02)-.02,-.075),(X,s*(Y-.02)+.02,-.066),.002); K('siyah',(s*(X-.02)-.02,-Y,-.075),(s*(X-.02)+.02,Y,-.066),.002)
        for q in(-.62,-.2,.2,.62): m.C('celik',(q,s*(Y+.055),.012),.013,.010,n=6,pah=.002); m.C('celik',(q,s*(Y+.055),.012),.021,.003,n=14); m.C('celik',(s*(X+.055),q,.012),.013,.010,n=6,pah=.002); m.C('celik',(s*(X+.055),q,.012),.021,.003,n=14)
    yl=-Y+.13 # merdiven
    for s in(-1,1):
        x=s*.24; m.T('sari',[(x,yl,-D+.02),(x,yl,.95),(x*1.25,yl-.10,1.12),(x*1.25,yl-.42,1.12),(x*1.25,yl-.50,.95),(x*1.25,yl-.50,.01)],.021,14,yay=.16); m.C('sari',(x*1.25,yl-.50,0),.055,.010,n=18,pah=.002); [m.C('celik',(x*1.25+math.cos(a)*.038,yl-.50+math.sin(a)*.038,.01),.007,.007,n=6) for a in(.8,2.4,3.9,5.5)]
        for z in(-.45,-1.6,-2.8): K('siyah',(x-.018,-Y,z),(x+.018,yl,z+.05),.003); K('siyah',(x-.05,-Y,z-.03),(x+.05,-Y+.008,z+.08),.003)
    for i in range(11): m.T('celik',[(-.24,yl,-.18-i*.3),(.24,yl,-.18-i*.3)],.013,10); [m.C('siyah',(s*.215-.012,yl,-.18-i*.3),.019,.024,'x',n=10) for s in(-1,1)]
    M0=m.M; m.M=Matrix.Translation((X-.03,0,.07))@Matrix.Rotation(math.radians(8),4,'Y') # acik kapak: dik, hafif geriye yatik
    H=1.52; K('izgara',(.0,-Y+.03,.03),(.007,Y-.03,H),.002); a=lambda *q:K('siyah',*q)
    a((-.045,-Y+.03,.03),(0,-Y+.036,H),.002); a((-.045,Y-.036,.03),(0,Y-.03,H),.002); a((-.045,-Y+.03,H-.006),(0,Y-.03,H),.002); a((-.045,-Y+.03,.03),(0,Y-.03,.036),.002)
    for z in(.5,1.0): a((-.040,-Y+.036,z-.003),(0,Y-.036,z+.003),.001); a((-.040,-Y+.036,z-.003),(-.035,Y-.036,z+.035),.001)
    for q in(-.25,.25): a((-.035,q-.003,.04),(0,q+.003,H-.01),.001)
    m.T('celik',[(-.01,-.09,1.30),(-.075,-.09,1.30),(-.075,.09,1.30),(-.01,.09,1.30)],.009,10,yay=.03); K('celik',(-.02,-.04,H-.09),(-.01,.04,H-.02),.003); m.C('pirinc',(-.02,0,H-.055),.017,-.012,'x',n=16)
    K('etiket',(-.0045,.32,1.12),(-.001,.60,1.38),.001); K('kirmiziboya',(-.006,.33,1.29),(-.004,.59,1.37),.001); m.Y('etiket',(-.0065,.46,1.33),'DANGER',.055,.0008,(90,0,-90)); m.Y('siyah_',(-.0052,.46,1.23),'OPEN SHAFT',.036,.0008,(90,0,-90)); m.Y('siyah_',(-.0052,.46,1.17),'FALL HAZARD',.032,.0008,(90,0,-90))
    m.M=M0
    for q in(-.45,.45): m.C('celik',(X-.03,q-.07,.075),.016,.14,'y',n=16,pah=.003); K('siyah',(X-.035,q-.065,.0),(X+.05,q-.01,.078),.003); K('siyah',(X-.035,q+.01,.0),(X+.05,q+.065,.078),.003)
    for i in range(16): # tutma zinciri
        u=i/15; p=Vector((X-.05-.62*u,Y-.05,1.05-1.02*u-.16*math.sin(math.pi*u))); r=.019; k=Matrix.Translation(p)@Matrix.Rotation(math.radians(48),4,'Y')@Matrix.Rotation(math.radians(90*(i%2)),4,'X'); m.T('celik',[k@Vector((math.cos(a)*r*1.9,math.sin(a)*r,0)) for a in[j*math.pi/5 for j in range(11)]],.0055,6)
    m.T('siyah',[(.62,Y-.05,-3.3),(.62,Y-.05,-.12)],.025,12); m.T('siyah',[(.52,Y-.04,-3.3),(.52,Y-.04,-.12)],.015,10); [K('celik',(.47,Y-.09,z),(.68,Y,z+.03),.003) for z in(-.6,-1.7,-2.9)]
    m.P((X-.08,-Y,.0),(X+.28,Y,1.6))

L=[servismerdiveni,kafes,kapak,gondol,avize,sarkankablo,mikrofon,bant_,akustik,sutun,babalar]
