"""Yapiskan, flas ve sis bombalari -> oyun/silah/bomba_{yapiskan,flas,sis}.glb
blender -b --factory-startup -P blender/ayar/bombalar.py [-- yapiskan flas sis]
Duzen bomba.glb ile ayni: metre, merkez = orijin, Blender Z (glTF Y) yukari, dugumler govde + halka (+ isik).
Butun geometri ve doku burada uretilir; disaridan varlik kullanilmaz. Doku: tek 1024 atlas (renk, ORM, normal)."""
import bpy, bmesh, math, os, sys, tempfile
import numpy as np
from mathutils import Matrix, Vector, Euler
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; TMP = tempfile.mkdtemp(); B = 1024; pi = math.pi
A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["yapiskan", "flas", "sis"]
YON = {"z": Matrix.Identity(4), "x": Matrix.Rotation(pi / 2, 4, "Y"), "y": Matrix.Rotation(-pi / 2, 4, "X")}

class Yap:
    def __init__(s): s.p = []
    def ekle(s, bm, mal, grup, M=None, pah=0, seg=2):
        if pah:
            e = [x for x in bm.edges if len(x.link_faces) == 2 and x.calc_face_angle(0) > .6]
            bmesh.ops.bevel(bm, geom=e, offset=pah, segments=seg, profile=.6, affect="EDGES", clamp_overlap=True)
        if M: bm.transform(M)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new("p"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("p", me); bpy.context.collection.objects.link(o)
        me.materials.append(mal); a = me.attributes.new("grup", "INT", "FACE"); a.data.foreach_set("value", [grup] * len(me.polygons)); me.shade_smooth(); s.p.append(o); return o
    def torna(s, mal, prof, n=36, grup=0, M=None): # [(r,z)...] asagidan yukari, uclar kapali
        bm = bmesh.new(); H = [[bm.verts.new((r * math.cos(i * 2 * pi / n), r * math.sin(i * 2 * pi / n), z)) for i in range(n)] for r, z in prof]
        for a, b in zip(H, H[1:]):
            for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
        bm.faces.new(H[0][::-1]); bm.faces.new(H[-1]); return s.ekle(bm, mal, grup, M)
    def kutu(s, mal, m, ol, pah=.0006, grup=0, don=(0, 0, 0), seg=2):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bm.transform(Matrix.Diagonal((*ol, 1)))
        return s.ekle(bm, mal, grup, Matrix.Translation(m) @ Euler([math.radians(q) for q in don]).to_matrix().to_4x4(), pah, seg)
    def sil(s, mal, m, r, h, eks="z", n=20, pah=.0005, grup=0, don=None):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r, depth=h)
        if pah:
            e = [x for x in bm.edges if len(x.link_faces) == 2 and x.calc_face_angle(0) > 1]; bmesh.ops.bevel(bm, geom=e, offset=pah, segments=2, profile=.6, affect="EDGES", clamp_overlap=True)
        return s.ekle(bm, mal, grup, Matrix.Translation(m) @ (don or YON[eks]))
    def simit(s, mal, m, R, r, M=Matrix.Identity(4), n=28, k=7, grup=1):
        bm = bmesh.new(); V = [[bm.verts.new(((R + r * math.cos(b * 2 * pi / k)) * math.cos(a * 2 * pi / n), (R + r * math.cos(b * 2 * pi / k)) * math.sin(a * 2 * pi / n), r * math.sin(b * 2 * pi / k))) for b in range(k)] for a in range(n)]
        for a in range(n):
            for b in range(k): bm.faces.new((V[a][b], V[(a + 1) % n][b], V[(a + 1) % n][(b + 1) % k], V[a][(b + 1) % k]))
        return s.ekle(bm, mal, grup, Matrix.Translation(m) @ M)
    def serit(s, mal, yol, en, kal, grup=0, pah=.0004): # xz duzleminde bukulmus sac; en = y
        bm = bmesh.new(); L = [Vector((x, 0, z)) for x, z in yol]; ust, alt = [], []
        for i, q in enumerate(L):
            t = (L[min(i + 1, len(L) - 1)] - L[max(i - 1, 0)]).normalized(); nn = Vector((-t.z, 0, t.x)) * kal / 2; ust.append(q + nn); alt.append(q - nn)
        K = [[bm.verts.new(q + Vector((0, y, 0))) for y in (-en / 2, en / 2) for q in ()] or [bm.verts.new(u + Vector((0, -en / 2, 0))), bm.verts.new(u + Vector((0, en / 2, 0))), bm.verts.new(d + Vector((0, en / 2, 0))), bm.verts.new(d + Vector((0, -en / 2, 0)))] for u, d in zip(ust, alt)]
        for a, b in zip(K, K[1:]):
            for i in range(4): bm.faces.new((a[i], a[(i + 1) % 4], b[(i + 1) % 4], b[i]))
        bm.faces.new(K[0][::-1]); bm.faces.new(K[-1]); return s.ekle(bm, mal, grup, None, pah, 1)

