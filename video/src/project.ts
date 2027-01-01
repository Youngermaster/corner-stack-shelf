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
  thumb: { lines: ["3 BOARDS +", "PRINTED", "LEGS"], badge: "NO SCREW SHOWS" },
  parts: {
    items: [
      ["part-board", "3", "boards"], ["part-tall", "6 + 4", "corner legs"], ["part-middle-tall", "4 + 2", "middle legs"], ["part-rear-left", "2", "rear legs"],
      ["part-guide", "2", "drill guides"], ["part-screw", "72", "screws"], ["part-wallscrew", "2", "wall screws"], ["part-washer", "2", "washers"],
    ],
    footer: "boards 1200 x 400 x 15 mm · tall + short legs · screws 3.5 x 25 mm · two fixings for your wall",
  },
  youtube: {
    titles: [
      "A shelf from plain boards and 3D printed legs (no screw shows)",
      "Corner Stack: 3D printed shelf legs, full build guide",
      "3 boards, 18 printed legs, 1 shelf: how to build it",
    ],
    about:
      "Corner Stack is a 1.2 m shelf made of three plain melamine boards and 3D printed legs. You build it upside down, so every screw ends up hidden.\nPrint files, CAD and the assembly manual (PDF) are free, CC BY 4.0.\n\nThe weight limits are calculated: 15 kg per board, spread out, with PETG legs. Load yours little by little, fix it to the wall, and never use it as a step.",
    partsLine:
      "Parts: 3 boards of 1200 x 400 x 15 mm (melamine MDP, edge banding on all sides), 18 printed legs and 2 drill guides (about 2.1 kg of PETG), 72 drywall screws 3.5 x 25 mm, 2 wall screws with washers and the right fixing for your wall.",
    tags: "3d printed shelf, shelf legs, melamine shelf, petg, 3d printed furniture, drill guide, topology optimization, diy shelf, printables, ender 3 v3 ke",
  },
};
