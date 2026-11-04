# Plan — k2-RFID-Case

**Status: rev 3 APPROVED by Bradley 2026-11-04 ("plan approved, start the case rebuild").** Build log: K2R-19 case Params, K2R-20 BottomTray (shell, cavity, countersunk screw bosses, PN532 recess + pins, vented battery tray, switch boss/recess/hole), K2R-21 fit check in case_assembly, K2R-22 bezel Params, K2R-23 TopBezel (Bradley 2026-11-04: full bezel, M2.5 countersunk front screws into heat-set inserts in 4 tray corner posts; screen opening = glass outline = BoardEnvelopeW × L inset by the masks + reveal; speaker slits; BezelThick 2.5). K2R-24 BoardEnvelopeT 12.97 (calipers). K2R-25/26 side openings from the IMG_0850 photo estimate (`PortZAboveBack` 3.4, one knob for all heights): UART USB-C direct-plug opening (slim-overmold estimate), Reset/Boot Ø2 pin holes, microSD slot. K2R-27 edge fillets (EdgeFillet 1.0, tray bottom + bezel top, inserted after the plain pads; CornerRadius 6 → 4 so the corner countersinks clear the fillet; bezel countersinks are tapered Pockets). USB-C height from calipers (10.14 glass → receptacle outside edge). Bezel inserts: Bradley's M2.5 × 2.5 IUT (D1 3.5 / D2 3.1), hole = D2 Ø3.1 × 4.0 (K2R-28), four placed in case_assembly by K2R-21 (role property `K2RRole`). PN532 held by **heat-staking** its two pins (Bradley 2026-11-04; push-on nuts as the alternative): `Pn532PinHeight` = `Pn532PcbT` (1.6, estimate) + `Pn532StakeLen` (2.4) = 4.0. K2R-29 print orientation + STL export (tray floor down, bezel face down; watertight, manifold; overhangs are bridges/small holes only). Switch boss sunk 0.5 into the floor (tangency broke the mesh). **Screws → counterbores (K2R-30):** back screws in flush counterbores (`ScrewHead*`, Bradley set socket caps 4.25 × 2.48; `ScrewBossTopZ` = head + `CaseBackScrewSeat`), front button heads in their own `BezelScrewHead*` (4.5 × 1.28, K2R-22/23; 1.22 mm under each head). **K2R-32** Fixed joints seat the case on the hardware: `CaseFix_Tray` (Standoff001 female end ↔ boss top) and `CaseFix_Bezel` (tray ↔ bezel), so the solver follows Param changes; the 11.9 mm Fasteners standoff leaves the glass 0.1 below the bezel underside. **Print 1 fixes (K2R-33, 2026-11-04):** PN532 pegs moved to the (+X,−Y)/(−X,+Y) diagonal at a measured 7.3 mm inset; battery bay +0.5 long (`BatteryBayExtraLength`, +X end); 1.5 × 45° outside chamfer round the microSD slot (`SdSlotChamfer*`, built in K2R-26). Battery location confirmed as is (Bradley: only the lengthening was needed). **K2R-34:** Bradley's decorative bezel edges made parametric: 3 × 2 screen-opening chamfer (`BezelScreenChamferW/D`) and R0.7 slit-edge fillet (`SpeakerSlitEdgeFillet`). Not built yet: alignment lip (deferred: the screws locate the bezel), the USB-C panel-socket extension (part not chosen), USB-C / microSD / Reset-Boot holes (their Z in the board stack is unmeasured), edge fillets.

## Rev 3 — case requirements (Bradley, 2026-11-04)

**Layout goal:** the parts as hand-placed in `case_assembly` (measured below) are the target layout ("that's the goal I think"). `Case001` (the `RoughCase` envelope) was moved to (15.99, 26.27, 0) on 2026-11-04 and now wraps them: 154.7 × 83.3, screen 20.7 mm right of case centre viewed from the screen, battery + speaker in the left end. Margins at that position: left 10.0 mm past the battery end, right 4.2 mm past the board, top 7.4, bottom 7.9. **This supersedes the 2026-11-03 "grips left and right" decision: one grip, the left end.** The rebuild keeps this footprint; it is not precise, so Claude may adjust wall/top thickness and the screen cutout.

