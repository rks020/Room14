"""Sokak cephesi ve kucuk parcalar -> oyun/mob: pencere_sokak_{perde,jaluzi,kirik}, duvar_{oluk,silme,klima,kutu}, neon_serit, tirabzan_{boru,dikme,dirsek,kapak,konsol}; oyun/doku: kir_akma_1..3.png, tirabzan_*.jpg
blender -b --factory-startup -P blender/mob/sokak_ek.py [-- pencere duvar neon tirabzan]   Dis yuz -y (oyunda +z), duvar duzlemi y=0."""
import sys, os, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from dis_arac import *
A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["pencere", "duvar", "neon", "tirabzan"]
def rgba(a, f): h, w = a.shape[:2]; im = bpy.data.images.new("r", w, h, alpha=True); q = a.astype(np.float32).copy(); q[..., :3] = np.clip(srgb(q[..., :3]), 0, 1); im.pixels.foreach_set(q.ravel()); im.filepath_raw = f; im.file_format = "PNG"; im.save(); return im
def cammlz(ad, t): # kirli cam: kenarlarda toz, damla izi
    n = 512; y, x = np.mgrid[0:n, 0:n] / n; ken = np.minimum(np.minimum(x, 1 - x), np.minimum(y, 1 - y)); a = .10 + .55 * np.exp(-ken / .05) * (.6 + .4 * fb(n, 9, t)) + .22 * np.clip(fb(n, 5, t + 2), 0, 1) + .25 * np.clip(fb(n, 40, t + 5, 3, 1, .05), 0, 1); q = np.zeros((n, n, 4)); q[..., :3] = np.array([.075, .072, .062]) * (1 + .3 * fb(n, 20, t + 8))[..., None]; q[..., 3] = np.clip(a, .05, .85); f = f"{TMP}/{ad}.png"; rgba(q, f); im = bpy.data.images.load(f); im.name = ad
    m = mlz(ad, pur=.08, ciftyuz=True); N, K = m.node_tree.nodes, m.node_tree.links; b = next(z for z in N if z.type == "BSDF_PRINCIPLED"); g = N.new("ShaderNodeTexImage"); g.image = im; K.new(g.outputs[0], b.inputs["Base Color"]); K.new(g.outputs[1], b.inputs["Alpha"]); m.surface_render_method = "BLENDED"
def oda_doku(): # atlas: sol yari duvarlar (duvar kagidi+esya), sag yari tavan/zemin
    n = 1024; y, x = np.mgrid[0:n, 0:n] / n; c = np.zeros((n, n, 3)); ism = lambda cx, cy, k: np.exp(-(((x - cx) * 1.0) ** 2 + (y - cy) ** 2) * k)
    # arka duvar: u 0-.5, v 0-.5
    X, Yy = np.clip(x * 2, 0, 1), np.clip(y * 2, 0, 1); d = np.array([.60, .38, .19])[None, None] * (.22 + .95 * np.exp(-((X - .5) ** 2 * 2 + (Yy - 1.0) ** 2 * 1.4)))[..., None] * (1 + .10 * np.sign(np.sin(X * 60)))[..., None]; r = np.random.default_rng(2)
    def es(a, b, e, f, renk): m = (X > a) & (X < b) & (Yy > e) & (Yy < f); d[m] = np.array(renk) * (1 + .1 * r.random())
    es(0, 1, 0, .05, (.16, .09, .05)); es(.06, .36, .05, .80, (.12, .065, .03))
    for i in range(4):
        es(.08, .34, .10 + i * .175, .245 + i * .175, (.045, .026, .014)); u = .085
        while u < .32: w = .010 + .014 * r.random(); es(u, u + w, .10 + i * .175, .10 + i * .175 + .09 + .045 * r.random(), np.array([.26, .15, .09]) * (.25 + r.random(3) * .75)); u += w + .002 + (.03 if r.random() < .12 else 0)
    es(.52, .80, .50, .82, (.09, .05, .025)); es(.535, .785, .52, .80, (.22, .19, .14)); m = (X > .535) & (X < .785) & (Yy > .52) & (Yy < .66 + .05 * np.sin(X * 40)); d[m] = (.10, .085, .05); es(.60, .94, .05, .30, (.20, .10, .07)); es(.58, .96, .05, .20, (.15, .07, .05)); es(.86, .875, .05, .62, (.05, .04, .03)); m = (np.abs(X - .867) < .05 + (.74 - Yy) * .35) & (Yy > .60) & (Yy < .74); d[m] = (1.25, .85, .45)
    q = (x < .5) & (y < .5); c[q] = d[q]
    q = (x < .5) & (y >= .5); Y2 = (y - .5) * 2; c[q] = (np.array([.52, .33, .16])[None, None] * (.30 + .75 * np.clip(Y2, 0, 1) ** .8)[..., None] * (1 + .10 * np.sign(np.sin(x * 120)))[..., None])[q] # yan duvar
    q = (x >= .5) & (y >= .5); X2, Y2 = (x - .5) * 2, (y - .5) * 2; tv = .35 + .8 * np.exp(-((X2 - .5) ** 2 + (Y2 - .5) ** 2) * 6); c[q] = (np.array([.78, .56, .33])[None, None] * tv[..., None])[q]; q = (np.hypot(x - .75, y - .75) < .045); c[q] = (1.6, 1.25, .8)
    q = (x >= .5) & (y < .5); c[q] = (np.array([.20, .11, .06])[None, None] * (.7 + .3 * np.sign(np.sin(x * 90)))[..., None])[q]
    return kay(np.clip(c, 0, 1.6) * .9, "oda", "sRGB"), kay(c * .05 + np.array([.003, .004, .006]), "oda_sonuk", "sRGB")
