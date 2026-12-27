/**
 * The whole video as data. A `slot` is a piece of your footage: it shows a placeholder until
 * footage/<id>.mp4 exists. A `card` is drawn in code. The build steps come from the assembly manual
 * (docs/manual/steps.json), so the video and the manual cannot drift apart.
 *
 * To finish the edit: drop clips into footage/, run `pnpm sync`, then set `in` / `out` (seconds
 * inside the clip) in TRIMS here.
 */
import stepsJson from "../../docs/manual/steps.json";
import { Seg, Step, card, slot, stepSegments } from "./kit/types";

/** What to film and what to say for each manual step. */
const SHOTS: Record<string, [film: string, say: string]> = {
  T1: ["Guide pushed onto the corner of the offcut, both fences touching, three holes drilled", "Before you print sixteen legs, print one. The guide sits on the corner and gives you three holes."],
  T2: ["Leg on its top, offcut on the foot, three screws in, close-up of the heads flush", "Three screws into the foot. Snug, and flush."],
  T3: ["Long bit through the leaning hole, tape on the bit, then two screws. Turn the piece over: the top face is clean", "Two more lean into the board above. If nothing cracks and nothing comes through, print the rest."],
  A1: ["Hand writes the number and the rear edge on the underside of a board", "Three of the four boards get holes. Mark the underside and the rear edge."],
  A2: ["One corner in full, then a fast cut of the other corners", "Same guide, twelve corners. Put scrap underneath, or the melamine chips."],
  A3: ["Close-up: widen one hole, drop a screw in, slide a finger over the head", "Widen the mouths. The next leg stands on these screws, so they have to be flush."],
  B1: ["Blanket on the floor, best board face down, wide shot", "Now build it upside down, starting with the top."],
  B2: ["Four legs set on the corners, then the camera on the two pads at the rear edge", "The two legs with a pad go at the rear. That is where the wall screws will sit."],
  B3: ["Long bit going down along the leg, tape stopping at the plastic; show that the drill does not fit inside the leg", "You need a long bit here, because the drill does not fit inside the leg. Twelve millimetres deep, no more."],
  B4: ["Two screws in one leg, then all four legs done", ""],
  C1: ["Board lowered onto four feet, all twelve screws started, then tightened", "The next board goes on the feet. Start all twelve screws, then tighten."],
  C2: ["Four tall legs on, covering the screw heads", "And the next legs cover the screws. That is the whole trick."],
  D1: ["The same again, fast: board on", "Same again."],
  D2: ["The same again, fast: legs on", ""],
  E1: ["The last board, fast", ""],
  E2: ["The four short legs, the last screw in slow motion", "Last four legs. Sixty-eight screws, and you will not see one of them."],
  F1: ["Two people, one at each end, hands on the boards. Lift, turn in the air, set down", "Turning it over takes two people. Hold the boards, not the legs."],
  F2: ["Push down on each corner: no rocking. Slide it to the wall, pads touching", "Check that it does not rock."],
  G1: ["Pencil through the wall hole, close-up from the front", "Mark the wall through the two rear legs."],
  G2: ["Pipe and cable check, drilling, the fixing pushed in flush", "Use the right fixing for your wall. In plasterboard, never an ordinary plug."],
  G3: ["Long screwdriver from the front, washer on, screw going snug", "Snug is enough. Do not skip this: a tall rack tips with a light pull."],
};

/** Trims for step clips once the footage exists: seconds inside the clip. Example: a1: { in: 2, out: 14 }. */
const TRIMS: Record<string, { in?: number; out?: number; mute?: boolean }> = {};

const CHAPTER: Record<string, [name: string, makes: string]> = {
  T: ["Fit test", "one leg, one corner"],
  A: ["Drill the boards", "36 holes with the guide"],
  B: ["Top board", "face down, four legs"],
  C: ["Board 3", "12 screws, four tall legs"],
  D: ["Board 2", "the same again"],
  E: ["Board 1", "the last four legs"],
  F: ["Turn it over", "two people"],
  G: ["Fix it to the wall", "two screws, do not skip"],
};

/** Steps that repeat something you have already seen are short. */
const SHORT: Record<string, number> = { b4: 7, d1: 6, d2: 5, e1: 5, e2: 8, a1: 8 };

const builds = stepSegments(stepsJson as Step[], { shots: SHOTS, chapters: CHAPTER, noCard: ["D", "E"], trims: TRIMS }).map((s) =>
  s.kind === "slot" && SHORT[s.id] ? { ...s, secs: SHORT[s.id] } : s,
);

export const TIMELINE: Seg[] = [
  slot({ id: "hook", chapter: "Intro", secs: 12, film: "The finished shelf with your things on it, slow slide from one side to the other, end on a close-up of a corner", say: "Plain boards from the wood shop, sixteen printed corners, and not one screw in sight. Here is how to build it." }),
  card("title", "Intro", "title", "Corner Stack", "Full build guide", 5),
  card("how", "How it works", "sequence", "Built upside down", "each set of legs covers the last screws", 13, "You build it upside down. A board, four legs, the next board. Every set of legs hides the screws you have just driven."),
  card("limits", "How it works", "limits", "What it can carry", "calculated, not measured: load it little by little", 10, "Printed in PETG: eighty kilos for the whole rack, fifteen per shelf. That is calculated, so load it little by little. And it is not a step."),
  card("parts", "Parts", "parts", "What you need", "4 boards", 10, "Four boards, sixteen legs, a drill guide and sixty-eight ordinary drywall screws. The files and the manual are free, link below."),
  slot({ id: "woodshop", chapter: "Parts", title: "The boards", secs: 9, pic: "sheet", film: "The boards as they come from the shop: stack them and run a finger down the edges. No faces, names or prices in the picture", say: "Have them all cut in one go, with banding on all four edges. They must be the same size." }),
  slot({ id: "print", chapter: "Parts", title: "The legs", secs: 12, pic: "plate1", film: "Timelapse of a leg from the bed to the top, then the finished legs in a row", say: "No supports, and plenty of plastic in every leg. This is the slow part, so start with it." }),
  ...builds,
  slot({ id: "load", chapter: "Load it", title: "Little by little", secs: 12, film: "Light things first, heavy things on the lowest board, a look at the legs from close by. Then the limit written on the back", say: "Start light, heavy things at the bottom, and look at the legs again the next day." }),
  slot({ id: "outro", chapter: "Load it", secs: 10, film: "You next to the shelf, or the hook shot from the other side", say: "One, two, five or seven boards: it is the same guide and the same legs. The table is in the manual." }),
  card("end", "Load it", "end", "Build your own", "", 10, "Everything is free on GitHub and Printables. If you build one, show me."),
];
