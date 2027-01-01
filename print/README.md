# Print the rack of three 120 x 40 cm boards

**Status: sliced and calculated, not printed.** Every hour, gram and hole size here comes from OrcaSlicer 2.5.4 or from the G-code it made. The six project files were sliced as they are here, without warnings. No leg has been printed with these settings.

**Short answer:** print everything, the drill guide too, with a **0.6 mm nozzle, 0.3 mm layers and 4 walls** in ELEGOO Rapid PETG. The whole set, 18 legs and two guides, drops from about 101 to 54 hours, and the thin parts of the legs stay solid. The short legs, which carry everything, are printed solid all through.

> **One rule: the leg of the fit test must have the same nozzle, filament and settings as all the others.** Change one of them later and you print the fit test again.

## Faster: a bigger nozzle, one table at a time

[`3mf-bigger-nozzle/`](3mf-bigger-nozzle/) has the same 18 legs for a **0.8 or a 1.0 mm nozzle**, sorted by table, in one folder per nozzle: [`nozzle-0.8/`](3mf-bigger-nozzle/nozzle-0.8/) and [`nozzle-1.0/`](3mf-bigger-nozzle/nozzle-1.0/). Use one folder for the whole rack. Start with table 1 on its short legs and add the others when you like.

| | On the bed | 0.8 mm | 1.0 mm |
| --- | --- | --- | --- |
| A | Test: two flat slices of a leg | 28 min | 23 min |
| B | Table 1: 4 short corner legs, solid | 6.2 h | 5.3 h |
| C | Table 1: 2 short middle legs, both drill guides | 4.4 h | 4.2 h |
| D | Table 2: 4 tall corner legs, two with the wall hole | 7.9 h | 7.2 h |
| E | Tables 2 and 3: 2 tall middle legs, **print it twice** | 4.5 h | 4.6 h |
| F | Table 3: 4 tall corner legs | 7.8 h | 6.6 h |
| | **All, at a flow of 18 mm³/s** | **35 h, 2.14 kg** | **32 h, 2.10 kg** |
| | All, at 12 mm³/s | 46 h | 43 h |

**Changed for the 1.0 mm nozzle on 29 December 2026.** The first B hit the nozzle near the top, where the short legs turn into solid blocks filled to 101 %. B to F now have new settings: internal solid infill flow 0.9, reduce infill retraction off, Z hop 0.8 mm, and at least 28 s per layer. D also prints 0.3 mm layers from 168 to 216 mm, where the legs lean outward, and turns the fan up earlier there. The 0.8 mm files still have the old settings. **Check Z hop after you pick your own printer preset:** it can go back to 0.2.

**The flow of 18 mm³/s is not proven on this printer.** If the extruder clicks or the walls have gaps in A, set the filament's *Max volumetric speed* to 12 before you slice the rest.
**The 1.0 mm nozzle prints 0.5 mm layers, and nobody has calculated legs like that.** Up to two tables (40 kg with the boards) the solid short legs meet the target even if such layers bond only half as well. Look at the first legs before you print table 3.

### The test, A

1. **The big slice is a foot.** Lay it on a corner of a board's underside, 2 mm in from both edges. Drill through its three holes with the 2.5 mm bit, take it off, and open the holes in the board to 4 mm. Hold the slice against the other face and drive three screws through the board into it. They should pull tight without a crack.
2. **The small slice is the top of a leg.** Lay it on a board's underside and drill along its leaning hole, 12 mm into the board at most. The head must sit in its seat, and the point must not come out.
3. **Break the thin fin** of the small slice with pliers. A ragged break is good. If it splits cleanly along a layer, the layers bond badly: print hotter or slower, and test again.

### The tables

1. **Table 1:** draw the lines for the middle legs (552, 600 and 648 mm). Drill the 12 corner holes for table 2 now, with the big slice as a template. Then screw the short legs on, 2 mm in from both edges, two screws each.
2. **Table 2:** take the short legs off again (two screws each), because they cover the holes. Drive the 12 screws up into the feet of the tall legs and put the short legs back. The top board gets no holes. Fix the rack to the wall.
3. **Table 3 goes in at the bottom.** The short legs come off, the new tall legs take their place, and the new board goes under them with the short legs.

**Keep each board under 5 kg, near the ends, until its middle legs are on.** With four legs, a board this long sags.

## The nozzles compared

