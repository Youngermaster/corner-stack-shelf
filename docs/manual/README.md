# Corner Stack: assembly manual

**Juan Manuel Young Hoyos** · [jmyounghoyos](https://github.com/Youngermaster)

[Files](https://github.com/Youngermaster/corner-stack-shelf) · [Printables](https://www.printables.com/model/1979695)

PDF version: [corner-stack-assembly-manual.pdf](corner-stack-assembly-manual.pdf)

<p align="center"><img src="img/hero.png" width="640"></p>

This manual builds the **four-board rack**: 600 x 300 mm boards, 0.74 m high, 16 printed legs and 68 screws. [What changes with another number of boards](#other-racks) is at the end.

> **Status: designed and checked on the computer. Nobody has printed or loaded it yet.** Print one leg and do the [fit test](#t--fit-test-one-leg-one-corner) first, load the finished rack little by little, and have someone qualified check it before you rely on it.

## Read this first

> **Warning.** **Nobody has printed or loaded this shelf yet.** It was designed and checked on the computer. Do the fit test before you print the other fifteen legs, load the finished rack little by little, and have someone qualified check it before you rely on it.

| Limit | PETG legs | PLA or PLA+ legs |
| --- | --- | --- |
| Everything that stands on the lowest legs, boards included | **80 kg** | 40 kg |
| Room temperature, all year | up to 35 °C | below 28 °C |
| Each shelf of the four-board rack, spread out | **15 kg** | 7 kg |

PETG is the one to use. PLA slowly gives way in the heat.

**It is not a step.** Don't stand, sit or climb on it, whatever its height.

**It must be fixed to the wall** from two boards up. A free-standing rack can tip with a light pull at the top.

**Heavy things go at the bottom.** Keep the rack away from heaters, hot equipment and direct sun.

**While you work:** wear eye protection and a dust mask when you drill the boards. Before you drill the wall, make sure there is no pipe or cable behind the marks.

**What has been checked**, all of it by calculation. The target was a factor of 2.5 for the legs, with 1.4 times an even share of the weight on one leg.

| Check | PETG, 80 kg, 35 °C | PLA, 40 kg, 28 °C |
| --- | --- | --- |
| Tall leg, 10 years | 3.3 | 3.9 |
| Short leg, 10 years | 2.9 | 2.7 |
| 8 kg kick at mid height | 3.9 | 6.1 |
| One wall screw takes a 22 kg pull (target 2) | 4.4 | 7.0 |

The ten-year figures are extrapolated from short tests, and filaments vary. **Not checked:** drops, damp, bad layer bonding, how the screws hold in your board, and the wall itself. The [README](../../README.md) and [`topology-optimisation/`](../../topology-optimisation/) have the details.

## How it goes together

<p align="center"><img src="img/map.png" width="50%"></p>

Four boards, four levels of legs. The boards are counted from the floor: board 1 is the lowest, and the top board is the only one without holes. The two rear legs of the top level have a pad and a hole for the wall screw.

The rack is built **upside down**, from the top board to the floor. Each new set of legs covers the screws you have just driven, so none of them show in the end.

| Part | What you do | Screws |
| --- | --- | --- |
| T | Fit test with one leg, before you print the rest | 5, used again later |
| A | Drill three boards | none |
| B | Top board and its four legs | 8 |
| C, D, E | Boards 3, 2 and 1, each with its four legs | 20 each |
| F | Turn it over with two people | none |
| G | Fix it to the wall | 2 wall screws |

In most pictures the **coloured** parts are the ones you add in that step, and **pale** parts are already there. A blue arrow shows the way a part goes on. The screws are drawn **green** so that you can see them.

## At the wood shop

<p align="center"><img src="img/board.png" width="42%"></p>

Ask for **four boards of 600 x 300 x 15 mm, melamine-faced particleboard (MDP), with edge banding on all four sides**. Ask also for:

| Ask for | Why |
| --- | --- |
| All the boards cut in one go, with square corners | The holes line up from board to board only if the boards are the same size |
| One offcut of the same board, 150 x 150 mm or more, with one square corner | For the fit test, and to put under the boards when you drill |
| Finished size 600 x 300 mm, banding included | The legs are placed from the finished edges |

> **Para llevar a la maderería:** 4 tableros de MDP melamínico de 15 mm, de 60 x 30 cm terminados, todos iguales y a escuadra, con canto en los cuatro lados. Y un retal del mismo tablero, de 15 x 15 cm o más, con una esquina a escuadra.

**When you get them:** put the boards on top of each other. Every edge should line up within half a millimetre or so, because the screws have only a quarter of a millimetre to spare on each side of their holes.

<p align="center"><img src="img/sheet.png" width="36%"></p>

| Board (mm) | From a sheet of 2440 x 1830 mm | Sag with 15 kg, new / after years |
| --- | --- | --- |
| **600 x 300 x 15** | 24, and 12 from half a sheet | about 1 / 2 to 5 mm |
| 700 x 400 x 15 | 12 | about 1 / 3 to 6 mm |
| 800 x 400 x 18 | 12 | about 1 / 3 to 6 mm |

Any board from 15 mm thick, 300 to 800 mm long and 250 to 400 mm deep works with the same legs. For 18 mm boards see [Other racks](#other-racks). **Longer boards need a leg in the middle of each long side too:** the rack of 1200 x 400 mm boards in `cad/main.asm.txt` has them, but it is not in this manual and those legs have no STL file yet.

## Parts and tools

| <img src="img/part-board.png" width="150"> | <img src="img/part-short.png" width="150"> | <img src="img/part-tall.png" width="150"> | <img src="img/part-rear-left.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **4 x** board, 600 x 300 x 15 mm | **6 x** short leg, 120 mm | **8 x** tall leg, 220 mm | **1 x** rear leg, left |

| <img src="img/part-rear-right.png" width="150"> | <img src="img/part-guide.png" width="150"> | <img src="img/part-screw.png" width="150"> | <img src="img/part-wallscrew.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **1 x** rear leg, right | **1 x** drill guide | **68 x** drywall screw, 3.5 x 25 mm | **2 x** wall screw, 4.5 or 5 mm |

| <img src="img/part-washer.png" width="150"> | <img src="img/part-plug.png" width="150"> |
| :---: | :---: |
| **2 x** washer, 16 mm at most | **2 x** plug or anchor for your wall |


**Buy**

| Thing | How many | Notes |
| --- | --- | --- |
| Drywall screws, 3.5 x 25 mm (6 x 1 in) | 68, so a box of 100 | Countersunk head. No longer than 25 mm: the leaning ones would come out of the board |
| Wall screws, 4.5 or 5 mm | 2 | Length: 12 mm of leg, plus what the plug asks for, plus the spacer if you need one |
| Washers for them | 2 | 16 mm across at most, or they don't fit on the leg |
| Fixings for your wall | 2 | See part G: brick, concrete and plasterboard need different ones |
| PETG | 1.6 kg for the legs | Two spools of 1 kg |


**Tools**

| Tool | For |
| --- | --- |
| Cordless drill with a clutch | Everything. Low speed for the screws |
| 4 mm bit | The 36 holes in the boards |
| 2.5 mm bit **in a long holder** (100 to 150 mm) | Pilot holes through the leaning holes |
| PH2 bit, **100 to 150 mm long**, or a long screwdriver | The leaning screws and the wall screws |
| Countersink bit, or a 9 or 10 mm bit turned by hand | Room for the screw heads |
| Masonry bit for your plug, pencil, tape, blanket, level | The wall, the marks, and a clean floor to build on |

> **Why the long bits:** the screws under a board go in along the leg. A short leg leaves a passage about 29 mm wide, and a drill is wider than that, so the drill has to stay beyond the foot, 11 cm away from the screw head.

## Print

| <img src="img/plate1.png" width="390"> | <img src="img/plate2.png" width="390"> |
| :---: | :---: |
| **plate 1: 6 short, 3 tall** | **plate 2: 5 tall, rear left and right** |

| File in `stl/` | Print | Settings |
| --- | --- | --- |
| `leg_short_120mm` | 6 | **5 walls, 60 % infill**, 0.2 mm layers, no supports |
| `leg_tall_220mm` | 8 | the same |
| `rear_leg_short_left`, `rear_leg_short_right` | 1 of each | the same |
| `drill_guide_4mm` | 1 | 4 walls, 30 % infill |
| `wall_spacer_12mm` | 2, only with a skirting board | 4 walls, 50 % infill, length scaled to the skirting's thickness |

Print the legs standing on the foot, as they are in the files. **Start with one short leg and the drill guide**, and do the [fit test](#t--fit-test-one-leg-one-corner). That leg is one of the six, so nothing is wasted when it passes. **The test only counts for the filament, nozzle and settings you used:** print the other fifteen the same way, or test again.

**How long:** a slicer gives about 4.5 hours for a short leg, 6.3 for a tall one and 1.5 for the guide (OrcaSlicer, PETG at 0.2 mm on an Ender-3 V3 KE). That makes about 87 hours for the 16 legs. Your printer will differ.

[`3mf/`](../../3mf/) has the 16 legs on two plates for a 220 x 220 mm bed. The walls, infill and layer height are set in the files; **choose your own printer and filament**. They are long plates, about 46 and 41 hours. Smaller plates lose less if something goes wrong. The drill guide is not on them.

| Before a leg goes on the rack | Look at this |
| --- | --- |
| Walls and infill | Look at the slicer's preview: 5 walls, 60 %. The strength numbers depend on them |
| Layers | No splits or gaps, above all just over the foot and just under the top |
| Holes | Clear of strings. A screw starts in each foot hole with a turn or two by hand |
| Foot and top | Flat: the leg stands on a table without rocking, either way up |


**Which end is which.** Both ends look alike, so turn the leg over and count the holes. “Left” and “right” are as you face the front of the finished shelf.

| <img src="img/leg-foot.png" width="260"> | <img src="img/leg-top.png" width="260"> | <img src="img/leg-rear.png" width="260"> |
| :---: | :---: | :---: |
| **foot: three straight holes** | **top: two leaning holes** | **rear leg: pad and wall hole** |

## T  Fit test: one leg, one corner

One short leg, the drill guide and the offcut. No offcut? Use one corner of a board that gets drilled anyway: the holes are the ones it needs.

### T1  Drill three holes

**You need:** 1 x drill guide, 1 x 4 mm bit

<p align="center"><img src="img/a2-on.png" width="640"></p>

Push the guide onto the square corner until both fences touch the edges. Drill the three holes straight through, into scrap. Then widen the mouths on the side the bit went in.

### T2  Screw the foot on

**You need:** 1 x short leg, 120 mm, 3 x drywall screw, 3.5 x 25 mm

<p align="center"><img src="img/t3.png" width="640"></p>

Stand the leg on its top, so that the foot with its three holes looks up. Lay the board on it with the widened mouths up and drive three screws. Stop when they are snug. The heads end flush.

<p align="center"><img src="img/t3-cut.png" width="56%"></p>

### T3  Fasten the top

**You need:** 2 x drywall screw, 3.5 x 25 mm, 1 x 2.5 mm bit in a long holder

<p align="center"><img src="img/t4.png" width="640"></p>

Take the board off again. Stand the leg on the board, 2 mm in from both edges, with the leaning holes against it. Drill two pilots, **12 mm into the board at most**, and drive two screws.

| What you see | What it means |
| --- | --- |
| All five screws pull tight, nothing cracks, the top face of the board is clean | Print the rest |
| A screw turns without biting | Measure it: it should be 3.5 mm. Check that the slicer made 5 walls |
| The plastic splits around a screw | Stop here. Check the walls, the infill and how well the layers stick, and print the leg again |
| A point comes through the board | The screw is longer than 25 mm, or the board is thinner than 15 mm |
| The three holes don't meet the foot | The guide was not tight against both edges, or the leg was scaled in the slicer |

## A  Drill the boards

Boards 1, 2 and 3 get three holes in each corner: 36 in all. **The top board gets none.** Keep the best board for the top.

### A1  Mark the undersides  (x 3)

**You need:** 3 x board, 600 x 300 x 15 mm

<p align="center"><img src="img/a1.png" width="640"></p>

Choose the nicer face for the top. On the other one, the underside, write the board's number and mark the rear edge. Work with the underside up.

### A2  Drill the corners  (x 12)

**You need:** 1 x drill guide, 1 x 4 mm bit

<p align="center"><img src="img/a2.png" width="640"></p>

Put scrap underneath, so that the melamine doesn't chip. Push the guide on until both fences touch, hold it there, and drill all three holes. Check the fences again before each hole.

### A3  Widen the mouths  (x 36)

<p align="center"><img src="img/a3.png" width="640"></p>

On the underside only. Go slowly and try a screw: its head has to end flush, because the next leg stands on it.

## B  Top board and its legs

From here on, everything is upside down. **Work from the rear edge**: with that edge towards you, left stays left and right stays right, and both pads look at you.

### B1  Top board, face down

**You need:** 1 x board, 600 x 300 x 15 mm

<p align="center"><img src="img/b1.png" width="640"></p>

Lay it on a blanket on a flat floor, its best face down and the rear edge towards you.

### B2  Four legs on their tops

**You need:** 1 x rear leg, left, 1 x rear leg, right, 2 x short leg, 120 mm

<p align="center"><img src="img/b2.png" width="640"></p>

The leaning holes go against the board, and the outside corner of each leg to the corner of the board. Rear legs on the edge near you, with their pads towards you.

| <img src="img/gap.png" width="390"> | <img src="img/t4-cut.png" width="390"> |
| :---: | :---: |
| **2 mm in from both edges, on every leg** | **the leaning screw, cut open** |

The 2 mm matter: they put the feet right over the holes of the next board. Draw a pencil line, or use a strip of 2 mm card as a gauge. Hold the leg down while you drill, so that it doesn't walk.

### B3  Pilot holes  (x 8)

**You need:** 1 x 2.5 mm bit in a long holder

<p align="center"><img src="img/t4-pilot.png" width="640"></p>

Put tape on the 2.5 mm bit, 24 mm from its point. Drill along the leaning hole until the tape is level with the seat of the screw head: that is 12 mm into the board. **Deeper, and you come out of the top of your shelf.**

### B4  Two screws in each leg

**You need:** 8 x drywall screw, 3.5 x 25 mm

<p align="center"><img src="img/b4.png" width="640"></p>

Low speed, lowest clutch setting. Stop when the leg is held tight. Then check the 2 mm once more.

## C  Board 3

### C1  Board on the four feet

**You need:** 1 x board, 600 x 300 x 15 mm, 12 x drywall screw, 3.5 x 25 mm

<p align="center"><img src="img/c1.png" width="640"></p>

Board 3 goes on with its underside up and its rear edge towards you. Start all twelve screws with a few turns. Only then tighten them, corner by corner. Snug is enough.

### C2  Four tall legs

**You need:** 4 x tall leg, 220 mm, 8 x drywall screw, 3.5 x 25 mm

<p align="center"><img src="img/c2.png" width="640"></p>

They stand on the screw heads you have just driven. As in B2 to B4: tops against the board, 2 mm in, two pilots and two screws in each leg.

> **If the holes don't meet the feet**, don't force the screws. Measure the 2 mm at each leg and compare the two boards. Loosen the leg that is off, move it, and fasten it again.

## D  Board 2

### D1  Board on the four feet

**You need:** 1 x board, 600 x 300 x 15 mm, 12 x drywall screw, 3.5 x 25 mm

<p align="center"><img src="img/d1.png" width="640"></p>

The same as C1. Rear edge towards you, on the same side as the pads.

### D2  Four tall legs

**You need:** 4 x tall leg, 220 mm, 8 x drywall screw, 3.5 x 25 mm

<p align="center"><img src="img/d2.png" width="640"></p>

The same as C2. From here the rack is easier to work on with someone holding it.

## E  Board 1, the lowest

### E1  Board on the four feet

**You need:** 1 x board, 600 x 300 x 15 mm, 12 x drywall screw, 3.5 x 25 mm

<p align="center"><img src="img/e1.png" width="640"></p>

The last board. Start all twelve screws before you tighten any.

### E2  Four short legs

**You need:** 4 x short leg, 120 mm, 8 x drywall screw, 3.5 x 25 mm

<p align="center"><img src="img/e2.png" width="640"></p>

These are the feet of the rack. When they are on, all 68 screws are in: 8 for the top board and 20 for each of the others.

## F  Turn it over

### F1  Two people, one at each end

<p align="center"><img src="img/f1.png" width="640"></p>

The rack weighs about 9 kg, but it is big. Hold it **by the boards**, not by the legs. Lift it clear of the floor, turn it over in the air, and set all four feet down together. Don't roll it over on its legs.

### F2  Put it in its place

<p align="center"><img src="img/f2.png" width="640"></p>

Pads to the wall. Push down on each corner: it should not rock. If it does, put something thin and hard under the short foot, not under a board. Look for a gap between the pads and the wall.

## G  Fix it to the wall

Don't load the rack before this is done. On a flat floor the two holes are **692 mm above the floor and 562 mm apart** (four boards of 15 mm). Use the rack itself to mark them: that takes care of an uneven floor.

### G1  Mark the two holes

<p align="center"><img src="img/g1.png" width="640"></p>

Rack in its place, pads against the wall. Mark the wall through both holes with a thin pencil or a nail. The top board is left out of this picture so that you can see the holes.

### G2  Drill the wall and set the fixing  (x 2)

**You need:** 1 x plug or anchor for your wall

<p align="center"><img src="img/g2.png" width="640"></p>

Move the rack away. Check for pipes and cables, drill for your fixing and push it in flush. Then put the rack back.

| Wall | Fixing |
| --- | --- |
| Brick or concrete | A plug and screw |
| Plasterboard | A screw into a stud, or a hollow-wall anchor rated for the load. **Never an ordinary plug** |

### G3  One screw and washer in each rear leg  (x 2)

**You need:** 1 x wall screw, 4.5 or 5 mm, 1 x washer, 16 mm at most

<p align="center"><img src="img/wall-cut.png" width="640"></p>

Come from the front with a long screwdriver or a long bit: there are 28 cm between the hole and the front leg. **Snug is enough.** The pad has to touch the wall before you tighten, or the screw bends the leg.

<a id="skirting"></a>

<table><tr><td>

<img src="img/optional.svg" alt="OPTIONAL" height="26">

### Optional: Wall spacers

*only if a skirting board keeps the rack off the wall*

#### G-opt 1  Fill the gap behind each pad  (x 2)

**You need:** 1 x wall spacer, 1 x wall screw, 4.5 or 5 mm, 1 x washer, 16 mm at most

<p align="center"><img src="img/wall-cut-spacer.png" width="640"></p>

Measure how thick the skirting is. In the slicer, scale the spacer's length (12 mm) to that number and print two. Put one behind each pad, with the screw through it. The wall screw gets longer by the same amount.

</td></tr></table>

## Load it

| When | What to do |
| --- | --- |
| First day | Light things, a few kilos per shelf, the heavier ones on board 1. Look at every leg from close by |
| After a day | Look again. Nothing cracked, nothing leaning, wall screws still snug? Add a little more |
| Then | Go up in steps, a day or more between them, up to 15 kg per shelf in PETG or 7 kg in PLA+ |
| Every few months, and after a hot spell | Check the feet, the tops and the wall screws, and that the rack still stands straight |

**Write the limit on the back:** “80 kg in all, 15 kg per shelf, heavy things at the bottom” (PETG), or “40 kg in all, 7 kg per shelf” (PLA+).

> **Warning.** Take everything off if a leg cracks, if the rack starts to lean, or if a wall screw comes loose. Find out why before you use it again.

## Other racks

<p align="center"><img src="img/counts.png" width="80%"></p>

The steps don't change: top board first, then a board and four legs at a time, as many times as you need. The rear left and right legs are always in the **top** level.

| Boards | Legs, bottom to top | Print | Screws | PETG | Each shelf, PETG / PLA+ |
| --- | --- | --- | --- | --- | --- |
| 1 | short | 4 short | 8 | 0.35 kg | 15 / 15 kg |
| 2 | tall, tall | 6 tall, 2 rear tall | 28 | 0.9 kg | 15 / 15 kg |
| **4** | short, tall, tall, short | 6 short, 8 tall, 2 rear short | 68 | 1.6 kg | 15 / 7 kg |
| 5 | short, 3 tall, short | 6 short, 12 tall, 2 rear short | 88 | 2.1 kg | 13 / 5 kg |
| 7 | 4 tall, then 3 short | 10 short, 16 tall, 2 rear short | 128 | 2.9 kg | 9 / 3 kg |

**Another number:** four legs for each board, 8 screws for each board and 12 more for each board under the top one. Three guides to stay safe: tall legs at the bottom and short ones at the top when the rack gets high, the weight per shelf of the next bigger rack in the table, and **never more than eight boards**. For more, build two racks side by side.

| Boards of 15 mm | Height | Boards to drill | Wall holes above the floor |
| --- | --- | --- | --- |
| 1 | 0.14 m | none | not needed |
| 2 | 0.47 m | 1 | 422 mm |
| 4 | 0.74 m | 3 | 692 mm |
| 5 | 0.98 m | 4 | 927 mm |
| 7 | 1.35 m | 6 | 1297 mm |

**18 mm boards:** use 3.5 x 30 mm screws for the three that go through the board. The leaning ones stay 25 mm. The holes in the foot are 11 mm deep and the longer screw goes in about 12, so try one in a leg first.

**Other board sizes:** the holes are placed from the corners, so the same guide and the same 2 mm work. The two wall holes are 38 mm closer together than the board is long.

## If something is off

| What you see | What to do |
| --- | --- |
| The feet don't meet the holes | Check the 2 mm at every leg, then compare the boards. Half a millimetre is already too much |
| A screw head stands up | Take it out and widen the mouth a little more. A leg on a proud head doesn't sit flat |
| The rack rocks | Try another spot on the floor. If it still rocks, look for a leg that is not flat against its board |
| The rack leans to one side | Loosen the twelve screws of the board where it starts, push it square and tighten them again |
| The pads don't touch the wall | Don't pull them in with the screws. Fill the gap with a [spacer](#skirting) |
| A wall screw keeps turning | The fixing is wrong for the wall. Take the load off, and use the right one in a new hole |

## About this manual

The pictures are drawn from `step/rack_4_boards.step` by the scripts in [`tools/`](tools/); the text lives in `tools/content.py`. To rebuild everything after a CAD change, run `./build.sh` in this folder.
