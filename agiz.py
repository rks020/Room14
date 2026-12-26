#!/usr/bin/env python3
"""Konusma kayitlarinin ses zarfi -> oyun/ses/agiz.json (saniyede 30 deger, 0..99). Askerin cenesi buna gore acilir. Kayit degisince: python3 agiz.py"""
import array, glob, json, os, wave
K = os.path.dirname(os.path.abspath(__file__)); J = {}
for y in sorted(glob.glob(K + "/oyun/ses/telsiz/*.wav") + glob.glob(K + "/oyun/ses/insan/*.wav")):
    with wave.open(y) as w:
        if w.getsampwidth() != 2: raise SystemExit(y + ": 16 bit degil")
        a = array.array("h", w.readframes(w.getnframes())); k = w.getnchannels(); n = max(1, int(w.getframerate() / 30)) * k
    z = [(sum(x * x for x in a[i:i + n]) / max(1, len(a[i:i + n]))) ** .5 for i in range(0, len(a), n)]; m = max(z + [1])
    J["/".join(y[:-4].split("/")[-2:])] = [round(99 * min(1, (v / m) ** .7)) for v in z]
json.dump(J, open(K + "/oyun/ses/agiz.json", "w"), separators=(",", ":")); print(len(J), "kayit")
