"""Dis cephe araclari: kendi dokusunu tasiyan GLB'ler (mob() malzeme eslemesi gerekmez). Eksen: x sag, on yuz -y (oyunda +z), z yukari."""
import bpy, bmesh, os, math, random, tempfile, numpy as np
from mathutils import Vector, Matrix
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; TMP = tempfile.mkdtemp(); MAT = {}
srgb = lambda a: np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 1e-9, 1) ** (1 / 2.4) - .055)
def temiz(): bpy.ops.wm.read_factory_settings(use_empty=True); MAT.clear()
def gur(n, f, t, ex=1, ey=1): # dikissiz deger gurultusu, ortalama 0 ~ +-1
    r = np.random.default_rng(t); a, b = max(1, int(f * ey)), max(1, int(f * ex)); g = r.random((a, b)); y = np.arange(n) * a / n; x = np.arange(n) * b / n; i, j = y.astype(int), x.astype(int); u, v = y - i, x - j; u = (u * u * (3 - 2 * u))[:, None]; v = (v * v * (3 - 2 * v))[None]; g2 = lambda p, q: g[(i + p) % a][:, (j + q) % b]
    return ((g2(0, 0) * (1 - v) + g2(0, 1) * v) * (1 - u) + (g2(1, 0) * (1 - v) + g2(1, 1) * v) * u) * 2 - 1
def fb(n, f, t, k=4, ex=1, ey=1): return sum(gur(n, f * 2 ** i, t + i, ex, ey) * .5 ** i for i in range(k)) / 1.6
def kay(a, ad, cs): # satir 0 = alt
    if a.ndim == 2: a = np.repeat(a[..., None], 3, 2)
    h, w = a.shape[:2]; im = bpy.data.images.new(ad, w, h); im.colorspace_settings.name = cs; q = np.ones((h, w, 4), np.float32); q[..., :3] = np.clip(srgb(a) if cs == "sRGB" else a, 0, 1); im.pixels.foreach_set(q.ravel()); f = f"{TMP}/{ad}.png"; im.filepath_raw = f; im.file_format = "PNG"; im.save(); im = bpy.data.images.load(f); im.name = ad; im.colorspace_settings.name = cs; return im
