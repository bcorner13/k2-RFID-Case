# Plan — k2-RFID-Case

**Status: DRAFT rev 2 (2026-10-30) — NOT APPROVED. Execution is forbidden until Bradley approves (PROJECT_BOOTSTRAP Step 3/5).**

Rev 2: the hardware changed after the Feb 2026 CAD was made. The prototype (`~/Projects/k2-rfid-cyd`)
runs on a **Makerfabs MaTouch ESP32-S3 4.3" V3.1**; the Waveshare board modelled in every legacy
FCStd was retired on 2026-03-10. The enclosure houses **three modules**: display/MCU board,
PN532 RFID card, and a sound chip + speaker.

The photo `images/hardware-prototype-2026-10-30.jpeg` shows **four** parts: display board, PN532,
oval speaker, and a **LiPo pouch battery**. No separate amp board is visible.

**Blocked on measurements** (intent.md open questions 1–4): MaTouch PCB outline, hole pattern and
component heights (Bradley is looking for the manufacturer's model; if it's an STL, import it with
`import_stl` and measure via the Mesh workbench); PN532, speaker and battery dimensions. Every
`MEASURE` row below must be filled before modelling starts.

Strategy: **rebuild.** Every legacy model (A2plus assembly, `K2-RFID-Case-v0.0`, `ExternalCase`) is
built around the wrong board, and ExternalCase also has 48 audit issues and face-attached sketches.
Build a new `RFIDCase.FCStd` that follows the standards from the first feature. Legacy files are kept
only as form-factor reference.

## PARAMETERS

All in `Params.FCStd` → `VarSet`, referenced as `<<Params>>#VarSet.Name`.
Source column: **spec** = QT4300H40R10-V03 panel spec in the prototype repo; **MEASURE** = calipers needed.

| Name | Type | Default | Group | Source / meaning |
|---|---|---|---|---|
| LcdModuleW | Length | 105.50 mm | Board | spec: LCD module outline W |
| LcdModuleH | Length | 67.20 mm | Board | spec: LCD module outline H |
| LcdModuleT | Length | 3.0 mm | Board | spec: LCD module thickness |
| ScreenActiveW | Length | 95.04 mm | Screen | spec: active area W |
| ScreenActiveH | Length | 53.86 mm | Screen | spec: active area H |
| ScreenActiveOffsetX / Y | Length | MEASURE | Screen | active-area centre vs module centre |
| PcbLength / PcbWidth | Length | MEASURE | Board | MaTouch PCB outline |
| PcbStackHeight | Length | MEASURE | Board | PCB bottom (incl. back components) to glass top |
| PcbHoleSpanX / Y | Length | MEASURE | Board | M3 mounting-hole centres |
| UsbUartPosX / UsbNativePosX | Length | MEASURE | Ports | USB-C centres along the board edge |
| SdSlotPosX | Length | MEASURE | Ports | microSD slot centre |
| ButtonPosX | Length | MEASURE | Ports | Flash/Reset button centres |
| StandoffHeight | Length | 8.0 mm | Mounting | M3 hex standoff body (prototype uses M3 × 8 male-female) |
| Pn532BoardL / W / T | Length | MEASURE | RFID | PN532 module outline (Elechouse V3 ≈ 42.7 × 40.4; verify) |
| Pn532HoleSpanX / Y | Length | MEASURE | RFID | PN532 mounting holes |
| AntennaWallThick | Length | 1.2 mm | RFID | Shell wall between antenna and tag (thin for read range) |
| SoundBoardL / W / T | Length | MEASURE | Sound | separate amp board, **only if one exists** (photo shows none) |
| SpeakerFlangeL / SpeakerFlangeW / SpeakerDepth | Length | MEASURE | Sound | oval speaker: flat flange outline + body depth (photo) |
| BatteryL / BatteryW / BatteryT | Length | MEASURE | Battery | LiPo pouch cell (photo); allow ~10% swell in T |
| GrilleSlotW / GrilleSlotPitch / GrilleSlotCount | Length/Integer | 1.5 mm / 3.0 mm / 6 | Sound | speaker grille |
| WallThick | Length | 2.4 mm | Shell | side wall (CAD_STANDARDS 2–3 mm) |
| FloorThick | Length | 2.4 mm | Shell | bottom tray floor |
| TopThickness | Length | 11.0 mm | Shell | top shell pad (migrated from ExternalCase spreadsheet; re-derive) |
| BezelLip | Length | 2.0 mm | Shell | bezel overlap past the active area |
| CornerRadius | Length | 6.0 mm | Shell | plan-view outer corner radius |
| EdgeFillet | Length | 1.0 mm | Shell | outer edge fillet |
| ShellLipHeight / ShellLipWidth | Length | 2.0 / 1.2 mm | Shell | top/bottom alignment lip |
| GripWidth / GripLength | Length | TBD | Grip | after the antenna placement decision |
| FootLength / FootWidth / FootHeight | Length | TBD | Foot | sized to the PN532 (and speaker?) |
| BoardPocketClearance | Length | 0.3 mm | Clearance | MaTouch PCB/LCD ↔ tray inner wall, per side |
| ScreenOpeningClearance | Length | 0.2 mm | Clearance | LCD glass ↔ bezel opening, per side |
| ShellLipClearance | Length | 0.25 mm | Clearance | bezel lip ↔ tray groove |
| BoltHoleClearance | Length | 0.3 mm | Clearance | M3 screw ↔ boss hole, on diameter |
| PortCutoutClearance | Length | 0.5 mm | Clearance | USB-C plug overmold ↔ cutout, per side |
| SdCutoutClearance | Length | 0.5 mm | Clearance | microSD card ↔ slot cutout |
| Pn532PocketClearance | Length | 0.3 mm | Clearance | PN532 board ↔ its pocket |
| SoundBoardPocketClearance | Length | 0.3 mm | Clearance | sound module ↔ its pocket |
| SpeakerPocketClearance | Length | 0.2 mm | Clearance | speaker flange ↔ its seat (press fit) |
| BatteryPocketClearance | Length | 0.5 mm | Clearance | LiPo cell ↔ its bay (loose; pouch cells swell) |

