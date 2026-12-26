"""Asker cesitleri -> oyun/karakter/asker_{1,2,3}.glb
blender -b --factory-startup -P blender/ayar/askerler.py [-- 1 2 3]
Kaynak: Microsoft Rocketbox Military_Male_01/02/03/04 (MIT, kaynak/rocketbox). Iskelet operator.glb ile birebir ayni (80 kemik).
Kamuflaj sokulur, bayrak/rutbe/isim/birlik amblemleri silinir, duz teknik kiyafet boyanir. Bere burada modellenir.
Malzeme adlari kodun aradiklari: uniform (govde), face (bas), helmet (kask/bere), pouch (techizat)."""
import bpy, bmesh, math, os, sys, tempfile
import numpy as np
from mathutils import Vector, Matrix
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; RB = P + "/kaynak/rocketbox/Assets/Avatars/Professions/"; TMP = tempfile.mkdtemp()
rng = np.random.default_rng(7); sr = lambda *c: np.array([((x / 255 + .055) / 1.055) ** 2.4 if x > 10 else x / 255 / 12.92 for x in c], np.float32)
AYAR = {
 1: dict(m=1, k="sm002", kum=(32, 35, 41), yelek=(24, 25, 27), bot=(20, 19, 18), eld=(20, 21, 23), kamuf=.10, kal=1.07, kol=1.05,
     yama=[[(178, 636), (240, 652), (234, 760), (156, 744)], [(958, 650), (1020, 638), (1044, 747), (970, 762)], [(666, 1110), (702, 1110), (702, 1147), (666, 1147)], [(566, 428), (632, 428), (632, 450), (566, 450)]],
     yamaK=[[(728, 664), (800, 664), (800, 716), (728, 716)]]),
 2: dict(m=3, k="sm004", kum=(43, 43, 34), yelek=(50, 42, 31), bot=(38, 30, 23), eld=(36, 33, 27), kamuf=.30, kal=1.0, kol=1.05,
     yama=[[(198, 598), (252, 616), (226, 714), (162, 696)], [(952, 624), (1006, 603), (1045, 697), (988, 714)], [(666, 1118), (702, 1118), (702, 1160), (666, 1160)], [(566, 426), (632, 426), (632, 448), (566, 448)]],
     yamaK=[[(722, 658), (800, 658), (800, 712), (722, 712)]]),
 3: dict(m=2, k="sm024", kum=(39, 40, 43), yelek=(24, 25, 26), bot=(22, 20, 19), eld=None, kamuf=.55, kal=.97, kol=.97,
     yama=[[(180, 636), (242, 652), (236, 757), (156, 742)], [(958, 648), (1020, 636), (1045, 747), (970, 762)], [(478, 655), (542, 655), (542, 678), (478, 678)], [(583, 704), (624, 704), (624, 744), (583, 744)]], yamaK=[])}

def oku(f, cs="Non-Color"):
    im = bpy.data.images.load(f); im.colorspace_settings.name = "Non-Color"; w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(h, w, 4)[::-1, :, :3].copy()
def doku(yol): return oku(yol + "_acu.tga" if os.path.exists(yol + "_acu.tga") else yol + ".tga")
lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4).astype(np.float32); srgb = lambda a: np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 0, 1) ** (1 / 2.4) - .055).astype(np.float32)
def bul(x, k):
    if k < 1: return x
    for e in (0, 1):
        c = np.cumsum(np.concatenate([np.repeat(np.take(x, [0], e), k + 1, e), x, np.repeat(np.take(x, [-1], e), k, e)], e), e, dtype=np.float64); n = x.shape[e]; x = ((np.take(c, range(2 * k + 1, 2 * k + 1 + n), e) - np.take(c, range(0, n), e)) / (2 * k + 1)).astype(np.float32)
    return x
def cokgen(h, w, liste, yum=2): # 1200'luk izgara koordinati
    m = np.zeros((h, w), np.float32); Y, X = np.mgrid[0:h, 0:w]; X = (X + .5) * 1200 / w; Y = (Y + .5) * 1200 / h
    for q in liste:
        ic = np.zeros((h, w), bool)
        for (x0, y0), (x1, y1) in zip(q, q[1:] + q[:1]):
            if y0 == y1: continue
            ic ^= ((y0 > Y) != (y1 > Y)) & (X < (x1 - x0) * (Y - y0) / (y1 - y0) + x0)
        m[ic] = 1
    return bul(bul(m, yum), yum)
