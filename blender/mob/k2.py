from arac import *
KT=[(.34,.05,.04),(.05,.11,.22),(.07,.18,.10),(.30,.20,.08),(.16,.09,.05),(.45,.40,.30),(.08,.08,.09),(.25,.12,.20),(.10,.22,.24),(.40,.30,.12)]
def kitaplar(m,x0,x1,y0,z,h,d=.2,dol=.93):
    x=x0
    while x<x1-.02:
        w=random.uniform(.018,.055); H=h*random.uniform(.68,.94)
        if random.random()>dol: x+=random.uniform(.05,.16); continue
        if x+w>x1: break
        c=random.choice(KT); e=random.uniform(-3,3) if random.random()<.15 else 0; m.K('boyali',(x,y0,z),(x+w*.94,y0+d*random.uniform(.82,1),z+H),.003,don=(0,e,0),renk=c,seg=1)
        if random.random()<.4: m.K('pirinc',(x+.002,y0-.001,z+H*.78),(x+w*.92,y0+.004,z+H*.81),0)
        x+=w
def kitaplik():
    m=Mob('kitaplik'); K=m.K; W=1.2;H=2.6
    K('panelahsap',(-W,-.2,0),(W,.2,.12),.008); K('panelahsap',(-W-.03,-.23,H-.1),(W+.03,.2,H),.02); K('panelahsap',(-W,.17,.1),(W,.2,H-.08),0)
    for x in(-W,-.02,W-.04): K('panelahsap',(x,-.2,.1),(x+.04,.18,H-.1),.006)
    for i in range(6):
        z=.12+i*.4; K('panelahsap',(-W+.03,-.17,z),(W-.03,.18,z+.028),.004)
        for a,b in((-W+.05,-.03),(.03,W-.05)): kitaplar(m,a,b,-.1,z+.028,.36)
    m.P((-W,-.2,0),(W,.2,H))
def kitaplikcift():
    m=Mob('kitaplikcift'); K=m.K; W=1.5;H=2.2
    K('panelahsap',(-W,-.3,0),(W,.3,.1),.008); K('panelahsap',(-W-.03,-.33,H-.05),(W+.03,.33,H),.015); K('panelahsap',(-W,-.012,.1),(W,.012,H-.05),0)
    for x in(-W,-.52,.48,W-.04): K('panelahsap',(x,-.3,.1),(x+.04,.3,H-.05),.006)
    for i in range(5):
        z=.1+i*.41; K('panelahsap',(-W+.03,-.28,z),(W-.03,.28,z+.026),.004)
        for a,b in((-W+.05,-.53),(-.47,.47),(.53,W-.05)):
            kitaplar(m,a,b,-.23,z+.026,.36,.2,.9); kitaplar(m,a,b,.03,z+.026,.36,.2,.9)
    m.K('pirinc',(-W-.012,-.12,1.5),(-W-.002,.12,1.66),.002); m.P((-W,-.3,0),(W,.3,H))
def merdivenk():
    m=Mob('kitapmerdiven')
    for x in(-.24,.24): m.T('panelahsap',[(x,-.55,0),(x,.0,2.5)],.022,8); m.C('siyah',(x-.02,-.55,.03),.035,.04,'x')
    for i in range(8): t=(i+.7)/8.6; m.K('panelahsap',(-.24,-.55+.55*t-.05,2.5*t-.012),(.24,-.55+.55*t+.05,2.5*t+.012),.004)
