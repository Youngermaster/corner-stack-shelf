"""Topology optimisation of the diagonal leg (2D, multi-load SIMP).

The leg is a flat plate printed lying down, so the problem is plane stress: where, in a window
160 mm wide and as high as the gap between two shelves, should the plastic go so that the leg is as
stiff as possible for a fixed amount of it?

u runs along the leg (0 = middle), v up. 1 mm square elements, plane stress, E = 1.
Loads, per leg:
  1  the stack above, standing on the two pads
  2  things on its own shelf, spread over the saddle between the pads
  3  sway to one side, and 4 to the other (sideways force at the top)
  5  the board pushing one hook outward, and 6 the other
Method: SIMP p = 3, density filter, Heaviside projection with continuation, optimality criteria,
mirror symmetry. python3 topopt.py [gap] [volume fraction]
"""
import sys, time
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla
from scipy.ndimage import convolve

HALF = 80.0; U = 55.0; PAD = (36.0, 54.0); TONGUE = (63.0, 75.0); POCKET = 15.0

def ke(nu=0.35):
    k = np.array([1/2-nu/6, 1/8+nu/8, -1/4-nu/12, -1/8+3*nu/8, -1/4+nu/12, -1/8-nu/8, nu/6, 1/8-3*nu/8])
    i = np.array([[0,1,2,3,4,5,6,7],[1,0,7,6,5,4,3,2],[2,7,0,5,6,3,4,1],[3,6,5,0,7,2,1,4],
                  [4,5,6,7,0,1,2,3],[5,4,3,2,1,0,7,6],[6,3,4,1,2,7,0,5],[7,2,1,4,3,6,5,0]])
    return k[i] / (1 - nu**2)

def setup(H):
    nx, ny = int(2 * HALF), int(H)
    u = np.arange(nx) - HALF + 0.5; v = np.arange(ny) + 0.5       # element centres
    Uu, Vv = np.meshgrid(u, v, indexing='ij'); A = abs(Uu)
    solid = np.zeros((nx, ny), bool); void = np.zeros((nx, ny), bool)
    solid |= (A > 59) & (Vv < POCKET + 4)                         # block round the pocket
    solid |= (A > PAD[0]) & (A < 61) & (Vv < 4)                   # foot pad
    solid |= (A > PAD[0]) & (Vv > H - 5)                          # top pad and hook root
    solid |= (A > 59) & (Vv > H - 9) & (A < 76)
    solid |= (Vv > H - 3) & (A < PAD[0])                             # saddle strip under the board
    void |= (A > TONGUE[0] - .3) & (A < TONGUE[1] + .3) & (Vv < POCKET)
    void |= (A > 76) & (Vv > POCKET + 10)                       # keep the outside slim
    solid &= ~void
    return nx, ny, u, v, solid, void

def loads(nx, ny, u, V=400.0, S=60.0, L=60.0, K=40.0):
    nid = lambda i, j: i * (ny + 1) + j
    un = np.arange(nx + 1) - HALF; a = abs(un)
    F = np.zeros((2 * (nx + 1) * (ny + 1), 6))
    top = lambda m: np.array([nid(i, ny) for i in np.where(m)[0]])
    p = top((a > PAD[0]) & (a < PAD[1])); F[2*p+1, 0] = -V / len(p)
    s = top(a < PAD[1]); F[2*s+1, 1] = -S / len(s)
    for c, sg in ((2, 1), (3, -1)):
        F[2*p, c] = sg * L / len(p)
    for c, sg in ((4, 1), (5, -1)):
        h = top((sg * un > 62) & (sg * un < 76)); F[2*h, c] = sg * K / len(h)
        # the board pushes 7 mm above the saddle: the couple, as a push-pull across the hook root
        w = un[np.where((sg * un > 62) & (sg * un < 76))[0]] - sg * 69
        F[2*h+1, c] = -sg*K * 7 * (w*sg) / (w**2).sum()
    b = np.array([nid(i, 0) for i in np.where((a > PAD[0]) & (a < 60))[0]])
    fixed = np.concatenate([2*b, 2*b+1])
    return F, fixed