Required features:
1. **Countersunk screws:** the four case-back screws must not protrude from the bottom. Countersink them flush (today's socket heads reach Z −1.33, below the case bottom at Z 0). A true countersink needs flat-head screws, so the M2.5 × 8 ISO 14579 socket heads become **M2.5 × 8 countersunk (Bradley confirmed 2026-11-04)**. The K2R-14 screw links in `case_assembly` still show socket heads; swap them when the case is built.
2. **Speaker slits:** the speaker is held by double-sided tape (no bosses). Slits over the cone let the sound out. The cone faces the screen side (+Z), so the slits go through the **front (bezel) face** above the speaker, not the back.
3. **Battery tray:** a walled tray that contains the LiPo, with air holes so heat escapes (holes in the tray walls/floor plus matching vents through the case back). Loose fit with swell room, never press-fit.
4. **PN532 posts:** internal posts hold the RFID board in place behind the thin antenna wall (`AntennaWallThick`). The PN532 moves down from Z 3.73 so its antenna face sits on the antenna wall.
5. **Button holes:** **pin holes** (Bradley 2026-11-04) in the bottom wall for the Reset and Boot side buttons.
6. **Power switch (Bradley, 2026-11-04): Gebildet 8 mm latching push button in the LEFT end face, bottom corner, beside the battery**, spliced into the battery lead (battery → switch → BAT socket). Filler `PowerSwitch.FCStd` (K2R-16). **Fit (checked in case_assembly, 2026-11-04):** Bradley moved the switch and battery ≈ 8 mm toward the middle, so the flange sits on the flat of the end face (clear of the R10 corner) and the nut spins freely (3.2 mm to the battery). **Recess + boss (Bradley, 2026-11-04, K2R-18):** the flange sits in a `PowerSwitchRecessDepth` (1.0) recess in the outer face (Ø FlangeDia + RecessClearance); `PowerSwitchPanelThick` (2.4) is now the CLAMP thickness, recess floor → inner boss face; an inner boss Ø `PowerSwitchBossDia` (= nut across corners + 2 × BossMargin = 18.0) is added wherever the wall is thinner than RecessDepth + PanelThick. Nut ↔ switch is a Revolute joint (Joint008) with zero offset: the nut filler already sits PanelThick behind the flange. Side effect: with the switch off, USB still powers the board but **can't charge the cell**.
7. Wall/top thickness are Claude's to set. **The screen opening is tied to the LCD mask margins** (`ScreenMaskSide/Top/Bottom` = 5/5/9 mm; see TopBezel step 3), so it follows the measured mask, not the spec's active area.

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

**Landscape edge mapping (Bradley, 2026-11-03), viewed from the screen:** bottom = .brd +X long edge (USB-C ×2, Reset, Boot, battery and speaker sockets); left = +Y short edge (Mabee, PN532 cable); right = −Y short edge (microSD); top = −X long edge (no ports). Only one USB-C will be exposed: **the UART port** (`UsbUartPosY` +4.62), Bradley 2026-11-04.

**Decisions (Bradley, 2026-11-03):** the USB-C reaches the outside through a short extension to a panel socket in the lower section. Grips are on the left and right sides, superseding the older head/narrow-grip/foot silhouette as drawn in this plan. **(Grips superseded 2026-11-04 by Rev 3: left grip only, current layout.)** The spool tag is presented at the back.

**Layout as hand-placed in `case_assembly` (measured 2026-11-03, world mm; screen faces +Z; landscape left = +Y, top = +X; not a final design):** board X −17.92…50.08, Y −37.43…67.58, Z 15.07…29.08. PN532 behind the display, X 0.56…43.26, Y 2.46…42.86, Z 3.73…7.73. Battery cell beside the board in the left end, X −2.79…41.51, Y 68.64…103.11, Z 4.55…14.86 (0.5° hand-placement tilt). Speaker above the battery, X −1.73…33.77, Y 71.69…96.69, Z 22.2…29, cone toward the screen side (+Z). Screws: head underside Z 1.17, head to Z −1.33, 2 mm gap to the standoff end at Z 3.17. No part-to-part overlaps. `Case001` currently sits at (0,0,0) and doesn't enclose them; at the deleted `Case` link's old placement (16.161, 25.505, 0.071) its pocket centres on the board within 0.6 mm (inference: that was the intended position).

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
| ScreenMaskSide / ScreenMaskTop / ScreenMaskBottom | Length | 5.0 / 5.0 / 9.0 mm | Screen | **Bradley 2026-11-03**: black border mask on the glass, landscape view, outer edge → active area. Sides are the 105 axis ends; top/bottom are the 68 axis edges. Check: 105 − 2×5 = 95 and 68 − 5 − 9 = 54, matching the 95.04 × 53.86 active area. Spec margins are 5.23 (sides) and 4.32 / 9.02 (short axis), so the implied offset is 2.0 mm measured vs 2.35 spec. "Bottom" is the .brd +X (USB-C) long edge, confirmed by Bradley 2026-11-03. Not yet in Params |
| PcbWidth | Length | 67.15 mm | Board | brd: outline X (short axis) |
| PcbLength | Length | 105.50 mm | Board | brd: outline Y (long axis) |
| ~~PcbStackHeight~~ | — | not needed | Board | superseded: the back plate covers the components; use `BoardEnvelopeT` (14 mm, glass → back plate) |
| PcbHoleSpanX | Length | 56.15 mm | Board | brd: M1–M4 hole centres, symmetric about the board centre |
| PcbHoleSpanY | Length | 94.50 mm | Board | brd: M1–M4 |
| PcbHoleDrill | Length | 3.2 mm | Board | brd: hole drill (package named "M2.5"; the back-plate inserts behind it are M2.5, confirmed 2026-11-02) |
| BoardEnvelopeW / BoardEnvelopeL / BoardEnvelopeT | Length | 68 / 105 / 12.97 mm (T: calipers 2026-11-04, was 14; K2R-24) | Board | **calipers (Bradley)**: assembled MaTouch unit (LCD + PCB + black back plate with brass inserts, photo `~/Downloads/IMG_0832.jpeg`). W along X, L along Y. Distinct from PcbWidth/PcbLength (bare PCB, .brd) |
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
| ~~BezelLip~~ | — | superseded | Shell | 2026-11-04: the screen opening is driven by the `ScreenMask*` margins instead |
| ScreenOpeningMaskReveal | Length | 0.5 mm | Screen | Rev 3 (Claude's default): how far the opening edge sits into the black mask past the active area. Absorbs print/placement error so no pixels are covered. Distinct from ScreenOpeningClearance (glass edge ↔ bezel recess) |
| CornerRadius | Length | 6.0 mm | Shell | plan-view outer corner radius |
| EdgeFillet | Length | 1.0 mm | Shell | outer edge fillet |
| ShellLipHeight / ShellLipWidth | Length | 2.0 / 1.2 mm | Shell | top/bottom alignment lip |
| ~~GripWidth / GripLength, FootLength / FootWidth / FootHeight~~ | — | superseded | — | Rev 3: no foot; footprint follows the layout below |
| CaseMarginTop / Bottom / Right + CaseLeftEndL | Length | 7.9 / 7.4 / 4.2 + 45.5 mm | Shell | **As built (K2R-19):** Top (+X) 7.9 and Bottom (−X, USB-C) 7.4 were swapped in the draft. The left end is `CaseLeftEndL` (board left edge → outer face) instead of a margin past the battery (≈10 mm at today's layout). Component positions are `*Offset*` from the board centre (Layout group). Draft row: | Rev 3: case outer edge beyond the parts (left: past the battery end; others: past the board), from `Case001` at (15.99, 26.27, 0). Right gives only ~1.8 mm after WallThick + BoardPocketClearance |
| ScrewCsHeadDia / ScrewCsHeadH | Length | **TBD** | Mounting | Rev 3: countersunk M2.5 head, from the chosen screw's datasheet (not yet chosen) |
| ScrewCsAngle | Angle | 90° | Mounting | ISO countersink angle (confirm with the chosen screw) |
| Pn532HoleDia | Length | 2.93 mm | RFID | **calipers (Bradley, 2026-11-04: "3 mm … or 2.93")**: module mounting-hole Ø. Pin = 2.93 − 0.3 = 2.63 mm. The Elechouse manuals (both copies) give the outline only |
| Pn532PostDia | Length | 5.0 mm | RFID | Rev 3: posts at the two diagonal holes (`Pn532HoleInset`), Claude's default |
| Pn532PinClearance | Length | 0.3 mm | Clearance | locating pin ↔ PN532 hole, on diameter: pin Ø = Pn532HoleDia − this. Distinct from Pn532PocketClearance (board edge ↔ ribs) |
| BatteryTrayWallThick | Length | 1.6 mm | Battery | Rev 3: tray wall (Claude's default) |
| BatterySwellGap | Length | 1.0 mm | Battery | Rev 3: headroom over BatteryT (10% swell). Distinct from BatteryPocketClearance (plan-view fit) |
| BatteryVentHoleDia / BatteryVentPitch | Length | 3.0 / 6.0 mm | Battery | Rev 3: air holes in tray and case back |
| ButtonHoleDia | Length | 2.0 mm | Ports | Rev 3: **pin holes** for Reset/Boot (Bradley, 2026-11-04) |
| PowerSwitch* (19 vars, group `Power`) | — | see K2R-15 | Power | **In Params (K2R-15, 2026-11-04).** Bradley chose the **Gebildet 8 mm latching push button** (2026-11-04; replaces the 12 mm DMWD). Listing: thread 8 mm × 0.75, panel hole 8 mm, body 17 mm below the flange, flange 11.8, cap 7.4, max panel 11, 15 cm 22 AWG leads, 3 A / 12 V. Nut: ISO 8675 M8 hex (s 13, m 4; Bradley: "looks comparable"; Claude's recall of the table, verify). **Estimates** (not in the listing): FlangeT 2.0, CapH 2.5, WireDia 2.0, WirePitch 3.5. `PowerSwitchThreadDepth` is derived = 0.6134 × pitch. `PowerSwitchPanelThick` 2.4 = clamp thickness, recess floor → boss face (K2R-18). `PowerSwitchRecessDepth` 1.0, `PowerSwitchRecessClearance` 0.3 on diameter, `PowerSwitchBossMargin` 1.5, derived `PowerSwitchBossDia` (K2R-18). `PowerSwitchCutoutClearance` 0.3 on diameter |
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
2. Sketch `TrayOutline`: rounded rectangle = board envelope + battery/speaker end + `CaseMargin*` (Rev 3 layout, left grip only), CornerRadius arcs in the sketch (no Fillet)
3. Pad `TrayShell` (derived height: FloorThick + StandoffHeight + BoardEnvelopeT − TopThickness; the rear-mounted PN532, speaker and battery live in the StandoffHeight bay)
4. Datum `TrayFloorTopPlane` (offset FloorThick) → Sketch `Cavities` → Pocket (board cavity, grip channel for the Grove cable, foot cavity)
5. Sketch `StandoffSeats` (4 points at ±PcbHoleSpanX/2, ±PcbHoleSpanY/2) → shallow locating seats for the standoff ends (StandoffHexAF) → M2.5 screw holes **through the case back** (M2.5 + BoltHoleClearance, **countersunk** for an M2.5 flat head (Rev 3: `ScrewCsHeadDia`/`ScrewCsHeadH`/`ScrewCsAngle`, head flush with or just below the case bottom), local boss so the countersink has material). Stack: case back → M2.5 screw → standoff female end; standoff male stud → back-plate brass insert.
6. Rear RFID seat: thin `AntennaWallThick` floor region under the PN532 (no vents there) + Sketch `Pn532Posts` → 2 posts (`Pn532PostDia`) with locating pins (`Pn532PinDia`) through the module's diagonal holes, plus edge ribs at `Pn532PocketClearance`, holding the board's antenna face on the thin wall
7. Rear speaker seat: Sketch `SpeakerSeat` (flange outline + SpeakerPocketClearance) + `Grille` (slots patterned with `linear_pattern`) through the case wall over the cone opening. **The speaker is held with double-sided adhesive tape (Bradley, 2026-10-31): no screw holes or bosses**, just a flat landing face and the sound slots. Amp is onboard, so no amp-board bosses. Leave routing room for the 160 mm lead + connector to the board's SPK socket.
7b. `BatteryTray` (Rev 3): walls `BatteryTrayWallThick` around BatteryL/W + BatteryPocketClearance, height BatteryT + BatterySwellGap, with a wire exit toward the power switch. Air holes (`BatteryVentHoleDia` at `BatteryVentPitch`) through the tray walls and the case back under the cell.
7c. (Rev 3) Speaker slits: the cone faces the screen side, so the `Grille` slits go in the **TopBezel** face over the cone (see TopBezel step 3b), not the back.
8. Side datum planes → `UsbPanelSocket` (USB-C extension, lower section), `SdCutout`, `ButtonHoles` (Ø `ButtonHoleDia` at BtnResetPosY / BtnBootPosY in the bottom wall), `PowerSwitchCutout` (PowerSwitch* + PowerSwitchCutoutClearance) → Pockets, plus `PowerSwitchRecess` (Pocket RecessDepth) and an inner `PowerSwitchBoss` Pad (Ø BossDia, face at RecessDepth + PanelThick from the outer face)
9. Datum `TrayLipPlane` → Sketch `LipGroove` → Pocket
10. Fillets: EdgeFillet

**Body `TopBezel`**
1. Datum `BezelBasePlane` at tray top
2. Sketch `BezelOutline` (same outline Params) → Pad TopThickness
3. Datum `BezelFacePlane` → Sketch `ScreenOpening` **tied to the LCD mask margins (Bradley, 2026-11-04)**: each opening edge = the glass edge inset by its mask (`ScreenMaskSide` left/right, `ScreenMaskTop`, `ScreenMaskBottom`), then grown outward by `ScreenOpeningMaskReveal` so the bezel edge lands on the black mask, never on active pixels. Opening = 105 − 2×5 + 2×reveal by 68 − 5 − 9 + 2×reveal, offset toward the top by (Bottom − Top)/2 = 2 mm. → Pocket ThroughAll
3b. (Rev 3) Sketch `SpeakerSlits` on `BezelFacePlane` over the speaker cone → Pocket through (`GrilleSlotW`/`Pitch`/`Count`, `linear_pattern`)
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
