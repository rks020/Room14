"""Asker donanimi -> oyun/karakter/donanim.glb (tek dosya, her parca ayri dugum, orijini oturma noktasi)
ve oyun/karakter/yuzler.json icine "kisi" listesi (her kisinin govdesi, yuzu, olcusu, tonu, donanim yerlesimi).
blender -b --factory-startup -P blender/karakter/donanim.py [-- yalniz_liste]"""
import sys, os, json; sys.path.insert(0, os.path.abspath(__file__).rsplit("/karakter/", 1)[0] + "/mob"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from dis_arac import *; from mathutils import Quaternion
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
    temiz(); c, n, o = kumas(); mlz("kumas", c=c, n=n, orm=o); mlz("plastik", (.022, .022, .023), .62); mlz("cam", (.010, .011, .013), .06); mlz("vizorcam", (.10, .13, .15), .05, alfa=.30, ciftyuz=True); mlz("metal", (.22, .22, .23), .38, .85); mlz("isik", (.9, .92, .85), .2, isi=.6); kok = bos("donanim"); kn = {}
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
        g = Y(ad); N, M_ = 10, 9; f = lambda i, j, e=0.: (lambda a, w: Vector(((.066 + e) * math.sin(a), .062 - (.068 + e) * math.cos(a) * (1 - .22 * abs(w) ** 3) + .010 * abs(w) ** 2, w * .098)))((i / N - .5) * 2.0 * (1 - .22 * abs(j / M_ * 2 - 1) ** 3), j / M_ * 2 - 1)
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
    for kat, (z0, R, rr, egim, fz) in enumerate(((-.022, .083, .026, .10, .3), (.006, .079, .025, -.02, 2.1))):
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
    g.k("kumas", (-.010, -.016, .085), (0, .016, .22), pah=.002, renk=.45, ol=.25); bitir(g); bas_parca(bitir); ver("karakter/donanim"); print("DONANIM", kn)
# --- basa oturan parcalar (kabuk.py): konumlari modelin kokeninde, yer() birim donusum verir
def bas_kabuk(govde): # asker_1 ya da operator basinin yumusatilmis yuzeyi
    from kabuk import Kabuk, bvh; e = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=K + govde + ".glb"); y = [o for o in bpy.data.objects if o not in e]; o = next(q for q in y if q.type == "MESH" and q.vertex_groups); op = govde == "operator"; dz = .061 if op else 0
    b = bvh(o, lambda t, k, c: "Clavicle" not in k and "Spine" not in k and t in ("face", "mask", "eyes", "helmet", "pouch") and c.y < .06 and c.z < (1.80 if t in ("face", "mask", "eyes") else 1.665 + dz) and (t != "pouch" or c.y < -.075) and (op or t != "face" or c.z < 1.735))
    kask = bvh(o, lambda t, k, c: t == "helmet" and k == "Head"); [bpy.data.objects.remove(q) for q in y]; [bpy.data.materials.remove(m) for m in list(bpy.data.materials) if m not in MAT.values()]
    F = Kabuk(b, (0, -.012, 0), "sil", (-.20, .20), (1.545 if not op else 1.560, 1.72 + dz), h=.005, yum=2); H = Kabuk(kask, (0, -.022, 1.722 if op else 1.70), "kur", (-math.pi * .1, math.pi * .1), (.02, .1535), h=.009, yum=1); q = (H.R[0] + H.R[-1]) / 2; H.R[0] = H.R[-1] = q; H.R[:, -3:] = H.R[:, -3:].mean(); return F, H, dz