def optimise(H, vf, R=4.5, iters=140, log=True):
    nx, ny, u, v, solid, void = setup(H)
    F, fixed = loads(nx, ny, u)
    w = np.array([1.0, .6, 1.0, 1.0, .5, .5])
    KE = ke(); n = nx * ny
    ex, ey = np.divmod(np.arange(n), ny)
    n1 = (ny + 1) * ex + ey; n2 = n1 + ny + 1
    ed = np.stack([2*n1, 2*n1+1, 2*n2, 2*n2+1, 2*n2+2, 2*n2+3, 2*n1+2, 2*n1+3], 1)
    iK = np.repeat(ed, 8, 1).ravel(); jK = np.tile(ed, (1, 8)).ravel()
    nd = F.shape[0]; free = np.setdiff1d(np.arange(nd), fixed)
    r = int(R); yy, xx = np.mgrid[-r:r+1, -r:r+1]; ker = np.maximum(0, R - np.hypot(xx, yy))
    Hs = convolve(np.ones((nx, ny)), ker, mode='constant')
    filt = lambda a: convolve(a, ker, mode='constant') / Hs
    adj = lambda a: convolve(a / Hs, ker, mode='constant')
    x = np.full((nx, ny), vf); x[solid] = 1; x[void] = 0
    beta, eta = 1.0, 0.5; act = ~solid & ~void; hist = []; t0 = time.time()
    def project(xf, b):
        d = np.tanh(b*eta) + np.tanh(b*(1-eta))
        return (np.tanh(b*eta) + np.tanh(b*(xf-eta))) / d, b * (1 - np.tanh(b*(xf-eta))**2) / d
    def phys(x, b):
        xf = filt(x); xp, dx = project(xf, b)
        xp = np.where(solid, 1, np.where(void, 0, xp)); return xp, np.where(act, dx, 0)
    c0 = None
    for it in range(iters):
        if it in (40, 60, 80, 100, 115): beta *= 2
        xp, dxp = phys(x, beta)
        E = 1e-6 + xp**3 * (1 - 1e-6)
        K = sp.csc_matrix((np.kron(E.ravel(), KE.ravel()), (iK, jK)), shape=(nd, nd))
        K = K[free][:, free]
        Uv = np.zeros_like(F); Uv[free] = sla.splu(K, permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0, options=dict(SymmetricMode=True)).solve(F[free])
        ce = np.stack([np.einsum('ij,jk,ik->i', Uv[ed, l], KE, Uv[ed, l]) for l in range(F.shape[1])], 1)
        cl = (E.ravel()[:, None] * ce).sum(0)
        if c0 is None: c0 = cl.copy()
        ww = w / c0                                          # each load weighed by its own size
        c = (cl * ww).sum()
        dc = (-3 * xp.ravel()**2 * (ce * ww).sum(1)).reshape(nx, ny) * dxp
        dc = adj(dc); dv = adj(dxp)
        dc = (dc + dc[::-1]) / 2; dv = (dv + dv[::-1]) / 2
        lo, hi, mv = 1e-12, 1e9, 0.1 if beta < 8 else 0.05
        while (hi - lo) / (hi + lo) > 1e-4:
            m = np.sqrt(lo * hi)
            xn = np.clip(x * np.sqrt(np.maximum(0, -dc) / np.maximum(1e-30, dv * m)), np.maximum(0, x - mv), np.minimum(1, x + mv))
            xn[solid] = 1; xn[void] = 0
            lo, hi = (m, hi) if phys(xn, beta)[0].mean() > vf else (lo, m)
        x = xn; hist.append([it, c, xp.mean(), beta] + list(cl))
        if log and it % 20 == 0: print(H, it, 'c %.4f vol %.3f beta %g  %.0f s' % (c, xp.mean(), beta, time.time() - t0), flush=True)
    xp, _ = phys(x, beta)
    gray = float((4 * xp * (1 - xp)).mean())
    print(H, 'done: c %.4f vol %.3f grayness %.3f  %.0f s' % (c, xp.mean(), gray, time.time() - t0))
    return xp, np.array(hist), cl

if __name__ == '__main__':
    H = float(sys.argv[1]); vf = float(sys.argv[2])
    xp, hist, cl = optimise(H, vf)
    np.savez_compressed('leg_%d.npz' % H, x=xp, hist=hist, H=H, vf=vf)