def yazi_resmi(ad, satir): # duz beyaz yazi maskesi, 1024x512
    s0 = bpy.context.window.scene; S = bpy.data.scenes.new("yazi"); bpy.context.window.scene = S; f = bpy.data.fonts.load(f"{P}/oyun/yazi/" + sorted(x for x in os.listdir(P + "/oyun/yazi") if x.endswith((".ttf", ".otf")))[0])
    m = bpy.data.materials.new("y"); m.use_nodes = True; N = m.node_tree.nodes; N.clear(); e = N.new("ShaderNodeEmission"); o = N.new("ShaderNodeOutputMaterial"); m.node_tree.links.new(e.outputs[0], o.inputs[0])
    for t, b, y in satir:
        c = bpy.data.curves.new("y", "FONT"); c.body = t; c.font = f; c.size = b; c.align_x = "CENTER"; c.align_y = "CENTER"; c.materials.append(m); q = bpy.data.objects.new("y", c); q.location.y = y; S.collection.objects.link(q)
    k = bpy.data.cameras.new("k"); k.type = "ORTHO"; k.ortho_scale = 2; q = bpy.data.objects.new("k", k); q.location.z = 5; S.collection.objects.link(q); S.camera = q
    S.world = bpy.data.worlds.new("siyah"); S.world.use_nodes = True; S.world.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
    S.render.engine = "CYCLES"; S.cycles.samples = 16; S.cycles.device = "CPU"; S.render.resolution_x, S.render.resolution_y = 1024, 512; S.view_settings.view_transform = "Raw"; S.render.filepath = f"{TMP}/{ad}.png"; bpy.ops.render.render(write_still=True, scene=S.name)
    bpy.context.window.scene = s0; i = bpy.data.images.load(f"{TMP}/{ad}.png"); i.colorspace_settings.name = "Non-Color"; return i