def okumamasasi():
    m=Mob('okumamasa'); K=m.K; K('panelahsap',(-1.3,-.55,.72),(1.3,.55,.77),.014); K('deri',(-1.18,-.46,.768),(1.18,.46,.774),.001); K('panelahsap',(-1.2,-.45,.6),(1.2,.45,.72),.006)
    for x in(-1.12,1.12):
        for y in(-.4,.4): m.L('panelahsap',(x,y,0),[(.035,0),(.05,.03),(.03,.08),(.028,.3),(.05,.42),(.03,.47),(.05,.55),(.05,.62)],16)
    for x in(-.6,.6): # banka lambasi
        m.L('pirinc',(x,0,.774),[(.09,0),(.085,.015),(.02,.03),(.012,.06),(.012,.28)],20); m.K('yesilboya',(x-.2,-.075,1.05),(x+.2,.075,1.13),.05,seg=4); m.K('lamba',(x-.17,-.05,1.046),(x+.17,.05,1.052),0)
    for i in range(9): x,y=random.uniform(-1.1,1.1),random.uniform(-.4,.4); m.K('kagit' if i%2 else 'boyali',(x-.1,y-.14,.775),(x+.1,y+.14,.779 if i%2 else .81),.002,don=(0,0,random.uniform(0,180)),renk=random.choice(KT))
    m.P((-1.3,-.55,0),(1.3,.55,.8))
def fis(): # kart katalogu
    m=Mob('fisdolabi'); m.K('ahsap',(-.6,-.24,.35),(.6,.24,1.35),.01); m.K('ahsap',(-.63,-.27,1.35),(.63,.27,1.39),.01)
    for x in(-.54,.54):
        for y in(-.18,.18): m.K('ahsap',(x-.03,y-.03,0),(x+.03,y+.03,.35),.005)
    for i in range(6):
        for j in range(7):
            x=-.5+i*.2; z=.44+j*.136; a=.12 if (i,j)==(4,3) else 0; m.K('ahsap',(x-.09,-.255-a,z-.06),(x+.09,-.24,z+.06),.005); m.K('pirinc',(x-.035,-.262-a,z),(x+.035,-.255-a,z+.03),.002); m.S('pirinc',(x,-.265-a,z-.025),.01,n=8)
    m.P((-.6,-.27,0),(.6,.27,1.39))
def rayliraf(): # kompakt arsiv dolabi, krank kolu
    m=Mob('rayliraf'); K=m.K; K('krem',(-1.6,-.42,.08),(1.6,.42,2.35),.012); K('siyah',(-1.6,-.4,0),(1.6,.4,.08),.004)
    for s in(-1,1): K('beyaz',(s*1.61-.012,-.4,.12),(s*1.61+.012,.4,2.3),.006); m.C('krom',(s*1.62 if s>0 else -1.66,0,1.1),.045,.04,'x',pah=.004); K('etiket',(s*1.626-.003,-.12,1.62),(s*1.626+.003,.12,1.82),0)
    for s in(1,-1):
        for k in range(3): a=math.radians(90+k*120); m.T('krom',[(s*1.67,0,1.1),(s*1.67,.2*math.cos(a),1.1+.2*math.sin(a))],.009,8); m.S('plastik',(s*1.68,.2*math.cos(a),1.1+.2*math.sin(a)),.026,n=10)
        t=[(s*1.67,.2*math.cos(math.radians(i*15)),1.1+.2*math.sin(math.radians(i*15))) for i in range(25)]; m.T('krom',t,.01,8)
    for y in(-.424,.424):
        for i in range(4):
            for j in range(5): x=-1.19+i*.795; z=.3+j*.44; m.K('siyah_',(x-.37,y-.001,z-.19),(x+.37,y+.001,z+.19),0); [m.K('boyali',(x-.35+k*.1,y-.012,z-.18),(x-.27+k*.1,y+.012,z+random.uniform(.06,.15)),.004,renk=random.choice([(.32,.24,.14),(.25,.27,.26),(.4,.36,.28),(.2,.1,.07)]),seg=1) for k in range(7) if random.random()<.86]
    m.P((-1.62,-.42,0),(1.62,.42,2.35))
