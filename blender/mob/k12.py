# kapi ustu durum armaturu + kesintisiz guc dolabi (UPS)
from arac import *
import numpy as np
def ledDoku(): # buzlu kapagin parlaklik haritasi: ic seritte 12 LED, uclarda sonme, toz ve cizik
    W,H=512,96; x=(np.arange(W)+.5)/W; y=(np.arange(H)+.5)/H; X,Y=np.meshgrid(x,y); a=.17+.20*np.exp(-((Y-.5)/.30)**2)
    for i in range(12): c=(i+.5)/12; a+=.62*np.exp(-(((X-c)*W/H)/.17)**2-((Y-.5)/.21)**2)
    a*=np.clip(np.minimum(X,1-X)/.03,0,1)**.6*.55+.45; a*=np.clip(np.minimum(Y,1-Y)/.12,0,1)*.6+.4
    r=np.random.default_rng(5); g=r.random((13,65)); iy=np.linspace(0,11.99,H); ix=np.linspace(0,63.99,W); i0,j0=iy.astype(int),ix.astype(int); fy,fx=(iy-i0)[:,None],(ix-j0)[None]; n=(g[i0][:,j0]*(1-fy)+g[i0+1][:,j0]*fy)*(1-fx)+(g[i0][:,j0+1]*(1-fy)+g[i0+1][:,j0+1]*fy)*fx
    a*=.86+.20*n-.30*(n>.93); a=np.clip(a,0,1); im=bpy.data.images.new('kapi_isik_led',W,H); p=np.ones((H,W,4),np.float32); p[...,:3]=a[...,None]; im.pixels.foreach_set(p.ravel()); im.pack(); return im