def mal(ad, renk, pur, met=0, ciplak=None, asin=.6, kir=.5, kus=(), yazi=None, doku=0, lekeli=.12, puruz=.00012, olcek=1):
    """kus: [(z0,z1,renk)] boya kusaklari; yazi: (resim, yaricap, z, genislik, renk); ciplak: boya altindan cikan metal"""
    m = bpy.data.materials.new(ad); m.use_nodes = True; T = m.node_tree; N, K = T.nodes, T.links; N.clear()
    def y(k, giris=(), **d):
        x = N.new(k)
        for a, b in d.items(): setattr(x, a, b)
        for i, v in giris:
            if isinstance(v, bpy.types.NodeSocket): K.new(v, x.inputs[i])
            else: x.inputs[i].default_value = v
        return x
    M = lambda op, a, b=0, c=0: y("ShaderNodeMath", [(0, a), (1, b), (2, c)], operation=op, use_clamp=op != "ARCTAN2").outputs[0]
    ham = lambda op, a, b=0: y("ShaderNodeMath", [(0, a), (1, b)], operation=op).outputs[0]
    def kar(t, a, b):
        x = y("ShaderNodeMix", data_type="RGBA"); K.new(t, x.inputs[0]) if isinstance(t, bpy.types.NodeSocket) else setattr(x.inputs[0], "default_value", t)
        for i, v in ((6, a), (7, b)):
            if isinstance(v, bpy.types.NodeSocket): K.new(v, x.inputs[i])
            else: x.inputs[i].default_value = (*v, 1) if len(v) == 3 else v
        return x.outputs[2]
    sm = lambda v, a, b: y("ShaderNodeMapRange", [(0, v), (1, a), (2, b)], interpolation_type="SMOOTHSTEP").outputs[0]
    G = y("ShaderNodeNewGeometry"); poz = G.outputs["Position"]; xyz = y("ShaderNodeSeparateXYZ", [(0, poz)])
    gur = lambda sc, d=4, v=None: y("ShaderNodeTexNoise", [("Vector", v or poz), ("Scale", sc * olcek), ("Detail", d), ("Roughness", .62)]).outputs[0]
    n1, n2, n3 = gur(55), gur(260), gur(900, 2)
    ciz = gur(1, 2, y("ShaderNodeMapping", [(0, poz), (2, (.5, .9, .3)), (3, (2600, 90, 120))]).outputs[0]) # ince cizik
    ao = y("ShaderNodeAmbientOcclusion", [("Distance", .012)], samples=16).outputs["AO"]; ao2 = y("ShaderNodeAmbientOcclusion", [("Distance", .003)], samples=16).outputs["AO"]
    bv = y("ShaderNodeBevel", [(0, .0011)], samples=8); dt = y("ShaderNodeVectorMath", [(0, bv.outputs[0]), (1, G.outputs["Normal"])], operation="DOT_PRODUCT").outputs["Value"]
    ken = M("MULTIPLY", M("MULTIPLY", M("SUBTRACT", 1, dt), 9), M("POWER", ao2, 3))
    c = kar(sm(n1, .3, .7), tuple(q * (1 - lekeli) for q in renk), tuple(min(1, q * (1 + lekeli)) for q in renk))
    for z0, z1, r in kus:
        t = M("MULTIPLY", M("GREATER_THAN", xyz.outputs[2], z0) if z0 >= 0 else y("ShaderNodeMath", [(0, xyz.outputs[2]), (1, z0)], operation="GREATER_THAN").outputs[0], y("ShaderNodeMath", [(0, xyz.outputs[2]), (1, z1)], operation="LESS_THAN").outputs[0]); c = kar(t, c, r)
    if yazi:
        im, R, z, g, r = yazi; u = ham("MULTIPLY", ham("ARCTAN2", xyz.outputs[0], ham("MULTIPLY", xyz.outputs[1], -1)), R / g); v = ham("DIVIDE", ham("SUBTRACT", xyz.outputs[2], z), g / 2)
        uv = y("ShaderNodeCombineXYZ", [(0, ham("ADD", u, .5)), (1, ham("ADD", v, .5))]).outputs[0]; t = y("ShaderNodeTexImage", [(0, uv)], image=im, extension="CLIP"); c = kar(M("MULTIPLY", t.outputs[0], sm(n2, .25, .42)), c, r)
    pr = M("ADD", M("ADD", pur, y("ShaderNodeMath", [(0, y("ShaderNodeMath", [(0, n1), (1, .5)], operation="SUBTRACT").outputs[0]), (1, .30)], operation="MULTIPLY").outputs[0]), 0); pr = y("ShaderNodeMath", [(0, pr), (1, y("ShaderNodeMath", [(0, n3), (1, .12)], operation="MULTIPLY").outputs[0])], operation="ADD").outputs[0]; mt = met
    if ciplak:
        dok = sm(y("ShaderNodeMath", [(0, n1), (1, n2)], operation="ADD").outputs[0], 1.17, 1.21) # dagilmis boya kabuklari
        w = M("MULTIPLY", M("MAXIMUM", dok, M("MAXIMUM", sm(M("MULTIPLY", ken, M("ADD", n2, .35)), .30, .55), M("MULTIPLY", sm(ciz, .70, .76), M("MULTIPLY", sm(n1, .5, .7), .8)))), asin); c = kar(w, c, ciplak); pr = y("ShaderNodeMix", [(0, w), (2, pr), (3, .34)]).outputs[0]; mt = y("ShaderNodeMix", [(0, w), (2, met), (3, 1.0)]).outputs[0]
    d = M("MULTIPLY", M("ADD", M("SUBTRACT", 1, ao), M("MULTIPLY", sm(n1, .50, .68), .55)), kir); c = kar(d, c, (.045, .036, .026)); pr = y("ShaderNodeMix", [(0, d), (2, pr), (3, .88)]).outputs[0]
    if not isinstance(mt, bpy.types.NodeSocket): mt = y("ShaderNodeValue"); mt.outputs[0].default_value = met; mt = mt.outputs[0]
    mt = M("MULTIPLY", mt, M("SUBTRACT", 1, M("MULTIPLY", d, .7)))
    orm = y("ShaderNodeCombineColor", [(0, ao), (1, pr), (2, mt)]).outputs[0]
    e = y("ShaderNodeEmission"); o = y("ShaderNodeOutputMaterial"); bs = y("ShaderNodeBsdfPrincipled"); bv2 = y("ShaderNodeBevel", [(0, .0006)], samples=8)
    h = n3
    if doku: h = y("ShaderNodeMath", [(0, y("ShaderNodeTexVoronoi", [("Vector", poz), ("Scale", doku)]).outputs[0]), (1, 2.5)], operation="MULTIPLY").outputs[0]
    bu = y("ShaderNodeBump", [("Height", h), ("Distance", puruz), ("Strength", 1.0), ("Normal", bv2.outputs[0])]); K.new(bu.outputs[0], bs.inputs["Normal"])
    m["renk"], m["orm"] = c.node.name, orm.node.name; m["ci"] = 2 if c.node.type == "MIX" else 0
    return m

