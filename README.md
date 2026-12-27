# Corner Stack: a shelf from plain boards and printed corners

Have the boards cut at the wood shop, print four corner legs per board, and stack as many as you need. The legs
sit in line with the boards' edges and every screw is hidden.
By [Youngermaster](https://github.com/Youngermaster) (Juan Manuel Young Hoyos).

![The shelf with spools, books, a robot, figurines and a plant](renders/shelf.png)

**Status: designed and checked on the computer. Nobody has printed or loaded it yet.** Load the first one little by
little, and have someone qualified check it before you rely on it.

- **Any board** from 15 mm thick, 300 to 800 mm long and 250 to 400 mm deep. The legs don't depend on its size.
- **Two heights:** 220 mm clear for spools, books and robots, 120 mm for figurines and small things.
- **One screw size:** 3.5 x 25 mm (6 x 1 in) drywall screws.
- **[Assembly manual](docs/manual/README.md)**, step by step with pictures, also as a [PDF](docs/manual/corner-stack-assembly-manual.pdf).
- **Also on [Printables](https://www.printables.com/model/1979695).**
- **No supports.** The 16 legs of a four-board rack fit on two plates of a 220 x 220 mm bed (Ender-3 V3 KE).

## What to ask for at the wood shop

**600 x 300 x 15 mm, melamine-faced particleboard (MDP), with edge banding on all four sides.** A 2440 x 1830 mm sheet gives
24 of these with almost no waste, and half a sheet gives 12. Have all the boards of a rack cut in one go, with square corners.

| Board (mm) | From a 2440 x 1830 sheet | Sag with 15 kg, new / after years |
| --- | --- | --- |
| **600 x 300 x 15** | 24 | about 1 / 2 to 5 mm |
| 700 x 400 x 15 | 12 | about 1 / 3 to 6 mm |
| 800 x 400 x 18 | 12 | about 1 / 3 to 6 mm |

## How many boards, and how much weight

![1, 2, 5 and 7 boards](renders/heights.png)

The limit is for everything that stands on the lowest legs, boards included:

- **PETG: 80 kg**, in rooms up to 35 °C. This is the one to use.
- **PLA or PLA+: 40 kg**, only in rooms that stay below 28 °C. PLA slowly gives way in the heat.
- **15 kg per shelf** at most, spread out, with the heavy things at the bottom.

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
| `leg_tall_220mm`, `leg_short_120mm` | 4 per board | **5 walls, 60 % infill**, 0.2 mm layers. About 115 g and 85 g in PETG |
| `rear_leg_..._left` and `_right` | 1 of each, for the top level | the same. They replace the two rear legs there |
| `drill_guide_4mm` | 1 | 4 walls, 30 % |
| `wall_spacer_12mm` | 2, only with a skirting board | 4 walls, 50 %. Scale its length to the skirting's thickness |

Print the legs standing on the foot, as in the files. "Left" and "right" are as you face the shelf.
Print one short leg first and try a screw in it.

## Tools and hardware

- A cordless drill, a 4 mm bit for the boards and a 2.5 mm bit for pilot holes, and a PH2 screwdriver bit.
- 3.5 x 25 mm drywall screws (table above). For 18 mm boards, use 3.5 x 30 mm for the three screws that go through the board.
- Two 4.5 or 5 mm screws with washers, and the right fixing for your wall.

## Put it together, upside down

![Upside-down build](renders/build.png)

The short version. The [assembly manual](docs/manual/README.md) has a picture for every step, and a fit test to do first.

1. **Drill the boards.** On every board but the top one, push the drill guide onto each corner and drill its three 4 mm holes.
   Widen their mouths a little on the underside, so the screw heads sit flush.
2. **Start with the top board, face down** on a blanket. Stand a leg on each corner, 2 mm in from both edges, with its two leaning holes
   against the board. Put the two rear legs at the back. Drill 2.5 mm pilot holes through the leaning holes, **no deeper than 12 mm into the board**, and drive two screws per leg.
3. **Lay the next board, also face down, on the four feet.** Drive three screws per corner through it into the feet. Stop when they are snug.
4. **Screw the next four legs onto that board.** They cover the screws you have just driven. Repeat for each level.
5. **Turn the rack over with two people.**
6. **From two boards up, fix it to the wall** through the hole in each rear leg, with a washer. The pad behind the hole must touch the wall:
   if a skirting board holds the rack off, fill the gap with a spacer. Snug is enough.

| Wall | Fixing |
| --- | --- |
| Brick or concrete | a plug and screw |
| Plasterboard | a screw into a stud, or a hollow-wall anchor rated for the load. **Never an ordinary plug** |

## Keep in mind

- It is not a step. Don't stand, sit or climb on it, whatever its height.
- A rack that isn't fixed to the wall can tip with a light pull at the top.
- Keep it away from heaters, hot equipment and direct sun.
- Write the weight limit on the back.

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
| Short leg, 10 years | 2.9 | 2.7 |
| 8 kg kick at mid height | 3.9 | 6.1 |
| One wall screw takes a 22 kg pull (target 2) | 4.4 | 7.0 |

A second solver ([`check3d.py`](topology-optimisation/check3d.py)) lets the whole rack sway and agrees with these within its own assumptions. The 10-year
figures are extrapolated from short tests, and filaments vary. Not checked: drops, damp, bad layer bonding, how the screws hold in your board, and the wall itself.

## Folders

| Folder | What is in it |
| --- | --- |
| [`stl/`](stl/) | Print files, already standing the right way up |
| [`3mf/`](3mf/) | A four-board rack on two plates, with the print settings |
| [`step/`](step/) | The legs and a whole rack, for Fusion or any other CAD |
| [`docs/manual/`](docs/manual/) | The assembly manual: pages, PDF, pictures, and the scripts that draw them |
| [`video/`](video/) | The build video as a project: storyboard, shot list, and a render with placeholders for the footage |
| [`cad/`](cad/) | The parametric source, in Partdown (Claude's 3D Builds), with the stress tests |
| [`topology-optimisation/`](topology-optimisation/) | The optimiser, its results and the checks |

An earlier version, with lattice legs and cable ties, is in this repository's history.

## En español: para llevar a la maderería

> Tableros de **MDP melamínico de 15 mm**, cortados a **60 x 30 cm**, todos iguales y a escuadra, con canto en los cuatro lados.
> De una lámina de 2,44 x 1,83 m salen 24, y de media lámina salen 12.

- Cuatro patas por tablero: 5 paredes y 60 % de relleno, sin soportes.
- Tornillos de drywall de 6 x 1" (3,5 x 25 mm). Se arma boca abajo y todos quedan ocultos.
- Peso total máximo, con tableros: **80 kg en PETG**, 40 kg en PLA+ (cuartos de menos de 28 °C), y hasta 15 kg por tablero.
- Desde dos tableros, fíjala a la pared. En drywall no uses un chazo común.
- Es un diseño revisado en el computador que nadie ha impreso ni cargado todavía.

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Designed with AI help (Claude).
The manual's typeface, Source Sans Pro by Adobe, is under the [SIL Open Font License 1.1](docs/manual/latex/fonts/README.md).
