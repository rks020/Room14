"""Yuz mimikleri -> oyun/karakter/mimik.json. Rocketbox yuz kemiklerinin dinlenme durusuna gore farklari.
python3 (blender icinde): blender -b --factory-startup -P blender/karakter/mimik.py
Olcu: mm ve derece, dunya ekseni (x sol kulak, -y burun, z yukari). '*' = L ve R (x ve z donusu aynalanir)."""
import math, json, struct, os, sys
from mathutils import Matrix, Vector
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]
# kemik: (dx, dy, dz [, pivot, rx, ry, rz])   pivot: None kendi basi, 'goz' goz merkezi
g_ = lambda u, a: {"*EyeBlinkTop": (0, 0, 0, "goz", u, 0, 0), "*EyeBlinkBottom": (0, 0, 0, "goz", -a, 0, 0)}
IF = {
 "goz_kirp": {**g_(33, 14), "*OuterEyebrow": (0, 0, -.6)},
 "goz_kis": {**g_(17, 14), "*Cheek": (0, -1.2, 2.6), "*InnerEyebrow": (-1, -.4, -1.8), "*OuterEyebrow": (0, 0, -1.6), "MMiddleEyebrow": (0, 0, -1.2)},
 "bak_sol": {"*Eye": (0, 0, 0, None, 0, 0, 24, "tek")}, "bak_sag": {"*Eye": (0, 0, 0, None, 0, 0, -24, "tek")},
 "bak_yukari": {"*Eye": (0, 0, 0, None, -16, 0, 0), "*EyeBlinkTop": (0, 0, 0, "goz", -9, 0, 0), "*InnerEyebrow": (0, 0, 1.2), "*OuterEyebrow": (0, 0, 1)},
 "bak_asagi": {"*Eye": (0, 0, 0, None, 18, 0, 0), "*EyeBlinkTop": (0, 0, 0, "goz", 16, 0, 0), "*EyeBlinkBottom": (0, 0, 0, "goz", 5, 0, 0)},
 "cene_ac": {"MJaw": (0, 1.5, 0, None, 15, 0, 0), "*MouthCorner": (-2.2, 1, -4.5), "*Cheek": (0, 0, -1), "*Masseter": (-1, 0, -2)},
 "kas_cat": {"*InnerEyebrow": (-5.4, -2.0, -6.4), "MMiddleEyebrow": (0, -2.6, -5), "*OuterEyebrow": (-.8, 0, 1.6), "*EyeBlinkTop": (0, 0, 0, "goz", 5, 0, 0), "MNose": (0, 0, .4)},
 "kas_kaldir": {"*InnerEyebrow": (0, 0, 5.5), "MMiddleEyebrow": (0, 0, 3.6), "*OuterEyebrow": (0, 0, 5.2), "*EyeBlinkTop": (0, 0, 0, "goz", -10, 0, 0)},
 "aci": {**g_(30, 15), "*InnerEyebrow": (-5.0, -2, -2.4), "MMiddleEyebrow": (0, -2.4, -4.4), "*OuterEyebrow": (0, 0, -3.4), "*Cheek": (0, -2.6, 4.2), "*Caninus": (1, -.6, 3.6), "*Upperlip": (1.2, -.4, 3.4), "MUpperLip": (0, 0, 2.6), "*MouthCorner": (5.2, 2.6, 1.0), "MJaw": (0, 0, 0, None, 4.5, 0, 0), "*MouthBottom": (1.6, 0, -2.2), "MBottomLip": (0, 0, -1.8), "MNose": (0, 0, 1.2)},
 "bagir": {"MJaw": (0, 1.5, 0, None, 19, 0, 0), "*MouthCorner": (.8, 2, -3.4), "*Upperlip": (.8, -.6, 3.2), "MUpperLip": (0, -.4, 2.6), "*Caninus": (.6, -.5, 2.6), "*Cheek": (0, -1.6, 2.2), "*InnerEyebrow": (-4.8, -1.8, -5.6), "MMiddleEyebrow": (0, -2.2, -4.6), "*OuterEyebrow": (0, 0, 1.6), "*EyeBlinkTop": (0, 0, 0, "goz", 3, 0, 0), "*EyeBlinkBottom": (0, 0, 0, "goz", -5, 0, 0), "MNose": (0, 0, .8), "MBottomLip": (0, 0, -1.2)},
 "korku": {"*InnerEyebrow": (-1.6, -.4, 6.2), "MMiddleEyebrow": (0, 0, 4), "*OuterEyebrow": (0, 0, 2.4), "*EyeBlinkTop": (0, 0, 0, "goz", -15, 0, 0), "*EyeBlinkBottom": (0, 0, 0, "goz", 3, 0, 0), "MJaw": (0, .5, 0, None, 6, 0, 0), "*MouthCorner": (3.4, 1.6, -2.6), "*MouthBottom": (.8, 0, -1.2)},
 "dis_sik": {**g_(10, 9), "*InnerEyebrow": (-4.6, -1.6, -5.4), "MMiddleEyebrow": (0, -2, -4.2), "*OuterEyebrow": (0, 0, .6), "*MouthCorner": (5.4, 2.6, -.4), "MUpperLip": (0, -.4, 3.4), "*Upperlip": (1.6, -.2, 4.2), "MBottomLip": (0, .2, -4.4), "*MouthBottom": (1.8, .4, -4.6), "*Masseter": (3, -1.6, 0), "MNose": (0, 0, 1), "*Caninus": (.8, -.4, 3.4), "*Cheek": (0, -1.6, 2.4)},
 "gevsek": {**g_(27, 0), "MJaw": (0, 1.0, 0, None, 5.5, 0, 0), "*MouthCorner": (-.6, .4, -3.0), "*Cheek": (0, .8, -2.2), "*InnerEyebrow": (.8, 0, .6), "*OuterEyebrow": (0, 0, -1.4), "*Eye": (0, 0, 0, None, -9, 0, 5, "tek"), "*Caninus": (0, 0, -1)},
}
REST = {}
def dinlen(): # GLB (y yukari) dinlenme dunya donusumleri: asker_2
    if REST: return
    b = open(P + "/oyun/karakter/asker_2.glb", "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); from mathutils import Quaternion
    def gez(i, U, ust):
        d = j["nodes"][i]; M = Matrix.Translation(d.get("translation", (0, 0, 0))) @ (lambda q: Quaternion((q[3], q[0], q[1], q[2])))(d.get("rotation", (0, 0, 0, 1))).to_matrix().to_4x4() @ Matrix.Diagonal((*d.get("scale", (1, 1, 1)), 1)); W = U @ M; REST[d.get("name")] = (W, M, ust)
        for c in d.get("children", []): gez(c, W, d.get("name"))
    for i in j["scenes"][0]["nodes"]: gez(i, Matrix(), None)
C = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1))) # blender -> glTF
def delta(ad, w=1): # blender dunyasinda D (dinlenmede)
    dinlen(); D = {}; bas = lambda k: C.inverted() @ REST[k][0].translation
    for k, v in IF[ad].items():
        for y in ("LR" if k[0] == "*" else "M"):
            n = "Bip01 " + (y + k[1:] if k[0] == "*" else k); s = -1 if y == "R" else 1; v2 = list(v) + [None, 0, 0, 0, ""][len(v) - 3:]; dx, dy, dz, pv, rx, ry, rz, tek = v2[:8]; sr = 1 if tek else s
            p = bas("Bip01 " + y + "Eye") if pv == "goz" else bas(n); R = Matrix.Rotation(math.radians(rz * sr * w), 4, "Z") @ Matrix.Rotation(math.radians(ry * sr * w), 4, "Y") @ Matrix.Rotation(math.radians(rx * w), 4, "X")
            D[n] = Matrix.Translation(Vector((dx * s, dy, dz)) * .001 * w) @ Matrix.Translation(p) @ R @ Matrix.Translation(-p)
    return D
def yaz():
    dinlen(); J = {}
    for ad in IF:
        J[ad] = {}
        for n, D in delta(ad).items():
            W, M, u = REST[n]; Dg = C @ D @ C.inverted(); L = REST[u][0].inverted() @ Dg @ W; dp = L.translation - M.translation; q = (M.to_quaternion().inverted() @ L.to_quaternion()).normalized(); q = -q if q.w < 0 else q
            J[ad][n] = [round(x, 6) for x in (*dp, q.x, q.y, q.z, q.w)]
    json.dump(J, open(P + "/oyun/karakter/mimik.json", "w"), separators=(",", ":")); print("MIMIK", {k: len(v) for k, v in J.items()}, "olcek", [round(x, 3) for x in REST["Bip01 MJaw"][0].to_scale()])
if __name__ == "__main__": yaz()