def oda(m, ad, w=1.5, d=1.7, z0=-1.5, z1=1.25): # icten gorunen kutu; pencere merkezi orijin
    q = Y(ad); a, b = .30, .30 + d; e = .004; U = lambda u0, v0, u1, v1: [(u0 + e, v0 + e), (u1 - e, v0 + e), (u1 - e, v1 - e), (u0 + e, v1 - e)]
    q.yuz(m, [(-w, b, z0), (w, b, z0), (w, b, z1), (-w, b, z1)], uv=U(0, 0, .5, .5)); q.yuz(m, [(-w, a, z0), (-w, b, z0), (-w, b, z1), (-w, a, z1)], uv=U(0, .5, .5, 1)); q.yuz(m, [(w, b, z0), (w, a, z0), (w, a, z1), (w, b, z1)], uv=U(0, .5, .5, 1)); q.yuz(m, [(-w, b, z1), (w, b, z1), (w, a, z1), (-w, a, z1)], uv=U(.5, .5, 1, 1)); q.yuz(m, [(-w, a, z0), (w, a, z0), (w, b, z0), (-w, b, z0)], uv=U(.5, 0, 1, .5)); return q.bit(KOK_)
def pencere(tur):
    global KOK_; temiz(); random.seed(tur); c, n, o = beton(512, 21, (.30, .275, .24), False); mlz("tas", c=c, n=n, orm=o); c, n, o = metal(512, 70, (.20, .19, .165), .35, "ahsap", (.13, .085, .05)); mlz("ahsap", c=c, n=n, orm=o); on, son = oda_doku(); mlz("isik", (1, 1, 1), .9, isire=on, isi=.62); mlz("sonuk", c=son, pur=.9); cammlz("cam", 9 if tur != "kirik" else 13)
    KOK_ = bos("pencere_sokak_" + tur); G = Y("kasa"); W, H = .60, .80 # yarim aciklik
    # tas sove, kilit tasi, denizlik (aciklik disina 14 cm)
    for s in (-1, 1): 
        for i in range(6): z = -H + i * 2 * H / 6; g = .16 if i % 2 else .12; G.k("tas", (s * W, -.055 - .012 * (i % 2), z + .004), (s * (W + g), .02, z + 2 * H / 6 - .004), pah=.010, ol=1.5, renk=.85 + .25 * random.random())
        G.k("tas", (s * (W - .0), -.02, -H), (s * (W + .02), .30, H), ol=1.5, renk=.7)
    for i in range(5): u = -W - .16 + i * (2 * W + .32) / 5; G.k("tas", (u + .004, -.06 - (.03 if i == 2 else 0), H), (u + (2 * W + .32) / 5 - .004, .02, H + .20 + (.05 if i == 2 else 0)), pah=.012, ol=1.5, renk=.9 + .2 * random.random())
    G.k("tas", (-W, -.02, H), (W, .30, H + .02), ol=1.5, renk=.6); G.k("tas", (-W - .22, -.13, -H - .09), (W + .22, .30, -H), pah=.014, ol=1.5, alt=.5); G.k("tas", (-W - .16, -.05, -H - .16), (W + .16, .02, -H - .09), pah=.01, ol=1.5, renk=.75); [G.k("tas", (s * .52 - .05, -.10, -H - .24), (s * .52 + .05, .02, -H - .09), pah=.012, ol=1.5, renk=.8) for s in (-1, 1)]
    # ahsap dograma: kasa, iki kanat, vasistas kaydi, citalar
    y0, y1 = .10, .17
    for s in (-1, 1): G.k("ahsap", (s * (W - .055), y0, -H), (s * W, y1, H), pah=.006, ol=.8)
    G.k("ahsap", (-W, y0, H - .055), (W, y1, H), pah=.006, ol=.8); G.k("ahsap", (-W, y0, -H), (W, y1, -H + .07), pah=.006, ol=.8); G.k("ahsap", (-W + .05, y0 - .015, .30), (W - .05, y1, .365), pah=.006, ol=.8); G.k("ahsap", (-.035, y0 - .01, -H + .06), (.035, y1, .31), pah=.006, ol=.8)
    for s in (-1, 1):
        x0, x1 = sorted((s * .035, s * (W - .055)))
        for a, b in (((x0, .115, -H + .07), (x0 + .04, .155, .30)), ((x1 - .04, .115, -H + .07), (x1, .155, .30)), ((x0, .115, -H + .07), (x1, .155, -H + .125)), ((x0, .115, .25), (x1, .155, .30)), ((x0 + .04, .122, -.255), (x1 - .04, .148, -.232))): G.k("ahsap", a, b, pah=.004, ol=.8)
        G.k("ahsap", (s * .27 - .011, .122, .365), (s * .27 + .011, .148, H - .055), ol=.8)
        G.torna("ahsap", (s * .018, .10, -.22), [(0, .035), (.012, .03), (.008, 0)][::-1], n=8, eks="y")
    G.bit(KOK_); oda("isik", "isik"); oda("sonuk", "sonuk"); C = Y("cam")
    for a, b, e, f in ((-W + .05, -.03, -H + .06, .30), (.03, W - .05, -H + .06, .30), (-W + .05, W - .05, .36, H - .05)):
        if tur != "kirik": C.yuz("cam", [(a, .135, e), (b, .135, e), (b, .135, f), (a, .135, f)], uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        else: # kenarda kalan sivri parcalar
            cx, cz = (a + b) / 2 + random.uniform(-.06, .06), (e + f) / 2 + random.uniform(-.1, .1); K = [(a, e), (b, e), (b, f), (a, f)]; L = []
            for (x, z), (X, Z) in zip(K, K[1:] + K[:1]):
                for i in range(5): t = i / 5; L.append((x + (X - x) * t, z + (Z - z) * t))
            for i in range(len(L)):
                if random.random() < .18: continue
                p, q = L[i], L[(i + 1) % len(L)]; g = random.choice((.06, .10, .16, .24, .34, .55, .78)); o_ = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); u = (o_[0] + (cx - o_[0]) * g, o_[1] + (cz - o_[1]) * g); V = [p, q, u]; C.yuz("cam", [(x, .135, z) for x, z in V], uv=[((x - a) / (b - a), (z - e) / (f - e)) for x, z in V])
    C.bit(KOK_)
    R = Y("perde" if tur != "jaluzi" else "jaluzi"); ad = "kumas"; t = fb(512, 60, 4, 3); mlz("kumas", c=kay((np.array([.34, .27, .17]) if tur == "perde" else np.array([.16, .15, .13]))[None, None] * (1 + .18 * t)[..., None], "kumas", "sRGB"), pur=.95, ciftyuz=True); mlz("serit", (.42, .40, .34), .5, ciftyuz=True)
    if tur == "jaluzi":
        for i in range(34):
            z = H - .05 - i * .040; eg = .55; kr = i in (13, 14, 21); dz = .018 if kr else 0; 
            if z < -H + .35 and i > 28: break
            for x0, x1, d0, d1 in ((-.55, .55, 0, 0),) if not kr else ((-.55, .1, 0, -.05), (.1, .55, -.05, 0)): R.yuz("serit", [(x0, .20, z - .009 + d0), (x1, .20, z - .009 + d1), (x1, .222, z + .012 + d1), (x0, .222, z + .012 + d0)], renk=random.uniform(.8, 1.1))
        R.k("serit", (-.56, .19, H - .05), (.56, .235, H + .0)); [R.boru("serit", [(x, .205, H - .03), (x, .205, H - .05 - 29 * .040)], .0016, n=4) for x in (-.4, 0, .4)]; R.boru("serit", [(.5, .19, H - .05), (.505, .188, -.1)], .002, n=4); R.k("serit", (-.55, .20, H - .075 - 29 * .040), (.55, .225, H - .058 - 29 * .040))
    else:
        for s in (-1, 1):
            n = 40; ge = (.36 if s < 0 else .30) if tur == "perde" else .22
            for i in range(n):
                f = lambda t, z: (s * (.60 - ge * t * (1 - .30 * math.exp(-((z + .15) / .22) ** 2) * t)), .235 + .022 * math.sin(t * 38 + .6 * math.sin(z * 3)), z)
                zs = [-H - .02, -.35, -.15, .05, .4, H + .01] if tur == "perde" else [random.uniform(-.5, .1), .2, .5, H + .01]
                a, b = i / n, (i + 1) / n
                for z0, z1 in zip(zs, zs[1:]): V = [f(a, z0), f(b, z0), f(b, z1), f(a, z1)]; R.yuz("kumas", V if s < 0 else V[::-1], ol=.5, sm=True, renk=.75 + .35 * math.cos(a * 38))
        if tur == "kirik": # kapatilmis tahtalar
            for z, e, x in ((-.38, 7, .02), (.22, -5, -.03)): M = Matrix.Translation((x, .045, z)) @ Matrix.Rotation(math.radians(e), 4, "Y"); R.k("ahsap", (-.72, -.014, -.075), (.72, .014, .075), pah=.004, ol=.8, renk=.75, M=M); [R.torna("serit", M @ Vector((u, -.014, w)), [(0, .003), (.007, .002), (.007, 0)][::-1], n=6, eks="y", renk=.3) for u in (-.68, .68) for w in (-.04, .04)]
    R.bit(KOK_); ver("mob/pencere_sokak_" + tur)