| | 0.4 mm, as before | 0.4 mm, fast | **0.6 mm** | 0.8 mm |
| --- | --- | --- | --- | --- |
| Filament, flow limit | PETG, 8 mm³/s | Rapid PETG, 12 | **Rapid PETG, 12** | Rapid PETG, 12 |
| Layers | 0.2 mm | 0.2 mm | **0.3 mm** | 0.4 mm |
| Walls | 5 (2.0 mm) | 5 (2.0 mm) | **4 (2.5 mm)** | 3 (2.5 mm) |
| Short corner leg | 4.5 h, 82 g | 4.1 h, 82 g | **2.5 h, 98 g** | 2.1 h, 98 g |
| Tall corner leg | 6.3 h, 111 g | 5.9 h, 111 g | **3.7 h, 115 g** | 2.8 h, 115 g |
| Short middle leg | 5.0 h, 98 g | 4.5 h, 98 g | **2.7 h, 116 g** | 2.4 h, 116 g |
| Tall middle leg | 6.9 h, 130 g | 6.4 h, 130 g | **3.9 h, 134 g** | 3.1 h, 135 g |
| Corner guide | 1.4 h, 29 g | 1.2 h, 29 g | **0.7 h, 31 g** | 0.6 h, 31 g |
| Middle guide | 1.2 h, 24 g | 1.1 h, 24 g | **0.6 h, 26 g** | 0.5 h, 26 g |
| **Whole set, same 9 prints** | **101 h, 2.0 kg** | **84 h, 2.0 kg** | **54 h, 2.1 kg** | **46 h, 2.1 kg** |
| Lines across the 4.2 mm wing | 10 | 10 | **7** | 5 |
| Wing filled with plastic | 97 % | 97 % | **96 %** | 95 % |
| Foot holes, 2.8 mm | 2.8 | 2.8 | **2.8** | 2.8 |
| Leaning holes, 4 mm | 4.0 | 4.0 | **4.0** | 4.0 |
| Guide holes, 4.3 mm | 4.3 | 4.3 | **4.3** | 4.3 |
| Wall hole, 5.2 mm, lying on its side | 5.0 | 5.0 | **4.9** | 4.8 |

The legs have 60 % infill, the guides 30 %. With 0.6 and 0.8 mm the short legs have 100 %, see Strength. Grams include a brim round the legs. The hole sizes are the paths of the nozzle: real holes come out smaller, and a wide nozzle shrinks them more.