def pisir(O, ad):
    S = bpy.context.scene; S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = 24; S.cycles.use_denoising = False; S.render.bake.margin = 8; R = {}
    for tur in ("renk", "orm", "nor"):
        im = bpy.data.images.new(f"{ad}_{tur}", B, B); im.colorspace_settings.name = "sRGB" if tur == "renk" else "Non-Color"
        for m in O.data.materials:
            N, K = m.node_tree.nodes, m.node_tree.links; e = next(n for n in N if n.type == "EMISSION"); o = next(n for n in N if n.type == "OUTPUT_MATERIAL"); b = next(n for n in N if n.type == "BSDF_PRINCIPLED"); t = N.new("ShaderNodeTexImage"); t.image = im; N.active = t
            if tur == "nor": K.new(b.outputs[0], o.inputs[0])
            else: n = N[m[tur]]; K.new(n.outputs[m["ci"] if tur == "renk" else 0], e.inputs[0]); K.new(e.outputs[0], o.inputs[0])
        bpy.ops.object.bake(type="NORMAL" if tur == "nor" else "EMIT", use_clear=True); im.filepath_raw = f"{TMP}/{ad}_{tur}.png"; im.file_format = "PNG"; im.save(); R[tur] = im
    return R

def bitir(Y, ad, isik=None):
    bpy.ops.object.select_all(action="DESELECT")
    for o in Y.p: o.select_set(True)
    bpy.context.view_layer.objects.active = Y.p[0]; bpy.ops.object.join(); O = bpy.context.view_layer.objects.active
    z = [v.co.z for v in O.data.vertices]; 
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=math.radians(50), island_margin=.006, scale_to_bounds=False); bpy.ops.uv.pack_islands(margin=.006, rotate=True); bpy.ops.object.mode_set(mode="OBJECT")
    O.data.set_sharp_from_angle(angle=math.radians(40)); w = O.modifiers.new("w", "WEIGHTED_NORMAL"); w.keep_sharp = True; bpy.ops.object.modifier_apply(modifier="w")
    R = pisir(O, ad); m = bpy.data.materials.new("bomba_" + ad); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    t = {k: N.new("ShaderNodeTexImage") for k in R}
    for k in R: t[k].image = R[k]
    s = N.new("ShaderNodeSeparateColor"); K.new(t["renk"].outputs[0], b.inputs["Base Color"]); K.new(t["orm"].outputs[0], s.inputs[0]); K.new(s.outputs[1], b.inputs["Roughness"]); K.new(s.outputs[2], b.inputs["Metallic"]); n = N.new("ShaderNodeNormalMap"); K.new(t["nor"].outputs[0], n.inputs[1]); K.new(n.outputs[0], b.inputs["Normal"])
    g = bpy.data.node_groups.new("glTF Material Output", "ShaderNodeTree"); g.interface.new_socket("Occlusion", in_out="INPUT", socket_type="NodeSocketFloat"); q = N.new("ShaderNodeGroup"); q.node_tree = g; K.new(s.outputs[0], q.inputs[0])
    gr = [a.value for a in O.data.attributes["grup"].data]; O.data.materials.clear(); O.data.materials.append(m)
    for p in O.data.polygons: p.material_index = 0
    CI = []
    for i, isim in enumerate(("govde", "halka")):
        if i not in gr: continue
        o = O.copy(); o.data = O.data.copy(); o.name = isim; o.data.name = isim; bpy.context.collection.objects.link(o); bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.faces[k] for k, v in enumerate(gr) if v != i], context="FACES"); bm.to_mesh(o.data); bm.free(); o.data.attributes.remove(o.data.attributes["grup"]); CI.append(o)
    bpy.data.objects.remove(O)
    if isik: CI.append(isik)
    bpy.ops.object.select_all(action="DESELECT")
    for o in CI: o.select_set(True)
    bpy.context.view_layer.objects.active = CI[0]; h = f"{P}/oyun/silah/bomba_{ad}.glb"; bpy.ops.export_scene.gltf(filepath=h, use_selection=True, export_animations=False, export_image_format="AUTO", export_tangents=False)
    v = [o.matrix_world @ x.co for o in CI if o.name != "halka" for x in o.data.vertices]; print("BOMBA", ad, "ucgen", {o.name: sum(len(p.vertices) - 2 for p in o.data.polygons) for o in CI}, "govde kutusu cm (x,y,z)", [(round(min(c[i] for c in v) * 100, 2), round(max(c[i] for c in v) * 100, 2)) for i in range(3)])

