# Intent — k2-RFID-Case

> ⚠️ **DRAFT — written by Claude on 2026-10-30 from the existing files, not by Bradley.**
> intent.md is human input per PROJECT_BOOTSTRAP Step 3. Edit or replace anything below
> that is wrong, then delete this banner. Items marked *(inferred)* are guesses.

Goal:
Parametric handheld enclosure for a **Waveshare ESP32-S3-Touch-LCD-4.3** board, used as an
RFID tag tool for the Creality K2 filament system *(inferred from the project name)*.
Form factor follows the reference renders in `images/`: a screen-up handheld with a
display bezel at the top, a narrowed grip, and a wider foot/head section at the bottom
*(inferred: the foot houses the RFID antenna and/or battery)*.

Constraints:

* Must follow CAD_STANDARDS.md
* Board mounts on 4× M3 hex standoffs (M3 × 8 mm male-female, as in the current A2plus assembly)
* Touchscreen fully exposed; USB-C (and any buttons) reachable with the case closed *(inferred)*
* Two-part shell (bottom tray + top bezel) joined by screws *(inferred from the 2 screw bosses in the renders)*
* Printable without supports
* Fits the Creality K2 Plus bed
* Target price $36–$45 (workspace default — confirm this applies to this product)

Open questions for Bradley:

1. Which RFID reader module (e.g. RC522 / PN532) and where does its antenna sit?
2. Battery-powered (which cell?) or USB-powered only?
3. Is the target the K2 Plus CFS tags specifically, or general NFC/RFID read-write?
