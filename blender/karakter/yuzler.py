"""Asker yuzleri -> oyun/karakter/yuz_01..14.glb (tek 'face' yuzeyi, asker_* ile ayni 80 kemik ve sira)
blender -b --factory-startup -P blender/karakter/yuzler.py [-- 1 5 ...]   Kaynak: Microsoft Rocketbox (MIT), kaynak/rocketbox"""
import bpy, bmesh, os, sys, tempfile, math, numpy as np
from mathutils import Matrix, Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kadin_isk
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; RB = P + "/kaynak/rocketbox/Assets/Avatars/"; TMP = tempfile.mkdtemp(); N_ = 1024
# parlak: ten aydinlik carpani; doy: doygunluk; sakal: boyanan kirli sakal gucu; iz: 3B kirik cizgi (m, yuz -y'ye bakar); yas: kirisiklik
Y = {
 1: dict(a="Professions/Gardener_Male_01", d="m106", doy=.84, k=.92),
 2: dict(a="Professions/Delivery_Male_01", d="m112", doy=.85, k=1.0, kaynak=1.695, sac=(.020, .014, .010)),
 3: dict(a="Professions/Business_Male_04", d="m015", doy=.80, k=.90, sakal=.45, srenk=(.20, .16, .13)),
 4: dict(a="Professions/Medical_Male_03", d="m153", doy=.78, k=.92),
 5: dict(a="Professions/Sports_Male_01", d="m021", doy=.84, k=.95),
 6: dict(a="Adults/Male_Adult_12", d="m007", doy=.90, k=1.12),
 7: dict(a="Professions/Wood_Male_01", d="m110", doy=.86, k=1.05, kaynak=1.692, sac=(.016, .013, .011)),
 8: dict(a="Adults/Male_Adult_13", d="m010", doy=.74, k=.92, iz=[(.052, 1.716), (.044, 1.700), (.041, 1.672), (.047, 1.655)]),
 9: dict(a="Professions/Security_Male_01", d="m171", doy=.76, k=.93, sapka=1),
 10: dict(a="Professions/Military_Male_04", d="sm005", doy=.86, k=1.0, cene=.004),
 11: dict(a="Professions/Military_Male_05", d="sm022", doy=.80, k=.94, sapka=1, sakal=.75, srenk=(.07, .055, .045), iz=[(-.050, 1.668), (-.041, 1.652), (-.036, 1.634), (-.030, 1.622)]),
 12: dict(a="Professions/Police_Male_06", d="m175", doy=.80, k=.98, sakal=.8, srenk=(.06, .045, .035)),
 13: dict(a="Adults/Male_Adult_11", d="m001", doy=.82, k=.88, sakal=.35, srenk=(.32, .15, .06)),
 14: dict(a="Professions/Military_Male_03", d="sm004", doy=.80, k=.95, gozluk=1, sakal=.30, srenk=(.14, .10, .07)),
 15: dict(a="Professions/Business_Male_02", d="m008", doy=.80, k=.95),
 16: dict(cene=.006, a="Professions/Business_Male_05", d="m016", doy=.86, k=1.0),
 17: dict(a="Professions/Business_Male_07", d="m018", doy=.74, k=.92),
 18: dict(cene=.008, a="Adults/Male_Adult_03", d="m004", doy=.72, k=.94, iz=[(-.030, 1.712), (-.036, 1.702), (-.044, 1.690)]),
 19: dict(a="Adults/Male_Adult_07", d="m013", doy=.84, k=.95, sakal=.45, srenk=(.05, .035, .025)),
 20: dict(a="Adults/Male_Adult_14", d="m012", yaka=1, doy=.70, k=.92, sakal=.35, srenk=(.20, .16, .13)),
 21: dict(a="Adults/Male_Adult_16", d="m019", doy=.80, k=.93),
 22: dict(a="Adults/Male_Adult_20", d="m027", doy=.78, k=.92, sakal=.60, srenk=(.085, .055, .04)),
 23: dict(a="Professions/Police_Male_07", d="m176", doy=.80, k=.95),
 24: dict(a="Professions/Police_Male_04", d="m173", doy=.80, k=.94, sapka=1.65, iz=[(.020, 1.640), (.027, 1.632), (.036, 1.628)]),
 25: dict(a="Professions/Sports_Male_02", d="m301", doy=.82, k=.94),
 26: dict(a="Professions/Police_Male_01", d="m220", doy=.84, k=1.0, sapka=1),
 27: dict(cene=.004, a="Professions/Construction_Male_05", d="m104", doy=.74, k=.92, sakal=.40, srenk=(.26, .20, .14)),
 28: dict(a="Professions/Pilot_Male_02", d="m151", doy=.78, k=.94, sapka=1, kaynak=1.702, sac=(.085, .070, .058)),
 29: dict(a="Adults/Male_Adult_10", d="m024", doy=.80, k=.95),
 30: dict(a="Adults/Male_Adult_04", d="m006", kaynak=1.712, sac=(.014, .011, .010), cene=.008, doy=.84, k=1.0, sakal=.35, srenk=(.035, .028, .024)),
 31: dict(a="Adults/Male_Adult_15", d="m204", cene=.007, sapka=1, doy=.82, k=.95),
 32: dict(a="Adults/Male_Adult_19", d="m250", sapka=1, doy=.80, k=.95),
 33: dict(a="Adults/Male_Adult_18", d="m023", doy=.86, k=1.15),
 34: dict(a="Professions/Business_Male_06", d="m025", cene=.006, doy=.80, k=.94, sakal=.45, srenk=(.06, .045, .035)),
 35: dict(a="Adults/Male_Adult_06", d="m011", doy=.80, k=.93),
 36: dict(a="Professions/Police_Male_03", d="m172", sapka=1.68, doy=.72, k=.92, sakal=.30, srenk=(.16, .11, .08)),
 37: dict(a="Professions/Sports_Male_04", d="m026", yaka=1, doy=.80, k=.94, sakal=.55, srenk=(.07, .05, .04)),
 38: dict(a="Professions/Pilot_Male_03", d="m167", yaka=1, sapka=1.68, doy=.86, k=.94, sakal=.30, srenk=(.24, .20, .17)),
 39: dict(a="Adults/Male_Adult_08", d="m014", doy=.80, k=.95, iz=[(-.046, 1.706), (-.050, 1.694), (-.050, 1.682)]),
 # kadinlar: 101.. -> yuz_k01..  cil: cil yogunlugu, boya: yuz boyasi, orgu: enseye orgu (sac rengi dokunun kendisinden)
 101: dict(a="Adults/Female_Adult_04", d="f004", kuyruk=1, tepe=1, doy=.82, k=.95, iz=[(.046, 1.712), (.050, 1.700), (.052, 1.690)]),
 102: dict(a="Professions/Military_Female_02", d="sf004", ense=.93, cene=.010, doy=.86, k=.95),
 103: dict(a="Professions/Medical_Female_01", d="f152", cene=.004, kuyruk=1, doy=.84, k=.92),
 104: dict(a="Adults/Female_Adult_02", d="f002", cene=.004, kuyruk=1, doy=.74, k=.92, orgu=1),
 105: dict(a="Professions/Medical_Female_02", d="f153", cene=.004, kuyruk=1, doy=.76, k=.92, orgu=1),
 106: dict(a="Adults/Female_Adult_07", d="f007", kuyruk=1, tepe=1, doy=.80, k=.95, cil=1),
 107: dict(a="Adults/Female_Adult_06", d="f202", doy=.82, k=.95, cene=.007, esarp=(.115, .088, .055)),
 108: dict(a="Professions/Sports_Female_01", d="f021", doy=.78, k=.94, boya=(.022, .026, .016)),
 109: dict(a="Professions/Sports_Female_02", d="f013", kuyruk=.030, ense=.95, tepe=1, doy=.80, k=.93),
 110: dict(a="Professions/Pilot_Female_01", d="f168", cene=.005, doy=.78, k=.92, iz=[(-.034, 1.655), (-.043, 1.648), (-.050, 1.636)]),
 111: dict(a="Professions/Business_Female_02", d="f015", cene=.004, doy=.74, k=.92),
 112: dict(a="Professions/Business_Female_04", d="f020", kuyruk=1, cene=.004, doy=.84, k=.94),
 113: dict(a="Adults/Female_Adult_12", d="f012", kuyruk=1, cene=.004, doy=.78, k=.93),
 114: dict(a="Professions/Business_Female_01", d="f014", cene=.018, doy=.88, k=1.0),
}
et = lambda no: f"k{no - 100:02d}" if no > 100 else f"{no:02d}"
lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4).astype(np.float32); srgb = lambda a: np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 1e-9, 1) ** (1 / 2.4) - .055).astype(np.float32)
def oku(f): # ust satir = v 1
    im = bpy.data.images.load(f); im.colorspace_settings.name = "Non-Color"; w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); a = a.reshape(h, w, 4)[..., :3]; k = w // N_; return a.reshape(N_, k, N_, k, 3).mean((1, 3)) # alt satir = v 0