CEL = (.52, .53, .54); PIR = (.62, .49, .26)
def atesleyici(Y, z, celik, halkaM, kol, yan): # basliktaki mekanizma + emniyet kolu + pim halkasi; z = govde ustu, yan = kolun indigi yaricap
    Y.sil(celik, (0, 0, z + .003), .0105, .006, n=24); Y.sil(celik, (0, 0, z + .0085), .0080, .005, n=20); Y.kutu(celik, (0, 0, z + .0145), (.017, .011, .009), .001)
    Y.sil(celik, (.0045, 0, z + .0150), .0024, .0135, "y", 12)
    u = z + .0200; Y.serit(kol, [(-.0095, z + .0165), (-.0088, u - .0006), (-.0070, u), (.0060, u), (yan * .72, u - .0045), (yan + .0022, u - .0125), (yan + .0036, u - .0220), (yan + .0034, z - .034), (yan + .0050, z - .043)], .0112, .0011)
    Y.sil(halkaM, (-.0045, .0010, z + .0145), .0009, .0185, "y", 8, 0, grup=1); Y.simit(halkaM, (-.0045, -.0215, z + .0125), .0125, .00105, Euler((.35, pi / 2 - .35, .1)).to_matrix().to_4x4())
    return u + .0006

def flas():
    Y = Yap(); f = yazi_resmi("flas", [("FLAŞ", .62, .10), ("1,5 sn", .22, -.32)])
    kara = mal("kara", (.030, .032, .036), .46, .25, CEL, .95, .35, kus=[(-.0560, -.0515, (.20, .52, .80))], lekeli=.2)
    uc = mal("uc", (.034, .036, .040), .42, .3, CEL, 1, .35, kus=[(.026, .0312, (.20, .52, .80))], yazi=(f, .0215, .0205, .024, (.80, .84, .86)))
    ic = mal("ic", (.62, .64, .66), .34, .9, None, 0, .75); cel = mal("celik", (.36, .36, .35), .40, .9, None, 0, .6); kol = mal("kol", (.075, .078, .082), .48, .3, CEL, 1, .35); hm = mal("halkaM", (.58, .57, .54), .30, 1, None, 0, .3)
    # delikli dis boru: z -.050 .. +.012
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=.0196, depth=.066, location=(0, 0, -.0185)); O = bpy.context.object
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=.0168, depth=.08, location=(0, 0, -.0185)); kes = [bpy.context.object]
    for s in range(3):
        for i in range(3): bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=.0056, depth=.06, location=(0, 0, -.0375 + s * .0185), rotation=(pi / 2, 0, i * pi / 3 + (s % 2) * pi / 6)); kes.append(bpy.context.object)
    for k in kes:
        d = O.modifiers.new("b", "BOOLEAN"); d.object = k; d.operation = "DIFFERENCE"; d.solver = "EXACT"; bpy.context.view_layer.objects.active = O; bpy.ops.object.modifier_apply(modifier="b"); bpy.data.objects.remove(k)
    bm = bmesh.new(); bm.from_mesh(O.data); bmesh.ops.transform(bm, matrix=O.matrix_world, verts=bm.verts); bpy.data.objects.remove(O); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); Y.ekle(bm, kara, 0)
    Y.torna(ic, [(.0128, -.050), (.0128, .013)], 24)
    alti = lambda z0, z1, m: Y.torna(m, [(.0205, z0), (.0222, z0 + .0016), (.0222, z1 - .0016), (.0205, z1)], 6 * 6)
    alti(-.0650, -.0495, kara); alti(.0130, .0315, uc)
    for i in range(6): a = i * pi / 3 + pi / 6; Y.kutu(kara, (.0222 * math.cos(a), .0222 * math.sin(a), -.0572), (.0022, .0085, .0085), .0008, don=(0, 0, math.degrees(a)))
    Y.torna(uc, [(.0200, .0312), (.0185, .0345), (.0125, .0362), (.0120, .0372)], 36)
    u = atesleyici(Y, .0372, cel, hm, kol, .0205); return Y, None

