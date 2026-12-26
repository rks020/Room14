from arac import *
import sys,k6,k11; sys.path.insert(0,KOK+'/blender/karakter'); from kabuk import *
# KOSUCU maske bicimleri (govde basina 2), AGIR asker kasklari ve KALKAN cesitleri. Kokenleri eski parcalarla ayni: modelin kokeni
def al(n): # govde -> yalniz agi birakir, okunduktan sonra silinir
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{KOK}/oyun/karakter/'+(f'asker_{n}' if n else 'operator')+'.glb'); y=[q for q in bpy.data.objects if q not in a]; o=next(q for q in y if q.type=='MESH' and q.vertex_groups); return o,y
def sil(y): [bpy.data.objects.remove(o) for o in y]; [bpy.data.materials.remove(m) for m in list(bpy.data.materials) if m.name.split('.')[0] in('face','eyes','helmet','uniform','pouch','boots','gloves','mask','night_vis_goggles') or m.name.startswith('lambert')]
UST={1:1.716,2:1.704,3:1.744}
def yuzkab(n):
    o,y=al(n); b=bvh(o,lambda t,k,c:'Clavicle' not in k and 'Spine' not in k and c.y<.03 and ((t=='face' and c.z<UST[n]+.03) or (t=='helmet' and c.z<1.668) or (t=='pouch' and c.y<-.075 and c.z<1.66))); sil(y); K=Kabuk(b,(0,-.012,0),'sil',(-.17,.17),(1.545,1.77),h=.005,yum=2)
    if n==2: K.R=K.R+.013*np.clip((np.linspace(*K.w,K.m+1)-1.640)/.028,0,1)[None]*np.cos(np.clip(np.linspace(*K.u,K.n+1)/.1,-1.5,1.5))[:,None] # ust yari one: siper gozleri ortmesin
    return K
def dis(n,g=1.0,cene=1.562): T=UST[n]; return kose([(s*u*g,z) for s in(1,) for u,z in((.0,T+.002),(.045,T),(.078,T-.012),(.100,1.688),(.098,1.655),(.082,1.615),(.055,1.580),(.026,cene+.003),(0,cene))]+[(-u*g,z) for u,z in((.026,cene+.003),(.055,1.580),(.082,1.615),(.098,1.655),(.100,1.688),(.078,T-.012),(.045,T))],(0,1.65))
def nokta_(m,K,c,r=.0036,mal='siyah_',o=.0048): m.ekle(mal,K.yama(elips(c,r,r),ofs=o,h=r*.9,kal=0))
def goz(m,K,D,led=True,ofs=.004):
    for d in D: x=elips(d.c,.030,.022) ; m.ekle('siyah_',K.yama(x,ofs=ofs-.0035,h=.006,kal=0))
    if led: [m.S('led_k',K.p(*d.c,ofs-.0015),.0062,n=12) for d in D]
