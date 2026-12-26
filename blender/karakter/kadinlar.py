"""Kadin asker govdeleri -> oyun/karakter/asker_k1.glb (kask, telsiz, su hortumu) ve asker_k2.glb (bere, kalca genis/omuz dar, sade yelek)
blender -b --factory-startup -P blender/karakter/kadinlar.py [-- 1 2]   Kaynak: Rocketbox Military_Female_01 (MIT). Malzeme adlari ve sira asker_1..3 ile ayni."""
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.abspath(__file__)).replace("karakter", "ayar")]
import askerler as A_, kadin_isk as I; from askerler import *
AY = {1: dict(kum=(47, 45, 38), yelek=(33, 34, 28), bot=(30, 25, 21), eld=(29, 28, 26), kamuf=.22, clav=.118, en=[(.80, 1.02), (.95, 1.02), (1.12, 1.03), (1.35, 1.03), (1.5, 1)], kol=1.0, but=1.0, bere=None),
      2: dict(kum=(34, 38, 43), yelek=(27, 26, 25), bot=(19, 18, 18), eld=(22, 21, 21), kamuf=.10, clav=.109, en=[(.80, 1.07), (.95, 1.07), (1.12, .97), (1.35, .96), (1.5, .98)], kol=.95, but=1.05, bere=(24, 33, 26))}
