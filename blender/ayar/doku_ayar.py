#!/usr/bin/env python3
"""oyun/silah ve oyun/karakter dokularinin .import ayarini yazar (python3 blender/ayar/doku_ayar.py).
Hepsi VRAM sikistirmali. Normal haritalar GLB'deki normalTexture baglarindan bulunur.
YUKSEK listesindekiler (birinci sahis silahlari, kollar, asker yuzu) high_quality: ASTC 4x4.
Sonrasinda: godot --headless --path oyun --import"""
import json, os, re, struct
R = os.path.join(os.path.abspath(__file__).rsplit("/blender/", 1)[0], "oyun")
YUZ = {"face", "eyes", "helmet", "mask", "night_vis_goggles"}

def gltf(f):
    with open(f, "rb") as d:
        d.read(12); n = struct.unpack("<I", d.read(4))[0]; d.read(4); return json.loads(d.read(n))

say = [0, 0, 0]
for kl in ("silah", "karakter"):
    K = os.path.join(R, kl); gorulen = set()
    for g in sorted(os.listdir(K)):
        if not g.endswith(".glb"): continue
        j = gltf(os.path.join(K, g)); ad = g[:-4]; normal, yuksek = set(), set()
        for m in j.get("materials", []):
            p = m.get("pbrMetallicRoughness", {}); s = m.get("extensions", {}).get("KHR_materials_specular", {})
            t = [x["index"] for x in (m.get("normalTexture"), m.get("occlusionTexture"), m.get("emissiveTexture"), p.get("baseColorTexture"), p.get("metallicRoughnessTexture"), s.get("specularTexture"), s.get("specularColorTexture")) if x]
            if "normalTexture" in m: normal.add(j["textures"][m["normalTexture"]["index"]]["source"])
            if (kl == "silah" and not ad.endswith("_dis")) or m.get("name") in YUZ: yuksek |= {j["textures"][i]["source"] for i in t}
        for i, im in enumerate(j.get("images", [])):
            aday = [f"{ad}_{x}.{u}" for x in (im.get("name"), re.sub(r"\.\w+$", "", im.get("name") or ""), i) if x is not None for u in ("png", "jpg")]
            f = next((a for a in aday if os.path.exists(os.path.join(K, a))), None)
            if not f: print("ESLESMEDI", g, i, im.get("name")); continue
            gorulen.add(f); y = os.path.join(K, f + ".import"); s = open(y).read()
            for k, v in (("compress/mode", 2), ("compress/high_quality", str(i in yuksek).lower()), ("compress/normal_map", 1 if i in normal else 2), ("detect_3d/compress_to", 0)):
                s, n = re.subn(rf"(?m)^{re.escape(k)}=.*$", f"{k}={v}", s); assert n == 1, (f, k)
            open(y, "w").write(s); say[0] += 1; say[1] += i in normal; say[2] += i in yuksek
    kalan = [f for f in os.listdir(K) if f.endswith((".png", ".jpg")) and f not in gorulen]
    if kalan: print("GLB'DE YOK", kl, kalan)
print("doku", say[0], "normal", say[1], "yuksek", say[2])
