from arac import *
# 0.10 ayrinti paketi: arsiv raflari, koliler, klasorler, plan rulolari, kapi donanimi, pala, sunucu dolabi
KR=[(.40,.29,.18),(.36,.25,.155),(.45,.34,.22),(.33,.23,.14)]; AK=[(.55,.53,.47),(.36,.40,.42),(.48,.42,.30),(.22,.27,.33)]; SR=[(.08,.14,.27),(.06,.06,.07),(.27,.065,.055),(.10,.21,.14),(.38,.38,.36),(.33,.24,.11)]
U=random.uniform
import arac; arac.s_ince|={'kolietiket','kolibaski','evrak','evrakisik','etiket','krom','bant'}
class yer: # gecici yerel donusum
    def __init__(s,m,p,a=0,e=(0,0)): s.m=m; s.T=Matrix.Translation(Vector(p))@Euler((math.radians(e[0]),math.radians(e[1]),math.radians(a))).to_matrix().to_4x4()
    def __enter__(s): s.o=s.m.M.copy(); s.m.M=s.o@s.T; return s.m
    def __exit__(s,*k): s.m.M=s.o
def A(m,mal,p,w,h,hc,nx,ny,yon='-y',egim=0): # doku tablosundan tek hucre; hc=(sutun,satir ustten)
    bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); bm.loops.layers.color.new('Renk'); V=[bm.verts.new(q) for q in((-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2))]; f=bm.faces.new(V); x,y=hc; g=.004
    for l,(a,b) in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l[u].uv=((x+g+a*(1-2*g))/nx,1-(y+1-g-b*(1-2*g))/ny)
    X=Matrix.Rotation(math.radians({'-y':0,'x':90,'y':180,'-x':270}.get(yon,0)),4,'Z') if yon!='z' else Matrix.Rotation(math.radians(-90),4,'X'); m.ekle(mal,bm,uv=False,M=Matrix.Translation(Vector(p))@X@Matrix.Rotation(math.radians(egim),4,'Y'))