def bas_parca(bitir):
    from kabuk import elips as El, kose as Ko
    def ek(g, m, bm, renk=1, ol=.25): # bmesh -> yapici
        for f in bm.faces: g.yuz(m, [v.co.copy() for v in f.verts], renk=renk, ol=ol, sm=True)
        bm.free()
    ay = lambda L: L + [(-u, w) for u, w in L[::-1] if u] # sag yarim -> tam cevre
    def disk(g, m, F, u, w, o, prof, renk=1, n=18): # yuzeye dik torna: prof [(r, disari)]
        c = F.p(u, w, o); nn = F.nor(u, w); q = nn.to_track_quat("Z", "Y").to_matrix().to_4x4(); q.translation = c; H = [[q @ Vector((r * math.cos(i * math.tau / n), r * math.sin(i * math.tau / n), z)) for i in range(n)] for r, z in prof]
        for a, b in zip(H, H[1:]):
            for i in range(n): k = (i + 1) % n; g.yuz(m, [a[i], a[k], b[k], b[i]], renk=renk, sm=True, ol=.25)
        g.yuz(m, H[-1], renk=renk, ol=.25)
    def kayis(g, F, w, u0, u1, renk=.35, h=.008): ek(g, "kumas", F.yama(El(((u0 + u1) / 2, w), abs(u1 - u0) / 2, h, 8), ofs=.004, h=.010, kal=.003), renk)
    F1, H1, _ = bas_kabuk("asker_1"); F0, H0, d0 = bas_kabuk("operator")
    def celik(ad, F, d): # delikli celik yarim maske
        g = Y(ad); D = Ko(ay([(0, 1.664 + d), (.022, 1.652 + d), (.060, 1.656 + d), (.092, 1.650 + d), (.090, 1.615 + d), (.066, 1.582 + d), (.030, 1.564 + d), (0, 1.560 + d)]), (0, 1.612 + d)); ku = lambda u, w: .006 * max(0, 1 - abs(u) / .025); ek(g, "metal", F.yama(D, ofs=.005, kub=ku))
        for r in range(6):
            for i in range(-5, 6):
                u, w = (i + .5 * (r % 2)) * .0112, 1.576 + d + r * .0108
                if D.g(u * 1.14, 1.612 + d + (w - 1.612 - d) * 1.16)[0] < 1: ek(g, "plastik", F.yama(El((u, w), .0034, .0034), ofs=.0056, h=.0034, kal=0, kub=ku), .4)
        ek(g, "plastik", F.yama(D, [Ko([(a * .955, 1.612 + d + (b - 1.612 - d) * .91) for a, b in D.K], (0, 1.612 + d))], ofs=.0068, h=.0045, kal=.002, kub=ku), .8); [disk(g, "metal", F, s * u, w + d, .006 + ku(u, 0), [(.0042, 0), (.004, .0016), (.002, .0026)], n=10) for s in (-1, 1) for u, w in ((.080, 1.643), (.078, 1.614), (.052, 1.580))]; [kayis(g, F, 1.636 + d, s * .085, s * .165) for s in (-1, 1)]; bitir(g)
    def solunum(ad, F, d): # kaucuk yarim yuz solunum maskesi, iki yassi suzgec
        g = Y(ad); D = Ko(ay([(0, 1.674 + d), (.014, 1.668 + d), (.040, 1.640 + d), (.060, 1.612 + d), (.050, 1.578 + d), (.024, 1.562 + d), (0, 1.559 + d)]), (0, 1.612 + d)); ku = lambda u, w: .016 * math.exp(-(u / .034) ** 2 - ((w - 1.610 - d) / .030) ** 2); ek(g, "plastik", F.yama(D, ofs=.004, kub=ku, kal=.006), 1.6); disk(g, "plastik", F, 0, 1.606 + d, .018, [(.020, 0), (.020, .010), (.017, .013), (.0, .013)], 2.2); [disk(g, "metal", F, 0, 1.606 + d, .0315, [(.006, 0), (.005, .002)], n=10)]
        for s in (-1, 1): disk(g, "plastik", F, s * .044, 1.600 + d, .006, [(.017, -.004), (.017, .012), (.034, .013), (.036, .016), (.036, .028), (.033, .031), (.0, .031)], 2.2, 22); disk(g, "kumas", F, s * .044, 1.600 + d, .0372, [(.029, -.001), (.029, .0008)], .8, 22); [kayis(g, F, w + d, s * .050, s * .17) for w in (1.640, 1.592)]
        bitir(g)
    def sargi(ad, F, d): # burnun ustune cekilmis bez: kivrimli
        g = Y(ad); D = Ko(ay([(0, 1.676 + d), (.030, 1.668 + d), (.080, 1.660 + d), (.150, 1.664 + d), (.188, 1.660 + d), (.188, 1.566 + d), (.100, 1.560 + d), (.050, 1.553 + d), (0, 1.550 + d)]), (0, 1.612 + d)); ku = lambda u, w: .0035 * math.sin((w - 1.6) * 260 + 9 * math.cos(u * 14) + u * 30) + .003 * math.sin((w - 1.6) * 120 + u * 45 + 1); ek(g, "kumas", F.yama(D, ofs=.0085, h=.0052, kub=ku, kal=.008), .85); ek(g, "kumas", F.yama(Ko(ay([(0, 1.681 + d), (.030, 1.673 + d), (.080, 1.665 + d), (.184, 1.669 + d), (.184, 1.654 + d), (.080, 1.648 + d), (.030, 1.655 + d), (0, 1.663 + d)]), (0, 1.668 + d)), ofs=.0115, h=.006, kal=.006), .62); bitir(g)
    celik("maske_celik", F1, 0); solunum("maske_solunum", F1, 0); sargi("maske_sargi", F1, 0); celik("op_celik", F0, d0); sargi("op_sargi", F0, d0)
    ez = 1.747; eu = .033
    # operator: tam yuz gaz maskesi
    g = Y("op_gaz"); D = Ko(ay([(0, 1.779), (.050, 1.779), (.082, 1.768), (.094, 1.735), (.080, 1.680), (.058, 1.640), (.026, 1.622), (0, 1.619)]), (0, 1.70)); C_2 = [El(F0.uw(s * .034, ez), .0275, .0215, 2.6, s * -10) for s in (-1, 1)]; ku = lambda u, w: .012 * math.exp(-(u / .034) ** 2 - ((w - 1.668) / .030) ** 2); ek(g, "plastik", F0.yama(D, C_2, ofs=.007, kub=ku, kal=.006), 1.7)
    for c in C_2: ek(g, "cam", F0.yama(El(c.c, .029, .023, 2.6), ofs=.0095, h=.006, kal=0)); ek(g, "metal", F0.yama(El(c.c, .0305, .0245, 2.6), [c], ofs=.012, h=.004, kal=.005))
    disk(g, "plastik", F0, 0, 1.662, .015, [(.021, 0), (.021, .010), (.018, .014), (0, .014)], 2.2); disk(g, "plastik", F0, -.046, 1.655, .006, [(.020, -.004), (.020, .012), (.034, .013), (.035, .016), (.035, .052), (.032, .056), (.0, .056)], 2.4, 22); disk(g, "metal", F0, -.046, 1.655, .062, [(.026, -.001), (.025, .001), (0, .001)], n=20); [kayis(g, F0, w, s * .078, s * .17) for s in (-1, 1) for w in (1.760, 1.690)]; bitir(g)
    # operator: kaska takili saydam balistik vizor
    g = Y("op_vizor"); V = El((0, 1.738), .128, .062, 5); R0 = F0.R.copy(); F0.R = np.maximum(F0.R, .150); ek(g, "vizorcam", F0.yama(V, ofs=.020, h=.009, kal=.004), 1); ek(g, "plastik", F0.yama(El((0, 1.738), .131, .065, 5), [El((0, 1.739), .123, .0555, 5)], ofs=.0215, h=.0055, kal=.007), 1); ek(g, "plastik", F0.yama(Ko([(-.131, 1.803), (.131, 1.803), (.131, 1.789), (-.131, 1.789)]), ofs=.024, h=.008, kal=.012), 1.3); [disk(g, "metal", F0, s * .136, 1.790, .012, [(.019, -.01), (.019, .010), (.016, .013), (0, .013)]) for s in (-1, 1)]; F0.R = R0; bitir(g)
    # operator: gozde kalin cerceveli toz gozlugu
    g = Y("op_gozluk"); V = El((0, ez), .066, .0225, 3.6); ek(g, "cam", F0.yama(V, ofs=.012, h=.006, kal=0)); ek(g, "plastik", F0.yama(El((0, ez), .072, .0285, 3.6), [V], ofs=.016, h=.0045, kal=.014), 1.8); [ek(g, "kumas", F0.yama(El((s * .125, ez), .055, .010, 8), ofs=.008, h=.010, kal=.004), .5) for s in (-1, 1)]; bitir(g)
    # operator: kask ortusu (bez) + lastik bant + cirtli yama
    g = Y("op_ortu"); al_ = lambda u: .052 + .012 * (1 + math.cos(u * 10)) / 2; N = 40; B_ = [(-math.pi * .1 + math.pi * .2 * i / N) for i in range(N + 1)]; bm = H0.yama(None, ofs=.007, h=.0085, kal=0, kapali=True, kub=lambda u, w: .0022 * math.sin(u * 95 + w * 60) + .0016 * math.sin(w * 210 - u * 40)); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().z < 1.795 + .006 * math.sin(math.atan2(f.calc_center_median().x, -f.calc_center_median().y) * 3)], context="FACES"); ek(g, "kumas", bm, .9)
    bant = H0.yama(None, ofs=.0105, h=.0045, kal=0, kapali=True); bmesh.ops.delete(bant, geom=[f for f in bant.faces if not 1.822 < f.calc_center_median().z < 1.846], context="FACES"); ek(g, "kumas", bant, .35)
    if True: q = H0.p(0, .1535, .006); g.torna("kumas", tuple(q), [(.010, -.001), (0, .001)], n=12, renk=.9, ol=.25)
    bitir(g)
    # operator: omuz yastigi (ust kol ekseninde), kasik levhasi, bomba keseleri, sirt tupu
    for ad, s in (("op_omuz_sol", 1), ("op_omuz_sag", -1)):
        g = Y(ad)
        N, M_ = 14, 12; R_ = lambda w: (.0725 + .006 * math.sin(max(0, min(1, (w + .085) / .15)) * math.pi)) * (1 if w < .045 else math.cos((w - .045) / .062 * 1.15)) + .004 * (w < -.03) + .003 * (w < .012)
        def f(i, j, e=0.): a = (-1.3 + 2.6 * i / N) * (1 - .25 * max(0, (.02 - j / M_) / .02) * 0); w = -.085 + .185 * j / M_; return Vector((s * (R_(w) + e) * math.cos(a), (R_(w) + e) * math.sin(a), w))
        for e, m, r in ((0, "kumas", .92),):
            for i in range(N):
                for j in range(M_): V = [f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)]; g.yuz(m, V if s > 0 else V[::-1], renk=r * (1 if 3 < j < 9 else .85), sm=True, ol=.25)
            for i in range(N): V = [f(i, 0, -.012), f(i + 1, 0, -.012), f(i + 1, 0), f(i, 0)]; g.yuz(m, V if s > 0 else V[::-1], renk=.5, ol=.25)
            for j in range(M_): [g.yuz(m, V if (s > 0) == (k > 0) else V[::-1], renk=.5, ol=.25) for k, i in ((-1, 0), (1, N)) for V in ([f(i, j), f(i, j, -.012), f(i, j + 1, -.012), f(i, j + 1)],)]
        for j0 in (1, 4, 7):
            for i in range(N): h = lambda i, q, e=.0022: (lambda a, w: Vector((s * (R_(w) + e) * math.cos(a), (R_(w) + e) * math.sin(a), w)))(-1.3 + 2.6 * i / N, -.085 + .185 * (j0 + q) / M_); V = [h(i, 0), h(i + 1, 0), h(i + 1, .7), h(i, .7)]; g.yuz("kumas", V if s > 0 else V[::-1], renk=.42, sm=True, ol=.25)
        bitir(g)
    g = Y("op_kasik"); [g.k("kumas", (-w / 2, -.022, z), (w / 2, .0, z + h), pah=.010, renk=.9, ol=.25) for w, z, h in ((.20, -.02, .09), (.17, -.12, .11), (.12, -.17, .07))]; [g.k("kumas", (-.088, -.0245, z), (.088, -.019, z + .016), pah=.002, renk=.45, ol=.25) for z in (-.075, -.035, .02)]; bitir(g)
    g = Y("op_bomba")
    for x in (-.062, 0, .062): g.torna("kumas", (x, -.028, -.055), [(0, 0), (.025, 0), (.027, .005), (.027, .075), (.022, .078)], n=14, renk=.9, ol=.25); g.torna("metal", (x, -.028, .020), [(.021, 0), (.021, .012), (.015, .024), (0, .026)], n=14); g.k("kumas", (x - .008, -.060, -.02), (x + .008, -.0, .050), pah=.003, renk=.5, ol=.25)
    g.k("kumas", (-.092, -.008, -.060), (.092, .002, .015), pah=.003, renk=.6, ol=.25); bitir(g)
    g = Y("op_tup")
    for x in (-.062, .062): g.torna("metal", (x, .070, -.20), [(0, 0), (.040, .004), (.052, .02), (.054, .03), (.054, .30), (.046, .335), (.022, .350), (.018, .375), (0, .376)], n=20); [g.torna("plastik", (x, .070, z), [(.0555, 0), (.057, .002), (.057, .022), (.0555, .024)], n=20) for z in (-.13, .05)]
    g.k("plastik", (-.10, -.002, -.16), (.10, .024, .14), pah=.008); g.k("plastik", (-.030, .045, .160), (.030, .090, .200), pah=.008); g.boru("plastik", [(-.062, .07, .178), (0, .105, .195), (.062, .07, .178)], .010, n=8); g.boru("plastik", [(.02, .08, .195), (.05, .075, .25), (.09, .02, .27)], .012, n=8); bitir(g)
