"""Kapi kirigi icin ham, kiymikli ahsap dokusu -> oyun/doku/KirikAhsap_{Color,NormalGL,Roughness}.jpg (1024, dosenebilir, lif dikey)
blender -b --factory-startup -P blender/ayar/kirik_ahsap.py   Butun goruntu burada uretilir."""
import bpy, os, numpy as np
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; N = 1024; R = np.random.default_rng(14)
def gur(fx, fy, okt=4): # dosenebilir gurultu: fx, fy = eksen basina hucre
    t = np.zeros((N, N)); top = 0
    for o in range(okt):
        a, b = min(fx << o, N), min(fy << o, N); g = R.random((b, a)); x = np.arange(N) * a / N; y = np.arange(N) * b / N; i, j = x.astype(int), y.astype(int); u, v = x - i, y - j; u = u * u * (3 - 2 * u); v = (v * v * (3 - 2 * v))[:, None]; i1, j1 = (i + 1) % a, (j + 1) % b
        t += ((g[np.ix_(j, i)] * (1 - u) + g[np.ix_(j, i1)] * u) * (1 - v) + (g[np.ix_(j1, i)] * (1 - u) + g[np.ix_(j1, i1)] * u) * v) * .5 ** o; top += .5 ** o
    return t / top
lif = gur(170, 5, 3); ince = gur(420, 14, 2); buyuk = gur(5, 3, 3)
H = .10 * lif + .05 * ince + .10 * buyuk; TON = lif * .5 + .2; UC = np.zeros((N, N)); KIM = np.zeros((N, N))
# kiymiklar: kalin ve derinden yuzeye dogru ince; ucu yukari ya da asagi sivrilir, uca dogru yuzeyden kalkar
for tur, (adet, en, boy, yuk) in enumerate(((260, (16, 46), (260, 620), (.10, .34)), (700, (7, 22), (120, 420), (.24, .56)), (1300, (3, 9), (50, 240), (.40, .74)))):
    for _ in range(adet):
        w = R.uniform(*en); L = R.uniform(*boy); x0, y0 = R.uniform(0, N, 2); yon = 1 if R.random() < .62 else -1; h0 = R.uniform(*yuk); eg = R.uniform(-.045, .045); kiv = R.uniform(-.00012, .00012); X = int(w + abs(eg) * L + abs(kiv) * L * L) + 3
        yy = np.arange(int(L)); xx = np.arange(-X, X + 1); s = (yy / L)[:, None]; mer = (eg * yy + kiv * yy * yy)[:, None]
        cen = np.interp(np.arange(len(yy)), np.linspace(0, len(yy), 14), R.uniform(-.16, .16, 14))[:, None]; g = w / 2 * np.clip((1 - s) * 1.7, 0, 1) ** .8 * np.clip(s * 9, 0, 1) ** .5; d = (xx[None] - mer) / np.maximum(g * (1 + cen), .35); ic = np.abs(d) < 1
        iy = (int(y0) + yon * yy) % N; ix = (int(x0) + xx) % N; ii = np.ix_(iy, ix); eski = H[ii]
        h = h0 + .10 * s ** 2 + .055 * (1 - d * d) + .05 * lif[ii] + .035 * ince[ii]; m = ic & (h > eski); ton = R.uniform(-.5, .5)
        H[ii] = np.where(m, h, eski); TON[ii] = np.where(m, .5 + ton * .55 + (lif[ii] - .5) * .7, TON[ii]); UC[ii] = np.where(m, np.clip((s - .72) / .28, 0, 1), UC[ii]); KIM[ii] = np.where(m, 1, KIM[ii])
def bulan(a, r, eks): # dosenebilir gauss
    f = np.fft.rfftfreq(N) if eks else np.fft.fftfreq(N); k = np.exp(-2 * (np.pi * f * r) ** 2); return np.fft.irfft(np.fft.rfft(a, axis=1) * k, N, axis=1) if eks else np.fft.ifft(np.fft.fft(a, axis=0) * k[:, None], axis=0).real
bul = lambda a, r: bulan(bulan(a, r, 1), r, 0)
G = np.clip((bul(H, 7) - H) * 3.4, 0, 1) + np.clip((bul(H, 26) - H) * 1.5, 0, .6) # oyuk golgesi
koyu, orta, acik, sari = (np.array(c) for c in ((.33, .215, .125), (.60, .435, .275), (.785, .635, .445), (.86, .75, .575)))
t = np.clip(TON, 0, 1)[..., None]; C = np.where(t < .5, koyu * .35 + orta * .65 + (orta - koyu * .35 - orta * .65) * t * 2, orta + (acik - orta) * (t * 2 - 1)); u = (UC * .7)[..., None]; C = C * (1 - u) + sari * u
C *= (1 - .72 * np.clip(G, 0, 1))[..., None]; C *= (.90 + .20 * ince)[..., None]; C *= (.90 + .20 * buyuk)[..., None]
B = bul(H, .8) * 46; gx = (np.roll(B, -1, 1) - np.roll(B, 1, 1)) / 2; gy = (np.roll(B, -1, 0) - np.roll(B, 1, 0)) / 2; n = np.dstack((-gx * .5, -gy * .5, np.ones((N, N)))); n /= np.linalg.norm(n, axis=2, keepdims=True) # satir 0 = alt: GL yonu
Rg = np.clip(.80 + .12 * (lif - .5) + .12 * np.clip(G, 0, 1) - .06 * UC, 0, 1)
S = bpy.context.scene; S.render.image_settings.file_format = "JPEG"; S.render.image_settings.quality = 92; S.view_settings.view_transform = "Raw"
for ad, a in (("Color", C), ("NormalGL", n * .5 + .5), ("Roughness", np.dstack([Rg] * 3))):
    i = bpy.data.images.new(ad, N, N); i.colorspace_settings.name = "Non-Color"; q = np.ones((N, N, 4), np.float32); q[..., :3] = np.clip(a, 0, 1); i.pixels.foreach_set(q.ravel()); i.file_format = "JPEG"; i.filepath_raw = f"{P}/oyun/doku/KirikAhsap_{ad}.jpg"; i.save(quality=92)
print("KIRIK ortalama", C.mean((0, 1)).round(3), "puruz", Rg.mean().round(3))