def etk(m,p,w,h,T=None,yon='-y'): T=random.choice((0,0,1,2,2,3)) if T is None else T; A(m,'kolietiket',p,w,h,(T,random.randrange(4)),4,4,yon,U(-4,4))
def bas(m,p,b,yon='-y',c=None): c=random.randrange(8) if c is None else c; A(m,'kolibaski',p,b,b,(c%4,c//4),4,2,yon)
def koli(m,w,d,h,acik=False,on=True): # tasima kolisi: kapaklar, bant, dikis, baski, etiket
    r=random.choice(KR); X,Y=w/2,d/2; t=.005; K=lambda a,b,pah=.0015,don=None,mal='kartonr',renk=None: m.K(mal,a,b,pah,don,renk or r,1)
    ez=U(0,.006)
    if not acik:
        K((-X,-Y,0),(X,Y,h-.004),.007); K((-X+.002,-Y+.001,h-.005),(X-.002,-.0018,h+U(.0005,.004)),don=(U(-.8,.4),0,0)); K((-X+.002,.0018,h-.005),(X-.002,Y-.001,h+U(.0005,.004)),don=(U(-.4,.8),0,0)); K((-.024,-Y-.0012,h-.075),(.024,-Y+.002,h+.004),0,None,'bant')
        m.K('bant',(-X-.0012,-.024,h+.0035),(X+.0012,.024,h+.0048),0); [m.K('bant',(s*X-.0014,-.024,h-.07),(s*X+.0014,.024,h+.0045),0) for s in(-1,1)]
    else:
        for s in(-1,1): K((-X,s*Y-t/2,0),(X,s*Y+t/2,h)); K((s*X-t/2,-Y,0),(s*X+t/2,Y,h))
        K((-X,-Y,0),(X,Y,t))
        for s in(-1,1):
            with yer(m,(0,s*Y,h),0,(s*-U(18,55),0)): K((-X+.004,min(0,s*d*.46),-.002),(X-.004,max(0,s*d*.46),.002),.001)
            with yer(m,(s*X,0,h),0,(0,s*U(25,70))): K((min(0,s*w*.4),-Y+.004,-.002),(max(0,s*w*.4),Y-.004,.002),.001)
        y=-Y+.03
        while y<Y-.03: e=U(.012,.03); q=random.random(); m.K('boyali' if q<.6 else 'kagit',(-X+.02,y,.01),(X-.02,y+e,h*U(.8,1.04)),.0015,(U(-4,4),0,0),random.choice(AK+[(.45,.33,.18)]),1); y+=e+.003
    m.K('kartonr',(X-.035,-Y-.0018,.004),(X-.002,-Y,h-.008),0,None,tuple(c*.82 for c in r),1) # yapistirma dikisi
    if on:
        e=min(w*.42,h*.52,.15); etk(m,(-w*.17+U(-.02,.02),-Y-.0026,h*.47),e,e); b=min(h*.36,.11); bas(m,(w*.27,-Y-.0026,h*.32),b)
        if random.random()<.6: bas(m,(0,Y+.0026,h*.5),min(w,h)*.5,'y',random.choice((3,4,5,7)))
        for s,yn in((-1,'-x'),(1,'x')):
            if random.random()<.7: bas(m,(s*(X+.0026),U(-.05,.05),h*.42),min(d,h)*.42,yn)
def arsivk(m,w,d,h): # kapakli arsiv kutusu: tutma deligi, tasan kapak
    r=random.choice(AK+KR[:2]); X,Y=w/2,d/2; m.K('kartonr',(-X,-Y,0),(X,Y,h-.01),.005,None,r,1); k=tuple(c*U(.86,1.06) for c in r); m.K('kartonr',(-X-.007,-Y-.007,h-.052),(X+.007,Y+.007,h+.003),.005,(U(-.6,.6),U(-.6,.6),0),k,2)
    for s in(-1,1):
        n=[(.042*math.cos(a)*(1 if abs(math.cos(a))<.7 else 1),.014*math.sin(a)) for a in[i*math.pi/7 for i in range(14)]]
        with yer(m,(0,s*Y,h*.70),0,(90,0)): m.F('kartonr',[(x*1.16,y*1.35) for x,y in n],-.0025,.005,0,tuple(c*.7 for c in r)); m.F('siyah_',n,-.0032,.0064,0)
    e=min(w*.52,h*.42); etk(m,(0,-Y-.0022,h*.33),e*1.15,e,random.choice((0,2,0)))
def klasor(m,h=.315,d=.27,w=None,egik=0): # halkali klasor, sirti -y
    w=w or random.choice((.075,.075,.05)); r=random.choice(SR); s=tuple(min(1,c*1.0) for c in r)
    with yer(m,(0,0,0),0,(0,egik)):
        m.K('boyali',(-w/2,-d/2,0),(-w/2+.003,d/2,h),.001,None,s,1); m.K('boyali',(w/2-.003,-d/2,0),(w/2,d/2,h),.001,None,s,1); m.K('boyali',(-w/2,-d/2-.002,0),(w/2,-d/2+.002,h),.0015,None,s,1); m.K('kagit',(-w/2+.005,-d/2+.03,.008),(w/2-(.006 if random.random()<.6 else w*.4),d/2-.012,h-.016),.001,None,None,1)
        etk(m,(0,-d/2-.0026,h*.66),w*.72,h*.34,random.choice((0,1,2))); m.L('krom',(0,-d/2-.0022,h*.17),[(.013,.0012),(.013,0),(.009,-.0012),(.008,0)],12,eks='y'); m.C('siyah_',(0,-d/2-.0018,h*.17),.0085,.001,'y',n=10)
        [m.K('krom',(x-.006,-d/2-.0025,-.0005),(x+.006,-d/2+.01,.006),0) for x in(-w/2+.004,w/2-.004)]
def klasorler(m,x0,x1,y=0):
    x=x0
    while x<x1-.08:
        w=random.choice((.075,.075,.05)); bos=random.random()<.10; eg=U(8,14) if bos else 0
        if bos: x+=.05
        with yer(m,(x+w/2,y+U(-.012,.012),.001)),oge(m,'klasor'): klasor(m,w=w,egik=-eg); m.P((-w/2,-.135,0),(w/2,.135,.315))
        x+=w+.002
def evraklar(m,w=.23,d=.31,n=9): # kenarlari kaymis dosya yigini
    z=0
    for i in range(n):
        h=U(.006,.03); a=U(-7,7); q=random.random(); ox,oy=U(-.012,.012),U(-.012,.012)
        with yer(m,(ox,oy,z),a):
            if q<.55:
                r=random.choice([(.52,.40,.22),(.50,.36,.20),(.20,.28,.36),(.42,.14,.10)]); m.K('boyali',(-w/2,-d/2,0),(w/2,d/2,.0014),0,None,r,1); m.K('kagit',(-w/2+.008,-d/2+.006,.0014),(w/2-.004,d/2-.008,h-.0014),.0008,None,None,1); m.K('boyali',(-w/2,-d/2,h-.0014),(w/2,d/2,h),0,(U(-.7,.7),U(0,1),0),r,1); m.K('boyali',(-w/2+.02,-d/2-.012,h*.4),(-w/2+.09,-d/2+.004,h*.4+.0012),0,None,(.8,.78,.68),1)
            else:
                k=0
                while k<h: e=U(.0035,.008); m.K('kagit',(-w/2+.01,-d/2+.008,k),(w/2-.01,d/2-.008,k+e),.0005,(0,0,U(-2.5,2.5)),None,1); k+=e
                h=k
                if i==n-1: A(m,'evrak',(0,0,h+.0009),w-.02,d-.016,(random.randrange(2),random.randrange(2)),2,2,'z')
        z+=h+.0008
    return z
def makara(m,n=4): # bant makarasi kutulari
    z=0
    for i in range(n):
        ox,oy=U(-.012,.012),U(-.012,.012); m.L(random.choice(('siyah','celik','krem')),(ox,oy,z),[(.02,0),(.132,0),(.135,.002),(.135,.017),(.138,.018),(.138,.026),(.134,.028),(.05,.0275),(.045,.0265)],26); m.K('kagit',(ox-.05,oy-.1385,z+.004),(ox+.05,oy-.12,z+.015),0); z+=.0285
def kasa(m,w=.38,d=.4,h=.22,mal='maviboya'): # plastik kasa: nervur, agiz, kulp
    X,Y=w/2,d/2
    for s in(-1,1): m.K(mal,(-X,s*Y-.003,0),(X,s*Y+.003,h),.001,None,None,1); m.K(mal,(s*X-.003,-Y,0),(s*X+.003,Y,h),.001,None,None,1); m.K(mal,(-X-.01,s*(Y+.003)-.008,h-.022),(X+.01,s*(Y+.003)+.008,h),.003,None,None,1); m.K(mal,(s*(X+.003)-.008,-Y-.01,h-.022),(s*(X+.003)+.008,Y+.01,h),.003,None,None,1)
    m.K(mal,(-X,-Y,0),(X,Y,.006),0)
    for i in range(6): x=-X+.02+i*(w-.04)/5; [m.K(mal,(x-.003,s*Y-.009,.004),(x+.003,s*Y+.009,h-.02),.001,None,None,1) for s in(-1,1)]
    m.K('siyah_',(-.055,-Y-.0045,h*.62),(.055,-Y+.001,h*.78),0); etk(m,(0,-Y-.0095,h*.33),.10,.08,1)
    x=-X+.03
    while x<X-.03: e=U(.014,.035); m.K(random.choice(('boyali','kagit')),(x,-Y+.02,.01),(x+e,Y-.02,h*U(.75,1.15)),.001,(0,U(-5,5),0),random.choice(AK),1); x+=e+.004
RAFZ=(.12,.72,1.32,1.92)
def govde(m): # delikli kosebent ayaklar, kivrik kenarli tablalar, arka capraz
    for a in(-.64,.64):
        for b in(-.25,.25):
            s,t=(1 if a<0 else -1),(1 if b<0 else -1); m.K('raf',(min(a,a+s*.040),b-.0015,0),(max(a,a+s*.040),b+.0015,2.3),.0008,seg=1); m.K('raf',(a-.0015,min(b,b+t*.034),0),(a+.0015,max(b,b+t*.034),2.3),.0008,seg=1); m.K('siyah',(a-.03+s*.012,b-.026+t*.01,0),(a+.03+s*.012,b+.026+t*.01,.006),.001,seg=1)
            for i in range(28): z=.07+i*.08; m.K('siyah_',(a+s*.020-.0045,b-.0022,z),(a+s*.020+.0045,b+.0022,z+.016),0)
    for yy in RAFZ:
        m.K('raf',(-.655,-.262,yy+.030),(.655,.262,yy+.0335),.0008,seg=1)
        for b in(-.262,.262): m.K('raf',(-.655,b-.0015,yy-.012),(.655,b+.0015,yy+.0335),.001,seg=1); m.K('raf',(-.655,b-(0 if b<0 else .014),yy-.012),(.655,b+(.014 if b<0 else 0),yy-.009),0)
        for a in(-.655,.655): m.K('raf',(a-.0015,-.262,yy-.008),(a+.0015,.262,yy+.0335),.0008,seg=1)
        for a in(-.62,.62): m.C('krom',(a,-.2655,yy+.010),.0065,.004,'y',n=6)
        m.K('plastik',(-.5,-.2655,yy+.0005),(.5,-.2632,yy+.0255),.0005,seg=1); [m.K('etiket',(x-.05,-.2662,yy+.0035),(x+.05,-.2654,yy+.0225),0) for x in(-.36,.02,.36)]; m.P((-.66,-.27,yy),(.66,.27,yy+.035))
    for p,q in(((-.62,.256,.16),(.62,.256,1.30)),((.62,.259,.16),(-.62,.259,1.30))): m.T('raf',[p,q],.005,6)
    for a in(-.64,.64): m.T('raf',[(a,-.24,1.36),(a,.24,1.9)],.005,6); [m.P((a-.02,b-.02,0),(a+.02,b+.02,2.3)) for b in(-.25,.25)]
def goz(m,z,plan):
    for i,t in enumerate(plan):
        x=-.43+i*.43
        if t=='-': continue
        if t=='L': # butun gozu klasor
            with yer(m,(0,-.05,z)): klasorler(m,-.6,.6)
            return
        a=U(-5,5); ox=U(-.012,.012); oy=U(-.02,.02)
        with yer(m,(x+ox,oy,z+.0005),a):
            if t in 'KOBP':
                with oge(m,dict(K='koli',O='koli',B='koli',P='kasa')[t]):
                    if t=='K': h=U(.30,.43); w=U(.34,.39); koli(m,w,.42,h)
                    elif t=='O': h=U(.26,.32); w=.36; koli(m,w,.38,h,True)
                    elif t=='B': h=.27; w=.33; arsivk(m,w,.41,h)
                    else: w=.38; kasa(m,mal=random.choice(('maviboya','siyah','yesilboya'))); h=.24
                    m.P((-w/2,-.2,0),(w/2,.2,h))
            elif t=='2': # ust uste iki arsiv kutusu
                with oge(m,'koli'): arsivk(m,.35,.41,.205); m.P((-.175,-.205,0),(.175,.205,.205))
                with yer(m,(U(-.012,.012),0,.209),U(-5,5)),oge(m,'koli'): arsivk(m,.34,.40,.2); m.P((-.17,-.2,0),(.17,.2,.2))
            elif t=='E':
                with oge(m,'evrak'): h=evraklar(m,n=11); m.P((-.12,-.16,0),(.12,.16,h))
            elif t=='e':
                for x_,y_,n in((-.10,0,7),(.11,.02,12)):
                    with yer(m,(x_,y_,0),U(-6,6)),oge(m,'evrak'): h=evraklar(m,.2,.29,n); m.P((-.1,-.145,0),(.1,.145,h))
            elif t=='M':
                for q in range(6):
                    with yer(m,(0,0,q*.0285)),oge(m,'makara'): makara(m,1); m.P((-.135,-.135,0),(.135,.135,.028))
def raf_(n,planlar):
    def f():
        m=Mob(f'arsivraf{n}'); govde(m)
        for z,p in zip(RAFZ,planlar): goz(m,z+.034,p)
    f.__name__=f'arsivraf{n}'; return f
RAF=[raf_(0,('KKB','2O2','LLL','K-B')),raf_(1,('2KP','eBM','KOB','-2-')),raf_(2,('LLL','K2K','BeP','M-K')),raf_(3,('OK2','PB-','2MK','E-K')),raf_(4,('K-B','LLL','e2O','BB-')),raf_(5,('P2K','-Oe','LLL','--M'))]
def koliY(n,ist):
    def f():
        m=Mob(f'koli{n}'); 
        for x,y,z,w,d,h,a,t in ist:
            with yer(m,(x,y,z),a),oge(m,'koli'): (arsivk(m,w,d,h) if t=='B' else koli(m,w,d,h,t=='O')); m.P((-w/2,-d/2,0),(w/2,d/2,h))
    f.__name__=f'koli{n}'; return f
KOL=[koliY(0,[(0,0,0,.5,.5,.38,4,'K')]),koliY(1,[(0,0,0,.42,.42,.34,-6,'K'),(.01,.01,.345,.33,.40,.27,9,'B')]),koliY(2,[(0,0,0,.5,.42,.36,8,'O')])]
def kutuyigini():
    m=Mob('kutuyigini')
    for x,y,z,w,d,h,a,t in((-.35,0,0,.5,.42,.36,4,'K'),(.25,.03,0,.55,.45,.4,-6,'K'),(.12,.03,.407,.5,.4,.30,12,'O'),(-.40,0,.366,.33,.38,.25,-9,'B')):
        with yer(m,(x,y,z),a),oge(m,'koli'): (arsivk(m,w,d,h) if t=='B' else koli(m,w,d,h,t=='O')); m.P((-w/2,-d/2,0),(w/2,d/2,h))
def kagityigini():
    m=Mob('kagityigini')
    for x,y,n in((-.17,-.15,14),(.16,-.16,7),(-.15,.19,9),(.18,.19,18)):
        with yer(m,(x+U(-.02,.02),y,0),U(-12,12)),oge(m,'evrak'): h=evraklar(m,.21,.297,n); m.P((-.105,-.148,0),(.105,.148,h))
    for i in range(7): A(m,'evrak',(U(-.55,.55),U(-.6,.6),.0012+i*.0006),.21,.297,(random.randrange(2),random.randrange(2)),2,2,'z',U(-80,80))
def plandolabi(): # cekmeceli plan dolabi: cerceveli cekmeceler, etiketlik, rulolar, acik pafta, cetvel
    m=Mob('plandolabi'); K=m.K; K('beyaz',(-.7,-.44,.09),(.7,.45,.985),.006); K('siyah',(-.67,-.41,0),(.67,.42,.09),.004); K('beyaz',(-.712,-.462,.985),(.712,.458,1.0),.004); K('siyah_',(-.685,-.4415,.12),(.685,-.4395,.978),0)
    for i in range(8):
        z=.125+i*.107; o=(.0,.0,.03,0,0,.0,.012,0)[i]; K('beyaz',(-.68,-.462-o,z),(.68,-.44,z+.1),.004,seg=2); [K('beyaz',(-.655,-.4645-o,q),(.655,-.4605-o,q+.004),.001,seg=1) for q in(z+.008,z+.088)]
        for x in(-.42,.42): m.T('krom',[(x-.06,-.462-o,z+.045),(x-.06,-.490-o,z+.040),(x+.06,-.490-o,z+.040),(x+.06,-.462-o,z+.045)],.0045,8,yay=.012); [m.C('krom',(x+q,-.4655-o,z+.045),.009,.004,'y',n=10) for q in(-.06,.06)]
        K('krom',(-.075,-.4665-o,z+.026),(.075,-.4625-o,z+.074),.0012,seg=1); K('etiket',(-.068,-.4672-o,z+.031),(.068,-.4664-o,z+.069),0); [K('siyah_',(-.055,-.4678-o,z+q),(-.055+U(.05,.1),-.4671-o,z+q+.004),0) for q in(.056,.046,.037)]
        m.C('krom',(.6,-.4645-o,z+.05),.010,.004,'y',n=14); K('siyah_',(.5988,-.4662-o,z+.044),(.6012,-.4642-o,z+.056),0)
    # acik pafta: kenarlari kivrik
    bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); bm.loops.layers.color.new('Renk'); G=[[bm.verts.new((-.36+i*.06,-.26+j*.065,0.0065+.050*max(0,abs(i-6)/6-.74)**1.3*4+.004*math.sin(i*1.1+j))) for i in range(13)] for j in range(9)]
    for j in range(8):
        for i in range(12):
            f=bm.faces.new((G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]))
            for l,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[u].uv=(a/12,b/8)
    h_=oge(m,'evrak'); h_.__enter__(); m.P((-.10,-.36,1.0),(.64,.16,1.03)); m.ekle('harita',bm,uv=False,M=Matrix.Translation((.27,-.10,1.0))@Matrix.Rotation(math.radians(7),4,'Z')); K('krom',(.02,-.30,1.0125),(.60,-.265,1.015),.001,(0,0,11),seg=1); m.C('kirmiziboya',(.18,-.16,1.016),.004,.15,'x',n=8); m.C('ahsap',(.33,-.16,1.016),.004,.015,'x',r2=.001,n=8); h_.__exit__()
    def rulo(p,a,L,R,mal,tur=2.6,lastik=1): # gercek sarim: ince kagit spirali
        h_=oge(m,'rulo'); h_.__enter__(); m.P((p[0],p[1]-R-abs(math.sin(math.radians(a)))*L*.5,p[2]),(p[0]+L,p[1]+R+abs(math.sin(math.radians(a)))*L*.5,p[2]+2*R)); n=int(tur*22); q=[]
        for i in range(n+1): t=i/n; an=t*tur*2*math.pi; r=R*(.52+.48*t)+(.004 if i>n-3 else 0); q.append((r*math.cos(an),r*math.sin(an)))
        bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); bm.loops.layers.color.new('Renk'); k=.0009; H=[]
        for x in(0,L):
            D=[]
            for i,(c,s) in enumerate(q): l=math.hypot(c,s) or 1; e=(0 if x==0 else 0)+.004*math.sin(i*.21)*(1 if x else -1); D.append((bm.verts.new((x+e,c,s)),bm.verts.new((x+e,c*(1-k/l*2),s*(1-k/l*2)))))
            H.append(D)
        def Y(v,uv):
            f=bm.faces.new(v)
            for l,z in zip(f.loops,uv): l[u].uv=z
        for i in range(n):
            a_,b_=i/n*tur*.5,(i+1)/n*tur*.5; Y((H[0][i][0],H[0][i+1][0],H[1][i+1][0],H[1][i][0]),((0,a_),(0,b_),(1,b_),(1,a_))); Y((H[0][i][1],H[1][i][1],H[1][i+1][1],H[0][i+1][1]),((0,a_),(1,a_),(1,b_),(0,b_)))
            for e in(0,1): Y((H[e][i][0],H[e][i][1],H[e][i+1][1],H[e][i+1][0]) if e==0 else (H[e][i][0],H[e][i+1][0],H[e][i+1][1],H[e][i][1]),((.02,a_),(.03,a_),(.03,b_),(.02,b_)))
        Y((H[0][n][0],H[0][n][1],H[1][n][1],H[1][n][0]),((0,0),(0,.01),(1,.01),(1,0)))
        M=Matrix.Translation(Vector(p)+Vector((0,0,R)))@Matrix.Rotation(math.radians(a),4,'Z')@Matrix.Rotation(U(0,6.2),4,'X'); m.ekle(mal,bm,uv=False,M=M)
        for t in((.22,.78) if lastik else ()):
            with yer(m,(0,0,0)): m.M=m.M@Matrix.Translation(Vector(p)+Vector((0,0,R)))@Matrix.Rotation(math.radians(a),4,'Z'); m.L('kirmiziboya' if lastik==1 else 'kagit',(L*t,0,0),[(R+.0002,0),(R+.0024,.001),(R+.0024,.004),(R+.0002,.005)],22,eks='x')
        h_.__exit__()
    P=[(.034,'harita',1),(.026,'kagit',2),(.038,'harita',2),(.024,'kagit',1),(.031,'harita',0),(.036,'kagit',1),(.028,'harita',1)]; y=-.36
    for i,(R,mal,l) in enumerate(P): y+=R; rulo((-.66+U(0,.05),y,1.0),U(-3.5,3.5),U(.46,.60),R,mal,U(2.2,3.4),l); y+=R+.012
    rulo((-.60,-.26,1.062),8,.54,.027,'harita',2.4,1)
    # karton plan tupu, plastik kapakli, askili
    h_=oge(m,'rulo'); h_.__enter__(); m.P((-.62,.2,1.0),(.21,.36,1.09)); m.M=Matrix.Translation((-.62,.30,1.045))@Matrix.Rotation(math.radians(-4),4,'Z'); m.C('kartonr',(0,0,0),.045,.82,'x',n=26,renk=(.40,.29,.18)); [m.L('siyah',(x,0,0),[(.02,0),(.044,0),(.0475,.003),(.0475,.022),(.0455,.024)] if x<.1 else [(.0455,0),(.0475,.002),(.0475,.021),(.044,.024),(.02,.024)],26,eks='x') for x in(-.004,.80)]; A(m,'kolietiket',(.4,-.0461,.004),.16,.055,(0,1),4,4); m.M=Matrix.Identity(4); h_.__exit__()
    m.P((-.7,-.45,0),(.7,.45,1.0))