def bul(x, k):
    for e in (0, 1):
        c = np.cumsum(np.concatenate([np.repeat(np.take(x, [0], e), k + 1, e), x, np.repeat(np.take(x, [-1], e), k, e)], e), e, dtype=np.float64); n = x.shape[e]; x = ((np.take(c, range(2 * k + 1, 2 * k + 1 + n), e) - np.take(c, range(0, n), e)) / (2 * k + 1)).astype(np.float32)
    return x
def kaydet(a, ad, cs):
    h, w = a.shape[:2]; im = bpy.data.images.new(ad, w, h); im.colorspace_settings.name = cs; q = np.ones((h, w, 4), np.float32); q[..., :3] = np.clip(srgb(a) if cs == "sRGB" else a, 0, 1); im.pixels.foreach_set(q.ravel()); d_ = f"{TMP}/{ad.rsplit('_', 1)[0]}"; os.makedirs(d_, exist_ok=True); f = f"{d_}/{ad.split('_')[-1]}.png"; im.filepath_raw = f; im.file_format = "PNG"; im.save(); im = bpy.data.images.load(f); im.name = ad.split('_')[-1]; im.colorspace_settings.name = cs; return im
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
def raster(me, kan): # kan: (kose sayisi, c) -> uv uzayinda harita (alt satir v 0)
    H = np.zeros((N_, N_, kan.shape[1]), np.float32); D = np.zeros((N_, N_), bool); uv = me.uv_layers[0].data; me.calc_loop_triangles()
    for t in me.loop_triangles:
        q = np.array([uv[l].uv[:] for l in t.loops]) % 1.00001 * N_ - .5; k = kan[list(t.vertices)]; x0, y0 = np.floor(q.min(0)).astype(int) - 1; x1, y1 = np.ceil(q.max(0)).astype(int) + 1
        if x1 - x0 > 700 or y1 - y0 > 700: continue
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(N_ - 1, x1), min(N_ - 1, y1); X, Y_ = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); (ax, ay), (bx, by), (cx, cy) = q; d = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
        if abs(d) < 1e-9: continue
        a = ((by - cy) * (X - cx) + (cx - bx) * (Y_ - cy)) / d; b = ((cy - ay) * (X - cx) + (ax - cx) * (Y_ - cy)) / d; c = 1 - a - b; ic = (a > -.02) & (b > -.02) & (c > -.02); H[Y_[ic], X[ic]] = a[ic, None] * k[0] + b[ic, None] * k[1] + c[ic, None] * k[2]; D[Y_[ic], X[ic]] = True
    return H, D