def duvar():
    temiz(); c, n, o = metal(512, 90, (.075, .080, .082), .7); mlz("metal", c=c, n=n, orm=o); K = bos("duvar_oluk"); G = Y("oluk") # 7 m duvar, y=0 duvar yuzu, taban z=0
    G.boru("metal", [(0, -.075, 6.42), (0, -.075, .32), (0, -.12, .14), (0, -.24, .08)], .05, n=12); G.torna("metal", (0, -.10, 6.40), [(.052, 0), (.06, .02), (.13, .22), (.14, .24), (.14, .40), (.125, .40), (.12, .24)], n=16)
    for z in (.7, 2.3, 3.9, 5.5): G.torna("metal", (0, -.075, z), [(.05, -.03), (.062, -.03), (.062, .03), (.05, .03)], n=12); G.k("metal", (-.09, -.03, z - .012), (.09, .0, z + .012), renk=.8); [G.torna("metal", (x, -.03, z), [(0, .012), (.012, .010), (.012, 0)][::-1], n=6, eks="y") for x in (-.075, .075)]
    G.bit(K); ver("mob/duvar_oluk")
    temiz(); c, n, o = beton(512, 31, (.27, .25, .22), False); mlz("tas", c=c, n=n, orm=o); K = bos("duvar_silme"); G = Y("silme") # 1 m modul, uc uca eklenir; profil disari cikar
    pr = [(0, 0), (-.05, 0), (-.05, .05), (-.09, .07), (-.12, .11), (-.13, .16), (-.20, .18), (-.20, .27), (-.17, .30), (0, .34)]
    for (y0, z0), (y1, z1) in zip(pr, pr[1:]): G.yuz("tas", [(-.5, y0, z0), (.5, y0, z0), (.5, y1, z1), (-.5, y1, z1)], ol=1, renk=.6 if z1 < .06 else 1)
    for i in range(4): x = -.375 + i * .25; G.k("tas", (x - .05, -.185, .075), (x + .05, -.05, .178), pah=.008, ol=1, renk=.8, yok="ZY")
    G.bit(K); ver("mob/duvar_silme")
    temiz(); c, n, o = metal(512, 90, (.075, .080, .082), .7); mlz("metal", c=c, n=n, orm=o); c, n, o = metal(512, 95, (.40, .39, .35), .55, "sac", (.25, .24, .22)); mlz("sac", c=c, n=n, orm=o); K = bos("duvar_klima"); G = Y("klima") # taban ortasi z=0 konsol alti
    G.k("sac", (-.42, -.40, .06), (.42, -.10, .64), pah=.018, ol=1, alt=.6); G.torna("metal", (-.10, -.402, .35), [(.0, .004), (.23, .004)], n=24, eks="y", renk=.25); [G.torna("metal", (-.10, -.405, .35), [(r - .004, .0), (r - .004, .012), (r + .004, .012), (r + .004, 0)], n=24, eks="y", renk=1.4) for r in (.06, .115, .17, .225)]; [G.k("metal", (-.004, -.42, -.23), (.004, -.41, .23), M=Matrix.Translation((-.10, 0, .35)) @ Matrix.Rotation(a, 4, "Y"), renk=1.4) for a in (0, math.pi / 4, math.pi / 2, -math.pi / 4)]
    for i in range(3): a = i * math.tau / 3; G.k("metal", (.03, -.404, -.045), (.20, -.400, .045), M=Matrix.Translation((-.10, 0, .35)) @ Matrix.Rotation(a, 4, "Y"), renk=.6)
    [G.k("metal", (.20, -.408, .12 + i * .045), (.38, -.40, .14 + i * .045), renk=.7) for i in range(10)]
    for x in (-.32, .32): G.k("metal", (x - .02, -.42, .02), (x + .02, 0, .06)); G.k("metal", (x - .02, -.012, -.30), (x + .02, 0, .06)); G.boru("metal", [(x, -.38, .03), (x, -.01, -.27)], .010, n=6)
    G.boru("sac", [(.40, -.2, .20), (.50, -.17, .20), (.50, -.03, .10), (.50, -.03, -.9), (.44, -.02, -1.0), (.44, .02, -1.0)], .018, n=8, renk=.8); G.boru("metal", [(.41, -.24, .14), (.47, -.22, .10), (.47, -.03, 0), (.47, -.03, -1.6)], .008, n=6); G.bit(K); ver("mob/duvar_klima")
    temiz(); c, n, o = metal(512, 90, (.075, .080, .082), .7); mlz("metal", c=c, n=n, orm=o); c, n, o = metal(512, 97, (.17, .19, .17), .5, "sac", (.25, .24, .22)); mlz("sac", c=c, n=n, orm=o); mlz("sari", (.55, .36, .03), .5); K = bos("duvar_kutu"); G = Y("kutu") # elektrik kutusu + tavaya cikan borular
    G.k("sac", (-.25, -.16, 0), (.25, 0, .70), pah=.012, ol=1, alt=.7); G.k("sac", (-.225, -.178, .025), (.225, -.155, .675), pah=.008, ol=1, renk=1.15); G.k("metal", (.16, -.195, .30), (.19, -.175, .40), pah=.004); [G.k("metal", (-.24, -.185, z), (-.215, -.15, z + .06)) for z in (.10, .54)]; f = [(-.05, -.1785, .47), (.05, -.1785, .47), (0, -.1785, .56)]; G.yuz("sari", f); [G.k("metal", (-.17, -.182, .10 + i * .025), (.12, -.176, .11 + i * .025), renk=.4) for i in range(5)]; [G.boru("metal", [(x, -.06, .70), (x, -.04, .85), (x, -.04, 4.2)], .016, n=8, renk=1.2) for x in (-.14, -.06, .10)]; [G.k("metal", (-.19, -.065, z), (.15, 0, z + .03)) for z in (1.4, 2.6, 3.8)]; G.bit(K); ver("mob/duvar_kutu")
    for i, (yo, si) in enumerate(((.55, 1), (.9, .7), (.35, 1.3))): # cikartma: ustten akan kir (Decal ya da saydam levha)
        h, w = 1024, 512; n = 1024; y, x = np.mgrid[0:h, 0:w]; u = x / w; v = y / h; g = lambda f, t, ex, ey: fb(n, f, t, 4, ex, ey)[:h, :w]; a = np.clip(g(22, 200 + i * 9, 1, .05) * 1.6 + .55, 0, 1) * np.clip(v * (1.45 + .5 * g(7, 230 + i, 1, .2)) - (1 - yo), 0, 1) * 1.5; a *= np.clip(np.minimum(u, 1 - u) / .12, 0, 1); a = np.clip(a * (.75 + .4 * g(30, 260 + i, 1, 1)), 0, .88) * min(1, si); q = np.zeros((h, w, 4)); q[..., :3] = (np.array([.020, .017, .012]) if i < 2 else np.array([.028, .034, .016])); q[..., 3] = a; rgba(q, f"{P}/oyun/doku/kir_akma_{i + 1}.png")
    print("DIS doku kir_akma 1-3")
