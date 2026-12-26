"""Asker donanimi -> oyun/karakter/donanim.glb (tek dosya, her parca ayri dugum, orijini oturma noktasi)
ve oyun/karakter/yuzler.json icine "kisi" listesi (her kisinin govdesi, yuzu, olcusu, tonu, donanim yerlesimi).
blender -b --factory-startup -P blender/karakter/donanim.py [-- yalniz_liste]"""
import sys, os, json; sys.path.insert(0, os.path.abspath(__file__).rsplit("/karakter/", 1)[0] + "/mob"); from dis_arac import *
K = P + "/oyun/karakter/"
def kumas(n=512, t=9): # 25 cm dokuma, dikissiz
    y, x = np.mgrid[0:n, 0:n]; d = np.sin(x * math.tau / 8) * np.sin(y * math.tau / 8); b = fb(n, 4, t, 4); i = fb(n, 50, t + 4, 2); r = np.clip(.62 * (1 + .16 * d + .16 * b + .10 * i), 0, 1); r = r + np.clip((fb(n, 7, t + 9, 3) - .35) * .35, 0, .12)
    return kay(np.repeat(r[..., None], 3, 2), "kumas", "sRGB"), kay(norm(.5 * d + .3 * i, .9), "kumas_n", "Non-Color"), kay(np.stack([np.ones_like(r), np.clip(.86 + .08 * b, .6, 1), 0 * r], 2), "kumas_orm", "Non-Color")
def serit(g, m, f, n, g0, g1, renk=1, kal=.003, ol=.25): # f(t, w) -> konum; ince cift yuzlu serit
    for i in range(n):
        a, b = i / n, (i + 1) / n; V = [f(a, g0, kal), f(b, g0, kal), f(b, g1, kal), f(a, g1, kal)]; L = i * .03; g.yuz(m, V, uv=[(L / ol, 0), ((L + .03) / ol, 0), ((L + .03) / ol, abs(g1 - g0) / ol), (L / ol, abs(g1 - g0) / ol)], renk=renk, sm=True)
        for w in (g0, g1): q = [f(a, w, 0), f(b, w, 0), f(b, w, kal), f(a, w, kal)]; g.yuz(m, q if w == g0 else q[::-1], renk=renk, ol=ol)