def sis():
    Y = Yap(); f = yazi_resmi("sis", [("SİS", .78, .08), ("BEYAZ DUMAN", .19, -.36)]); r = .0290
    gov = mal("gov", (.17, .185, .175), .55, .05, CEL, .8, .5, kus=[(-.050, .004, (.70, .37, .012)), (-.0535, -.0515, (.05, .05, .05)), (.0055, .0075, (.05, .05, .05))], yazi=(f, r, -.0225, .046, (.035, .035, .035)), lekeli=.10)
    kap = mal("kap", (.14, .155, .145), .45, .25, CEL, .9, .5); cel = mal("celik", (.36, .36, .35), .40, .9, None, 0, .6); kol = mal("kol", (.15, .16, .15), .5, .2, CEL, .9, .4); hm = mal("halkaM", (.58, .57, .54), .30, 1, None, 0, .3); is_ = mal("is", (.020, .019, .018), .92, 0, None, 0, .2)
    b, t = -.0725, .0440
    Y.torna(gov, [(.0235, b + .003), (.0250, b + .0006), (r - .0006, b), (r + .0010, b + .0010), (r + .0010, b + .0026), (r, b + .0042), (r, -.0530), (r - .0007, -.0525), (r - .0007, -.0515), (r, -.0510), (r, .0052), (r - .0007, .0057), (r - .0007, .0067), (r, .0072), (r, t - .0042), (r + .0010, t - .0026), (r + .0010, t - .0010), (r - .0006, t), (.0252, t - .0006), (.0240, t - .0028)], 48)
    Y.torna(kap, [(.0245, t - .0040), (.0243, t - .0026), (.0150, t - .0012), (.0135, t + .0022), (.0118, t + .0040), (.0118, t + .0046)], 40)
    for i in range(6): a = i * pi / 3 + pi / 6; Y.sil(is_, (.0192 * math.cos(a), .0192 * math.sin(a), t - .0019), .0026, .0012, n=14, pah=.0003)
    atesleyici(Y, t + .0046, cel, hm, kol, .0300); return Y, None

