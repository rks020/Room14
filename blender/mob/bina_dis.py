"""Meridyen Kulesi dis gorunusu -> oyun/mob/bina_dis.glb ve silueti binalar -> oyun/mob/bina_siluet.glb
blender -b --factory-startup -P blender/mob/bina_dis.py   Olculer src/hikaye.cpp Sinema::kule ile ayni (W 13, D 9, KH 3.6, 15 kat + parapet)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from dis_arac import *
W, D, H = 13., 9., 3.6; U = 15 * H
def cephe(): # (ad, bay sayisi, genislik, yerel->dunya): u yatay, v derinlik (disari +), z
    return [("on", 12, 2 * W, lambda u, v, z: (-W + u, -D - v, z)), ("yan", 8, 2 * D, lambda u, v, z: (W + v, -D + u, z))]
def kur():
    temiz(); random.seed(14); c, n, o = beton(); mlz("beton", c=c, n=n, orm=o); mc, mn, mo = metal(); mlz("metal", c=mc, n=mn, orm=mo); ic, sn = ic_atlas()
    mlz("cam_sonuk", c=sn, pur=.07); mlz("kat_isik", (1, 1, 1), .25, isire=ic, isi=1.5); mlz("flas", (1, .80, .45), .3, isi=9); mlz("uyari", (1, .03, .01), .3, isi=14); mlz("klima", (.34, .34, .32), .55); mlz("zemin_isik", (.70, .86, .95), .2, isi=1.0, isire=None); mlz("tas", (.05, .05, .055), .22); mlz("led", (.75, .92, 1), .3, isi=5)
    kok = bos("bina_dis"); G = Y("govde"); Cm = Y("camlar"); K = {}
    # cekirdek kutle (cephe duzleminin .45 gerisinde), arka ve sol yuz duz
    G.k("beton", (-W, -D + .45, 0), (W - .45, D, U), yok="zZ"); 
    for f in range(1, 15): # arka ve sol: basit serit pencereler
        z = f * H
        for x in range(-11, 12, 4): Cm.k("cam_sonuk", (x - 1.2, D, z + .9), (x + 1.2, D + .03, z + 2.9), yok="yzZxX")
        G.k("beton", (-W - .12, -D, z - .14), (-W, D + .12, z + .14), yok="X"); G.k("beton", (-W - .12, D, z - .14), (W, D + .12, z + .14), yok="y")
        for y in range(-7, 9, 4): Cm.k("cam_sonuk", (-W - .03, y - 1.2, z + .9), (-W, y + 1.2, z + 2.9), yok="XyYzZ")
    for ad, B, L, T in cephe():
        g = L / B; on = ad == "on"
        def kt(m, a, b, **q): G.k(m, T(*a), T(*b), **q)
        # dusey kolonlar: her ucuncude genis, asagi inen ana kolon
        for i in range(B + 1):
            u = i * g; ana = i % 3 == 0 if on else i % 4 == 0; hw, v = (.27, .42) if ana else (.13, .20); kose = i in (0, B); u = min(max(u, hw - (.12 if kose else 0)), L - hw + (.12 if kose else 0)); kt("beton", (u - hw, -.45, 0 if ana else H), (u + hw, v, U + (.9 if ana else .2)), pah=.05, renk=.95 if ana else .82, yok="z")
            if ana: kt("metal", (u - .03, v, H), (u + .03, v + .05, U), ol=1, yok="zZ"); 
        for f in range(1, 16): # kat silmesi + parapet kusagi
            z = f * H; kt("beton", (0, -.45, z - .30), (L, .10, z + .16), renk=1.0, alt=.55, pah=0); kt("beton", (-.02, .10, z - .06), (L + .02, .26, z + .06), renk=1.1, alt=.5); kt("metal", (0, .26, z - .075), (L, .275, z - .045), yok="zZxX", ol=1)
        for f in range(1, 15):
            z = f * H
            for i in range(B):
                a, b = i * g + (.27 if (i % (3 if on else 4)) == 0 else .13), (i + 1) * g - (.27 if ((i + 1) % (3 if on else 4)) == 0 else .13); z0, z1 = z + .92, z + 3.18; bal = on and i in (1, 10) and 2 <= f <= 13; s = random.random
                # denizlik alti panel: iki girintili prekast yuz
                if not bal: kt("beton", (a, -.45, z + .16), (b, -.06, z0), renk=.78, alt=.5, yok="zZ"); kt("beton", (a + .14, -.06, z + .30), (b - .14, -.02, z0 - .16), renk=.92, alt=.62); kt("beton", (a - .02, -.45, z0 - .02), (b + .02, .08, z0 + .05), renk=1.15, alt=.7)
                else: z0 = z + .18
                kt("beton", (a, -.45, z1), (b, -.10, z + 3.3), renk=.6, yok="Z") # lento
                # dograma
                v0, v1 = -.36, -.28; e = .055; orta = (a + b) / 2 + (0 if i % 2 else .18)
                for q in ((a, z0, a + e, z1), (b - e, z0, b, z1), (a + e, z0, b - e, z0 + e), (a + e, z1 - e, b - e, z1), (orta - .03, z0 + e, orta + .03, z1 - e)): kt("metal", (q[0], v0, q[1]), (q[2], v1, q[3]), ol=1, yok="Y" if on else "x")
                if not bal: kt("metal", (a + e, v0, z + 2.55), (b - e, v1 - .015, z + 2.60), ol=1, yok="xXY")
                h = random.randrange(16); uv = hucre(h); 
                Cm.yuz("cam_sonuk", [T(a, -.345, z0), T(b, -.345, z0), T(b, -.345, z1), T(a, -.345, z1)], uv=uv)
                yan = f == 14 or s() < .34
                if yan:
                    if f == 14: sira = i if on else 12 + i; ks = Y(f"kat_14_p{sira:02d}"); K.setdefault(14, []).append(ks); h = random.choice((8, 9, 11, 12, 13, 14, 15)); rk = 1.0
                    else: ks = K.setdefault(f, [Y(f"kat_{f}")])[0]; rk = random.choice((1., .8, .55, .35))
                    ks.yuz("kat_isik", [T(a + e, -.342, z0 + e), T(b - e, -.342, z0 + e), T(b - e, -.342, z1 - e), T(a + e, -.342, z1 - e)], uv=hucre(h if f == 14 else random.randrange(8) if s() < .62 else 8 + random.randrange(8)))
                if bal: # balkon: doseme, korkuluk, ayirici
                    kt("beton", (a - .1, -.1, z - .02), (b + .1, 1.15, z + .14), pah=.03, renk=.95, alt=.5)
                    for w_, r_ in ((1.10, .028), (.95, .012), (.55, .012)): G.boru("metal", [T(a - .06, .1, z + .1 + w_), T(a - .06, 1.1, z + .1 + w_), T(b + .06, 1.1, z + .1 + w_), T(b + .06, .1, z + .1 + w_)], r_, n=5)
                    for j in range(5): u = a - .06 + (b - a + .12) * j / 4; kt("metal", (u - .018, 1.08, z + .14), (u + .018, 1.12, z + 1.2), ol=1, yok="zZ")
                    kt("cam_sonuk", (a + .02, 1.085, z + .22), (b - .02, 1.09, z + .98), yok="zZxX") if f % 3 else kt("metal", (a + .02, 1.085, z + .22), (b - .02, 1.10, z + .98), yok="zZxX", ol=1)
                elif s() < .16: # klima dis unitesi + konsol + hortum
                    u = a + .15 + s() * max(.05, b - a - 1.1); kt("klima", (u, -.02, z + .22), (u + .82, .32, z + .80), pah=.025, renk=.8 + .3 * s(), alt=.5); G.torna("metal", T(u + .33, .322, z + .51), [(.24, 0), (.24, .012), (.20, .016), (.05, .010), (0, .012)], n=14, eks="y") if on else None
                    for j in range(5): kt("metal", (u + .60, .32, z + .32 + j * .09), (u + .76, .328, z + .345 + j * .09), yok="Y", ol=1)
                    for w_ in (.08, .70): kt("metal", (u + w_, -.02, z + .17), (u + w_ + .04, .36, z + .215), ol=1)
                    G.boru("metal", [T(u + .80, .10, z + .4), T(u + .92, .06, z + .4), T(u + .92, .02, z + .1), T(u + .92, .02, z - 1.2 - 2 * s())], .016, n=5, renk=1.6)
        # yagmur borusu: cephe boyu, kelepceli
        for i in ((2, 8) if on else (3,)):
            u = i * g + .22; G.boru("metal", [T(u, .26, U + .3), T(u, .30, U - .1), T(u, .30, .9), T(u, .42, .5)], .06, n=8)
            for f in range(1, 15): kt("metal", (u - .08, .1, f * H + 1.7), (u + .08, .37, f * H + 1.76), ol=1)
        # yatay kablo tavasi + kablolar (yan)
        if not on: kt("metal", (.8, .28, H + .55), (1.05, .36, U - 1), ol=1); 
        # tac: parapet, havalandirma izgaralari
        kt("beton", (0, -.45, U + .16), (L, .02, U + 1.5), renk=.85, alt=.6); kt("beton", (-.1, -.5, U + 1.5), (L + .1, .16, U + 1.64), pah=.03, renk=1.15); 
        for i in range(B):
            a, b = i * g + .34, (i + 1) * g - .34
            for j in range(5): kt("metal", (a, -.0, U + .45 + j * .17), (b, .09, U + .50 + j * .17), ol=1, yok="zxX")
    # --- giris kati: tas kaplama, camekan, doner kapi, sacak
    for ad, B, L, T in cephe():
        g = L / B; on = ad == "on"
        for i in range(B):
            a, b = i * g, (i + 1) * g; cam = on and 2 <= i <= 9
            if cam:
                G.k("tas", T(a, -.45, 0), T(b, -.05, .35), ol=1); 
                for u in (a + .30, (a + b) / 2): G.k("metal", T(u - .035, -.35, .35), T(u + .035, -.22, 3.3), ol=1)
                G.k("metal", T(a, -.35, 2.35), T(b, -.22, 2.43), ol=1)
            else:
                for j in range(3): G.k("tas", T(a + .012, -.45, j * 1.1 + .012), T(b - .012, -.06, (j + 1) * 1.1 - .012), pah=.012, renk=.8 + .5 * random.random(), yok="Y" if on else "x")
        if not on: 
            for i in (2, 5): G.k("metal", T(i * g + .25, -.1, 0), T(i * g + 2., -.03, 2.7), ol=1); [G.k("metal", T(i * g + .32, -.03, .25 + j * .16), T(i * g + 1.93, .0, .33 + j * .16), ol=1, renk=1.4) for j in range(14)] # kepenk
    # lobi: camin arkasinda aydinlik ic mekan
    Z = Y("zemin_isik"); n_ = 512; y, x = np.mgrid[0:n_, 0:n_] / n_; t = np.clip(.30 + .55 * np.exp(-(y - .92) ** 2 * 7) , 0, 1); t = np.where(y < .14, .35 + .4 * np.exp(-((x * 8) % 1 - .5) ** 2 * 14), t)
    for q in range(8): t = np.where((np.abs(x - (q + .5) / 8) < .012) & (y > .12), t * .45, t); t = np.where((np.abs(x - (q + .5) / 8) < .035) & (np.abs(y - .93) < .008), 1.6, t)
    t = np.where((np.abs(x - .5) < .16) & (y < .36) & (y > .13), t * .28, t); t = np.where((np.abs(x - .5) < .165) & (np.abs(y - .365) < .008), 1.3, t); t = np.where((np.abs(x - .5) < .055) & (np.abs(y - .62) < .05), 1.2, t); [None for _ in ()]
    for q in (.2, .29, .74): t = np.where((np.abs(x - q) < .022) & (y < .22 + .5 * 0) & (y > .12), t * .3, t)
    im = kay(np.clip(t, 0, 1.5)[..., None] * np.array([.70, .86, .95]) * .8, "lobi", "sRGB"); mlz("zemin_isik", (1, 1, 1), .2, isi=1.1, isire=im); Z.yuz("zemin_isik", [(-W + 2 * W / 6 - .0, -D + .40, .3), (W - 2 * W / 6, -D + .40, .3), (W - 2 * W / 6, -D + .40, 3.3), (-W + 2 * W / 6, -D + .40, 3.3)], uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
    for i in range(5): a = -.9 + i * .45; G.k("metal", (a - .02, -D - .30, .02), (a + .02, -D + .1, 2.4), ol=1)
    G.torna("metal", (0, -D - .1, 2.4), [(1.15, 0), (1.15, .35), (1.05, .40), (0, .40)], n=24); G.torna("metal", (0, -D - .1, 0), [(1.2, 0), (1.2, .03), (0, .03)], n=24); [G.boru("metal", [(1.05 * math.cos(q), -D - .1 + 1.05 * math.sin(q), 0), (1.05 * math.cos(q), -D - .1 + 1.05 * math.sin(q), 2.4)], .03, n=6) for q in [math.tau * j / 8 for j in range(8)]]
    G.k("beton", (-6.6, -D - 2.6, 3.05), (6.6, -D + .2, 3.35), pah=.04, renk=1.05, alt=.8); G.k("metal", (-6.7, -D - 2.72, 2.98), (6.7, -D - 2.58, 3.42), pah=.02, ol=1); G.k("metal", (-6.7, -D - 2.6, 2.98), (-6.58, -D, 3.42), ol=1); G.k("metal", (6.58, -D - 2.6, 2.98), (6.7, -D, 3.42), ol=1); LL = Y("sacak_isik")
    for x in (-5, -3, -1, 1, 3, 5): LL.torna("led", (x, -D - 1.35, 3.045), [(0, 0), (.13, 0)][::-1], n=14); G.torna("metal", (x, -D - 1.35, 3.03), [(.17, .02), (.17, 0), (.13, 0), (.13, .02)], n=14)
    LL.k("led", (-6.4, -D - 2.735, 3.02), (6.4, -D - 2.722, 3.05), yok="Y")
    for x in (-6.2, 6.2): G.boru("metal", [(x, -D - 2.4, 0), (x, -D - 2.4, 3.05)], .09, n=12); G.torna("metal", (x, -D - 2.4, 0), [(.2, 0), (.2, .03), (.1, .05)], n=14); G.boru("metal", [(x, -D - 2.3, 3.4), (x, -D - .1, 5.0)], .025, n=6)
    for i in range(3): G.k("tas", (-6.8 + i * .3, -D - 3.4 + i * .32, 0), (6.8 - i * .3, -D + .1, .045 * (i + 1)), renk=1.3, ol=2)
    for x in (-9.5, 9.5): G.k("beton", (x - 1.6, -D - 1.5, 0), (x + 1.6, -D - .7, .55), pah=.04); G.k("tas", (x - 1.5, -D - 1.4, .5), (x + 1.5, -D - .8, .57), renk=.35)
    # --- cati: merdiven kulesi, kuleler, depo, tabela iskeleti, anten
    G.k("beton", (-W + .3, -D + .3, U + .1), (W - .3, D - .1, U + .3), renk=.7, yok="z"); G.k("beton", (2, -1, U), (9, 6, U + 4.2), pah=.06, renk=.85, alt=.6, yok="z"); G.k("beton", (1.8, -1.2, U + 4.2), (9.2, 6.2, U + 4.45), pah=.04)
    for i in range(6): G.k("metal", (2.6 + i * 1.05, -1.06, U + 1.4), (3.45 + i * 1.05, -1.0, U + 3.4), ol=1)
    for x in (-10.5, -7.6): G.k("klima", (x, -2, U + .8), (x + 2.4, 2.2, U + 3.0), pah=.05, renk=.7, alt=.4); G.torna("metal", (x + 1.2, -.9, U + 3.0), [(.85, 0), (.85, .5), (.78, .5), (.78, .1), (0, .1)], n=20); G.torna("metal", (x + 1.2, 1.1, U + 3.0), [(.85, 0), (.85, .5), (.78, .5), (.78, .1), (0, .1)], n=20); [G.k("metal", (x + .1, -2.05, U + 1. + j * .22), (x + 2.3, -2.0, U + 1.1 + j * .22), ol=1) for j in range(8)]
    G.torna("metal", (-3.4, 3.2, U + 1.4), [(0, 0), (1.35, 0), (1.35, 2.3), (1.2, 2.55), (0, 2.8)], n=24, ol=2); [G.k("metal", (-3.4 + a - .06, 3.2 + b - .06, U), (-3.4 + a + .06, 3.2 + b + .06, U + 1.4), ol=1) for a in (-.9, .9) for b in (-.9, .9)]
    for x in np.linspace(-8.4, 8.4, 9): G.k("metal", (x - .05, -D + .55, U + .3), (x + .05, -D + .65, U + 5.0), ol=1); G.boru("metal", [(x, -D + .6, U + 4.4), (x, -D + 2.6, U + .3)], .04, n=5)
    for z in (1.75, 3.2, 4.9): G.k("metal", (-8.6, -D + .53, U + z), (8.6, -D + .63, U + z + .08), ol=1)
    A = (5.5, 2.5); z0 = U + 4.4; h = 13.; hw = lambda t: .55 * (1 - t) + .10; kö = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for a, b in kö: G.boru("metal", [(A[0] + a * hw(0), A[1] + b * hw(0), z0), (A[0] + a * hw(1), A[1] + b * hw(1), z0 + h)], .045, n=5)
    for j in range(13):
        t, t2 = j / 13, (j + 1) / 13
        for q in range(4): a, b = kö[q], kö[(q + 1) % 4]; p = lambda e, s_: (A[0] + e[0] * hw(s_), A[1] + e[1] * hw(s_), z0 + h * s_); G.boru("metal", [p(a, t), p(b, t2)], .02, n=4, kap=False); G.boru("metal", [p(a, t2), p(b, t2)], .02, n=4, kap=False)
    G.boru("metal", [(*A, z0 + h - .5), (*A, z0 + h + 4)], .05, n=6)
    for z, a in ((5, .4), (7.5, 2.2), (9.5, 4.1)): G.torna("klima", (A[0] + .75 * math.cos(a), A[1] + .75 * math.sin(a), z0 + z), [(0, -.35), (.13, -.35), (.13, .35), (0, .35)], n=10)
    G.torna("klima", (A[0] - .8, A[1] - .5, z0 + 3), [(0, 0), (.55, .16), (.62, .28)], n=18, eks="y"); G.torna("klima", (A[0] - .8, A[1] - .5, z0 + 3), [(.62, .28), (.55, .15), (0, -.02)], n=18, eks="y")
    Q = Y("uyari_isik"); 
    for x, y, z in ((*A, z0 + h + 4.05), (A[0] + .5, A[1], z0 + h * .5), (-W + .4, -D + .4, U + 1.75), (W - .4, -D + .4, U + 1.75)): Q.torna("uyari", (x, y, z), [(.0, 0), (.13, 0), (.15, .12), (.10, .24), (0, .28)], n=10)
    Fl = Y("flas"); T = cephe()[0][3]; g = 2 * W / 12
    for i in (2, 5, 8, 9): z = 14 * H; Fl.yuz("flas", [T(i * g + .32, -.338, z + .98), T((i + 1) * g - .32, -.338, z + .98), T((i + 1) * g - .32, -.338, z + 3.1), T(i * g + .32, -.338, z + 3.1)])
    for q in (G, Cm, Z, LL, Q, Fl): q.bit(kok)
    for f in range(1, 14): K[f][0].bit(kok)
    k14 = bos("kat_14", kok); [q.bit(k14) for q in sorted(K[14], key=lambda q: q.ad)]; ver("mob/bina_dis"); print("  govde", G.tri, "cam", Cm.tri)
def siluet(): # alti farkli uzak bina: her biri ayri dugum, on yuzu -y, tabani 0
    temiz(); random.seed(5); c, n, o = beton(512, 8, (.085, .088, .10), False); mlz("beton", c=c, n=n, orm=o); ic, sn = ic_atlas(512); mlz("cam_sonuk", c=sn, pur=.12); mlz("kat_isik", (1, 1, 1), .3, isire=ic, isi=1.0); mlz("metal", (.03, .032, .036), .5); mlz("uyari", (1, .03, .01), .3, isi=10); kok = bos("bina_siluet")
    for no, (w, d, h, ks, tip) in enumerate(((10, 8, 30, 3.2, 0), (10, 8, 40, 3.2, 1), (11, 8, 44, 3.4, 2), (9, 8, 26, 3.1, 0), (12, 8, 34, 3.3, 1), (14, 9, 52, 3.5, 2))):
        G = Y(f"siluet_{no + 1}"); G.k("beton", (-w, -d, 0), (w, d, h), yok="z", ol=6); kn = int(h // ks) - 1; B = int(2 * w // 2.4); g = 2 * w / B
        for f in range(kn):
            z = 1.2 + f * ks
            if tip != 1: G.k("beton", (-w - .1, -d - .18, z - .35), (w + .1, -d, z - .15), renk=1.3, alt=.7, yok="Y")
            for i in range(B):
                a, b = -w + i * g + .38, -w + (i + 1) * g - .38
                if tip == 2: a, b = a - .24, b + .24
                y = random.random() < .26; G.yuz("kat_isik" if y else "cam_sonuk", [(a, -d - .02, z), (b, -d - .02, z), (b, -d - .02, z + ks * .62), (a, -d - .02, z + ks * .62)], uv=hucre(random.randrange(8 if random.random() < .7 else 16)), renk=random.uniform(.3, 1) if y else 1)
                if tip == 0 and random.random() < .12: G.k("metal", (a + .1, -d - .4, z - .1), (a + .8, -d - .02, z + .4), yok="Y")
        if tip == 1: [G.k("beton", (-w + i * g - .18, -d - .35, 0), (-w + i * g + .18, -d, h + .4), renk=1.25, yok="Yz") for i in range(B + 1)]
        G.k("beton", (-w - .15, -d - .15, h), (w + .15, d + .1, h + .9), renk=1.1, yok="z"); G.k("beton", (-w * .5, -2, h), (w * .1, 4, h + 3.4), yok="z"); G.k("metal", (w * .3, -3, h + .9), (w * .7, 0, h + 2.6), yok="z"); G.boru("metal", [(-w * .2, 0, h + 3), (-w * .2, 0, h + 9 + no)], .07, n=5)
        if no % 2: G.k("uyari", (-w * .2 - .12, -.12, h + 9 + no), (-w * .2 + .12, .12, h + 9.3 + no))
        G.bit(kok, merkez=None); print("  siluet", no + 1, "genislik", 2 * w, "derinlik", 2 * d, "yukseklik", h, G.tri)
    ver("mob/bina_siluet")
if __name__ == "__main__": kur(); siluet()
