"""Places every leg and board of the rack, and draws what the STEP file does not carry: screws, washers, the drill
guide, bits, plugs and the wall. Upright millimetres, as in step/rack_4_boards.step: z = 0 is the floor, the front is
-y, the wall is at y = +150, left is -x.

The STEP file repeats one leg and one board under one name, so the loader keeps a single mesh of each: this module
takes that mesh back to the leg's own corner and puts it wherever the rack has one."""
import math
import os

import numpy as np
import pyvista as pv

from kit_hardware import box, cyl

HERE = os.path.dirname(os.path.abspath(__file__))
STL = os.path.join(HERE, "..", "..", "..", "stl")
BOARD, SHORT, TALL = 15.0, 120.0, 220.0
LEAN, SEAT = math.radians(12), 12.0                      # the leaning screws: 12 degrees, head 12 mm under the board
# corner -> outer corner of the leg, its own x direction. Legs stand 2 mm in from the board's edges.
CORNER = {"fl": ((-298, -148), (1, 0)), "fr": ((298, -148), (0, 1)), "br": ((298, 148), (-1, 0)), "bl": ((-298, 148), (0, -1))}
LEVELS = [(0.0, SHORT), (135.0, TALL), (370.0, TALL), (605.0, SHORT)]     # foot height, leg length, floor to top


def frame(corner, z=0.0):
    """Leg coordinates (corner at 0, wings along +x and +y) -> rack coordinates."""
    (cx, cy), (ux, uy) = CORNER[corner]
    return np.array([[ux, -uy, 0, cx], [uy, ux, 0, cy], [0, 0, 1, z], [0, 0, 0, 1]], float)


def at(corner, z, p):
    """A point given in leg coordinates, in the rack."""
    return (frame(corner, z) @ np.array([*p, 1.0]))[:3]


def way(corner, d):
    return frame(corner)[:3, :3] @ np.array(d, float)


def revolve(profile, origin, direction, n=28):
    """A solid of revolution: profile [(radius, distance along direction)]."""
    o, d = np.array(origin, float), np.array(direction, float)
    d = d / np.linalg.norm(d)
    a = np.cross(d, [0, 0, 1] if abs(d[2]) < 0.9 else [1, 0, 0])
    a /= np.linalg.norm(a)
    b = np.cross(d, a)
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    ring = np.outer(np.cos(ang), a) + np.outer(np.sin(ang), b)
    pts = np.vstack([o + d * z + ring * max(r, 1e-3) for r, z in profile])
    k = len(profile)
    faces = []
    for i in range(k - 1):
        for j in range(n):
            q = (j + 1) % n
            faces += [4, i * n + j, i * n + q, (i + 1) * n + q, (i + 1) * n + j]
    faces += [n, *range(n)][:n + 1] + [n, *range((k - 1) * n, k * n)][:n + 1]
    return pv.PolyData(pts, np.array(faces)).triangulate()


def drywall(top, into, length=25.0, thread=False):
    """A 3.5 mm drywall screw. `top` is the middle of the flat face of its head, `into` the way it goes in."""
    prof = [(0, 0), (4.0, 0), (4.0, 0.6), (2.6, 2.2), (1.75, 4.2)]
    if thread:
        z = 7.0
        while z < length - 4.5:
            prof += [(1.3, z), (1.9, z + 0.55), (1.3, z + 1.1)]
            z += 1.6
    prof += [(1.7 if not thread else 1.3, length - 4.0), (0.0, length)]
    return revolve(prof, top, into)


def wallscrew(under, into, length=55.0, dia=5.0):
    """A pan-head wall screw. `under` is the point under its head."""
    u, d = np.array(under, float), np.array(into, float)
    return revolve([(0, -3.6), (3.2, -3.6), (4.8, -2.0), (4.8, 0), (dia / 2, 0), (dia / 2, length - 6), (0, length)], u, d)


def ring(p0, p1, outer, inner, n=36):
    d = np.array(p1, float) - np.array(p0, float)
    h = float(np.linalg.norm(d))
    return revolve([(inner, 0), (outer, 0), (outer, h), (inner, h), (inner, 0)], p0, d, n)


# --- positions of the screws -------------------------------------------------------------------
FOOT = [(9.0, 9.0), (40.0, 9.0), (9.0, 40.0)]            # up through the board below, into the foot


def foot_screw(corner, z, i, thread=False, length=25.0, board=BOARD):
    """The i-th straight screw of a corner: its head is flush with the underside of the board below the foot at z."""
    x, y = FOOT[i]
    return drywall(at(corner, z - board, (x, y, 0)), (0, 0, 1), length, thread)


def lean_axis(corner, z, height, which):
    """(seat point, direction into the board above) of a leaning screw. which: 0 on the x wing, 1 on the y wing."""
    t = SEAT * math.tan(LEAN)
    p = (54.0, 9.0 + t, height - SEAT) if which == 0 else (9.0 + t, 54.0, height - SEAT)
    d = (0, -math.sin(LEAN), math.cos(LEAN)) if which == 0 else (-math.sin(LEAN), 0, math.cos(LEAN))
    return at(corner, z, p), way(corner, d)


def lean_screw(corner, z, height, which, thread=False):
    s, d = lean_axis(corner, z, height, which)
    return drywall(s, d, 25.0, thread)


WALL = {"bl": (0, 1, 0), "br": (0, 1, 0)}                # both wall screws run towards +y