if __name__ == "__main__" and "yalniz_liste" not in sys.argv: parca()

# --- oturtma: govde ve yuz agindan olcup her parcanin dinlenme uzayindaki yerini verir (4x4, blender eksenleri) ---
_ag = {}
def ag(ad): # (nokta, malzeme adi, baskin kemik) + BVH + kemik basi
    if ad in _ag: return _ag[ad]
    from mathutils.bvhtree import BVHTree
    temiz(); bpy.ops.import_scene.gltf(filepath=K + ad + ".glb"); a = next(o for o in bpy.data.objects if o.type == "ARMATURE"); m = next(o for o in bpy.data.objects if o.type == "MESH" and o.vertex_groups); M_ = m.matrix_world
    v = [M_ @ q.co for q in m.data.vertices]; kem = [m.vertex_groups[max(q.groups, key=lambda x: x.weight).group].name for q in m.data.vertices]; mal = [""] * len(v)
    for p in m.data.polygons:
        for i in p.vertices: mal[i] = m.data.materials[p.material_index].name.split(".")[0]
    T = lambda f: BVHTree.FromPolygons(v, [tuple(p.vertices) for p in m.data.polygons if f(m.data.materials[p.material_index].name)])
    yan = lambda t: BVHTree.FromPolygons(v, [tuple(p.vertices) for p in m.data.polygons if m.data.materials[p.material_index].name.startswith("uniform") and all(kem[i].startswith("Bip01 " + t) for i in p.vertices)])
    _ag[ad] = dict(L=yan("L"), R=yan("R"), v=np.array([q[:] for q in v]), kem=np.array(kem), mal=np.array(mal), b={b.name: a.matrix_world @ b.head_local for b in a.data.bones}, tum=T(lambda q: not q.startswith("face")), kask=T(lambda q: q.startswith("helmet")), yuz=T(lambda q: q.startswith("face"))); return _ag[ad]