def kayis(m,n):
    if n!=3: return
    P=k11.nokta(3); V=[Vector((x,y)) for b,t,(x,y,z) in P if t=='face' and 1.712<z<1.745 and y>-.10 and abs(x)<.086]; N=26; H=[]; bm=bmesh.new()
    for i in range(N+1):
        a=math.radians(-28+236*i/N); q=Vector((math.cos(a),math.sin(a))); r=max((v-Vector((0,-.01))).dot(q) for v in V)+(.0045 if 1<i<N-1 else .009); H.append([bm.verts.new((q.x*(r+e),-.01+q.y*(r+e),z)) for e,z in((-.004,1.714),(.0018,1.714),(.0018,1.730),(-.004,1.730))])
    for a,b in zip(H,H[1:]):
        for k in range(4): bm.faces.new((a[k],a[(k+1)%4],b[(k+1)%4],b[k]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); m.ekle('siyah_',bm,0)
G=lambda n:{1:1.690,2:1.674,3:1.688}[n] # 2: kask siperi goz hizasini orter, gozler asagida
def hokey(m,n): # hokey: yuvarlak goz, delik dizileri, kirmizi oklar
    K=yuzkab(n); ku=lambda u,w:.004*math.exp(-(u/.02)**2-((w-1.655)/.03)**2); D=[elips(K.uw(s*.034,G(n)),.0185,.0125,2.4,s*-8) for s in(-1,1)]; m.ekle('maskebeyaz',K.yama(dis(n),D,.006,kub=ku)); goz(m,K,D,ofs=.006); o=.0068
    for r,(z,U) in enumerate(((1.640,(.048,.062)),(1.626,(.040,.055,.070)),(1.612,(.012,.030,.048)),(1.598,(.0,.020,.040)),(1.584,(.010,.030)))): [nokta_(m,K,(s*u,z),o=o+ku(s*u,z)) for u in U for s in((-1,1) if u else (1,))]
    T=UST[n]; b=lambda V,s=1:m.ekle('kirmiziboya',K.yama(kose([(s*u,z) for u,z in V]),ofs=o,h=.0026,kal=0,kub=ku)); b([(-.012,T-.004),(.012,T-.004),(0,G(n)-.008)]); [b([(.095,1.672),(.092,1.655),(.052,1.662)],s) for s in(-1,1)]; kayis(m,n)
def kafatasi(m,n): # kuru kafa: cekik goz cukuru, burun boslugu, dis dizisi
    K=yuzkab(n); g_=lambda u,w,a,b,c,d:math.exp(-((u-a)/c)**2-((w-b)/d)**2); ku=lambda u,w:sum(.006*g_(u,w,s*.062,1.660,.022,.012)+.006*g_(u,w,s*.034,1.712,.026,.007)-.003*g_(u,w,s*.066,1.622,.018,.016) for s in(-1,1))+.004*g_(u,w,0,1.585,.03,.012)
    D=[kose([(s*u,w) for u,w in((.012,G(n)-.006),(.020,G(n)+.008),(.052,G(n)+.014),(.058,G(n)-.002),(.040,G(n)-.015),(.020,G(n)-.014))]) for s in(-1,1)]+[kose([(0,1.668),(.012,1.645),(.005,1.642),(0,1.647),(-.005,1.642),(-.012,1.645)],(0,1.652))]
    m.ekle('maskebeyaz',K.yama(dis(n,.98),D,.006,h=.005,kub=ku)); goz(m,K,[elips(K.uw(s*.034,G(n)),1,1) for s in(-1,1)],ofs=.006); m.ekle('siyah_',K.yama(elips((0,1.655),.016,.016),ofs=.003,h=.006,kal=0))
    m.ekle('siyah_',K.yama(elips((0,1.610),.050,.0165,3.2),ofs=.0068,h=.006,kal=0,kub=ku))
    for i in range(-4,5):
        for z,h_ in((1.6172,.0062),(1.6032,.0056)): u=i*.0104; k_=1-.35*(abs(i)/4)**2; m.ekle('maskebeyaz',K.yama(elips((u,z-(.002 if z>1.61 else -.002)*(abs(i)/4)**2),.0044,h_*k_,4),ofs=.0086,h=.0034,kal=.002,kub=ku))
    for V in([(.004,UST[n]-.002),(.010,1.722 if n==3 else 1.700),(.006,1.712 if n==3 else 1.694)],): pass
    kayis(m,n)
def yarik(m,n): # duz kabuk: tek isikli yarik, yari siyah, celik cizik
    K=yuzkab(n); Y_=elips((0,G(n)),.066,.0075,6); ku=lambda u,w:.007*math.exp(-(u/.012)**2)*min(1,max(0,(1.700-w)/.03)); m.ekle('maskebeyaz',K.yama(dis(n,1.04,1.558),[Y_],.0065,kub=ku)); m.ekle('siyah_',K.yama(elips((0,G(n)),.074,.015,5),ofs=.002,kal=0)); m.ekle('led_k',K.yama(elips((0,G(n)),.060,.0022,6),ofs=.0045,h=.004,kal=0))
    T=UST[n]; m.ekle('siyah',K.yama(kose([(0,T+.001),(.044,T-.001),(.079,T-.013),(.102,1.688),(.100,1.655),(.083,1.616),(.056,1.582),(.026,1.563),(0,1.560)],(.045,1.640)),[Y_],.0072,kal=0,kub=ku)); [m.ekle('siyah_',K.yama(elips((s*.030,z),.012,.0014,3,s*-24),ofs=.0078,h=.003,kal=0,kub=ku)) for s in(-1,1) for z in(1.618,1.608,1.598)]
    m.ekle('celik',K.yama(kose([(-.070,1.668),(-.066,1.670),(-.030,1.622),(-.032,1.620)]),ofs=.0072,h=.004,kal=0,kub=ku)); kayis(m,n)
def kaynak(m,n): # percinli celik levha: dar cam pencere, dikey havalandirma
    K=yuzkab(n); K.R=np.maximum(K.R,.100+.018*np.cos(np.linspace(K.u[0],K.u[1],K.n+1)/.1)[:,None]); ku=lambda u,w:.012*max(0,1-abs(u)/.035); W=elips((0,G(n)),.052,.0135,8); D=dis(n,1.04,1.560); m.ekle('celik',K.yama(D,[W],.006,kub=ku)); m.ekle('siyah_',K.yama(elips((0,G(n)),.060,.021,6),ofs=.002,kal=0,kub=ku))
    m.ekle('siyah',K.yama(elips((0,G(n)),.060,.0205,8),[W],.010,h=.004,kub=ku,kal=.004)); [m.S('led_k',K.p(s*.030,G(n),.0065+ku(.03,0)),.0055,n=12) for s in(-1,1)]; [m.ekle('siyah_',K.yama(elips((u,1.612),.0026,.0165,4),ofs=.0068,h=.003,kal=0,kub=ku)) for u in(-.036,-.024,-.012,.012,.024,.036)]
    T=UST[n]
    for u,z in((.066,T-.018),(.090,1.688),(.088,1.655),(.074,1.620),(.052,1.590),(.020,1.572)):
        for s in(-1,1): q=K.p(s*u,z,.0065+ku(u,z)); m.S('celik',q,.0042,(1,1,1),10)
    m.ekle('kirmiziboya',K.yama(kose([(.062,1.640),(.070,1.644),(.086,1.660),(.078,1.664)]),ofs=.0068,h=.004,kal=0,kub=ku)); kayis(m,n)
def _m(ad,f,n):
    def q(): f(Mob(ad),n)
    q.__name__=ad; return q
MASKE=[_m('maske_1',kaynak,1),_m('maske_1b',hokey,1),_m('maske_2',kafatasi,2),_m('maske_2b',yarik,2),_m('maske_3',hokey,3),_m('maske_3b',kafatasi,3)]
# --- agir asker kasklari (operator)
_K=None
def opkab():
    global _K
    if _K is None: o,y=al(0); b=bvh(o,lambda t,k,c:k=='Head' and t in('helmet','face','mask','eyes')); sil(y); _K=Kabuk(b,(0,-.022,1.722),'kur',(-math.pi*.1,math.pi*.1),(-.092,.1535),h=.0085,yum=2); q=(_K.R[0]+_K.R[-1])/2; _K.R[0]=_K.R[-1]=q; _K.R[:,-3:]=_K.R[:,-3:].mean()
    return _K
E=lambda z,y=.15:math.atan2(z-1.722,y)*.1 # on yuzde yukseklik -> w
def percin(m,K,L,o,r=.0052): [m.S('celik',K.p(u,w,o),r,n=10) for u,w in L]
def govde(m,D,o=.018,ense=True,kub=None):
    K=opkab(); m.ekle('zirh',K.yama(None,D,o,h=.0115,kal=.008,kapali=True,kub=kub)); m.C('zirh2',tuple(K.p(0,.1535,o-.004)),.016,.010,'z',n=16,pah=.003); return K
def kask2(): # tek parca egri siyah vizor, cene kepcesi
    m=Mob('zirh_kask_2'); V=elips((0,E(1.745)),.098,.034,3.2); K=govde(m,[V]); m.ekle('siyah_',K.yama(elips((0,E(1.745)),.108,.043,3.2),ofs=.013,h=.009,kal=0)); m.ekle('zirh2',K.yama(elips((0,E(1.745)),.110,.045,3.2),[V],.026,h=.007,kal=.010))
    m.ekle('zirh2',K.yama(kose([(-.125,-.045),(-.10,-.030),(.10,-.030),(.125,-.045),(.115,-.085),(.05,-.0915),(-.05,-.0915),(-.115,-.085)]),ofs=.027,h=.009,kal=.010)); [m.ekle('siyah_',K.yama(elips((u,-.060),.005,.012,4),ofs=.0285,h=.004,kal=0)) for u in(-.036,-.018,0,.018,.036)]; m.ekle('led_k',K.yama(elips((0,E(1.752)),.060,.0016,6),ofs=.0145,h=.005,kal=0)); percin(m,K,[(s*u,w) for s in(-1,1) for u,w in((.118,.012),(.118,-.022),(.065,.052))],.026)
def kask3(): # dar yarikli kule kask: duz on levha, percin sirasi, tepe sirti
    m=Mob('zirh_kask_3'); Y_=elips((0,E(1.748)),.070,.0065,7); K=govde(m,[elips((0,E(1.74)),.082,.030,4)]); ku=lambda u,w:.016*max(0,1-(abs(u)/.10)**2); L=kose([(-.105,.040),(.105,.040),(.120,.0),(.100,-.066),(.05,-.0915),(-.05,-.0915),(-.100,-.066),(-.120,.0)],(0,-.01)); m.ekle('zirh2',K.yama(L,[Y_],.026,h=.0075,kal=.012,kub=ku)); m.ekle('siyah_',K.yama(elips((0,E(1.748)),.080,.016,6),ofs=.022,kal=0,kub=ku)); m.ekle('led_k',K.yama(elips((0,E(1.748)),.060,.0020,6),ofs=.0245,h=.004,kal=0,kub=ku))
    for s in(-1,1): percin(m,K,[(s*.098,.028),(s*.108,.004),(s*.100,-.028),(s*.088,-.058)],.030+.004); [m.ekle('siyah_',K.yama(elips((s*(.028+i*.014),-.048),.0036,.014,4,s*-10),ofs=.0275,h=.004,kal=0,kub=ku)) for i in range(4)]
    m.ekle('zirh2',K.yama(kose([(-.012,.050),(.012,.050),(.020,.150),(-.020,.150)]),ofs=.030,h=.008,kal=.012))
def kask4(): # solunum: iki iri yuvarlak cam, yan suzgecler, hortum
    m=Mob('zirh_kask_4'); D=[elips((s*.036,E(1.748)),.026,.021) for s in(-1,1)]; K=govde(m,D); m.ekle('zirh2',K.yama(kose([(-.078,.030),(0,.036),(.078,.030),(.092,-.01),(.075,-.070),(.03,-.0915),(-.03,-.0915),(-.075,-.070),(-.092,-.01)],(0,-.02)),D,.026,h=.007,kal=.010))
    for s in(-1,1):
        c=(s*.036,E(1.748)); m.ekle('siyah_',K.yama(elips(c,.029,.024),ofs=.016,h=.006,kal=0)); m.ekle('celik',K.yama(elips(c,.032,.0265),[elips(c,.024,.0195)],.032,h=.0042,kal=.010)); m.ekle('led_k',K.yama(elips((c[0],c[1]-.0),.0075,.006),ofs=.0175,h=.0035,kal=0)); q=K.p(s*.052,-.058,.030); m.C('siyah',(q.x,q.y+.02,q.z),.030,-.055,'y',n=20,pah=.004); m.C('celik',(q.x,q.y-.034,q.z),.024,-.006,'y',n=20,pah=.002); [m.C('siyah_',(q.x+a,q.y-.0395,q.z+b),.0045,-.002,'y',n=8) for a,b in((0,0),(.012,0),(-.012,0),(0,.012),(0,-.012))]
    m.T('siyah',[tuple(K.p(.085,-.066,.024)),tuple(K.p(.115,-.080,.050)),(.165,.045,1.60),(.120,.130,1.50),(.05,.175,1.42)],.014,10,yay=.06); m.C('siyah',tuple(K.p(0,-.056,.026)),.016,-.014,'y',n=16,pah=.003)
def kask5(): # kafesli kask: genis aciklik, icinde siyah astar, kalin cubuklar
    m=Mob('zirh_kask_5'); A=elips((0,E(1.728)),.090,.048,4); K=govde(m,[A]); m.ekle('siyah_',K.yama(elips((0,E(1.728)),.100,.056,4),ofs=.007,h=.009,kal=0)); m.ekle('zirh2',K.yama(elips((0,E(1.728)),.102,.0595,4),[A],.025,h=.007,kal=.010)); [m.S('led_k',K.p(s*.032,E(1.748),.0085),.007,n=12) for s in(-1,1)]; w0,w1=E(1.728)-.050,E(1.728)+.050
    for u in(-.066,-.044,-.022,0,.022,.044,.066): m.T('celik',[tuple(K.p(u,w0+(w1-w0)*i/8,.030+.016*math.sin(math.pi*i/8))) for i in range(9)],.0042,8)
    for w in(-.026,.020): m.T('celik',[tuple(K.p(-.092+.184*i/14,w,.028+.018*min(1,3*min(i,14-i)/14))) for i in range(15)],.0050,8)
    m.ekle('zirh2',K.yama(elips((0,.098),.030,.034,3),ofs=.025,h=.009,kal=.010)); percin(m,K,[(s*.112,w) for s in(-1,1) for w in(-.03,.0,.03)],.021)
def kask6(): # ibikli kask: T yarik, yan kulak levhalari, cift kucuk lamba
    m=Mob('zirh_kask_6'); a=.0085; T_=kose([(-.074,E(1.752)+a),(.074,E(1.752)+a),(.074,E(1.752)-a),(.013,E(1.752)-a-.003),(.009,-.066),(-.009,-.066),(-.013,E(1.752)-a-.003),(-.074,E(1.752)-a)],(0,E(1.752)-.002)); ku=lambda u,w:.014*max(0,1-abs(u)/.06)*min(1,max(0,(.045-w)/.04)); K=govde(m,[T_],.020,kub=ku); m.ekle('siyah_',K.yama(elips((0,.0),.085,.075,4),ofs=.012,h=.009,kal=0,kub=ku))
    m.ekle('zirh2',K.yama(kose([(-.013,.035),(.013,.035),(.030,.15),(-.030,.15)]),ofs=.044,h=.008,kal=.026)); m.ekle('zirh2',K.yama(kose([(.299,.03),(.299,.150),(.312,.150),(.312,.03)]),ofs=.040,h=.006,kal=.02))
    for s in(-1,1): m.ekle('zirh2',K.yama(elips((s*.150,-.012),.040,.044,4),ofs=.028,h=.008,kal=.010)); q=K.p(s*.150,-.012,.030); m.C('celik',(q.x-s*.004,q.y,q.z),.018,s*.010,'x',n=18,pah=.003); q=K.p(s*.098,.052,.022); m.C('siyah',(q.x,q.y+.02,q.z),.014,-.045,'y',n=16,pah=.003); m.C('led_k',(q.x,q.y-.0245,q.z),.0105,-.002,'y',n=14)
    percin(m,K,[(s*u,w) for s in(-1,1) for u,w in((.055,-.045),(.075,-.030),(.040,-.068))],.030)
KASK=[kask2,kask3,kask4,kask5,kask6]
def kalk(no,ek): # ayni olcu ve malzeme; ustune boya, kaynak levhasi, cizik
    def f():
        q=[]; es=k6.Mob; k6.Mob=lambda ad:(q.append(Mob(f'kalkan_{no}')),q[-1])[1]
        try: k6.kalkan()
        finally: k6.Mob=es
        m=q[0]; R=.62
        def yama(mal,V,on=.0166,ka=.0012,N=8): # (x,z) cokgen: bombeye oturur; V disbukey
            bm=bmesh.new(); X=[v[0] for v in V]; Z=[v[1] for v in V]; bm.faces.new([bm.verts.new((x,0,z)) for x,z in V])
            for i in range(1,N): x=min(X)+(max(X)-min(X))*i/N; bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(x,0,0),plane_no=(1,0,0))
            r=bmesh.ops.extrude_face_region(bm,geom=bm.faces[:]); d={v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)}
            for v in bm.verts: o=on+(ka if v in d else -.002); x=v.co.x; v.co.x=x*(1+o/R); v.co.y=-(math.sqrt(R*R-x*x)-R+.10)-o
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces); m.ekle(mal,bm,0)
        ek(m,yama)
    f.__name__=f'kalkan_{no}'; return f
