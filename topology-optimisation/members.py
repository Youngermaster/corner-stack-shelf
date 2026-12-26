"""The optimised legs, redrawn as clean tapered members, and what that costs in stiffness.
Right half only: (u0, v0, width0, u1, v1, width1). The left half is its mirror image."""
import sys, json, numpy as np
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
from shapely.affinity import scale
import shapely
TALL = [
 (56, 6.6, 13, 47.5, 57, 8.5), (47.3, 57, 6.5, 41.5, 160, 5.5),   # foot, upright
 (48, 53, 6.5, 0, 131, 5.5),                                     # brace
 (0, 131, 8, 0, 143, 5),                                         # crown
 (0, 132, 4, 40, 161, 3.8), (0, 142, 3.6, 20.5, 177, 3.4), (0, 143, 3.4, 0, 178, 3.4),   # fan
 (39, 161, 3.8, 20.5, 177, 3.4), (41.5, 160, 5.5, 47, 175, 9)]
SHORT = [
 (54, 8.1, 16, 50, 31, 11), (49.5, 31, 6.5, 47, 92, 5.5),
 (49, 29, 10, 6, 91, 9.5), (48, 85, 8, 62, 93, 9), (46, 93.5, 10, 20, 98, 4), (0, 92, 11, 14, 94, 8)]
def strut(u0, v0, w0, u1, v1, w1):
    return unary_union([Point(u0, v0).buffer(w0/2, 32), Point(u1, v1).buffer(w1/2, 32)]).convex_hull
def leg(H, r=3.0):
    M = TALL if H == 180 else SHORT
    half = [strut(*m) for m in M]
    half += [box(59, 0, 80, 19), box(36, 0, 61, 4), box(0, H-3.6, 40, H), box(36, H-(5 if H == 180 else 8), 60, H), box(59, H-9, 76, H)]
    g = unary_union(half); g = unary_union([g, scale(g, -1, 1, origin=(0, 0))])
    g = g.buffer(r, 32).buffer(-r, 32)                               # fillet the inside corners
    g = g.intersection(box(-80, 0, 80, H))
    for s in (1, -1): g = g.difference(box(*sorted((s*63, s*75))[:1], -1, sorted((s*63, s*75))[1], 15))
    return g
def raster(g, H, ss=5):
    u = (np.arange(160*ss)+.5)/ss-80; v = (np.arange(int(H)*ss)+.5)/ss
    U, V = np.meshgrid(u, v, indexing='ij')
    m = shapely.contains_xy(g, U.ravel(), V.ravel()).reshape(U.shape).astype(float)
    return m.reshape(160, ss, int(H), ss).mean((1, 3))
def solve(x, H):
    import topopt as T, scipy.sparse as sp, scipy.sparse.linalg as sla
    nx, ny, u, v, so, vo = T.setup(H); F, fixed = T.loads(nx, ny, u); KE = T.ke()
    ex, ey = np.divmod(np.arange(nx*ny), ny); n1 = (ny+1)*ex+ey; n2 = n1+ny+1
    ed = np.stack([2*n1,2*n1+1,2*n2,2*n2+1,2*n2+2,2*n2+3,2*n1+2,2*n1+3],1)
    E = 1e-6 + x**(3 if x.dtype != float else 1)*(1-1e-6)
    K = sp.csc_matrix((np.kron(E.ravel(), KE.ravel()), (np.repeat(ed,8,1).ravel(), np.tile(ed,(1,8)).ravel())), shape=(len(F),)*2)
    fr = np.setdiff1d(np.arange(len(F)), fixed); U = np.zeros_like(F)
    U[fr] = sla.splu(K[fr][:,fr]).solve(F[fr]); return (U*F).sum(0)
if __name__ == '__main__':
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(17, 9))
    for a, H in zip(ax, (100, 180)):
        d = np.load('leg_%d.npz' % H)['x']; g = leg(H); x = raster(g, H)
        c0, c1 = solve(d.astype(float), H), solve(x, H)
        solid = np.full_like(d, 1.0); cs = solve(solid, H)
        print(H, g.geom_type, 'vol raw %.3f clean %.3f' % (d.mean(), x.mean()), 'compliance ratio', np.round(c1/c0, 2), 'raw vs full plate', np.round(c0/cs, 2), 'area cm2 %.1f' % (g.area/100))
        json.dump([list(map(list, p.coords)) for p in [g.exterior, *g.interiors]], open('outline_%d.json' % H, 'w'))
        a.imshow(1-d.T*.35, origin='lower', cmap='gray', vmin=0, vmax=1, extent=(-80, 80, 0, H))
        for p in [g.exterior, *g.interiors]: a.plot(*p.xy, 'r', lw=1.2)
    plt.tight_layout(); plt.savefig('fit.png', dpi=62)
