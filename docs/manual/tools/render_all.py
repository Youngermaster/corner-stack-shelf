# Shared build file, copied in from a toolkit: an edit made here is lost at the next update.
"""Draws every picture of the manual: render_all.py <mesh dir> <picture dir> <repo root>."""
import importlib
import sys

import project
import scene

mesh, out, root = sys.argv[1:4]
P = scene.load(mesh)
for name in project.SHOT_MODULES:
    importlib.import_module(name).render(P, out, root)
