# Project rules — k2-RFID-Case

**The hardware changed after the CAD was made.** Every Feb 2026 FCStd models the *Waveshare* ESP32-S3-Touch-LCD-4.3, which was retired on 2026-03-10. The working prototype (`~/Projects/k2-rfid-cyd`) uses a **Makerfabs MaTouch ESP32-S3 4.3" V3.1** plus a PN532 RFID card and a sound chip. Never take board dimensions from the legacy files or `cad_files/esp32-s3-touch-lcd-4_3.stp`.

The legacy files also predate the standards. Everything modelled in Feb 2026 is literal-valued: `ExternalCase.FCStd` alone has 48 audit violations, uses a Spreadsheet instead of a VarSet, and attaches three sketches to feature faces. **Do not "fix" the legacy files incrementally.** The approved path (plan.md, once approved) is a clean rebuild in a new FCStd. Legacy files are reference-only until then.

> Bootstrapped to the Commercial License standard on 2026-10-30 from a loose folder of Feb 2026 files. In plan.md, the **component-filler sections (Battery, PN532, MaTouch board + connector notches, K2R-01…K2R-09) were approved by Bradley on 2026-10-31**; the case rebuild itself is still awaiting approval. intent.md is a **Claude-written draft awaiting Bradley's confirmation**.

---

## Hard rules (this project)

1. **Everything parametric.** The worst offenders are `ExternalCase.FCStd` (`TopOutline`/Sketch001 alone has 22 unbound dims) and both Hex-Standoff part files (all literals). The only bound values in the whole project are three expressions on `<<Spreadsheet>>.TopThickness` inside ExternalCase. New geometry binds to `<<Params>>#VarSet.*` from the first constraint.

2. **No fixing geometry by editing raw sketch coordinates.** No prior incident in this project; rule applies preventively.

3. **Attach sketches to datum planes, not feature faces.** No DAG incident has been observed yet, but the risk is live. The audit flags `ExternalCase`: `ScreenCutout`/Sketch002 and `ScreenPath`/Sketch005 → `Top.Face13` (internal name Pad001), `Label`/Sketch008 → `Pocket.Face5`; plus `Hex-Standoff-M3-8mm`: `Female`/Sketch002 → `Pad001.Face5`. Don't add more; the rebuild uses datums only.

4. **Clearance concepts stay decoupled.** Planned (plan.md; none exist in a VarSet yet):
   - `BoardPocketClearance`: MaTouch PCB/LCD edge ↔ bottom-tray inner wall
   - `ScreenOpeningClearance`: LCD glass edge ↔ top-bezel opening
   - `ShellLipClearance`: top-bezel lip ↔ bottom-tray groove
   - `BoltHoleClearance`: M2.5 screw ↔ case-back through-hole
   - `PortCutoutClearance`: USB-C plug overmold ↔ side cutout
   - `SdCutoutClearance`: microSD card ↔ slot cutout
   - `Pn532PocketClearance`: PN532 RFID card ↔ its pocket
   - `SpeakerPocketClearance`: speaker flange ↔ its seat
   - `BatteryPocketClearance`: LiPo cell ↔ its bay (loose)

---

## Assembly architecture

**Parts to house** (Bradley named three on 2026-10-30; his photo also shows a battery), wired as in the prototype `~/Projects/k2-rfid-cyd`, which is the source of truth for hardware (its CLAUDE.md / `include/board_pins.h`):

