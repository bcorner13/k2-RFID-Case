# k2-RFID-Case

Parametric handheld enclosure for the **K2 RFID Tag Programmer**: a Makerfabs MaTouch
ESP32-S3 4.3" V3.1 touchscreen, a PN532 RFID card and a sound module, used to read and write
Creality K2 Plus CFS spool tags. Designed in FreeCAD 1.1. Firmware lives in a separate repo (`k2-rfid-cyd`).

> The Feb 2026 FCStds model the earlier **Waveshare** ESP32-S3-Touch-LCD-4.3 board, which was
> retired in March 2026. They are kept for history and form-factor reference only.

**Status:** bootstrapped to the Commercial License standard on 2026-10-30. The design plan
(`plan.md`) is awaiting approval. The files at the root are Feb 2026 reference work, not the
production model.

## Files

| Path | Contents |
|---|---|
| `K2-RFID-Case.FCStd` | A2plus reference assembly: board on 4× M3 standoffs |
| `K2-RFID-Case-v0.0.FCStd` | Imported vendor STEP of the ESP32-S3 board |
| `ExternalCase.FCStd` | Legacy enclosure attempt (reference only) |
| `Hex-Standoff-*.FCStd` | M3 hex standoff parts |
| `Params.FCStd` | VarSet of all parameters (created by `macros/K2R-00-bootstrap_params.FCMacro`) |
| `cad_files/` | Downloaded reference geometry (STEP) |
| `images/` | Reference renders of the target form factor |
| `macros/` | FreeCAD macros (`K2R-NN-*`) |
| `scripts/` | `audit_parametric.py`, `test_env_guard.py` |
| `stl/`, `3mf/` | Print deliverables (empty until the first print-ready milestone) |

## Working on it

1. Open FreeCAD 1.1 and run `K2R-00-bootstrap_params` once to create `Params.FCStd`.
2. Read `CLAUDE.md` (project rules) and `plan.md` (approved plan) before changing geometry.
3. Run `python3 scripts/audit_parametric.py` before every commit.

Branching is GitFlow: `main` for verified print-ready releases, `develop` for active work, `feature/*` for iterations.