R4 = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def golge(c, kalan): # kamuflaji renk oranindan kestirip cikarir; geriye kumasin kivrim/dikis golgesi kalir (ortalama 1)
    L = c.mean(2) + 1e-4; s = np.stack([bul(c[..., i], 1) for i in range(3)], 2) + 1e-3; t = s.sum(2); x = np.stack([np.ones_like(L), s[..., 0] / t, s[..., 2] / t, (s[..., 0] / t) ** 2, (s[..., 2] / t) ** 2], 2); y = np.log(L); ok = (L > .06) & (L < .85) & (x[..., 1] < .42)
    k = np.linalg.lstsq(x[ok][::17].astype(np.float64), y[ok][::17].astype(np.float64), rcond=None)[0]; tah = (x @ k.astype(np.float32)); art = y - tah; tah = tah - tah[ok].mean(); art = np.clip(art, -2.2, .7)
    return np.exp(np.clip(art * .85 + tah * kalan, -2.4, .75)).astype(np.float32)
def karis(c, renk, m, s): return c * (1 - m[..., None]) + (renk[None, None] * s[..., None]) * m[..., None]
def gurultu(h, w, o):
    a = rng.normal(size=(max(2, h // o), max(2, w // o))).astype(np.float32); a = np.kron(a, np.ones((o, o), np.float32)); a = np.pad(a, ((0, max(0, h - a.shape[0])), (0, max(0, w - a.shape[1]))), "wrap")[:h, :w]; return bul(bul(a, o), o)
def yipran(h, w): return 1 + .10 * np.clip(gurultu(h, w, 64) * 2.5, -1, 1) + .06 * np.clip(gurultu(h, w, 16) * 2, -1, 1)

def kivrim(x, y): # maskedeki bol kumas kivrimlari (1200 izgara): boyunda halkalar, agiz ve yanakta caprazlar; -1..1
    k = np.zeros_like(x, np.float32)
    for x0, y0, x1, y1, e, g in ((330, 640, 870, 665, 9, 1), (300, 700, 900, 690, 10, 1), (380, 745, 820, 760, 9, .9), (360, 590, 560, 625, 7, .8), (840, 590, 640, 625, 7, .8), (420, 430, 520, 500, 7, .9), (780, 430, 680, 500, 7, .9), (400, 520, 530, 545, 6, .7), (800, 520, 670, 545, 6, .7), (300, 470, 380, 560, 8, .8), (900, 470, 820, 560, 8, .8), (560, 395, 640, 395, 6, .6)):
        dx_, dy_ = x1 - x0, y1 - y0; L = math.hypot(dx_, dy_); t = ((x - x0) * dx_ + (y - y0) * dy_) / L ** 2; u = ((y - y0) * dx_ - (x - x0) * dy_) / L + 7 * np.sin(t * 5 + x0) * 1.0; b = np.exp(-np.clip(np.abs(t - .5) - .34, 0, None) ** 2 / .012); k += g * b * (np.exp(-(u / e) ** 2) - .75 * np.exp(-((u - e * 1.7) / e) ** 2))
    return np.clip(k, -1, 1).astype(np.float32)

def kaydet(a, ad, cs, boy):
    h, w = a.shape[:2]
    while w > boy: a = (a[::2, ::2] + a[1::2, ::2] + a[::2, 1::2] + a[1::2, 1::2]) / 4; h, w = a.shape[:2]
    if cs == "sRGB": a = srgb(a)
    im = bpy.data.images.new(ad, w, h); im.colorspace_settings.name = cs; b = np.ones((h, w, 4), np.float32); b[..., :3] = np.clip(a, 0, 1); im.pixels.foreach_set(b[::-1].ravel()); im.filepath_raw = f"{TMP}/{ad}.png"; im.file_format = "PNG"; im.save(); im.source = "FILE"; im.filepath = f"{TMP}/{ad}.png"; return im
def malzeme(ad, renk, nor, orm=None, pur=.86):
    m = bpy.data.materials.new(ad); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == "BSDF_PRINCIPLED"); b.inputs["Metallic"].default_value = 0; b.inputs["Roughness"].default_value = pur
    t = N.new("ShaderNodeTexImage"); t.image = renk; K.new(t.outputs[0], b.inputs["Base Color"])
    if nor: t = N.new("ShaderNodeTexImage"); t.image = nor; n = N.new("ShaderNodeNormalMap"); K.new(t.outputs[0], n.inputs[1]); K.new(n.outputs[0], b.inputs["Normal"])
    if orm: t = N.new("ShaderNodeTexImage"); t.image = orm; s = N.new("ShaderNodeSeparateColor"); K.new(t.outputs[0], s.inputs[0]); K.new(s.outputs[1], b.inputs["Roughness"])
    return m
def bereYap(me): # kafatasi kesitine oturan bant + sag yana dusen tac
    h = [v.co for v in me.data.vertices if v.co.z > 1.70 and abs(v.co.x) < .12]; c = Vector((0, (min(v.y for v in h) + max(v.y for v in h)) / 2)); n = 40; r = []
    for i in range(n):
        a = i * 2 * pi / n; d = Vector((math.cos(a), math.sin(a))); r.append(max((Vector((v.x, v.y)) - c).dot(d) for v in h if 1.715 < v.z < 1.76 and (Vector((v.x, v.y)) - c).normalized().dot(d) > .96))
    tz = max(v.z for v in h); bz = lambda a: 1.736 + .012 * -math.sin(a) # onde (y-) yuksek, enseye dogru alcak
    halka = [(.0045, 0, 0), (.0060, .001, 0), (.0062, .016, 0), (.0045, .0175, 0), (.0100, .0215, .1), (.0210, .031, .3), (.0265, .042, .6), (.0200, .054, .8), (.0020, .066, 1), (-.026, .073, 1), (-.055, .076, 1)]
    bm = bmesh.new(); uv = bm.loops.layers.uv.new(me.data.uv_layers[0].name); S = []
    for dr, dz, e in halka:
        s = []
        for i in range(n):
            a = i * 2 * pi / n; ca, sa = math.cos(a), math.sin(a); q = r[i] + dr; x, y = c.x + ca * q, c.y + sa * q; z = bz(a) * (1 - e) + (tz - .060) * e + dz; sag = max(0, -ca) # -x = askerin sagi
            x -= .020 * e * sag; z -= .034 * e * sag * (1 if dr > 0 else max(0, 1 + dr / .06)); z += .012 * e * max(0, ca) + .0010 * e * math.sin(a * 3 + 1) ; s.append(bm.verts.new((x, y, z)))
        S.append(s)
    for j, (A, B) in enumerate(zip(S, S[1:])):
        for i in range(n):
            f = bm.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i])); f.smooth = True
            for l, (u, v) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))):
                if j < 3: l[uv].uv = (u / n, v * .06 / 3)
                else: q = .46 * (1 - (v - 3) / (len(halka) - 3) * .86); l[uv].uv = (.5 + q * math.cos(u * 2 * pi / n), .53 + q * math.sin(u * 2 * pi / n))
    t = bm.verts.new(sum((v.co for v in S[-1]), Vector()) / n + Vector((0, 0, .001)))
    for i in range(n):
        f = bm.faces.new((S[-1][i], S[-1][(i + 1) % n], t)); f.smooth = True
        for l, u in zip(f.loops, (i, i + 1, None)): l[uv].uv = (.5, .53) if u is None else (.5 + .0644 * math.cos(u * 2 * pi / n), .53 + .0644 * math.sin(u * 2 * pi / n))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); d = bpy.data.meshes.new("bere"); bm.to_mesh(d); bm.free(); o = bpy.data.objects.new("bere", d); bpy.context.collection.objects.link(o); g = o.vertex_groups.new(name="Bip01 Head"); g.add(range(len(d.vertices)), 1, "REPLACE"); return o
