"""Poly Haven cam malzemeleri JPG dokuda saydamlik kanalini yitirmis (simsiyah, opak cam). Renk dokusundan saydamlikli PNG uretir ve yalniz cam malzemesine baglar.
blender -b --factory-startup -P blender/ayar/cam_dokusu.py   (tekrar calistirilabilir)"""
import bpy, json, os, numpy as np
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0] + "/oyun/esya/"
for ad, taban in (("chemistry_set", .14), ("street_lamp_01", .16)):
    d = f"{P}{ad}/"; im = bpy.data.images.load(f"{d}textures/{ad}_diff_1k.jpg"); im.colorspace_settings.name = "Non-Color"; W, H = im.size; a = np.empty(W * H * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(H, W, 4); c = a[..., :3]; mx, mn = c.max(2), c.min(2); doy = (mx - mn) / np.maximum(mx, .02)
    renkli = np.clip((doy - .16) / .16, 0, 1); toz = np.clip((mx - (.24 if ad[0] == "c" else .06)) / .30, 0, 1); C = np.empty_like(a) # gri = saydam cam + toz/baski; doygun = koyu sise, sivi
    gri = np.array((.78, .87, .86)); C[..., :3] = gri * (1 - renkli[..., None]) + np.clip(c * 1.35, 0, 1) * renkli[..., None]; C[..., 3] = np.clip((taban + .75 * toz ** 1.6) * (1 - renkli) + .82 * renkli, 0, 1)
    o = bpy.data.images.new(ad + "_cam", W, H, alpha=True); o.colorspace_settings.name = "Non-Color"; o.alpha_mode = "CHANNEL_PACKED"; o.pixels.foreach_set(C.ravel()); o.file_format = "PNG"; o.filepath_raw = f"{d}textures/{ad}_cam.png"; o.save()
    j = json.load(open(f"{d}{ad}.gltf")); u = f"textures/{ad}_cam.png"
    if not any(i.get("uri") == u for i in j["images"]):
        j["images"].append({"mimeType": "image/png", "name": ad + "_cam", "uri": u}); j["textures"].append({**j["textures"][0], "source": len(j["images"]) - 1})
    k = next(i for i, t in enumerate(j["textures"]) if j["images"][t["source"]].get("uri") == u); m = next(m for m in j["materials"] if m["name"] == ad + "_glass"); m["pbrMetallicRoughness"]["baseColorTexture"] = {"index": k}; m["alphaMode"] = "BLEND"; json.dump(j, open(f"{d}{ad}.gltf", "w"), indent=1)
    s = open(f"{d}textures/{ad}_diff_1k.jpg.import").read(); q = f"{d}textures/{ad}_cam.png.import"
    if not os.path.exists(q): open(q, "w").write('[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n' + s[s.index("[params]"):])
    print("CAM", ad, "ortalama saydamlik", C[..., 3].mean().round(2))