- **Display/MCU:** Makerfabs **MaTouch ESP32-S3 Parallel TFT 4.3" V3.1** (SKU E32S3RGB43). LCD module QT4300H40R10-V03: **105.50 × 67.20 × 3.0 mm**, active area **95.04 × 53.86 mm** (panel spec, `docs/MakerFabs/QT4300H40R10-V03-Spec.pdf` in the prototype repo). AA is centred on the long axis and offset **2.35 mm away from the LCD FPC edge** on the short axis (spec drawing p.6). **Border mask (Bradley, 2026-11-03), landscape view: 5 mm sides, 5 mm top, 9 mm bottom.** **Landscape edges, viewed from the screen (Bradley, 2026-11-03):** bottom = .brd +X (USB-C ×2, Reset, Boot, BAT, SPK); left = +Y (Mabee, PN532 cable); right = −Y (microSD); top = −X (no ports). Only one USB-C will be exposed: **the UART port** (Bradley, 2026-11-04).
  **PCB geometry comes from Makerfabs' V3.1 EAGLE `.brd`** (GitHub `Makerfabs/ESP32-S3-Parallel-TFT-with-Touch-4.3inch/hardware/`; re-extract with `scripts/extract_brd_dims.py`, which documents the fetch command; the `.brd` itself isn't committed): outline **67.15 × 105.50**; main holes M1–M4 at **±28.075, ±47.25** from the centre (3.2 mm drill, package "M2.5"); extra holes M7/M8 (±28.075, −39.25) and M5/M6 (≈−27.4, +18.5/+32.9); a 5 × 27 mm internal slot for the LCD ribbon. **Edges:** +X long edge has USB-C UART (y +4.62), USB-C native (+16.29), Reset (−4.69), Boot (−11.78), BAT JST-2P (+28.30) and SPK 1.25 mm (+37.39). −Y short edge has microSD (x ≈ −10.0). +Y short edge has the Mabee HY2.0 right-angle connectors (x −1.16 / −14.27). **Component heights and PCB thickness are not in the `.brd`; measure them.**
  V3.1 schematic: **onboard MAX98357A** amp → SPK connector, **onboard TP4056** LiPo charger → BAT connector.
- **RFID card:** PN532 module, connected to the board's Mabee I2C port by a Grove HY2.0-4P cable (DIP S1=ON, S2=OFF). Reads MIFARE Classic 1K CFS tags, so the antenna must sit behind a thin wall (`AntennaWallThick`). Module size unconfirmed.
- **Speaker:** oval, flat mounting flange (photo), driven by the onboard amp. Bradley's "sound chip" is that onboard MAX98357A, so there's no separate board to house. Needs a grille.
- **Battery:** LiPo pouch cell (photo) → onboard BAT connector, charged by the onboard TP4056 over the UART USB-C. Pouch cells swell, so give it a loose bay (`BatteryPocketClearance`) and never press-fit it.
- **Reference photo of all parts:** `images/hardware-prototype-2026-10-30.jpeg` (location metadata stripped; there's no scale in it, so don't measure from it).
- **Mounting (Bradley, 2026-10-31):** the assembled unit is glass on the front face and a black back plate (with brass inserts) on the back face; 12.97 mm (`BoardEnvelopeT`; calipers 2026-11-04, was 14) is glass → back plate and covers the components. **Superseded 2026-11-02 (Bradley): the board stands on four M2.5 × 12 hex standoffs** (5 mm AF, 6 mm male stud). **The back-plate inserts are M2.5**: Bradley threaded a physical M2.5 screw into one. M3 does not fit. Stud → insert; M2.5 screw through the case back → standoff female end. `StandoffHeight` (12 mm) is the rear bay (only 2 mm over the 10 mm battery) for battery/PN532/speaker; `PcbStackHeight` stays superseded. Still open: insert usable depth ≥ 6 mm stud. Modelled in `case_assembly.FCStd` by K2R-12 (standoffs) and K2R-14 (M2.5 × 8 screws, 2 mm `CaseBackScrewSeat`). The legacy M3 × 8 standoffs and the ≈98 × 60 mm A2plus span belong to the retired Waveshare board. Ignore them.
- **Enclosure (per reference renders `images/*.PNG`):** handheld, screen facing up. A **bottom tray** holds the standoffs and board; a **top bezel** closes over it, exposes the display, and is screwed down (two visible screw bosses at the top end in the renders). The body narrows into a **grip**, then widens into a **foot/head** at the bottom (presumed RFID antenna / battery, still undecided, see intent.md open questions).
- **Legacy ExternalCase layout:** `Body` = 106 × 68 × 22 tray shell (Pad + Thickness), sized to the board. `Top001` = top piece with a screen cutout (SubtractivePipe `ScreenFrame`), a label pocket and fillets. **Top001's BoundBox spans Y −204 … 64**, much larger than the board, so there's probably stray or extended geometry (`TopPlane` length 250 mm). Not yet investigated.