def kemer(me): # palaska: govde kesitine oturan serit, agirlik en yakin govde kosesinden
    n = 44; r = []; V = [v for v in me.data.vertices if .98 < v.co.z < 1.14 and abs(v.co.x) < .3]; ad = {g.index: g.name for g in me.vertex_groups}; c = Vector((0, .02, 0))
    for i in range(n): a = i * 2 * pi / n; d = Vector((math.cos(a), math.sin(a), 0)); r.append(max((v.co - c).dot(d) for v in V if 1.02 < v.co.z < 1.10 and Vector((v.co.x, v.co.y - .02, 0)).normalized().dot(d) > .95))
    bm = bmesh.new(); uv = bm.loops.layers.uv.new(me.data.uv_layers[0].name); S = [[bm.verts.new((c.x + math.cos(i * 2 * pi / n) * (r[i] + e), c.y + math.sin(i * 2 * pi / n) * (r[i] + e), z)) for i in range(n)] for e, z in ((-.004, 1.036), (.008, 1.037), (.0095, 1.040), (.0095, 1.084), (.008, 1.087), (-.004, 1.088))]
    for j, (A, B) in enumerate(zip(S, S[1:])):
        for i in range(n):
            f = bm.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i])); f.smooth = True
            for l, (u, w) in zip(f.loops, ((0, j), (1, j), (1, j + 1), (0, j + 1))): l[uv].uv = (.80 + u * .02, .60 + w * .006)
    d = bpy.data.meshes.new("kemer"); bm.to_mesh(d); bm.free(); o = bpy.data.objects.new("kemer", d); bpy.context.collection.objects.link(o); o.data.materials.append(bpy.data.materials.new("kemer_equipment"))
    for v in d.vertices:
        y = min(V, key=lambda q: (q.co - v.co).length_squared)
        for g in y.groups: q = o.vertex_groups.get(ad[g.group]) or o.vertex_groups.new(name=ad[g.group]); q.add([v.index], g.weight, "REPLACE")
    return o