def arsivaraba(): # evrak tasima arabasi
    m=Mob('arsivaraba'); T=m.T
    for z in(.18,.62): m.K('raf',(-.42,-.25,z),(.42,.25,z+.004),.001,seg=1); [m.K('raf',(-.42,s*.25-.002,z),(.42,s*.25+.002,z+.035),.001,seg=1) for s in(-1,1)]
    for x in(-.42,.42): T('krom',[(x,-.24,.10),(x,-.24,.98 if x<0 else .78),(x,.24,.98 if x<0 else .78),(x,.24,.10)],.012,10,yay=.05)
    for x in(-.4,.4):
        for y in(-.23,.23): m.C('siyah',(x,y-.014,.055),.053,.028,'y',n=18,pah=.006); m.C('krom',(x,y-.019,.055),.018,.038,'y',n=10); [m.K('krom',(x-.018,y+s*.018-.002,.05),(x+.018,y+s*.018+.002,.125),.001,seg=1) for s in(-1,1)]
    with yer(m,(0,0,.185)): klasorler(m,-.39,.34)
    with yer(m,(-.24,0,.625),6),oge(m,'evrak'): h=evraklar(m,n=13); m.P((-.12,-.16,0),(.12,.16,h))
    with yer(m,(.17,0,.625),-8),oge(m,'koli'): arsivk(m,.33,.40,.26); m.P((-.165,-.2,0),(.165,.2,.26))
    m.P((-.44,-.27,0),(.44,.27,.19)); m.P((-.44,-.27,.6),(.44,.27,.64)); [m.P((x-.015,-.25,.1),(x+.015,.25,.9)) for x in(-.42,.42)]
