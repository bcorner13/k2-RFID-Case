# Intent — k2-RFID-Case

> ⚠️ **DRAFT — written by Claude on 2026-10-30, not by Bradley.** intent.md is human input per
> PROJECT_BOOTSTRAP Step 3. Edit or replace anything wrong, then delete this banner.
> Hardware facts are sourced from the working firmware prototype `~/Projects/k2-rfid-cyd`
> (its CLAUDE.md, platformio.ini, TODO.md, `docs/MakerFabs/`) as of 2026-10-30.
> Items marked *(inferred)* are guesses.

Goal:
Parametric handheld enclosure for the **K2 RFID Tag Programmer**, a standalone tool that
reads and writes Creality K2 Plus CFS spool tags (MIFARE Classic 1K) through a touchscreen UI.
The form factor follows the reference renders in `images/`: screen facing up, a display bezel
at the top, a narrowed grip, and a wider foot/head at the bottom *(inferred: the foot houses
the PN532 antenna, so you "wave the tool over the spool")*.

Hardware to house: **three modules** (Bradley, 2026-10-30: "sound chip, RFID card, and the
display/hardware"), as wired in the working prototype:

* **Display/MCU board:** Makerfabs **MaTouch ESP32-S3 Parallel TFT 4.3" V3.1** (SKU E32S3RGB43), 800×480 IPS,
  GT911 capacitive touch. The LCD module QT4300H40R10-V03 measures **105.50 × 67.20 × 3.0 mm**,
  active area **95.04 × 53.86 mm** (panel spec).
  *Replaces the Waveshare ESP32-S3-Touch-LCD-4.3 (retired 2026-03-10: CH422G/PN532 I2C collision).
  All Feb 2026 CAD in this folder models the Waveshare board.*
* **RFID card:** PN532 module on the Mabee I2C port (HY2.0-4P / Grove cable). DIP switch S1=ON, S2=OFF (I2C mode).
* **Sound:** oval speaker with a flat rounded-rectangle mounting flange, on a twisted red/black
  lead (photo). **No separate amp board is visible in the photo**, so the "sound chip" may be the
  V3.1's onboard speaker driver (SPK connector). The firmware (`include/ui/ui_sound.h`) mentions
  an external I2S amp such as a MAX98357A only as an option. Confirm. Needs a grille.
* **Battery (seen in the photo, not in the firmware docs):** LiPo pouch cell with a 2-pin
  connector. The Makerfabs wiki lists USB 5 V power only, which may describe an older board
  revision. Confirm whether the V3.1 has a battery connector/charger.

Reference photo: `images/hardware-prototype-2026-10-30.jpeg` (location metadata stripped).
Manufacturer 3D model: Bradley is looking for one (2026-10-30). Prefer STEP over STL.
* **Ports/controls to keep reachable:** 2× USB-C (UART: flash/monitor/power; native USB), microSD
  slot, Flash and Reset buttons.
* **Power:** USB-C 5 V, plus the LiPo cell below (charging path unconfirmed).

Constraints:

* Must follow CAD_STANDARDS.md
* PN532 antenna side faces outward behind a thin wall (RF reads through plastic) *(inferred)*
* Touchscreen fully exposed; the UART USB-C reachable with the case closed
* Two-part shell (bottom tray + top bezel) joined by screws *(inferred from the 2 screw bosses in the renders)*
* Printable without supports
* Fits the Creality K2 Plus bed
* Target price $36–$45 (workspace default; confirm it applies)

Open questions for Bradley:

1. **MaTouch PCB outline, mounting-hole pattern and component heights:** no drawing or model in
   either repo. Bradley is looking for the manufacturer's STL/STEP; calipers are the fallback.
2. **Which PN532 module** (e.g. Elechouse V3 red board ~43 × 41 mm) and where should the antenna sit:
   in the foot, or behind the board?
3. **Sound:** onboard driver, or a separate amp board? Speaker outline and depth?
4. **Battery:** cell size/capacity, and how it charges (onboard connector on V3.1, or a separate charger board)?
5. Should the native-USB port, microSD and buttons be open cutouts, or covered (pin-hole for Reset)?
