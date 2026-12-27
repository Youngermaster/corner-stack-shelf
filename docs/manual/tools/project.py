"""What this manual is about. Everything project-specific that the shared tools need lives here."""
NAME = "Corner Stack"
SUBTITLE = "A shelf from plain boards and printed corner legs, screwed together upside down so that no screw shows"
SUMMARY = ("This manual builds the **four-board rack**: 600 x 300 mm boards, 0.74 m high, 16 printed legs and 68 screws. "
           "[What changes with another number of boards](#other-racks) is at the end.\n\n"
           "> **Status: designed and checked on the computer. Nobody has printed or loaded it yet.** Print one leg and do the "
           "[fit test](#t--fit-test-one-leg-one-corner) first, load the finished rack little by little, and have someone "
           "qualified check it before you rely on it.")
AUTHOR = "Juan Manuel Young Hoyos"
HANDLE = "jmyounghoyos"
HANDLE_URL = "https://github.com/Youngermaster"
ORG = ""
BRANCH = "main"
BYLINE = "Designed with AI help (Claude) and written by"
VERSION = "0.9"
PLACE_DATE = "Medellín, December 2026"
REPO = "https://github.com/Youngermaster/corner-stack-shelf"
KEYWORDS = "shelf, 3D printing, melamine, furniture, corner leg"
PDF = "corner-stack-assembly-manual.pdf"
STEP = "step/rack_4_boards.step"

LINKS = [
    ("Files", REPO, "Print files, CAD, the checks and this manual"),
    ("Printables", "https://www.printables.com/model/1979695", "The same print files on Printables"),
]
FACTS = [("Rack", "4 boards of 600 x 300 x 15 mm, 16 printed legs, 68 screws"), ("Licence", "CC BY 4.0")]

CONTENT_MODULES = ["content"]
SHOT_MODULES = ["shots"]

WOOD, LEG, GUIDE = "#d6a76e", "#474c53", "#d9713a"
COLORS = [
    ("board", WOOD), ("piece", WOOD), ("scrap", "#dcc8a8"), ("leg", LEG), ("rear", LEG), ("spacer", LEG),
    ("guide", GUIDE), ("screw", "#2e9e4f"), ("lean", "#2e9e4f"), ("wallscrew", "#f0a500"), ("washer", "#e9edf1"),
    ("plug", "#b8433a"), ("bit", "#aab3bb"), ("holder", "#7d868f"), ("chuck", "#55606a"), ("wall", "#d3cec5"),
    ("skirting", "#f4f2ee"), ("blanket", "#a9b7c4"), ("tape", "#e0b03a"), ("card", "#f0a500"),
]
# lamps from above, so that the boards read as flat surfaces
LIGHTS = (((0.5, 1.6, 1.3), 0.75), ((-1.4, 0.2, 1.0), 0.42), ((1.2, -0.6, 1.2), 0.3))


def extra_parts(parts):
    import hardware                      # needs numpy and PyVista: only the pictures do
    return hardware.extra_parts(parts)