def paletkoli(): # ahsap palet ustunde koliler, plastik serit
    m=Mob('paletkoli')
    for y in(-.4,0,.4): m.K('ahsap',(-.6,y-.05,0),(.6,y+.05,.022),.002,seg=1); [m.K('ahsap',(x-.07,y-.05,.022),(x+.07,y+.05,.1),.002,seg=1) for x in(-.52,0,.52)]
    for i in range(7): x=-.55+i*.183; m.K('ahsap',(x-.05,-.45,.1),(x+.05,.45,.122),.003,seg=1); [m.C('siyah',(x+U(-.02,.02),y,.1215),.004,.0015,n=6) for y in(-.4,0,.4)]
    for k,(x,y,z,w,d,h,t) in enumerate(((-.29,-.21,0,.55,.40,.40,'K'),(.29,-.21,0,.55,.40,.40,'K'),(-.29,.21,0,.55,.40,.40,'K'),(.29,.21,0,.55,.40,.40,'K'),(-.28,-.19,.405,.52,.40,.34,'K'),(.27,.17,.405,.52,.42,.34,'K'),(-.27,.21,.405,.50,.38,.30,'O'))):
        with yer(m,(x,y,.123+z),U(-2.5,2.5)),oge(m,'koli'): koli(m,w,d,h,t=='O'); m.P((-w/2,-d/2,0),(w/2,d/2,h))
    [m.K('sari',(x-.007,-.417,.12),(x+.007,-.4135,.525),0) for x in(-.4,.4)]; m.P((-.6,-.45,0),(.6,.45,.122))