def plandolabi(): # genis cekmeceli plan dolabi (video esintisi)
    m=Mob('plandolabi'); K=m.K; K('beyaz',(-.7,-.45,.08),(.7,.45,1.0),.008); K('siyah',(-.67,-.42,0),(.67,.42,.08),.004)
    for i in range(8): z=.13+i*.108; K('beyaz',(-.68,-.465,z),(.68,-.45,z+.098),.004); [K('krom',(x-.06,-.485,z+.04),(x+.06,-.465,z+.055),.004) for x in(-.4,.4)]; K('etiket',(-.05,-.467,z+.03),(.05,-.4655,z+.065),0)
    for i in range(9): r=random.uniform(.022,.04); x=random.uniform(-.2,.1); m.C('kagit',(x-.4,-.3+i*.07,1.0+r+(.05 if i%3==1 else 0)),r,random.uniform(.6,.9),'x',n=14)
    m.K('harita',(.0,-.38,1.0),(.62,.1,1.004),0,don=(0,0,8)); m.P((-.7,-.45,0),(.7,.45,1.05))
def yazitahtasi():
    m=Mob('yazitahtasi'); m.K('krom',(-1.05,-.02,.85),(1.05,.02,2.05),.01); m.R('tahta',(0,-.022,1.45),2.02,1.12); m.K('krom',(-.8,-.1,.82),(.8,.0,.84),.004)
    for i,c in enumerate([(.6,.05,.04),(.04,.1,.4),(.03,.03,.03)]): m.C('boyali',(-.5+i*.16,-.06,.85),.009,.12,'x',n=10,renk=c)
    for s in(-.95,.95): m.T('krom',[(s,0,.85),(s,0,.1)],.018); m.T('krom',[(s,-.3,.05),(s,0,.1),(s,.3,.05)],.016,yay=.05); [m.C('plastik',(s-.015,y,.03),.03,.03,'x',n=12) for y in(-.3,.3)]
    m.P((-1.05,-.05,0),(1.05,.05,2.05))
def fotokopi():
    m=Mob('fotokopi'); K=m.K; K('beyaz',(-.32,-.34,.05),(.32,.34,.92),.02); K('siyah',(-.33,-.35,.92),(.33,.35,.97),.012); K('beyaz',(-.33,-.3,.97),(.33,.36,1.1),.03); K('siyah',(-.31,-.345,.62),(.31,-.33,.64),0)
    for z in(.12,.3,.48): K('beyaz',(-.3,-.352,z),(.3,-.34,z+.15),.006); K('siyah_',(-.1,-.354,z+.1),(.1,-.351,z+.125),0)
    K('siyah',(.12,-.46,.93),(.33,-.34,.99),.008,don=(25,0,0)); K('ekran',(.15,-.45,.985),(.28,-.37,.99),0,don=(25,0,0)); K('siyah',(-.6,-.25,.66),(-.32,.25,.68),.004,don=(0,12,0)); K('kagit',(-.55,-.15,.69),(-.34,.15,.7),0,don=(0,12,0)); m.P((-.33,-.35,0),(.33,.35,1.08))
def toplantimasasi(): # 4.4 x 1.4
    m=Mob('toplantimasa'); n=28; o=[(2.2*abs(math.cos(a))**.55*(1 if math.cos(a)>=0 else -1),.72*abs(math.sin(a))**.55*(1 if math.sin(a)>=0 else -1)) for a in [2*math.pi*i/n for i in range(n)]]
    m.F('panelahsap',o,.7,.05,.012); m.F('siyah',[(x*.92,y*.8) for x,y in o],.66,.04,.004)
    for x in(-1.2,1.2): m.K('siyah',(x-.35,-.18,.03),(x+.35,.18,.68),.02); m.K('krom',(x-.42,-.26,0),(x+.42,.26,.035),.008)
    for x in(-1,0,1): m.K('siyah',(x-.12,-.05,.75),(x+.12,.05,.756),.002)
    m.L('plastik',(0,.0,.755),[(.12,0),(.11,.03),(.05,.045)],24)
    for i in range(6): x=-1.6+i*.64; y=.42 if i%2 else -.42; m.K('kagit',(x-.105,y-.15,.751),(x+.105,y+.15,.754),0,don=(0,0,random.uniform(-14,14)))
    m.P((-2.1,-.68,.6),(2.1,.68,.75)); m.P((-1.6,-.3,0),(1.6,.3,.6))
