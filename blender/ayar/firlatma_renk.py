"""Bomba atan kolun rengini silah modellerindeki kola uydurur (gri ceket, haki eldiven).
blender -b --factory-startup -P blender/ayar/firlatma_renk.py
Girdi: kaynak/esya_ozgun/firlatma.glb (bomba_bak.py ciktisi; yoksa oyundakinden kopyalanir). Yalnizca renk dokusu degisir."""
import bpy, json, os, shutil, struct, tempfile
import numpy as np
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; H = f"{P}/oyun/silah/firlatma.glb"; O = f"{P}/kaynak/esya_ozgun/firlatma.glb"
if not os.path.exists(O): os.makedirs(os.path.dirname(O), exist_ok=True); shutil.copy2(H, O)
r = open(O, "rb").read(); n = struct.unpack("<I", r[12:16])[0]; j = json.loads(r[20:20 + n]); b = r[28 + n:]
i = j["textures"][j["materials"][0]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]; v = j["images"][i]["bufferView"]
par = [b[q.get("byteOffset", 0):q.get("byteOffset", 0) + q["byteLength"]] for q in j["bufferViews"]]
T = tempfile.mkdtemp(); open(T + "/a.png", "wb").write(par[v]); im = bpy.data.images.load(T + "/a.png"); w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(h, w, 4); c = a[..., :3].copy()
def bul(x, k=4): # kutu bulaniklastirma
    for e in (0, 1): x = sum(np.roll(x, q, e) for q in range(-k, k + 1)) / (2 * k + 1)
    return x
kol = np.clip((bul(c[..., 0]) / np.maximum(bul(c[..., 2]), .01) - 1.22) / .12, 0, 1)[..., None]; L = c @ np.array([.3, .59, .11], np.float32)
def boya(hedef, ort, guc): return np.clip(np.array(hedef, np.float32) / 255 * np.clip(1 + (L / ort - 1) * guc, .25, 2.4)[..., None], 0, 1)
CEKET, ELDIVEN = (35, 40, 39), (41, 44, 25)
y = boya(CEKET, float((L * kol[..., 0]).sum() / kol.sum()), .75) * kol + boya(ELDIVEN, float((L * (1 - kol[..., 0])).sum() / (1 - kol).sum()), .8) * (1 - kol)
a[..., :3] = y; im.pixels.foreach_set(a.ravel()); im.filepath_raw = T + "/b.png"; im.file_format = "PNG"; im.save(); par[v] = open(T + "/b.png", "rb").read()
bb = b""
for q, d in zip(j["bufferViews"], par): bb += b"\0" * (-len(bb) % 4); q["byteOffset"] = len(bb); q["byteLength"] = len(d); bb += d
bb += b"\0" * (-len(bb) % 4); j["buffers"][0]["byteLength"] = len(bb); s = json.dumps(j, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4)
open(H, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(s) + len(bb)) + struct.pack("<I4s", len(s), b"JSON") + s + struct.pack("<I4s", len(bb), b"BIN\0") + bb)
shutil.copy(T + "/b.png", f"{P}/oyun/silah/firlatma_{j['images'][i]['name']}.png"); print("FIRLATMA", j["images"][i]["name"], w, h, "kol orani", float(kol.mean()))
