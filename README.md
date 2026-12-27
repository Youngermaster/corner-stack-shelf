# Corner Stack: a shelf from plain boards and printed corners

Have the boards cut at the wood shop, print four corner legs per board, and stack as many as you need. The legs
sit in line with the boards' edges and every screw is hidden.
By [Youngermaster](https://github.com/Youngermaster) (Juan Manuel Young Hoyos).

![The shelf with spools, books, a robot, figurines and a plant](renders/shelf.png)

**Status: designed and checked on the computer. Nobody has printed or loaded it yet.** Load the first one little by
little, and have someone qualified check it before you rely on it.

- **Any board** from 15 mm thick, 300 to 1250 mm long and 250 to 450 mm deep. The legs don't depend on its size.
- **Long boards get a middle leg.** Over 800 mm, add one halfway along each long side.
- **Two heights:** 220 mm clear for spools, books and robots, 120 mm for figurines and small things.
- **One screw size:** 3.5 x 25 mm (6 x 1 in) drywall screws.
- **[Assembly manual](docs/manual/README.md)**, step by step with pictures, also as a [PDF](docs/manual/corner-stack-assembly-manual.pdf).
- **Also on [Printables](https://www.printables.com/model/1979695).**
- **No supports,** standing or lying down. There is [a plate for each step](#print) of the build, for a 220 x 220 mm bed (Ender-3 V3 KE).

## What to ask for at the wood shop

Already have 1200 x 400 mm boards? Go to [the first test](#the-first-test-three-boards-of-1200-x-400-x-15-mm).

**600 x 300 x 15 mm, melamine-faced particleboard (MDP), with edge banding on all four sides.** A 2440 x 1830 mm sheet gives
24 of these with almost no waste, and half a sheet gives 12. Have all the boards of a rack cut in one go, with square corners.

| Board (mm) | From a 2440 x 1830 sheet | Sag with 15 kg, new / after years |
| --- | --- | --- |
| **600 x 300 x 15** | 24 | about 1 / 2 to 5 mm |
| 700 x 400 x 15 | 12 | about 1 / 3 to 6 mm |
| 800 x 400 x 18 | 12 | about 1 / 3 to 6 mm |

## The first test: three boards of 1200 x 400 x 15 mm

![Three 120 x 40 cm boards with six legs a level](renders/test_rack.png)

Three melamine boards, short legs at the bottom and tall legs above. It is 1.2 m wide, 0.4 m deep and 0.6 m high.

**These boards need the middle legs.** Over 1.2 m, a 15 mm board with 15 kg on it sags about 9 mm when new and roughly 20 mm after years.
With a leg halfway along each long side it stays under about 1 mm. Without them, keep each shelf under 5 kg.

| Each shelf, spread out | PETG | PLA+ (rooms below 28 °C) |
| --- | --- | --- |
| Six legs a level, base printed lying down | **15 kg** | 5 kg |
| Six legs a level, all printed standing | 15 kg | 8 kg |
| Only the four corner legs | 5 kg | 5 kg |

The boards alone weigh about 15 kg, and that is already taken off. **15 kg is less than it looks:** a full 1.2 m row of books is about 23 kg,
and a full row of sixteen filament spools about 19 kg. PETG is the one to use here.

### Print it in this order

You can stop after any step and have something to test. The plates are in [`3mf/plates/`](3mf/plates/), in one folder per nozzle size:

| Step | Plate | 0.4 mm | **0.6 mm** | 0.8 mm |
| --- | --- | --- | --- | --- |
| 1. Guides, to drill the boards | `0_drill_guides` | 1 h 48 | 1 h 28 | 1 h 26 |
| 2. The four base legs | `lying_short_corner_legs_x4` | 10 h 51 | 9 h 20 | 8 h 26 |
| 3. Middle of the base | `lying_short_middle_legs_x2` | 6 h 11 | 5 h 27 | 4 h 57 |
| 4. Second level | `standing_tall_corner_legs_x4` | 15 h 35 | 11 h 53 | 10 h 37 |
| 5. Its middle | `standing_tall_middle_legs_x2` | 9 h 27 | 7 h 14 | 6 h 23 |
| 6. Top level, with the wall legs | `standing_tall_top_level_x4` | 15 h 51 | 12 h 04 | 10 h 44 |
| 7. Its middle | `standing_tall_middle_legs_x2`, again | 9 h 27 | 7 h 14 | 6 h 23 |
| **Total** | | **69 h** | **55 h** | **49 h** |
| Filament | | 2.1 kg | 2.2 kg | 2.3 kg |

**Two 1 kg spools are not quite enough** for the whole rack. They cover steps 1 to 5 with about half a kilo to spare; get a third before the top level.
See [which nozzle](#which-nozzle) for how these times were worked out.

The same rack on as few plates as possible, all standing and for a 0.4 mm nozzle, is `3mf/rack_3_boards_120x40_plate_1` to `_3`.

### Drill it

Push the guides against the edges and drill 4 mm holes through **two** of the boards. The top one stays whole. Or measure from the edges:

| | Along the long side | From the long side |
| --- | --- | --- |
| Each corner, 3 holes | 11, 42 and 11 mm | 11, 11 and 42 mm |
| Halfway, on both long sides, 3 holes | 578, 622 and 600 mm | 11, 11 and 44 mm |

That is 18 holes a board. For the halfway ones, draw a line at 600 mm and put the guide's notches on it.
You need **72 drywall screws** (3.5 x 25 mm), plus two for the wall. Then [build it upside down](#put-it-together-upside-down).

## How many boards, and how much weight

![1, 2, 5 and 7 boards](renders/heights.png)

The limit is for everything that stands on the lowest legs, boards included:

- **PETG: 80 kg**, in rooms up to 35 °C. This is the one to use.
- **PLA or PLA+: 40 kg**, only in rooms that stay below 28 °C. PLA slowly gives way in the heat.
- **15 kg per shelf** at most, spread out, with the heavy things at the bottom.
- **Legs printed lying down: three quarters of that,** 60 kg in PETG and 30 kg in PLA+.

For boards up to 800 mm, with four legs a level:

| Boards | Legs, bottom to top | Height | Filament | Each shelf, PETG | Each shelf, PLA+ | Screws |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | short | 0.14 m | 0.35 kg | 15 kg | 15 kg | 8 |
| 2 | tall, tall | 0.47 m | 0.9 kg | 15 kg | 15 kg | 28 |
| 4 | short, tall, tall, short | 0.74 m | 1.6 kg | 15 kg | 7 kg | 68 |
| 5 | short, tall, tall, tall, short | 0.98 m | 2.1 kg | 13 kg | 5 kg | 88 |
| 7 | 4 tall, then 3 short | 1.35 m | 2.9 kg | 9 kg | 3 kg | 128 |

**Eight boards is the most for one rack.** For 15, build two racks side by side.

## Print

![The legs, a rear leg and the drill guide](renders/parts.png)

| Part | How many | Settings |
| --- | --- | --- |
| `leg_tall_220mm`, `leg_short_120mm` | 4 per board | **5 walls, 60 % infill**, 0.2 mm layers with a 0.4 mm nozzle. About 120 g and 87 g in PETG |
| `middle_leg_tall_220mm`, `middle_leg_short_120mm` | 2 per board, over 800 mm | the same. About 140 g and 104 g |
| `rear_leg_..._left` and `_right` | 1 of each, for the top level | the same. They replace the two rear legs there |
| `drill_guide_4mm`, `drill_guide_middle_4mm` | 1 of each | 4 walls, 30 % |
| `wall_spacer_12mm` | 2, only with a skirting board | 4 walls, 50 %. Scale its length to the skirting's thickness |

"Left" and "right" are as you face the shelf. Print one short leg first and try a screw in it.

### Which nozzle?

**0.6 mm.** Legs are slow because of the plastic in them, so a wider nozzle helps, until the hotend can't melt any faster:

| Nozzle | Layer | Walls | Four tall legs | |
| --- | --- | --- | --- | --- |
| 0.4 mm | 0.2 mm | 5 | 15 h 35 | The best finish, and the full load limits |
| **0.6 mm** | 0.3 mm | 4 | **11 h 53** | **A quarter faster, and still a good finish** |
| 0.8 mm | 0.4 mm | 3 | 10 h 37 | Little more to gain. Creality gives 0.35 mm as this printer's thickest layer |
| 1.0, 1.2 mm | | | | Not worth it: the hotend is the limit by then |

- **With 0.6 or 0.8 mm, keep the rack to 60 kg in PETG,** boards included, standing or lying down. Thick layers may bond less well, and nobody has measured it for these legs.
  The plates print the short legs solid (100 % infill) to make up for it. The 10-year checks then pass at 60 kg even if thick layers bond as badly as the solver fears (lowest factor 2.9).
  A light kick passes only just (2.5 instead of 3.8), so be extra careful with hard bumps.
- **In OrcaSlicer,** choose the printer *Creality Ender-3 V3 KE* with your nozzle size, and the filament *Elegoo Rapid PETG*. The plates carry layers, walls and infill, but not speeds.
  For 0.8 mm there are presets to import in [`nozzle_0.8/`](3mf/plates/nozzle_0.8/) (File > Import > Import Configs). They haven't been tried in OrcaSlicer yet.
- **Four legs on a plate are faster than one or two:** each layer has time to cool while the others print.
- **Look at your nozzle first.** Some Ender-3 V3 KEs have the long "Unicorn" nozzle, and a K1 or MK8-style one doesn't fit those. The new one must have the same thread and length as the old one.
- **Screw holes** come out tighter with a wide nozzle. Try one screw in the first leg before you print the rest.

Times are for ELEGOO Rapid PETG at 12 mm³/s, from PrusaSlicer with OrcaSlicer's speeds. Orca's own times for these legs are a little longer. That flow is an assumption:
dry the filament (60 °C, 8 h) and run Orca's *Max flowrate* and *Pressure advance* tests first. No plate has been printed yet.

### A plate for each step

![The plates, with their times](renders/plates.png)

Each file holds the parts of one level, so you can print the base first and add levels later. They work for any board size, and there is a folder for each nozzle.
The picture gives the times for 0.4, 0.6 and 0.8 mm nozzles.

| Level | Plate |
| --- | --- |
| Short, or tall | `short_corner_legs_x4`, or `tall_corner_legs_x4` |
| The top one, from two boards up | `short_top_level_x4`, or `tall_top_level_x4`. Two of the four are the rear legs with the wall hole |
| Middle legs, for boards over 800 mm | `short_middle_legs_x2`, or `tall_middle_legs_x2` |

The plates write walls, infill and layer height into each part. Check them in your slicer all the same, then choose your filament.
Use a brim if tall parts come loose on your printer.

### Standing or lying down?

Lying down is barely faster, because a leg takes long for the plastic it holds and not for its height. But it takes knocks better:

| | Standing | Lying down |
| --- | --- | --- |
| Four short corner legs, 0.6 mm nozzle | 9 h 36 | 9 h 20 |
| Two short middle legs | 5 h 47 | 5 h 27 |
| One tall corner leg | 2 h 58, on a plate of four | 2 h 40, and only one fits |
| Weight for years, on everything above, 0.4 mm nozzle | **80 kg** PETG, **40 kg** PLA+ | 60 kg PETG, 30 kg PLA+ |
| Hard bump at mid height (300 N), short corner leg | factor 1.6 | **factor 2.2** |
| The same, tall corner leg | factor 0.9: **it can snap** | factor 1.5 |

- **Base legs: lying down,** if the rack stays under 60 kg. They are the ones that a vacuum cleaner hits.
- **Tall legs: standing** is practical, four at a time. If the rack stands where people bump it, print the tall corner legs lying down, one per plate.
- The tall middle legs only fit standing. Lying plates for the rear legs are there too; keep the raised wall pad facing sideways, not down.

**Don't cut the infill to go faster.** At 25 % the short legs dropped to a factor of 1 or less over 10 years. And with the 0.4 mm nozzle keep the 0.2 mm layers:
0.28 mm put the short legs below the target at 80 kg. To go faster, use a wider nozzle.

## Tools and hardware

- A cordless drill, a 4 mm bit for the boards and a 2.5 mm bit for pilot holes, and a PH2 screwdriver bit.
- 3.5 x 25 mm drywall screws (table above). For 18 mm boards, use 3.5 x 30 mm for the three screws that go through the board.
- Two 4.5 or 5 mm screws with washers, and the right fixing for your wall.

## Put it together, upside down

![Upside-down build](renders/build.png)

The short version. The [assembly manual](docs/manual/README.md) has a picture for every step, and a fit test to do first.

1. **Drill the boards.** On every board but the top one, push the drill guide onto each corner and drill its three 4 mm holes.
   For middle legs, do the same halfway along each long side with the middle guide.
   Widen their mouths a little on the underside, so the screw heads sit flush.
2. **Start with the top board, face down** on a blanket. Stand a leg on each corner, 2 mm in from both edges, with its two leaning holes
   against the board. Put the two rear legs at the back, and the middle legs on the halfway lines. Drill 2.5 mm pilot holes through the leaning holes, **no deeper than 12 mm into the board**, and drive two screws per leg.
   Finish them by hand and never use longer ones: their tips stop about 2.5 mm below the top.
3. **Lay the next board, also face down, on the four feet.** Drive three screws through it into each foot. Stop when they are snug.
4. **Screw the next four legs onto that board.** They cover the screws you have just driven. Repeat for each level.
5. **Turn the rack over with two people.**
6. **From two boards up, fix it to the wall** through the hole in each rear leg, with a washer. The pad behind the hole must touch the wall:
   if a skirting board holds the rack off, fill the gap with a spacer. Snug is enough. On a 1.2 m rack the two holes are 1162 mm apart.

| Wall | Fixing |
| --- | --- |
| Brick or concrete | a plug and screw |
| Plasterboard | a screw into a stud, or a hollow-wall anchor rated for the load. **Never an ordinary plug** |

## Keep in mind

- It is not a step or a bench. Don't stand, sit or climb on it, whatever its height. One person sitting down can break a board.
- Don't let a vacuum cleaner or a chair hit the legs hard. A tall leg printed standing can snap at about 28 kg of force.
- A rack that isn't fixed to the wall can tip with a light pull at the top. Fix it before you load it.
- Keep it away from heaters, hot equipment and direct sun.
- Write the weight limits on a label where people see them: per shelf, and in total.

## The topology optimisation

![From a lattice to a smooth leg](renders/optimisation.png)

The optimiser moves a fixed amount of plastic to where it makes the leg stiffest, in 3D, for six loads at once: the weight above, sway along
each edge and the diagonal, and the bending of a loaded board.

1. Left free, it gives a **lattice** ([`topopt3d.py`](topology-optimisation/topopt3d.py)). It is stiff, but looks like a pylon.
2. With one rule, "solid from the corner outwards, no windows", only the curve is left to choose
   ([`curve3d.py`](topology-optimisation/curve3d.py)). It sways **28 % less than a straight leg of the same weight**.
3. The finished leg follows that curve. It is a little wider in the middle, for years of load, and at the ends, to carry the screws.

The target was a factor of 2.5 for the legs, with 1.4 times an even share of the weight on one leg:

| Check | PETG, 80 kg, 35 °C | PLA, 40 kg, 28 °C |
| --- | --- | --- |
| Tall leg, 10 years | 3.3 | 3.9 |
| Short leg, 10 years | 3.0 | 2.7 |
| Tall middle leg, 10 years | 3.9 | 4.4 |
| Short middle leg, 10 years | 2.6 | 2.5 |
| Light kick at mid height, 80 N | 3.8 | 6.0 |
| One wall screw takes a 22 kg pull (target 2) | 4.8 | 7.4 |

A middle leg was given 1.25 times the load of a corner leg, because it holds up half of a long board.
Lying down, at 60 kg in PETG or 30 kg in PLA+, the lowest of the 10-year figures is 2.9.

A second solver ([`check3d.py`](topology-optimisation/check3d.py)) lets the whole rack sway and agrees with these within its own assumptions. The 10-year
figures are extrapolated from short tests, and filaments vary. Not checked: drops, damp, bad layer bonding, how the screws hold in your board, and the wall itself.

## Folders

| Folder | What is in it |
| --- | --- |
| [`stl/`](stl/) | Print files, already standing the right way up |
| [`3mf/`](3mf/) | Whole racks on as few plates as possible, 0.4 mm nozzle: four 60 x 30 cm boards, or three of 120 x 40 cm |
| [`3mf/plates/`](3mf/plates/) | One plate per step of the build, for 0.4, 0.6 and 0.8 mm nozzles, standing or lying down |
| [`step/`](step/) | The legs and both racks, for Fusion or any other CAD |
| [`docs/manual/`](docs/manual/) | The assembly manual: pages, PDF, pictures, and the scripts that draw them |
| [`video/`](video/) | The build video as a project: storyboard, shot list, and a render with placeholders for the footage |
| [`cad/`](cad/) | The parametric source, in Partdown (Claude's 3D Builds), with the stress tests |
| [`topology-optimisation/`](topology-optimisation/) | The optimiser, its results and the checks |

An earlier version, with lattice legs and cable ties, is in this repository's history.

## En español: para llevar a la maderería

> Tableros de **MDP melamínico de 15 mm**, cortados a **60 x 30 cm**, todos iguales y a escuadra, con canto en los cuatro lados.
> De una lámina de 2,44 x 1,83 m salen 24, y de media lámina salen 12.

- **Si ya tienes tableros de 120 x 40 cm x 15 mm:** ponles también las dos patas del medio en cada nivel. Sin ellas se pandean y solo aguantan 5 kg por tablero.
  Perfora dos de los tres tableros (18 huecos de 4 mm cada uno) y deja el de arriba entero. Son 72 tornillos.
- Cuatro patas por tablero (seis si mide más de 80 cm): 5 paredes y 60 % de relleno, sin soportes.
- Con boquilla de 0,6 mm todo el estante tarda unas 55 horas, en vez de 69 con la de 0,4 mm. El máximo total es entonces 60 kg en PETG.
- Imprime primero la base acostada (`lying_short_corner_legs_x4`, 9 a 11 horas) y luego nivel por nivel. Acostadas casi no se ahorra tiempo,
  pero resisten mejor los golpes. Así, el máximo total es 60 kg en PETG o 30 kg en PLA+.
- Una fila completa de libros de 1,2 m pesa unos 23 kg: es más de los 15 kg por tablero.
- Tornillos de drywall de 6 x 1" (3,5 x 25 mm). Se arma boca abajo y todos quedan ocultos.
- Peso total máximo, con tableros: **80 kg en PETG**, 40 kg en PLA+ (cuartos de menos de 28 °C), y hasta 15 kg por tablero.
- Desde dos tableros, fíjala a la pared. En drywall no uses un chazo común.
- Es un diseño revisado en el computador que nadie ha impreso ni cargado todavía.

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Designed with AI help (Claude).
The manual's typeface, Source Sans Pro by Adobe, is under the [SIL Open Font License 1.1](docs/manual/latex/fonts/README.md).
