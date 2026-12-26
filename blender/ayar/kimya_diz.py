"""chemistry_set parca dokumu olarak geliyor: sivi, etiket ve tupleri yerlerine tasir (yalniz dugum konumu). python3 -I blender/ayar/kimya_diz.py"""
import json, math, os
p = os.path.abspath(__file__).rsplit("/blender/", 1)[0] + "/oyun/esya/chemistry_set/chemistry_set.gltf"; j = json.load(open(p)); D = {n["name"].replace("chemistry_set_", ""): n for n in j["nodes"]}
yer = lambda a: list(D[a].get("translation", [0, 0, 0]))
for a, b in (("content_a", "clear_a"), ("content_b", "clear_b"), ("content_d", "clear_c"), ("content_e", "clear_d"), ("content_f", "clear_e"), ("label_a", "clear_b"), ("label_b", "clear_d"), ("label_c", "clear_e"), ("label_d", "dark_a"), ("label_e", "dark_c"), ("label_f", "dark_d"), ("label_g", "dark_e")): D["bottle_" + a]["translation"] = yer("bottle_" + b)
D["bottle_content_c"].update(translation=yer("beaker_small"), scale=[1.14, 1, 1.14]); D["clamp_tool"]["translation"] = [.48, .009, .1]
for i, (t, c) in enumerate((("test_tube_a", "d"), ("test_tube_b", "f"), ("test_tube_c", "e"), ("test_tube_d", "a"))): # beherde egik duran tupler; c ve d ayni agin ornegi
    if t not in D: D[t] = {"name": "chemistry_set_" + t, "mesh": D["test_tube_a"]["mesh"]}; j["nodes"].append(D[t]); j["scenes"][0]["nodes"].append(len(j["nodes"]) - 1)
    y = i * math.pi / 2 + .5; e = math.radians(13); R = [round(math.sin(e / 2) * math.sin(y), 5), 0, round(-math.sin(e / 2) * math.cos(y), 5), round(math.cos(e / 2), 5)]; T = [round(.4 - .003 + .012 * math.cos(y), 4), .010, round(.012 * math.sin(y), 4)]
    for n in (D[t], D["test_tube_content_" + c]): n.update(translation=T, rotation=R)
for a in "bc": D["test_tube_content_" + a]["translation"] = yer("bottle_dark_b") # artan iki sivi koyu sisenin icinde
json.dump(j, open(p, "w"), indent=1); print("DIZILDI")