def norm(h, g): dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * g; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * g; n = np.stack([-dx, -dy, np.ones_like(h)], 2); return n / np.linalg.norm(n, axis=2, keepdims=True) * .5 + .5
def mlz(ad, renk=(1, 1, 1), pur=.6, met=0, c=None, n=None, orm=None, isi=0, isire=None, alfa=1, ciftyuz=False):
    m = bpy.data.materials.new(ad); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; b = next(x for x in N if x.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (*renk, 1); b.inputs["Roughness"].default_value = pur; b.inputs["Metallic"].default_value = met; b.inputs["Alpha"].default_value = alfa; m.use_backface_culling = not ciftyuz
    def t(i): q = N.new("ShaderNodeTexImage"); q.image = i; return q.outputs[0]
    if c: K.new(t(c), b.inputs["Base Color"])
    if n: q = N.new("ShaderNodeNormalMap"); K.new(t(n), q.inputs[1]); K.new(q.outputs[0], b.inputs["Normal"])
    if orm: s = N.new("ShaderNodeSeparateColor"); K.new(t(orm), s.inputs[0]); K.new(s.outputs[1], b.inputs["Roughness"]); K.new(s.outputs[2], b.inputs["Metallic"])
    if isi:
        b.inputs["Emission Strength"].default_value = isi; b.inputs["Emission Color"].default_value = (*renk, 1); b.inputs["Base Color"].default_value = (.03, .03, .03, 1)
        if isire: K.new(t(isire), b.inputs["Emission Color"])
    MAT[ad] = m; return m
class Y: # yapici: tek nesne, cok malzeme
    def __init__(s, ad): s.ad = ad; s.bm = bmesh.new(); s.uv = s.bm.loops.layers.uv.new("UVMap"); s.rk = s.bm.loops.layers.color.new("Color"); s.m = []; s.O = {}
    def yuz(s, m, V, uv=None, renk=1, ol=4, sm=False):
        if m not in s.m: s.m.append(m)
        f = s.bm.faces.new([s.bm.verts.new(v) for v in V]); f.material_index = s.m.index(m); f.smooth = sm; f.normal_update(); a = max(range(3), key=lambda i: abs(f.normal[i])); r = renk if isinstance(renk, (list, tuple)) else (renk,) * 3
        for i, l in enumerate(f.loops): v = l.vert.co; l[s.uv].uv = uv[i] if uv else ((v.y if a == 0 else v.x) / ol, (v.z if a < 2 else v.y) / ol); l[s.rk] = (*(q ** (1 / 2.2) for q in r), 1)
        return f
    def k(s, m, a, b, pah=0, renk=1, ol=4, yok="", alt=None, M=None): # kutu; yok: cizilmeyen yuzler (x X y Y z Z); alt: alt kenar koyulugu
        a, b = [min(p, q) for p, q in zip(a, b)], [max(p, q) for p, q in zip(a, b)]; (x, y, z), (X, Y_, Z) = a, b; r2 = renk if alt is None else alt; p = pah
        def F(V, d): 
            f = s.yuz(m, [M @ Vector(v) for v in V] if M else V, renk=renk, ol=ol)
            if alt is not None and d not in "zZ":
                for l, v in zip(f.loops, V): 
                    if v[2] < (z + Z) / 2: l[s.rk] = (*((alt,) * 3), 1) if not isinstance(alt, tuple) else (*alt, 1)
        if not p:
            D = {"x": [(x, Y_, z), (x, y, z), (x, y, Z), (x, Y_, Z)], "X": [(X, y, z), (X, Y_, z), (X, Y_, Z), (X, y, Z)], "y": [(x, y, z), (X, y, z), (X, y, Z), (x, y, Z)], "Y": [(X, Y_, z), (x, Y_, z), (x, Y_, Z), (X, Y_, Z)], "z": [(x, Y_, z), (X, Y_, z), (X, y, z), (x, y, z)], "Z": [(x, y, Z), (X, y, Z), (X, Y_, Z), (x, Y_, Z)]}
            for d, V in D.items():
                if d not in yok: F(V, d)
            return
        t = bmesh.new(); bmesh.ops.create_cube(t, size=1); t.transform(Matrix.Translation(((x + X) / 2, (y + Y_) / 2, (z + Z) / 2)) @ Matrix.Diagonal((X - x, Y_ - y, Z - z, 1))); bmesh.ops.bevel(t, geom=t.edges[:], offset=min(p, (X - x) * .4, (Y_ - y) * .4, (Z - z) * .4), segments=1, affect="EDGES"); t.normal_update()
        for f in t.faces: 
            n = f.normal; d = ("X" if n.x > 0 else "x") if abs(n.x) > .9 else ("Y" if n.y > 0 else "y") if abs(n.y) > .9 else ("Z" if n.z > 0 else "z") if abs(n.z) > .9 else "-"
            if d in yok: continue
            F([v.co[:] for v in f.verts], d)
        t.free()
    def boru(s, m, P, r, n=8, renk=1, ol=1, kap=True):
        P = [Vector(p) for p in P]; H = []; u = None
        for i, q in enumerate(P):
            t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); g = 1
            if 0 < i < len(P) - 1: g = 1 / max(.4, t.dot((P[i] - P[i - 1]).normalized()))
            if u is None: u = Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0))
            x = t.cross(u).normalized(); u = x.cross(t).normalized(); H.append([q + (x * math.cos(j * math.tau / n) + u * math.sin(j * math.tau / n)) * r for j in range(n)])
        L = 0
        for i, (a, b) in enumerate(zip(H, H[1:])):
            d = (P[i + 1] - P[i]).length
            for j in range(n): k_ = (j + 1) % n; s.yuz(m, [a[j], a[k_], b[k_], b[j]], uv=[(j / n * r * 6.283 / ol, L / ol), ((j + 1) / n * r * 6.283 / ol, L / ol), ((j + 1) / n * r * 6.283 / ol, (L + d) / ol), (j / n * r * 6.283 / ol, (L + d) / ol)], renk=renk, sm=True)
            L += d
        if kap: s.yuz(m, H[0][::-1], renk=renk, ol=ol); s.yuz(m, H[-1], renk=renk, ol=ol)
    def torna(s, m, p, prof, n=20, eks="z", renk=1, ol=1):
        R = dict(z=Matrix(), x=Matrix.Rotation(math.pi / 2, 4, "Y"), y=Matrix.Rotation(math.pi / 2, 4, "X"))[eks]; T = Matrix.Translation(p) @ R; H = [[T @ Vector((r * math.cos(i * math.tau / n), r * math.sin(i * math.tau / n), z)) for i in range(n)] for r, z in prof]
        for (a, b), (q0, q1) in zip(zip(H, H[1:]), zip(prof, prof[1:])):
            for j in range(n):
                k_ = (j + 1) % n; V = [a[j], a[k_], b[k_], b[j]]
                if q0[0] < 1e-5: V = [a[j], b[k_], b[j]]
                elif q1[0] < 1e-5: V = [a[j], a[k_], b[j]]
                s.yuz(m, V, renk=renk, ol=ol, sm=True)
    def bit(s, ust=None, merkez=None, kaynak=False, aci=35):
        if kaynak: bmesh.ops.remove_doubles(s.bm, verts=s.bm.verts, dist=1e-5)
        me = bpy.data.meshes.new(s.ad); s.bm.to_mesh(me); s.bm.free(); [me.materials.append(MAT[m]) for m in s.m]; o = bpy.data.objects.new(s.ad, me); bpy.context.scene.collection.objects.link(o)
        if kaynak: me.set_sharp_from_angle(angle=math.radians(aci))
        if merkez: me.transform(Matrix.Translation(-Vector(merkez))); o.location = merkez
        if ust: o.parent = ust
        s.tri = sum(len(p.vertices) - 2 for p in me.polygons); return o