def TRS(o, X=(1, 0, 0), Z=(0, 0, 1), s=(1, 1, 1)): X, Z = Vector(X).normalized(), Vector(Z).normalized(); Y_ = Z.cross(X).normalized(); X = Y_.cross(Z); M_ = Matrix((X, Y_, Z)).transposed().to_4x4() @ Matrix.Diagonal((*s, 1)); M_.translation = o; return M_
def uzuv(A, b0, b1, t, yari): # kemik ekseninde t'de kesit: merkez, eksen, yaricaplar (x: yanlara, y: one arkaya)
    p, q = A["b"][b0], A["b"][b1]; z = (p - q).normalized(); x = Vector((1, 0, 0)); x = (x - z * x.dot(z)).normalized(); y = z.cross(x); c = p.lerp(q, t); N = []
    for h in (-yari, -yari / 2, 0, yari / 2, yari):
        for i in range(24): a = i * math.tau / 24; d = x * math.cos(a) + y * math.sin(a); k = A[b0[6]].ray_cast(c + z * h + d * .15, -d, .15)[0]; k and N.append(((k - c).dot(x), (k - c).dot(y)))
    N = np.array(N); a, b = N.max(0), N.min(0); return c + x * float(a[0] + b[0]) / 2 + y * float(a[1] + b[1]) / 2, x, z, float(a[0] - b[0]) / 2, float(a[1] - b[1]) / 2
KEMIK = dict(sirt_cantasi="Spine2", dizlik_sol="L Calf", dizlik_sag="R Calf", atki="Neck", kol_bandi="L UpperArm", kask_gozluk="Head", gozluk="Head", kask_feneri="Head", telsiz="Spine2", kese="Spine2", bacak_kilifi="R Thigh", maske_celik="Head", maske_solunum="Head", maske_sargi="Head", op_celik="Head", op_sargi="Head", op_gaz="Head", op_vizor="Head", op_gozluk="Head", op_ortu="Head", op_omuz_sol="L UpperArm", op_omuz_sag="R UpperArm", op_kasik="Pelvis", op_bomba="Spine2", op_tup="Spine2")
def yer(govde, yuz, ad):
    A = ag(govde); B = A["b"]; b = lambda q: B["Bip01 " + q]; V_ = A["v"]; ka = "_k" in govde
    if ad.startswith("maske_") or ad in ("op_celik", "op_sargi", "op_gaz", "op_vizor", "op_gozluk", "op_ortu"): return Matrix() # yerinde modellendi
    if ad.startswith("op_omuz"): k = "L" if ad.endswith("sol") else "R"; c, x, z, rx, ry = uzuv(A, f"Bip01 {k} UpperArm", f"Bip01 {k} Forearm", .26, .05); return TRS(c, x, z, ((rx + .002) / .070, (ry + .002) / .070, 1.1))
    if ad in ("op_kasik", "op_bomba"):
        x0, z0, gn = (0, .93, .08) if ad == "op_kasik" else (0, 1.20, .08); y = min(q.y for dx in (-gn, 0, gn) for dz in (-.05, 0, .04) for q in (A["tum"].ray_cast(Vector((x0 + dx, -.5, z0 + dz)), Vector((0, 1, 0)))[0],) if q); return TRS((x0, y + .006, z0))
    if ad == "op_tup": s = (abs(V_[:, 0]) < .13) & (V_[:, 2] > 1.10) & (V_[:, 2] < 1.45); return TRS((0, float(np.sort(V_[s][:, 1])[-12]) + (.012), 1.27))
    if ad == "sirt_cantasi": s = (abs(V_[:, 0]) < .13) & (V_[:, 2] > 1.10) & (V_[:, 2] < 1.42); y = np.sort(V_[s][:, 1])[-12]; return TRS((0, y - .012, 1.255 if not ka else 1.225), s=(.92 if ka else 1,) * 3)
    if ad.startswith("dizlik"): k = "L" if ad.endswith("sol") else "R"; c, x, z, rx, ry = uzuv(A, f"Bip01 {k} Calf", f"Bip01 {k} Foot", .02, .07); sx, sy = (rx + .003) / .066, (ry + .006) / .068; return TRS(c - z.cross(x) * (.062 * sy + .004), x, z, (sx, sy, 1.05))
    if ad == "atki": return TRS(b("Neck") + Vector((0, -.008, .012)), s=(1.06, 1.12, .95) if not ka else (.95, 1.04, .9))
    if ad == "kol_bandi": c, x, z, rx, ry = uzuv(A, "Bip01 L UpperArm", "Bip01 L Forearm", .60, .035); return TRS(c, x, z, ((rx + .004) / .055, (ry + .004) / .055, 1))
    if ad in ("kask_gozluk", "kask_feneri"):
        z = float(V_[A["mal"] == "helmet"][:, 2].max()) - (.082 if ad == "kask_gozluk" else .10); s = (A["mal"] == "helmet") & (abs(V_[:, 2] - z) < .022); h = V_[s]; x0, x1, y0, y1 = h[:, 0].min(), h[:, 0].max(), h[:, 1].min(), h[:, 1].max()
        if ad == "kask_gozluk": return TRS(((x0 + x1) / 2, (y0 + y1) / 2, z), s=((x1 - x0 + .006) / .240, (y1 - y0 + .006) / .280, 1))
        p = A["kask"].ray_cast(Vector((-.4, (y0 + y1) / 2 - .035, z)), Vector((1, 0, 0))); n = p[1]; n = n if n.x < 0 else -n; X = -n; Z = Vector((0, 0, 1)) - X * X.z; return TRS(p[0], X, Z)
    if ad == "gozluk":
        F = ag(yuz) if yuz else A; g = (B["Bip01 LEye"] + B["Bip01 REye"]) / 2 if "Bip01 LEye" in B else None; y = 1e9
        for dx in (-.055, -.035, -.02, -.006, 0, .006, .02, .035, .055):
            for dz in (-.012, 0, .012, .02):
                h = F["yuz"].ray_cast(Vector((dx, -.4, g.z + dz)), Vector((0, 1, 0)))
                if h[0]: y = min(y, h[0].y - .016 * ((abs(dx) / .06) ** 2) + (.006 if abs(dx) < .012 else 0))
        return TRS((0, y - .005, g.z + .002), s=(1.0 if ka else 1.06,) * 3)
    if ad in ("telsiz", "kese"):
        x, z = dict(operator=dict(telsiz=(.11, 1.33), kese=(-.10, 1.18)), asker_1=dict(telsiz=(.10, 1.33), kese=(-.10, 1.16)), asker_2=dict(telsiz=(-.10, 1.21), kese=(.02, 1.21)), asker_3=dict(telsiz=(.10, 1.25), kese=(-.075, 1.19)), asker_k1=dict(telsiz=(.10, 1.28), kese=(-.085, 1.21)), asker_k2=dict(telsiz=(.10, 1.28), kese=(-.085, 1.21)))[govde][ad]
        h = [q for dx in (-.03, 0, .03) for dz in (-.04, 0, .03) for q in (A["tum"].ray_cast(Vector((x + dx, -.5, z + dz)), Vector((0, 1, 0)))[0],) if q]; X = np.array([[q.x, q.z, 1] for q in h]); k = np.linalg.lstsq(X, np.array([q.y for q in h]), rcond=None)[0]; n = Vector((k[0], -1, k[1])).normalized(); y = min(q.y for q in h); y = max(y, float(np.median([q.y for q in h])) - .02); return TRS((x, y + .006, z), (n.cross(Vector((0, 0, 1))) * -1)[:], Vector((0, 0, 1)) - n * n.z, (.92 if ka else 1,) * 3)
    if ad == "bacak_kilifi": c, x, z, rx, ry = uzuv(A, "Bip01 R Thigh", "Bip01 R Calf", .42, .09); sx = (rx + .004) / .088; return TRS(c - x * .085 * sx, x, z, (sx, (ry + .004) / .092, 1))
