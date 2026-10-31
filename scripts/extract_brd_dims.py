#!/usr/bin/env python3
"""Extract enclosure-relevant dimensions from an EAGLE .brd (XML) file.

Prints the board outline (layer 20), placed mounting holes, and edge connectors, in board
coordinates AND relative to the outline centre, which is how plan.md / Params use them.

Source used 2026-10-31 (not committed; third-party file, fetch it again when needed):
  gh api "repos/Makerfabs/ESP32-S3-Parallel-TFT-with-Touch-4.3inch/contents/hardware/ESP32-S3%20Parallel%20TFT%20with%20Touch%204.3%E2%80%9C%20V3.1.brd" \
      -H "Accept: application/vnd.github.raw" > v31.brd
  python3 -I scripts/extract_brd_dims.py v31.brd

.brd is 2D: component HEIGHTS and PCB thickness are not in it. Measure those.
"""
import math
import re
import sys
import xml.etree.ElementTree as ET

b = ET.parse(sys.argv[1]).getroot().find("drawing/board")
xs, ys = [], []
for w in b.find("plain").iter("wire"):
    if w.get("layer") == "20":
        xs += [float(w.get("x1")), float(w.get("x2"))]
        ys += [float(w.get("y1")), float(w.get("y2"))]
cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
print(f"Outline {max(xs) - min(xs):.2f} x {max(ys) - min(ys):.2f}  centre=({cx:.3f},{cy:.3f})")

pkgs = {(l.get("name"), p.get("name")): p for l in b.find("libraries") for p in l.find("packages")}
hole_pkgs = {k for k, p in pkgs.items() if any(float(pd.get("drill") or 0) >= 2.0 for pd in p.iter("pad"))}
edge = re.compile(r"USB|SD|RST|BOOT|BAT|SPK|^J\d", re.I)
for e in b.find("elements"):
    key = (e.get("library"), e.get("package"))
    x, y = float(e.get("x")), float(e.get("y"))
    if key in hole_pkgs:
        d = max(float(pd.get("drill")) for pd in pkgs[key].iter("pad"))
        print(f"HOLE {e.get('name'):4} drill={d}  rel=({x - cx:+.3f},{y - cy:+.3f})")
    elif edge.search(e.get("name")):
        print(f"PART {e.get('name'):10} pkg={e.get('package'):22} rel=({x - cx:+.3f},{y - cy:+.3f}) rot={e.get('rot', 'R0')}")
