"""Places every leg and board of the rack, and draws what the STEP file does not carry: screws, washers, the drill
guides, bits, plugs and the wall. Upright millimetres, as in step/rack_3_boards_120x40.step: z = 0 is the floor, the
front is -y, the wall is at y = +200, left is -x."""
import math
import os

import numpy as np
import pyvista as pv

from kit_hardware import box, cyl

HERE = os.path.dirname(os.path.abspath(__file__))
STL = os.path.join(HERE, "..", "..", "..", "stl")
LENGTH, WIDTH, BOARD, SHORT, TALL = 1200.0, 400.0, 15.0, 120.0, 220.0
LEAN, SEAT = math.radians(12), 12.0                      # the leaning screws: 12 degrees, head 12 mm under the board
X, Y = LENGTH / 2 - 2, WIDTH / 2 - 2                     # legs stand 2 mm in from the board's edges
# place -> origin of the leg, its own x direction. The origin is the outer corner of a corner leg (wings along +x and +y),
# and the middle of the outside face of a middle leg (its web along +y).
CORNER = {"fl": ((-X, -Y), (1, 0)), "fr": ((X, -Y), (0, 1)), "br": ((X, Y), (-1, 0)), "bl": ((-X, Y), (0, -1))}
MIDDLE = {"fm": ((0.0, -Y), (1, 0)), "bm": ((0.0, Y), (-1, 0))}
PLACE = {**CORNER, **MIDDLE}
LEVELS = [(0.0, SHORT), (SHORT + BOARD, TALL), (SHORT + TALL + 2 * BOARD, TALL)]       # foot height, leg length, floor to top
TOP = len(LEVELS)


def frame(corner, z=0.0):
    """Leg coordinates (corner at 0, wings along +x and +y) -> rack coordinates."""
    (cx, cy), (ux, uy) = PLACE[corner]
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
FOOT = [(9.0, 9.0), (40.0, 9.0), (9.0, 40.0)]            # up through the board below, into the foot of a corner leg
FOOT_M = [(-22.0, 9.0), (22.0, 9.0), (0.0, 42.0)]        # and of a middle leg


def feet(place):
    return FOOT_M if place in MIDDLE else FOOT


def foot_screw(corner, z, i, thread=False, length=25.0, board=BOARD):
    """The i-th straight screw of a corner: its head is flush with the underside of the board below the foot at z."""
    x, y = feet(corner)[i]
    return drywall(at(corner, z - board, (x, y, 0)), (0, 0, 1), length, thread)


def lean_axis(corner, z, height, which):
    """(seat point, direction into the board above) of a leaning screw. which: 0 on the x wing, 1 on the y wing;
    on a middle leg 0 on the left of its web and 1 on the right."""
    t = SEAT * math.tan(LEAN)
    if corner in MIDDLE:
        return at(corner, z, ((-37.0, 37.0)[which], 9.0 + t, height - SEAT)), way(corner, (0, -math.sin(LEAN), math.cos(LEAN)))
    p = (54.0, 9.0 + t, height - SEAT) if which == 0 else (9.0 + t, 54.0, height - SEAT)
    d = (0, -math.sin(LEAN), math.cos(LEAN)) if which == 0 else (-math.sin(LEAN), 0, math.cos(LEAN))
    return at(corner, z, p), way(corner, d)


def lean_screw(corner, z, height, which, thread=False):
    s, d = lean_axis(corner, z, height, which)
    return drywall(s, d, 25.0, thread)


WALL = {"bl": (0, 1, 0), "br": (0, 1, 0)}                # both wall screws run towards +y


def wall_hole(corner, z=LEVELS[-1][0], height=TALL):
    """The middle of the wall hole on the inside face of its boss (10 mm in from the leg's outside)."""
    return at(corner, z, (17, 10, height - 33) if corner == "br" else (10, 17, height - 33))