def bos(ad, ust=None): o = bpy.data.objects.new(ad, None); bpy.context.scene.collection.objects.link(o); o.parent = ust; return o
def ver(yol): # sahnedeki her seyi yaz
    f = f"{P}/oyun/{yol}.glb"; bpy.ops.export_scene.gltf(filepath=f, export_animations=False, export_image_format="JPEG", export_jpeg_quality=88, export_vertex_color="ACTIVE", export_all_vertex_colors=False); t = sum(len(p.vertices) - 2 for o in bpy.data.objects if o.type == "MESH" for p in o.data.polygons); print("DIS", yol, "ucgen", t, "KB", os.path.getsize(f) // 1000, "nesne", len(bpy.data.objects))
# --- ortak dokular
def beton(n=1024, t=5, renk=(.20, .195, .185), kalip=True): # 4 m'lik dikissiz islak beton
    b = fb(n, 5, t, 5); i = fb(n, 60, t + 9, 3); ak = np.clip(fb(n, 26, t + 20, 3, 1, .06) * 1.3 + .1, 0, 1) * np.clip(.5 + fb(n, 4, t + 30, 2), 0, 1); y = np.arange(n) / n; dz = np.zeros((n, n))
    if kalip: # kalip izi 1 m x 2 m + bag deligi
        X, Yy = np.meshgrid(y, y)
        for k_ in range(4): dz = np.maximum(dz, np.exp(-((Yy - k_ / 4 - .01) / .0016) ** 2))
        for k_ in range(2): dz = np.maximum(dz, np.exp(-((X - k_ / 2 - .01) / .0014) ** 2))
        for a in (.12, .38, .62, .88):
            for c_ in (.13, .38, .63, .88): dz = np.maximum(dz, (np.hypot(X - a, Yy - c_) < .005) * 1.)
    r = np.array(renk)[None, None] * (1 + .20 * b + .10 * i)[..., None]; r = r * (1 - .50 * ak[..., None]) * (1 - .5 * dz[..., None]); r = r * (1 + np.stack([.05 * b, 0 * b, -.05 * b], 2)); pu = np.clip(.62 - .30 * ak - .10 * b + .05 * i, .22, .9)
    return kay(r, "beton", "sRGB"), kay(norm(.5 * i + .7 * b - 2.2 * dz, 1.3), "beton_n", "Non-Color"), kay(np.stack([1 - .4 * dz, pu, 0 * pu], 2), "beton_orm", "Non-Color")
def metal(n=512, t=50, renk=(.05, .055, .06), pas=.5, ad="metal", ciplak=(.32, .32, .33)): # boyali metal: kabarma, pas, asinma (1 m)
    b = fb(n, 4, t, 5); i = fb(n, 40, t + 3, 3); p = np.clip((b + .35 * i - .55 + .35 * pas) * 5, 0, 1) * pas; a = np.clip((fb(n, 9, t + 11, 4) + .4 * i - .62) * 9, 0, 1); r = np.array(renk)[None, None] * (1 + .18 * b + .10 * i)[..., None]; r = r * (1 - p[..., None]) + np.array([.16, .062, .022])[None, None] * (1 + .5 * i)[..., None] * p[..., None]; r = r * (1 - a[..., None]) + np.array(ciplak)[None, None] * a[..., None]
    return kay(r, ad, "sRGB"), kay(norm(.4 * i - .8 * a + .5 * p * i, 1.0), ad + "_n", "Non-Color"), kay(np.stack([np.ones_like(b), np.clip(.46 + .10 * i + .35 * p - .10 * a, .15, .95), .75 * a], 2), ad + "_orm", "Non-Color")
def ic_atlas(n=1024, t=3): # 4x4 pencere ici: perde, jaluzi, oda. satir 0-1 sicak, 2-3 soguk
    A = np.zeros((n, n, 3)); q = n // 4; r = np.random.default_rng(t); y, x = np.mgrid[0:q, 0:q] / q
    for s in range(4):
        for k_ in range(4):
            g = r.random; tur = (s % 2) * 4 + k_; tav = np.exp(-((x - .5) ** 2 * 2.2 + (y - .95) ** 2 * 1.6)); c = .16 + .62 * tav ** 1.3 # duvar, tavan lambasindan duser
            if y is not None: zem = y < .16; c = np.where(zem, .20 + .15 * x, c)
            def es(x0, x1, y0, y1, v): nonlocal c; c = np.where((x > x0) & (x < x1) & (y > y0) & (y < y1), v * c, c)
            if tur in (0, 3, 5, 6): # esya karaltilari
                a = g() * .4; es(a, a + .28, .16, .16 + .35 + g() * .2, .25); [es(a + .02, a + .26, .2 + j * .11, .205 + j * .11 + .07, 1.6) for j in range(3)]; b_ = .55 + g() * .15; es(b_, b_ + .3, .16, .33, .30); es(b_ + .08, b_ + .22, .36, .50, .35); es(b_ + .14, b_ + .16, .33, .37, .3); es(.28, .72, .90, .925, 3.2)
            if tur in (1, 5): # tul perde: iki yandan
                w = .30 + .14 * g(); kv = .62 + .38 * np.sin(x * 95 + 2 * np.sin(y * 3 + x * 9)); pr = (x < w) | (x > 1 - w * (.7 + .5 * g())); c = np.where(pr, (.24 + .42 * tav) * kv, c)
            if tur == 2: kv = .70 + .30 * np.sin(x * 120 + 3 * np.sin(x * 11)); c = (.16 + .45 * tav) * kv # kapali perde
            if tur in (3, 4, 7): # jaluzi
                al = [.0, .35, .55][k_ % 3] if tur != 4 else 0; sl = (np.sin(y * q * math.tau / 7.) * .5 + .5); j_ = (.18 + .45 * tav) * (.35 + .85 * sl); c = np.where(y > al, np.where(sl > .22, j_, c * 1.1), c); c = np.where(np.abs(np.abs(x - .5) - .3) < .004, c * .5, c)
            c = c * (.93 + .07 * r.random((q, q))); ren = np.array([1, .60, .27]) if s < 2 else np.array([.58, .80, 1]); ren = ren * (1 + .15 * (r.random(3) - .5)); A[s * q:(s + 1) * q, k_ * q:(k_ + 1) * q] = np.clip(c, 0, 1.3)[..., None] * ren * .8
    return kay(A, "ic", "sRGB"), kay(A * .10 + np.array([.004, .006, .009]), "ic_sonuk", "sRGB")
def hucre(i, k=4, p=.006): s, c = divmod(i, k); return [(c / k + p, s / k + p), ((c + 1) / k - p, s / k + p), ((c + 1) / k - p, (s + 1) / k - p), (c / k + p, (s + 1) / k - p)]