def dugum(ad): # glb'den kemik dinlenme matrisleri (oyun eksenleri)
    import struct; d = open(K + ad + ".glb", "rb").read(); J = json.loads(d[20:20 + struct.unpack("<I", d[12:16])[0]]); N = J["nodes"]; G = {}
    def gez(i, U): n = N[i]; q = n.get("rotation", (0, 0, 0, 1)); L = Matrix(np.array(n["matrix"]).reshape(4, 4).T.tolist()) if "matrix" in n else Matrix.Translation(n.get("translation", (0, 0, 0))) @ Quaternion((q[3], *q[:3])).to_matrix().to_4x4() @ Matrix.Diagonal((*n.get("scale", (1, 1, 1)), 1)); G[n.get("name")] = U @ L; [gez(c, G[n.get("name")]) for c in n.get("children", ())]
    [gez(i, Matrix()) for i in J["scenes"][0]["nodes"]]; return G
C_ = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1))); _dg = {}
def kayit(govde, yuz, ad, renk): # oyuna: kemik yerelinde 12 sayi = Basis sutunlari x,y,z + konum
    G = _dg.setdefault(govde, None) or dugum(govde); _dg[govde] = G; M_ = G["Bip01 " + KEMIK[ad]].inverted() @ (C_ @ yer(govde, yuz, ad) @ C_.inverted()); return {"ad": ad, "kemik": "Bip01 " + KEMIK[ad], "yer": [round(M_[r][s], 5) for s in range(4) for r in range(3)], "renk": renk}