def neon():
    temiz(); mlz("metal", (.16, .165, .17), .38, .8); mlz("neon", (1, .045, .018), .35, isi=2.4); mlz("plastik", (.03, .03, .032), .5); K = bos("neon_serit") # 1 m modul, x boyunca, duvar y=0; uclari acik
    G = Y("tasiyici"); [G.k("metal", (-.5, -.028, s * .016 - .002), (.5, 0, s * .016 + .002), yok="xXY") for s in (-1, 1)]; G.k("metal", (-.5, -.006, -.016), (.5, 0, .016), yok="xXY"); [(G.k("plastik", (x - .012, -.036, -.022), (x + .012, 0, .022), pah=.003), G.torna("metal", (x, -.036, .017), [(0, .002), (.004, .0015), (.004, 0)][::-1], n=6, eks="y")) for x in (-.25, .25)]; G.bit(K)
    N = Y("isik"); N.boru("neon", [(-.5, -.020, 0), (.5, -.020, 0)], .013, n=12, kap=False); N.bit(K); ver("mob/neon_serit")
    temiz(); mlz("metal", (.16, .165, .17), .38, .8); mlz("plastik", (.03, .03, .032), .5); mlz("neon", (1, .045, .018), .35, isi=2.4); K = bos("neon_uc"); G = Y("uc"); G.k("plastik", (0, -.045, -.03), (.09, 0, .03), pah=.006); G.k("metal", (.09, -.05, -.05), (.25, 0, .05), pah=.006); [G.k("plastik", (.11 + i * .02, -.052, -.035), (.118 + i * .02, -.049, .035)) for i in range(6)]; G.boru("plastik", [(.25, -.02, 0), (.32, -.02, -.02), (.34, -.012, -.25), (.34, -.012, -1.0)], .005, n=6); G.bit(K); ver("mob/neon_uc")
