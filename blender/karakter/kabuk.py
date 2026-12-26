"""Basa oturan kabuk araci (maske, kask, vizor): bastan olculen yumusak yuzey ustunde kesimli levha uretir.
Duzlem koordinati (u, w): u = yatay aci * .1 (m, on = 0), w = z yuksekligi ('sil') ya da yukselis acisi * .1 ('kur')."""
import bmesh, math, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
def _gen(R, k, f): # pencereli en buyuk / ortalama
    Q = np.pad(R, k, mode="edge"); return f(np.stack([Q[i:i + R.shape[0], j:j + R.shape[1]] for i in range(2 * k + 1) for j in range(2 * k + 1)]), 0)
class Kabuk:
    def __init__(s, bv, c, kip="sil", u=(-.2, .2), w=(1.55, 1.75), h=.005, yum=2, dis=None):
        s.c, s.kip, s.u, s.w = Vector(c), kip, u, w; s.n, s.m = max(4, round((u[1] - u[0]) / h)), max(4, round((w[1] - w[0]) / h)); s.R = np.full((s.n + 1, s.m + 1), np.nan)
        for i in range(s.n + 1):
            for j in range(s.m + 1):
                o, d = s.isin(u[0] + (u[1] - u[0]) * i / s.n, w[0] + (w[1] - w[0]) * j / s.m)
                for q in ([bv] if not isinstance(bv, (list, tuple)) else bv):
                    h_ = q.ray_cast(o + d * .30, -d, .295)[0]
                    if h_: s.R[i, j] = np.nanmax([s.R[i, j], (h_ - o).length])
        R = s.R
        for _ in range(200): # bosluk: komsu ortalamasi
            b = np.isnan(R)
            if not b.any(): break
            Q = np.pad(R, 1, mode="edge"); K = np.stack([Q[:-2, 1:-1], Q[2:, 1:-1], Q[1:-1, :-2], Q[1:-1, 2:]]); t = np.where(np.isnan(K), 0, K).sum(0); a = (~np.isnan(K)).sum(0); R = np.where(b & (a > 0), t / np.maximum(a, 1), R)
        if yum: R = _gen(_gen(R, yum, np.max), yum, np.mean); R = _gen(R, 1, np.mean)
        s.R = R if dis is None else np.maximum(R, dis)
    def isin(s, u, w):
        a = u / .1; y = Vector((math.sin(a), -math.cos(a), 0))
        if s.kip == "sil": return Vector((s.c.x, s.c.y, w)), y
        e = w / .1; return s.c, y * math.cos(e) + Vector((0, 0, math.sin(e)))
    def r(s, u, w):
        x = min(max((u - s.u[0]) / (s.u[1] - s.u[0]) * s.n, 0), s.n - 1e-6); y = min(max((w - s.w[0]) / (s.w[1] - s.w[0]) * s.m, 0), s.m - 1e-6); i, j = int(x), int(y); f, g = x - i, y - j; R = s.R; return (R[i, j] * (1 - f) + R[i + 1, j] * f) * (1 - g) + (R[i, j + 1] * (1 - f) + R[i + 1, j + 1] * f) * g
    def p(s, u, w, o=0): q, d = s.isin(u, w); return q + d * (s.r(u, w) + o)
    def nor(s, u, w, e=.004): n = (s.p(u + e, w) - s.p(u - e, w)).cross(s.p(u, w + e) - s.p(u, w - e)); n.normalize(); return n if n.dot(s.isin(u, w)[1]) > 0 else -n
    def uw(s, x, z): # onden bakista (x, z) noktasi
        u = math.asin(max(-1, min(1, x / .12))) * .1; w = z if s.kip == "sil" else math.atan2(z - s.c.z, .13) * .1
        for _ in range(8):
            q = s.p(u, w); u += (x - q.x) * .8; w += (z - q.z) * .8
        return u, w
    def yama(s, dis=None, delik=(), ofs=.004, h=.0055, kal=.004, kub=None, kapali=False): # -> bmesh; dis/delik: yildiz bicimler (elips/kose); kub(u, w): ek kabarma
        B = dis.kutu() if dis else (*s.u, *s.w); n, m = max(3, math.ceil((B[1] - B[0]) / h)), max(2, math.ceil((B[3] - B[2]) / h)); P = [[[B[0] + (B[1] - B[0]) * i / n, B[2] + (B[3] - B[2]) * j / m] for j in range(m + 1)] for i in range(n + 1)]; ic = np.ones((n + 1, m + 1), int)
        for k, q in [(1, dis)] * bool(dis) + [(-1, d) for d in delik]:
            for i in range(n + 1):
                for j in range(m + 1):
                    a, b = P[i][j]; g, dx = q.g(a, b)
                    if abs(g - 1) * dx < h * .62 and g > 1e-6 and ic[i, j] > 0: P[i][j] = [q.c[0] + (a - q.c[0]) / g, q.c[1] + (b - q.c[1]) / g]; ic[i, j] = 2
                    elif (g > 1) == (k > 0): ic[i, j] = 0
        # delik ici: tum koseleri delikte/sinirda olan hucre silinir
        bm = bmesh.new(); V = {}
        def v(i, j):
            if kapali and i == n: i = 0
            if (i, j) not in V: a, b = P[i][j]; V[i, j] = bm.verts.new(s.p(a, b, ofs + (kub(a, b) if kub else 0)))
            return V[i, j]
        def var(a, b): return (not dis or dis.g(a, b)[0] < 1) and all(q.g(a, b)[0] > 1 for q in delik)
        for i in range(n):
            for j in range(m):
                K = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                if all(ic[k] for k in K): D = [K] if var(*(sum(P[a][b][t] for a, b in K) / 4 for t in (0, 1))) or all(ic[k] == 1 for k in K) else []
                else: D = []
                if not D:
                    for a, b, c in ((0, 1, 2), (0, 2, 3)) if not all(ic[K[q]] for q in (1, 3)) else ((0, 1, 3), (1, 2, 3)):
                        T = [K[a], K[b], K[c]]
                        if all(ic[k] for k in T) and var(*(sum(P[x][y][t] for x, y in T) / 3 for t in (0, 1))): D.append(T)
                for T in D:
                    Q = [v(*k) for k in T]
                    if len(set(Q)) == len(Q) and (Q[1].co - Q[0].co).cross(Q[2].co - Q[0].co).length > 1e-9: bm.faces.new(Q).smooth = True
        bm.normal_update(); t = bm.faces and sum(f.normal.dot(f.calc_center_median() - Vector((s.c.x, s.c.y, f.calc_center_median().z if s.kip == "sil" else s.c.z))) for f in bm.faces)
        if t < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
        if kal: # kenar ice doner: kalinlik gorunur
            bm.normal_update(); E = [e for e in bm.edges if e.is_boundary]; e2 = {x for e in E for x in e.verts}; yeni = {x: bm.verts.new(x.co - (x.co - Vector((s.c.x, s.c.y, x.co.z if s.kip == "sil" else s.c.z))).normalized() * kal) for x in e2}
            for e in E:
                l = e.link_loops[0]; a, b = l.vert, l.link_loop_next.vert; bm.faces.new((b, a, yeni[a], yeni[b]))
        return bm
