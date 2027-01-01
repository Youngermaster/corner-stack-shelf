"""The manual's text, as a list of blocks (build_docs.py lists the block types). Numbers come from ../../../README.md, the
CAD and ../../../topology-optimisation/; hours and grams are a slicer's estimate and are labelled so."""

CATALOG = {
    "board": ("board, 1200 x 400 x 15 mm", "part-board"),
    "short": ("short corner leg, 120 mm", "part-short"),
    "tall": ("tall corner leg, 220 mm", "part-tall"),
    "mshort": ("short middle leg, 120 mm", "part-middle-short"),
    "mtall": ("tall middle leg, 220 mm", "part-middle-tall"),
    "rl": ("rear leg, left, 220 mm", "part-rear-left"),
    "rr": ("rear leg, right, 220 mm", "part-rear-right"),
    "guide": ("corner drill guide", "part-guide"),
    "guidem": ("middle drill guide", "part-guide-middle"),
    "spacer": ("wall spacer", "part-spacer"),
    "screw": ("drywall screw, 3.5 x 25 mm", "part-screw"),
    "wallscrew": ("wall screw, 4.5 or 5 mm", "part-wallscrew"),
    "washer": ("washer, 16 mm at most", "part-washer"),
    "plug": ("plug or anchor for your wall", "part-plug"),
    "bit4": ("4 mm bit", "part-bit4"),
    "longbit": ("2.5 mm bit in a long holder", "part-longbit"),
}