def kapi_isik(): # .44 x .08 x .042; arka yuz y=0, on yuz -y
    m=Mob('kapi_isik'); K=m.K; w,h=.22,.04
    K('celik',(-w,-.006,-h),(w,0,h),.0015); K('siyah',(-w+.004,-.026,h-.0085),(w-.004,-.005,h-.001),.002); K('siyah',(-w+.004,-.026,-h+.001),(w-.004,-.005,-h+.0085),.002) # sac taban, ust ve alt tasiyici
    K('beyaz',(-w+.03,-.010,-.027),(w-.03,-.006,.027),0) # ic yansitici
    for s in(-1,1):
        a,b=sorted((s*w,s*(w-.030))); K('zirh',(a,-.038,-h),(b,0,h),.005,seg=3); K('siyah_',(min(s*(w-.0300),s*(w-.0325)),-.034,-h+.006),(max(s*(w-.0300),s*(w-.0325)),-.006,h-.006),0) # uc kapagi, conta
        for z in(-.024,.024): m.C('krom',(s*(w-.015),-.0375,z),.0052,-.0022,'y',n=18,pah=.0007); K('siyah_',(s*(w-.015)-.0040,-.0402,z-.0006),(s*(w-.015)+.0040,-.0396,z+.0006),0,don=(0,35*s+z*900,0))
        K('siyah',(s*.075-.004,-.0412,-h+.004),(s*.075+.004,-.024,h-.004),.0012) # koruma kelepcesi
    m.C('plastik',(w-.052,-.012,h-.002),.0085,.016,'z',n=16,pah=.002); m.T('plastik',[(w-.052,-.012,h+.012),(w-.052,-.006,h+.022),(w-.052,.0,h+.024)],.0035,8) # rakor ve duvara giren kablo
    bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); n=10; L=w-.0315; P=[(-.018-.0195*math.sin(math.pi*i/n)**.55,-.0305+.061*i/n) for i in range(n+1)]; H=[[bm.verts.new((x,y,z)) for y,z in P] for x in(-L,L)] # bombeli kapak
    for i in range(n):
        f=bm.faces.new((H[0][i],H[1][i],H[1][i+1],H[0][i+1])); f.smooth=True
        for l,q in zip(f.loops,((0,i/n),(1,i/n),(1,(i+1)/n),(0,(i+1)/n))): l[u].uv=q
    me=bpy.data.meshes.new('isik'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('isik',me); bpy.context.collection.objects.link(o); t=bpy.data.materials.new('kapi_isik'); t.use_nodes=True; b=t.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.045,.045,.045,1); b.inputs['Roughness'].default_value=.55
    x=t.node_tree.nodes.new('ShaderNodeTexImage'); x.image=ledDoku(); mx=t.node_tree.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1; mx.inputs['B'].default_value=(1,.06,.03,1); t.node_tree.links.new(x.outputs[0],mx.inputs['A']); t.node_tree.links.new(mx.outputs['Result'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.8; me.materials.append(t); m.ek.append(o); m.P((-w,-.04,-h),(w,0,h))
def ups():
    m=Mob('ups'); G='karodolap'
    def K(a,b,c,pah=.006,don=None,seg=None): m.K(a,b,c,pah,don=don,seg=seg or (2 if max(abs(c[i]-b[i]) for i in range(3))>.6 and pah>=.004 else 1))
    def yaz(mm,p,t,b,*_,sol=False): # duz yazi: kalinliksiz, az kose
        c=bpy.data.curves.new('y','FONT'); c.body=t; c.size=b; c.align_x='LEFT' if sol else 'CENTER'; c.align_y='CENTER'; c.resolution_u=1; c.font=bpy.data.fonts.load([os.path.join(KOK,'oyun/yazi',f) for f in sorted(os.listdir(KOK+'/oyun/yazi')) if f.lower().endswith(('.ttf','.otf'))][-1],check_existing=True); o=bpy.data.objects.new('y',c); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); bm=bmesh.new(); bm.from_mesh(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()); bpy.data.objects.remove(o); bmesh.ops.dissolve_limit(bm,angle_limit=.12,verts=bm.verts,edges=bm.edges); bmesh.ops.triangulate(bm,faces=bm.faces); m.ekle(mm,bm,yumusak=False,M=Matrix.Translation(Vector(p))@Matrix.Rotation(math.pi/2,4,'X'))
    for x in(-.32,.32): # doner tekerler
        for y in(-.32,.32): m.C('plastik',(x-.014,y,.032),.032,.028,'x',n=20,pah=.004); [K('celik',(x+s*.019-.002,y-.018,.022),(x+s*.019+.002,y+.018,.066),.001) for s in(-1,1)]; m.C('celik',(x-.024,y,.032),.006,.048,'x',n=12); K('celik',(x-.032,y-.032,.060),(x+.032,y+.032,.068),.002)
    K('siyah',(-.4,-.385,.066),(.4,.4,.13),.006); K(G,(-.39,-.36,.13),(.39,.39,1.47),.008); K('siyah',(-.4,-.4,1.47),(.4,.4,1.5),.008) # kaide, govde, tepe
    [K('siyah',(s*.385-.015,-.392,.13),(s*.385+.015,-.352,1.47),.005) for s in(-1,1)]
    # alt kapi: cerceve + egik panjur
    x0,x1,z0,z1=-.362,.362,.145,1.02; K('siyah_',(x0+.02,-.366,z0+.02),(x1-.02,-.362,z1-.02),0)
    for a,b in(((x0,z0),(x1,z0+.075)),((x0,z1-.10),(x1,z1)),((x0,z0),(x0+.075,z1)),((x1-.095,z0),(x1,z1))): K(G,(a[0],-.388,a[1]),(b[0],-.360,b[1]),.004)
    for i in range(20): z=z0+.092+i*.0345; K(G,(x0+.07,-.3885,z),(x1-.09,-.3810,z+.034),.0012,don=(-32,0,0))
    K(G,(-.024,-.3885,z0+.07),(.004,-.372,z1-.09),.003)
    # mandal, kilit, menteseler
    K('siyah',(.300,-.392,.56),(.340,-.386,.72),.003); K('krom',(.309,-.408,.575),(.331,-.397,.665),.004); m.C('krom',(.320,-.390,.690),.011,-.008,'y',n=20,pah=.0015); K('siyah_',(.3187,-.3985,.684),(.3213,-.3978,.696),0)
    for z in(.23,.58,.93): m.C('celik',(-.366,-.390,z-.035),.0065,.07,'z',n=14,pah=.001)
    # ust kapi: kumanda paneli
    K(G,(x0,-.388,1.035),(x1,-.360,1.455),.004); K('plastik',(-.215,-.396,1.085),(.215,-.386,1.415),.006); K('siyah_',(-.142,-.3985,1.222),(.142,-.395,1.392),.002)
    m.R('ekran',(0,-.3992,1.307),.262,.150); t=.3997; Y=lambda s,x,z,b,mm='siyah_': yaz(mm,(-.122 if x<0 else x,-t,z),s,b,sol=x<0)
    Y('ONLINE',-.085,1.366,.019); Y('BATARYA %87',.062,1.366,.016); K('siyah_',(-.125,-t-.0003,1.3515),(.125,-t+.0002,1.3530),0); Y('GIRIS  398 V',-.066,1.336,.0135); Y('CIKIS  230 V',-.066,1.316,.0135); Y('YUK  %42',-.077,1.296,.0135); Y('50.0 Hz   31 C',-.060,1.276,.0135)
    K('siyah_',(.022,-t-.0003,1.262),(.118,-t+.0002,1.2632),0); [K('siyah_',(.026+i*.0135,-t-.0003,1.2645),(.0355+i*.0135,-t+.0002,1.2645+q),0) for i,q in enumerate((.030,.034,.028,.046,.052,.043,.058))]; Y('SURE 00:38',-.066,1.246,.0125)
    for i in range(4): x=-.115+i*.040; m.C('zirh',(x,-.3955,1.180),.0135,-.0045,'y',n=20,pah=.0015); yaz('beyaz',(x,-.4006,1.180),('ESC','<','>','OK')[i],.0085,.0003)
    for i,(c,a) in enumerate((('led_y','AC'),('led_y','INV'),('sari','BYP'),('siyah_','ARIZA'))): x=-.165+i*.036; m.C('krom',(x,-.3955,1.135),.0058,-.0016,'y',n=14); m.S(c,(x,-.3972,1.135),.0042,n=10); yaz('beyaz',(x,-.3962,1.119),a,.0085,.0003)
    m.C('siyah',(.118,-.3955,1.155),.034,-.006,'y',n=28,pah=.002); m.C('kirmiziboya',(.118,-.4015,1.155),.020,-.014,'y',n=24,r2=.017,pah=.002); K('beyaz',(.1165,-.4165,1.155),(.1195,-.4150,1.172),0); yaz('beyaz',(.118,-.3962,1.107),'BAKIM BYPASS',.0095,.0003) # donme salteri
    m.K('sari',(-.335,-.3895,1.335),(-.255,-.3880,1.425),.0004); yaz('siyah_',(-.295,-.3898,1.392),'!',.050,.0003); yaz('siyah_',(-.295,-.3898,1.355),'TEHLIKE',.0165,.0003); yaz('siyah_',(-.295,-.3898,1.342),'400 V',.0125,.0003)
    K('celik',(.245,-.3900,1.350),(.345,-.3878,1.420),.0006); [yaz('siyah_',(.295,-.3903,1.405-i*.0145),q,.0105,.0003) for i,q in enumerate(('UPS-B2  40 kVA','3F 400 V / 50 Hz','SERI 0417-13','KUTLE 412 kg'))]; [m.C('krom',(x,-.3896,z),.0022,-.001,'y',n=6) for x in(.249,.341) for z in(1.354,1.416)]
    K('etiket',(.255,-.3890,1.175),(.335,-.3880,1.275),0); yaz('siyah_',(.295,-.3893,1.262),'BAKIM KARTI',.0105,.0002); [K('siyah_',(.262,-.3893,1.245-i*.012),(.262+q,-.3888,1.2458-i*.012),0) for i,q in enumerate((.066,.052,.066,.040,.060))]
    for x in(x0+.014,x1-.014): [m.C('krom',(x,-.3878,z),.0055,-.003,'y',n=6) for z in(1.050,1.440)]
    # yan saclar: sokulebilir panel, civata, damgali yarik
    for s in(-1,1):
        K(G,(min(s*.386,s*.398),-.330,.16),(max(s*.386,s*.398),.365,1.44),.004)
        for zz in(.26,1.12): [K('siyah_',(min(s*.394,s*.3990),-.20+k*.30,zz+i*.024),(max(s*.394,s*.3990),.04+k*.30,zz+i*.024+.010),0) or K(G,(min(s*.396,s*.4035),-.20+k*.30,zz+i*.024+.009),(max(s*.396,s*.4035),.04+k*.30,zz+i*.024+.014),.001) for i in range(9) for k in range(2)]
        [m.C('krom',(s*.398,y,z),.007,s*.004,'x',n=6) for y in(-.305,.340) for z in(.185,.80,1.415)]
    # arka: baglanti kapagi, kablolar; tepe: iki fan izgarasi
    K(G,(-.34,.388,.62),(.34,.398,1.44),.004); [K('siyah_',(-.28,.394,.72+i*.032),(.28,.3988,.734+i*.032),0) for i in range(20)]; K('siyah',(-.30,.388,.18),(.30,.400,.56),.004); [m.C('plastik',(-.18+i*.12,.398,.30),.030,.012,'y',n=20,pah=.003) for i in range(4)]; [m.T('plastik',[(-.18+i*.12,.40,.30),(-.18+i*.12,.412,.28),(-.18+i*.12,.412,.05),(-.18+i*.12,.412,.012)],.016,10,yay=.04) for i in range(4)]
    for x in(-.18,.18):
        m.C('siyah_',(x,.02,1.4995),.135,.002,n=36); [m.T('krom',[(x+r*math.cos(a),.02+r*math.sin(a),1.506) for a in[j*2*math.pi/24 for j in range(25)]],.0028,4) for r in(.035,.065,.095,.125)]; [K('krom',(x-.13,.0175,1.5015),(x+.13,.0225,1.5045),.0008,don=(0,0,a)) for a in(45,135)]
    m.P((-.4,-.4,0),(.4,.4,1.5))
L=[kapi_isik,ups]