def dokuntu(): # devrilmis kutu ve sacilmis evrak
    m=Mob('dokuntu')
    with yer(m,(-.35,.1,.17),25,(-90,0)),oge(m,'koli'): m.M=m.M@Matrix.Translation((0,0,-.15)); koli(m,.36,.33,.28,True); m.P((-.18,-.165,0),(.18,.165,.28))
    for i in range(26): r=U(.1,1.0); a=U(-1.5,.5); A(m,'evrak',(-.2+r*math.cos(a),-.1+r*math.sin(a)*.8,.0012+i*.0005),.21,.297,(random.randrange(2),random.randrange(2)),2,2,'z',U(-90,90))
    for x,y,a in((.25,-.35,30),(.5,-.05,-50),(.05,-.62,80)):
        with yer(m,(x,y,.015),a),oge(m,'evrak'): m.P((-.12,-.16,0),(.12,.16,.02)); m.K('boyali',(-.12,-.16,0),(.12,.16,.0015),0,None,(.5,.38,.2),1); m.K('kagit',(-.11,-.15,.002),(.11,.15,.012),.001,(0,0,4),None,1); m.K('boyali',(-.12,-.16,.012),(.12,.16,.0135),0,(0,-3,2),(.5,.38,.2),1)
    with yer(m,(.62,-.45,.026),70,(0,90)),oge(m,'klasor'): m.M=m.M@Matrix.Translation((0,0,-.15)); klasor(m,w=.05); m.P((-.025,-.135,0),(.025,.135,.315))