- **The filament alone does not solve it.** With 0.4 mm, a flow limit of 18 instead of 12 saves only 4 %: the time goes into many short lines. Wider lines mean fewer of them.
- **Why not 0.8:** it needs 0.4 mm layers to be that fast. Creality gives [0.1 to 0.35 mm](https://m.media-amazon.com/images/I/B1oOoPHSaIL.pdf) for this printer, and the screw seats get coarse steps.
- **1.0 mm:** about an hour faster than 0.8 on four tall legs, no more: by then the hotend sets the pace. OrcaSlicer has no KE profile for it, and nobody has calculated legs with 0.5 mm layers.
- **0.2 mm:** for small letters and miniatures, never for these legs.

**Strength.** The legs were calculated for 0.2 mm layers from a 0.4 mm nozzle. Here the walls are thicker, a tall leg carries about 4 % more plastic, and the wing is just as solid: the 1 % is the rounder edge of a wider line. The layer is still half the nozzle, as before; [one test in PLA](https://www.cnckitchen.com/blog/the-influence-of-layer-height-on-the-strength-of-fdm-3d-prints) found that bonding between layers gets worse above that. Nobody has measured it for these legs, so two things make up for it:

- **The short legs are solid** (100 % infill).
- **The rack stays under 60 kg**, boards included. That is three boards with 15 kg on each. The legs then pass the 10-year checks even if thick layers bond as badly as the stress tool fears (lowest factor 2.9). A light kick passes only just (2.5).

## What to print, in this order

Change the nozzle and calibrate first (below). The files hold all the settings.

| | File in `3mf/` | Times | On the bed | Each |
| --- | --- | --- | --- | --- |
| 1 | `00-fit-test-short-corner-leg-and-guide` | 1 | 1 short corner leg, the corner guide | 3 h 13 min, 129 g |
| | **Stop: do the [fit test](../docs/manual/README.md#t--fit-test-one-leg-one-corner)** | | | |
| 2 | `01-three-short-corner-legs` | 1 | 3 short corner legs | 6 h 49 min, 293 g |
| 3 | `02-two-short-middle-legs-and-middle-guide` | 1 | 2 short middle legs, the middle guide | 5 h 55 min, 258 g |
| 4 | `03-two-tall-corner-legs-print-3-times` | 3 | 2 tall corner legs | 5 h 59 min, 230 g |
| 5 | `04-two-rear-legs-with-the-wall-hole` | 1 | rear left, rear right | 6 h 03 min, 234 g |
| 6 | `05-two-tall-middle-legs-print-2-times` | 2 | 2 tall middle legs | 6 h 49 min, 268 g |

- **Spools: 2.14 kg in all. Two 1 kg spools give everything but the last print.** Never change the spool in the middle of a leg: the pause can leave a weak layer.

| Spool | Files | Weight |
| --- | --- | --- |
| 1 | `00`, `01`, `02` and `04` | 914 g |
| 2 | `03` three times, `05` once | 959 g |
| A third one, PETG of any brand | `05` again | 268 g. Do a fit test with this PETG too |

- **In the preview**, look at a layer at mid height: about 7 lines side by side in each wing, no gaps. Cut the brim off the foot.
- **Do not mix** these legs with 0.2 mm ones on one level: tall legs come out 0.1 mm lower here.
- If the 4 mm bit does not pass the guide, turn it through by hand. For 5 mm wall screws, pass a 5 mm bit through the rear legs first; 4.5 mm ones fit as they are.

## Other plates

[`3mf/plates/`](../3mf/plates/) has the same legs, four at a time or lying down, for 0.4, 0.6 and 0.8 mm nozzles. Those prints take up to 16 hours, and they hold walls, infill and layers, but no speeds or filament. The [main page](../README.md#standing-or-lying-down) says when lying down is better.

## Will the nozzle fit?

**Look before you unscrew anything for good.** Creality sells an [M6, 23 mm nozzle](https://store.creality.com/products/hardened-steel-brass-nozzle) for the K1, K1 Max and Ender-3 V3 KE, so a K1 kit that names the KE should fit. But [a KE owner reports](https://forum.creality.com/t/noozle-in-ender-3-v3-ke/34021) that later KEs came with the "Unicorn" nozzle, one long piece with its own tube. Those need Unicorn nozzles. The new nozzle must have the same thread and length as the one you take out.

If yours is a Unicorn, use the two `fallback` presets with your 0.4 mm nozzle (84 hours), or buy a 0.6 mm Unicorn nozzle.

## Change the nozzle

The [manual](https://m.media-amazon.com/images/I/B1oOoPHSaIL.pdf), page 19, asks for a hot nozzle and a held heating block. The rest is common practice.

1. Unload the filament. Heat the nozzle to 240 °C. It burns: use tools and gloves.
2. Pull off the silicone cover. Stay away from the heater wires, metal can short them.
3. **Hold the heating block with one wrench** and unscrew the nozzle with the other. If the block turns, it breaks wires or the thin tube above it.
4. Compare the two nozzles. Screw the 0.6 mm one in straight, then snug it up **hot**, still holding the block. Snug, not hard: brass strips.
5. Load the filament, push some through, wait five minutes. Plastic at the thread means it leaks: tighten it a little, hot.
6. Put the cover back and wipe the tip clean. A blob on it spoils the levelling.

## Calibrate again

Dry the spool first: 60 °C for 8 hours. Then, in [the order OrcaSlicer advises](https://www.orcaslicer.com/wiki/guides/calibration_guide.html), with its Calibration menu:

| Step | Start value | What to do |
| --- | --- | --- |
| 1. Z offset and levelling | | Run the printer's own calibration, then watch a first layer: 0.3 mm thick, lines touching |
| 2. Temperature | 250 °C, bed 75 °C | Of two that look equally good, take the hotter one: it bonds better |
| 3. Maximum flow | 12 mm³/s | Find where the walls get worse, then set [10 to 20 % less](https://www.orcaslicer.com/wiki/calibration/volumetric_speed_calib.html). If that is under 12, use the lower number |
| 4. Pressure advance | 0.035 | A new value for every nozzle size |
| 5. Flow ratio | 0.99 | Too low leaves gaps in the wings, too high closes the holes |

Put the results in the filament preset, and **choose that filament in each project file before you slice**. A higher limit makes the set a little faster, but faster plastic is colder and can bond worse. If the test allows it, decide before the fit test.

## Import the presets

The project files work without this. It is for parts you arrange yourself.

1. In OrcaSlicer's printer list, tick **Creality Ender-3 V3 KE, 0.6 mm nozzle**. The presets build on it.
2. File > Import > Import Configs, and choose the files in `presets/`.
3. Pick the printer `KE 0.6 mm brass nozzle`, the filament `Rapid PETG - 0.6 nozzle` and the process `Shelf legs 0.30mm - 0.6 nozzle`, or `Shelf drill guide ...` for the guides. **For the short legs, set the infill to 100 %.**
4. To send prints over the network, type your printer's address into the new printer preset. The files hold none.

They load without errors in OrcaSlicer 2.5.4's command line. The import window itself has not been tried.

## Where the numbers come from

| Number | Source | Sure? |
| --- | --- | --- |
| KE profiles for 0.2, 0.4, 0.6 and 0.8 mm | OrcaSlicer 2.5.4 | yes |
| 250 °C | OrcaSlicer's preset for this filament. Published ranges: [220 to 250](https://simplyprint.io/filaments/elegoo/rapid-petg), [230 to 260](https://forum.bambulab.com/t/elegoo-rapid-petg-filament/48209), [240 to 270](https://plahunter.pages.dev/data-sheets/elegoo/petg-rapid-petg) | calibrate; your spool's label comes first |
| Bed 75 °C | Published ranges: 75 to 91, 70 to 90, 65 to 70, same pages | calibrate |
| Dry 60 °C, 8 h | [ELEGOO's shop](https://us.elegoo.com/products/rapid-petg-filament-1-75mm-colored-1kg), read as a search extract | fairly |
| 600 mm/s | [ELEGOO](https://www.elegoo.com/products/rapid-petg-filament-1-75mm-colored-1kg), for the filament. These legs print at 40 to 65 mm/s: the melting sets the pace | |
| 12 mm³/s | **Our assumption**, between OrcaSlicer's presets for Creality's PETG on the KE (9) and for Rapid PETG (18). We found no measured limit for the KE | **calibrate** |
| Pressure advance, fan 20 to 40 %, speeds | **Our assumption** | **calibrate** |