def ek2(m,y): # sari-siyah tehlike seridi
    y('siyah',[(-.29,-.56),(.29,-.56),(.29,-.42),(-.29,-.42)]); [y('sari',[(-.29+i*.145,-.56),(-.225+i*.145,-.56),(-.155+i*.145,-.42),(-.22+i*.145,-.42)],.0180) for i in range(4)]; y('sari',[(-.29,.50),(.29,.50),(.29,.53),(-.29,.53)])
def ek3(m,y): # beyaz capraz ve kaynakli yama levhalari
    y('maskebeyaz',[(-.27,-.52),(-.20,-.52),(.27,.12),(.20,.12)]); [y('zirh2',V,.0170,.007) for V in([(-.26,-.12),(-.10,-.14),(-.09,.10),(-.27,.12)],[(.05,-.55),(.25,-.53),(.24,-.34),(.06,-.36)])]; [m.C('celik',(x,-(math.sqrt(.62**2-x*x)-.52)-.023,z),.009,-.008,'y',n=10,pah=.002) for x,z in((-.245,-.10),(-.12,-.12),(-.11,.08),(-.25,.10),(.07,-.53),(.23,-.51),(.22,-.36),(.08,-.38))]
def ek4(m,y): # kirmizi kusak, tirnak izleri, ust korkuluk
    y('kirmiziboya',[(-.29,-.36),(.29,-.36),(.29,-.24),(-.29,-.24)]); [y('celik',[(x,.14),(x+.012,.15),(x+.085,-.18),(x+.079,-.19)],.0184,.0006) for x in(-.20,-.16,-.12)]; [m.T('celik',[(x,-.135,.21),(x,-.165,.24),(x,-.165,.44),(x,-.135,.47)],.007,8,yay=.03) for x in(-.13,0,.13)]
KALKAN=[kalk(2,ek2),kalk(3,ek3),kalk(4,ek4)]
L=MASKE+KASK+KALKAN