def extra_parts(parts):
    out = {}
    # The STEP file repeats a name for equal parts, so take one of each, back to its own origin, and place them all from here.
    one = {}
    for name in ("Short leg, 120 mm", "Tall leg, 220 mm", "Short middle leg, 120 mm", "Tall middle leg, 220 mm", "Tall rear leg, left, 220 mm", "Tall rear leg, right, 220 mm"):
        x, y, z = parts[name].center
        c = ("f" if y < 0 else "b") + ("m" if abs(x) < 100 else "l" if x < 0 else "r")
        one[name] = parts[name].transform(np.linalg.inv(frame(c, parts[name].bounds[4])), inplace=False)
    for n, (z, h) in enumerate(LEVELS, 1):
        for c in PLACE:
            rear = n == TOP and c in ("bl", "br")
            name = "Tall rear leg, %s, 220 mm" % ("left" if c == "bl" else "right") if rear else "%s %sleg, %d mm" % ("Short" if h == SHORT else "Tall", "middle " if c in MIDDLE else "", h)
            out[("rear%d_%s" if rear else "leg%d_%s") % (n, c)] = one[name].transform(frame(c, z), inplace=False)
        board = parts["Long top board" if n == TOP else "Long board"]
        out["board%d" % n] = board.translate((0, 0, z + h - board.bounds[4]), inplace=False)
    for n, (z, h) in enumerate(LEVELS, 1):
        for c in PLACE:
            for i in (0, 1):
                out["lean%d_%s%d" % (n, c, i)] = lean_screw(c, z, h, i)
            if n > 1:
                for i in range(3):
                    out["screw%d_%s%d" % (n - 1, c, i)] = foot_screw(c, z, i)
    home = lambda name, c, z: out[name].transform(np.linalg.inv(frame(c, z)), inplace=False)      # back to the leg's own origin
    # --- single parts, on their own
    out["legshort"], out["legtall"] = home("leg1_fl", "fl", LEVELS[0][0]), home("leg2_fl", "fl", LEVELS[1][0])
    out["legmshort"], out["legmtall"] = home("leg1_fm", "fm", LEVELS[0][0]), home("leg2_fm", "fm", LEVELS[1][0])
    read = lambda f: pv.read(os.path.join(STL, f + ".stl")).clean()
    out["guide_part"] = read("drill_guide_4mm")
    out["spacer_part"] = read("wall_spacer_12mm")
    out["guidem_part"] = read("drill_guide_middle_4mm")
    out["screw_part"] = drywall((0, 0, 0), (1, 0, 0), thread=True)
    out["washer_part"] = ring((0, 0, 0), (0, 0, 1.2), 7.5, 2.7)
    out["wallscrew_part"] = wallscrew((0, 0, 0), (1, 0, 0), 60)
    out["plug_part"] = revolve([(0, 0), (4, 0), (4, 6), (3.6, 7), (4.1, 14), (3.6, 15), (4.1, 22), (3.6, 23), (4.1, 30), (2.6, 40), (0, 40)], (0, 0, 0), (1, 0, 0))
    out["board_part"] = out["board1"].translate((0, 0, -out["board1"].bounds[4]), inplace=False)
    # --- the drill guide in leg coordinates: the board's corner at 0, its plate at z 0 to 10, its fences up to 21
    g = read("drill_guide_4mm")
    b = g.bounds
    out["guide_local"] = g.translate((-b[0] - 6, -b[2] - 6, -b[4]), inplace=False)      # board corner at 0, plate at z 0..10, fences up
    g = read("drill_guide_middle_4mm")
    b = g.bounds
    out["guidem_local"] = g.translate((-(b[0] + b[1]) / 2, -b[2] - 6, -b[4]), inplace=False)      # board edge at y = 0, its middle at x = 0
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


def edge_piece(board, place, size=(150.0, 140.0)):
    """The middle of a long edge, cut out of a board to draw it large."""
    s = 1 if MIDDLE[place][0][1] > 0 else -1
    m = cut(cut(board, (-size[0] / 2, 0, 0), (1, 0, 0)), (size[0] / 2, 0, 0), (-1, 0, 0))
    return cut(m, (0, s * (WIDTH / 2 - size[1]), 0), (0, s, 0))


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
    """Every object of an OrcaSlicer project file, name -> mesh, where it stands on the bed."""
    import re
    import zipfile
    text = zipfile.ZipFile(path).read("3D/3dmodel.model").decode()
    at = [np.array(t.split()[-3:], float) for t in re.findall(r'<item [^>]*transform="([^"]+)"', text)]
    out = {}
    for n, blk in enumerate(re.findall(r"<mesh>.*?</mesh>", text, re.S)):
        v = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', blk), float) + at[n]
        t = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', blk), int)
        out[("guide_%d" if np.ptp(v[:, 2]) < 50 else "leg_%d") % n] = pv.PolyData(v, np.hstack([np.full((len(t), 1), 3), t]).ravel()).clean()
    return out