pi = math.pi

def yukle(i):
    e = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=f"{RB}Military_Male_0{i}/Export/Military_Male_0{i}.fbx"); y = [o for o in bpy.data.objects if o not in e]; arm = next(o for o in y if o.type == "ARMATURE"); me = next(o for o in y if o.type == "MESH"); arm.animation_data_clear()
    for p in arm.pose.bones: p.matrix_basis = Matrix()
    bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); me.select_set(True); bpy.context.view_layer.objects.active = arm; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); return arm, me
def adalar(bm):
    g = set(); L = []
    for f in bm.faces:
        if f in g: continue
        y, k = [f], []; g.add(f)
        while y:
            q = y.pop(); k.append(q)
            for e in q.edges:
                for z in e.link_faces:
                    if z not in g: g.add(z); y.append(z)
        L.append(k)
    return L
def ayikla(me, sil): # sil(malzeme adi, min, max) -> True: ada silinir
    bm = bmesh.new(); bm.from_mesh(me.data); S_ = []
    for k in adalar(bm):
        v = [x.co for f in k for x in f.verts]
        if sil(me.data.materials[k[0].material_index].name, [min(q[a] for q in v) for a in range(3)], [max(q[a] for q in v) for a in range(3)]): S_ += k
    bmesh.ops.delete(bm, geom=S_, context="FACES"); bm.to_mesh(me.data); bm.free()