SI, HA, KU, GR, KI, YE, LA, KA = (.09, .09, .10), (.22, .21, .145), (.44, .37, .27), (.19, .20, .22), (.36, .045, .04), (.145, .17, .11), (.08, .11, .19), (.17, .13, .09)
HARF = dict(A=["atki"], S=["sirt_cantasi"], D=["dizlik_sol", "dizlik_sag"], d=["dizlik_sag"], B=["kol_bandi"], G=["kask_gozluk"], O=["gozluk"], F=["kask_feneri"], T=["telsiz"], K=["kese"], H=["bacak_kilifi"], c=["maske_celik"], s=["maske_solunum"], r=["maske_sargi"])
# ad, govde, yuz, boy, en, ten, yas, tarif, uniform tonu, techizat tonu, kask tonu, donanim (harf: renk)
KISI = [
 ("Kaya", "1", "", 1.00, 1.02, "acik", 35, "gri maske, gozluk gozde, kulaklik", (1, 1, 1), (1, 1, 1), (1, 1, 1), dict(D=SI)),
 ("Sahin", "1", "m1", 1.02, 1.03, "gizli", 30, "zeytin maske ustune delikli celik cene maskesi, gozluk kaskta", (.95, 1.08, .82), (1, 1.05, .8), (.95, 1.08, .8), dict(c=HA, H=HA, K=HA)),
 ("Gece", "1", "m2", .98, 1.00, "gizli", 30, "siyah maske, cift suzgecli solunum maskesi, gozluk gozde", (.55, .55, .58), (.6, .6, .62), (.55, .55, .58), dict(s=SI, D=SI, F=SI)),
 ("Akrep", "1", "m3", 1.03, 1.05, "gizli", 30, "yuzu kum rengi bezle sarili, gozluk kaskta", (1.75, 1.45, 1.02), (1.6, 1.35, 1.), (1.7, 1.42, 1.), dict(r=KU, A=KU, H=KU)),
 ("Demir", "1", "02", 1.04, 1.06, "esmer", 38, "esmer, tam sakal", (1.35, 1.2, .9), (1.2, 1.1, .85), (1.3, 1.18, .9), dict(A=HA, K=KA)),
 ("Orhan", "1", "06", 1.05, 1.03, "koyu", 32, "koyu tenli, temiz yuz", (.8, .85, 1.05), (.8, .8, .9), (.8, .85, 1.05), dict(G=SI, B=KI)),
 ("Tarik", "1", "07", .97, .98, "esmer", 29, "esmer, keci sakal", (1.05, 1.12, .9), (1, 1, 1), (1.05, 1.12, .9), dict(F=SI, T=SI)),
 ("Selim", "1", "10", .96, .97, "bugday", 27, "ince biyik, kazinmis", (1.5, 1.32, 1.), (1, .95, .8), (1.5, 1.32, 1.), dict(O=SI, D=KU)),
 ("Emre", "1", "12", 1.01, .99, "acik", 24, "genc, kirli sakal", (1.15, 1.15, 1.15), (.8, .8, .8), (1.15, 1.15, 1.15), dict(B=LA, H=SI)),
 ("Kenji", "1", "15", .96, .98, "acik", 31, "dogu asyali, siyah sac", (.7, .72, .78), (.75, .75, .8), (.7, .72, .78), dict(G=GR, K=SI)),
 ("Rafi", "1", "16", .99, 1.04, "koyu", 36, "koyu tenli, kazinmis, cene sakali", (1.0, 1.1, .78), (1.3, 1.15, .85), (1.0, 1.1, .78), dict(D=HA, T=HA)),
 ("Baran", "1", "19", 1.02, 1.00, "bugday", 33, "yanik ten, siyah sac, kirli sakal", (1.6, 1.35, .95), (.75, .72, .68), (1.6, 1.35, .95), dict(A=SI, G=KU)),
 ("Tuna", "1", "23", 1.00, 1.05, "bugday", 40, "koyu keci sakal", (.85, .85, .85), (1.2, 1.1, .9), (.6, .6, .62), dict(O=SI, H=KA)),
 ("Isa", "1", "26", 1.03, 1.02, "koyu", 37, "koyu tenli, biyik ve keci sakal", (1.2, 1.25, .95), (1, 1, .9), (1.2, 1.25, .95), dict(A=YE, F=SI)),
 ("Rustu", "1", "28", .97, 1.06, "acik", 50, "50 yas, kir keci sakal", (1, 1, 1.12), (.9, .9, 1), (.75, .75, .85), dict(K=GR, B=KI)),
 ("Volkan", "2", "03", 1.03, 1.06, "acik", 39, "kel, kirli sakal", (1, 1, 1), (1, 1, 1), (1, 1, 1), dict(A=HA, O=SI)),
 ("Nazim", "2", "08", .99, 1.03, "acik", 50, "50 yas, kasta yara izi", (.88, .88, .9), (.7, .72, .75), (.8, .8, .85), dict(G=SI, H=SI)),
 ("Alev", "2", "13", .98, .96, "acik", 23, "genc, kizil, ince yuz", (1.12, 1.08, 1), (1.15, 1.1, 1), (1.12, 1.08, 1), dict(S=HA)),
 ("Burak", "2", "14", 1.01, 1.05, "acik", 34, "genis yuz, hafif kirli sakal", (.92, 1, .9), (.85, .95, .75), (.92, 1, .9), dict(F=SI, B=YE)),
 ("Cemal", "2", "18", .96, .97, "acik", 55, "zayif, kir sac, kasta yara", (1, .95, .88), (.9, .85, .8), (1, .95, .88), dict(A=GR, T=GR)),
 ("Viktor", "2", "22", 1.05, 1.00, "acik", 36, "soluk, uzun yuz, kirli sakal", (.85, .9, 1), (.65, .68, .75), (.7, .75, .85), dict(G=GR, S=SI)),
 ("Yavuz", "2", "24", 1.02, 1.04, "acik", 32, "kazinmis, yanakta yara", (1.1, 1.1, 1.1), (1, 1, 1), (.6, .6, .6), dict(H=HA, B=SI)),
 ("Ozan", "2", "25", 1.00, .98, "acik", 26, "kumral, temiz yuz", (1.05, 1.08, .92), (1.2, 1.12, .9), (1.05, 1.08, .92), dict(O=SI, F=SI, T=HA)),
 ("Henrik", "2", "27", .98, 1.02, "acik", 48, "sari-kir sac, kirli sakal", (.95, .92, .85), (.8, .75, .65), (1.25, 1.12, .85), dict(A=KU, G=KU)),
 ("Komutan", "3", "", 1.02, 1.02, "acik", 45, "ozgun yuz, bordo bere", (1, 1, 1), (1, 1, 1), (1, 1, 1), dict(T=SI, B=KI)),
 ("Hakki", "3", "01", .98, 1.05, "acik", 58, "yasli, kir tam sakal", (.9, .9, .9), (.9, .9, .9), (.35, .8, 1.2), dict(A=GR, K=SI)),
 ("Remzi", "3", "04", .97, 1.03, "acik", 46, "biyik, acik alin", (1.1, 1.08, 1), (1.4, 1.2, .9), (.55, 1.1, .8), dict(S=HA, D=HA)),
 ("Mert", "3", "05", 1.01, .99, "acik", 30, "kumral, biyik ve keci sakal", (1.12, 1.12, 1.12), (.7, .7, .7), (.3, .4, .5), dict(O=SI, D=SI)),
 ("Kadir", "3", "09", .96, 1.00, "acik", 60, "60 yas, kir sac, temiz yuz", (.85, .88, 1), (.9, .9, 1), (1, 1, 1), dict(H=SI)),
 ("Boris", "3", "11", 1.05, 1.06, "acik", 38, "kalin kas, yanakta yara", (1.05, 1.02, .92), (1.2, 1.1, .85), (.4, .4, .45), dict(A=KA, H=KA)),
 ("Galip", "3", "17", 1.00, 1.06, "acik", 56, "kel, iri, yasli", (.95, .95, 1.05), (.8, .8, .8), (.35, 1.0, .9), dict(K=GR, T=SI)),
 ("Fikret", "3", "20", .99, 1.04, "acik", 50, "saci dokulmus, 50 yas", (1.08, 1.1, .95), (1, 1.05, .8), (.5, 1.0, .5), dict(B=YE, S=YE)),
 ("Lars", "3", "21", 1.03, .96, "acik", 22, "genc, sarisin", (.88, .92, 1.05), (.7, .72, .8), (.3, .7, 1.6), dict(D=GR, A=LA)),
 ("Jin", "1", "29", .97, .97, "bugday", 23, "genc, dogu asyali, siyah percem", (1.25, 1.2, 1.05), (.7, .7, .7), (.75, .75, .75), dict(B=GR, T=GR)),
 ("Malik", "1", "30", 1.04, 1.06, "koyu", 34, "koyu tenli, iri, kirli sakal", (.7, .78, .62), (.75, .8, .65), (.7, .78, .62), dict(O=SI, K=HA)),
 ("Yusuf", "1", "31", .98, 1.03, "esmer", 30, "yuvarlak yuz, cene cizgisi sakal", (1.45, 1.4, 1.2), (1.1, 1.05, .9), (1.45, 1.4, 1.2), dict(A=GR, H=GR)),
 ("Halid", "1", "32", 1.02, 1.05, "esmer", 42, "gur kara sakal, kalin kas", (.9, .95, 1.0), (1.2, 1.1, .85), (.9, .95, 1.0), dict(F=SI, A=KA)),
 ("Kofi", "1", "33", 1.03, .96, "koyu", 25, "cok koyu tenli, ince yuz", (1.15, 1.25, .8), (1.1, 1.2, .8), (1.15, 1.25, .8), dict(G=SI, T=KU)),
 ("Rahmi", "1", "34", .99, 1.05, "bugday", 41, "genis yuz, koyu kirli sakal", (.75, .75, .75), (1.3, 1.2, .95), (1.2, 1.1, .85), dict(G=KU, D=GR)),
 ("Kerim", "2", "35", 1.02, .99, "acik", 28, "kizil kahve sac, temiz yuz", (1.02, 1.0, .85), (.75, .75, .7), (.75, .85, .65), dict(A=YE, K=SI)),
 ("Nihat", "2", "36", 1.04, .96, "acik", 44, "cokuk yanakli, hafif kirli sakal", (.9, .92, 1.02), (1.1, 1.05, .9), (.9, .92, 1.02), dict(T=SI, H=GR, B=KI)),
 ("Sinan", "3", "37", 1.00, 1.03, "acik", 29, "kestane sac, koyu kirli sakal", (.92, .96, .85), (1, 1.05, .85), (.45, 1.0, .7), dict(K=HA, B=YE)),
 ("Murat", "3", "38", .98, 1.05, "acik", 47, "kizarik yuz, kirli sakal", (1.02, .98, .9), (.8, .78, .7), (.6, .5, .9), dict(S=GR, H=GR)),
 ("Onur", "3", "39", 1.03, 1.01, "acik", 26, "dik sac, kasta yara", (.98, 1.0, 1.1), (.6, .6, .65), (.25, .55, .35), dict(A=SI, D=YE)),
 ("Astrid", "k2", "k01", 1.02, 1.00, "acik", 28, "sarisin, yani kazinmis, kasta yara", (1, 1, 1), (1, 1, 1), (1, 1, 1), dict(d=SI, T=SI)),
 ("Amina", "k1", "k02", 1.00, 1.00, "koyu", 31, "koyu tenli, kisa siyah sac", (1.3, 1.2, .9), (1.1, 1.05, .9), (1.3, 1.2, .9), dict(G=SI, H=KA)),
 ("Linh", "k1", "k03", .96, .97, "bugday", 27, "guneydogu asyali, toplanmis sac", (.98, 1.02, .9), (.9, 1, .8), (.98, 1.02, .9), dict(F=SI, B=YE)),
 ("Hale", "k1", "k04", .98, 1.03, "acik", 52, "50 yas, sac orgusu", (.75, .78, .85), (.8, .8, .85), (.75, .78, .85), dict(K=SI)),
 ("Irina", "k1", "k05", 1.01, .97, "acik", 29, "soluk ten, koyu orgu", (1.1, 1.1, 1.1), (.7, .7, .7), (.7, .7, .7), dict(G=GR, d=GR)),
 ("Deirdre", "k2", "k06", .99, .98, "acik", 26, "kizil sac, cil", (1.2, 1.12, .92), (1.2, 1.15, .85), (1.4, .6, .5), dict(A=YE)),
 ("Zehra", "k1", "k07", 1.00, 1.02, "bugday", 40, "kaska alti kum sargi", (1.5, 1.3, .95), (1.4, 1.2, .9), (1.5, 1.3, .95), dict(S=KU, G=KU)),
 ("Freya", "k2", "k08", 1.03, 1.02, "acik", 25, "sari topuz, yuz boyasi", (1.0, 1.02, .82), (.9, 1., .75), (.9, .9, .9), dict(d=HA, B=SI)),
 ("Mei", "k2", "k09", .95, .97, "acik", 30, "dogu asyali, siyah sac", (.7, .7, .75), (.7, .7, .75), (.6, .4, .5), dict(T=SI, K=SI)),
 ("Rosa", "k1", "k10", .98, 1.01, "acik", 35, "kizil kahve topuz, yanakta yara", (1.05, 1, .9), (1.2, 1, .8), (1.05, 1, .9), dict(A=KA, F=SI, T=HA)),
 ("Greta", "k2", "k11", .99, 1.03, "acik", 54, "50 yas, kul sarisi sac", (.85, .85, .95), (.8, .8, .9), (.35, .5, 1.2), dict(A=GR, B=KI)),
 ("Elena", "k2", "k12", 1.02, .98, "bugday", 33, "siyah toplanmis sac, sert hat", (.95, .92, .82), (.7, .68, .62), (.3, .3, .35), dict(d=SI, O=SI)),
 ("Defne", "k1", "k13", .96, .98, "acik", 24, "siyah percem, genc", (.9, 1.05, .8), (1.1, 1.05, .85), (.9, 1.05, .8), dict(T=SI, B=LA)),
 ("Nadia", "k1", "k14", 1.01, .99, "bugday", 29, "bugday ten, yana taranmis sac", (.65, .7, .85), (.65, .7, .8), (.65, .7, .85), dict(A=LA, K=SI)),
]
# operator.glb kullanan roller: ad, rol, boy, en, tarif, tonlar (uniform, pouch, helmet, mask, face), gece gorusu kalsin mi, takilacak mob parcasi ({"kask"|"kalkan": ad}), zirh rengi, donanim
OPER = [
 ("K1", "kalkanli", 1.00, 1.00, "gece gorus gozlugu, siyah kar maskesi", (1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1), 1, "kalkan", None, [("op_kasik", SI), ("kol_bandi", KI)]),
 ("K2", "kalkanli", 1.03, 1.04, "saydam vizor, omuz yastigi", (.62, .72, 1.05), (.65, .7, .9), (.62, .72, 1.05), (.7, .8, 1.2), (1.25, 1.15, 1.08), 0, "kalkan_2", None, [("op_vizor", SI), ("op_omuz_sol", LA), ("op_omuz_sag", LA), ("telsiz", LA)]),
 ("K3", "kalkanli", .98, 1.02, "tam yuz gaz maskesi, bomba keseleri", (1.05, 1.15, .75), (.95, 1.0, .7), (1.05, 1.15, .75), (.6, .65, .5), (.8, .7, .6), 0, "kalkan_3", None, [("op_gaz", YE), ("op_bomba", HA), ("kol_bandi", YE)]),
 ("K4", "kalkanli", 1.01, 1.05, "bez kask ortusu, delikli celik maske", (1.7, 1.45, 1.05), (1.45, 1.25, .95), (1, .95, .85), (1.5, 1.3, 1.0), (1.05, .9, .75), 0, "kalkan_4", None, [("op_ortu", KU), ("op_celik", KU), ("op_kasik", KU), ("op_omuz_sol", KU)]),
 ("K5", "kalkanli", 1.04, 1.00, "koyu ten, toz gozlugu kaskta degil gozde, yuzu sarili", (1.3, 1.3, 1.35), (.7, .7, .75), (1.3, 1.3, 1.35), (.5, .5, .5), (.38, .32, .28), 0, "kalkan_2", None, [("op_gozluk", SI), ("op_sargi", GR), ("op_bomba", SI)]),
 ("K6", "kalkanli", .97, 1.03, "koyu ten, kahverengi kask ortusu, acik goz, kask feneri", (.8, .62, .5), (.9, .75, .6), (.8, .7, .6), (.45, .36, .28), (.42, .35, .30), 0, "kalkan_4", None, [("op_ortu", KA), ("telsiz", KA), ("op_omuz_sag", KA), ("kask_feneri", SI)]),
 ("A1", "agir", 1.00, 1.00, "dort lensli kask, kursuni zirh", (1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1), 0, "zirh_kask", (1, 1, 1), []),
 ("A2", "agir", 1.04, 1.05, "egri siyah vizor, lacivert zirh", (.6, .7, 1.05), (.7, .75, .9), (1, 1, 1), (.6, .7, 1), (1, 1, 1), 0, "zirh_kask_2", (.62, .75, 1.10), [("kol_bandi", KI)]),
 ("A3", "agir", .99, 1.06, "dar yarikli kule kask, pasli kizil zirh", (.9, .75, .6), (.9, .7, .55), (1, 1, 1), (.8, .6, .5), (1, 1, 1), 0, "zirh_kask_3", (1.30, .62, .45), [("op_tup", SI)]),
 ("A4", "agir", 1.02, 1.03, "iki yuvarlak camli solunum kaski, zeytin zirh, sirt tupu", (1.05, 1.15, .75), (.95, 1, .7), (1, 1, 1), (1, 1.1, .8), (1, 1, 1), 0, "zirh_kask_4", (.85, 1.05, .60), [("op_tup", YE)]),
 ("A5", "agir", 1.05, 1.02, "kafesli kask, kum rengi zirh", (1.6, 1.4, 1.0), (1.4, 1.2, .9), (1, 1, 1), (1.4, 1.2, .9), (1, 1, 1), 0, "zirh_kask_5", (1.90, 1.55, 1.05), [("kol_bandi", SI)]),
 ("A6", "agir", 1.01, 1.04, "ibikli T yarikli kask, simsiyah zirh", (.5, .5, .52), (.5, .5, .52), (1, 1, 1), (.5, .5, .5), (1, 1, 1), 0, "zirh_kask_6", (.42, .42, .45), [("op_tup", SI)]),
]
def operler():
    T3 = lambda t: [round(float(x), 3) for x in t]; L = []
    for ad, rol, boy, en, tarif, u, p, h, mk, fc, gg, parca_, zr, D in OPER:
        mp = f"{P}/oyun/mob/{parca_}.glb"; assert os.path.exists(mp), mp; q = dict(ad=ad, rol=rol, govde="operator", yuz="", cinsiyet="erkek", boy=boy, en=en, tarif=tarif, ton=dict(uniform=T3(u), pouch=T3(p), helmet=T3(h), mask=T3(mk), face=T3(fc)), gece_gorus=bool(gg), donanim=[kayit("operator", "", a, T3(r)) for a, r in D])
        if rol == "agir": q["kask"] = parca_; q["zirh_renk"] = T3(zr)
        else: q["kalkan"] = parca_
        L.append(q)
    assert len({q["ad"] for q in L}) == len(L); return L
