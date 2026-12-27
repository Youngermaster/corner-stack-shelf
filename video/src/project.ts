/** What this video is about: names, links, thumbnail words, the parts card, the YouTube text. */
import { Project } from "./kit/types";

export const PROJECT: Project = {
  slug: "corner-stack",
  name: "Corner Stack",
  titleLines: ["Corner Stack"],
  kicker: "Full build guide",
  author: "Juan Manuel Young Hoyos",
  handle: "jmyounghoyos",
  org: "jmyounghoyos",
  repo: "github.com/Youngermaster/corner-stack-shelf",
  links: [
    { what: "Print files, manual, CAD", url: "github.com/Youngermaster/corner-stack-shelf" },
    { what: "Printables", url: "www.printables.com/model/1979695" },
  ],
  hero: "hero",
  map: "map",
  thumb: { lines: ["BOARDS +", "PRINTED", "CORNERS"], badge: "NO SCREW SHOWS" },
  parts: {
    items: [
      ["part-board", "4", "boards"], ["part-short", "6", "short legs"], ["part-tall", "8", "tall legs"], ["part-rear-left", "2", "rear legs"],
      ["part-guide", "1", "drill guide"], ["part-screw", "68", "screws"], ["part-wallscrew", "2", "wall screws"], ["part-washer", "2", "washers"],
    ],
    footer: "boards 600 x 300 x 15 mm · screws 3.5 x 25 mm · and two fixings for your wall",
  },
  youtube: {
    titles: [
      "A shelf from plain boards and 3D printed corners (no screw shows)",
      "Corner Stack: 3D printed shelf legs, full build guide",
      "4 boards, 16 printed legs, 1 shelf: how to build it",
    ],
    about:
      "Corner Stack is a shelf made of plain melamine boards and 3D printed corner legs. You build it upside down, so every screw ends up hidden.\nPrint files, CAD and the assembly manual (PDF) are free, CC BY 4.0.\n\nThe weight limits are calculated: 80 kg for the whole rack in PETG and 15 kg per shelf. Load yours little by little, fix it to the wall, and never use it as a step.",
    partsLine:
      "Parts: 4 boards of 600 x 300 x 15 mm (melamine MDP, edge banding on all sides), 16 printed legs (about 1.6 kg of PETG), 68 drywall screws 3.5 x 25 mm, 2 wall screws with washers and the right fixing for your wall.",
    tags: "3d printed shelf, shelf legs, melamine shelf, petg, 3d printed furniture, drill guide, topology optimization, diy shelf, printables, ender 3 v3 ke",
  },
};