def mikrofilm(): # mikrofilm okuyucu
    m=Mob('mikrofilm'); K=m.K; K('krem',(-.24,-.28,0),(.24,.26,.09),.014); K('krem',(-.24,.02,.09),(.24,.26,.62),.02); K('krem',(-.25,-.14,.30),(.25,.24,.66),.02); K('siyah_',(-.215,-.1425,.335),(.215,-.139,.625),.004); m.R('evrakisik',(0,-.1435,.48),.40,.26)
    m.C('siyah',(-.13,-.16,.09),.05,.02,n=24,pah=.004); m.C('siyah',(.13,-.16,.09),.05,.02,n=24,pah=.004); [m.C('krom',(x,-.16,.11),.012,.02,n=12) for x in(-.13,.13)]; K('siyah',(-.06,-.21,.09),(.06,-.11,.135),.006); m.C('krom',(0,-.16,.135),.03,.06,n=18,pah=.004)
    for i in range(3): m.C('siyah',(.12+i*.04,-.265,.09),.012,.014,n=14,pah=.002)
    m.K('led_y',(-.2,-.268,.0905),(-.19,-.258,.094),0); m.P((-.25,-.28,0),(.25,.26,.66))
def kapikol(s): # kabza: yuvarlatilmis uzun ayna, vidalar, silindir, kivrik kol. -y disari, kol -x*s yonunde
    def f():
        m=Mob('kapikol'+('A' if s>0 else 'B')); o=lambda w,h,n=7:[(sx*(w-.012+.012*math.cos(a)),sz*(h-.012+.012*math.sin(a))) for sx,sz,b in((1,1,0),(-1,1,1),(-1,-1,2),(1,-1,3)) for a in [(i/(n-1)*math.pi/2 if b%2==0 else math.pi/2-i/(n-1)*math.pi/2) for i in range(n)]]
        X=Matrix.Rotation(math.pi/2,4,'X'); m.M=X; m.F('krom',o(.022,.112),0,.007,.0022); m.F('krom',o(.018,.108),.007,.0012,.0006); m.M=Matrix.Identity(4)
        for z in(-.094,.094): m.C('krom',(0,-.0105,z),.0048,.0025,'y',n=14,pah=.0008); m.K('siyah_',(-.0036,-.0110,z-.0006),(.0036,-.0102,z+.0006),0,(0,35,0))
        m.L('krom',(0,-.034,.03),[(.0105,0),(.0105,.018),(.0135,.0235),(.0165,.026)],22,eks='y'); m.T('krom',[(0,-.012,.03),(0,-.047,.03),(-s*.095,-.049,.03),(-s*.122,-.048,.028),(-s*.124,-.024,.028)],.0095,16,yay=.018); m.S('krom',(-s*.124,-.024,.028),.0095,n=16)
        m.C('pirinc',(0,-.0115,-.036),.0085,.004,'y',n=20,pah=.0008); m.K('pirinc',(-.005,-.0115,-.062),(.005,-.0075,-.038),.002); m.K('siyah_',(-.0011,-.0121,-.041),(.0011,-.011,-.031),0); m.C('siyah_',(0,-.0121,-.0335),.0021,.001,'y',n=8)
    f.__name__='kapikol'+('A' if s>0 else 'B'); return f
