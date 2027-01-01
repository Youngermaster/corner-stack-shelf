"""The manual's pictures. The rack is built upside down, so most of them turn it over: FLIP puts the top board on the
floor with its rear edge towards the reader, which keeps left on the left."""
import glob
import os

import numpy as np

import hardware as H
from kit_hardware import box, cyl
from scene import shot

FLIP = np.diag([1.0, -1.0, -1.0, 1.0])
FRONT = (0.75, -1.5, 0.62)               # upright, from the front
WORK = (0.45, -1.35, 0.95)               # upside down, from the rear edge
UP = np.array([0, 0, 1.0])
EDGE, END = H.WIDTH / 2, H.LENGTH / 2     # the boards' long and short edges


def render(P, out, root):
    o = lambda n: os.path.join(out, n + ".png")
    legs = lambda n: "leg%d_* rear%d_*" % (n, n)
    rack = "board? " + " ".join(legs(n) for n in (1, 2, 3))
    Q = dict(P)
    # --- the finished rack and exploded -------------------------------------------------------
    shot(P, o("hero"), old=rack, pale=False, view=FRONT, size=(1800, 1300))
    gap = 130
    up = lambda k: (0, 0, k * gap)
    shot(P, o("map"), view=FRONT, size=(1800, 1600), lsize=38,
         new=[(q, (0, 0, 0), up(k)) for k, q in enumerate((legs(1), "board1", legs(2), "board2", legs(3), "board3"))],
         labels=[(t, (END, -EDGE if k % 2 else -196, z + k * gap), (270, 0)) for t, z, k in (
             ("6 short legs", 60, 0), ("board 1, the lowest", 127, 1), ("6 tall legs", 245, 2), ("board 2", 362, 3),
             ("4 tall + 2 rear legs", 480, 4), ("board 3, the top", 597, 5))])

    # --- parts ----------------------------------------------------------------------------------
    IN = (0.9, 1.0, 0.55)                # a leg seen from the inside of the shelf
    for n, key, view, size in (
        ("part-short", "legshort", IN, (600, 700)), ("part-tall", "legtall", IN, (600, 900)),
        ("part-middle-short", "legmshort", IN, (600, 700)), ("part-middle-tall", "legmtall", IN, (600, 900)),
        ("part-rear-left", "rear3_bl", (0.25, -1.4, 0.5), (600, 900)), ("part-rear-right", "rear3_br", (-0.25, -1.4, 0.5), (600, 900)),
        ("part-guide", "guide_part", (0.9, 1.1, 1.0), (700, 600)), ("part-guide-middle", "guidem_part", (0.9, 1.1, 1.0), (700, 600)),
        ("part-spacer", "spacer_part", (1, -1.2, 0.9), (500, 450)), ("part-screw", "screw_part", (0.2, -1, 0.35), (700, 350)),
        ("part-washer", "washer_part", (0.3, -1, 1.1), (500, 420)), ("part-wallscrew", "wallscrew_part", (0.2, -1, 0.35), (700, 350)),
        ("part-plug", "plug_part", (0.2, -1, 0.35), (700, 350)), ("part-board", "board_part", FRONT, (700, 450)),
    ):
        shot(P, o(n), old=key, pale=False, view=view, size=size)
    Q.update(("bit4_" + k, m) for k, m in H.drill((0, 0, 0), (1, 0, 0), 4.0, 60, 0, 60).items())
    Q.update(("bit25_" + k, m) for k, m in H.drill((0, 0, 0), (1, 0, 0), 2.5, 135).items())
    Q["bit4"], Q["bit25"], Q["holder25"] = Q["bit4_bit"], Q["bit25_bit"], Q["bit25_holder"]
    shot(Q, o("part-bit4"), old="bit4", pale=False, view=(0.2, -1, 0.35), size=(700, 250))
    shot(Q, o("part-longbit"), old="bit25 holder25", pale=False, view=(0.2, -1, 0.35), size=(800, 250))

    # --- the boards: their sizes, and where the holes go ---------------------------------------------
    shot(P, o("board"), old="board3", pale=False, view=(0.45, -1.3, 0.9), size=(1700, 850), lsize=44,
         labels=[("1200 mm", (100, -EDGE, 597), (0, 95)), ("400 mm", (END, 0, 605), (130, 40)), ("15 mm thick", (-END, 60, 610), (60, -110))])
    dots = {}
    for c in H.PLACE:                    # the holes, drawn larger than they are, on the underside
        for i, (x, y) in enumerate(H.feet(c)):
            p = H.at(c, 355, (x, y, 0))
            dots["washer_%s%d" % (c, i)] = cyl(p - UP * 0.6, p + UP * 2, 11)
    dots["board2"] = P["board2"]
    for x in (0,):
        for s in (1, -1):
            dots["mark_line%d" % s] = box(x - 1.5, x + 1.5, s * (EDGE - 74) - 14, s * (EDGE - 74) + 14, 354.2, 355)
    shot(dots, o("holes"), old="*", pale=False, turn=FLIP, view=(0, -0.55, 1), size=(1900, 800), lsize=42,
         labels=[("3 in each corner", (-END + 42, EDGE - 11, 355), (60, 130)), ("3 in the middle of each long edge", (0, EDGE - 11, 355), (0, 200)),
                 ("the middle: 600 mm from the end", (0, -EDGE + 74, 355), (330, 70)), ("rear edge", (400, EDGE, 360), (0, 110))])

    # --- the print plates, from the project files themselves -------------------------------------------
    for f in sorted(glob.glob(os.path.join(root, "print", "3mf", "*.3mf"))):
        pl = H.plate_from_3mf(f)
        pl["blanketbed"] = box(0, 220, 0, 220, -4, 0)
        shot(pl, o("plate" + os.path.basename(f)[:2]), old="*", pale=False, view=(0.5, -1.2, 1.0), size=(700, 640))

    # --- which end is which -------------------------------------------------------------------------
    shot(P, o("leg-foot"), old="legshort", pale=False, view=(0.8, 1.0, -0.9), size=(900, 1000), lsize=46,
         labels=[("foot: three straight holes", (9, 40, 0), (-40, 210))])
    shot(P, o("leg-top"), old="legshort", pale=False, view=(0.8, 1.0, 0.9), size=(900, 1000), lsize=46,
         labels=[("top: two leaning holes", (54, 9, 120), (-120, -130))])
    shot(P, o("leg-rear"), old="rear3_br", pale=False, view=(0.55, 1.4, 0.35), size=(900, 1200), lsize=52,
         labels=[("pad and wall hole", (H.X - 17, EDGE, 557), (-190, 190))])

    # --- one corner, large -----------------------------------------------------------------------
    # corner fr, turned over: it stands at the back right, and the reader looks at the inside of the leg.
    c = "fr"
    TW = (-0.75, -1.25, 0.95)
    z3 = H.LEVELS[2][0]                                             # feet of the top level, on board 2
    face = z3 - H.BOARD                                             # underside of board 2: up, once it is turned over
    Q["piece2"] = H.corner_piece(P["board2"], c)
    lift10 = np.eye(4)
    lift10[2, 3] = -10                    # plate on the underside, fences reaching down the board's edges

    def guide(place, local, dx):
        g = H.frame(place, face).copy()    # the guide sits on the board's edges, 2 mm further out than the leg
        g[:3, 3] += H.way(place, (dx, -2, 0))
        return g, P[local].transform(g @ lift10, inplace=False)
    G, Q["guide_on"] = guide(c, "guide_local", -2)
    Q["scrap_under"] = box(END - 160, END + 25, -EDGE - 25, -EDGE + 160, z3, z3 + 18)
    hole = [H.at(c, 0, (x, y, 0)) for x, y in H.FOOT]
    for k, m in H.drill((hole[1][0], hole[1][1], z3 + 6), (0, 0, -1), 4.0, 50, 0, 50).items():
        Q["%s_a1" % k] = m
    shot(Q, o("a2"), old="scrap_under", pale=False, new=[("piece2", (0, 0, 0)), ("guide_on", (0, 0, 60))], turn=FLIP, view=TW, size=(1300, 1100), lsize=42,
         labels=[("the fences go over the edges", G[:3, :3] @ np.array([58, -6, 0]) + G[:3, 3] + [0, 0, -52], (-330, -210)), ("scrap board underneath", (END - 100, -EDGE + 160, z3 + 9), (-120, 90))])
    shot(Q, o("a2-on"), old="scrap_under", pale=False, new=[("piece2 guide_on", (0, 0, 0)), ("bit_a1 chuck_a1", (0, 0, 0), (0, 0, 0), "none")], turn=FLIP, view=TW, size=(1300, 1300), lsize=42,
         labels=[("4 mm bit, straight down", (hole[1][0], hole[1][1], face - 25), (-270, -40)), ("both fences tight on the edges", G[:3, :3] @ np.array([-6, 58, 0]) + G[:3, 3] + [0, 0, 6], (-250, 150))])

    # the middle of a long edge, with its own guide. The front one is at the back once the rack is turned over.
    m0 = "fm"
    Q["piecem"] = H.edge_piece(P["board2"], m0, (230, 150))
    Gm, Q["guide_onm"] = guide(m0, "guidem_local", 0)
    Q["scrap_underm"] = box(-130, 130, -EDGE - 25, -EDGE + 165, z3, z3 + 18)
    Q["mark_mid"] = box(-0.7, 0.7, -EDGE, -EDGE + 110, face - 0.4, face)
    shot(Q, o("a3"), old="scrap_underm", pale=False, new=[("piecem mark_mid", (0, 0, 0)), ("guide_onm", (0, 0, 55))], turn=FLIP, view=(-0.55, -1.3, 1.1), size=(1400, 1100), lsize=42,
         labels=[("pencil line, 600 mm from the end", (0, -EDGE + 104, face), (260, 150)), ("the notch goes on the line", (0, -EDGE + 56, face - 65), (330, 20)),
                 ("fence over the edge", (36, -EDGE - 4, face - 50), (180, -130))])
    # where a middle leg stands: straight down on it
    zt = H.LEVELS[2][0] + H.TALL                                    # underside of the top board
    Q["piecetop"] = H.edge_piece(P["board3"], m0, (230, 120))
    for i, x in enumerate((-48, 48)):
        Q["mark_leg%d" % i] = box(x - 0.6, x + 0.6, -EDGE, -EDGE + 40, zt - 0.4, zt)
    shot(Q, o("mid"), old="piecetop mark_leg?", pale=False, new=[("leg3_fm", (0, 0, 0))], turn=FLIP, view=(0, 0, 1), up=(0, 1, 0), size=(1300, 800), lsize=46,
         labels=[("line at 552 mm", (-48, -EDGE + 36, zt), (-190, 110)), ("line at 648 mm", (48, -EDGE + 36, zt), (190, 110)), ("2 mm", (30, -EDGE + 1, zt), (60, -100))])

    # countersink: a cut through two of the holes, with a screw sitting flush
    keep = (1, 0, 0)                                               # plane x = const runs through holes 0 and 1 (they share it)
    Q["piececut"] = H.cut(Q["piece2"], (hole[0][0], 0, 0), keep)
    Q["screw_flush"] = H.foot_screw(c, z3, 0)
    Q["screw_proud"] = H.foot_screw(c, z3, 1).translate((0, 0, -3.2), inplace=False)
    shot(Q, o("a4"), old="piececut", pale=False, new=[("screw_flush", (0, 0, 0)), ("screw_proud", (0, 0, 0))], turn=FLIP, view=(-1.4, -0.35, 0.55), size=(1500, 800),
         labels=[("right: flush", hole[0] + [0, 0, face - hole[0][2]], (-160, -130)), ("wrong: it stands up", hole[1] + [0, 0, face - 3.2 - hole[1][2]], (260, -130))])

    # --- fit test, on a corner of board 1 -------------------------------------------------------------
    z2 = H.LEVELS[1][0]
    f1 = z2 - H.BOARD
    Q["piece1"] = H.corner_piece(P["board1"], c)
    Q["leg_test"] = P["legshort"].transform(H.frame(c, z2), inplace=False)            # a short leg on top of board 1, only for the test
    sc = "screw1_%s?" % c
    shot(Q, o("t2"), old="leg_test", new=[("piece1", (0, 0, 45)), (sc, (0, 0, 95), (0, 0, 0), "each")], turn=FLIP, view=TW, size=(1300, 1400))
    P3 = {k: H.cut(Q[k], (hole[0][0], 0, 0), keep) for k in ("piece1", "leg_test")}
    P3["leg_test"] = H.cut(P3["leg_test"], (0, 0, z2 + 40), (0, 0, -1))
    P3.update({k: Q[k] for k in ("screw1_%s0" % c, "screw1_%s1" % c)})
    shot(P3, o("t2-cut"), old="piece1 leg_test", pale=False, new=[("screw1_*", (0, 0, 0))], turn=FLIP, view=(-1.5, -0.25, 0.35), size=(1300, 900),
         labels=[("4 mm hole in the board", hole[1] + [0, 0, f1 + 9 - hole[1][2]], (230, -170)), ("10 mm of screw in the foot", hole[1] + [0, 0, z2 + 6 - hole[1][2]], (330, 170))])

    def pilot(name, place, n, which, tag, reach=140):
        """The long bit in a leaning hole of level n, 12 mm deep in the board above."""
        s0, d0 = H.lean_axis(place, *H.LEVELS[n - 1], which)
        tip = s0 + d0 * (H.SEAT / np.cos(H.LEAN) + 11.8)
        for k, m in H.drill(tip, -d0, 2.5, reach).items():
            Q[k + tag] = m
        return s0, d0, tip
    s0, d0, tip = pilot("t3-pilot", c, 1, 0, "_p")
    shot(Q, o("t3-pilot"), old="piece1 leg1_" + c, new=[("bit_p holder_p chuck_p", (0, 0, 0), (0, 0, 0), "none")], turn=FLIP, view=TW, size=(1300, 1700), lsize=44,
         labels=[("the drill stays outside the leg", tip - d0 * 165, (-420, 0)), ("long bit or bit holder", tip - d0 * 80, (-480, 20))])
    # cut at the leaning screw on the x wing: local x = 54
    q = H.at(c, 0, (54, 0, 0))
    ax = H.way(c, (-1, 0, 0))
    P4 = {"piece1": H.cut(Q["piece1"], tuple(q), tuple(ax)), "leg_a": H.cut(H.cut(Q["leg1_" + c], tuple(q), tuple(ax)), (0, 0, 78), (0, 0, 1)), "lean": Q["lean1_%s0" % c]}
    vw = np.array(FLIP[:3, :3] @ -ax) * 1.5 + np.array([-0.25, 0, 0.3])
    shot(P4, o("lean-cut"), old="piece1 leg_a", pale=False, new=[("lean", (0, 0, 0))], turn=FLIP, view=tuple(vw), size=(1300, 900),
         labels=[("board, 15 mm", H.at(c, 127, (54, 95, 0)), (-60, 130)), ("12 mm into the board, no more", tuple(s0 + d0 * 23), (-150, 150))])
    # straight down on the corner: the 2 mm
    Q["piecegap"] = H.corner_piece(P["board3"], c, 84)
    shot(Q, o("gap"), old="piecegap", pale=False, new=[("leg3_" + c, (0, 0, 0))], turn=FLIP, view=(0, 0, 1), up=(0, 1, 0), size=(1000, 1000), lsize=40,
         labels=[("2 mm", (END - 1, -EDGE + 40, zt), (150, 0)), ("2 mm", (END - 42, -EDGE + 1, zt), (0, -110))])
    # the same pilot hole in a tall middle leg, on the top board: the bit goes down beside the web
    s1, d1, tip1 = pilot("b3", m0, 3, 0, "_m", 165)
    Q["piecetopw"] = H.edge_piece(P["board3"], m0, (230, 150))
    shot(Q, o("b3"), old="piecetopw leg3_fm", new=[("bit_m holder_m chuck_m", (0, 0, 0), (0, 0, 0), "none")], turn=FLIP, view=(-0.95, -1.25, 0.75), size=(1300, 1600), lsize=44,
         labels=[("tape, 24 mm from the point", tip1 - d1 * 24, (-420, 40)), ("the drill leans away from the leg", tip1 - d1 * 190, (-330, -160))])

    # --- the build, upside down --------------------------------------------------------------------
    def down(n, lift):
        """An arrow for each leg of a level, from the lifted leg to the board."""
        z = sum(H.LEVELS[n - 1])
        return [(tuple(H.at(k, z - lift + 6, (12, 12, 0) if k in H.CORNER else (0, 20, 0))), tuple(H.at(k, z - 2, (12, 12, 0) if k in H.CORNER else (0, 20, 0)))) for k in H.PLACE]
    Q["blanket"] = box(-END - 80, END + 80, -EDGE - 80, EDGE + 80, 605, 613)
    # the marks on the undersides: 552, 600 and 648 mm from the left end
    marks = {"board2": P["board3"].translate((0, 0, 355 - 590), inplace=False)}       # not drilled yet
    for i, x in enumerate((-48, 0, 48)):
        for s in (1, -1):
            marks["mark_%d%d" % (i, s)] = box(x - 1.5, x + 1.5, s * (EDGE - 22.5) - 22.5, s * (EDGE - 22.5) + 22.5, 354, 355)
    shot(marks, o("a1"), old="*", pale=False, turn=FLIP, view=WORK, size=(1600, 800), lsize=42,
         labels=[("underside, up: write 2", (-300, 0, 355), (0, 0)), ("rear edge", (420, EDGE, 362), (0, 85)), ("lines at 552, 600 and 648 mm", (0, EDGE - 30, 355), (-230, 130)),
                 ("the same at the front edge", (0, -EDGE + 30, 355), (60, -110))])
    shot(Q, o("b1"), old="blanket", new=[("board3", (0, 0, 110))], turn=FLIP, view=WORK, size=(1700, 900), lsize=42,
         labels=[("rear edge towards you", (0, EDGE, 490), (0, 90))])
    shot(Q, o("b2"), old="blanket board3", new=[(legs(3), (0, 0, 130), (0, 0, 0), "none")], arrows=down(3, 130), turn=FLIP, view=WORK, size=(1800, 1150), lsize=44,
         labels=[("rear left", (-H.X + 4, EDGE - 4, 250), (-60, -150)), ("rear right", (H.X - 4, EDGE - 4, 250), (110, -150)), ("middle", (0, EDGE - 4, 330), (-190, -60)),
                 ("pad towards you", (H.X - 17, EDGE, 427), (-250, 30))])
    # upwards on the page is down in the rack: a lifted screw moves against the way it goes in
    lifted = lambda n: [("lean%d_%s%d" % (n, k, i), tuple(FLIP[:3, :3] @ -H.lean_axis(k, *H.LEVELS[n - 1], i)[1] * 55), (0, 0, 0), "each") for k in H.PLACE for i in (0, 1)]
    shot(Q, o("b4"), old="blanket board3 " + legs(3), new=lifted(3), turn=FLIP, view=WORK, size=(1800, 1050))
    done = "blanket board3 lean3_* " + legs(3)
    for n, name in ((2, "c"), (1, "d")):
        shot(Q, o(name + "1"), old=done, new=[("board%d" % n, (0, 0, 90)), ("screw%d_*" % n, (0, 0, 165), (0, 0, 0), "each")], turn=FLIP, view=WORK, size=(1800, 1300))
        done += " board%d screw%d_*" % (n, n)
        shot(Q, o(name + "2"), old=done, new=[(legs(n), (0, 0, 120), (0, 0, 0), "none")], arrows=down(n, 120), turn=FLIP, view=WORK, size=(1800, 1450))
        done += " lean%d_* %s" % (n, legs(n))

    # --- stand it up and fix it to the wall ----------------------------------------------------------
    W = dict(P)
    W["wall"] = box(-END - 120, END + 120, EDGE, EDGE + 12, 0, 760)
    a = np.radians(125)                  # half turned about its long side, one person at each short end
    R = np.eye(4)
    R[:3, :3] = [[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]
    shot(P, o("e1"), old=rack, pale=False, turn=R, view=(0.4, -1.5, 0.45), size=(1700, 1100), lsize=44,
         labels=[("person 1 holds the boards here", (-END, 0, 362), (40, -300)), ("person 2 here", (END, 0, 362), (110, -230))])
    shot(W, o("e2"), old="wall", new=[(rack, (0, 0, 0), (0, -170, 0), "none")], view=(0.8, -1.3, 0.55), size=(1700, 1200), lsize=46,
         arrows=[((END + 30, 0, 60), (END + 30, EDGE - 10, 60)), ((END + 30, 0, 560), (END + 30, EDGE - 10, 560))], labels=[("pads to the wall", (END + 30, 90, 560), (110, -140))])
    hl, hr = H.wall_hole("bl"), H.wall_hole("br")
    shot(W, o("f1"), old="wall board1 board2 " + legs(1) + " " + legs(2), new=[("rear3_*", (0, 0, 0)), ("leg3_*", (0, 0, 0))], view=(0.25, -1.5, 0.6), size=(1800, 1100), lsize=48,
         labels=[("mark here", tuple(hl), (140, -190)), ("and here", tuple(hr), (-140, -190))])
    dy = np.array([0, 1.0, 0])
    # one corner cut through the wall hole, plain and with a skirting board
    z0, z1, ztop = hr[2] - 85, H.LEVELS[2][0] + H.TALL + 70, H.LEVELS[2][0] + H.TALL
    for name, extra in (("wall-cut", 0.0), ("wall-cut-spacer", 12.0)):
        V = {}
        pl = (hr[0], 0, 0)
        nrm = (1, 0, 0)
        V["rear"] = H.cut(H.cut(P["rear3_br"], pl, nrm), (0, 0, z0), (0, 0, 1))
        V["board_t"] = H.cut(H.corner_piece(P["board3"], "br", 105), pl, nrm)
        y0, x1 = EDGE + extra, END + 35
        bore = 4.2
        V["wall_a"], V["wall_b"] = box(hr[0], x1, y0, y0 + 62, z0, hr[2] - bore), box(hr[0], x1, y0, y0 + 62, hr[2] + bore, z1)
        V["wall_c"] = box(hr[0], x1, y0 + 42, y0 + 62, hr[2] - bore, hr[2] + bore)
        plug = [(2.2, 0), (4.1, 0), (4.1, 6), (3.6, 7), (4.1, 14), (3.6, 15), (4.1, 22), (3.6, 23), (4.1, 30), (3.0, 41), (2.2, 41)]
        V["plug"] = H.cut(H.revolve(plug + plug[:1], (hr[0], y0, hr[2]), dy), pl, nrm)
        V["washer"] = H.ring((hr[0], EDGE - 13.2, hr[2]), (hr[0], EDGE - 12, hr[2]), 7.5, 2.7)
        V["wallscrew"] = H.wallscrew((hr[0], EDGE - 13.2, hr[2]), dy, 50 + extra)
        labels = [("washer, 16 mm at most", (hr[0], EDGE - 12.6, hr[2] - 6), (250, 60)), ("12 mm of leg", (hr[0], EDGE - 7, hr[2] - 7), (180, 190)),
                  ("plug for your wall", (hr[0], y0 + 30, hr[2] - 4), (-170, 170))]
        if extra:
            V["spacer"] = H.cut(H.ring((hr[0], EDGE, hr[2]), (hr[0], EDGE + 12, hr[2]), 8, 2.6), pl, nrm)
            labels = [("spacer, as long as the skirting is thick", (hr[0], EDGE + 6, hr[2] + 6), (-60, -330)), ("the gap that a skirting board leaves", (hr[0], EDGE + 6, z0 + 25), (-230, 60))]
        else:
            labels.append(("the pad touches the wall", (hr[0], EDGE, hr[2] + 8), (-150, -230)))
        shot(V, o(name), old="rear board_t wall_* washer", pale=False, new=[("wallscrew plug spacer", (0, 0, 0))], view=(-1.5, -0.25, 0.22), size=(1300, 1200), labels=labels, lsize=38)
        if not extra:                      # the hole in the wall and its plug, before the rack comes back
            lift = {k: V[k] for k in ("wall_a", "wall_b", "wall_c", "plug")}
            shot(lift, o("f2"), old="wall_*", pale=False, new=[("plug", (0, -75, 0))], view=(-1.5, -0.75, 0.35), size=(1100, 1000), lsize=42,
                 labels=[("push it in flush", (hr[0], y0 - 55, hr[2] - 4), (40, 150))])