def liste():
    Y_ = json.load(open(K + "yuzler.json")); L = []; T3 = lambda t: [round(float(x), 3) for x in t]
    for ad, g, y, boy, en, ten, yas, tarif, u, p, h, D in KISI:
        g = "asker_" + g; y = "yuz_" + y if y else ""; assert not y or os.path.exists(K + y + ".glb"), y
        assert not ({"G", "F"} & set(D) and g in ("asker_3", "asker_k2")) and not ("S" in D and g == "asker_1") and not ({"D", "d"} & set(D) and g == "asker_2"), ad
        L.append(dict(ad=ad, govde=g, yuz=y, cinsiyet="kadin" if "_k" in g else "erkek", boy=boy, en=en, ten=ten, yas=yas, tarif=tarif, ton=dict(uniform=T3(u), pouch=T3(p), helmet=T3(h)), donanim=[kayit(g, y, q, T3(r)) for k, r in D.items() for q in HARF[k]]))
    assert len({(q["yuz"] or q["govde"]) for q in L}) == len(L) == len({q["ad"] for q in L}) >= 55
    for q in L: # eski tablo: yalniz erkek yuzleri eklenir; kadin govdeleri ayri anahtarda (kod "asker_k1"i 1 sanir)
        if q["cinsiyet"] == "erkek" and q["yuz"]:
            if q["yuz"] not in Y_["govde"][q["govde"]]: Y_["govde"][q["govde"]].append(q["yuz"]); Y_["esleme"].append([q["govde"], q["yuz"]])
        if q["yuz"]: Y_["yuz"].setdefault(q["yuz"], q["tarif"])
    Y_["govde_kadin"] = {g: [q["yuz"] for q in L if q["govde"] == g] for g in ("asker_k1", "asker_k2")}; Y_["kisi"] = L; Y_["operator"] = operler(); s = json.dumps(Y_, ensure_ascii=False, indent=1); import re
    s = re.sub(r"\[\s*(-?[\d.e-]+(?:,\s*-?[\d.e-]+)*)\s*\]", lambda m: "[" + re.sub(r"\s+", "", m[1]).replace(",", ", ") + "]", s); json.loads(s); open(K + "yuzler.json.yeni", "w").write(s); os.replace(K + "yuzler.json.yeni", K + "yuzler.json"); print("KISI", len(L), "parca", sum(len(q["donanim"]) for q in L))
if __name__ == "__main__": liste()
