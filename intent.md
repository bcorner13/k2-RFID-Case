# Intent — k2-RFID-Case

> ⚠️ **DRAFT — written by Claude on 2026-10-30/31, not by Bradley.** intent.md is human input per
> PROJECT_BOOTSTRAP Step 3. Edit or replace anything wrong, then delete this banner.
> Hardware facts come from the working firmware prototype `~/Projects/k2-rfid-cyd`, Bradley's
> parts photo, and Makerfabs' V3.1 schematic + EAGLE board file (GitHub
> `Makerfabs/ESP32-S3-Parallel-TFT-with-Touch-4.3inch/hardware/`).
> Items marked *(inferred)* are guesses.

Goal:
Parametric handheld enclosure for the **K2 RFID Tag Programmer**, a standalone tool that
reads and writes Creality K2 Plus CFS spool tags (MIFARE Classic 1K) through a touchscreen UI.
Bradley's layout direction (2026-10-31) is a landscape touchscreen. Keep the older design's handheld
silhouette: a wider screen head, narrowed grip, and wider lower section. Scale the screen head around
the current 4.3-inch display; the old renders are visual references, not dimensional drawings. Mount
the PN532 reader on the back of the case, with its antenna facing outward toward spool tags. A
front-side RFID symbol marking the antenna location is sufficient; the reader does not need a front
cutout. Mount the speaker and battery behind the display assembly, with ventilation slots for the
rear-mounted parts. The older front render's RFID symbol above the screen is a useful styling/location
cue; its old reader placement is superseded by the back-mounted reader direction.

Hardware to house (Bradley: "sound chip, RFID card, and the display/hardware"; the photo
`images/hardware-prototype-2026-10-30.jpeg` also shows the battery):

* **Display/MCU board:** Makerfabs **MaTouch ESP32-S3 Parallel TFT 4.3" V3.1** (SKU E32S3RGB43).
  PCB **67.15 × 105.50 mm** with 4 main mounting holes on a **56.15 × 94.50 mm** pattern
  (3.2 mm drill, sized M2.5), all from the `.brd`. LCD module **105.50 × 67.20 × 3.0 mm**, active area
  **95.04 × 53.86 mm** (panel spec). The sound amp (**MAX98357A**) and LiPo charger (**TP4056**) are
  **on the board** (V3.1 schematic).
  *Replaces the Waveshare ESP32-S3-Touch-LCD-4.3 (retired 2026-03-10). All Feb 2026 CAD in this
  folder models the Waveshare board.*
* **RFID card:** red PN532 module (V3-style, per the photo) on the Mabee I2C port (HY2.0-4P cable).
  DIP S1=ON, S2=OFF.
* **Speaker:** oval, flat rounded-rectangle flange, plugs into the board's SPK connector (1.25 mm).
* **Battery:** LiPo pouch cell, plugs into the board's BAT connector (JST 2.0 mm) and charges onboard.

Layout direction:

* **Screen:** landscape; the 105.50 mm screen axis runs horizontally.
* **RFID:** PN532 reader is mounted on the back of the case, with the antenna facing outward toward
  the spool through a thin wall. Add an RFID symbol on the front to mark the antenna location.
* **Rear hardware:** speaker and battery are mounted behind the display assembly. Add slots to let
  the rear-mounted speaker and battery area breathe; final slot placement and pattern must preserve
  the antenna wall, battery protection, and enclosure strength.

Edge features (from the `.brd`; landscape sides per Bradley 2026-11-03, viewed from the screen):
2× USB-C, Reset and Boot buttons, plus the battery and speaker sockets, on the **bottom** long edge;
Mabee connectors (PN532 cable) on the **left** short edge; microSD on the **right** short edge; no
ports on the **top**. Only one USB-C gets exposed: **the UART port** (Bradley, 2026-11-04): the firmware uploads and monitors over it (`ARDUINO_USB_CDC_ON_BOOT=0`), it auto-resets into download mode, and per the V3.1 schematic the charger is fed from it.

Constraints:

* Must follow CAD_STANDARDS.md
* PN532 antenna faces outward from the back behind a thin wall (RF reads through plastic); the spool
  tag is presented at the back (Bradley, 2026-11-03). The front symbol marks the antenna location.
* ~~Grips on the left and right sides (2026-11-03)~~ → **the current `case_assembly` layout is the goal (Bradley, 2026-11-04)**: 154.7 × 83.3, grip on the left end only
* (2026-11-04) Countersunk case-back screws, flush with the bottom; speaker slits (tape-mounted speaker);
  vented battery tray; internal posts holding the PN532; Reset/Boot holes; a power switch in the battery lead
* USB-C reaches the outside through a short extension to a panel socket in the lower section
  (Bradley, 2026-11-03); it plugs into the **UART** port (Bradley, 2026-11-04)
* Touchscreen fully exposed; the USB-C reachable with the case closed
* Two-part shell (bottom tray + top bezel) joined by screws *(inferred from the 2 screw bosses in the renders)*
* Pouch battery gets a loose bay: never press-fit, it swells
* Printable without supports
* Fits the Creality K2 Plus bed
* Target price $36–$45 (workspace default; confirm it applies)

Open questions for Bradley (calipers):

1. **Board stack height:** back of the tallest component to the glass face (the `.brd` is 2D).
2. **Speaker** flange outline and body depth.
3. Native-USB, microSD, Reset/Boot: open cutouts, or covered (pin-hole for Reset)?
4. ~~Screws: M2.5 or M3?~~ **Answered 2026-11-02: M2.5.** A physical M2.5 screw threads into the back-plate inserts. The board stands on M2.5 × 12 hex standoffs (stud into the inserts, M2.5 screw through the case back).
5. Exact rear stack/clearance, RFID symbol position, and ventilation-slot pattern after checking
   speaker, battery, board, and reader envelopes together.