T = I.RB + "Professions/Military_Female_01/Textures/sf003_"
def yap(no):
    A = AY[no]; bpy.ops.wm.read_factory_settings(use_empty=True); arm, me = I.al("Professions/Military_Female_01"); I.donustur(arm, me, A["clav"], A["en"], A["kol"], A["but"]); em = []; T2 = A_.TMP
    if no == 2: # kask, telsiz, hortum ve sag gogus cebi yok
        ayikla(me, lambda m, a, b: "helmet" in m or (m.endswith("body") and a[2] > 1.02 and b[2] < 1.60 and a[0] > .03 and b[2] - a[2] > .3) or (m.endswith("equipment") and b[2] > 1.40)); 
        for v in me.data.vertices: v.co.z += I.DZ # bereYap erkek yuksekligi bekler
        o = bereYap(me); em.append(o)
        for v in o.data.vertices: v.co.z -= .013 + .10 * (v.co.y - .0) * (v.co.y > 0) # kadin kafasi alcak; enseye dogru yatik
        for q in (me, o):
            for v in q.data.vertices: v.co.z -= I.DZ
    else: # cene kayisi genis ceneli yuzlere yer acar
        hi = {v for p in me.data.polygons if me.data.materials[p.material_index].name.split(".")[0].endswith("helmet") for v in p.vertices}
        for i in hi:
            q = me.data.vertices[i].co
            if q.z < 1.625: t = min(1, (1.625 - q.z) / .03); q.x *= 1 + .06 * t; q.y -= .004 * t * (q.y < -.05)
    # dokular (asker_1..3 ile ayni islem)
    c = doku(T + "body_color"); H, W = c.shape[:2]; s = golge(c, A["kamuf"]) * yipran(H, W); yama = [[(174, 632), (244, 648), (238, 764), (152, 748)], [(954, 646), (1024, 634), (1048, 750), (966, 766)], [(560, 424), (636, 424), (636, 452), (560, 452)], [(666, 1110), (704, 1110), (704, 1148), (666, 1148)]]; yb = cokgen(H, W, yama, 1)
    kum, yel, bot = sr(*A["kum"]), sr(*A["yelek"]), sr(*A["bot"]); L = c.mean(2); r = kum[None, None] * s[..., None]; sade = np.clip(L / .52, .12, 1.9) ** 1.15 * yipran(H, W)
    ym = cokgen(H, W, [[(488, 130), (716, 130), (722, 330), (718, 555), (745, 668), (816, 690), (816, 862), (382, 862), (382, 690), (465, 668), (490, 555), (482, 330)], R4(725, 185, 835, 300), R4(355, 862, 415, 1040), R4(790, 862, 840, 1040), R4(0, 40, 48, 130), R4(1155, 0, 1200, 130)]); r = karis(r, yel, ym, sade)
    r = karis(r, bot, cokgen(H, W, [R4(68, 524, 290, 592), R4(928, 524, 1170, 592), R4(290, 848, 366, 1045), R4(836, 848, 912, 1045), [(265, 1034), (440, 1034), (510, 1160), (490, 1200), (250, 1200)], [(760, 1034), (935, 1034), (955, 1200), (710, 1200), (695, 1160)]]), np.clip(L / .62, .1, 1.6) ** 1.4 * yipran(H, W))
    r = karis(r, sr(*A["eld"]), cokgen(H, W, [R4(0, 1034, 262, 1200), R4(940, 1034, 1200, 1200)]), np.clip(L / .40, .1, 1.8) ** 1.2)
    r = karis(r, sr(27, 27, 27), cokgen(H, W, [[(868, 325), (1003, 325), (1010, 462), (872, 462)]], 4), np.clip(L / .50, .1, 1.7)); r = karis(r, yel, cokgen(H, W, [R4(1003, 318, 1200, 352), R4(1010, 398, 1200, 436)]), sade); r = karis(r, sr(24, 24, 24), cokgen(H, W, [R4(838, 20, 888, 380), R4(345, 340, 384, 665), R4(816, 340, 852, 665)]), np.clip(L / .30, .2, 1.7))
    r = karis(r, kum * .62, yb, np.clip(1 + .25 * gurultu(H, W, 2), .6, 1.4)); r = np.clip(r, 0, .75); kir = np.clip(gurultu(H, W, 48) * 1.6 - .25, 0, 1)[..., None] * .22; r = r * (1 - kir) + sr(74, 66, 54)[None, None] * kir * .8 + r * kir * .2
    nb = oku(T + "body_normal.tga"); m1 = np.clip(yb * 1.2, 0, 1)[..., None]; nb = nb * (1 - m1 * .8) + np.array([.5, .5, 1], np.float32) * m1 * .8; M = {"uniform": malzeme("uniform", kaydet(r, "govde", "sRGB", 2048), kaydet(nb, "govde_n", "Non-Color", 2048))}
    c = doku(T + "head_color"); sp = oku(T + "head_specular.tga").mean(2); r = lin(c); r = (r * .76 + r.mean(2, keepdims=True) * .24) * .82; pu = np.clip(.62 - sp * .55, .3, .8); M["face"] = malzeme("face", kaydet(r, "bas", "sRGB", 512), kaydet(oku(T + "head_normal.tga"), "bas_n", "Non-Color", 512), kaydet(np.stack([np.ones_like(pu), pu, np.zeros_like(pu)], 2), "bas_orm", "Non-Color", 256))
    if no == 1:
        c = doku(T + "helmet_color"); H, W = c.shape[:2]; s = golge(c, A["kamuf"]) * yipran(H, W); r = kum[None, None] * .92 * s[..., None]; km = cokgen(H, W, [[(0, 330), (1200, 330), (1200, 775), (0, 775)]]) * (1 - np.clip((.20 - bul(c.mean(2), 3)) / .06, 0, 1)); r = r * km[..., None] + (lin(c).mean(2) * .85)[..., None] * (1 - km[..., None]); r = karis(r, kum * .7, cokgen(H, W, [[(722, 676), (808, 646), (818, 690), (734, 722)]], 2), np.ones((H, W), np.float32)); pu = .84 - .25 * np.clip(1 - km, 0, 1) + .05 * gurultu(H, W, 8)
        M["helmet"] = malzeme("helmet", kaydet(np.clip(r, 0, .7), "kask", "sRGB", 1024), kaydet(oku(T + "helmet_normal.tga"), "kask_n", "Non-Color", 1024), kaydet(np.stack([np.ones_like(pu), pu, np.zeros_like(pu)], 2), "kask_orm", "Non-Color", 512))
    else:
        H = 1024; g = 1 + .16 * np.clip(gurultu(H, H, 2), -2, 2) + .10 * np.clip(gurultu(H, H, 24), -2, 2); r = np.tile(sr(*A["bere"])[None, None], (H, H, 1)) * g[..., None]; Y, X = np.mgrid[0:H, 0:H]; bant = (Y > H * .938).astype(np.float32); r = karis(r, sr(17, 16, 16), bant, g); yk = gurultu(H, H, 2) + .6 * gurultu(H, H, 8); dx = lambda a: np.gradient(a, axis=1); dy = lambda a: np.gradient(a, axis=0); n = np.stack([.5 - dx(yk) * .5, .5 + dy(yk) * .5, np.ones_like(yk)], 2); M["helmet"] = malzeme("helmet", kaydet(np.clip(r, 0, 1), "bere", "sRGB", 512), kaydet(np.clip(n, 0, 1), "bere_n", "Non-Color", 512), None, .93); em[0].data.materials.append(M["helmet"])
    c = doku(T + "equipment_color"); n = oku(T + "equipment_normal.tga"); H, W = c.shape[:2]; s = golge(c, A["kamuf"] * .7); sag = np.zeros((H, W), np.float32); sag[:, int(W * .478):] = 1; koyu = np.clip((.30 - bul(c.mean(2), 3)) / .06, 0, 1); sag = bul(sag, 2) * (1 - koyu); r = karis(lin(c).mean(2)[..., None] * np.array([.62, .62, .64], np.float32), yel * 1.25, sag, s * yipran(H, W)); M["pouch"] = malzeme("pouch", kaydet(np.clip(r, 0, .7), "techizat", "sRGB", 1024), kaydet(n, "techizat_n", "Non-Color", 1024))
    es = {"body": "uniform", "head": "face", "helmet": "helmet", "equipment": "pouch"}
    for o in [me] + em:
        for i, m in enumerate(o.data.materials):
            if m.name not in M: o.data.materials[i] = M[next(v for k, v in es.items() if m.name.split(".")[0].endswith(k))] if any(m.name.split(".")[0].endswith(k) and v in M for k, v in es.items()) else M["pouch"]
        o.modifiers.clear(); o.parent = None; o.matrix_world = Matrix.Identity(4); o.data.uv_layers[0].name = "UVMap"
    bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in [me] + em]; bpy.context.view_layer.objects.active = me
    if em: bpy.ops.object.join()
    me.name = me.data.name = "Govde"; sira = [M[k] for k in ("uniform", "face", "helmet", "pouch")]; kim = [sira.index(m) for m in me.data.materials]; id_ = [kim[p.material_index] for p in me.data.polygons]; me.data.materials.clear(); [me.data.materials.append(m) for m in sira]; me.data.polygons.foreach_set("material_index", id_)
    while me.data.color_attributes: me.data.color_attributes.remove(me.data.color_attributes[0])
    for p in me.data.polygons: p.use_smooth = True
    for o in list(bpy.data.objects):
        if o not in (me, arm): bpy.data.objects.remove(o)
    for a in list(bpy.data.actions): bpy.data.actions.remove(a)
    arm.name = arm.data.name = "Iskelet"; me.parent = arm; me.modifiers.new("Armature", "ARMATURE").object = arm; bpy.ops.object.vertex_group_limit_total(limit=4); bpy.ops.object.vertex_group_normalize_all(lock_active=False); bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); me.select_set(True); f = f"{P}/oyun/karakter/asker_k{no}.glb"
    bpy.ops.export_scene.gltf(filepath=f, use_selection=True, export_animations=False, export_image_format="JPEG", export_jpeg_quality=92, export_vertex_color="NONE"); u = {}
    for p in me.data.polygons: k = sira[p.material_index].name; u[k] = u.get(k, 0) + len(p.vertices) - 2
    print("ASKER k", no, u, "toplam", sum(u.values()), "boy", round(max(v.co.z for v in me.data.vertices), 3), "MB", round(os.path.getsize(f) / 1e6, 1))
if __name__ == "__main__":
    for n in ([int(x) for x in sys.argv[sys.argv.index("--") + 1:]] if "--" in sys.argv else [1, 2]): yap(n)
