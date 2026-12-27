"""The manual's pictures. The rack is built upside down, so most of them turn it over: FLIP puts the top board on the
floor with its rear edge towards the reader, which keeps left on the left."""
import os

import numpy as np

import hardware as H
from kit_hardware import box, cyl
from scene import shot

FLIP = np.diag([1.0, -1.0, -1.0, 1.0])
FRONT = (0.75, -1.5, 0.62)               # upright, from the front
WORK = (0.55, -1.35, 0.85)               # upside down, from the rear edge
UP = np.array([0, 0, 1.0])


def render(P, out, root):
    o = lambda n: os.path.join(out, n + ".png")
    legs = lambda n: "leg%d_* rear%d_*" % (n, n)
    rack = "board? " + " ".join(legs(n) for n in (1, 2, 3, 4))
    Q = dict(P)
    # --- the finished rack, exploded, and the other sizes -------------------------------------
    shot(P, o("hero"), old=rack, pale=False, view=FRONT, size=(1500, 1500))
    gap = 95
    up = lambda k: (0, 0, k * gap)
    shot(P, o("map"), view=FRONT, size=(1500, 2000), lsize=34,
         new=[("leg1_*", (0, 0, 0), up(0)), ("board1", (0, 0, 0), up(1)), ("leg2_*", (0, 0, 0), up(2)), ("board2", (0, 0, 0), up(3)),
              ("leg3_*", (0, 0, 0), up(4)), ("board3", (0, 0, 0), up(5)), (legs(4), (0, 0, 0), up(6)), ("board4", (0, 0, 0), up(7))],
         labels=[(t, (302, -150, z + k * gap), (190, 0)) for t, z, k in (
             ("4 short legs", 60, 0), ("board 1, the lowest", 127, 1), ("4 tall legs", 245, 2), ("board 2", 362, 3), ("4 tall legs", 480, 4),
             ("board 3", 597, 5), ("2 short + 2 rear legs", 665, 6), ("top board", 732, 7))])
    x, names, labs = 0, [], []
    S, T = H.SHORT, H.TALL
    for count, hs in ((1, [S]), (2, [T, T]), (4, [S, T, T, S]), (5, [S, T, T, T, S]), (7, [T, T, T, T, S, S, S])):
        z = 0
        for i, h in enumerate(hs):
            for c in H.CORNER:
                k = "leg_n%d_%d_%s" % (count, i, c)
                Q[k] = P["legshort" if h == S else "legtall"].transform(H.frame(c, z), inplace=False).translate((x, 0, 0), inplace=False)
            k = "board_n%d_%d" % (count, i)
            Q[k] = P["board_part"].translate((x, 0, z + h), inplace=False)
            z += h + H.BOARD
        labs.append(("%d board%s, %.2f m" % (count, "" if count == 1 else "s", z / 1000 + 1e-6), (x, 0, z), (0, -70)))
        x += 800
    shot(Q, o("counts"), old="leg_n* board_n*", pale=False, view=(0.35, -1.5, 0.35), size=(2400, 1150), labels=labs, lsize=40)

    # --- parts ----------------------------------------------------------------------------------
    IN = (0.9, 1.0, 0.55)                # a leg seen from the inside of the shelf
    shot(P, o("part-short"), old="legshort", pale=False, view=IN, size=(600, 700))
    shot(P, o("part-tall"), old="legtall", pale=False, view=IN, size=(600, 900))
    shot(P, o("part-rear-left"), old="rear4_bl", pale=False, view=(-0.35, 1.4, 0.5), size=(600, 700))
    shot(P, o("part-rear-right"), old="rear4_br", pale=False, view=(0.35, 1.4, 0.5), size=(600, 700))
    shot(P, o("part-guide"), old="guide_part", pale=False, view=(0.9, 1.1, 1.0), size=(700, 600))
    shot(P, o("part-spacer"), old="spacer_part", pale=False, view=(1, -1.2, 0.9), size=(500, 450))
    shot(P, o("part-screw"), old="screw_part", pale=False, view=(0.2, -1, 0.35), size=(700, 350))
    shot(P, o("part-washer"), old="washer_part", pale=False, view=(0.3, -1, 1.1), size=(500, 420))
    shot(P, o("part-wallscrew"), old="wallscrew_part", pale=False, view=(0.2, -1, 0.35), size=(700, 350))
    shot(P, o("part-plug"), old="plug_part", pale=False, view=(0.2, -1, 0.35), size=(700, 350))
    shot(P, o("part-board"), old="board_part", pale=False, view=FRONT, size=(700, 500))
    Q.update(("bit4_" + k, m) for k, m in H.drill((0, 0, 0), (1, 0, 0), 4.0, 60, 0, 60).items())
    Q.update(("bit25_" + k, m) for k, m in H.drill((0, 0, 0), (1, 0, 0), 2.5, 135).items())
    Q["bit4"], Q["bit25"], Q["holder25"] = Q["bit4_bit"], Q["bit25_bit"], Q["bit25_holder"]
    shot(Q, o("part-bit4"), old="bit4", pale=False, view=(0.2, -1, 0.35), size=(700, 250))
    shot(Q, o("part-longbit"), old="bit25 holder25", pale=False, view=(0.2, -1, 0.35), size=(800, 250))

    # --- the wood shop: one board with its sizes, and a sheet cut into 24 ----------------------------
    shot(P, o("board"), old="board4", pale=False, view=(0.45, -1.3, 0.9), size=(1500, 800),
         labels=[("600 mm", (60, -150, 725), (0, 85)), ("300 mm", (300, 0, 732), (120, 40)), ("15 mm thick, banding on all four edges", (-300, 60, 740), (120, -130))])
    n = 0
    Q["scrapsheet"] = box(0, 2440, 0, 1830, -18, -3)
    for i in range(4):
        for j in range(6):
            n += 1
            Q["boardcut%02d" % n] = box(12 + i * 606, 12 + i * 606 + 600, 7 + j * 304, 7 + j * 304 + 300, 0, 15)
    shot(Q, o("sheet"), old="scrapsheet boardcut*", pale=False, view=(0, -0.35, 1), size=(1700, 1250), lsize=40,
         labels=[("sheet: 2440 mm", (1220, 0, 0), (0, 80)), ("1830 mm", (2440, 915, 0), (130, 0)), ("24 boards of 600 x 300", (1218, 915, 15), (0, 0))])

    # --- the print plates, from the .3mf files themselves ----------------------------------------------
    for k in (1, 2):
        pl = H.plate_from_3mf(os.path.join(root, "3mf", "rack_4_boards_plate_%d.3mf" % k))
        pl["blanketbed"] = box(0, 220, 0, 220, -4, 0)
        shot(pl, o("plate%d" % k), old="*", pale=False, view=(0.5, -1.2, 1.0), size=(1100, 950))

    # --- which end is which -------------------------------------------------------------------------
    shot(P, o("leg-foot"), old="legshort", pale=False, view=(0.8, 1.0, -0.9), size=(900, 1000), lsize=46,
         labels=[("foot: three straight holes", (9, 40, 0), (-40, 210))])
    shot(P, o("leg-top"), old="legshort", pale=False, view=(0.8, 1.0, 0.9), size=(900, 1000), lsize=46,
         labels=[("top: two leaning holes", (54, 9, 120), (-120, -130))])
    shot(P, o("leg-rear"), old="rear4_br", pale=False, view=(0.55, 1.4, 0.35), size=(900, 1000), lsize=46,
         labels=[("pad and wall hole", (281, 150, 692), (-200, -150))])

    # --- one corner, large -----------------------------------------------------------------------
    # corner fr, turned over: it stands at the back right, and the reader looks at the inside of the leg.
    c = "fr"
    TW = (-0.75, -1.25, 0.95)
    for n in (3, 4):
        Q["piece%d" % n] = H.corner_piece(P["board%d" % n], c)
    z3, z4 = H.LEVELS[2][0], H.LEVELS[3][0]                      # feet of the third and the fourth level
    g = H.frame(c, 0).copy()                                       # the guide sits on the board's corner, 2 mm further out than the leg
    off = H.way(c, (-2, -2, 0))
    face = z4 - H.BOARD                                            # underside of board 3: up, once it is turned over
    G = H.frame(c, face)
    G[:3, 3] += off
    flipz = np.diag([1.0, 1.0, -1.0, 1.0])
    # plate on the underside, fences reaching down the board's edges: in upright coordinates the plate hangs below
    lift10 = np.eye(4)
    lift10[2, 3] = -10
    Q["guide_on"] = P["guide_local"].transform(G @ lift10, inplace=False)
    Q["scrap_under"] = box(140, 325, -175, 10, z4, z4 + 18)
    hole = [H.at(c, 0, (x, y, 0)) for x, y in H.FOOT]
    for i, h in enumerate(hole):
        for k, m in H.drill((h[0], h[1], z4 + 6), (0, 0, -1), 4.0, 50, 0, 50).items():
            Q["%s_a%d" % (k, i)] = m
    shot(Q, o("a2"), old="scrap_under", pale=False, new=[("piece3", (0, 0, 0)), ("guide_on", (0, 0, 60))], turn=FLIP, view=TW, size=(1300, 1100), lsize=42,
         labels=[("the fences go over the edges", G[:3, :3] @ np.array([58, -6, 0]) + G[:3, 3] + [0, 0, -52], (-330, -210)), ("scrap board underneath", (200, 10, z4 + 9), (-120, 90))])
    shot(Q, o("a2-on"), old="scrap_under", pale=False, new=[("piece3 guide_on", (0, 0, 0)), ("bit_a1 chuck_a1", (0, 0, 0), (0, 0, 0), "none")], turn=FLIP, view=TW, size=(1300, 1300), lsize=42,
         labels=[("4 mm bit, straight down", (hole[1][0], hole[1][1], face - 25), (-270, -40)), ("both fences tight on the edges", G[:3, :3] @ np.array([-6, 58, 0]) + G[:3, 3] + [0, 0, 6], (-250, 150))])
    # countersink: a cut through two of the holes, with a screw sitting flush
    cy = hole[0]
    keep = (1, 0, 0)                                               # plane x = const runs through holes 0 and 1 (they share it)
    wood = H.cut(Q["piece3"], (hole[0][0], 0, 0), keep)
    for i in (0, 1):
        wood = H.cut(H.corner_piece(P["board3"], c), (hole[0][0], 0, 0), keep) if wood.n_cells == 0 else wood
    Q["piececut"] = wood
    Q["screw_flush"] = H.foot_screw(c, z4, 0)
    Q["screw_proud"] = H.foot_screw(c, z4, 1).translate((0, 0, -3.2), inplace=False)
    shot(Q, o("a3"), old="piececut", pale=False, new=[("screw_flush", (0, 0, 0)), ("screw_proud", (0, 0, 0))], turn=FLIP, view=(-1.4, -0.35, 0.55), size=(1500, 800),
         labels=[("right: flush", hole[0] + [0, 0, face - hole[0][2]], (-160, -130)), ("wrong: it stands up", hole[1] + [0, 0, face - 3.2 - hole[1][2]], (260, -130))])

    # fit test: the straight screws, and what they look like inside
    leg4 = "leg4_" + c
    sc = "screw3_%s?" % c
    shot(Q, o("t3"), old=leg4, new=[("piece3", (0, 0, 45)), (sc, (0, 0, 95), (0, 0, 0), "each")], turn=FLIP, view=TW, size=(1300, 1400))
    P3 = {k: H.cut(Q[k], (hole[0][0], 0, 0), keep) for k in ("piece3", leg4)}
    P3.update({k: Q[k] for k in ("screw3_%s0" % c, "screw3_%s1" % c)})
    low = H.cut(P3[leg4], (0, 0, z4 + 40), (0, 0, -1))
    P3[leg4] = low
    shot(P3, o("t3-cut"), old="piece3 " + leg4, pale=False, new=[("screw3_*", (0, 0, 0))], turn=FLIP, view=(-1.5, -0.25, 0.35), size=(1300, 900),
         labels=[("4 mm hole in the board", hole[1] + [0, 0, face + 9 - hole[1][2]], (230, -170)), ("10 mm of screw in the foot", hole[1] + [0, 0, z4 + 6 - hole[1][2]], (330, 170))])
    # the leaning screws: pilot with a long bit, the screws, and a cut
    ln = "lean4_%s?" % c
    s0, d0 = H.lean_axis(c, z4, H.SHORT, 0)
    tip = s0 + d0 * (H.SEAT / np.cos(H.LEAN) + 11.8)
    for k, m in H.drill(tip, -d0, 2.5, 140).items():
        Q[k + "_p"] = m
    shot(Q, o("t4-pilot"), old="piece4 " + leg4, new=[("bit_p holder_p chuck_p", (0, 0, 0), (0, 0, 0), "none")], turn=FLIP, view=TW, size=(1300, 1700), lsize=44,
         labels=[("the drill stays outside the leg", tip - d0 * 150, (-260, 0)), ("long bit or bit holder", tip - d0 * 80, (-260, 40))])
    shot(Q, o("t4"), old="piece4 " + leg4, new=[(ln, tuple(np.array(FLIP[:3, :3] @ -d0) * 45), (0, 0, 0), "each")], turn=FLIP, view=TW, size=(1300, 1200))
    # straight down on the corner: the 2 mm
    Q["piecegap"] = H.corner_piece(P["board4"], c, 84)
    shot(Q, o("gap"), old="piecegap", pale=False, new=[(leg4, (0, 0, 0))], turn=FLIP, view=(0, 0, 1), up=(0, 1, 0), size=(1000, 1000), lsize=40,
         labels=[("2 mm", (299, -110, z4 + 120), (150, 0)), ("2 mm", (258, -149, z4 + 120), (0, -110))])
    # cut at the leaning screw on the x wing: local x = 54
    q = H.at(c, z4, (54, 0, 0))
    ax = H.way(c, (-1, 0, 0))
    P4 = {k: H.cut(Q[k], tuple(q), tuple(ax)) for k in ("piece4", leg4)}
    P4[leg4] = H.cut(P4[leg4], (0, 0, z4 + 78), (0, 0, 1))
    P4["lean"] = Q["lean4_%s0" % c]
    side = tuple(-ax)
    vw = np.array(FLIP[:3, :3] @ np.array(side)) * 1.5 + np.array([0.0, 0, 0.3])
    shot(P4, o("t4-cut"), old="piece4 " + leg4, pale=False, new=[("lean", (0, 0, 0))], turn=FLIP, view=tuple(vw + np.array([-0.25, 0, 0])), size=(1300, 900),
         labels=[("board, 15 mm", H.at(c, z4 + 120 + 7, (54, 95, 0)), (-60, 130)), ("12 mm into the board, no more", tuple(s0 + d0 * 23), (-150, 150))])

    # --- the build, upside down --------------------------------------------------------------------
    def down(n, lift):
        """An arrow for each leg of a level, from the lifted leg to the board."""
        z = sum(H.LEVELS[n - 1])
        return [(tuple(H.at(k, z - lift + 6, (12, 12, 0))), tuple(H.at(k, z - 2, (12, 12, 0)))) for k in H.CORNER]
    Q["blanket"] = box(-380, 380, -230, 230, 740, 748)
    shot(Q, o("a1"), old="board3", pale=False, turn=FLIP, view=WORK, size=(1400, 850),
         labels=[("underside, up: write 3", (0, 0, 590), (0, 0)), ("rear edge", (60, 150, 597), (0, 85))])
    shot(Q, o("b1"), old="blanket", new=[("board4", (0, 0, 110))], turn=FLIP, view=WORK, size=(1500, 950),
         labels=[("rear edge towards you", (0, 150, 625), (0, 90))])
    shot(Q, o("b2"), old="blanket board4", new=[(legs(4), (0, 0, 130), (0, 0, 0), "none")], arrows=down(4, 130), turn=FLIP, view=WORK, size=(1500, 1150),
         labels=[("rear left", (-296, 146, 500), (-120, -70)), ("rear right", (296, 146, 500), (150, -70)), ("pad towards you", (281, 152, 562), (-230, 20))])
    lifted = lambda n: [("lean%d_%s%d" % (n, k, i), tuple(FLIP[:3, :3] @ -H.lean_axis(k, *H.LEVELS[n - 1], i)[1] * 55), (0, 0, 0), "each") for k in H.CORNER for i in (0, 1)]
    shot(Q, o("b4"), old="blanket board4 " + legs(4), new=lifted(4), turn=FLIP, view=WORK, size=(1500, 1000))
    done = "blanket board4 lean4_* " + legs(4)
    prev = {3: 4, 2: 3, 1: 2}
    for n, name in ((3, "c"), (2, "d"), (1, "e")):
        shot(Q, o(name + "1"), old=done, new=[("board%d" % n, (0, 0, 70)), ("screw%d_*" % n, (0, 0, 135), (0, 0, 0), "each")], turn=FLIP, view=WORK, size=(1500, 1500))
        done += " board%d screw%d_*" % (n, n)
        shot(Q, o(name + "2"), old=done, new=[(legs(n), (0, 0, 110), (0, 0, 0), "none")], arrows=down(n, 110), turn=FLIP, view=WORK, size=(1500, 1500 + 150 * (3 - n)))
        done += " lean%d_* %s" % (n, legs(n))

    # --- stand it up and fix it to the wall ----------------------------------------------------------
    W = dict(P)
    W["wall"] = box(-420, 420, 150, 162, 0, 860)
    a = np.radians(125)                  # half turned about its long side, one person at each short end
    R = np.eye(4)
    R[:3, :3] = [[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]
    shot(P, o("f1"), old=rack, pale=False, turn=R, view=(0.5, -1.5, 0.45), size=(1500, 1200),
         labels=[("person 1 holds the boards here", (-300, 0, 362), (-60, -260)), ("person 2 here", (300, 0, 362), (150, -190))])
    shot(W, o("f2"), old="wall", new=[(rack, (0, 0, 0), (0, -150, 0), "none")], view=(1.0, -1.2, 0.5), size=(1400, 1500), lsize=44,
         arrows=[((330, -60, 60), (330, 140, 60)), ((330, -60, 690), (330, 140, 690))], labels=[("pads to the wall", (330, 60, 690), (120, -120))])
    hl, hr = H.wall_hole("bl"), H.wall_hole("br")
    shot(W, o("g1"), old="wall board1 board2 board3 " + " ".join(legs(n) for n in (1, 2, 3)), new=[("rear4_*", (0, 0, 0)), ("leg4_*", (0, 0, 0))], view=(0.35, -1.5, 0.55), size=(1500, 1500), lsize=48,
         labels=[("mark here", tuple(hl), (-150, -190)), ("and here", tuple(hr), (120, -190))])
    dy = np.array([0, 1.0, 0])
    W["plug_l"] = H.revolve([(0, 0), (4, 0), (4, 6), (3.6, 7), (4.1, 14), (3.6, 15), (4.1, 22), (3.6, 23), (4.1, 30), (2.6, 40), (0, 40)], (hl[0], 151, hl[2]), dy)
    W["screwless"] = W["plug_l"]
    # one corner cut through the wall hole, plain and with a skirting board
    for name, extra in (("wall-cut", 0.0), ("wall-cut-spacer", 12.0)):
        V = {}
        pl = (hr[0], 0, 0)
        nrm = (1, 0, 0)
        leg = H.cut(P["rear4_br"], pl, nrm)
        V["rear"] = leg
        V["board_t"] = H.cut(H.corner_piece(P["board4"], "br", 105), pl, nrm)
        V["board_b"] = H.cut(H.corner_piece(P["board3"], "br", 105), pl, nrm)
        y0 = 150 + extra
        wallbox = box(hr[0], 335, y0, y0 + 62, 575, 790)
        bore = cyl((hr[0], y0 - 1, hr[2]), (hr[0], y0 + 45, hr[2]), 8.4)
        V["wall_a"], V["wall_b"] = box(hr[0], 335, y0, y0 + 62, 575, hr[2] - 4.2), box(hr[0], 335, y0, y0 + 62, hr[2] + 4.2, 790)
        V["wall_c"] = box(hr[0], 335, y0 + 42, y0 + 62, hr[2] - 4.2, hr[2] + 4.2)
        plug = [(2.2, 0), (4.1, 0), (4.1, 6), (3.6, 7), (4.1, 14), (3.6, 15), (4.1, 22), (3.6, 23), (4.1, 30), (3.0, 41), (2.2, 41)]
        V["plug"] = H.cut(H.revolve(plug + plug[:1], (hr[0], y0, hr[2]), dy), pl, nrm)
        V["washer"] = H.ring((hr[0], 136.8, hr[2]), (hr[0], 138, hr[2]), 7.5, 2.7)
        V["wallscrew"] = H.wallscrew((hr[0], 136.8, hr[2]), dy, 50 + extra)
        labels = [("washer, 16 mm at most", (hr[0], 137.4, hr[2] - 6), (250, 60)), ("12 mm of leg", (hr[0], 143, hr[2] - 7), (180, 190)),
                  ("plug for your wall", (hr[0], y0 + 30, hr[2] - 4), (-170, 170))]
        if extra:
            V["spacer"] = H.cut(H.ring((hr[0], 150, hr[2]), (hr[0], 162, hr[2]), 8, 2.6), pl, nrm)
            V["skirting"] = box(hr[0], 335, 150, 162, 575, 612)
            labels = [("spacer, as long as the skirting is thick", (hr[0], 156, hr[2] + 6), (-60, -330)), ("skirting board", (hr[0], 156, 596), (-230, 60))]
        else:
            labels.append(("the pad touches the wall", (hr[0], 150, hr[2] + 8), (-150, -230)))
        shot(V, o(name), old="rear board_t board_b wall_* washer skirting", pale=False, new=[("wallscrew plug spacer", (0, 0, 0))], view=(-1.5, -0.25, 0.22), size=(1300, 1200), labels=labels, lsize=38)
        if not extra:                      # the hole in the wall and its plug, before the rack comes back
            lift = {k: V[k] for k in ("wall_a", "wall_b", "wall_c", "plug")}
            shot(lift, o("g2"), old="wall_*", pale=False, new=[("plug", (0, -75, 0))], view=(-1.5, -0.75, 0.35), size=(1100, 1000), lsize=42,
                 labels=[("push it in flush", (hr[0], y0 - 55, hr[2] - 4), (40, 150))])
