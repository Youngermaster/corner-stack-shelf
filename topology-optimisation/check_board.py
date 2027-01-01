"""How far a 1200 x 400 x 15 mm board sags on its six legs, and how much weight each leg takes.

    uv run -q --python 3.12 --with numpy,scipy python topology-optimisation/check_board.py

A bending plate (12-freedom rectangles, 20 mm grid). A leg only holds the board from below, at the points where its lip is stiff;
the screws, which also hold the board down, are left out, so the real board sags a little less.

Board: 710 kg/m3 and 2500 MPa, as in ../cad/long_board.part.txt. After years under load, particleboard sags 3 to 4 times as much
as on the first day (Eurocode 5 gives 1 + kdef = 3.25 for P4 board in a dry room); 4 is used here."""
import itertools

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

E, NU, RHO, G, CREEP = 2500.0, 0.25, 710e-9, 9.81, 4.0
H = 20.0


def element(a, b, d):
    """Stiffness of a rectangular plate element (w, dw/dx, dw/dy on 4 nodes), and its bending matrix at the middle."""
    P = [(i, j) for i, j in itertools.product(range(4), range(4)) if i + j <= 3 or (i, j) in ((3, 1), (1, 3))]
    mono = lambda x, y, dx, dy: np.array([np.prod([i - k for k in range(dx)] or [1]) * np.prod([j - k for k in range(dy)] or [1])
                                          * (x ** (i - dx) if i >= dx else 0) * (y ** (j - dy) if j >= dy else 0) for i, j in P], float)
    C = np.array([mono(x, y, *k) for x, y in ((0, 0), (a, 0), (a, b), (0, b)) for k in ((0, 0), (1, 0), (0, 1))])
    Ci = np.linalg.inv(C)
    D = d * np.array([[1, NU, 0], [NU, 1, 0], [0, 0, (1 - NU) / 2]])
    B = lambda x, y: np.array([mono(x, y, 2, 0), mono(x, y, 0, 2), 2 * mono(x, y, 1, 1)]) @ Ci
    g, w = np.polynomial.legendre.leggauss(4)
    K = sum(wi * wj * a * b / 4 * B(a * (1 + s) / 2, b * (1 + t) / 2).T @ D @ B(a * (1 + s) / 2, b * (1 + t) / 2) for s, wi in zip(g, w) for t, wj in zip(g, w))
    f = sum(wi * wj * a * b / 4 * mono(a * (1 + s) / 2, b * (1 + t) / 2, 0, 0) @ Ci for s, wi in zip(g, w) for t, wj in zip(g, w))
    return K, f, D @ B(a / 2, b / 2)


def board(L=1200.0, W=400.0, t=15.0, load=15.0, middle=True, patch=None, height=0.0):
    """load in kg, over the whole board or over patch = (x0, x1, y0, y1). height: how much higher the middle legs are, mm."""
    nx, ny = int(L / H), int(W / H)
    K0, f0, DB = element(H, H, E * t ** 3 / 12 / (1 - NU ** 2))
    N = lambda i, j: i * (ny + 1) + j
    I, J = (v.ravel() for v in np.meshgrid(range(nx), range(ny), indexing="ij"))
    en = np.stack([N(I, J), N(I + 1, J), N(I + 1, J + 1), N(I, J + 1)], 1)
    ed = (en[:, :, None] * 3 + np.arange(3)).reshape(len(en), 12)
    n = 3 * (nx + 1) * (ny + 1)
    K = sp.csr_matrix((np.tile(K0.ravel(), len(en)), (np.repeat(ed, 12, 1).ravel(), np.tile(ed, (1, 12)).ravel())), shape=(n, n))
    cx, cy = (I + .5) * H, (J + .5) * H
    on = np.ones(len(en), bool) if patch is None else (cx > patch[0]) & (cx < patch[1]) & (cy > patch[2]) & (cy < patch[3])
    q = np.full(len(en), RHO * t * G) + np.where(on, load * G / (on.sum() * H * H), 0)
    F = np.zeros(n)
    np.add.at(F, ed, q[:, None] * f0)
    # where the lips carry: under both wings of a corner leg, and under the wing and the web of a middle leg
    legs = {"corner %d" % k: [(x, y), (abs(x - 40), y), (x, abs(y - 40))] for k, (x, y) in enumerate(((0, 0), (L, 0), (0, W), (L, W)))}
    if middle:
        legs.update({"middle front": [(L / 2 + d, 0) for d in (-20, 0, 20)] + [(L / 2, 20)], "middle rear": [(L / 2 + d, W) for d in (-20, 0, 20)] + [(L / 2, W - 20)]})
    sup = {3 * N(int(round(x / H)), int(round(y / H))): k for k, ps in legs.items() for x, y in ps}
    rise = np.array([height if k.startswith("middle") else 0.0 for k in sup.values()])
    dofs, active = np.array(list(sup)), np.ones(len(sup), bool)
    for _ in range(60):                                    # a leg can push the board up, never pull it down
        fix = dofs[active]
        free = np.setdiff1d(np.arange(n), fix)
        u = np.zeros(n)
        u[fix] = -rise[active]
        u[free] = sla.spsolve(K[free][:, free].tocsc(), F[free] - K[free][:, fix] @ u[fix])
        R = -(K @ u - F)[dofs]                             # what each point pushes up (w counts downwards)
        pull, sink = active & (R < -1e-6), ~active & (u[dofs] > -rise + 1e-9)
        if not (pull.any() or sink.any()):
            break
        active = (active & ~pull) | sink
    M = u[ed] @ DB.T
    s = 6 / t ** 2 * np.abs(np.c_[(M[:, 0] + M[:, 1]) / 2 + np.hypot((M[:, 0] - M[:, 1]) / 2, M[:, 2]), (M[:, 0] + M[:, 1]) / 2 - np.hypot((M[:, 0] - M[:, 1]) / 2, M[:, 2])]).max(1)
    per = {}
    for r, k, a in zip(R, sup.values(), active):
        per[k] = per.get(k, 0) + (r if a else 0)
    return u[::3].max(), s.max(), per, F.sum()


if __name__ == "__main__":
    L, W = 1200, 400
    print("%-58s %6s %6s %7s   %s" % ("one board", "new", "years", "stress", "share of the weight: a corner leg / a middle leg (most)"))
    for name, kw in (
        ("15 kg spread out, six legs", {}), ("20 kg spread out, six legs", dict(load=20)),
        ("15 kg on one half (600 x 400)", dict(patch=(0, 600, 0, 400))), ("5 kg on 200 x 200, front edge, between two legs", dict(load=5, patch=(200, 400, 0, 200))),
        ("10 kg on 300 x 300, middle of one half", dict(load=10, patch=(140, 440, 40, 340))), ("15 kg on 300 x 300, middle of one half", dict(patch=(140, 440, 40, 340))),
        ("15 kg spread out, middle legs 0.5 mm higher", dict(height=0.5)), ("15 kg spread out, middle legs 0.5 mm lower", dict(height=-0.5)),
        ("15 kg spread out, only the four corner legs", dict(middle=False)),
    ):
        w, s, per, tot = board(L, W, **kw)
        c, m = max(v for k, v in per.items() if k[0] == "c") / tot, max([v for k, v in per.items() if k[0] == "m"] or [0]) / tot
        print("%-58s %5.1f  %5.1f  %4.1f MPa   %.0f %% / %.0f %%" % (name, w, w * CREEP, s, 100 * c, 100 * m))
