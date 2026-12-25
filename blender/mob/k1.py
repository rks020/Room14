from arac import *
def turnike():
    m=Mob('turnike'); K=m.K
    K('celik',(-.14,-.7,.0),(.14,.7,.06),.004); K('celik',(-.12,-.68,.06),(.12,.68,.92),.02); K('koyumermer',(-.15,-.71,.92),(.15,.71,.97),.012); K('siyah',(-.125,-.5,.2),(.125,.5,.7),.006)
    K('cerceve',(-.1,-.66,.97),(.1,-.42,1.02),.01); K('led_y',(-.05,-.6,1.02),(.05,-.48,1.024),0); m.R('led_y',(0,-.685,.75),.1,.1); m.C('cerceve',(.12,0,.78),.06,.09,'x',pah=.01)
    for a in (90,210,330): 
        t=math.radians(a); m.T('krom',[(.2,0,.78),(.24,.0+.06*math.cos(t),.78+.06*math.sin(t)),(.5 if a==90 else .42,.3*math.cos(t) if a!=90 else 0,.78+(.0 if a==90 else .3*math.sin(t)))],.016,10,yay=.03)
    m.T('krom',[(.2,0,.78),(.82,0,.78)],.018); m.P((-.15,-.7,0),(.15,.7,.97))
def danisma(): # kavisli danisma bankosu, r=2.3, arkasi +y
    m=Mob('danisma'); R=2.4; n=22; A=[math.radians(200+140*i/n) for i in range(n+1)]
    def yay(mat,r0,r1,z0,z1,pah=.006): m.F(mat,[(r1*math.cos(a),r1*math.sin(a)+1.6) for a in A]+[(r0*math.cos(a),r0*math.sin(a)+1.6) for a in reversed(A)],z0,z1-z0,pah)
    yay('siyah',R-.32,R-.06,0,.1,0); yay('koyumermer',R-.34,R,.1,1.06); yay('mermer',R-.42,R+.08,1.06,1.12,.012); yay('ahsap',R-.95,R-.34,.72,.76); yay('led_m',R-.02,R+.006,.14,.165,0); yay('pirinc',R-.01,R+.012,.92,.94,.002)
    for i in range(2,n,3):
        a=A[i]; m.K('pirinc',(R*math.cos(a)-.006,R*math.sin(a)+1.59,.17),(R*math.cos(a)+.006,R*math.sin(a)+1.61,.91),.002,don=(0,0,math.degrees(a)))
    for i in range(0,n-1,3):
        a,b=A[i],A[min(i+3,n)]; x=[(R-.9)*math.cos(a),R*math.cos(a),(R-.9)*math.cos(b),R*math.cos(b)]; y=[(R-.9)*math.sin(a)+1.6,R*math.sin(a)+1.6,(R-.9)*math.sin(b)+1.6,R*math.sin(b)+1.6]; m.P((min(x[1],x[3],x[0]*.5+x[1]*.5,x[2]*.5+x[3]*.5),min(y[1],y[3]),0),(max(x[1],x[3],x[0]*.5+x[1]*.5,x[2]*.5+x[3]*.5),max((R-.35)*math.sin(a),(R-.35)*math.sin(b))+1.6,1.12))
def dedektor():
    m=Mob('dedektor'); K=m.K
    for s in(-1,1): K('beyaz',(s*.48-.05,-.3,0),(s*.48+.05,.3,2.1),.03); K('siyah',(s*.48-.07,-.34,0),(s*.48+.07,.34,.05),.01); K('led_k' if s<0 else 'led_y',(s*.48-.02,-.304,.5),(s*.48+.02,-.299,1.7),0); m.P((s*.48-.06,-.3,0),(s*.48+.06,.3,2.1))
    K('beyaz',(-.53,-.3,2.1),(.53,.3,2.34),.03); K('sonukekran',(-.2,-.306,2.15),(.2,-.3,2.29),0); m.Y('led_k',(0,-.309,2.22),'14',.1,.001)
def bant(): # rontgen bant cihazi
    m=Mob('rontgen'); K=m.K; K('beyaz',(-.5,-.6,.1),(.5,.6,1.45),.03); K('siyah',(-.35,-.62,.72),(.35,.62,1.2),.01); K('siyah',(-.4,-1.6,.6),(.4,1.6,.68),.01); K('plastik',(-.33,-1.62,.68),(.33,1.62,.7),.004)
    for y in(-1.5,-1.1,1.1,1.5):
        for s in(-.36,.36): K('celik',(s-.03,y-.03,0),(s+.03,y+.03,.6),.004)
    for y in(-1.6,1.6): m.C('celik',(-.34,y,.64),.05,.68,'x',pah=.004)
    for i in range(9): K('plastik',(-.34+i*.076,-.632,.72),(-.27+i*.076,-.626,1.2),.001,don=(0,0,random.uniform(-6,6)))
    K('sari',(.501,-.3,1.25),(.505,.3,1.35),0); m.T('siyah',[(0,0,1.45),(0,0,1.7)],.03); K('siyah',(-.3,-.05,1.65),(.3,.02,2.0),.012); m.R('ekran',(0,-.052,1.825),.54,.3); m.P((-.5,-.6,0),(.5,.6,1.45)); m.P((-.4,-1.6,0),(.4,1.6,.7))
