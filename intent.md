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
* **Sound chip:** separate audio module + speaker. Exact part **unconfirmed**: the firmware
  (`include/ui/ui_sound.h`) cites an I2S amp such as a MAX98357A on the Mabee GPIO port
  (DIN=GPIO19, BCLK=GPIO20, LRCLK=GPIO2), but no part number is recorded anywhere.
  The speaker needs a grille.
* **Ports/controls to keep reachable:** 2× USB-C (UART: flash/monitor/power; native USB), microSD
  slot, Flash and Reset buttons.
* **Power:** USB-C 5 V. The MaTouch has no battery charger.

Constraints:

* Must follow CAD_STANDARDS.md
* PN532 antenna side faces outward behind a thin wall (RF reads through plastic) *(inferred)*
* Touchscreen fully exposed; the UART USB-C reachable with the case closed
* Two-part shell (bottom tray + top bezel) joined by screws *(inferred from the 2 screw bosses in the renders)*
* Printable without supports
* Fits the Creality K2 Plus bed
* Target price $36–$45 (workspace default; confirm it applies)

Open questions for Bradley:

1. **MaTouch PCB outline, mounting-hole pattern and component heights:** no drawing or STEP in
   either repo. Calipers, or a Makerfabs STEP if one exists?
2. **Which PN532 module** (e.g. Elechouse V3 red board ~43 × 41 mm) and where should the antenna sit:
   in the foot, or behind the board?
3. **Sound chip part number + speaker size** (MAX98357A breakout? speaker diameter/depth?).
4. USB-only, or add a battery pack (would need a charger board, since the MaTouch has none)?
5. Should the native-USB port, microSD and buttons be open cutouts, or covered (pin-hole for Reset)?
