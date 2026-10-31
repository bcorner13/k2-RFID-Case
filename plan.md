# Plan — k2-RFID-Case

**Status: DRAFT — NOT APPROVED. Execution is forbidden until Bradley approves (PROJECT_BOOTSTRAP Step 3/5).**
Blocked on the open questions in `intent.md` (RFID module, power source). Those decide the
foot/head geometry, so the parameters below cover the board enclosure only.

Strategy: **rebuild, don't retrofit.** `ExternalCase.FCStd` (Feb 2026) has 48 audit issues:
unbound literals, three face-attached sketches, and a Spreadsheet instead of a VarSet.
Rebinding it in place would still leave the face-attachment topology. The plan is to build a
new `RFIDCase.FCStd` that follows the standards from the first feature, using ExternalCase
as a visual and dimensional reference only. ExternalCase is kept, not edited.

Board reference numbers below were **measured from the STEP bounding box** in
`K2-RFID-Case.FCStd` (A2plus assembly) on 2026-10-30. Check them with calipers before the first print.

## PARAMETERS

All in `Params.FCStd` → `VarSet`, referenced as `<<Params>>#VarSet.Name`.

| Name | Type | Default | Group | Meaning |
|---|---|---|---|---|
| BoardLength | Length | 106.1 mm | Board | PCB+LCD envelope, X (STEP bbox) |
| BoardWidth | Length | 68.3 mm | Board | PCB+LCD envelope, Y (STEP bbox) |
| BoardStackHeight | Length | 16.9 mm | Board | PCB bottom to glass top (STEP bbox) |
| BoardHoleSpanX | Length | 98.0 mm | Board | M3 hole centers, X (from standoff placements) |
| BoardHoleSpanY | Length | 60.0 mm | Board | M3 hole centers, Y |
| StandoffHeight | Length | 8.0 mm | Mounting | Hex standoff body length |
| StandoffAcrossFlats | Length | 5.5 mm | Mounting | M3 hex standoff AF |
| WallThick | Length | 2.4 mm | Shell | Shell side wall (CAD_STANDARDS 2–3 mm) |
| FloorThick | Length | 2.4 mm | Shell | Bottom tray floor |
| TopThickness | Length | 11.0 mm | Shell | Top shell pad (migrated from ExternalCase spreadsheet; re-derive) |
| BezelLip | Length | 2.0 mm | Shell | Bezel overlap past the active display area |
| CornerRadius | Length | 6.0 mm | Shell | Plan-view outer corner radius |
| EdgeFillet | Length | 1.0 mm | Shell | Outer edge fillet |
| ScreenActiveW | Length | TBD | Screen | Active-area width (measure) |
| ScreenActiveH | Length | TBD | Screen | Active-area height (measure) |
| BoardPocketClearance | Length | 0.3 mm | Clearance | PCB/LCD to inner wall, per side |
| ScreenOpeningClearance | Length | 0.2 mm | Clearance | Glass edge to bezel opening, per side |
| ShellLipClearance | Length | 0.25 mm | Clearance | Top/bottom shell lip-in-groove fit |
| BoltHoleClearance | Length | 0.3 mm | Clearance | M3 screw through-hole, on diameter |
| PortCutoutClearance | Length | 0.5 mm | Clearance | USB-C plug overmold to cutout, per side |
| ShellLipHeight | Length | 2.0 mm | Shell | Alignment lip height |
| ShellLipWidth | Length | 1.2 mm | Shell | Alignment lip width |
| GripWidth | Length | TBD | Grip | Narrow grip section width (after intent Q1/Q2) |
| FootLength / FootWidth / FootHeight | Length | TBD | Foot | RFID/battery head (after intent Q1/Q2) |

One clearance Param per mating interface. None of them is reused across interfaces (global rule 4).

## FEATURE TREE

`RFIDCase.FCStd`, one Body per printed part. Every sketch is attached to a datum plane.

**Body `BottomTray`**
1. Datum `TrayFloorPlane` = XY (offset 0)
2. Sketch `TrayOutline` on `TrayFloorPlane`: rounded rectangle = board envelope + 2×(BoardPocketClearance + WallThick)
3. Pad `TrayShell` = FloorThick + StandoffHeight + BoardStackHeight − TopThickness (derived expression)
4. Datum `TrayFloorTopPlane` offset FloorThick
5. Sketch `BoardPocket` on `TrayFloorTopPlane` → Pocket (inner cavity)
6. Sketch `StandoffBosses` (4 points, BoardHoleSpanX/Y, symmetric about origin) → Pad bosses
7. Hole `StandoffHoles` from the boss sketch points (Diameter = 3 + BoltHoleClearance)
8. Sketch `UsbCutout` on a side datum plane → Pocket
9. Datum `TrayLipPlane` at tray top → Sketch `LipGroove` → Pocket (groove ShellLipHeight + ShellLipClearance)
10. Fillets: EdgeFillet

**Body `TopBezel`**
1. Datum `BezelBasePlane` at tray top
2. Sketch `BezelOutline` (same outline Params as TrayOutline) → Pad TopThickness
3. Datum `BezelFacePlane` → Sketch `ScreenOpening` (ScreenActive + 2×BezelLip + ScreenOpeningClearance) → Pocket ThroughAll
4. Sketch `Lip` on `BezelBasePlane` → Pad ShellLipHeight
5. Screw bosses/holes aligned to the tray bosses
6. Fillets: EdgeFillet

**Grip and foot sections:** added after the intent questions are answered. Plan revision 2.

Everything is centred on (0,0,0) (CAD_STANDARDS print-bed centring).

## CONSTRAINT STRATEGY

* Each delivered as a `macros/K2R-NN-*.FCMacro`, idempotent (wipe + re-add constraints).
* Outlines use **Symmetric** about the sketch origin. No absolute positions, so changing a Param
  re-centres instead of shifting.
* Every dimensional constraint is bound via `setExpression` to `<<Params>>#VarSet.*`. Signed
  offsets use `DistanceX`/`DistanceY` (not unsigned `Distance`).
* Every Pad/Pocket/Hole/Fillet numeric property is bound. Pockets that cut through use `ThroughAll`.
* No external geometry, no face-attached sketches. Sketch AttachmentOffset/Placement offsets are bound to Params.
* Every sketch fully constrained (DOF 0).

## VALIDATION

1. `python3 scripts/audit_parametric.py` is clean for `RFIDCase.FCStd` and `Params.FCStd`, with the `TEST ENVIRONMENT VERIFIED` banner.
2. In FreeCAD via MCP, starting with `require_laptop(need_freecad=True)`: `validate_document` clean, each Body is one solid, `Shape.isValid()`.
3. Flex test: change BoardLength +5 mm and BoardPocketClearance +0.2 mm, recompute, and confirm the
   cavity and outline move by the right amount (measure the BoundBox). A binding is not proof
   that a Param drives the geometry.
4. Fit check against the board STEP: `distToShape` between the board and the tray at least
   BoardPocketClearance; holes coaxial with the standoffs.
5. Bounding box ≤ K2 Plus bed; no overhang > 45° in print orientation.
6. Test print in PLA, then fill the CLAUDE.md print profile from the actual print.