def yapiskan():
    Y = Yap(); f = yazi_resmi("yap", [("DİKKAT", .40, .05)])
    lastik = mal("lastik", (.030, .031, .033), .62, 0, (.075, .075, .078), .5, .5, lekeli=.25); kasa = mal("kasa", (.36, .115, .018), .50, 0, (.62, .36, .16), .5, .55, lekeli=.12)
    plak = mal("plak", (.055, .058, .062), .42, .6, CEL, .9, .45); jel = mal("jel", (.50, .30, .045), .10, 0, None, 0, .22, doku=420, puruz=.0007, lekeli=.3); cel = mal("celik", (.40, .40, .39), .38, .9, None, 0, .5); hm = mal("halkaM", (.58, .57, .54), .30, 1, None, 0, .3); kab = mal("kab", (.30, .012, .010), .45, 0, None, 0, .4); kab2 = mal("kab2", (.02, .02, .022), .5, 0, None, 0, .4)
    # alttan yukari: yapiskan jel, lastik etek, turuncu kasa, ust metal plaka
    n = 40; Y.torna(jel, [(.0300, -.0210), (.0385, -.0207), (.0412, -.0190), (.0412, -.0165), (.0380, -.0150)], n)
    for i in range(10): a = i * 2 * pi / 10 + .2; q = .0405 + .0012 * math.sin(i * 2.7); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=6, radius=1); Y.ekle(bm, jel, 0, Matrix.Translation((q * math.cos(a), q * math.sin(a), -.0182)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Diagonal((.0036, .0062 + .0014 * math.cos(i * 4), .0026, 1)))
    Y.torna(lastik, [(.0370, -.0165), (.0400, -.0158), (.0405, -.0140), (.0400, -.0095), (.0385, -.0085)], n)
    Y.torna(kasa, [(.0380, -.0100), (.0380, .0050), (.0368, .0085), (.0340, .0105), (.0300, .0110)], n)
    for i in range(8): a = i * pi / 4 + pi / 8; Y.kutu(lastik, (.0382 * math.cos(a), .0382 * math.sin(a), -.0020), (.0045, .0100, .0165), .0012, don=(0, 0, math.degrees(a)))
    Y.torna(plak, [(.0305, .0100), (.0305, .0122), (.0295, .0132), (.0270, .0134)], n)
    for i in range(4): a = i * pi / 2 + pi / 4; Y.sil(cel, (.0255 * math.cos(a), .0255 * math.sin(a), .0140), .0022, .0016, n=6, pah=.0003)
    Y.kutu(lastik, (-.004, 0, .0165), (.030, .022, .0075), .0018); Y.kutu(plak, (-.0065, 0, .0205), (.018, .014, .0012), .0004)
    Y.sil(plak, (.0165, .0, .0150), .0062, .0050, n=24); Y.torna(cel, [(.0052, .0170), (.0056, .0180), (.0050, .0188), (.0040, .0186)], 24, M=Matrix.Translation((.0165, 0, 0)))
    for y0, m in ((.006, kab), (.009, kab2)): # kivrik kablolar
        c = [Vector((.010, y0, .0165)), Vector((.016, y0 + .006, .0190)), Vector((.017, y0 + .011, .0165)), Vector((.012, y0 + .015, .0145))]; bm = bmesh.new(); H = []
        L = [c[0] * (1 - t) ** 3 + 3 * c[1] * t * (1 - t) ** 2 + 3 * c[2] * t * t * (1 - t) + c[3] * t ** 3 for t in [i / 8 for i in range(9)]]
        for i, q in enumerate(L):
            t = (L[min(i + 1, 8)] - L[max(i - 1, 0)]).normalized(); x = t.cross(Vector((0, 0, 1))).normalized(); w = x.cross(t); H.append([bm.verts.new(q + (x * math.cos(k * pi / 3) + w * math.sin(k * pi / 3)) * .0011) for k in range(6)])
        for p, q in zip(H, H[1:]):
            for k in range(6): bm.faces.new((p[k], p[(k + 1) % 6], q[(k + 1) % 6], q[k]))
        Y.ekle(bm, m, 0)
    Y.sil(hm, (-.0200, 0, .0165), .0010, .0110, "x", 8, 0, grup=1); Y.simit(hm, (-.0360, 0, .0150), .0112, .00105, Euler((.0, .22, 0)).to_matrix().to_4x4())
    im = bpy.data.materials.new("isik"); im.use_nodes = True; b = next(q for q in im.node_tree.nodes if q.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (.35, .008, .005, 1); b.inputs["Roughness"].default_value = .18; b.inputs["Emission Color"].default_value = (1, .03, .015, 1); b.inputs["Emission Strength"].default_value = 1
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=18, v_segments=10, radius=.0046); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.0012], context="VERTS"); bm.transform(Matrix.Diagonal((1, 1, .8, 1))); me = bpy.data.meshes.new("isik"); bm.to_mesh(me); bm.free(); me.materials.append(im); me.shade_smooth(); o = bpy.data.objects.new("isik", me); o.location = (.0165, 0, .0183); bpy.context.collection.objects.link(o); return Y, o

for ad in A:
    bpy.ops.wm.read_factory_settings(use_empty=True); Y, i = {"flas": flas, "sis": sis, "yapiskan": yapiskan}[ad](); bitir(Y, ad, i)