One clearance Param per mating interface. None is reused (global rule 4).

## FEATURE TREE

`RFIDCase.FCStd`, one Body per printed part. Every sketch is attached to a datum plane. Everything is centred on (0,0,0).

**Body `BottomTray`**
1. Datum `TrayFloorPlane` = XY (offset 0)
2. Sketch `TrayOutline`: bezel section (PCB + 2×(BoardPocketClearance+WallThick)) → grip → foot, one closed profile
3. Pad `TrayShell` (derived height: FloorThick + StandoffHeight + PcbStackHeight − TopThickness)
4. Datum `TrayFloorTopPlane` (offset FloorThick) → Sketch `Cavities` → Pocket (board cavity, grip channel for the Grove cable, foot cavity)
5. Sketch `BoardBosses` (4 points, PcbHoleSpanX/Y) → Pad bosses → Hole (3 + BoltHoleClearance)
6. Foot: Sketch `Pn532Seat` → bosses/ribs holding the PN532 with its antenna AntennaWallThick from the outer face
7. Sketch `SpeakerSeat` (flange outline + SpeakerPocketClearance) + `Grille` (slots patterned with `linear_pattern`); amp-board bosses only if a separate board exists
7b. Sketch `BatteryBay` → Pocket sized BatteryL/W/T + BatteryPocketClearance, with a wire channel to the board connector
8. Side datum planes → `UsbUartCutout`, `UsbNativeCutout`, `SdCutout`, `ButtonAccess` → Pockets
9. Datum `TrayLipPlane` → Sketch `LipGroove` → Pocket
10. Fillets: EdgeFillet

**Body `TopBezel`**
1. Datum `BezelBasePlane` at tray top
2. Sketch `BezelOutline` (same outline Params) → Pad TopThickness
3. Datum `BezelFacePlane` → Sketch `ScreenOpening` (Active + 2×BezelLip + ScreenOpeningClearance, offset by ScreenActiveOffsetX/Y) → Pocket ThroughAll
4. Sketch `Lip` → Pad ShellLipHeight
5. Screw bosses/holes aligned to the tray
6. Fillets: EdgeFillet

Speaker and PN532 placement (foot vs. behind the board) is decided by intent Q2/Q3 and may move features between Bodies.

## CONSTRAINT STRATEGY

* Each step delivered as a `macros/K2R-NN-*.FCMacro`, idempotent (wipe + re-add constraints).
* Outlines use **Symmetric** about the sketch origin. Port and button positions use signed
  `DistanceX`/`DistanceY` from the board centre, not unsigned `Distance`.
* Every dimensional constraint is bound via `setExpression` to `<<Params>>#VarSet.*`.
* Every Pad/Pocket/Hole/Fillet numeric property is bound. Pockets that cut through use `ThroughAll`.
* No external geometry, no face-attached sketches. Sketch AttachmentOffsets are bound to Params.
* Every sketch fully constrained (DOF 0).

## VALIDATION

1. `python3 scripts/audit_parametric.py` is clean for `RFIDCase.FCStd` and `Params.FCStd`, with the `TEST ENVIRONMENT VERIFIED` banner.
2. In FreeCAD via MCP, starting with `require_laptop(need_freecad=True)`: `validate_document` clean, each Body is one solid, `Shape.isValid()`.
3. Flex test: change PcbLength +5 mm and BoardPocketClearance +0.2 mm, recompute, and confirm the
   cavity and outline move by the right amount (BoundBox). A binding is not proof that a Param drives the geometry.
4. Fit check: simple placeholder boxes for all three modules (from the measured Params), `distToShape`
   ≥ each clearance; port cutouts line up with the connector positions.
5. Bounding box ≤ K2 Plus bed; no overhang > 45° in print orientation.
6. Functional print test (PLA): board seats; USB-C plugs in; the PN532 reads a real CFS spool
   **through the wall**; the speaker is audible through the grille.
7. Fill the CLAUDE.md print profile from the actual print.
