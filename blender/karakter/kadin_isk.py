"""Rocketbox kadin iskeletini oyun iskeletine oturtur: 80 kemik adi/sirasi ayni, kol/bacak/omurga acilari ve kol boyu erkeklerle ayni
(hareketler, silah tutusu, ayak IK'si bozulmaz), omuz dar, govde kisa. Ag yeni dinlenme durusuna bukulur.
Yuz kemikleri erkek konumunda kalir, yalniz goz ve kapaklar kadinin goz merkezine kayar: mimik.json aynen calisir."""
import bpy, os
from mathutils import Matrix, Vector
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; RB = P + "/kaynak/rocketbox/Assets/Avatars/"; DZ = .032; B = "Bip01 "; MR = {}
YUZ = ("Eye", "Lip", "lip", "Mouth", "Masseter", "Caninus", "Cheek", "Tongue", "Nose", "Jaw")
def al(yol): # fbx -> (arm, mesh) donusumleri uygulanmis, hareketsiz
    e = set(bpy.data.objects); ad = yol.split("/")[1]; bpy.ops.import_scene.fbx(filepath=f"{RB}{yol}/Export/{ad}.fbx"); y = [o for o in bpy.data.objects if o not in e]; arm = next(o for o in y if o.type == "ARMATURE"); me = next(o for o in y if o.type == "MESH"); arm.animation_data_clear()
    for p in arm.pose.bones: p.matrix_basis = Matrix()
    bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); me.select_set(True); bpy.context.view_layer.objects.active = arm; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); return arm, me
def erkek():
    if not MR:
        a, m = al("Professions/Military_Male_01"); MR.update({b.name: b.matrix_local.copy() for b in a.data.bones}); bpy.data.objects.remove(m); bpy.data.objects.remove(a)
    return MR
def hedef(F, clav): # kadin govdesi icin dinlenme matrisleri
    M = erkek(); T = {k: v.copy() for k, v in M.items()}; kay = lambda k, d: T.__setitem__(k, Matrix.Translation(d) @ T[k])
    ust = {}
    for k, z in ((B + "Spine1", 1.157), (B + "Spine2", 1.299)): T[k].translation.z = z
    for k in T:
        if k not in (B + "Pelvis", B + "Spine", B + "Spine1", B + "Spine2") and not any(q in k for q in ("Thigh", "Calf", "Foot", "Toe")): kay(k, Vector((0, 0, -DZ)))
    for s in "LR":
        c, u = T[f"{B}{s} Clavicle"].translation, T[f"{B}{s} UpperArm"].translation; d = (u - c).normalized() * (clav - (u - c).length)
        for k in T:
            if k.startswith(f"{B}{s} ") and any(q in k for q in ("UpperArm", "Forearm", "Hand", "Finger")): kay(k, d)
    H = F[B + "Head"].inverted(); HM = M[B + "Head"].inverted()
    for s in "LR":
        g = T[B + "Head"] @ (H @ F[f"{B}{s}Eye"].translation); d = g - T[f"{B}{s}Eye"].translation
        for k in (f"{B}{s}Eye", f"{B}{s}EyeBlinkTop", f"{B}{s}EyeBlinkBottom"): kay(k, d)
    return T
def ara(x, X, Y): # parcali dogrusal, uclarda egim 1
    if x <= X[0]: return Y[0] + x - X[0]
    for a, b, c, d in zip(X, X[1:], Y, Y[1:]):
        if x <= b: return c + (d - c) * (x - a) / (b - a)
    return Y[-1] + x - X[-1]
def donustur(arm, me, clav=.118, en=None, kol=1.0, but=1.0): # en: [(z, x/y olcegi), ...] hedef yukseklikte govde kesiti
    F = {b.name: b.matrix_local.copy() for b in arm.data.bones}; T = hedef(F, clav); D = {}; ZF = [F[B + k].translation.z for k in ("Pelvis", "Spine", "Spine1", "Spine2", "Neck")]; ZT = [T[B + k].translation.z for k in ("Pelvis", "Spine", "Spine1", "Spine2", "Neck")]; en = en or [(.8, 1), (1.5, 1)]; kes = lambda z: ara(min(max(z, en[0][0]), en[-1][0]), [e[0] for e in en], [e[1] for e in en])
    def gov(v): z = ara(v.z, ZF, ZT); s = kes(z); return Vector((v.x * s, (v.y - ara(min(max(v.z, .923), 1.454), [.923, 1.454], [.048, .060]) - .012) * s + .012, z))
    def yon(b, c, s=1.0, f0=None): # kemikten cocuga: en kisa donus + boyuna esneme, dik eksende s
        a, a2, t, t2 = f0 or F[b].translation, F[c].translation, T[b].translation, T[c].translation; u, w = (a2 - a), (t2 - t); R = u.rotation_difference(w).to_matrix().to_4x4(); k = w.length / u.length; w = w.normalized(); E = Matrix(((s, 0, 0), (0, s, 0), (0, 0, s))) + (k - s) * Matrix([[w[i] * w[j] for j in range(3)] for i in range(3)]); return Matrix.Translation(t) @ E.to_4x4() @ R @ Matrix.Translation(-a)
    D[B + "Neck"] = yon(B + "Neck", B + "Head"); bas = T[B + "Head"] @ F[B + "Head"].inverted()
    for k in F:
        if k == B + "Head" or any(q in k for q in YUZ): D[k] = bas
        elif any(q in k for q in ("Hand", "Finger", "Foot", "Toe")): D[k] = T[k] @ F[k].inverted()
    for s in "LR":
        o = f"{B}{s} "; D[o + "Clavicle"] = yon(o + "Clavicle", o + "UpperArm"); D[o + "UpperArm"] = yon(o + "UpperArm", o + "Forearm", kol); D[o + "Forearm"] = yon(o + "Forearm", o + "Hand", kol); D[o + "Thigh"] = yon(o + "Thigh", o + "Calf", but, F[o + "Thigh"].translation + Vector((0, .048, 0))); D[o + "Calf"] = yon(o + "Calf", o + "Foot", but)
    G = {g.index: g.name for g in me.vertex_groups}
    for v in me.data.vertices:
        q = Vector(); t = 0
        for g in v.groups:
            k = G[g.group]
            if k not in F or g.weight <= 0: continue
            q += (D[k] @ v.co if k in D else gov(v.co)) * g.weight; t += g.weight
        if t > 0: v.co = q / t
    bpy.ops.object.select_all(action="DESELECT"); bpy.context.view_layer.objects.active = arm; arm.select_set(True); bpy.ops.object.mode_set(mode="EDIT")
    for b in arm.data.bones: # ata once
        e = arm.data.edit_bones[b.name]; L = e.length; e.use_connect = False; e.matrix = T[b.name]; e.length = L
    bpy.ops.object.mode_set(mode="OBJECT"); return T