def elips(rx, ry, y0=0, eks="z"): return lambda t0, t1: (lambda t, w, k: (lambda a: Vector(((rx + k) * math.sin(a), -(ry + k) * math.cos(a) + y0, w)))(t0 + (t1 - t0) * t))
def parca():
    temiz(); c, n, o = kumas(); mlz("kumas", c=c, n=n, orm=o); mlz("plastik", (.035, .036, .038), .42); mlz("cam", (.010, .011, .013), .06); mlz("metal", (.22, .22, .23), .38, .85); mlz("isik", (.9, .92, .85), .2, isi=.6); kok = bos("donanim"); kn = {}
    def bitir(g): o = g.bit(kok, kaynak=True, aci=40); kn[g.ad] = g.tri
    ko, ac = (.30, .30, .30), (.75, .75, .75)
    # sirt cantasi: orijin = sirta degen yuzun ortasi, +y arkaya
    g = Y("sirt_cantasi"); q = lambda a, b, p=.02, r=1.: g.k("kumas", a, b, pah=p, renk=r, ol=.25)
    q((-.150, .0, -.20), (.150, .125, .19), .035); q((-.140, -.004, .165), (.140, .135, .225), .028, .85); q((-.115, .110, -.18), (.115, .175, .03), .024, .92); q((-.105, .112, .045), (.105, .155, .145), .018, .92); [q((s * .145, .015, -.18), (s * .195, .105, -.01), .018, .9) for s in (-1, 1)]
    for z in (-.075, .09): g.k("kumas", (-.155, -.002, z - .010), (.155, .180 if z < 0 else .160, z + .010), pah=.003, renk=.5, ol=.25)
    for x in (-.07, .07): g.k("kumas", (x - .011, .10, -.19), (x + .011, .182, .19), pah=.003, renk=.5, ol=.25); g.k("plastik", (x - .015, .175, .035), (x + .015, .188, .062), pah=.003)
    g.torna("kumas", (-.155, .065, -.245), [(0, 0), (.055, 0), (.060, .006), (.060, .304), (.055, .31), (0, .31)], n=16, eks="x", renk=.8, ol=.25); [g.torna("kumas", (x, .065, -.245), [(.061, -.010), (.063, -.010), (.063, .010), (.061, .010)], n=16, eks="x", renk=.4, ol=.25) for x in (-.08, .08)]; g.boru("kumas", [(-.03, .06, .22), (-.025, .06, .25), (.025, .06, .25), (.03, .06, .22)], .006, n=6, renk=.5); bitir(g)
    # dizlik: orijin = diz kapagi yuzu; bacak ekseni +y'de .062
    for ad in ("dizlik_sol", "dizlik_sag"):
        g = Y(ad); N, M_ = 10, 9; f = lambda i, j, e=0.: (lambda a, w: Vector(((.066 + e) * math.sin(a), .062 - (.068 + e) * math.cos(a) * (1 - .55 * abs(w) ** 3) + .010 * abs(w) ** 2, w * .098)))((i / N - .5) * 2.0 * (1 - .22 * abs(j / M_ * 2 - 1) ** 3), j / M_ * 2 - 1)
        for e, m, r in ((.006, "kumas", .45),):
            for i in range(N):
                for j in range(M_): g.yuz(m, [f(i, j, e), f(i + 1, j, e), f(i + 1, j + 1, e), f(i, j + 1, e)], renk=r, sm=True, ol=.25)
            for i in range(N): [g.yuz(m, V if s else V[::-1], renk=r) for s, V in ((1, [f(i, 0, 0), f(i + 1, 0, 0), f(i + 1, 0, e), f(i, 0, e)]), (0, [f(i, M_, 0), f(i + 1, M_, 0), f(i + 1, M_, e), f(i, M_, e)]))]
            for j in range(M_): [g.yuz(m, V if s else V[::-1], renk=r) for s, V in ((0, [f(0, j, 0), f(0, j + 1, 0), f(0, j + 1, e), f(0, j, e)][::-1][::-1]), (1, [f(N, j, 0), f(N, j + 1, 0), f(N, j + 1, e), f(N, j, e)]))]
        h = lambda i, j: (lambda a, w: Vector((.074 * math.sin(a), .062 - .080 * math.cos(a) * (1 - .42 * abs(w) ** 2.5), w * .070)))((i / N - .5) * 1.45, j / M_ * 2 - 1) # sert kapak
        for i in range(N):
            for j in range(M_): g.yuz("plastik", [h(i, j), h(i + 1, j), h(i + 1, j + 1), h(i, j + 1)], renk=1, sm=True)
        for z in (-.055, .052): e_ = elips(.068, .070, .062)(-math.pi, math.pi); serit(g, "kumas", lambda t, w, k: e_(t, w, k), 20, z - .012, z + .012, .4)
        bitir(g)
    # atki: boyunda iki dolam + onde ucgen; orijin = boyun merkezi
    g = Y("atki"); r_ = random.Random(4); A_ = 28; Pn = 9
    for kat, (z0, R, rr, egim, fz) in enumerate(((-.022, .083, .026, .10, .3), (.014, .078, .024, -.08, 2.1))):
        H = []
        for i in range(A_):
            a = i * math.tau / A_; w = 1 + .16 * math.sin(a * 5 + fz) + .09 * math.sin(a * 11 + fz * 2); c = Vector((R * math.sin(a), -(R + .008) * math.cos(a) - .004, z0 - egim * R * math.cos(a) + .005 * math.sin(a * 3 + fz))); u = Vector((math.sin(a), -math.cos(a), 0)); H.append([c + (u * math.cos(j * math.tau / Pn) * .72 + Vector((0, 0, 1)) * math.sin(j * math.tau / Pn) * 1.05) * rr * w * (1 + .13 * math.sin(j * 2.3 + a * 7)) for j in range(Pn)])
        for i in range(A_):
            for j in range(Pn): k_ = (i + 1) % A_; l_ = (j + 1) % Pn; g.yuz("kumas", [H[i][j], H[k_][j], H[k_][l_], H[i][l_]], uv=[(i * .08, j * .07), ((i + 1) * .08, j * .07), ((i + 1) * .08, (j + 1) * .07), (i * .08, (j + 1) * .07)], renk=.80 + .18 * math.sin(i * 1.7 + j), sm=True)
    N = 9
    def uc(i, j): t = j / N; g_ = (1 - t) * .062 + .004; x = (i / N * 2 - 1) * g_; return Vector((x + .012 * t, -.104 - .016 * math.cos(x * 22) - .012 * t + .005 * math.sin(i * 1.9 + t * 4), -.018 - .135 * t))
    for i in range(N):
        for j in range(N): V = [uc(i, j), uc(i + 1, j), uc(i + 1, j + 1), uc(i, j + 1)]; g.yuz("kumas", V[::-1], renk=.78 + .16 * math.sin(i * 1.9), sm=True, ol=.25); g.yuz("kumas", [v + Vector((0, .004, 0)) for v in V], renk=.4, ol=.25)
    bitir(g)
    # kol bandi: orijin = ust kol ekseni, bant z boyunca .07, yaricap .055
    g = Y("kol_bandi"); e_ = elips(.055, .055)(-math.pi, math.pi); serit(g, "kumas", lambda t, w, k: e_(t, w, k + .0012 * math.sin(t * 40)), 24, -.034, .034, 1.0, .0025); [serit(g, "kumas", lambda t, w, k: e_(t, w, k + .001), 24, z - .003, z + .003, .45, .0025) for z in (-.031, .031)]; bitir(g)
    # kask gozlugu: orijin = kask ekseni; onde cam, arkada lastik (yaricap 1x: rx .120 ry .140)
    g = Y("kask_gozluk"); rx, ry = .120, .140; f = elips(rx, ry)(-.92, .92); cn = lambda t: .030 * (1 - .30 * abs(2 * t - 1) ** 4); N = 18
    for i in range(N):
        a, b = i / N, (i + 1) / N; bur = lambda t: .016 * math.exp(-((t - .5) / .06) ** 2); V = [f(a, -cn(a) + bur(a), .016), f(b, -cn(b) + bur(b), .016), f(b, cn(b), .016), f(a, cn(a), .016)]; g.yuz("cam", V, sm=True)
        for s in (0, 1): w = (lambda t: cn(t)) if s else (lambda t: -cn(t) + bur(t)); d = .007 if s else -.007; V = [f(a, w(a), .020), f(b, w(b), .020), f(b, w(b) + d, .017), f(a, w(a) + d, .017)]; g.yuz("plastik", V if s else V[::-1], sm=True); V = [f(a, w(a) + d, .017), f(b, w(b) + d, .017), f(b, w(b) + d * .7, 0), f(a, w(a) + d * .7, 0)]; g.yuz("plastik", V if s else V[::-1], renk=.8, sm=True)
    for s in (0, 1): t = float(s); V = [f(t, -.026, 0), f(t, -.026, .017), f(t, .026, .017), f(t, .026, 0)]; g.yuz("plastik", V[::-1] if s else V)
    e_ = elips(rx, ry)(.90, math.tau - .90); serit(g, "kumas", lambda t, w, k: e_(t, w + .012 * math.sin(t * math.pi), k), 26, -.016, .016, .42); bitir(g)
    # gunes gozlugu: orijin = iki goz ortasi, cam duzlemi y=0
    g = Y("gozluk"); N = 8
    for s in (-1, 1):
        f = lambda i, j, e=0.: (lambda x, z: Vector((s * (.033 + x), .010 * ((.033 + x) / .06) ** 2 * 1.6 - e, z)))((i / N * 2 - 1) * .0275 * (1 - .10 * (j / 4 * 2 - 1 < 0)), (j / 4 * 2 - 1) * .0195 * (1 - .35 * (i / N * 2 - 1) ** 4) - .003 * (i / N))
        for i in range(N):
            for j in range(4): V = [f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)]; g.yuz("cam", V if s > 0 else V[::-1], sm=True); g.yuz("plastik", V[::-1] if s > 0 else V)
        ç = [f(i, 0, .001) for i in range(N + 1)] + [f(N, j, .001) for j in range(1, 5)] + [f(i, 4, .001) for i in range(N - 1, -1, -1)] + [f(0, j, .001) for j in (3, 2, 1, 0)]; g.boru("plastik", ç, .0016, n=5, kap=False); g.boru("plastik", [(s * .0600, .012, .004), (s * .0690, .020, .005), (s * .0755, .075, .004), (s * .0750, .098, -.004)], .0022, n=5)
    g.boru("plastik", [(-.008, -.001, .006), (0, -.004, .009), (.008, -.001, .006)], .0018, n=5); bitir(g)
    # kask feneri: orijin = kaskin sag yan yuzu (disari -x)
    g = Y("kask_feneri"); g.k("plastik", (-.010, -.030, -.014), (.004, .034, .014), pah=.003); g.torna("plastik", (-.022, .036, 0), [(0, 0), (.012, .001), (.013, .006), (.013, .060), (.016, .066), (.016, .080), (.013, .082)], n=14, eks="y"); g.torna("isik", (-.022, -.0435, 0), [(.0128, 0), (0, .001)], n=14, eks="y"); [g.torna("plastik", (-.022, y, 0), [(.0135, 0), (.0150, .001), (.0150, .006), (.0135, .007)], n=14, eks="y", renk=1.5) for y in (.012, .024)]; bitir(g)
    # telsiz: orijin = yelek yuzu (disari -y)
    g = Y("telsiz"); g.k("kumas", (-.034, -.040, -.075), (.034, .002, .035), pah=.006, renk=.9, ol=.25); g.k("plastik", (-.027, -.034, .02), (.027, -.004, .075), pah=.005); g.torna("plastik", (.014, -.019, .073), [(.008, 0), (.007, .016), (0, .017)], n=10); g.torna("plastik", (-.015, -.019, .073), [(.0055, 0), (.0050, .03), (.0032, .035), (.0030, .20), (0, .203)], n=8); g.k("kumas", (-.036, -.042, -.012), (.036, .002, .008), pah=.002, renk=.45, ol=.25); g.boru("plastik", [(.02, -.030, .07), (.05, -.034, .085), (.066, -.022, .05), (.060, -.010, -.03)], .0035, n=6); bitir(g)
    # kese: yelege ek cift sarjor kesesi
    g = Y("kese")
    for x in (-.040, .040): g.k("kumas", (x - .036, -.046, -.070), (x + .036, .002, .050), pah=.008, renk=.95, ol=.25); g.k("kumas", (x - .038, -.050, .010), (x + .038, .002, .062), pah=.007, renk=.82, ol=.25); g.k("kumas", (x - .010, -.053, -.035), (x + .010, -.044, .055), pah=.002, renk=.45, ol=.25); g.k("plastik", (x - .012, -.057, -.012), (x + .012, -.050, .008), pah=.002)
    bitir(g)
    # bacak kilifi: orijin = sag uylugun dis yuzu (disari -x), bacak ekseni +x'te .085
    g = Y("bacak_kilifi"); g.k("kumas", (-.012, -.055, -.10), (.004, .055, .09), pah=.004, renk=.6, ol=.25); g.k("kumas", (-.046, -.034, -.115), (-.008, .034, .045), pah=.010, renk=.8, ol=.25); g.k("plastik", (-.040, -.020, .040), (-.012, .050, .078), pah=.006); g.k("plastik", (-.038, .018, .060), (-.014, .052, .125), pah=.007); g.k("kumas", (-.049, -.012, .03), (-.008, .010, .085), pah=.003, renk=.45, ol=.25)
    for z in (-.075, .055): e_ = elips(.088, .092)(-math.pi, math.pi); serit(g, "kumas", lambda t, w, k: e_(t, w, k) + Vector((.085, 0, 0)), 22, z - .013, z + .013, .4)
    g.k("kumas", (-.010, -.016, .085), (0, .016, .22), pah=.002, renk=.45, ol=.25); bitir(g); ver("karakter/donanim"); print("DONANIM", kn)
if __name__ == "__main__" and "yalniz_liste" not in sys.argv: parca()