def tirabzan():
    n = 1024; t = 300; b = fb(n, 5, t, 5); i = fb(n, 60, t + 4, 3); as_ = np.clip((fb(n, 12, t + 9, 4) + .35 * i - .50) * 8, 0, 1); el = np.clip((fb(n, 7, t + 15, 3, 1, .3) - .1) * 1.4, 0, 1) * .5; bo = np.array([.105, .118, .118]) * (1 + .16 * b + .10 * i)[..., None]; r = bo * (1 - as_[..., None]) + np.array([.36, .355, .34]) * (1 + .2 * i)[..., None] * as_[..., None]; pas = np.clip((fb(n, 9, t + 30, 4) - .62) * 7, 0, 1); r = r * (1 - pas[..., None]) + np.array([.17, .07, .028]) * pas[..., None]; pu = np.clip(.50 + .10 * i - .18 * el - .14 * as_ + .3 * pas, .2, .95); h = .3 * i - .9 * as_ + .3 * pas * i
    for a, ad, cs in ((r, "Color", "sRGB"), (norm(h, .9), "NormalGL", "Non-Color"), (np.repeat(pu[..., None], 3, 2), "Roughness", "Non-Color")):
        temiz(); kay(a, "tt", cs); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{TMP}/tt.png", "-q:v", "2", f"{P}/oyun/doku/tirabzan_{ad}.jpg"], check=True)
    R = .024
    def bas(ad): temiz(); c, n_, o = kay(r, "boya", "sRGB"), kay(norm(h, .9), "boya_n", "Non-Color"), kay(np.stack([np.ones_like(pu), pu, .7 * as_], 2), "boya_orm", "Non-Color"); mlz("tirabzan", c=c, n=n_, orm=o); return bos(ad), Y("boru")
    halka = lambda G, p, q, d=.0045: G.boru("tirabzan", [p, q], R + d, n=16, kap=False)
    K, G = bas("tirabzan_boru"); G.boru("tirabzan", [(-.5, 0, 0), (.5, 0, 0)], R, n=16, kap=False); G.bit(K, kaynak=True); ver("mob/tirabzan_boru")
    K, G = bas("tirabzan_dikme"); G.boru("tirabzan", [(0, 0, 0), (0, 0, .95)], .018, n=14, kap=False); G.torna("tirabzan", (0, 0, 0), [(0, 0), (.055, 0), (.055, .006), (.050, .010), (.026, .012), (.021, .022), (.018, .026)], n=18); [G.torna("tirabzan", (.040 * math.cos(a), .040 * math.sin(a), .010), [(0, .007), (.0065, .006), (.0065, 0)][::-1], n=6, renk=1.5) for a in (.8, .8 + math.tau / 3, .8 + 2 * math.tau / 3)]; G.bit(K, kaynak=True); ver("mob/tirabzan_dikme")
    K, G = bas("tirabzan_dirsek"); G.boru("tirabzan", [(-.10, 0, 0)] + [(-.06 + .06 * math.sin(a), 0, -.06 + .06 * math.cos(a)) for a in np.linspace(0, math.pi / 2, 9)] + [(0, 0, -.10)], R, n=16, kap=False); halka(G, (-.10, 0, 0), (-.085, 0, 0), .003); halka(G, (0, 0, -.10), (0, 0, -.085), .003); G.bit(K, kaynak=True); ver("mob/tirabzan_dirsek")
    K, G = bas("tirabzan_kapak"); G.torna("tirabzan", (0, 0, 0), [(R, -.02), (R + .002, -.018), (R + .002, 0), (.021, .008), (.012, .014), (0, .016)], n=16, eks="x"); G.bit(K, kaynak=True); ver("mob/tirabzan_kapak")
    K, G = bas("tirabzan_konsol") # boru merkezi orijin, duvar y=+.075 (arkada)
    G.torna("tirabzan", (0, .075, -.055), [(0, 0), (.036, 0), (.036, .005), (.030, .009), (.010, .011)], n=18, eks="y"); G.boru("tirabzan", [(0, .07, -.055), (0, .02, -.055), (0, .004, -.050), (0, 0, -.040), (0, 0, -.022)], .0085, n=10); G.k("tirabzan", (-.03, -.013, -.028), (.03, .013, -.0225), pah=.002, ol=1); [G.torna("tirabzan", (.023 * math.cos(a), .066, -.055 + .023 * math.sin(a)), [(0, .004), (.005, .003), (.005, 0)][::-1], n=6, eks="y", renk=1.5) for a in (.5, .5 + math.tau / 3, .5 + 2 * math.tau / 3)]; G.bit(K, kaynak=True); ver("mob/tirabzan_konsol")
if "pencere" in A: [pencere(t) for t in ("perde", "jaluzi", "kirik")]
if "duvar" in A: duvar()
if "neon" in A: neon()
if "tirabzan" in A: tirabzan()