def wall_hole(corner, z=605.0, height=SHORT):
    """The middle of the wall hole on the inside face of its boss (10 mm in from the leg's outside)."""
    return at(corner, z, (17, 10, height - 33) if corner == "br" else (10, 17, height - 33))


def extra_parts(parts):
    out = {}
    inv = np.linalg.inv
    short = parts["Short leg, 120 mm"]
    tall = parts["Tall leg, 220 mm"]
    # which corner and height the one kept mesh came from
    def home(m):
        b = m.bounds
        c = ("f" if b[2] < 0 else "b") + ("l" if b[0] < 0 else "r")
        return m.transform(inv(frame(c, b[4])), inplace=False)
    legs = {SHORT: home(short), TALL: home(tall)}
    board = parts["Board"].translate((0, 0, -parts["Board"].bounds[4]), inplace=False)
    top = parts["Top board"].translate((0, 0, -parts["Top board"].bounds[4]), inplace=False)
    for n, (z, h) in enumerate(LEVELS, 1):
        for c in CORNER:
            if n == 4 and c in ("bl", "br"):
                out["rear4_" + c] = parts["Short rear leg, %s, 120 mm" % ("left" if c == "bl" else "right")]
            else:
                out["leg%d_%s" % (n, c)] = legs[h].transform(frame(c, z), inplace=False)
            for i in (0, 1):
                out["lean%d_%s%d" % (n, c, i)] = lean_screw(c, z, h, i)
            if n > 1:
                for i in range(3):
                    out["screw%d_%s%d" % (n - 1, c, i)] = foot_screw(c, z, i)
        out["board%d" % n] = (top if n == 4 else board).translate((0, 0, z + h), inplace=False)
    # --- single parts, on their own
    out["legshort"], out["legtall"] = legs[SHORT], legs[TALL]
    read = lambda f: pv.read(os.path.join(STL, f + ".stl")).clean()
    out["guide_part"] = read("drill_guide_4mm")
    out["spacer_part"] = read("wall_spacer_12mm")
    out["rear_left"], out["rear_right"] = read("rear_leg_short_left"), read("rear_leg_short_right")
    out["screw_part"] = drywall((0, 0, 0), (1, 0, 0), thread=True)
    out["washer_part"] = ring((0, 0, 0), (0, 0, 1.2), 7.5, 2.7)
    out["wallscrew_part"] = wallscrew((0, 0, 0), (1, 0, 0), 60)
    out["plug_part"] = revolve([(0, 0), (4, 0), (4, 6), (3.6, 7), (4.1, 14), (3.6, 15), (4.1, 22), (3.6, 23), (4.1, 30), (2.6, 40), (0, 40)], (0, 0, 0), (1, 0, 0))
    out["board_part"] = board
    # --- the drill guide in leg coordinates: the board's corner at 0, its plate at z 0 to 10, its fences up to 21
    g = read("drill_guide_4mm")
    b = g.bounds
    out["guide_local"] = g.translate((-b[0] - 6, -b[2] - 6, -b[4]), inplace=False)      # board corner at 0, plate at z 0..10, fences up
    return out


def cut(m, origin, normal):
    """What lies on the side `normal` points to, with the cut face closed."""
    from vtkmodules.vtkCommonDataModel import vtkPlane, vtkPlaneCollection
    from vtkmodules.vtkFiltersGeneral import vtkClipClosedSurface
    plane, planes, clip = vtkPlane(), vtkPlaneCollection(), vtkClipClosedSurface()
    plane.SetOrigin([float(v) for v in origin])
    plane.SetNormal([float(v) for v in normal])
    planes.AddItem(plane)
    clip.SetInputData(pv.PolyData(m.points, m.triangulate().faces).clean(tolerance=1e-5))
    clip.SetClippingPlanes(planes)
    clip.Update()
    return pv.wrap(clip.GetOutput()).triangulate()


def corner_piece(board, corner, size=135.0):
    """The corner of a board, cut off to draw it large."""
    (cx, cy), _ = CORNER[corner]
    m = cut(board, (cx - math.copysign(size, cx), 0, 0), (math.copysign(1, cx), 0, 0))
    return cut(m, (0, cy - math.copysign(size, cy), 0), (0, math.copysign(1, cy), 0))


def drill(tip, back, bit=2.5, reach=125.0, shank=11.0, bare=45.0):
    """A bit in a long holder and the nose of the drill behind it. `tip` is the point, `back` the way out."""
    t, d = np.array(tip, float), np.array(back, float)
    d = d / np.linalg.norm(d)
    r = bit / 2
    parts = {"bit": revolve([(0, 0), (r, r * 1.2), (r, bare)], t, d)}
    if shank:
        parts["holder"] = revolve([(3.2, bare), (shank / 2, bare + 3), (shank / 2, reach)], t, d)
    parts["chuck"] = revolve([(8, reach), (19, reach + 16), (21, reach + 22), (21, reach + 48), (24, reach + 50), (24, reach + 62)], t, d)
    return parts


def plate_from_3mf(path):
    """Every object of a print plate file, name -> mesh, on its bed."""
    import re
    import zipfile
    text = zipfile.ZipFile(path).read("3D/3dmodel.model").decode()
    out = {}
    for n, blk in enumerate(re.split(r"<object ", text)[1:]):
        v = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', blk), float)
        t = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', blk), int)
        if len(v):
            out["leg_%d" % n] = pv.PolyData(v, np.hstack([np.full((len(t), 1), 3), t]).ravel()).clean()
    return out
