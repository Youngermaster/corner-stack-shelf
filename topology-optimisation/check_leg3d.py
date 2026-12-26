#!/usr/bin/env python3
"""Independent 3D finite-element check of a flat printed shelf leg.

    python3 check_leg3d.py outline_180.json [--h 1.0] [--layers 8] [--skip-elements]
    python3 check_leg3d.py --elements          only the element checks

Units: mm, N, MPa.  Axes: u along the leg, v up, t through the 14 mm thickness (t = 0 is mid-plane).
Element: 8-node brick with incompatible modes (Taylor's QM6 / "C3D8I" type): 9 internal modes,
condensed out, so one brick across a strut already bends correctly.
Solver: MKL PARDISO (Cholesky), one thread.  Mesh: gmsh quads, extruded.
Everything is linear, so it is solved once with E = 2800 and scaled: deflection ~ 1/E, buckling ~ E.
Needs numpy, scipy, shapely, gmsh, pypardiso.
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, json, time, argparse
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
import shapely
from shapely.geometry import Polygon, Point

T = 14.0; NU = 0.38; E0 = 2800.0
SHORT = {'PLA+': 2800.0, 'PETG': 1900.0}
WALL, SKIN, CORE = 1.8, 1.0, 0.10      # 4 walls x 0.45 mm, 5 layers x 0.2 mm, infill stiffness / solid
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'results'); os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- creep
def creep(hours=10*365.25*24, age=24.0):
    """Fraction of the short-term stiffness left after `hours` of load put on `age` hours after printing.
    Both use published fits at 20-23 C with Struik ageing (creep slows as the plastic ages):
      PLA  J = J0 exp((L/tau)^0.35), tau = 66.1 h at 5 h age, ageing rate 0.72   (arXiv 2302.11240)
      PETG J = 6.68e-4 + 1.49e-7 L^0.574 (L in s) at 221 h age, ageing rate 0.958 (UTS thesis 10453/166023)
    L is the "effective" time.  Tests ran for days to weeks, so ten years is an extrapolation."""
    eff = lambda mu: age/(1-mu)*((1+hours/age)**(1-mu)-1)
    pla = np.exp(-(eff(.72)/(66.1*(age/5)**.72))**.35)
    L = eff(.958)*3600*(221/age)**.958
    return {'PLA+': pla, 'PETG': 6.68e-4/(6.68e-4+1.49e-7*L**.574)}

# ---------------------------------------------------------------- mesh
def corners(ring):
    """Points of a closed ring (material on the left) where it turns by more than 20 degrees: (index, turn)."""
    p = np.asarray(ring); a = p-np.roll(p, 1, 0); b = np.roll(p, -1, 0)-p
    turn = np.degrees(np.arctan2(a[:, 0]*b[:, 1]-a[:, 1]*b[:, 0], (a*b).sum(1)))
    return [(i, turn[i]) for i in np.where(abs(turn) > 20)[0]]

def resample(ring, h, keep):
    """Split a ring at its corners and at the points in `keep`; cut each stretch into steps of about h."""
    p = [tuple(q) for q in ring]
    for k in keep:                                                   # insert the load patch ends
        for i in range(len(p)):
            a, b = np.array(p[i]), np.array(p[(i+1) % len(p)]); L = np.hypot(*(b-a))
            if L < 1e-9: continue
            s = np.dot(np.subtract(k, a), b-a)/L**2
            if 1e-6 < s < 1-1e-6 and np.hypot(*(a+s*(b-a)-k)) < 1e-6: p.insert(i+1, tuple(k)); break
    p = np.array(p); near = lambda q: any(np.hypot(*(np.subtract(k, q))) < 1e-6 for k in keep)
    brk = sorted({i for i, _ in corners(p)} | {i for i in range(len(p)) if near(p[i])}) or [0]
    out = []
    for a, b in zip(brk, brk[1:]+[brk[0]+len(p)]):
        s = p[np.arange(a, b+1) % len(p)]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(s, axis=0).T))]
        if d[-1] < .25*h: out.append(s[0]); continue
        n = max(1, round(d[-1]/h)); x = np.linspace(0, d[-1], n+1)[:-1]
        out += list(np.c_[np.interp(x, d, s[:, 0]), np.interp(x, d, s[:, 1])])
    return np.array(out)

def quads(P, h, keep=()):
    """All-quad mesh of a shapely polygon: gmsh at 2h, each cell split in four, edge nodes put back on the outline."""
    import gmsh
    P = shapely.geometry.polygon.orient(P)
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0); g = gmsh.model.geo; loops = []
    for r in [P.exterior, *P.interiors]:
        q = resample(list(r.coords)[:-1], 2*h, keep); ids = [g.addPoint(x, y, 0, 2*h) for x, y in q]
        ln = [g.addLine(ids[i], ids[(i+1) % len(ids)]) for i in range(len(ids))]
        for l in ln: g.mesh.setTransfiniteCurve(l, 2)
        loops.append(g.addCurveLoop(ln))
    s = g.addPlaneSurface(loops); g.synchronize(); gmsh.model.mesh.setRecombine(2, s)
    for k, v in (('Mesh.Algorithm', 8), ('Mesh.SubdivisionAlgorithm', 1), ('Mesh.MeshSizeMax', 2*h), ('Mesh.Smoothing', 10)):
        gmsh.option.setNumber(k, v)
    gmsh.model.mesh.generate(2)
    tag, xyz, _ = gmsh.model.mesh.getNodes(); X = xyz.reshape(-1, 3)[:, :2].copy(); idx = np.zeros(int(tag.max())+1, int); idx[tag.astype(int)] = np.arange(len(tag))
    et, _, en = gmsh.model.mesh.getElements(2); assert list(et) == [3], 'not all quads'
    Q = idx[en[0].astype(int).reshape(-1, 4)]; gmsh.finalize()
    used, inv = np.unique(Q, return_inverse=True); X = X[used]; Q = inv.reshape(-1, 4)
    ed = np.sort(np.stack([Q, np.roll(Q, -1, 1)], 2).reshape(-1, 2), 1)
    e, c = np.unique(ed, axis=0, return_counts=True); bn = np.unique(e[c == 1]); B = P.boundary
    for i in bn: X[i] = shapely.shortest_line(B, Point(X[i])).coords[0]
    d1, d2 = X[Q[:, 1]]-X[Q[:, 0]], X[Q[:, 3]]-X[Q[:, 0]]
    Q[(d1[:, 0]*d2[:, 1]-d1[:, 1]*d2[:, 0]) < 0] = Q[(d1[:, 0]*d2[:, 1]-d1[:, 1]*d2[:, 0]) < 0][:, ::-1]
    return X, Q

# ---------------------------------------------------------------- element
GP = np.array([[a, b, c] for c in (-1, 1) for b in (-1, 1) for a in (-1, 1)])/np.sqrt(3)
ND = np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]], float)
def dshape(x):
    f = 1+ND*x; return np.stack([ND[:, 0]*f[:, 1]*f[:, 2], ND[:, 1]*f[:, 0]*f[:, 2], ND[:, 2]*f[:, 0]*f[:, 1]])/8  # 3x8
def bmat(g):
    """Strain matrix (uu vv tt uv vt ut) from gradients g[elements, 3, functions]."""
    n, _, m = g.shape; B = np.zeros((n, 6, 3*m)); u, v, t = g[:, 0], g[:, 1], g[:, 2]
    B[:, 0, 0::3] = u; B[:, 1, 1::3] = v; B[:, 2, 2::3] = t
    B[:, 3, 0::3] = v; B[:, 3, 1::3] = u; B[:, 4, 1::3] = t; B[:, 4, 2::3] = v; B[:, 5, 0::3] = t; B[:, 5, 2::3] = u
    return B
def elastic(E=1.0, nu=NU):
    D = np.zeros((6, 6)); D[:3, :3] = nu; D[np.arange(3), np.arange(3)] = 1-nu; D[np.arange(3, 6), np.arange(3, 6)] = (1-2*nu)/2
    return D*E/((1+nu)*(1-2*nu))
def tsolve(J, d):                                                     # J^-1 d for stacked 3x3 J
    return np.linalg.solve(J, np.broadcast_to(d, (len(J),)+d.shape))

class Solid:
    """The extruded leg: mesh, stiffness, solves, stresses, buckling.  escale(uv, t) gives E / E0 at a point."""
    def __init__(s, X, Q, layers, thick=T, escale=None):
        n2, m2 = len(X), len(Q); z = np.linspace(-thick/2, thick/2, layers+1); s.layers = layers; s.X2, s.Q2 = X, Q
        s.X = np.c_[np.tile(X, (layers+1, 1)), np.repeat(z, n2)]
        s.C = np.concatenate([np.c_[Q+k*n2, Q+(k+1)*n2] for k in range(layers)]); s.nd = 3*len(s.X)
        s.ed = (3*s.C[:, :, None]+np.arange(3)).reshape(len(s.C), 24)
        s.D = elastic(E0); xe = s.X[s.C]; ne = len(s.C)
        J0 = np.einsum('ij,ejk->eik', dshape(np.zeros(3)), xe); det0 = np.linalg.det(J0)
        s.g, s.w, s.Bi, s.e = [], [], [], []
        Kuu = np.zeros((ne, 24, 24)); Kua = np.zeros((ne, 24, 9)); Kaa = np.zeros((ne, 9, 9)); s.gp = []
        for x in GP:
            d = dshape(x); J = np.einsum('ij,ejk->eik', d, xe); det = np.linalg.det(J); assert det.min() > 0, 'bad element'
            g = tsolve(J, d); gi = tsolve(J0, np.diag(-2*x))*(det0/det)[:, None, None]
            pos = np.einsum('n,enk->ek', np.prod(1+ND*x, 1)/8, xe)
            e = np.ones(ne) if escale is None else escale(pos[:, :2], pos[:, 2])
            B, Bi = bmat(g), bmat(gi); W = (det*e)[:, None, None]; DB = s.D@B; DBi = s.D@Bi
            Kuu += W*(B.transpose(0, 2, 1)@DB); Kua += W*(B.transpose(0, 2, 1)@DBi); Kaa += W*(Bi.transpose(0, 2, 1)@DBi)
            s.g.append(g); s.w.append(det); s.Bi.append(Bi); s.e.append(e); s.gp.append(pos)
        s.R = -np.linalg.solve(Kaa, Kua.transpose(0, 2, 1))           # internal modes = R u
        s.K = s.assemble(Kuu+Kua@s.R); s.free = None
    def assemble(s, Ke):
        i = np.repeat(s.ed, 24, 1).ravel().astype(np.int32); j = np.tile(s.ed, (1, 24)).ravel().astype(np.int32)
        return sp.csr_matrix((Ke.ravel(), (i, j)), shape=(s.nd,)*2)
    def fix(s, dofs):
        """Hold these dofs and factorise."""
        from pypardiso import PyPardisoSolver
        if s.free is not None: s.ps.free_memory(everything=True)
        s.free = np.setdiff1d(np.arange(s.nd), dofs); s.Kf = s.K[s.free][:, s.free]
        s.Ku = sp.triu(s.Kf, format='csr'); s.Ku.sort_indices(); s.ps = PyPardisoSolver(mtype=2); s.ps.factorize(s.Ku)
    def back(s, b): return s.ps.solve(s.Ku, np.asfortranarray(b))
    def solve(s, F):
        U = np.zeros_like(F); U[s.free] = s.back(F[s.free]).reshape(F[s.free].shape); return U
    def stress(s, u):
        """True stress at the Gauss points [8, elements, 6]."""
        ue = u[s.ed]; a = np.einsum('eij,ej->ei', s.R, ue)
        return np.stack([(np.einsum('eij,ej->ei', bmat(g), ue)+np.einsum('eij,ej->ei', Bi, a))@s.D*e[:, None] for g, Bi, e in zip(s.g, s.Bi, s.e)])
    def nodal(s, S):
        """Gauss-point stresses carried out to the nodes and averaged there."""
        A = np.array([np.prod(1+GP*n*3, 1)/8 for n in ND]); N = np.einsum('ng,geq->enq', A, S)
        out = np.zeros((len(s.X), 6)); cnt = np.bincount(s.C.ravel(), minlength=len(s.X))
        for q in range(6): out[:, q] = np.bincount(s.C.ravel(), N[:, :, q].ravel(), len(s.X))/cnt
        return out
    def buckle(s, u, k=3):
        """Lowest factors on the load that gave u:  K x = -factor Kg x."""
        S = s.stress(u); kg = np.zeros((len(s.C), 8, 8)); M = [[0, 3, 5], [3, 1, 4], [5, 4, 2]]
        for g, w, sg in zip(s.g, s.w, S): kg += w[:, None, None]*(g.transpose(0, 2, 1)@sg[:, M]@g)
        Ke = np.zeros((len(s.C), 24, 24))
        for i in range(3): Ke[:, i::3, i::3] = kg
        G = s.assemble(Ke)[s.free][:, s.free]; n = len(s.free)
        mu, V = sla.eigsh(-G, k=k, M=s.Kf, Minv=sla.LinearOperator((n, n), matvec=lambda b: s.back(b).ravel(), dtype=float), which='LA', tol=1e-6)
        o = np.argsort(-mu); W = np.zeros((s.nd, k)); W[s.free] = V[:, o]
        return np.where(mu[o] > 0, 1/mu[o], np.inf), W

def mises(S):
    a, b, c, d, e, f = np.moveaxis(S, -1, 0); return np.sqrt(.5*((a-b)**2+(b-c)**2+(c-a)**2)+3*(d*d+e*e+f*f))

def patch(s, on, face, vec):
    """Nodal forces for a traction on the element faces whose nodes all satisfy `on`.
    vec(x) is the traction shape [points, 3]; face = the 4 local nodes of the candidate face(s)."""
    F = np.zeros(s.nd); area = 0
    for f in face:
        c = s.C[:, f]; c = c[on[c].all(1)]
        if not len(c): continue
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            r = np.array([a, b])/np.sqrt(3); q = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]]); n = np.prod(1+q*r, 1)/4
            d = np.stack([q[:, 0]*(1+q[:, 1]*r[1]), q[:, 1]*(1+q[:, 0]*r[0])])/4; J = np.einsum('ij,ejk->eik', d, s.X[c])
            w = np.linalg.norm(np.cross(J[:, 0], J[:, 1]), axis=1); area += w.sum(); tr = vec(np.einsum('n,enk->ek', n, s.X[c]))*w[:, None]
            for i in range(4):
                for k in range(3): np.add.at(F, 3*c[:, i]+k, n[i]*tr[:, k])
    return F, area
SIDES = [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]; FRONT = [[4, 5, 6, 7]]

# ---------------------------------------------------------------- element checks
def element_checks(h=1.0, layers=8):
    """A 5.5 x 14 mm strut, 100 mm long, meshed the same way as the leg, against beam theory (nu = 0.38)."""
    L, b = 100.0, 5.5; X, Q = quads(Polygon([(0, 0), (b, 0), (b, L), (0, L)]), h); s = Solid(X, Q, layers)
    base = np.where(abs(s.X[:, 1]) < 1e-6)[0]; top = abs(s.X[:, 1]-L) < 1e-6; s.fix((3*base[:, None]+np.arange(3)).ravel())
    A = b*T; Iu, It = T*b**3/12, b*T**3/12; G = E0/2/(1+NU); r = {}
    F = np.stack([patch(s, top, SIDES, lambda x, k=k: np.eye(3)[[k]*len(x)]/A)[0] for k in (0, 2)]+[patch(s, top, SIDES, lambda x: -np.eye(3)[[1]*len(x)]/A)[0]], 1)
    U = s.solve(F)
    for i, (k, I) in enumerate(((0, Iu), (2, It))):
        r['cantilever, bent in '+'uvt'[k]] = (U[3*np.where(top)[0]+k, i].mean(), L**3/3/E0/I+1.2*L/G/A)
    lam, _ = s.buckle(U[:, 2], 2); P = lambda I: 1/(4*L*L/np.pi**2/E0/I+1.2/G/A)
    r['Euler column (N), 1st, thin way'] = (lam[0], P(Iu)); r['Euler column (N), 2nd, thick way'] = (lam[1], P(It))
    for k, (x, y) in r.items(): print('  %-34s FE %10.4f  theory %10.4f  error %+.1f %%' % (k, x, y, 100*(x/y-1)))
    return {k: (float(x), float(y)) for k, (x, y) in r.items()}

# ---------------------------------------------------------------- the leg
def run(path, h, layers, printed=False, contact=True):
    t0 = time.time(); R = json.load(open(path)); P = shapely.transform(Polygon(R[0], R[1:]).simplify(.01), lambda q: np.round(q, 2)); H = round(P.bounds[3])   # drops hair-thin steps left by the outline's buffering
    keep = [(sg*u, float(y)) for sg in (1, -1) for u, y in ((36, H), (54, H), (62, H), (59, 0))]
    X, Q = quads(P, h, keep)
    esc = (lambda x, t: np.where((shapely.distance(P.boundary, shapely.points(x)) < WALL) | (abs(t) > T/2-SKIN), 1, CORE)) if printed else None
    s = Solid(X, Q, layers, escale=esc); x, y, z = s.X.T; au = abs(x); node = lambda m: np.where(m)[0]
    print('%s %s: %d bricks, %d dofs, mesh area error %.2f %%, %.0f s' % (os.path.basename(path), 'PRINTED' if printed else 'solid', len(s.C), s.nd,
          100*(sum(w.sum() for w in s.w)/T/P.area-1), time.time()-t0), flush=True)
    e = 1e-6; top = abs(y-H) < e; pads = top & (au > 36-e) & (au < 54+e); hook = top & (x > 62-e)
    foot = node((y < e) & (au > 36-e) & (au < 59+e)); line = node(top & (abs(z) < e) & (au < 54+e))
    all3 = lambda n: (3*n[:, None]+np.arange(3)).ravel()
    # loads: tractions scaled to the total force wanted
    A = 2*18*T; f = lambda *q: (lambda x: np.tile(np.array(q)/A, (len(x), 1)))
    down = patch(s, pads, SIDES, f(0, -1., 0))[0]; side = patch(s, pads, SIDES, f(1., 0, 0))[0]; out = patch(s, pads, SIDES, f(0, 0, 1.))[0]
    m = P.intersection(shapely.LineString([(0, H/2), (90, H/2)])); m = max(getattr(m, 'geoms', [m]), key=lambda q: q.bounds[2]).bounds
    spot = (z > T/2-e) & (abs(y-H/2) < 6) & (x > m[0]-1.5) & (x < m[2]+1.5)      # about 10 mm of one upright's face
    push, ar = patch(s, spot, FRONT, lambda q: np.tile([0, 0, 1.], (len(q), 1))); push /= ar
    # 100 N outward 7 mm above the hook: a shear plus the couple as a push-pull over the 14 mm patch
    c = 14.0; pull = patch(s, hook, SIDES, lambda q: np.c_[np.full(len(q), 100/(c*T)), -100*7*(q[:, 0]-69)/(c**3/12*T), 0*q[:, 0]])[0]
    F = {'a': 440*down, 'b': 440*down+25*side, 'c': 440*down+25*out, 'd': 100*down+80*push, 'e': pull}
    for k, v in F.items(): print('   load', k, 'sum u v t = %.1f %.1f %.1f N' % tuple(v.reshape(-1, 3).sum(0)))
    # where stress may be read: away from the held feet, the load patches and sharp inside corners
    sharp = [r[i] for r in [np.array(q.coords)[:-1] for q in [shapely.geometry.polygon.orient(P).exterior, *shapely.geometry.polygon.orient(P).interiors]] for i, a in corners(r) if a < -20]
    ok = (y > 4.5) & ~((y > H-3) & (au > 33))
    for q in sharp: ok &= np.hypot(x-q[0], y-q[1]) > 2
    okd = ok & ~((abs(y-H/2) < 9) & (z > T/2-3) & (x > 0))
    res = {'H': H, 'cases': {}, 'buckling': {}, 'dofs': s.nd}; keepS = {}
    def note(name, k, u):
        S = s.nodal(s.stress(u)); vm = np.where(okd if k == 'd' else ok, mises(S), 0); i = vm.argmax(); d = u.reshape(-1, 3)
        q = {'a': -d[pads, 1].mean(), 'b': d[pads, 0].mean(), 'c': d[pads, 2].mean(), 'd': d[spot, 2].mean(), 'e': d[hook, 0].mean()}[k]
        if printed:                                                  # stress jumps at the wall, so use Gauss points there
            ge = np.concatenate(s.gp); gv = mises(s.stress(u)).ravel(); g = (ge[:, 1] > 4.5) & ~((ge[:, 1] > H-3) & (abs(ge[:, 0]) > 33))
            for c in sharp: g &= np.hypot(ge[:, 0]-c[0], ge[:, 1]-c[1]) > 2
            if k == 'd': g &= ~((abs(ge[:, 1]-H/2) < 9) & (ge[:, 2] > T/2-3) & (ge[:, 0] > 0))
            j = np.where(g, gv, 0).argmax(); smax, at = gv[j], ge[j]
        else: smax, at = vm[i], s.X[i]
        res['cases'][name] = dict(defl=float(q), umax=float(np.linalg.norm(d, axis=1).max()), vm=float(smax), at=[round(float(c), 1) for c in at])
        print('   %-42s defl %8.4f mm  max move %8.4f  von Mises %6.2f MPa at u %.1f v %.1f t %.1f' % (name, q, res['cases'][name]['umax'], smax, *at), flush=True)
        keepS[name] = mises(S)
    held = 3*line+2; fixed = all3(foot)
    share = lambda V: [round(float((V[2::3, i]**2).sum()/(V[:, i]**2).sum()), 2) for i in range(V.shape[1])]   # 1 = purely out of plane
    # --- base glued
    s.fix(np.r_[fixed, held]); ks = list(F); U = s.solve(np.stack([F[k] for k in ks], 1))
    for i, k in enumerate(ks): note(k+' base fixed, top held in t', k, U[:, i])
    print('      in (c) the board carries the 25 N itself, so held = case a')
    lam, V = s.buckle(U[:, 0]); res['buckling']['top held in t, base fixed'] = lam.tolist(); mode = V[:, 0]; print('   buckling, top held, base fixed :', np.round(lam, 2), 'share of motion in t', share(V), flush=True)
    s.fix(fixed); U = s.solve(np.stack([F[k] for k in ks], 1))
    for i, k in enumerate(ks):
        if k in 'cd': note(k+' base fixed, top free', k, U[:, i])
    lam, V = s.buckle(U[:, 0]); res['buckling']['top free in t, base fixed'] = lam.tolist(); print('   buckling, top free, base fixed :', np.round(lam, 2), 'share of motion in t', share(V), flush=True)
    # lower bound: feet pressed on a soft or uneven board act as a hinge about the t = 0 line
    hinge = all3(foot[abs(z[foot]) < e]); s.fix(np.r_[hinge, held]); u = s.solve(F['a']); lam, V = s.buckle(u)
    res['buckling']['top held in t, base hinged'] = lam.tolist(); print('   buckling, top held, base hinged:', np.round(lam, 2), 'share of motion in t', share(V), flush=True)
    # --- base only resting: feet may lift but not sink; sticks where it touches
    if not printed and contact:
        for k in 'cd':
            M, N = {'c': (25*H, 440), 'd': (80*H/2, 100)}[k]
            print('   %s, top free, resting: tipping moment %.0f, weight holds %.0f N mm -> %s' % (k, M, N*T/2, 'FALLS OVER' if M > N*T/2 else 'stands'))
            for tag, h2 in (('top held in t', held), ('top free', np.array([], int))):
                name = k+' base resting, '+tag
                if tag == 'top free' and M > N*T/2: res['cases'][name] = 'falls over'; continue
                # the sole keeps its grip in u and t (rocking about an edge moves it only in v to first order)
                shut = np.ones(len(foot), bool); done = False
                for it in range(40):
                    s.fix(np.unique(np.r_[3*foot, 3*foot+2, 3*foot[shut]+1, h2])); u = s.solve(F[k]); r = (s.K@u-F[k])[3*foot+1]; v = u[3*foot+1]
                    new = np.where(shut, r > -1e-4, v < -1e-8)
                    if (new == shut).all(): done = True; break
                    shut = new
                    if not shut.any(): break
                print('      contact: %d rounds, settled %s, %d of %d foot nodes still touch' % (it+1, done, shut.sum(), len(foot)))
                if done: note(name, k, u)
                else: res['cases'][name] = 'contact did not settle'
    # picture: stress under (a) and the first buckling shape, seen from the side
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    n2 = len(X); tri = np.r_[Q[:, :3], Q[:, [0, 2, 3]]]; fig, ax = plt.subplots(1, 2, figsize=(13, 7))
    for a, f, ti in ((ax[0], keepS['a base fixed, top held in t'][-n2:], 'von Mises, load a (MPa), face'), (ax[1], np.linalg.norm(mode.reshape(-1, 3)[:n2], axis=1), 'first buckling shape (top held), size of movement')):
        c = a.tripcolor(X[:, 0], X[:, 1], tri, f, shading='gouraud', cmap='viridis', vmax=np.percentile(f, 99.7)); a.set_aspect('equal'); a.set_title(ti); fig.colorbar(c, ax=a, shrink=.7)
    os.makedirs(OUT, exist_ok=True); fig.tight_layout(); fig.savefig(os.path.join(OUT, 'check_leg3d_%d%s.png' % (H, '_printed' if printed else '')), dpi=80); plt.close(fig)
    print('   %.0f s' % (time.time()-t0), flush=True); return res, P

def hand(P, H):
    """Hand check: each side is one upright, 220 N, bending in t; board-held top = fixed-pinned column."""
    v = np.linspace(8, H-8, 60); w = []
    for y in v:
        I = P.intersection(shapely.LineString([(0, y), (90, y)])); w.append(max(getattr(I, 'geoms', [I]), key=lambda g: g.bounds[2]).length)
    w = np.array(w); wm = 1/np.mean(1/w); I = wm*T**3/12; EI = E0*I
    print('   hand: upright width %.1f to %.1f, mean %.1f mm; direct stress %.1f MPa' % (w.min(), w.max(), wm, 220/w.min()/T))
    r = {'held, fixed foot': 20.19*EI/H**2/220, 'held, hinged foot': np.pi**2*EI/H**2/220, 'free top': np.pi**2*EI/4/H**2/220,
         'c deflection, free top': 25/2*H**3/3/EI, 'stress': 220/w.min()/T}
    print('   hand:', {k: round(float(x), 3) for k, x in r.items()}); return {k: float(x) for k, x in r.items()}

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('outline', nargs='?'); ap.add_argument('--h', type=float, default=1.0); ap.add_argument('--layers', type=int, default=8)
    ap.add_argument('--elements', action='store_true'); ap.add_argument('--skip-elements', action='store_true'); ap.add_argument('--solid-only', action='store_true'); ap.add_argument('--no-contact', action='store_true'); a = ap.parse_args()
    assert a.layers % 2 == 0, 'an even number of layers, so that nodes lie on the mid-plane'
    out = {}
    if not a.skip_elements: print('element check, 5.5 x 14 x 100 mm strut:'); out['elements'] = element_checks(a.h, a.layers)
    if a.outline and not a.elements:
        out['solid'], P = run(a.outline, a.h, a.layers, contact=not a.no_contact); H = out['solid']['H']; out['hand'] = hand(P, H)
        if not a.solid_only: out['printed'], _ = run(a.outline, a.h, a.layers, printed=True)
        cr = {age: creep(age=age) for age in (24.0, 720.0)}; out['creep_fraction_10y'] = cr
        print('   stiffness left after 10 years (loaded 1 day / 30 days after printing):', {k: '%.2f / %.2f' % (cr[24.][k], cr[720.][k]) for k in SHORT})
        print('   buckling factors on 440 N'); out['factors'] = {}
        for body in [b for b in ('solid', 'printed') if b in out]:
            for bc, lam in out[body]['buckling'].items():
                for m, E in SHORT.items():
                    q = lam[0]*E/E0, lam[0]*E/E0*cr[24.][m]; out['factors'][f'{body}|{bc}|{m}'] = q
                    print('      %-8s %-28s %-5s short-term %6.2f   10 years (E %4.0f) %6.2f' % (body, bc, m, q[0], E*cr[24.][m], q[1]))
        json.dump(out, open(os.path.join(OUT, 'check_leg3d_%d%s.json' % (H, '' if a.h == 1 else '_h%g' % a.h)), 'w'), indent=1)