def bank():
    m=Mob('bank'); 
    for s in(-.75,0,.75): m.T('krom',[(s,-.28,0),(s,-.28,.38),(s,.28,.38),(s,.28,0)],.018,10,yay=.05)
    for i in range(3): x=-.76+i*.76; m.K('deri',(x-.36,-.3,.4),(x+.36,.3,.5),.035); m.K('deri',(x-.36,.26,.5),(x+.36,.36,.92),.035,don=(-9,0,0))
    m.P((-1.13,-.3,0),(1.13,.38,.9))
def totem():
    m=Mob('totem'); m.K('koyumermer',(-.45,-.2,0),(.45,.2,.08),.01); m.K('siyah',(-.38,-.07,.08),(.38,.07,2.3),.02); m.K('pirinc',(-.385,-.075,1.98),(.385,.075,2.0),.002); m.Y('beyaz',(0,-.073,2.13),'KAT 14',.16,.004)
    for i,t in enumerate(['14  —','12  ARGE','11  YÖNETİM','09  LAB','07  KAYIT','05  MAKİNE','04  KAFE','03  ARŞİV','02  GÜVENLİK','01  GİRİŞ']): m.Y('beyaz' if i else 'led_k',(0,-.073,1.82-i*.165),t,.075,.002)
    m.P((-.4,-.1,0),(.4,.1,2.3))
def konsol(): # CCTV kontrol masasi 3.2 m, oturan -y tarafinda, ekranlar +y
    m=Mob('konsol'); K=m.K; K('siyah',(-1.6,.0,0),(1.6,.62,.7),.015); m.F('celik',[(-1.65,-.42),(1.65,-.42),(1.65,.65),(-1.65,.65)],.7,.04,.01); K('siyah',(-1.6,.2,.74),(1.6,.62,.86),.01,don=(12,0,0))
    for i in range(3):
        x=-1.05+i*1.05; m.T('siyah',[(x,.45,.8),(x,.45,1.15)],.02); K('plastik',(x-.36,.36,.98),(x+.36,.41,1.42),.012,don=(-6,0,0)); m.M=Matrix.Translation((x,.35,1.2))@Matrix.Rotation(math.radians(-6),4,'X'); m.R(('cctv','ekran','cctv')[i],(0,0,0),.67,.39); m.M=Matrix.Identity(4)
        K('plastik',(x-.23,-.22,.74),(x+.23,-.07,.765),.004)
        for k in range(11):
            for j in range(4): K('siyah',(x-.22+k*.04,-.21+j*.034,.765),(x-.186+k*.04,-.182+j*.034,.775),.002)
    for k in range(18): m.C(random.choice(['led_y','led_k','led_m','beyaz','beyaz']),(-1.5+k*.176,.33,.875),.012,.02,n=10)
    m.T('plastik',[(1.4,-.15,.74),(1.4,-.15,.8),(1.38,-.1,.95)],.012); m.S('plastik',(1.38,-.1,.96),.03); m.P((-1.6,-.4,0),(1.6,.62,.86)); m.P((-1.5,.3,.86),(1.5,.5,1.42))
def ekranduvar(): # 4x2 ekran duvari, duvara yasli
    m=Mob('ekranduvar'); m.K('siyah',(-2.1,-.06,.95),(2.1,0,2.75),.01)
    for i in range(4):
        for j in range(2): x=-1.53+i*1.02; z=1.42+j*.86; m.K('plastik',(x-.49,-.14,z-.4),(x+.49,-.05,z+.4),.012); m.R(['cctv','ekran2','cctv','sonukekran','cctv','ekran','cctv','cctv'][i*2+j],(x,-.143,z),.92,.73)
