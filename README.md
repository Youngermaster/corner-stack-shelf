# Corner Stack: a shelf rack from plain boards and printed legs

Take a cut list to the wood shop, print four legs per board, and stack as many as you need. The boards
are plain rectangles: no holes, notches or screws in the wood.
By [Youngermaster](https://github.com/Youngermaster) (Juan Manuel Young Hoyos).

![A rack of four boards](renders/shelf.png)

**Status: designed and checked on the computer. Nobody has printed or loaded it yet.** Print the fit test
first, load it little by little, and have someone qualified check it before you rely on it.

## How it stacks

Each leg stands **across a corner** of the board. Its two hooks hold the two edges, so the board can't
slide, and because the four legs face four ways they brace the rack in every direction. Two tongues stick
up past the board and plug into the next leg. The weight goes straight down through the wood.

| Apart | Together, with its cable tie |
| --- | --- |
| ![Leg, board, leg](renders/joint_apart.png) | ![A joint](renders/joint_together.png) |

## What to ask for at the wood shop

**600 x 300 x 15 mm, melamine-faced particleboard (MDP).** A 2440 x 1830 mm sheet gives 24 of these with
almost no waste, and half a sheet gives 12. All the boards of one rack must be the same size, cut in one
go, with square corners and edge banding on the four sides.

| Board (mm) | Per 2440 x 1830 sheet | Sag with 15 kg, new / after years |
| --- | --- | --- |
| **600 x 300 x 15** | 24 | 0.8 / 2.0 mm |
| 700 x 400 x 15 | 12 | 1.1 / 2.8 mm |
| 800 x 400 x 18 | 12 | 1.1 / 2.7 mm |
| 800 x 300 x 15 | 18 | 2.5 / 6.1 mm, so 5 kg at most |

The legs only touch the corners, so any rectangle from 300 x 250 mm up fits. There are legs for 15 mm and
18 mm boards. The sag assumes 2500 MPa, a typical figure for this board.

## How many boards, and how much weight

![1, 3, 8 and 15 boards](renders/heights.png)

There are two legs: **short** (100 mm clear) and **tall** (180 mm clear). Use the short ones at the
bottom. The limit is for everything on the lowest legs, boards included, up to 35 °C.

- **PETG: 80 kg in all. PLA or PLA+: 40 kg in all.** PLA slowly gives way in a warm room.
- **15 kg per shelf** at most, spread out.

| Boards | Height, tall legs above a short one | Height, all short | Filament (tall / short) | On each shelf, PETG | On each shelf, PLA+ |
| --- | --- | --- | --- | --- | --- |
| 2 | 0.31 m | 0.23 m | 1.0 / 0.9 kg | 15 kg | 15 kg |
| 3 | 0.51 m | 0.35 m | 1.5 / 1.3 kg | 15 kg | 10 kg |
| 4 | 0.70 m | 0.46 m | 2.0 / 1.7 kg | 15 kg | 7 kg |
| 6 | 1.09 m | 0.69 m | 3.0 / 2.5 kg | 10 kg | 4 kg |
| 8 | 1.48 m | 0.92 m | 4.0 / 3.4 kg | 7 kg | 2 kg |
| 15 | too tall | 1.73 m | 6.3 kg | 2.5 kg | don't |

## Print

Everything lies flat as in the files and needs no supports. It fits a 220 x 220 mm bed.

![The parts](renders/parts.png)

| Part | How many | Settings |
| --- | --- | --- |
| `fit_test` and one `cap` | 1 each, first | as the legs |
| `leg_short` / `leg_tall` | 4 per board | **6 walls, 100 % infill**, 0.2 mm layers. 103 g / 124 g in PETG |
| `cap` | 8, on the top level | 3 walls, 15 % |
| `foot` | 8, under the bottom level | TPU 95A, 3 walls, 40 % |
| `wall_plate` | 2 | 4 walls, 50 % |

The bars are only 3 to 9 mm wide, so they are nearly all wall anyway. Printing them solid adds little
plastic, and with a sparse core the legs failed the 10-year check.

**Fit test:** the hook must sit against the board's edge with a sheet of paper's play, its shoulder must
end just below the board's top, and the cap must drop on by hand. If not, change `fit`, `edge_gap` or
`board` in the source.

## Also buy

- **Cable ties, 4.8 mm wide, about 200 mm long:** 4 for each joint between levels, 8 for the caps, 2 for the wall.
- **4 screws of 4 mm with plugs made for your wall.** An ordinary plug doesn't hold in plasterboard: use a stud or
  a hollow-wall anchor there.

## Put it together

1. Press the feet into the four lowest legs. Stand them up and lay the first board in the hooks.
2. Plug the next four legs onto the tongues. They should sit flat on the board.
3. **Tie every joint:** on each leg, pass a cable tie through the slit in one tongue, out of both sides of the pocket
   and over the top of the foot. Pull it tight. Without these ties, pulling or climbing can lift the levels apart.
4. Lay the next board, and repeat. On top, put a cap on all eight tongues, with its tab on the board, and tie each one the same way.
5. **From three boards up, tie it to the wall.** Mark the plates level with the two rear slits, move the rack away and
   screw them to the wall upright, with the countersinks facing you. Tie each to a rear tongue of the top level.

To move it, empty it, cut the ties and take it apart from the top down.

## Keep in mind

- An empty rack that isn't tied to the wall falls over with a pull of about 2 kg at the top edge.
- Don't stand, sit or climb on it. Heavy things go at the bottom.
- Keep it away from heaters, hot equipment and direct sun.
- The caps are small enough to choke a toddler, so keep them tied on.
- The legs stick out 23 mm past the boards on every side.

## The topology optimisation

![From the space allowed to the finished leg](renders/optimisation.png)

The leg started as a full 160 x 180 mm plate. A SIMP optimiser (written for this, in
[`topopt.py`](topology-optimisation/topopt.py)) then moved a fixed amount of plastic to where it made the leg stiffest,
for six loads at once: the levels above, the shelf's own load, sway both ways, and a push on either hook.

- The optimiser kept 18 % of the plate for the tall leg and 27 % for the short one.
- I redrew the result as clean tapered bars (21 % and 31 %), which are easier to print and to edit. For the same loads they bend
  between 26 % less and 25 % more than the raw result, depending on the load.
- A tall leg weighs 124 g. The same plate, solid, would weigh about 510 g in PETG.

Then the finished 3D shape was checked. The target was a factor of 2.5, with 10-year loads at 35 °C and 1.4 times an even
share of the weight on one leg:

| Check | PETG, 80 kg rack | PLA, 40 kg rack |
| --- | --- | --- |
| Tall leg, 10 years at 35 °C | 2.9 (buckling) | 2.55 (buckling) |
| Short leg, 10 years at 35 °C | 5.7 | 2.96 |
| 5 kg sideways push on one leg | 4.7 | 6.9 |
| 8 kg kick at mid height | 3.8 | 7.6 |

A second, separate 3D model ([`check_leg3d.py`](topology-optimisation/check_leg3d.py)) was used to cross-check the buckling, and
[`rack_checks.py`](topology-optimisation/rack_checks.py) has the sag, sway and tipping sums. The 10-year figures are
extrapolated from short tests, and filaments vary. Not checked: knocks from drops, damp, bad layer bonding, and the wall anchors.

## Folders

| Folder | What is in it |
| --- | --- |
| [`stl/`](stl/) | Print files, for 15 mm and 18 mm boards |
| [`3mf/`](3mf/) | Legs and feet with their print settings |
| [`step/`](step/) | The legs and a whole rack, for Fusion or any other CAD |
| [`cad/`](cad/) | The parametric source, in Partdown (Claude's 3D Builds), with the stress tests |
| [`topology-optimisation/`](topology-optimisation/) | The optimiser, its results and the checks |

## En español: para llevar a la maderería

> Tableros de **MDP melamínico de 15 mm**, cortados a **60 x 30 cm**, todos iguales y a escuadra, con canto en los cuatro lados.
> De una lámina de 2,44 x 1,83 m salen 24, y de media lámina salen 12.

- Cuatro patas por tablero, impresas **macizas**: 6 paredes y 100 % de relleno.
- Peso total máximo, con tableros: **80 kg en PETG, 40 kg en PLA+**, y hasta 15 kg por tablero.
- Pon un amarre plástico de 4,8 mm en cada unión, y desde tres tableros amarra la estantería a la pared.
- Es un diseño revisado en el computador que nadie ha impreso ni cargado todavía. Prueba primero el ajuste.

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Designed with AI help (Claude).