class elips: # us 2: elips, 4+: yuvarlak kose dikdortgen; don derece
    def __init__(s, c, ru, rw, us=2, don=0): s.c, s.ru, s.rw, s.us, s.d = c, ru, rw, us, math.radians(don)
    def g(s, u, w): x, y = u - s.c[0], w - s.c[1]; c, n = math.cos(s.d), math.sin(s.d); a, b = x * c + y * n, y * c - x * n; g = ((abs(a) / s.ru) ** s.us + (abs(b) / s.rw) ** s.us) ** (1 / s.us); return g, math.hypot(x, y) / max(g, 1e-9)
    def kutu(s): c, n = abs(math.cos(s.d)), abs(math.sin(s.d)); a, b = s.ru * c + s.rw * n, s.ru * n + s.rw * c; return s.c[0] - a, s.c[0] + a, s.c[1] - b, s.c[1] + b
class kose: # yildiz cokgen, saat yonu onemsiz
    def __init__(s, K, c=None): s.K = K; s.c = c or (sum(k[0] for k in K) / len(K), sum(k[1] for k in K) / len(K))
    def g(s, u, w):
        x, y = u - s.c[0], w - s.c[1]; L = math.hypot(x, y); e = 1e9
        if L < 1e-9: return 0, 1
        for (a, b), (c, d) in zip(s.K, s.K[1:] + s.K[:1]):
            a, b, c, d = a - s.c[0], b - s.c[1], c - s.c[0], d - s.c[1]; q = x * (d - b) - y * (c - a)
            if abs(q) < 1e-12: continue
            t = (a * (d - b) - b * (c - a)) / q; k = (a * y - b * x) / q
            if t > 0 and -1e-6 <= k <= 1 + 1e-6: e = min(e, t)
        return 1 / e, L * e
    def kutu(s): return min(k[0] for k in s.K), max(k[0] for k in s.K), min(k[1] for k in s.K), max(k[1] for k in s.K)
def bvh(nesne, sec): # sec(malzeme, kemik kumesi, orta) -> yuz alinir
    me = nesne.data; M = nesne.matrix_world; kem = [nesne.vertex_groups[max(v.groups, key=lambda g: g.weight).group].name.replace("Bip01 ", "") if v.groups else "" for v in me.vertices]; V = [M @ v.co for v in me.vertices]
    return BVHTree.FromPolygons(V, [p.vertices[:] for p in me.polygons if sec(me.materials[p.material_index].name.split(".")[0], kem[p.vertices[0]], M @ p.center)])