def silahdolabi():
    m=Mob('silahdolabi'); K=m.K; K('siyah',(-.9,-.2,0),(.9,.22,.1),.006)
    for x in(-.9,.87): K('siyah',(x,-.2,.1),(x+.03,.22,2),.006)
    K('siyah',(-.9,.19,.1),(.9,.22,2),.006); K('siyah',(-.9,-.2,1.97),(.9,.22,2.02),.006); K('siyah',(-.87,-.18,.55),(.87,.19,.58),.004); K('siyah',(-.87,-.02,1.35),(.87,.19,1.38),.004); K('led_m',(-.8,-.16,1.96),(.8,-.13,1.968),0)
    for i in range(6): # tufek silueti
        x=-.72+i*.29
        if i==2: continue
        K('plastik',(x-.02,-.02,.6),(x+.02,.09,.85),.012,don=(6,0,0)); K('siyah',(x-.022,0,.84),(x+.022,.07,1.12),.006); K('plastik',(x-.02,-.01,1.12),(x+.02,.06,1.32),.01); m.C('siyah',(x,.03,1.3),.009,.42,n=10); K('siyah',(x-.014,-.14,.93),(x+.014,.0,.99),.005,don=(20,0,0)); K('plastik',(x-.015,-.1,.84),(x+.015,.0,.89),.005,don=(-25,0,0))
    for i in range(5): K(random.choice(['yesilboya','sari','siyah']),(-.8+i*.33,-.12,.1),(-.52+i*.33,.14,.1+random.uniform(.2,.36)),.01)
    K('siyah',(-.9,-.225,.1),(-.87,-.2,1.97),.004); m.P((-.9,-.2,0),(.9,.22,2))
def dolapsoyunma():
    m=Mob('dolap4'); 
    for i in range(4):
        x=-.6+i*.4; r='maviboya'; m.K(r,(x-.197,-.2,.1),(x+.197,.25,1.9),.008); m.K(r,(x-.185,-.222,.12),(x+.185,-.2,1.88),.006,don=(0,0,0))
        for k in range(5): m.K('siyah_',(x-.09,-.2235,1.6+k*.035),(x+.09,-.221,1.612+k*.035),0)
        m.K('krom',(x+.12,-.245,.98),(x+.145,-.22,1.12),.005); m.K('etiket',(x-.05,-.2245,1.42),(x+.05,-.222,1.48),0)
    m.K('siyah',(-.8,-.18,0),(.8,.25,.1),.004); m.P((-.8,-.22,0),(.8,.25,1.9))
def parmaklik(): # 2 m hucre parmakligi, 2.6 yuksek
    m=Mob('parmaklik'); 
    for z in(.05,1.1,1.28,2.55): m.K('siyah',(-1,-.035,z-.03),(1,.035,z+.03),.006)
    for i in range(16): m.C('siyah',(-.94+i*.1253,0,.05),.014,2.5,n=10)
    for s in(-1,1): m.K('siyah',(s*1-.035,-.04,0),(s*1+.035,.04,2.6),.006)
    m.K('siyah',(.3,-.06,1.1),(.62,.05,1.28),.01); m.C('krom',(.46,-.07,1.19),.02,.02,'y'); m.P((-1,-.04,0),(1,.04,2.6))
def ranza():
    m=Mob('ranza'); K=m.K
    for x in(-.98,.98):
        for y in(-.4,.4): K('siyah',(x-.025,y-.025,0),(x+.025,y+.025,1.75),.004)
    for z in(.4,1.35): K('siyah',(-1,-.42,z-.05),(1,.42,z),.006); K('kumas',(-.94,-.38,z),(.94,.38,z+.13),.045,seg=3); K('beyaz',(-.92,-.27,z+.12),(-.55,.27,z+.21),.045,seg=3); K('yesilboya' if z<1 else 'kumas',(-.1,-.41,z+.06),(.95,.41,z+.155),.03,seg=3)
    m.P((-1,-.42,0),(1,.42,1.5))
def klozet():
    m=Mob('klozet'); m.L('krom',(0,-.05,0),[(.14,0),(.12,.05),(.11,.2),(.17,.32),(.21,.38),(.21,.40),(.16,.40),(.13,.3)],24); m.K('krom',(-.2,.1,.0),(.2,.3,.95),.02); m.L('krom',(0,.12,.86),[(.02,0),(.12,.04),(.15,.1),(.13,.1),(.1,.05)],20); m.T('krom',[(0,.24,.95),(0,.24,1.08),(0,.12,1.08),(0,.12,1.04)],.012,yay=.04); m.P((-.2,-.25,0),(.2,.3,.95))
def pusula(): # duvar bolmesi: ahsap dikme paneli 2 m
    m=Mob('citali'); m.K('siyah',(-1,-.02,0),(1,.03,2.8),0)
    for i in range(25): m.K('panelahsap',(-.985+i*.08,-.06,.0),(-.945+i*.08,-.02,2.8),.005)
L=[turnike,danisma,dedektor,bant,bank,totem,konsol,ekranduvar,silahdolabi,dolapsoyunma,parmaklik,ranza,klozet,pusula]