def kapicek(): # celik kapi cekme kolu
    m=Mob('kapicek'); [m.C('krom',(0,-.008,z),.022,.008,'y',n=24,pah=.002) for z in(-.17,.17)]; m.T('krom',[(0,-.004,-.17),(0,-.062,-.17),(0,-.062,.17),(0,-.004,.17)],.0115,16,yay=.028)
    m.K('celik',(-.035,-.004,-.33),(.035,0,-.23),.0015); m.C('pirinc',(0,-.007,-.28),.011,.005,'y',n=20,pah=.001); m.K('siyah_',(-.001,-.0076,-.286),(.001,-.0066,-.274),0); [m.C('krom',(x,-.006,z),.004,.003,'y',n=10) for x in(-.027,.027) for z in(-.32,-.24)]
def mentese():
    m=Mob('mentese'); [m.C('krom',(0,-.007,-.05+i*.0205),.007,.0195,n=14,pah=.0008) for i in range(5)]; m.S('krom',(0,-.007,.054),.0075,(1,1,.8),12); m.S('krom',(0,-.007,-.052),.0075,(1,1,.8),12); m.K('krom',(0,-.0025,-.05),(.032,0,.052),.0008,seg=1); [m.C('siyah',(x,-.0035,z),.0036,.0015,'y',n=8) for x,z in((.013,-.036),(.024,-.013),(.013,.013),(.024,.037))]
def kapitekme(): # 1 m genis alt tekme levhasi (oyunda x olceklenir)
    m=Mob('kapitekme'); m.K('celik',(-.5,-.0022,0),(.5,0,.20),.0009,seg=1); [m.C('krom',(x,-.0036,z),.0042,.0016,'y',n=10) for x in(-.485,-.24,0,.24,.485) for z in(.013,.187)]