def koltuk(): # ofis koltugu
    m=Mob('toplantikoltuk'); 
    for i in range(5): a=math.radians(90+72*i); m.T('krom',[(0,0,.1),(.28*math.cos(a),.28*math.sin(a),.06)],.016,8); m.S('plastik',(.28*math.cos(a),.28*math.sin(a),.03),.03,n=10)
    m.C('krom',(0,0,.08),.025,.34,n=14); m.K('deri',(-.25,-.25,.42),(.25,.24,.5),.035,seg=3); m.K('deri',(-.24,.2,.5),(.24,.27,1.08),.035,don=(-8,0,0),seg=3)
    for s in(-1,1): m.T('krom',[(s*.24,.2,.45),(s*.31,.2,.45),(s*.31,.2,.68),(s*.31,-.12,.68)],.012,8,yay=.05); m.K('deri',(s*.31-.025,-.14,.68),(s*.31+.025,.16,.71),.01)
    m.P((-.28,-.28,0),(.28,.28,.9))
def sarkit(): # dogrusal sarkit lamba 2.4 m; tavan noktasi z=0, govde asagi
    m=Mob('sarkit'); m.K('siyah',(-1.2,-.035,-.75),(1.2,.035,-.67),.006); m.K('isik',(-1.18,-.026,-.755),(1.18,.026,-.749),0)
    for x in(-.9,.9): m.C('siyah_',(x,0,-.68),.003,.68,n=6)
def sarkityuvar():
    m=Mob('sarkitkure'); m.C('siyah_',(0,0,-.9),.003,.9,n=6); m.L('pirinc',(0,0,-1.02),[(.02,.13),(.05,.12),(.2,.02),(.22,0),(.21,0),(.05,.1)],28); m.S('lamba',(0,0,-1.0),.06,n=14)
def kagityigini():
    m=Mob('kagityigini'); 
    for k in range(4):
        x,y=(-.17,.17)[k%2]+random.uniform(-.03,.03),(-.14,.18)[k//2]; z=0
        for i in range(random.randint(5,16)): h=random.uniform(.012,.045); m.K(random.choice(['kagit','kagit','boyali']),(x-.11,y-.15,z),(x+.11,y+.15,z+h),.002,don=(0,0,random.uniform(-9,9)),renk=(.42,.33,.2),seg=1); z+=h
def kutuyigini():
    m=Mob('kutuyigini')
    for x,y,z,w,d,h,a in((-.35,0,0,.5,.42,.36,4),(.25,.05,0,.55,.45,.4,-6),(-.05,.03,.4,.5,.4,.34,12),(-.42,-.02,.36,.4,.34,.26,-9)):
        m.K('karton',(x-w/2,y-d/2,z),(x+w/2,y+d/2,z+h),.006,don=(0,0,a)); m.K('etiket',(x-.03,y-d/2-.002,z),(x+.03,y+d/2+.002,z+h+.001),0,don=(0,0,a)); m.K('etiket',(x+.07,y-d/2-.003,z+h*.5),(x+.18,y,z+h*.75),0,don=(0,0,a))
    m.P((-.65,-.25,0),(.55,.3,.74))
def pano():
    m=Mob('mantarpano'); m.K('ahsap',(-.8,-.03,1.0),(.8,0,2.0),.008); m.K('boyali',(-.76,-.034,1.04),(.76,-.03,1.96),0,renk=(.38,.25,.14))
    for i in range(13): x,z=random.uniform(-.62,.62),random.uniform(1.14,1.84); m.K(random.choice(['kagit','kagit','harita','cctv']),(x-.08,-.037-i*.0005,z-.1),(x+.08,-.035-i*.0005,z+.1),0,don=(0,random.uniform(-9,9),0)); m.S('kirmiziboya',(x,-.042,z+.085),.008,n=8)
L=[kitaplik,kitaplikcift,merdivenk,okumamasasi,fis,rayliraf,yazitahtasi,fotokopi,toplantimasasi,koltuk,sarkit,sarkityuvar,pano]
