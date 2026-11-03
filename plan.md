# Plan — k2-RFID-Case

**Status: DRAFT rev 2 (2026-10-30) — NOT APPROVED. Execution is forbidden until Bradley approves (PROJECT_BOOTSTRAP Step 3/5).**

Rev 2: the hardware changed after the Feb 2026 CAD was made. The prototype (`~/Projects/k2-rfid-cyd`)
runs on a **Makerfabs MaTouch ESP32-S3 4.3" V3.1**; the Waveshare board modelled in every legacy
FCStd was retired on 2026-03-10. The enclosure houses **three modules**: display/MCU board,
PN532 RFID card, and a sound chip + speaker.

The photo `images/hardware-prototype-2026-10-30.jpeg` shows **four** parts: display board, PN532,
oval speaker, and a **LiPo pouch battery**. No separate amp board is visible.

**Board geometry is now sourced** (2026-10-31) from Makerfabs' V3.1 EAGLE board file (GitHub
`Makerfabs/ESP32-S3-Parallel-TFT-with-Touch-4.3inch/hardware/*.brd`; reproduce with
`scripts/extract_brd_dims.py`): outline, 8 mounting holes and every edge connector. The V3.1
schematic confirms the **sound chip is onboard** (MAX98357A → SPK connector) and the **battery
charges onboard** (TP4056 → BAT JST-2P). So there's no separate amp or charger board to house.

**No caliper blockers left.** Bradley (2026-10-31): the assembled MaTouch unit is glass on the front
face and a black back plate on the back face, so `BoardEnvelopeT` = 14 mm *is* the glass-to-back-plate
stack; the back plate covers the components, so there is no separate component height to measure.
**Mounting (Bradley, 2026-11-02; supersedes the 10-31 "no standoffs" note):** four **M2.5 × 12 mm hex
standoffs** (5 mm across flats, 6 mm male stud) carry the board. **The back-plate inserts are M2.5**:
Bradley threaded a physical M2.5 screw into them (2026-11-02). Each male stud threads into an insert,
the hex shoulder seats on the back plate, and an M2.5 screw goes through the case back into the
standoff's female end. That leaves a 12 mm bay under the back plate for the battery (10 mm, so only
2 mm spare before swell allowance), PN532 and speaker. Shown in `case_assembly.FCStd` (K2R-12 Fixed
joints). Still open: the inserts' usable depth (must take the 6 mm stud).
Battery, PN532 and speaker are done: caliper/manual values are in Params and their filler models exist. Still **placeholders** (modelled, not measured): the
JST plug `BatConnW/H/L`, `BatteryWireDia` and the connector notch sizes `*NotchW/D/H`.