def pala(): # kokeni kabza ortasi, agiz -y tarafi, uc +z
    m=Mob('pala'); t=.0026; bm=bmesh.new(); N=22; S=[]
    for i in range(N+1): # sirt kalin, agiz ince; one dogru genisleyen, ucu kesik kivrimli bicak
        k=i/N; z=.082+.47*k; sirt=.018+.006*math.sin(k*2.2)-.034*max(0,(k-.78)/.22)**1.7; ag=-.022-.034*math.sin(min(1,k*1.18)*math.pi*.5)**2+.026*max(0,(k-.88)/.12)**2; o=sirt+(ag-sirt)*.62; S.append([bm.verts.new(q) for q in((t,sirt,z),(t,o,z),(.0003,ag,z),(-.0003,ag,z),(-t,o,z),(-t,sirt,z))])
    for a,b in zip(S,S[1:]):
        for j in range(6): bm.faces.new((a[j],a[(j+1)%6],b[(j+1)%6],b[j]))
    bm.faces.new(S[0][::-1]); bm.faces.new(S[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); m.ekle('bicak',bm,yumusak=False)
    m.K('siyah_',(-.0029,-.004,.13),(.0029,.004,.36),0); [m.K('kandoku',(s*.0030-.0002,-.036,z),(s*.0030+.0002,-.012+U(-.01,.012),z+U(.02,.06)),0,(U(-9,9),0,0)) for s in(-1,1) for z in(.36,.40,.44,.31)]
    m.K('siyah',(-.0085,-.034,.068),(.0085,.030,.080),.003); o=[(-.017,-.068),(-.014,-.03),(-.0165,.0),(-.015,.035),(-.018,.066)]
    m.L('plastik',(0,0,0),[(.012,-.072),(.0165,-.070),(.0175,-.055),(.0140,-.030),(.0155,0),(.0140,.030),(.0160,.060),(.0145,.069)],14); [m.L('kumas',(0,0,-.058+i*.0118),[(.0150,0),(.0172,.002),(.0172,.0088),(.0150,.0112)],12) for i in range(10)]; m.L('siyah',(0,0,-.082),[(.006,0),(.016,.003),(.018,.010),(.014,.014)],14); m.T('kumas',[(0,.008,-.078),(.012,.018,-.12),(.004,.026,-.17)],.0028,6)
def sunucudolap2(): # kapaksiz sunucu dolabi: bicak sunucular, kablo demetleri
    m=Mob('sunucudolap2'); K=m.K; [K('siyah',(x-.02,y-.02,0),(x+.02,y+.02,2.1),.003,seg=1) for x in(-.38,.38) for y in(-.48,.48)]; K('siyah',(-.4,-.5,2.06),(.4,.5,2.1),.006); K('siyah',(-.4,-.5,0),(.4,.5,.06),.006); [K('siyah',(s*.398-.002,-.47,.06),(s*.398+.002,.47,2.06),0) for s in(-1,1)]; K('siyah',(-.38,.47,.06),(.38,.474,2.06),0); [K('celik',(x-.012,-.478,.07),(x+.012,-.472,2.05),0) for x in(-.33,.33)]
    z=.1
    while z<1.95:
        t=random.choice((1,1,2,4,0)); h=max(1,t)*.0445
        if t==0: z+=.05; continue
        mal=random.choice(('siyah','celik','siyah')); K(mal,(-.315,-.485,z),(.315,.35,z+h-.003),.002,seg=1); [K('krom',(s*.300-.006,-.505,z+.006),(s*.300+.006,-.484,z+h-.009),.002,seg=1) for s in(-1,1)]
        if t==4: [K('plastik',(-.28+i*.056,-.489,z+.008),(-.23+i*.056,-.484,z+h-.012),.002,seg=1) or K('led_y' if random.random()<.8 else 'led_k',(-.262+i*.056,-.4905,z+h-.026),(-.254+i*.056,-.488,z+h-.022),0) for i in range(10)]
        elif t==2: [K('siyah_',(-.27+i*.092,-.4875,z+.008+j*.038),(-.185+i*.092,-.484,z+.040+j*.038),.001,seg=1) or K('led_m',(-.262+i*.092,-.4885,z+.013+j*.038),(-.256+i*.092,-.487,z+.017+j*.038),0) for i in range(6) for j in range(2)]
        else:
            [K('siyah_',(-.26+i*.024,-.4870,z+.012),(-.243+i*.024,-.484,z+.028),0) for i in range(18)]; [K('led_y' if random.random()<.7 else 'led_m',(-.256+i*.024,-.4875,z+.031),(-.249+i*.024,-.486,z+.034),0) for i in range(18) if random.random()<.7]
            if random.random()<.55:
                r=random.choice((('maviboya'),('sari'),('kirmiziboya'),('plastik')))
                for i in range(random.randint(4,8)): x=-.25+i*.048; m.T(r,[(x,-.487,z+.02),(x,-.525,z+.012),(x*.5+.27,-.545,z-U(.03,.10)),(.345,-.50,z-U(.12,.24))],.0032,5,yay=.03)
        z+=h
    for k in range(5): m.T(random.choice(('plastik','maviboya','sari')),[(.345+k*.004,-.495-k*.006,1.98),(.347,-.50-k*.006,1.0+U(-.1,.1)),(.343+k*.004,-.495-k*.006,.08)],.0045,6,yay=.1)
    m.P((-.4,-.5,0),(.4,.5,2.1))
L=RAF+KOL+[kutuyigini,kagityigini,plandolabi,arsivaraba,paletkoli,dokuntu,mikrofilm,kapikol(1),kapikol(-1),kapicek,mentese,kapitekme,pala,sunucudolap2]