---

## Files in this project

| File | Role | Depends on | Status |
|---|---|---|---|
| `Params.FCStd` | VarSet: all parametric variables | — | ✅ created 2026-10-31 (K2R-00 + K2R-01: TopThickness + Battery group); audit OK |
| `MaTouchBoard.FCStd` | Rough filler: assembled MaTouch unit (LCD + PCB + back plate) as a 68 × 105 × 12.97 slab (12.97 since K2R-24, 2026-11-04), R3 corners, 4 × Ø3.2 through-holes on the .brd 56.15 × 94.50 pattern. No connector notches | `<<Params>>#VarSet.BoardEnvelope*`, `PcbHole*` | ✅ built by K2R-06. Envelope from Bradley's calipers; holes from the .brd (his caliper inset read 5 mm vs the .brd's 5.5) |
| `Pn532.FCStd` | Rough filler: Elechouse PN532 NFC Module V3 as a plain 42.7 × 40.4 × 4 slab, R5 corners (sketch arcs). No holes, no connector | `<<Params>>#VarSet.Pn532*` | ✅ built by K2R-04. Outline/thickness from `PN532_-Manual_V3.pdf` p.2; corner radius and 5 mm hole inset are Bradley's presumptions |
| `PN532_-Manual_V3.pdf` | Elechouse PN532 V3 user guide: outline dims only (no hole/radius dims) | — | reference |
| `Battery.FCStd` | Rough filler component: LiPo cell + "electronics shelf" (encloses PCB + wiring) + wire/JST plug out the −X side. Not printed; the case is built around it | `<<Params>>#VarSet.Battery*`, `BatConn*` | ✅ audit OK. Built by K2R-02 from a Save-As copy of `~/Projects/k2-rfid-cyd/docs/hardware/Battery.FCStd` (original untouched). Plug size + wire Ø are placeholders |
| `speaker.FCStd` (lowercase; macOS would clash with `Speaker.FCStd`) | Rough filler: speaker 35 × 25 × 6.3 body (R4 corners, sketch arcs), 30 × 20 obround cone recess 1 mm on the front (Z 0), Ø16 × 0.5 magnet on the back, Ø1.5 × 0.5 wire-exit nub on +X. Taped in place (no holes); case needs sound slots only. 160 mm lead + connector recorded in Params, not modelled | `<<Params>>#VarSet.Speaker*` | ✅ audit OK. Bradley's caliper model (original in git `842ca58`), rebuilt rules-compliant by K2R-11 with identical geometry (vol 5013.23) |
| `PowerSwitch.FCStd` | Rough filler: Gebildet 8 mm latching push button (Bradley's pick, 2026-11-04). Body `PowerSwitch`: M8 × 0.75 threaded body (real SubtractiveHelix thread), flange, cap, two 20 mm lead stubs. Z 0 = flange underside = outer face of the case wall. Body `PowerSwitchNut`: ISO 8675-style M8 hex (13 AF × 4), internally threaded, top at Z −PowerSwitchPanelThick. Goes in the case's left end face, bottom corner | `<<Params>>#VarSet.PowerSwitch*` (K2R-15) | ✅ built by K2R-16 2026-11-04, flex-tested (pitch/length/AF), saved 2026-11-04 09:52 (Bradley's approval), audit OK. FlangeT, CapH and lead sizes are estimates. Linked into `case_assembly` as `PowerSwitch` + `PowerSwitchNut` by K2R-17 (placement computed from Case001/Battery001 bboxes; re-run after moving either) |
| `RFIDCase.FCStd` | **The real case (plan rev 3, approved 2026-11-04).** Bodies `BottomTray` (K2R-20; incl. 4 bezel posts with heat-set insert holes; side openings appended by K2R-26: re-run K2R-26 after K2R-20) and `TopBezel` (K2R-23; screen opening, speaker slits, front button-head counterbores `BezelScrewHead*`; K2R-34 adds Bradley's screen-opening chamfer + slit-edge fillet, edges found geometrically: **re-run K2R-34 after any change upstream of them**, a plain recompute leaves the slit Fillet invalid when the slit count changes). Frame: origin = outline centre, Z 0 = outer bottom, same axes as case_assembly. Linked into case_assembly as `CaseTray` + `CaseBezel` by K2R-21, which also seats Pn532/Battery001/PowerSwitch(+Nut) on their features. **Rebuild order: Params macros (K2R-19, 22, 25, 30, 33) → K2R-20 → K2R-28 (bezel posts + Ø D2 insert holes) → K2R-26 (side openings + SD chamfer) → K2R-27 (edge fillets) → K2R-23 (bezel) → K2R-27 again → K2R-34 (bezel decor); then K2R-21 + K2R-32 in case_assembly (the `CaseFix_` joints seat the case on the standoffs).** Back screws use `ScrewHead*`, front screws `BezelScrewHead*`: separate on purpose (socket caps back, button heads front). A full K2R-20 re-run over the finished tray timed out the bridge's ~30 s cap once (it finished in the background), because every step recomputes everything downstream; from FreeCAD's own Macro menu there's no cap | Params (K2R-19 Shell/Layout/Mounting groups) | ✅ tray built + flex-tested, saved 10:45 2026-11-04. ✅ TopBezel + posts added and saved 10:57 2026-11-04, audit OK |
| `case_assembly.FCStd` | **Assembly-workbench** master assembly (Bradley, 2026-11-02): App::Links to MaTouchBoard (grounded), Pn532, Battery, speaker + 4 Fasteners-WB M2.5 × 12 (5 AF) `PCBStandoff`s. `StandoffFix_*` Fixed joints (K2R-12) seat each standoff's stud in a board back-face hole. 4 × M2.5 × 8 ISO 14579 screws, `ScrewFix_*` Fixed joints (K2R-14) to each standoff's female end, offset bound to `CaseBackScrewSeat` (flex-tested 2 → 3 → 2). Pn532/Battery/Speaker are hand-placed (no joints yet). Also holds a `Case001` link to `RoughCase.FCStd#Body`, Bradley's rough case shape (reference envelope); the old target-less `Case` link was deleted 2026-11-03 | the four filler FCStds, `RoughCase.FCStd`, Params | ✅ saved 2026-11-03 with the K2R-12/K2R-14 joints; **saved 2026-11-04 10:28** with Bradley's rearrangement (Case001, battery and switch moved by hand) and the PowerSwitch + PowerSwitchNut links, joined by Revolute `Joint008` at zero offset (K2R-18; the nut filler already sits PowerSwitchPanelThick behind the flange) (the Assembly object stays flagged "touched" after a save). Joints reference edges by name: re-run K2R-12 then K2R-14 if the board filler or a fastener changes. **Use Fixed joints for fasteners, not Screw joints**: a Screw joint only links turning to sliding and needs a Cylindrical joint too, and it leaves the spin (so the seated depth) free. Set a joint's Label *after* its type: `JointObject.Joint()` rewrites type words in the Label ("Screw" → "Fixed") |
| `K2-RFID-Case.FCStd` | **A2plus** assembly: 4 standoffs + **retired Waveshare** board | `./Hex-Standoff-M3-8mm-Male-Female.fcstd.FCStd`, `./K2-RFID-Case-v0.0.FCStd` (relative `sourceFile` paths) | ❌ **superseded hardware**; history only. **Its board source is gone**: v0.0 was overwritten with the rough case on 2026-11-02, then deleted on 2026-11-03, so an A2plus update would fail. Don't update it; use git history |
| `K2-RFID-Case-v0.0.FCStd` | **Deleted 2026-11-03** (Bradley, via Finder). It was an obsolete copy of `RoughCase.FCStd`; the Waveshare board geometry it once held is in git history (before 2026-11-02). The legacy A2plus assembly still names it by path, so that link is now dead | — | 🗑️ deleted |
| `RoughCase.FCStd` | **Rough case shape, reference only** (Bradley, 2026-11-02; Save-As of K2-RFID-Case-v0.0 on 2026-11-03). Body `Case` = 83.3 × 154.7 rectangle (Sketch, no dims), Pad 30, Fillet R10 on the 4 vertical edges, Pocket 58.2 × 89.6 R11.5 from Z 18 up to the top face (12 deep). Solid below Z 18. Linked into `case_assembly` as `Case001` (Bradley's link; the older `Case` link, placed at (16.161, 25.505, 0.071), lost its target and was deleted 2026-11-03). Not rules-compliant (literal values, Fillet, Pocket up to `Fillet.Face5`); the real rebuild is still `RFIDCase.FCStd` per plan.md | — | ⚠️ reference envelope only. The Waveshare geometry is in git history only (before 2026-11-02) |
| `ExternalCase.FCStd` | Legacy enclosure attempt (Feb 2026), sized to the Waveshare board | own Spreadsheet | ❌ superseded hardware + 48 audit issues + 3 DAG risks; form-factor reference only |
| `Hex-Standoff-M3-8mm-Male-Female.fcstd.FCStd` | Standoff part used by the assembly | — | ⚠️ 8 issues; vendor-style part, reference only |
| `Hex-Standoff-M3-15mm-Male-Female.fcstd` | Alternate standoff (unused by assembly) | — | ⚠️ 12 issues; reference only |
| `cube_test.FCStd` / `.3mf` | **Unrelated**: a "byLisaC / UniqueCreations" vase test. A copy also lives in `SupportGenerator/test_1/` | — | ⚠️ 25 issues; **not committed**, pending Bradley's decision to remove |

**Notes:**
- **Do not rename or move the A2plus source FCStd** `Hex-Standoff-M3-8mm-Male-Female.fcstd.FCStd` (its other source, `K2-RFID-Case-v0.0.FCStd`, was deleted on 2026-11-03). The assembly references them by relative path; the awkward double extension is load-bearing. If renaming is ever needed, use FreeCAD Save-As and re-point the A2plus `sourceFile`.
- ExternalCase's five `Image::ImagePlane` reference images are **embedded** in the FCStd (they resolve to FreeCAD's cache dir), so moving the PNGs into `images/` did not break them.
- The large Waveshare import (formerly `K2-RFID-Case-v0.0.FCStd`, now deleted) showed that opening all project docs in one `execute_python` call exceeds the bridge's ~40 s XML-RPC timeout. Open docs in one call, inspect in later calls.

---

## How to verify your change didn't break parametric

After any FreeCAD edit, before considering the task done:

```bash
python3 scripts/audit_parametric.py
```

The script is authoritative. If it reports violations, fix them via a `macros/*.FCMacro` change before saving or committing — never by direct coordinate edits or FCStd XML surgery.

**Baseline 2026-10-30: 93 issues, all in legacy reference files** (ExternalCase 48, Hex-Standoff-15mm 12, Hex-Standoff-8mm 8, cube_test 25). These are known debt, not regressions. **Added 2026-11-03 (Bradley): `RoughCase.FCStd`, 4 issues** (Sketch partly constrained, Pad 30 / Fillet 10 unbound, Pocket sketch partly constrained). It's a reference-only envelope, and the real case is the `RFIDCase.FCStd` rebuild. Treat a *new* issue in any file, or any issue in `RFIDCase.FCStd`/`Params.FCStd`, as a failure. No other exemptions.

The audit skips `RoughCase_backup.FCStd` (Bradley's untracked manual backup, gitignored) by exact name, via `UNTRACKED_BACKUPS` in `scripts/audit_parametric.py`. Keep that set in sync with `.gitignore`.

This project's `scripts/audit_parametric.py` is the SupportGenerator copy (all three known enum/property bug fixes + `require_laptop`) plus two fixes made here: `PartDesign::Hole` added to the feature-type loop (the upstream Diameter/Depth fix never ran, because Hole wasn't in the type list), and a case-insensitive `.fcstd` match (the lowercase `Hex-Standoff-M3-15mm-Male-Female.fcstd` was silently skipped). Known blind spots still remain: Thickness/SubtractivePipe values, Placement, AttachmentOffset.

---

## Memory files (deeper context)

`~/.claude/projects/-Users-bradleycorner-Documents-3dPrinting-Commercial-License-k2-RFID-Case/memory/MEMORY.md` indexes the persistent memories for this project. If you're unsure *why* a rule exists, read those files first — they trace each rule to a concrete past incident.

No project-scoped memories yet. The bootstrap state is tracked in the user-level memory `project_k2rfidcase_state.md`.

---

## Workflow notes

**Invariant (apply to every FreeCAD project — do not edit):**

- **Inspect/edit FreeCAD models via the MCP bridge — never with shell tools.** Do **not** `unzip`/`grep`/`cat`/`sed`/`strings`/etc. a `.FCStd`. Use the FreeCAD Robust MCP server: `get_connection_status` first, then `open_document`, `list_objects`, `inspect_object`, `execute_python`, and macros. This is **enforced** by a PreToolUse hook in `.claude/settings.json` (copied from the root `settings.template.json` during bootstrap) — raw shell access to `.FCStd` is blocked. Only fall back to read-only `unzip` if the MCP bridge is genuinely unreachable, and ask the user first.
- **MCP server auto-starts with FreeCAD.** If an `mcp__freecad__*` call fails, the right interpretation is "FreeCAD isn't running" — ask whether to launch it. Do **not** silently fall back to `unzip` + XML parsing, and do **not** retry the same MCP call.
- **Write changes as `macros/*.FCMacro` files**, not direct XML edits. Reasons: reviewable, re-runnable, idempotent-friendly, uses FreeCAD's own serialization.
- **Cross-document expressions**: use the canonical form `<<Params>>#VarSet.VarName`. The shorter `<<Params>>.VarName` form sometimes fails with "Params not found."
- **Run `python3 scripts/audit_parametric.py` before committing.** If it reports violations, fix via macro, not by editing FCStd XML.
- **Stop means stop; only Bradley's laptop counts.** If the laptop's FreeCAD or MCP bridge is unreachable, the plan isn't approved, or required files are missing, the task is **blocked**: report it with the evidence and end the turn. Do not install, download, or run any other FreeCAD, MCP server, VM, sandbox, or headless instance, or take any other route to the result not described here, including routes this file doesn't mention. Every validation run (FreeCAD checks, sweeps, audit) calls `require_laptop()` from `scripts/test_env_guard.py` first and quotes its banner. A result without a `TEST ENVIRONMENT VERIFIED` banner is **invalid**, not partial evidence, and must never be reported as passing. Never edit, stub, or bypass the guard, and never run `--enroll`; only Bradley enrolls the machine.

**Project-specific:**

- **`Params` name collision:** other projects (e.g. SupportGenerator) also have a doc named `Params`. `<<Params>>` resolves by document name, so **close any other project's Params before opening this one's.** `K2R-00` refuses to run if a foreign Params is open.
- Macros use the prefix **`K2R-NN-`** and are symlinked into `~/Library/Application Support/FreeCAD/v1-1/Macro/`.
- **MCP `run_macro` does not define `__file__`.** Macros derive `PROJECT_DIR` from `__file__` inside `try/except NameError` with a hard-coded fallback path (K2R-00 failed without it, 2026-10-31).
- **Bash commands whose text contains `.FCStd` are blocked by the guard hook, even if they only touch other files.** Edit docs that mention FCStd names with the Edit tool.
- **`sketch.solve()` returns a success code (0 = solved), not the DoF.** Read `sk.DoF` / `sk.FullyConstrained` / `sk.RedundantConstraints` / `sk.ConflictingConstraints`. Treating `solve()==0` as "fully constrained" hid a DoF-2 sketch on 2026-10-31.
- **A new document must be saved before it can hold `<<Params>>` expressions** ("Owner document not saved").
- **A document that `case_assembly` pulls in through a link is only partly loaded (`doc.Partial == True`), and `doc.save()` on it silently does nothing:** there's no error and no write. This was seen 2026-11-03 on Pn532. Before editing or saving a filler, check `doc.Partial`. If it's True, call `App.openDocument(path)` to load it fully (this discards any unsaved in-memory edits), then make the change again and save. Check the result with `ls -l -T`.
- **TechDraw (K2R-09) crashed FreeCAD 1.1.4 on 2026-10-31.** `doc.removeObject()` on a DrawPage whose views were still being projected on a background thread → SIGSEGV in `TechDraw::DrawPage::unsetupObject` (crash report `~/Library/Logs/DiagnosticReports/freecad-2026-10-31-164028.ips`). **Never delete TechDraw objects from a script; reuse and update them.** Views compute asynchronously: wait until vertex sets are stable before referencing `VertexN`/`EdgeN`.
- **The MCP bridge caps every call at ~30 s, `run_macro` AND `execute_python`** (a `timeout_ms` of 300000 was ignored on 2026-10-31). Keep each call short; split long work (e.g. TechDraw pages, one component per call) instead of raising timeouts. A timed-out call may leave FreeCAD busy: check `ps` before sending more.
- **AVG Antivirus Ransomware Shield guards `~/Documents` (confirmed 2026-10-31 from Bradley's screenshot).** Untrusted processes that change or delete files there get a pop-up that **auto-BLOCKS after a short countdown** if nobody answers. Seen: `/bin/zsh` deleting a PDF → `rm: Operation not permitted` (this blocks **any** `rm` through zsh: Claude Code's commands AND Bradley's own `! rm` / terminal; the pop-up he screenshotted was his own `rm`); FreeCAD overwriting a PDF via TechDraw export → silently not written (the call still reports success); a fast multi-file FreeCAD run → "possible ransomware" alert. AVG's readable log (`/Library/Logs/AVGAntivirus/service.log`) does not record these. **After any file write or delete in this folder, verify it with `ls -l -T` (mtime/size); never trust a success return.** Ask Bradley to click •••→Allow on the pop-up (it auto-blocks in a few seconds), or to delete/export from Finder or FreeCAD's own menus (a terminal `rm` is blocked like any zsh process). Don't suggest allowlisting `/bin/zsh` (it would open the shield to every shell script); allowing FreeCAD.app is the reasonable exception.
- **TechDraw annotations ignore `TextSize` unless `Font` is set** (FreeCAD 1.1.4: empty Font → fixed ~1.1 mm text). K2R-09 sets `Font = "osifont"`; with it, line pitch ≈ 2.2 × TextSize. Page geometry (measured): ProjGroup X/Y = Front-view centre; dimension X/Y = page-mm offset from its view's centre (unscaled). Check layouts by rendering the page's QGraphicsScene to a PNG in the scratchpad, not by exporting PDFs.
- **Bradley's TechDraw preference has Dimensions FontSize = 200 mm** (normal ≈ 3.5). Scripts set `dim.ViewObject.Fontsize` per dimension; the preference itself is untouched.
- **`MaTouchBoard.FCStd` contains the K2R-08 connector notches** (checked 2026-11-04: opened fully from disk, all 6 notch Pockets present and valid; the older "lost in the crash" note was stale).
- **A Params change does not mark dependent features in OTHER documents as touched** (2026-11-04, K2R-24: `Slab.Length` stayed 14 after recompute until the feature was `touch()`ed). After changing a Param, touch every object whose ExpressionEngine names `<<Params>>` in each dependent doc, then recompute, and check the BoundBox moved.
- **Put edge Fillets right after the plain outline Pad, before any cut** (RFIDCase, 2026-11-04, K2R-27). On the finished bezel, a Fillet's edge names shifted when CornerRadius changed (`?Edge7/10/…`, Invalid). On the plain pad they stayed put through the flex test. K2R-27 also re-finds the edges geometrically every run. When a cut fails only on some instances (2 of 4 countersinks), check for a **real geometry clash** before blaming the feature type: the corner countersinks were 0.58 mm from the curved surface, inside the 1 mm fillet. That's why CornerRadius went 6 → 4.
- **Never let a pad sit exactly tangent to a face** (2026-11-04: the Ø18 switch boss touched the floor top along a line). The B-rep reports valid, but the STL comes out open and non-manifold. Give it real overlap (`PowerSwitchBossFloorOverlap`). K2R-29 finds this kind of fault: it meshes every feature and reports the first one that won't close.
- **Prefer sketch arcs over PartDesign Fillets for plan-view corner radii.** A Fillet on `Pad` vertical edges lost its edge refs (`?EdgeN`) on the first Params-driven recompute (Pn532, 2026-10-31). The Battery fillets survived the same test, so this isn't universal. Always flex-test.
- **The Assembly solver ignores joints between parts that have no joint path to the grounded part** (seen 2026-11-04: `Joint008` nut ↔ switch, `asm.solve()` returned 0 and moved nothing). K2R-21 sets the nut's placement equal to the switch's instead. Joining the switch to the case would fix it properly, once the case is jointed to the board.
- The legacy assembly uses the **A2plus** addon (`a2p_Version` props). New assembly work should use the built-in Assembly workbench; don't extend the A2plus doc.
- Live FreeCAD is **1.1.4** (MCP_TOOLS_REFERENCE.md says 1.1.3 for its known-issue notes; those were not re-tested on 1.1.4).
- `cad_files/` holds downloaded non-FreeCAD reference geometry. `esp32-s3-touch-lcd-4_3.stp` is the **retired Waveshare** board, kept only for history. Don't design against it.
- **Firmware/hardware source of truth:** `~/Projects/k2-rfid-cyd` (separate repo; PlatformIO). If the board, peripherals or wiring change there, update the Assembly architecture section and plan.md Params here.

---

## Print profile

**Print 1 (PETG, `3mf/RFIDCase-plate.3mf`, 2026-11-04) finished.** Bradley's findings, fixed by K2R-33: the PN532 pegs were on the wrong diagonal and too close to the corners (now 7.3 mm in; the PCB is asymmetric), the battery bay was 0.5 mm short, and the microSD slot got an outside chamfer. The battery lead is too short for the bay's position; moving the bay is **on hold** (Bradley). The bay can't simply mirror to −X: the power switch body (X −28…−20, Y 59…77) is in the way.
**Bezel decor and the face-down print:** the 3 × 2 screen-opening chamfer is 34° from horizontal, so printed face down (K2R-29) it's a 2 mm-tall overhang over the screen opening. K2R-29 missed it until 2026-11-04: the chamfer is meshed as thin triangles that each touch the bed, and the report skipped any facet with a vertex on the bed (it now tests the facet centre). Check it on print 2; printing the bezel face up avoids it.

**Print orientation + STLs (K2R-29, 2026-11-04):** `stl/RFIDCase-BottomTray.stl` is printed floor down, as modelled. `stl/RFIDCase-TopBezel.stl` is printed **face down** (flipped 180° about X), so the bed finish lands on the visible front. Both are centred on X/Y with Z min 0, and both meshes are closed, manifold and one piece. Re-run K2R-29 after any model change; it never edits the model. Surfaces steeper than 45° that aren't on the bed are all short bridges or small holes: the microSD slot top (18 mm), the USB-C slot top (≈9.5 mm), the switch hole and recess tops (Ø8.3 / Ø12.1), the two Ø2 pin holes, the lower sides of the switch boss, and the 1 mm bottom-edge fillet on both parts (only its first ≈0.25 mm). No supports are planned. Check the 18 mm SD bridge on the first print.

**Slicer projects (Bradley, 2026-11-04, Creality Print 7.3):** `3mf/RFIDCase-plate.3mf` is the project the first gcode was sliced from. It's CR-PETG 240/70 on the High Temp Plate setting (physically a carbon-fibre-look smooth plate), 0.20 Standard with adaptive layer heights (0.17–0.32), 2 walls, 20% grid, no supports, and **painted fuzzy skin** on the tray sides and bezel edge (0.3 / 0.8). The gcode (gitignored) is `gcode/Object_1_PETG_2h8m.gcode`: 2 h 8 m, 83.6 g. `3mf/RFIDCase-SmoothPlate-PETG.3mf` is an earlier project without the paint (15% infill). **K2R-29 writes `3mf/RFIDCase-export.3mf` and refuses to overwrite either project file.**