**Bradley's layout direction (2026-10-31):** landscape app/screen; PN532 reader mounted on the back,
with its antenna facing outward toward spool tags. A front RFID symbol marking the antenna location
is sufficient; no front reader cutout is needed. Speaker and battery also mount behind the display
assembly. Preserve the older renders' handheld silhouette: wider screen head, narrowed grip, and
wider lower section. The RFID icon above the old screen can guide the front symbol location. Those
renders are visual references only; do not use their screen proportions or overall dimensions for
the 4.3-inch redesign. Orient the 105.50 mm screen axis horizontally in the case layout; remap connector locations
from the board drawing to this orientation. The two USB ports, Reset, Boot, battery and speaker
connectors share one board edge; microSD and Mabee remain on opposite short edges. Add ventilation
slots over/near the rear speaker and battery area, with slot location and pattern set after the
complete component stack is checked. Keep the PN532 antenna's outward-facing wall thin and avoid
routing ventilation through the antenna region.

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
| ScreenActiveOffsetShort | Length | 2.35 mm | Screen | spec drawing: AA centre is offset along the 67.20 axis, **away from the LCD FPC edge** (AA margins 4.32 / 9.02). Which PCB edge the FPC side is on: confirm on the real board |
| PcbWidth | Length | 67.15 mm | Board | brd: outline X (short axis) |
| PcbLength | Length | 105.50 mm | Board | brd: outline Y (long axis) |
| ~~PcbStackHeight~~ | — | not needed | Board | superseded: the back plate covers the components; use `BoardEnvelopeT` (14 mm, glass → back plate) |
| PcbHoleSpanX | Length | 56.15 mm | Board | brd: M1–M4 hole centres, symmetric about the board centre |
| PcbHoleSpanY | Length | 94.50 mm | Board | brd: M1–M4 |
| PcbHoleDrill | Length | 3.2 mm | Board | brd: hole drill (package named "M2.5"; the back-plate inserts behind it are M2.5, confirmed 2026-11-02) |
| BoardEnvelopeW / BoardEnvelopeL / BoardEnvelopeT | Length | 68 / 105 / 14 mm | Board | **calipers (Bradley)**: assembled MaTouch unit (LCD + PCB + black back plate with brass inserts, photo `~/Downloads/IMG_0832.jpeg`). W along X, L along Y. Distinct from PcbWidth/PcbLength (bare PCB, .brd) |
| BoardEnvelopeCornerRadius | Length | 3.0 mm | Board | **calipers (Bradley)**: plan-view corner radius of the assembled unit |
| UsbUartPosY / UsbNativePosY | Length | +4.62 / +16.29 mm | Ports | brd: USB-C centres on the **+X long edge**, from board centre |
| BtnResetPosY / BtnBootPosY | Length | −4.69 / −11.78 mm | Ports | brd: TS24CA side buttons, +X edge |
| BatSocketPosY / SpkSocketPosY | Length | +28.30 / +37.39 mm | Ports | brd: JST-2P 2.0 (battery) and 1.25 mm 2P (speaker), +X edge, internal only. (Renamed from BatConnPosY/SpkConnPosY: `BatConn*` is the battery's plug) |
| UsbCNotchW / D / H | Length | 9.0 / 7.5 / 3.3 mm | Ports | **placeholder** (USB-C receptacle ≈ 8.94 × 7.35 × 3.26): notch width along edge / depth into the board / height down from the back face |
| ButtonNotchW / D / H | Length | 4.0 / 3.0 / 3.5 mm | Ports | **placeholder**, TS24CA side buttons |
| BatSocketNotchW / D / H | Length | 6.0 / 7.6 / 4.8 mm | Ports | **placeholder** (JST S2B-PH side-entry ≈ 6.0 × 7.6 × 4.75) |
| SpkSocketNotchW / D / H | Length | 5.0 / 5.5 / 3.5 mm | Ports | **placeholder**, 1.25 mm 2P right-angle |
| SdNotchW / D / H | Length | 12.0 / 3.0 / 2.0 mm | Ports | **placeholder**, microSD card slot |
| MabeeNotchW / D / H | Length | 10.0 / 6.0 / 5.5 mm | Ports | **placeholder**, HY2.0-4P right-angle |
| ConnNotchOverrun | Length | 1.0 mm | Ports | geometric: how far each notch sketch overshoots the slab edge so the cut is clean (not a fit clearance) |
| SdSlotPosX | Length | −10.0 mm | Ports | brd: microSD on the **−Y short edge** (from the package's locating holes; verify) |
| MabeePosX (I2C / GPIO) | Length | −1.16 / −14.27 mm | Ports | brd: J1/J2 HY2.0-4P right-angle on the **+Y short edge**, internal only |
| StandoffHeight | Length | 12.0 mm | Mounting | Bradley 2026-11-02: M2.5 hex standoff body length (back plate → case back inner face). Sets the rear-bay depth (battery 10 mm leaves 2 mm) |
| StandoffHexAF | Length | 5.0 mm | Mounting | standoff hex across flats (seat sizing in the case back) |
| StandoffStudLength | Length | 6.0 mm | Mounting | male stud into the back-plate brass insert. Insert usable depth still to confirm ≥ this |
| ScrewSize | — | **M2.5** | Mounting | Bradley 2026-11-02: an M2.5 screw threaded into the back-plate inserts. M2.5 screw through the case back into the standoff's female end; hole = M2.5 + `BoltHoleClearance`, counterbored for the head. **Screw: M2.5 × 8 ISO 14579 socket head** (Bradley 2026-11-02): 2 mm plastic + 6 mm in the standoff's ≈8.8 mm female thread |
| CaseBackScrewSeat | Length | 2.0 mm | Mounting | Bradley 2026-11-02 (assumption): plastic under each screw head, counterbore floor → standoff end. In Params (K2R-13); drives the K2R-14 screw joints. The case back at each screw must be ≥ CaseBackScrewSeat + head height (2.5 mm) ≈ 4.5 mm, more than FloorThick (2.4), so each screw needs a local boss around its counterbore |
| ~~BoardPadHeight~~ | — | not needed | Mounting | superseded 2026-11-02: the standoffs set the gap (`StandoffHeight`) |
| Pn532BoardL / W / T | Length | 42.7 / 40.4 / 4.0 mm | RFID | Elechouse `PN532_-Manual_V3.pdf` p.2 drawing: L 42.7 runs parallel to the SCK…RSTO pin row (model X); W 40.4 runs along the I2C-header edge (model Y). T 4 mm is the manual's module thickness |
| Pn532CornerRadius | Length | 5.0 mm | RFID | **Bradley's presumption** (not dimensioned in the manual) |
| Pn532HoleInset | Length | 5.0 mm | RFID | **Bradley's presumption**: centre of each mounting hole 5 mm from both adjacent edges. Two holes, diagonal corners (manual photos: top-left / bottom-right as drawn). For the case bosses; **not cut in the filler** |
| AntennaWallThick | Length | 1.2 mm | RFID | Shell wall between antenna and tag (thin for read range) |
| SpeakerFlangeL / SpeakerFlangeW / SpeakerDepth | Length | 35 / 25 / 6.3 mm | Sound | **calipers** (Bradley's speaker.FCStd): body outline (X/Y) and depth, front face to back face |
| SpeakerCornerRadius | Length | 4.0 mm | Sound | calipers: plan-view corner radius |
| SpeakerConeL / SpeakerConeW / SpeakerConeRecess | Length | 30 / 20 / 1.0 mm | Sound | calipers: obround cone opening on the front face (end radius = W/2), recess depth |
| SpeakerMagnetDia / SpeakerMagnetT | Length | 16 / 0.5 mm | Sound | calipers: magnet/back cap, protrusion past the back face |
| SpeakerWireExitDia / SpeakerWireExitLen / SpeakerWireExitDrop | Length | 1.5 / 0.5 / 3.0 mm | Sound | calipers: wire-exit nub on +X, centre below the front face |
| SpeakerWireLength | Length | 160 mm | Sound | calipers: lead length, **connector not included**; recorded for routing, not modelled |
| BatteryL / BatteryW / BatteryT | Length | 44.0 / 34.0 / 10.0 mm | Battery | calipers (Bradley, in `k2-rfid-cyd/docs/hardware/Battery.FCStd` VarSet `Length`/`Width`/`Thickness`); allow ~10% swell in T |
| BatteryEdgeRadiusInset | Length | 0.1 mm | Battery | Bradley's value (source file's `BatteryRadius` = Thickness/2 − 0.1): edge fillet radius = BatteryT/2 − this |
| BatteryShelfLength | Length | 6.0 mm | Battery | calipers (Bradley): "electronics shelf" (protection-PCB lip) sticking out of the −Y end |
| BatteryShelfHeight | Length | 5.0 mm | Battery | calipers (Bradley; source file had it as Thickness/2): shelf sits flush with the top face |
| BatteryWireLength | Length | 63.0 mm | Battery | Bradley: from the shelf end face to the plug tip, **plug included** |
| BatteryWireDia | Length | 2.0 mm | Battery | **Claude's estimate, not measured.** Red+black pair modelled as one round bundle |
| BatConnW / BatConnH / BatConnL | Length | 6.0 / 4.5 / 6.0 mm | Battery | JST-PH 2P plug housing. **Placeholder, typical values chosen by Claude; Bradley approved using them for now (2026-10-31).** Replace with caliper values |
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
| BoltHoleClearance | Length | 0.3 mm | Clearance | M2.5 screw ↔ case-back hole, on diameter |
| PortCutoutClearance | Length | 0.5 mm | Clearance | USB-C plug overmold ↔ cutout, per side |
| SdCutoutClearance | Length | 0.5 mm | Clearance | microSD card ↔ slot cutout |
| Pn532PocketClearance | Length | 0.3 mm | Clearance | PN532 board ↔ its pocket |
| SpeakerPocketClearance | Length | 0.2 mm | Clearance | speaker flange ↔ its seat (locating fit only; it is taped, not pressed) |
| BatteryPocketClearance | Length | 0.5 mm | Clearance | LiPo cell ↔ its bay (loose; pouch cells swell) |

One clearance Param per mating interface. None is reused (global rule 4).

## FEATURE TREE

`RFIDCase.FCStd`, one Body per printed part. Every sketch is attached to a datum plane. Everything is centred on (0,0,0).

**Body `BottomTray`**
1. Datum `TrayFloorPlane` = XY (offset 0)
2. Sketch `TrayOutline`: bezel section (PCB + 2×(BoardPocketClearance+WallThick)) → grip → foot, one closed profile
3. Pad `TrayShell` (derived height: FloorThick + StandoffHeight + BoardEnvelopeT − TopThickness; the rear-mounted PN532, speaker and battery live in the StandoffHeight bay)
4. Datum `TrayFloorTopPlane` (offset FloorThick) → Sketch `Cavities` → Pocket (board cavity, grip channel for the Grove cable, foot cavity)
5. Sketch `StandoffSeats` (4 points at ±PcbHoleSpanX/2, ±PcbHoleSpanY/2) → shallow locating seats for the standoff ends (StandoffHexAF) → M2.5 screw holes **through the case back** (M2.5 + BoltHoleClearance, counterbored for the screw head, CaseBackScrewSeat of plastic left under the head, local boss so the head is recessed). Stack: case back → M2.5 screw → standoff female end; standoff male stud → back-plate brass insert.
6. Rear RFID seat: Sketch `Pn532Seat` → bosses/ribs holding the PN532 behind a thin antenna wall, facing outward toward spool tags
7. Rear speaker seat: Sketch `SpeakerSeat` (flange outline + SpeakerPocketClearance) + `Grille` (slots patterned with `linear_pattern`) through the case wall over the cone opening. **The speaker is held with double-sided adhesive tape (Bradley, 2026-10-31): no screw holes or bosses**, just a flat landing face and the sound slots. Amp is onboard, so no amp-board bosses. Leave routing room for the 160 mm lead + connector to the board's SPK socket.
7b. Rear `BatteryBay` → Pocket sized BatteryL/W/T + BatteryPocketClearance, with a wire channel to the board connector. Add ventilation slots in available speaker/battery regions while preserving battery retention and shell strength.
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

The placement direction is set by Bradley: PN532, speaker and battery mount on the back of the case; the antenna faces outward and a front RFID symbol marks its location. Exact stacking, symbol placement, slot placement, and clearances remain to be resolved against the combined component envelopes before modeling.

### Component placeholders (rough models of the parts to be housed; not printed)

Used for fit checks (VALIDATION 4) and to size the bays. One FCStd per component at the project root,
bound to the same `<<Params>>#VarSet` rows the case uses, so the bay and the part can't drift apart.

**`Battery.FCStd`**: copied (FreeCAD Save-As, after approval) from
`~/Projects/k2-rfid-cyd/docs/hardware/Battery.FCStd`. The original is left untouched.
The source file breaks hard rules 1 and 3, so the copy is repaired as follows:
1. `K2R-01-battery_params.FCMacro` adds the Battery rows above to `Params.FCStd` (runs after K2R-00).
2. `K2R-02-battery_component.FCMacro` operates on the copy, idempotently:
   a. Rebind `Sketch` (Length/Width), `Pad.Length`, and both fillet radii from the local `VarSet.*` to `<<Params>>#VarSet.*`,
      then delete the local VarSet.
   b. `DatumPlane` (`ShelfBasePlane`): re-attach from `Fillet.Face1` to the Body origin `XZ_Plane`, with its offset bound
      to −BatteryL/2. Re-attach `Sketch001` (shelf profile) from `Fillet.Face1` to that datum.
   c. Bind `Pad001.Length` to BatteryShelfLength and `Sketch001`'s height to BatteryShelfHeight.
      Replace the mixed `VarSet.` / `<<VarSet>>.` references.
   d. Recreate `Fillet001`. The macro finds its edges geometrically (the shelf's outer long edges) instead of
      hard-coding `Edge35/36`.
   e. Wire (rev 2, from Bradley's photo `~/Downloads/IMG_0828.jpeg`, 2026-10-31): the shelf encloses the wiring and
      electronics. The wires solder to the middle of the shelf PCB, run along it inside the shelf, and exit the tape on
      the **left** side (shelf end facing you, top up = −X). BatteryWireLength is measured from roughly the solder point.
      Sketch `WireProfile` on `YZ_Plane` (solder at X 0): circle Ø BatteryWireDia at Y −(BatteryL/2 + BatteryShelfLength/2),
      Z BatteryT − BatteryShelfHeight/2. Pad `Wire` reversed (−X), Length = BatteryWireLength − BatConnL.
   f. Datum `PlugBasePlane` on YZ, offset −(BatteryWireLength − BatConnL). Sketch `PlugProfile`: BatConnW (along Y) ×
      BatConnH rectangle centred on the wire axis. Pad `Plug` reversed, Length = BatConnL. Plug tip at X −BatteryWireLength.
**`Pn532.FCStd`** (Bradley 2026-10-31: "just make it a plain slab, it's a filler"): new document.
1. `K2R-03-pn532_params.FCMacro` adds Pn532BoardL/W/T, Pn532CornerRadius, Pn532HoleInset to Params (saves Params).
2. `K2R-04-pn532_component.FCMacro`: Body `Pn532`; Sketch `Pn532Outline` on XY_Plane, a rounded rectangle
   (4 lines + 4 arcs, radius Pn532CornerRadius), centred on the origin, L along X, W along Y → Pad `Slab`
   Pn532BoardT (+Z). No holes, no connector stub. The corners are sketch arcs, **not** a PartDesign Fillet: the
   Fillet version lost its edge references (`?Edge1…`) on the first Params-driven recompute.
   The new document is saved once (empty) before binding, because FreeCAD refuses `<<Params>>` links from a
   never-saved document; the finished model is saved after review.
3. Result: one solid, 42.7 × 40.4 × 4, centred on X/Y, Z 0…4.

**`MaTouchBoard.FCStd`** (Bradley 2026-10-31): filler for the assembled MaTouch display board.
1. `K2R-05-board_params.FCMacro` adds BoardEnvelopeW/L/T, BoardEnvelopeCornerRadius, PcbHoleSpanX/Y, PcbHoleDrill
   (saves Params). Hole positions use the .brd values (5.5 mm inset), by Bradley's choice. His caliper reading
   was 5 mm.
2. `K2R-06-board_component.FCMacro`: Body `MaTouchBoard`; Sketch `BoardOutline` on XY_Plane = rounded rectangle
   (BoardEnvelopeW × BoardEnvelopeL, R BoardEnvelopeCornerRadius, sketch arcs) + 4 circles Ø PcbHoleDrill at
   (±PcbHoleSpanX/2, ±PcbHoleSpanY/2) → Pad `Slab` BoardEnvelopeT (+Z), so the holes go through.
3. Result: one solid, 68 × 105 × 14, centred on X/Y, Z 0…14, 4 through-holes.
4. Connector notches (Bradley 2026-10-31: "notches in the slab", all 9 connectors, placeholder sizes):
   `K2R-07-board_connector_params.FCMacro` adds the Ports rows (positions from the .brd, sizes placeholders).
   `K2R-08-board_connector_notches.FCMacro`: Datum `BackFacePlane` = XY offset BoardEnvelopeT. One sketch + Pocket per
   connector type (UsbC ×2, Button ×2, BatSocket, SpkSocket on +X; Sd on −Y; Mabee ×2 on +Y). Each notch is a
   rectangle Wn wide along the edge, from Dn inside the edge to ConnNotchOverrun outside it, pocketed Hn down from
   the back face. Centres use signed DistanceX/Y bound to the .brd positions.
   **Orientation (inferred from photo IMG_0832 + .brd, not measured):** .brd X/Y are kept, so the connector/back-plate
   side is **+Z (Z = BoardEnvelopeT)** and the screen is Z 0. All notches start at the back face; the real connector
   Z positions within the stack are not modelled.

**Battery** result: one solid, a rough filler to build the case around (not a technical drawing). Cell 34 × 44 × 10, shelf to
   Y −28, wire + plug out the −X side to X −63 (46 mm past the cell's side) with the defaults.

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
2b. Battery component: `Battery.FCStd` audit-clean. Flex BatteryWireLength +10 and BatteryL +5, then check that the BoundBox goes from
   X −63, Y −28…+22 to X −73, Y −30.5…+24.5 (the cell is centred, so +5 length moves each end 2.5 and the wire follows
   the shelf), and that the fillets survive.
3. Flex test: change PcbLength +5 mm and BoardPocketClearance +0.2 mm, recompute, and confirm the
   cavity and outline move by the right amount (BoundBox). A binding is not proof that a Param drives the geometry.
4. Fit check: simple placeholder boxes for all three modules (from the measured Params), `distToShape`
   ≥ each clearance; port cutouts line up with the connector positions.
5. Bounding box ≤ K2 Plus bed; no overhang > 45° in print orientation.
6. Functional print test (PLA): board seats; USB-C plugs in; the PN532 reads a real CFS spool
   **through the wall**; the speaker is audible through the grille.
7. Fill the CLAUDE.md print profile from the actual print.