yum = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def kuyruk(me, esik): # at kuyrugu / tepe topuzu kesilir: kisa sacli basin yuzeyinden 12 mm'den fazla tasan sac silinir, delik kapanir
    from mathutils.bvhtree import BVHTree
    e = set(bpy.data.objects); a2, m2 = kadin_isk.al("Adults/Female_Adult_13"); kadin_isk.donustur(a2, m2); hi = [i for i, m in enumerate(m2.data.materials) if m.name.split(".")[0].endswith("_head")]; bv = BVHTree.FromPolygons([v.co + Vector((0, 0, kadin_isk.DZ)) for v in m2.data.vertices], [p.vertices[:] for p in m2.data.polygons if p.material_index in hi]); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in e]
    bm = bmesh.new(); bm.from_mesh(me.data); uv = bm.loops.layers.uv[0]; F = set(); sc = sorted(l[uv].uv[:] for f in bm.faces if f.calc_center_median().y > .045 and 1.68 < f.calc_center_median().z < 1.74 for l in f.loops); u0 = sc[len(sc) // 2]
    for v in bm.verts:
        if v.co.y > .035 and v.co.z > 1.50:
            q, nn, _, d = bv.find_nearest(v.co)
            if (v.co - q).dot(nn) > esik or v.co.y > .090 + esik: F.add(v)
    S = [f for f in bm.faces if any(v in F for v in f.verts)]; print("  kuyruk", len(S)); bmesh.ops.delete(bm, geom=S, context="FACES"); K = [k for k in adalar(bm) if len(k) < 60 and min(v.co.y for f in k for v in f.verts) > .02]; bmesh.ops.delete(bm, geom=[f for k in K for f in k], context="FACES")
    E = [e for e in bm.edges if len(e.link_faces) == 1 and min(v.co.y for v in e.verts) > .02 and min(v.co.z for v in e.verts) > 1.56]
    if E:
        y = bmesh.ops.holes_fill(bm, edges=E, sides=0)["faces"]
        for f in bmesh.ops.triangulate(bm, faces=y)["faces"]:
            f.smooth = True; f.material_index = E[0].link_faces[0].material_index if E[0].is_valid else 0
            for l in f.loops: l[uv].uv = (u0[0] + l.vert.co.x * .15, u0[1] + (l.vert.co.z - 1.66) * .15) # sac dokusu
    bm.to_mesh(me.data); bm.free()
def orgu(me): # enseden sirta uc tutamli orgu; doku: basin arkasindaki sac bolgesi
    V = [v for v in me.data.vertices if 1.625 < v.co.z < 1.66 and abs(v.co.x) < .03 and v.co.y > .03]; tp = max(V, key=lambda v: v.co.y).co.copy(); uvl = me.data.uv_layers[0].data; sac = [uvl[l].uv[:] for p in me.data.polygons for l in p.loop_indices if 1.69 < me.data.vertices[me.data.loops[l].vertex_index].co.z < 1.75 and me.data.vertices[me.data.loops[l].vertex_index].co.y > .03]; u0 = sorted(sac)[len(sac) // 2]
    bm = bmesh.new(); bm.from_mesh(me.data); uv = bm.loops.layers.uv[0]; dl = bm.verts.layers.deform.verify(); g = {q.name: q.index for q in me.vertex_groups}; n = 7; hd = g["Bip01 Head"]; nk = g.get("Bip01 Neck", hd); m0 = bm.faces[0].material_index if (bm.faces.ensure_lookup_table() or True) else 0; yol = lambda t: tp + Vector((0, -.004 + .030 * math.sin(min(t * 2.2, 1) * 1.57) - .010 * t, -.012 - .165 * t)); kal = lambda t: .0135 * min(1, .45 + t * 4) * (1 - .45 * max(0, t - .55) / .45); N = 26
    for k in range(3):
        H = []
        for i in range(N + 1):
            t = i / N; f = t * 6.283 * 2.3 + k * 2.094; r = kal(t); c = yol(t) + Vector((math.sin(f) * r * 1.05, math.sin(2 * f) * r * .55, 0)); q = []
            for j in range(n): a = j * 6.283 / n; v = bm.verts.new(c + Vector((math.cos(a) * r * .80, math.sin(a) * r * .70, 0))); w = max(0, min(1, (t - .15) / .5)); v[dl][hd] = 1 - .6 * w; v[dl][nk] = v[dl].get(nk, 0) + .6 * w; q.append(v)
            H.append(q)
        for i in range(N):
            for j in range(n):
                fc = bm.faces.new((H[i][(j + 1) % n], H[i][j], H[i + 1][j], H[i + 1][(j + 1) % n])); fc.smooth = True; fc.material_index = m0
                for l, (a, b) in zip(fc.loops, ((j + 1, i), (j, i), (j, i + 1), (j + 1, i + 1))): l[uv].uv = (u0[0] + (a / n - .5) * .030, u0[1] + ((b % 9) / 9 - .5) * .035)
        for q, ters in ((H[0], 0), (H[-1], 1)):
            fc = bm.faces.new(q if ters == 0 else q[::-1]); fc.material_index = m0
            for l in fc.loops: l[uv].uv = u0
    bm.to_mesh(me.data); bm.free()
def kapak_kapat(arm, me): # goz_kirp'te goz kuresi hala gorunuyorsa kapak agirligi en az gereken kadar artar (dinlenme bicimi degismez)
    import mimik; from mathutils.bvhtree import BVHTree; C_ = mimik.C.inverted(); D = {k: (lambda s: Matrix.Translation(s) @ M @ Matrix.Translation(-s))(arm.data.bones[k].head_local - C_ @ mimik.REST[k][0].translation) for k, M in mimik.delta("goz_kirp", 1).items()}
    d = me.data; g = {q.index: q.name for q in me.vertex_groups}; W = [{g[q.group]: q.weight for q in v.groups} for v in d.vertices]; GZ = {v.index for v in d.vertices if max(W[v.index].get("Bip01 LEye", 0), W[v.index].get("Bip01 REye", 0)) > .9}; E = [arm.data.bones[f"Bip01 {k}Eye"].head_local for k in "LR"]; P_ = [p.vertices[:] for p in d.polygons]
    def carp(w, a, b):
        t = {k: (w[k] * (a if "Top" in k else b)) for k in w if "EyeBlink" in k}; s = sum(t.values())
        if not s: return w
        if s > 1: t = {k: v / s for k, v in t.items()}; s = 1
        o = {k: v for k, v in w.items() if k not in t}; so = sum(o.values()); return {**t, **{k: v * (1 - s) / so for k, v in o.items() if so > 1e-6}}
    def acik(a, b):
        K = []
        for v in d.vertices:
            w = carp(W[v.index], a, b); M = Matrix.Identity(4) * 0; t = sum(w.values()) or 1
            for k, q in w.items(): M += D.get(k, Matrix()) * (q / t)
            K.append(M @ v.co if w else v.co.copy())
        T = BVHTree.FromPolygons(K, P_); n = 0
        for e in E:
            for i in range(-8, 9):
                for j in range(-7, 6): h = T.ray_cast(Vector((e.x + i * .002, -.4, e.z + j * .0015)), Vector((0, 1, 0))); n += h[2] is not None and all(q in GZ for q in P_[h[2]])
        return n
    sec = None; n0 = acik(1, 1)
    for a, b in ((1, 1), (1.1, 1), (1.2, 1.1), (1.3, 1.2), (1.45, 1.35), (1.6, 1.5), (1.8, 1.8), (2.1, 2.1)):
        n = acik(a, b)
        if sec is None or n < sec[0] - 1: sec = (n, a, b)
        if n <= 3: break
    if sec[1:] != (1, 1):
        ix = {v: k for k, v in g.items()}
        for v in d.vertices:
            if any("EyeBlink" in k for k in W[v.index]): [me.vertex_groups[ix[k]].add([v.index], q, "REPLACE") for k, q in carp(W[v.index], *sec[1:]).items()]
    print("  kapak acik isin", n0, "->", sec)
def kapak_normal(arm, me): # oyun, kapak normalini kemikle dondurur; dinlenme normali oyle yazilir ki goz KAPALIYKEN dogru baksin (yoksa goz cukuru kararir)
    import mimik; C_ = mimik.C.inverted(); D = {k: (lambda s: Matrix.Translation(s) @ M @ Matrix.Translation(-s))(arm.data.bones[k].head_local - C_ @ mimik.REST[k][0].translation) for k, M in mimik.delta("goz_kirp", 1).items()}
    d = me.data; g = {q.index: q.name for q in me.vertex_groups}; n = len(d.vertices); Q = []; T = np.zeros(n); kp = d.copy()
    for v in d.vertices:
        w = sum(q.weight for q in v.groups) or 1; M = Matrix.Identity(4) * 0
        for q in v.groups: M += D.get(g[q.group], Matrix()) * (q.weight / w)
        Q.append(M); c = M @ v.co; kp.vertices[v.index].co = c; T[v.index] = sum(q.weight for q in v.groups if "EyeBlink" in g[q.group]) / w
    kp.update(); T1 = T.copy()
    for e in d.edges: a, b = e.vertices; T1[a] = max(T1[a], T[b] * .6); T1[b] = max(T1[b], T[a] * .6)
    N = [Vector(q.vector) for q in d.corner_normals]; K = [Vector(q.vector) for q in kp.vertex_normals]; say = 0
    for i, l in enumerate(d.loops):
        v = l.vertex_index
        if T1[v] > .03: k = (Q[v].to_3x3().inverted() @ K[v]).normalized(); t = min(1, T1[v] * 2.2) * .85; N[i] = (N[i] * (1 - t) + k * t).normalized(); say += 1
    d.normals_split_custom_set([q[:] for q in N]); bpy.data.meshes.remove(kp); print("  kapak normali", say)
def yap(no):
    A = Y[no]; bpy.ops.wm.read_factory_settings(use_empty=True); rng = np.random.default_rng(no); ad = A["a"].split("/")[1]; T = f"{RB}{A['a']}/Textures/{A['d']}_head_"
    bpy.ops.import_scene.fbx(filepath=f"{RB}{A['a']}/Export/{ad}.fbx"); arm = next(o for o in bpy.data.objects if o.type == "ARMATURE"); me = next(o for o in bpy.data.objects if o.type == "MESH"); arm.animation_data_clear()
    for p in arm.pose.bones: p.matrix_basis = Matrix()
    bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); me.select_set(True); bpy.context.view_layer.objects.active = arm; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); kad = no > 100
    if kad: T_ = kadin_isk.donustur(arm, me); [setattr(v.co, "z", v.co.z + kadin_isk.DZ) for v in me.data.vertices] # isleme erkek yuksekliginde, sonda geri iner
    bm = bmesh.new(); bm.from_mesh(me.data); hm = {i for i, m in enumerate(me.data.materials) if m and m.name.split(".")[0].endswith("_head")}; S = []; bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index not in hm], context="FACES")
    for k in adalar(bm):
        v = [x.co for f in k for x in f.verts]; a = [min(q[i] for q in v) for i in range(3)]; b = [max(q[i] for q in v) for i in range(3)]
        if b[2] < (1.51 if kad else 1.47): S += k
        if kad and len(k) < 400 and a[2] > 1.52 and min(abs(a[0]), abs(b[0])) > .052: S += k; print("  kupe", no, len(k), [round(x, 3) for x in a + b])
        if A.get("sapka") and a[2] > (1.69 if A["sapka"] == 1 else A["sapka"]) and b[2] > 1.74: S += k; print("  sapka", no, len(k), [round(x, 3) for x in a + b])
        if A.get("gozluk") and a[1] < -.12 and a[2] > 1.64 and b[2] < 1.73: S += k; print("  gozluk", no, len(k))
    bmesh.ops.delete(bm, geom=S, context="FACES"); bmesh.ops.delete(bm, geom=[f for f in bm.faces if max(v.co.z for v in f.verts) < 1.478 or (max(v.co.z for v in f.verts) < 1.535 and max(abs(v.co.x) for v in f.verts) > .079)], context="FACES"); bm.to_mesh(me.data); bm.free()
    if A.get("kuyruk"): kuyruk(me, max(.009, A["kuyruk"] % 1))
    if kad and not A.get("esarp"): # gogus derisi yakanin altinda kalir: poz alinca yelekten cikmasin
        bm = bmesh.new(); bm.from_mesh(me.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if max(v.co.z for v in f.verts) < 1.507], context="FACES")
        for v in bm.verts:
            t = max(0, min(1, (1.535 - v.co.z) / .03))
            if t: v.co.x *= 1 - .22 * t; v.co.y = -.012 + (v.co.y + .012) * (1 - .12 * t)
        bm.to_mesh(me.data); bm.free()
    if A.get("yaka"): # boyun etegi gomlek yakasinin icine cekilir
        for v in me.data.vertices: t = max(0, min(1, (1.540 - v.co.z) / .035)); v.co.x *= 1 - .16 * t; v.co.y = -.012 + (v.co.y + .012) * (1 - .14 * t)
    if A.get("ense"): # ensedeki sac kabarigi iceri
        for v in me.data.vertices:
            t = max(0, min(1, (v.co.y - .005) / .03)) * max(0, min(1, (v.co.z - 1.56) / .02)); v.co.x *= 1 - (1 - A["ense"]) * t; v.co.y *= 1 - 1.6 * (1 - A["ense"]) * t
    if A.get("tepe"): # bere/kep icine sigan tepe
        for v in me.data.vertices:
            t = max(0, min(1, (v.co.z - 1.742 + .10 * max(0, v.co.y)) / .02))
            if t: q = Vector((0, -.01, 1.72)); v.co = q + (v.co - q) * (1 - .10 * t)
    if A.get("esarp"): # omuza inen ortu -> boyna sarili atki, tepesi kask icine siger
        for v in me.data.vertices:
            q = v.co; r = math.hypot(q.x, q.y + .01); ic_ = q.y < -.085 and abs(q.x) < .062 and q.z > 1.56
            if not ic_: L_ = .088 + .020 * max(0, min(1, (q.z - 1.50) / .08)) - .012 * max(0, min(1, (q.z - 1.70) / .08)); k_ = min(1, (L_ + .012 * math.sin(q.z * 160 + q.x * 40)) / max(r, 1e-6)) if q.z < 1.62 else min(1, L_ / max(r, 1e-6)); q.x *= k_; q.y = (q.y + .01) * k_ - .01
            if q.z > 1.775: q.z = 1.775 + (q.z - 1.775) * .4
    if A.get('cene'): # kask kayisina yer: cene ucu iceri
        for v in me.data.vertices: t = max(0, 1 - abs(v.co.z - 1.578) / .020) * max(0, min(1, (-.085 - v.co.y) / .02)); v.co.y += A['cene'] * t
    sap = np.zeros(len(me.data.vertices), np.float32)
    if A.get("kaynak"): # basa kaynakli sapka: kel kafatasina cekilir, kisa saca boyanir
        e = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=f"{RB}" + ("Professions/Medical_Female_02/Export/Medical_Female_02.fbx" if kad else "Professions/Business_Male_04/Export/Business_Male_04.fbx")); y = [o for o in bpy.data.objects if o not in e]; a2 = next(o for o in y if o.type == "ARMATURE"); m2 = next(o for o in y if o.type == "MESH"); a2.animation_data_clear()
        for p in a2.pose.bones: p.matrix_basis = Matrix()
        bpy.context.view_layer.update(); from mathutils.bvhtree import BVHTree; hi = [i for i, m in enumerate(m2.data.materials) if m.name.split(".")[0].endswith("_head")]; bv = BVHTree.FromPolygons([m2.matrix_world @ v.co for v in m2.data.vertices], [p.vertices[:] for p in m2.data.polygons if p.material_index in hi])
        for v in me.data.vertices:
            if v.co.z < A.get("alt", 1.640): continue
            q, nn, _, d = bv.find_nearest(v.co); dis = (v.co - q).dot(nn)
            if (v.co.z > A['kaynak'] and dis > (.0025 if v.co.z > 1.72 else .005)) or v.co.z > 1.75 or (dis > .010 and v.co.y > -.09): v.co = q + nn * .0035; sap[v.index] = 1
        for o in y: bpy.data.objects.remove(o)
    gi = {g.name: g.index for g in me.vertex_groups}; ce = {gi[k] for k in gi if any(q in k for q in ("MJaw", "BottomLip", "MouthBottom", "Tongue"))}; cw = np.array([sum(g.weight for g in v.groups if g.group in ce) for v in me.data.vertices]); kom = {} # agiz ici: komsularindan kopuk agirlikli dis kosesi (Rocketbox hatasi) duzeltilir
    for e in me.data.edges: a, b = e.vertices; kom.setdefault(a, []).append(b); kom.setdefault(b, []).append(a)
    for v in me.data.vertices:
        q = v.co; k = kom.get(v.index, [])
        if k and 1.59 < q.z < 1.635 and abs(q.x) < .03 and -.125 < q.y < -.06 and abs(cw[v.index] - np.mean(cw[k])) > .6 and max(abs(cw[j] - np.mean(cw[k])) for j in k) < .35:
            j = min(k, key=lambda j: abs(cw[j] - np.mean(cw[k])))
            for g in list(v.groups): me.vertex_groups[g.group].remove([v.index])
            for g in me.data.vertices[j].groups: me.vertex_groups[g.group].add([v.index], g.weight, "REPLACE")
            print("  dis", no, v.index, [round(x, 3) for x in q], round(cw[v.index], 2))
    if A.get("orgu"): orgu(me); sap = np.concatenate([sap, np.zeros(len(me.data.vertices) - len(sap), np.float32)])
    # --- haritalar: konum + bolge agirliklari
    G = {g.index: g.name.replace("Bip01 ", "") for g in me.vertex_groups}; n = len(me.data.vertices); W = np.zeros((n, 3 + 7), np.float32); W[:, 8] = sap
    for v in me.data.vertices:
        W[v.index, :3] = v.co[:]
        for g in v.groups:
            k = G[g.group]
            if k in ("LEye", "REye"): W[v.index, 3] += g.weight
            if k in ("MUpperLip", "MBottomLip", "LUpperlip", "RUpperlip", "LMouthBottom", "RMouthBottom"): W[v.index, 4] += g.weight
            if k in ("MNose", "MMiddleEyebrow"): W[v.index, 5] += g.weight
            if "Eyebrow" in k: W[v.index, 6] += g.weight
            if k == "MTongue": W[v.index, 7] += g.weight
            if "EyeBlink" in k: W[v.index, 9] += g.weight
    H, D = raster(me.data, W); X, Yy, Z = H[..., 0], H[..., 1], H[..., 2]; goz, dud, tz, kas = (bul(H[..., i], 1) for i in (3, 4, 5, 6)); goz = (goz > .9).astype(np.float32); goz = bul(goz, 1)
    cf = T + "color_acu.tga" if os.path.exists(T + "color_acu.tga") else T + "color.tga"; c = lin(oku(cf)); A = {**A, "k": A["k"] * (1 if no in (2, 6, 7, 10) else .82)}; L = c.mean(2); c = (c * A["doy"] + L[..., None] * (1 - A["doy"])) * A["k"]
    sp = bul(yum(.02, .45, H[..., 8]), 2) * D
    ben = rng.normal(size=(N_, N_)).astype(np.float32); ince = ben - bul(ben, 1); orta = bul(rng.normal(size=(N_, N_)).astype(np.float32), 5) * 11; f_ = rng.uniform(0, 6, 9); buyuk = sum(np.sin(X * a + Yy * b + Z * c_ + f_[i]) for i, (a, b, c_) in enumerate([(70, 40, 25), (-45, 60, 70), (110, -30, 60), (30, 95, -80), (-90, 50, 130), (150, 60, -40), (60, -140, 90)])).astype(np.float32) * .62
    if A.get('kaynak'): kl = np.clip(.75 + .35 * ince + .25 * np.clip(orta, -2, 2), .2, 1.6); c = c * (1 - sp[..., None]) + np.array(A['sac'], np.float32) * kl[..., None] * sp[..., None]; L = c.mean(2)
    if A.get("esarp"):
        em = D * (1 - goz) * yum(1.42, 1.22, bul(c[..., 0], 3) / (bul(c[..., 2], 3) + .004)) * yum(.05, .12, bul(L, 3)); em = np.where((Yy < -.08) & (((np.abs(X) < .052) & (Z > 1.655) & (Z < 1.705)) | ((np.abs(X) < .032) & (Z > 1.60) & (Z < 1.64))), 0, em); em = bul(em.astype(np.float32), 1); em = np.maximum(em, yum(.105, .075, -Yy) * D * (Z < 1.9) * (1 - goz) * (np.abs(X) > -1) * yum(1.9, 1.6, bul(c[..., 0], 6) / (bul(c[..., 2], 6) + .004))); g_ = np.mgrid[0:N_, 0:N_]; dk = 1 + .10 * np.sin(g_[0] * 1.9) * np.sin(g_[1] * 1.9) - .45 * ((np.sin(g_[0] * .16) > .55) & (np.sin(g_[1] * .16) > .55)); Lo = np.clip(L / max(float(L[em > .8].mean()), 1e-3), .25, 1.5); c = c * (1 - em[..., None]) + np.array(A["esarp"], np.float32) * (Lo * dk)[..., None] * em[..., None]; L = c.mean(2)
    ten = (D & (L > 0)).astype(np.float32) * (1 - goz) * yum(1.15, 1.35, bul(c[..., 0], 4) / (bul(c[..., 2], 4) + .004)); agz = np.ones((N_, N_), np.float32); agz[:int(.41 * N_), :int(.22 * N_)] = 0; ten = bul(ten, 2) * agz # agiz ici, sac, kirpik, goz disi
    lek = 1 + ten * (.045 * np.clip(orta, -2, 2) + .05 * np.clip(buyuk, -2, 2)); c = c * lek[..., None]; c[..., 0] *= 1 + ten * .05 * np.clip(buyuk, -2, 2) # damar/lekelenme
    kiz = ten * (yum(.35, .6, tz) * .5 + yum(.03, .012, np.abs(np.abs(X) - .043)) * yum(1.638, 1.650, Z) * yum(1.676, 1.664, Z) * (Yy < -.09) * .5); c[..., 1] *= 1 - .10 * kiz; c[..., 2] *= 1 - .08 * kiz
    nh = oku(T + "normal.tga"); kab = np.zeros((N_, N_), np.float32)
    if A.get("sakal"): # cene, ust dudak, yanak alti; kil dagilimi
        al = yum(1.560, 1.578, Z) * yum(1.655, 1.612, Z + .35 * np.abs(X) * 0) * (Yy < -.02); yan = yum(1.70, 1.66, Z) * yum(.050, .062, np.abs(X)) * yum(.015, -.02, Yy) * yum(1.58, 1.60, Z); biy = yum(1.622, 1.625, Z) * yum(1.643, 1.637, Z) * yum(.036, .028, np.abs(X)); ag = yum(.030, .024, np.abs(X)) * yum(1.605, 1.609, Z) * yum(1.625, 1.621, Z)
        yanakust = yum(1.632 + .55 * 0, 1.618, Z - .62 * np.clip(np.abs(X) - .035, 0, 1)); m = np.clip(np.maximum(al * yanakust, np.maximum(yan, biy)) * (1 - ag) * (1 - yum(.25, .5, dud)), 0, 1) * D * (1 - goz); m = bul(m.astype(np.float32), 7) * agz; kil = np.clip(.55 + .75 * ince, 0, 1); s = np.clip(A["sakal"] * m * (.45 + .55 * kil), 0, .92); c = c * (1 - s[..., None]) + np.array(A["srenk"], np.float32) * (.35 + .5 * kil[..., None]) * s[..., None]; kab += -.5 * m * A["sakal"] * np.clip(ince, -2, 2); sk = m * A["sakal"]
    else: sk = np.zeros((N_, N_), np.float32)
    iz = np.zeros((N_, N_), np.float32)
    if A.get("iz"):
        d = np.full((N_, N_), 9., np.float32)
        for (x0, z0), (x1, z1) in zip(A["iz"], A["iz"][1:]): t = np.clip(((X - x0) * (x1 - x0) + (Z - z0) * (z1 - z0)) / ((x1 - x0) ** 2 + (z1 - z0) ** 2), 0, 1); d = np.minimum(d, np.hypot(X - x0 - t * (x1 - x0), Z - z0 - t * (z1 - z0)))
        d = d + .0004 * np.clip(orta, -2, 2); on = (Yy < -.06) * D * (1 - goz); iz = np.exp(-(d / .0011) ** 2) * on; cv = np.exp(-(d / .0032) ** 2) * on; c = c * (1 - .30 * cv[..., None] * np.array([.15, 1, 1], np.float32)); c = c * (1 - .7 * iz[..., None]) + np.array([.62, .42, .36], np.float32) * A["k"] * .75 * .7 * iz[..., None]; kab += 2.2 * iz
    # goz: beyazi hafif kisilir, kenari koyulur (cam gibi parlak bakmasin)
    c = np.where(goz[..., None] > .5, c * .82, c)
    if kad: # dudak boyasi ve far solar: sahada makyaj yok
        dm = yum(.25, .6, dud) * D * (1 - goz); Ld = c.mean(2, keepdims=True); tn = c[(ten > .8) & (Z > 1.62) & (Yy < -.06)].mean(0); tn = tn / tn.mean(); c = c + (Ld * (tn * np.array([1.10, .93, .94], np.float32)) * .95 - c) * (.55 * dm[..., None]); gk = np.exp(-((np.abs(X) - .032) / .022) ** 2 - ((Z - 1.690) / .013) ** 2) * (Yy < -.07) * ten; c = c + (c.mean(2, keepdims=True) * tn * 1.05 - c) * (.6 * gk[..., None])
    kp = np.clip(bul(yum(.30, .65, H[..., 9]), 1), 0, 1) * D * (1 - goz); tn_ = np.median(c[(ten > .8) & (Z > 1.63) & (Z < 1.70) & (Yy < -.06)], 0); Lk = c.mean(2, keepdims=True); hd_ = float(tn_.mean()) * .66 # kapak derisi: kapaninca koyu far lekesi degil ten gorunsun, kirpik cizgisi kalir
    c = c + (tn_ * .66 / max(hd_, 1e-4) * (hd_ * .75 + .25 * Lk) - c) * (kp[..., None] * yum(hd_, hd_ * .55, Lk) * .9)
    if A.get("cil"):
        r_ = np.zeros((N_, N_), np.float32); q = rng.integers(0, N_, (9000, 2)); r_[q[:, 0], q[:, 1]] = rng.uniform(.3, 1, 9000); r_ = bul(bul(r_, 1), 1) * 9; bl = np.exp(-((Z - 1.660) / .020) ** 2) * yum(.068, .045, np.abs(X)) * (Yy < -.06) * ten + .18 * ten * (Z > 1.60); q = np.clip(r_ * bl * 1.1, 0, .75)[..., None]; c = c * (1 - q) + c * np.array([.62, .42, .30], np.float32) * q
    if A.get("boya"): # iki yanakta ve alinda capraz kamuflaj boyasi, kenari silik
        ax = np.abs(X); s_ = np.maximum(np.exp(-((Z - 1.652 + .45 * (ax - .040)) / .0085) ** 4) * yum(.020, .028, ax), np.exp(-((Z - 1.722 - .5 * X) / .0075) ** 4) * yum(.055, .046, ax)); s_ = np.maximum(s_, np.exp(-((Z - 1.630 + .5 * (ax - .040)) / .0055) ** 4) * yum(.030, .038, ax)); s_ = np.clip(s_ * (.80 + .22 * np.clip(orta, -2, 2) + .12 * np.clip(ince, -2, 2)), 0, .88) * (Yy < -.02) * D * (1 - goz); c = c * (1 - s_[..., None]) + np.array(A["boya"], np.float32) * s_[..., None]
    # --- gozenek normali: noktasal cukurlar + ince cizgi
    gz = np.zeros((N_, N_), np.float32); q = rng.integers(0, N_, (26000, 2)); gz[q[:, 0], q[:, 1]] = -1; gz = bul(gz, 1) * 9; gz = gz * .9 + .22 * ince; gu = ten * (.55 + .6 * yum(.2, .5, tz)) * (1 - .6 * yum(.3, .6, dud)); kab += gz * gu * .55 + .35 * orta * ten * .3
    dx = np.gradient(kab, axis=1); dy = np.gradient(kab, axis=0); nh = nh.copy(); nh[..., 0] -= np.clip(dx * .13, -.14, .14); nh[..., 1] -= np.clip(dy * .13, -.14, .14)
    if A.get('kaynak'): nh = nh * (1 - sp[..., None]) + np.stack([.5 + .12 * np.clip(ince, -2, 2), .5 + .05 * np.clip(orta, -2, 2), np.ones_like(sp)], 2) * sp[..., None]
    nh = np.where(goz[..., None] > .5, np.array([.5, .5, 1], np.float32), nh)
    # --- puruzluluk: T bolgesi yagli, dudak nemli, sac/sakal mat, goz islak
    koyu = yum(.16, .05, bul(L, 2)) * (1 - ten); pu = .56 + .05 * np.clip(orta, -2, 2) * ten + .05 * np.clip(gz, -1, 1) * ten - .13 * yum(.2, .55, tz) * ten - .16 * yum(.35, .7, dud) + .16 * koyu + .14 * sk - .10 * iz; pu = np.clip(pu, .30, .85); pu = np.where(goz > .5, .07, pu)
    ao = 1 - .35 * bul(np.clip(bul(L, 10) - L, 0, .2) / .2, 1) * D
    im = [kaydet(c, f"yuz_{et(no)}_renk", "sRGB"), kaydet(np.clip(nh, 0, 1), f"yuz_{et(no)}_n", "Non-Color"), kaydet(np.stack([ao, pu, np.zeros_like(pu)], 2).reshape(N_ // 2, 2, N_ // 2, 2, 3).mean((1, 3)), f"yuz_{et(no)}_orm", "Non-Color")]
    m = bpy.data.materials.new("face"); m.name = "face"; m.use_nodes = True; m.use_backface_culling = True; # ters yuzler acik agizda gorunmesin
    N, K = m.node_tree.nodes, m.node_tree.links; b = next(x for x in N if x.type == "BSDF_PRINCIPLED"); t = [N.new("ShaderNodeTexImage") for _ in im]
    for q, i in zip(t, im): q.image = i
    K.new(t[0].outputs[0], b.inputs["Base Color"]); q = N.new("ShaderNodeNormalMap"); K.new(t[1].outputs[0], q.inputs[1]); K.new(q.outputs[0], b.inputs["Normal"]); s = N.new("ShaderNodeSeparateColor"); K.new(t[2].outputs[0], s.inputs[0]); K.new(s.outputs[1], b.inputs["Roughness"]); K.new(s.outputs[2], b.inputs["Metallic"])
    if kad: [setattr(v.co, "z", v.co.z - kadin_isk.DZ) for v in me.data.vertices]
    me.data.materials.clear(); me.data.materials.append(m)
    for p in me.data.polygons: p.material_index = 0; p.use_smooth = True
    while me.data.color_attributes: me.data.color_attributes.remove(me.data.color_attributes[0])
    for u in list(me.data.uv_layers)[1:]: me.data.uv_layers.remove(u)
    for o in list(bpy.data.objects):
        if o not in (me, arm): bpy.data.objects.remove(o)
    for a in list(bpy.data.actions): bpy.data.actions.remove(a)
    me.data.uv_layers[0].name = "UVMap"; me.name = me.data.name = "Yuz"; me.modifiers.clear(); me.parent = None; me.matrix_world = Matrix(); arm.name = arm.data.name = "Iskelet"; me.parent = arm; me.modifiers.new("Armature", "ARMATURE").object = arm; bpy.context.view_layer.objects.active = me; bpy.ops.object.vertex_group_limit_total(limit=4); bpy.ops.object.vertex_group_normalize_all(lock_active=False)
    bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); me.select_set(True); f = f"{P}/oyun/karakter/yuz_{et(no)}.glb"
    bos_ = [v.index for v in me.data.vertices if sum(g.weight for g in v.groups) < .01]; bos_ and (me.vertex_groups.get("Bip01 Head") or me.vertex_groups.new(name="Bip01 Head")).add(bos_, 1, "REPLACE") # agirliksiz kose 81. kemik dogurur, oyun yuzu almaz
    kapak_kapat(arm, me); kapak_normal(arm, me)
    bpy.ops.export_scene.gltf(filepath=f, use_selection=True, export_animations=False, export_image_format="JPEG", export_jpeg_quality=90, export_vertex_color="NONE"); print("YUZ", no, ad, "ucgen", sum(len(p.vertices) - 2 for p in me.data.polygons), "KB", os.path.getsize(f) // 1000, "ten", [round(float(x), 3) for x in c[(ten > .8) & D].mean(0)])
M_ = {"m1": dict(maske=(.050, .052, .036), ten=(1.75, 1.60, 1.50), yukari=1), "m2": dict(maske=(.012, .013, .015), ten=(.42, .36, .32), yukari=0), "m3": dict(maske=(.115, .085, .055), ten=(1.25, 1.12, 1.0), yukari=1)}
def maskeli(ad): # asker_1 kar maskesi cesitleri: maske rengi, goz cevresi teni, gozluk kaskta ya da gozde
    A = M_[ad]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=P + "/oyun/karakter/asker_1.glb"); arm = next(o for o in bpy.data.objects if o.type == "ARMATURE"); me = next(o for o in bpy.data.objects if o.type == "MESH" and o.vertex_groups); i = next(k for k, m in enumerate(me.data.materials) if m.name == "face"); m = me.data.materials[i]
    bm = bmesh.new(); bm.from_mesh(me.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index != i], context="FACES"); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    gz = [k for k in adalar(bm) if (lambda v: min(x.co.z for x in v) > 1.62 and max(x.co.x for x in v) - min(x.co.x for x in v) > .1 and min(x.co.y for x in v) < -.13 and len(k) > 5)({x for f in k for x in f.verts})]; print("  gozluk adasi", [len(k) for k in gz])
    if A["yukari"]:
        for k in gz:
            for x in {x for f in k for x in f.verts}: t = max(0, min(1, (.04 - x.co.y) / .13)); x.co.z += .083 * t; x.co.y += .004 * t
    bm.to_mesh(me.data); bm.free(); me.data.materials.clear(); me.data.materials.append(m); [setattr(p, "material_index", 0) for p in me.data.polygons]
    N = m.node_tree.nodes; t = next(l.from_node for l in m.node_tree.links if l.to_socket.name == "Base Color"); im = t.image; w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); c = a.reshape(h, w, 4)[..., :3]; c = lin(c); oran = bul(c[..., 0], 2) / (bul(c[..., 2], 2) + .002); L = c.mean(2)
    H, D = raster(me.data, np.array([(*v.co, 1) for v in me.data.vertices], np.float32)); yz = D * yum(-.02, -.05, H[..., 1]) * yum(1.655, 1.665, H[..., 2]) * yum(1.735, 1.725, H[..., 2]); ten = bul(yz * yum(1.25, 1.45, oran), 1); kb = bul((D * (np.abs(oran - .92) < .16) * (L > .02) * (H[..., 1] > -.16)).astype(np.float32), 1) * (1 - ten)
    ort = float(L[kb > .8].mean()); print("  maske ort", round(ort, 3), "ten", round(float(L[ten > .8].mean()), 3)); c = c * (1 - kb[..., None]) + np.array(A["maske"], np.float32) * np.clip(L / ort, .3, 2.2)[..., None] * kb[..., None]; c = c * (1 + (np.array(A["ten"], np.float32) - 1) * ten[..., None])
    Lt = c.mean(2)[..., None]; c = c + (Lt * np.array([1.42, .94, .64], np.float32) * (1.25 if ad != "m2" else 1) - c) * (.8 * ten[..., None]) # goz cevresi kizarigi: makyaj gibi durmasin
    m.use_backface_culling = True; t.image = kaydet(c, f"yuz_{ad}_renk", "sRGB")
    for l in m.node_tree.links:
        if l.from_node.type == "TEX_IMAGE" and l.from_node is not t: l.from_node.image.name = ("n" if l.to_node.type == "NORMAL_MAP" else "orm")
    for o in list(bpy.data.objects):
        if o not in (me, arm): bpy.data.objects.remove(o)
    me.name = me.data.name = "Yuz"; bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); me.select_set(True); f = f"{P}/oyun/karakter/yuz_{ad}.glb"; kapak_kapat(arm, me); kapak_normal(arm, me); bpy.ops.export_scene.gltf(filepath=f, use_selection=True, export_animations=False, export_image_format="JPEG", export_jpeg_quality=90, export_vertex_color="NONE"); print("YUZ", ad, "ucgen", sum(len(p.vertices) - 2 for p in me.data.polygons), "KB", os.path.getsize(f) // 1000)
if __name__ == "__main__":
    for n in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [*map(et, Y), *M_]): maskeli(n) if n in M_ else yap(int(n[1:]) + 100 if n[0] == "k" else int(n))