BLOCKS = [
    ("h", "Read this first"),
    ("warn", "**Nobody has printed or loaded this shelf yet.** It was designed and checked on the computer. Do the fit test before "
             "you print the other seventeen legs, load the finished rack little by little, and have someone qualified check it "
             "before you rely on it."),
    ("table", ["Limit", "With PETG legs"], [
        ["Each board, weight spread out", "**15 kg**"],
        ["One thing on a spot of 300 x 300 mm, between the legs", "10 kg"],
        ["The whole rack, boards included", "60 kg: three boards of 5 kg and 15 kg on each"],
        ["Room temperature, all year", "up to 35 °C"],
    ]),
    ("p", "**Use PETG.** PLA slowly gives way in the heat and carries much less."),
    ("p", "**It is not a step.** Don't stand, sit or climb on it, whatever its height. And keep vacuum cleaners and chairs off the legs: a hard knock, about 28 kg of force, "
          "can snap a tall one."),
    ("p", "**It must be fixed to the wall.** A free-standing rack can tip with a light pull at the top."),
    ("p", "**Heavy things go at the bottom.** Keep the rack away from heaters, hot equipment and direct sun."),
    ("p", "**While you work:** wear eye protection and a dust mask when you drill the boards. Before you drill the wall, make "
          "sure there is no pipe or cable behind the marks."),

    ("p", "**What has been checked**, all of it by calculation, with two different programs. The table has the lower result of the two, for **80 kg** in all and 0.2 mm layers. "
          "The target was a factor of 2.5."),
    ("table", ["Check, PETG at 35 °C", "Factor"], [
        ["Corner leg after 10 years: tall / short", "3.1 / 3.0"], ["Middle leg after 10 years: tall / short", "3.4 / 2.6"],
        ["8 kg kick at mid height of a tall leg", "3.8"], ["One wall screw takes a 22 kg pull (target 2)", "4.8"],
    ]),
    ("p", "**A 0.6 mm nozzle prints thicker layers, and they may bond less well.** That is why the limit above is 60 kg and not 80, and why the short legs are printed solid. "
          "If the bond is as poor as feared, the lowest 10-year factor at 60 kg is still 2.9, and the kick passes only just, with 2.5."),
    ("table", ["A board with", "Sags, new", "Sags, after years"], [
        ["15 kg spread out", "0.5 mm", "about 2 mm"], ["10 kg on 300 x 300 mm, between the legs", "1 mm", "about 4 mm"],
        ["15 kg spread out, **without the middle legs**", "about 10 mm", "20 to 50 mm"],
    ]),
    ("p", "The ten-year figures are extrapolated from short tests, and boards and filaments vary. **Not checked:** drops, damp, bad layer bonding, how the "
          "screws hold in your board, and the wall itself. The [README](../../README.md) and "
          "[`topology-optimisation/`](../../topology-optimisation/) have the details."),

    ("h", "How it goes together"),
    ("img", "map", 0.72),
    ("p", "Three boards, three levels of six legs: one in each corner and one in the middle of each long side. The boards are counted from the "
          "floor: board 1 is the lowest, and board 3, the top, is the only one without holes. The two rear corner legs of the top level have a pad and a "
          "hole for the wall screw. The rack is 605 mm high."),
    ("p", "**The middle legs are not optional.** They carry more than half of the weight, and without them the boards would sag by centimetres."),
    ("p", "The rack is built **upside down**, from the top board to the floor. Each new "
          "set of legs covers the screws you have just driven, so none of them show in the end."),
    ("table", ["Part", "What you do", "Screws"], [
        ["T", "Fit test with one leg, before you print the rest", "5, used again later"],
        ["A", "Drill two boards", "none"],
        ["B", "Top board and its six legs", "12"],
        ["C, D", "Boards 2 and 1, each with its six legs", "30 each"],
        ["E", "Turn it over with two people", "none"],
        ["F", "Fix it to the wall", "2 wall screws"],
    ]),
    ("p", "In most pictures the **coloured** parts are the ones you add in that step, and **pale** parts are already there. A blue "
          "arrow shows the way a part goes on. The screws are drawn **green** so that you can see them."),

    ("h", "The boards"),
    ("img", "board", 0.56),
    ("p", "**Three boards of 1200 x 400 x 15 mm** (120 x 40 x 1.5 cm), melamine-faced particleboard (MDP). Look at them before you print:"),
    ("table", ["Check", "Why"], [
        ["Put the three on top of each other: the edges line up within half a millimetre", "The screws have a quarter of a millimetre to spare on each side of their holes"],
        ["The corners are square", "The drill guide sits on two edges at once"],
        ["The thickness is 15 mm, never less", "The leaning screws end 2.5 mm under the face of the board"],
        ["All four edges have banding", "Bare particleboard drinks water and swells. A shop can add it, or you iron it on"],
    ]),
    ("p", "**One board a little longer or wider than the others?** Keep it for the top: nothing has to line up above it."),
    ("img", "holes", 0.80),
    ("p", "Boards 1 and 2 get 18 holes each, all drilled with the two printed guides. This is the underside."),
    ("note", "**En español:** 3 tableros de MDP melamínico de 120 x 40 x 1,5 cm, todos iguales y a escuadra, con canto en los cuatro lados. "
             "Si puedes, consigue también un retal del mismo grosor, de 15 x 15 cm o más, para la prueba y para poner debajo al taladrar."),

    ("h", "Parts and tools"),
    ("parts", [(3, "board"), (4, "short"), (6, "tall"), (2, "mshort"), (4, "mtall"), (1, "rl"), (1, "rr"), (1, "guide"), (1, "guidem"),
               (72, "screw"), (2, "wallscrew"), (2, "washer"), (2, "plug")]),
    ("p", "**Buy**"),
    ("table", ["Thing", "How many", "Notes"], [
        ["Drywall screws, 3.5 x 25 mm (6 x 1 in)", "72, so a box of 100", "Countersunk head. No longer than 25 mm: the leaning ones would come out of the board"],
        ["Wall screws, 4.5 or 5 mm", "2", "Length: 12 mm of leg, plus what the plug asks for, plus the spacer if you need one"],
        ["Washers for them", "2", "16 mm across at most, or they don't fit on the leg"],
        ["Fixings for your wall", "2", "See part F: brick, concrete and plasterboard need different ones"],
        ["PETG", "2.14 kg", "Two 1 kg spools give all but the last print, see [Print](#print)"],
    ]),
    ("page",),
    ("p", "**Tools**"),
    ("table", ["Tool", "For"], [
        ["Cordless drill with a clutch", "Everything. Low speed for the screws"],
        ["4 mm bit", "The 36 holes in the boards"],
        ["2.5 mm bit **in a long holder** (100 to 150 mm)", "Pilot holes through the leaning holes"],
        ["PH2 bit, **100 to 150 mm long**, or a long screwdriver", "The leaning screws and the wall screws"],
        ["Countersink bit, or a 9 or 10 mm bit turned by hand", "Room for the screw heads"],
        ["Tape measure, square and a sharp pencil", "The middle of the boards"],
        ["Masonry bit for your plug, tape, blanket, level", "The wall, the depth mark, and a clean floor to build on"],
    ]),
    ("note", "**Why the long bits:** the screws under a board go in along the leg. A short leg leaves a passage about 29 mm wide, and "
             "a drill is wider than that, so the drill has to stay beyond the foot, 11 cm away from the screw head. A tall leg has more room, "
             "but beside the web of a tall **middle** leg there are only 28 mm from the bit to the leg: with a fat drill, use the long screwdriver there."),

    ("h", "Print"),
    ("imgs", [("plate00", "00: fit test"), ("plate01", "01: 3 short corner"), ("plate02", "02: 2 short middle, guide")], 3),
    ("imgs", [("plate03", "03: 2 tall corner"), ("plate04", "04: 2 rear"), ("plate05", "05: 2 tall middle")], 3),
    ("table", ["File", "Print it", "On the bed", "Each time"], [
        ["00, fit test", "once, **first**", "1 short corner leg, corner guide", "3.2 h, 129 g"],
        ["01", "once", "3 short corner legs", "6.8 h, 293 g"],
        ["02", "once", "2 short middle legs, middle guide", "5.9 h, 258 g"],
        ["03", "**3 times**", "2 tall corner legs", "6.0 h, 230 g"],
        ["04", "once", "rear left, rear right", "6.1 h, 234 g"],
        ["05", "**twice**", "2 tall middle legs", "6.8 h, 268 g"],
    ]),
    ("p", "The files are in [`print/3mf/`](../../print/3mf/), and their names start with these numbers. Nine prints, about **54 hours and 2.14 kg** in all, by OrcaSlicer's estimate for an Ender-3 V3 KE with a **0.6 mm nozzle**, 0.3 mm layers, "
          "**4 walls, 60 % infill** (short legs: **100 %**) and Rapid PETG. No supports. The files hold these settings; [`print/README.md`](../../print/README.md) explains them, "
          "the change of nozzle and the calibration. Nobody has printed them yet."),
    ("p", "**2 kg is not quite enough.** Two 1 kg spools give everything but the last print: two tall middle legs, 268 g. A PETG of another brand will do for them, after a fit test "
          "with it. [`print/README.md`](../../print/README.md) says which files go on which spool."),
    ("p", "**With a 0.4 mm nozzle** use **5 walls, 60 % infill** and 0.2 mm layers: about 101 hours, or 84 with the faster settings in `print/`. "
          "For another printer or slicer, the same parts are in [`stl/`](../../stl/), already standing on the foot. The guides need 4 walls and 30 %."),
    ("p", "**Do the [fit test](#t--fit-test-one-leg-one-corner) with the first leg.** It is one of the eighteen, so nothing is wasted when it passes. "
          "**The test only counts for the filament, nozzle and settings you used:** print the other seventeen the same way, or test again."),
    ("table", ["Before a leg goes on the rack", "Look at this"], [
        ["Walls and infill", "In the slicer's preview. 0.6 mm nozzle: 4 walls, 60 %, and 100 % in the short legs. 0.4 mm nozzle: 5 walls, 60 %. The strength depends on them"],
        ["Layers", "No splits or gaps, above all just over the foot and just under the top"],
        ["Holes", "Clear of strings. A screw starts in each foot hole with a turn or two by hand"],
        ["Foot and top", "Flat: the leg stands on a table without rocking, either way up"],
    ]),
    ("p", "**Which end is which.** Both ends look alike, so turn the leg over and count the holes. The middle legs are the same: three straight holes in the "
          "foot, two leaning ones in the top. “Left” and “right” are as you face the front of the finished shelf."),
    ("imgs", [("leg-foot", "foot: three straight holes"), ("leg-top", "top: two leaning holes"), ("leg-rear", "rear leg: pad and wall hole")], 3),

    ("h", "T  Fit test: one leg, one corner"),
    ("p", "One short corner leg, the corner guide and a scrap of 15 mm board with a square corner. **No scrap?** Use a corner of board 1, its underside up: "
          "the holes are the ones it needs. In T2, rest the far end of the board on something 12 cm high."),
    ("step", "T1", "Drill three holes", "", [(1, "guide"), (1, "bit4")], "a2-on",
     "Push the guide onto the square corner until both fences touch the edges. Drill the three holes straight through, into scrap. "
     "Then widen the mouths on the side the bit went in.", 6.6),
    ("step", "T2", "Screw the foot on", "", [(1, "short"), (3, "screw")], "t2",
     "Stand the leg on its top, so that the foot with its three holes looks up. Lay the board on it with the widened mouths up and drive three screws. "
     "Stop when they are snug. The heads end flush.", 7.4),
    ("img", "t2-cut", 0.56),
    ("step", "T3", "Fasten the top", "", [(2, "screw"), (1, "longbit")], "t3-pilot",
     "Take the board off again. Stand the leg on the board, 2 mm in from both edges, with the leaning holes against it. Drill two pilots, **12 mm into the board at most**, "
     "and drive two screws.", 7.6),
    ("table", ["What you see", "What it means"], [
        ["All five screws pull tight, nothing cracks, the other face of the board is clean", "Take the leg off, keep the screws, and print the rest"],
        ["A screw turns without biting", "Measure it: it should be 3.5 mm. Check the number of walls in the slicer"],
        ["The plastic splits around a screw", "Stop here. Check the walls, the infill and how well the layers stick, and print the leg again"],
        ["A point comes through the board", "The screw is longer than 25 mm, or the board is thinner than 15 mm"],
        ["The three holes don't meet the foot", "The guide was not tight against both edges, or the leg was scaled in the slicer"],
    ]),

    ("h", "A  Drill the boards"),
    ("p", "Boards 1 and 2 get three holes in each corner and three in the middle of each long edge: 36 in all. **The top board gets none**, only pencil lines. "
          "Keep the best board for the top."),
    ("step", "A1", "Mark the undersides", "x 3", [(3, "board")], "a1",
     "Choose the nicer face for the top. On the other one, the underside, write the board's number and mark the rear edge. With the rear edge towards you, measure from the "
     "**left** end and draw lines at 552, 600 and 648 mm, on both long edges. The top board needs only 552 and 648.", 5.6),
    ("note", "**The three boards must agree with each other.** So always measure from the left end, with the rear edge towards you. Or put the boards on top of each "
             "other, edges flush, and carry the lines over all three with a square."),
    ("step", "A2", "Drill the corners", "x 8", [(1, "guide"), (1, "bit4")], "a2",
     "Put scrap underneath, so that the melamine doesn't chip. Push the guide on until both fences touch, hold it there, and drill all three holes. "
     "Check the fences again before each hole.", 6.6),
    ("step", "A3", "Drill the middles", "x 4", [(1, "guidem"), (1, "bit4")], "a3",
     "The other guide has one fence and a notch at each end. Fence tight on the long edge, both notches on the line at 600 mm. Drill its three holes.", 6.4),
    ("step", "A4", "Widen the mouths", "x 36", [], "a4",
     "On the underside only. Go slowly and try a screw: its head has to end flush, because the next leg stands on it.", 4.6),

    ("h", "B  Top board and its legs"),
    ("p", "From here on, everything is upside down. **Work from the rear edge**: with that edge towards you, left stays left and right stays right, "
          "and both pads look at you."),
    ("step", "B1", "Board 3, face down", "", [(1, "board")], "b1",
     "Lay it on a blanket on a flat floor, its best face down and the rear edge towards you.", 5.2),
    ("step", "B2", "Six legs on their tops", "", [(1, "rl"), (1, "rr"), (2, "tall"), (2, "mtall")], "b2",
     "The leaning holes go against the board. The rear legs stand in the corners near you, with their pads towards you. The middle legs stand with their flat side to the "
     "long edge.", 6.2),
    ("imgs", [("gap", "corner leg: 2 mm in from both edges"), ("mid", "middle leg: between the lines, 2 mm in"), ("lean-cut", "a leaning screw, cut open")], 3),
    ("p", "The 2 mm and the lines matter: they put the feet right over the holes of the next board. Use a strip of 2 mm "
          "card as a gauge. Hold the leg down while you drill, so that it doesn't walk."),
    ("step", "B3", "Pilot holes", "x 12", [(1, "longbit")], "b3",
     "Put tape on the 2.5 mm bit, 24 mm from its point. Drill along the leaning hole until the tape is level with the seat of the screw head: that is 12 mm into the "
     "board. **Deeper, and you come out of the top of your shelf.**", 7.2),
    ("step", "B4", "Two screws in each leg", "", [(12, "screw")], "b4",
     "Low speed, lowest clutch setting. Stop when the leg is held tight. Then check the 2 mm once more.", 5.4),

    ("h", "C  Board 2"),
    ("step", "C1", "Board on the six feet", "", [(1, "board"), (18, "screw")], "c1",
     "Board 2 goes on with its underside up and its rear edge towards you. Start all eighteen screws with a few turns. Only then tighten them, the corners first and the "
     "middles last. Snug is enough.", 6.6),
    ("note", "**If the holes don't meet the feet**, don't force the screws. At a corner, check the 2 mm. At a middle leg you may open the three holes **of the board** "
             "to 5 mm: the screw head still covers them. If that is not enough, loosen the leg, move it, and fasten it again."),
    ("step", "C2", "Six tall legs", "", [(4, "tall"), (2, "mtall"), (12, "screw")], "c2",
     "They stand on the screw heads you have just driven. As in B2 to B4: tops against the board, 2 mm in, the middle ones between their lines, two pilots and two screws in each leg.", 7.0),

    ("h", "D  Board 1, the lowest"),
    ("step", "D1", "Board on the six feet", "", [(1, "board"), (18, "screw")], "d1",
     "The same as C1, with the rear edge on the same side as the pads. From here the rack is easier to work on with someone holding it.", 7.0),
    ("step", "D2", "Six short legs", "", [(4, "short"), (2, "mshort"), (12, "screw")], "d2",
     "These are the feet of the rack. When they are on, all 72 screws are in: 12 for the top board and 30 for each of the others.", 7.4),

    ("h", "E  Turn it over"),
    ("step", "E1", "Two people, one at each end", "", [], "e1",
     "The empty rack weighs about 17 kg and is 1.2 m long. Hold it **by the boards**, not by the legs. Lift it clear of the floor, turn it over in the air, "
     "and set all six feet down together. Don't roll it over on its legs.", 6.6),
    ("step", "E2", "Put it in its place", "", [], "e2",
     "Pads to the wall. **All six feet must stand on the floor**, the two middle ones above all: they carry the most. Try to push a sheet of paper under each foot. Where it goes in, "
     "fill the gap with something thin and hard, under the foot, not under a board. Look for a gap between the pads and the wall.", 7.0),

    ("h", "F  Fix it to the wall"),
    ("p", "Don't load the rack before this is done. On a flat floor the two holes are **557 mm above the floor and 1162 mm apart**. "
          "Use the rack itself to mark them: that takes care of an uneven floor."),
    ("step", "F1", "Mark the two holes", "", [], "f1",
     "Rack in its place, pads against the wall. Mark the wall through both holes with a thin pencil or a nail. The top board is left out of "
     "this picture so that you can see the holes.", 6.4),
    ("step", "F2", "Drill the wall and set the fixing", "x 2", [(1, "plug")], "f2",
     "Move the rack away. Check for pipes and cables, drill for your fixing and push it in flush. Then put the rack back.", 6.6),
    ("table", ["Wall", "Fixing"], [
        ["Brick or concrete", "A plug and screw"],
        ["Plasterboard", "A screw into a stud, or a hollow-wall anchor rated for the load. **Never an ordinary plug**"],
    ]),
    ("step", "F3", "One screw and washer in each rear leg", "x 2", [(1, "wallscrew"), (1, "washer")], "wall-cut",
     "Come from the front with a long screwdriver or a long bit: there are 38 cm between the hole and the front leg. **Snug is enough.** The pad has to touch the wall before "
     "you tighten, or the screw bends the leg.", 8.0),
    ("option", "skirting", "Wall spacers", "only if a skirting board keeps the rack off the wall", [
        ("step", "F-opt 1", "Fill the gap behind each pad", "x 2", [(1, "spacer"), (1, "wallscrew"), (1, "washer")], "wall-cut-spacer",
         "Measure how thick the skirting is. In the slicer, scale the length of `wall_spacer_12mm` to that number and print two. Put one behind each pad, with the "
         "screw through it. The wall screw gets longer by the same amount.", 8.0),
    ]),

    ("h", "Load it"),
    ("table", ["When", "What to do"], [
        ["First day", "Light things, a few kilos per board, the heavier ones on board 1. Look at every leg from close by"],
        ["After a day", "Look again. Nothing cracked, nothing leaning, wall screws still snug? Add a little more"],
        ["Then", "Go up in steps, a day or more between them, up to 15 kg per board"],
        ["Every few months, and after a hot spell", "Check the feet, the tops and the wall screws, and that the rack still stands straight"],
    ]),
    ("p", "**15 kg is less than it looks.** A full row of books, 1.2 m long, weighs about 23 kg, and a full row of sixteen filament spools about 19 kg. Leave gaps, "
          "or put light things in between."),
    ("p", "**Where to put a heavy thing:** over or next to a middle leg, or at an end. Between two legs a board gives the most."),
    ("p", "**Write the limit on the back:** “15 kg per board, heavy things at the bottom, do not climb”."),
    ("warn", "Take everything off if a leg cracks, if the rack starts to lean, or if a wall screw comes loose. Find out why before you use it again."),

    ("h", "If something is off"),
    ("table", ["What you see", "What to do"], [
        ["The feet don't meet the holes", "Check the 2 mm at every leg, then compare the boards. A middle leg: open the board's three holes to 5 mm"],
        ["A screw head stands up", "Take it out and widen the mouth a little more. A leg on a proud head doesn't sit flat"],
        ["The rack rocks, or a middle foot hangs in the air", "Try another spot on the floor, or fill the gap under that foot"],
        ["The rack leans to one side", "Loosen the eighteen screws of the board where it starts, push it square and tighten them again"],
        ["The pads don't touch the wall", "Don't pull them in with the screws. Fill the gap with a [spacer](#skirting)"],
        ["A wall screw keeps turning", "The fixing is wrong for the wall. Take the load off, and use the right one in a new hole"],
    ]),
]