def yap(no):
    A = AYAR[no]; bpy.ops.wm.read_factory_settings(use_empty=True); arm, me = yukle(A["m"]); T = f"{RB}Military_Male_0{A['m']}/Textures/{A['k']}_"; em = []
    if no == 3:
        ayikla(me, lambda m, a, b: m.endswith("head") and b[2] > 1.78 and a[2] > 1.6) # sapka
        em.append(kemer(me)); a4, m4 = yukle(4); ayikla(m4, lambda m, a, b: not (m.endswith("equipment") and b[2] < 1.16)) # kemer cantalari
        ic = [v.co.copy() for v in me.data.vertices if .95 < v.co.z < 1.2 and abs(v.co.x) < .3]; bm = bmesh.new(); bm.from_mesh(m4.data)
        for k in adalar(bm): # yelek yok: canta govdeye yaklastirilir
            vs = {v for f in k for v in f.verts}; m = sum((v.co for v in vs), Vector()) / len(vs); d = Vector((m.x, m.y - .02, 0)).normalized(); yan = Vector((-d.y, d.x, 0)); g = max((q - Vector((0, .02, 0))).dot(d) for q in ic if abs((q - m).dot(yan)) < .07 and abs(q.z - m.z) < .09 and q.x * d.x + (q.y - .02) * d.y > 0); ek = min((v.co - Vector((0, .02, 0))).dot(d) for v in vs)
            for v in vs: v.co -= d * (ek - g + .010)
        bm.to_mesh(m4.data); bm.free(); em.append(m4); bpy.data.objects.remove(a4)
    if no == 1: # gozluk gozlere iner, lastigi kaskin yanindan yukari cikar
        bm = bmesh.new(); bm.from_mesh(me.data)
        for k in adalar(bm):
            v = {x for f in k for x in f.verts}
            if me.data.materials[k[0].material_index].name.endswith("head") and min(x.co.z for x in v) > 1.73:
                for x in v: t = max(0, min(1, (.04 - x.co.y) / .13)); x.co.z -= .083 * t; x.co.y -= .004 * t
        bm.to_mesh(me.data); bm.free()
    # beden olcusu: kemik eksenine gore yanal olcek, agirliklarla karisir
    kz = {}
    for b in arm.data.bones:
        n = b.name.replace("Bip01 ", ""); s = A["kal"] if n in ("Spine", "Spine1", "Spine2", "Pelvis", "L Thigh", "R Thigh", "L Calf", "R Calf") else A["kol"] if "UpperArm" in n or "Forearm" in n else 1
        u = (b.children[0].head_local - b.head_local) if b.children and "Pelvis" not in n else Vector((0, 0, 1)); u = {"Thigh": Vector((0, 0, 1))}.get(n[2:], u)
        for c in b.children:
            if c.name.endswith(("Calf", "Foot", "Forearm", "Hand", "Spine1", "Spine2", "Neck")): u = c.head_local - b.head_local
        kz[b.name] = (b.head_local.copy(), u.normalized(), s)
    for o in [me] + em:
        ad = {g.index: g.name for g in o.vertex_groups}
        for v in o.data.vertices:
            q = Vector(); t = 0
            for g in v.groups:
                if ad[g.group] not in kz: continue
                h, u, s = kz[ad[g.group]]; d = v.co - h; y = u * d.dot(u); q += (h + y + (d - y) * s) * g.weight; t += g.weight
            if t > 0: v.co = q / t
    # --- dokular
    c = doku(T + "body_color"); H, W = c.shape[:2]; s = golge(c, A["kamuf"]) * yipran(H, W); yb = cokgen(H, W, A["yama"], 1)
    kum, yel, bot = sr(*A["kum"]), sr(*A["yelek"]), sr(*A["bot"]); L = c.mean(2); r = kum[None, None] * s[..., None]
    sade = np.clip(L / .52, .12, 1.9) ** 1.15 * yipran(H, W)
    if no != 3: ym = cokgen(H, W, [[(488, 130), (714, 130), (722, 330), (718, 560), (745, 668), (825, 690), (825, 860), (380, 860), (380, 690), (465, 668), (490, 560), (482, 330)], R4(725, 185, 840, 300), R4(360, 860, 412, 1040), R4(792, 860, 838, 1040)])
    else: ym = cokgen(H, W, [R4(362, 800, 415, 1010), R4(790, 800, 840, 1010), [(478, 700), (560, 655), (548, 612), (575, 612), (590, 672), (520, 720), (380, 800), (370, 775)], [(722, 700), (648, 655), (640, 612), (668, 612), (690, 672), (700, 700), (840, 775), (835, 800)]])
    r = karis(r, yel, ym, sade)
    bk = {1: [R4(65, 490, 305, 585), R4(925, 490, 1170, 585)], 2: [R4(45, 0, 300, 72), R4(925, 0, 1160, 72)], 3: [R4(30, 455, 300, 556), R4(900, 455, 1145, 556)]}[no] + [R4(285, 845, 365, 1045), R4(832, 845, 918, 1045), [(265, 1030), (440, 1030), (510, 1160), (490, 1200), (250, 1200)], [(760, 1030), (935, 1030), (955, 1200), (715, 1200), (695, 1160)]]
    if no == 3: bk = bk[:4] + [[(302, 1030), (440, 1030), (510, 1160), (490, 1200), (246, 1200), (250, 1135), (284, 1088)], [(760, 1030), (898, 1030), (916, 1088), (950, 1135), (954, 1200), (715, 1200), (695, 1160)]] # eldivensiz: basparmak cizmeye komsu
    bkm = cokgen(H, W, bk)
    r = karis(r, bot, bkm, np.clip(L / .62, .1, 1.6) ** 1.4 * yipran(H, W))
    if no != 3: r = karis(r, sr(*A["eld"]), cokgen(H, W, [R4(0, 1034, 262, 1200), R4(944, 1034, 1200, 1200)] if no == 1 else [R4(0, 1010, 262, 1200), R4(938, 1012, 1200, 1200)]), np.clip(L / .40, .1, 1.8) ** 1.2)
    if no == 1: r = karis(r, sr(26, 26, 28), cokgen(H, W, [R4(0, 570, 66, 640)]), sade)
    if no == 2: r = karis(r, sr(30, 29, 26), cokgen(H, W, [R4(206, 262, 304, 372), R4(902, 262, 1002, 372)], 4), np.clip(L / .42, .1, 1.7)); r = karis(r, kum * .9, cokgen(H, W, [R4(0, 722, 330, 786), R4(872, 722, 1200, 786)]), np.clip(L / .55, .1, 1.7))
    if no != 1: # ten: kod govdeyi ~1.35 aydinlatiyor, onceden kisilir
        ten = cokgen(H, W, [R4(0, 780, 320, 1016), R4(878, 780, 1200, 1016)] if no == 2 else [R4(0, 1005, 300, 1200), R4(900, 1005, 1200, 1200)]) * np.clip((bul(c[..., 0], 9) / (bul(c[..., 2], 9) + .01) - 1.35) / .1, 0, 1) * (1 - bkm); d = lin(c); g_ = .26 if no == 2 else .46; d = (d * (1 - g_) + d.mean(2, keepdims=True) * g_) * (.62 if no == 2 else .70) # 3: takilan yuzlerin cogu acik tenli, el onlara uyar
        if no == 2:
            ten = np.maximum(ten, cokgen(H, W, [R4(0, 787, 300, 1008), R4(900, 787, 1200, 1008)]))
            hd = lin(doku(T + "head_color")[int(.33 * 2048):int(.40 * 2048), int(.36 * 2048):int(.42 * 2048)]).reshape(-1, 3).mean(0); hd = (hd * .76 + hd.mean() * .24) / np.array([1.52, 1.56, 1.60], np.float32); lm = d.mean(2); mk = (ten > .5).astype(np.float32); by = lambda k: bul(lm * mk, k) / np.maximum(bul(mk, k), .02); g1, g2 = by(60), by(6); s2 = np.clip(1 + .45 * (g1 / float(lm[mk > .5].mean()) - 1) + .22 * (g2 / g1 - 1) + .20 * (lm / g2 - 1), .55, 1.3); d = np.nan_to_num(hd[None, None] * s2[..., None])
        r = r * (1 - ten[..., None]) + d * ten[..., None]
    r = karis(r, kum * .62, yb, np.clip(1 + .25 * gurultu(H, W, 2), .6, 1.4)); r = np.clip(r, 0, .75) # bos cirt cirt
    kir = np.clip(gurultu(H, W, 48) * 1.6 - .25, 0, 1)[..., None] * .22; r = r * (1 - kir) + sr(74, 66, 54)[None, None] * kir * .8 + r * kir * .2
    nb = oku(T + "body_normal.tga"); m1 = np.clip(yb * 1.2, 0, 1)[..., None]; nb = nb * (1 - m1 * .8) + np.array([.5, .5, 1], np.float32) * m1 * .8
    dy = lambda a: np.gradient(a, axis=0); dx = lambda a: np.gradient(a, axis=1); q = np.s_[200:900, 100:500]; ls = np.log(s); lp = (ls - bul(ls, 12))[q]; print("NORMAL yon", no, "x", round(float(np.corrcoef(bul(dx(nb[..., 0]), 3)[q].ravel(), lp.ravel())[0, 1]), 3), "y (GL ise +)", round(float(np.corrcoef(bul(-dy(nb[..., 1]), 3)[q].ravel(), lp.ravel())[0, 1]), 3))
    M = {"uniform": malzeme("uniform", kaydet(r, "govde", "sRGB", 2048), kaydet(nb, "govde_n", "Non-Color", 2048))}
    c = doku(T + "head_color"); H, W = c.shape[:2]; sp = oku(T + "head_specular.tga").mean(2); r = lin(c); r = r * .76 + r.mean(2, keepdims=True) * .24; pu = np.clip(.62 - sp * .55, .3, .8)
    if no == 1: # ortme kar maskesi, goz cevresi acik
        oran = bul(c[..., 0], 3) / (bul(c[..., 2], 3) + .01); bm_ = cokgen(H, W, [[(0, 0), (1200, 0), (1200, 640), (1010, 760), (820, 815), (600, 830), (380, 815), (190, 760), (190, 700), (0, 700)]]) ; goz = cokgen(H, W, [[(470, 325), (505, 300), (560, 312), (572, 345), (530, 364), (480, 356)], [(730, 325), (695, 300), (640, 312), (628, 345), (670, 364), (720, 356)]], 5); bm_ = bm_ * (1 - goz) * np.clip((oran - 1.12) / .1, 0, 1)
        Y, X = np.mgrid[0:H, 0:W]; org = 1 + .22 * np.sin(X * 2 * pi / 9) * np.sign(np.sin(Y * 2 * pi / 12)) ; Lk = c.mean(2); org = 1 + .10 * np.sin(X * 2 * pi / 14) + .07 * np.sin(Y * 2 * pi / 9); kv = kivrim(X * 1200 / W, Y * 1200 / H); ort = np.clip(bul(Lk, 14) / max(.02, float(Lk[(bm_ > .5)].mean())), .5, 1.5); gy = np.gradient(kv, axis=0) * 2048 / 1200 * W / 2048
        r = karis(r, sr(67, 68, 71), bm_, np.clip(org * (.62 + .38 * ort) * (1 + .42 * kv) * yipran(H, W), .25, 1.8)); pu = pu * (1 - bm_) + .92 * bm_; kum_n = (bm_, kv, X)
        gz = cokgen(H, W, [[(150, 700), (1200, 700), (1200, 1200), (420, 1200), (400, 1040), (240, 1030), (185, 900), (170, 780)]]) * np.clip((1.3 - oran) / .1, 0, 1); r = r * (1 - gz[..., None]) + (np.clip(lin(c).mean(2), 0, 1) ** 1.15 * .42)[..., None] * gz[..., None]
    nh = oku(T + "head_normal.tga")
    if no == 1: # kumas normali: tenin gozenekleri silinir, orme ve kivrim eklenir
        bm_, kv, X = kum_n; yk = kv * 9 + .38 * np.sin(X * 2 * pi / 14); n2 = np.stack([bul(nh[..., i], 7) for i in range(3)], 2); n2[..., 0] -= np.clip(np.gradient(yk, axis=1) * .55, -.3, .3); n2[..., 1] += np.clip(np.gradient(yk, axis=0) * .55, -.3, .3); nh = nh * (1 - bm_[..., None]) + n2 * bm_[..., None]
    M["face"] = malzeme("face", kaydet(r, "bas", "sRGB", 1024), kaydet(np.clip(nh, 0, 1), "bas_n", "Non-Color", 1024), kaydet(np.stack([np.ones_like(pu), pu, np.zeros_like(pu)], 2), "bas_orm", "Non-Color", 512))
    if no != 3:
        c = doku(T + "helmet_color"); H, W = c.shape[:2]; s = golge(c, A["kamuf"]) * yipran(H, W); r = kum[None, None] * .92 * s[..., None]; km = cokgen(H, W, [[(0, 0), (1200, 0), (1200, 780), (0, 780)]] if no == 1 else [[(0, 0), (1200, 0), (1200, 770), (0, 770)]]); koyu = np.clip((.24 - bul(c.mean(2), 2)) / .06, 0, 1) if no == 1 else cokgen(H, W, [[(395, 0), (825, 0), (825, 350), (720, 430), (640, 568), (570, 568), (500, 430), (395, 350)]]) * np.clip((.36 - bul(c.mean(2), 3)) / .08, 0, 1); km = km * (1 - koyu); r = r * km[..., None] + (lin(c).mean(2) * .85)[..., None] * (1 - km[..., None]); yk = cokgen(H, W, A["yamaK"], 2); r = karis(r, kum * .7, yk, np.ones((H, W), np.float32)); pu = .84 - .25 * np.clip(1 - km, 0, 1) + .05 * gurultu(H, W, 8)
        M["helmet"] = malzeme("helmet", kaydet(np.clip(r, 0, .7), "kask", "sRGB", 1024), kaydet(oku(T + "helmet_normal.tga"), "kask_n", "Non-Color", 1024), kaydet(np.stack([np.ones_like(pu), pu, np.zeros_like(pu)], 2), "kask_orm", "Non-Color", 512))
    else:
        o = bereYap(me); em.append(o); H = 1024; g = 1 + .16 * np.clip(gurultu(H, H, 2), -2, 2) + .10 * np.clip(gurultu(H, H, 24), -2, 2); r = np.tile(sr(56, 17, 20)[None, None], (H, H, 1)) * g[..., None]; Y, X = np.mgrid[0:H, 0:H]; bant = (Y > H * .938).astype(np.float32); r = karis(r, sr(17, 16, 16), bant, g); yk = gurultu(H, H, 2) + .6 * gurultu(H, H, 8); n = np.stack([.5 - dx(yk) * .5, .5 + dy(yk) * .5, np.ones_like(yk)], 2)
        M["helmet"] = malzeme("helmet", kaydet(np.clip(r, 0, 1), "bere", "sRGB", 512), kaydet(np.clip(n, 0, 1), "bere_n", "Non-Color", 512), None, .93); o.data.materials.append(M["helmet"])
    TE = T if no != 3 else f"{RB}Military_Male_04/Textures/sm005_"; c = doku(TE + "equipment_color"); n = oku(TE + "equipment_normal.tga"); H, W = c.shape[:2]; s = golge(c, A["kamuf"] * .7); sag = np.zeros((H, W), np.float32); sag[:, int(W * .478):] = 1; koyu = np.clip((.30 - bul(c.mean(2), 3)) / .06, 0, 1); sag = bul(sag, 2) * (1 - koyu); r = karis(lin(c).mean(2)[..., None] * np.array([.62, .62, .64], np.float32), yel * (1.25 if no != 3 else 1.1), sag, s * yipran(H, W))
    ekl = {1: ("combat_knife", 486), 2: ("pistol", 0)}.get(no) # kucuk parcalarin dokusu techizat atlasinin bos kosesine
    if ekl:
        k = lin(doku(T + ekl[0] + "_color")); kn = oku(T + ekl[0] + "_normal.tga"); y2 = lambda a: (a[::2, ::2] + a[1::2, ::2] + a[::2, 1::2] + a[1::2, 1::2]) / 4; r[512:1024, ekl[1]:ekl[1] + 512] = y2(k).mean(2)[..., None] * (.13 if no == 1 else .6); n[512:1024, ekl[1]:ekl[1] + 512] = y2(kn)
        mi = next(i for i, m in enumerate(me.data.materials) if m.name.endswith(ekl[0])); uv = me.data.uv_layers[0].data
        for p in me.data.polygons:
            if p.material_index == mi:
                for l in p.loop_indices: u = uv[l].uv; uv[l].uv = ((u[0] % 1.0001) * .25 + ekl[1] / 2048, (u[1] % 1.0001) * .5)
    M["pouch"] = malzeme("pouch", kaydet(np.clip(r, 0, .7), "techizat", "sRGB", 1024), kaydet(n, "techizat_n", "Non-Color", 1024))
    # --- birlestir
    es = {"body": "uniform", "head": "face", "helmet": "helmet", "equipment": "pouch", "combat_knife": "pouch", "pistol": "pouch"}
    for o in [me] + em:
        for i, m in enumerate(o.data.materials):
            if m.name not in M: o.data.materials[i] = M[next(v for k, v in es.items() if m.name.split(".")[0].endswith(k))]
        o.modifiers.clear(); o.parent = None; o.matrix_world = Matrix.Identity(4); o.data.uv_layers[0].name = "UVMap"
    bpy.ops.object.select_all(action="DESELECT")
    for o in [me] + em: o.select_set(True)
    bpy.context.view_layer.objects.active = me; bpy.ops.object.join(); me.name = me.data.name = "Govde"
    # ayni malzemenin yinelenen yuvalarini topla, sira: uniform face helmet pouch
    sira = [M[k] for k in ("uniform", "face", "helmet", "pouch")]; kim = [sira.index(m) for m in me.data.materials]; id_ = [kim[p.material_index] for p in me.data.polygons]; me.data.materials.clear(); [me.data.materials.append(m) for m in sira]; me.data.polygons.foreach_set("material_index", id_)
    while me.data.color_attributes: me.data.color_attributes.remove(me.data.color_attributes[0])
    for o in list(bpy.data.objects):
        if o not in (me, arm): bpy.data.objects.remove(o)
    for a in list(bpy.data.actions): bpy.data.actions.remove(a)
    arm.name = arm.data.name = "Iskelet"; me.parent = arm; me.modifiers.new("Armature", "ARMATURE").object = arm; bpy.ops.object.vertex_group_limit_total(limit=4); bpy.ops.object.vertex_group_normalize_all(lock_active=False)
    bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); me.select_set(True); f = f"{P}/oyun/karakter/asker_{no}.glb"
    bpy.ops.export_scene.gltf(filepath=f, use_selection=True, export_animations=False, export_image_format="JPEG", export_jpeg_quality=92, export_vertex_color="NONE"); u = {}
    for p in me.data.polygons: k = sira[p.material_index].name; u[k] = u.get(k, 0) + len(p.vertices) - 2
    print("ASKER", no, u, "toplam", sum(u.values()), "boy", round(max(v.co.z for v in me.data.vertices), 3), "MB", round(os.path.getsize(f) / 1e6, 1))
if __name__ == "__main__":
    for n in ([int(x) for x in sys.argv[sys.argv.index("--") + 1:]] if "--" in sys.argv else [1, 2, 3]): yap(n)
