# Notes: Flamingo board

Why this board is the way it is. Convention: root [NOTES.md](../../NOTES.md). The board is
`global-x.flamingo`; `build/plan.py` generates it and says how to rebuild it.

## 2026-12-04  The custom board is laid out in Flamingo from the ESP32-P4 beta circuit

**Why:** the user asked for the custom board in Flamingo, credit-card size (85.60 x 53.98 mm, R3.18), parts on one side, every part in stock. They chose the upstream ESP32-P4 beta circuit as the basis (bigjosh/global-x-camera, branch `ccr-2fc483d6-bkdh6g`, `hardware/beta/p4/circuit/*.json`), with two control changes. `build/plan.py` reads those circuit files and the pad positions of the upstream routed board, so every part upstream fits sits where upstream routed it unless listed in `MOVE`; only the controls, the latch around the shutter switch, the LED and the antenna moved. All parts are on the front; the back carries only the six contact lands.
**Rejected:** the STM32N6 circuit this checkout's `docs/review/2026-11-10-pcb-readiness-punch-list.md` describes: upstream froze it on November 28. Placing by hand in the Flamingo UI: a script keeps the netlist tied to the upstream circuit files.
**Deferred:** routing. Test points, the TVS (D101), the alternative buck (U103 and its parts) and the other unfitted option footprints are left off; only the two antenna shunt positions (C701, C702) are kept.
**Evidence:** `run_drc` after the build: 62 unconnected nets (unrouted), 1 stock-out (module), 2 stock-low, 4 hole-to-hole (the camera slot, below), nothing else.

## 2026-12-04  Controls: thumbwheel for ASA, 30 mm slider for exposure

**Why:** the user asked for an ASA dial that clicks into 4 positions and a slider for exposure, and chose Alps RK10J11R0A0H (C470766) and Alps RS30111A602N (C370980). The thumbwheel has no detent: the 4 clicks come from a detent in the enclosure and firmware reads 4 zones.
**Rejected:** Alps SRBV141404/SRBV141201 4-position rotary switch (16.2 x 18.5 x 7.5 mm body, through-hole, 15-20 mm shaft); Nidec CS-4-14NA (load life 200 cycles); XKB SS14D07 slide switch; Alps RS08U111Z001 slider (8 mm travel) offered and not chosen. JLCPCB stocks no thin 4-detent rotary switch.
**Constraints:**
- RK10J11R0A0H is taper 3B, not linear (Alps catalogue p.372): the 4 zones are not equal angles. Calibrate the thresholds on the built board.
- Its wheel overhangs the land pattern only on the side away from the terminals: knob centre is 8.3 mm from the terminal row, radius 7, and the far locating slot sits 4.9 mm past centre (land pattern, p.373). With that slot 0.75 mm inside the board edge the rim stands 0.8 mm past the edge. More needs the slot opened into an edge notch, which departs from the Alps pattern. Sideways the tab lands (to 7.2 mm) are wider than the wheel.
- RS30111A602N: terminals 1 and 3 are the track ends, 2 the wiper (catalogue p.407). Lever is 15 mm long, standing off the parts side; the part is through-hole, so its five pins show on the back.

## 2026-12-04  Substitutions made for stock

**Why:** JLCPCB assembly stock, checked live on this date.
- RGB LED: upstream's SunLED XZMDKCBDDG45S-9 has none. Amicc A-SP1513R6GHB1C-A01-2A (C5355463) is also reverse-mount; pins 1 anode, 2 blue, 3 green, 4 red, 2.1 mm hole (datasheet p.9). The LCSC footprint is the part's bottom view, which is what the parts side sees.
- Shutter switch: Omron D2MQ-4L-105-1 (gold contacts) has none. D2MQ-4L-1 (C2734687, 31 in stock) has the same body and terminals with silver contacts, rated for a higher minimum load. The switch only moves microamps here; the gold part is the better one if it can be bought elsewhere. Hand-soldered either way, so the board carries it as a custom footprint.
- RTC: RV-3032-C7 in the -QA reel (C5366550); the -QC reel upstream names has none.
- Module: Waveshare ESP32-P4-Module has none at JLCPCB (footprint C9900231729); buy it from Waveshare and hand-solder, as upstream does.
- Low: SI2333DDS (C183004, 31) and the 12 MHz oscillator ECS-2520MVLC-120-CN-TR (C17361989, 42).
**Rejected:** the higher-stock clones the MPN search offered for TLV70012 (C2940624) and SI2333DDS (C5122041).

## 2026-12-04  Chip antenna in place of upstream's printed antenna

**Why:** Flamingo cannot draw copper shapes as a footprint, so upstream's printed inverted-F antenna cannot be carried over. Walsin RFANT3216120A5T (C127629) with its datasheet's 6.8 nH series part (L701, where R701 was) stands in.
**Deferred:** the antenna's exact position and the ground cut-back follow the datasheet's land pattern (p.3: 6 x 6 mm empty area) and must be set when the ground pour is drawn. The match will need tuning on a built board: a cell and two magnets sit beside it. A pour keep-out marks the area.

## 2026-12-04  What Flamingo could not express

- No openings inside the outline (`outlineToPolygon` takes one closed chain). The camera slot (7.1 x 9.2 mm, R0.8, as upstream) is four overlapping 1.6 mm milled slots round its edge plus an all-layer keep-out. DRC reports the four overlaps as hole-to-hole. Confirm the slot with the board house when ordering, or add cut-outs to Flamingo.
- No library part without an LCSC id. The shutter switch lands, cell and charge wire pads, contact row and antenna shunt positions are written into the board file by `plan.py inject`.
- No part-to-part spacing check in DRC. `plan.py inject` prints pad-box overlaps; bodies larger than their pads (slider, wheel, switch) were checked by eye.
- The default clearance is 0.15 mm, not 0.20: the BM28 camera connector's own pads are 0.17 mm apart.
- The LCSC BM28 footprint numbers pads round the part; upstream numbers them as the camera plug's pins. Odd pin 2k+1 is LCSC pad 16+k, even pin 2k+2 is pad 15-k (`padmap` in `plan.py`), checked against upstream's pad positions by the fit in `plan.py` (worst pad error 0.28 mm, on Q102).

## 2026-12-04  Second thumbwheel for exposure; shutter switch on the right edge

**Why:** the user asked for the side-facing shutter switch below the ASA thumbwheel, and for a thinner, side-facing exposure slider, falling back to a thumbwheel mirrored to the ASA one. Shown the in-stock sliders, they chose the mirrored thumbwheel: a second RK10J11R0A0H (C470766, 773 in stock) at (8.0, 7.9), wired like RV501 (pin 1 3V3, 2 wiper, 3 and 6 GND) so both wheels read the same way for the same rotation.
**Rejected** (JLCPCB stock on 2026-12-04):
- Alps RS30111A602N (C370980), the first choice: 45 x 8 mm on the board with a 15 mm upright lever.
- Alps RS20H11AA01U (C278354, 1,718 in stock): the only in-stock slider whose lever leaves sideways (datasheet p.2: lever 4.5 mm in the board plane, body 4 mm off the mounting surface), but 35 x 12 mm on the board, through-hole, 5 kOhm.
- Alps RS08U111Z001 (C202411, 1,600): 13.2 x 3 mm, but lever direction vertical, lever 0.6 mm, travel 8 mm (p.1).
- Alps RDC1022A05 (C202389, 1,067): 6.9 mm wide, 22 mm travel, 200,000 cycles (p.1), but the 4.5 mm lever pin leaves the face opposite the terminals (p.2), so it stands up from the board.
- CTR C0510N-H2.0-B104-00S (C18213448): lever on top, 5 mm travel (p.2-3). G-Switch RA1010N-1H-2016-B50K-000 (C22466465) is a 16 mm thumbwheel, not a slider (p.1).

**Constraint:** JLCPCB files the Alps RDC10 parts under Sensors, not Potentiometers; a potentiometer-only search misses them.
**Moved to make room:** SW101 to the right edge, centre 20.0 mm down, turned 270 so the lever is over that edge. Card socket J401 and its eight passives 7 mm down. Clock, accelerometer and their passives to the left of the card socket (-14.5, -7.6). Latch parts from the top-left to the top centre beside the regulator (+34, -6). Cell outline 1 mm down (16.5 to 53.0) to clear the new wheel's terminals.
**Deferred:** a search outside LCSC for a narrow side-lever slider (asked 2026-12-04). A part found there would be hand-soldered or consigned.
**Generator stale:** the board file is the source of truth from here. `build/plan.py rebuild` starts again from the first placement and discards these moves; `build/plan.py check <board>` still lists parts that sit too close.

## 2026-12-04  Correction: exposure wheel on the back face, shutter switch on the top edge

**Why:** the entry above misread the request. The user meant the second wheel mirrored through the board (one wheel on the front face, one on the back, same corner) and the shutter switch on the long edge beside the wheels; they confirmed both from drawings.
**Now:** RV502 is on the back face at (74.1, 7.9), 3.5 mm along the edge from RV501 (77.6, 7.9); both rims pass the top edge by 0.8 mm. SW101 is on the top edge at x 64.5, lever over the edge. The card socket, clock and accelerometer are back at upstream's positions and the cell outline is back at 15.5 to 52.0. The regulator block sits left of the switch (-9.5, -1.0 from where it was), the latch row left of that, and U302 with C304 0.8 mm lower to clear the switch pads. Labels of U302 and C303 are hidden (they landed on pads).
**Constraint:** the two wheels cannot sit exactly back to back in a 1.6 mm board. Each wheel has two locating tabs 0.9 mm long (RK10J datasheet p.373 side view) in 2.2 mm slots, at the same x on both faces, so they would meet inside the board. The 3.5 mm offset keeps the two parts' slot pads (3.0 mm long) 0.5 mm apart. A 2.0 mm board would allow an exact stack with 0.2 mm to spare. Each wheel's slots open under the other wheel's body; check that with real parts.
**Wiring:** RV502 has its ends swapped (pin 1 GND, pin 3 3V3) because it faces the other way: rolling both rims the same way moves both readings the same way. Taper is 3B on both, so the curves still differ in shape; firmware calibrates each wheel.
**Cost:** parts are now fitted on both faces (one part on the back), against the first brief's "one side if it can all fit".
**Rejected (search outside LCSC, 2026-12-04):** no slide pot at DigiKey, Mouser, Arrow, Farnell, TME or RS is both side-actuated and at most 8 mm deep. Nearest: CTS 448UA3103BDN, side lever, 10 mm travel, body 23.7 x 10.5 mm (CTS 448 datasheet p.3, Figure 2), DigiKey stock 902. Alps RD7, TT PSM/PSS, Bourns PTA/PTL/PDV, Panasonic EWA/EVA, Same Sky PTNS and Noble XVJ have top levers, are wider, or are obsolete. Mouser and TME stock could not be read.

## 2026-12-04  2.0 mm board, wheels stacked, cell in an open notch

**Why:** the user asked for a 2.0 mm board so the two wheels can sit exactly back to back, for the cell area to be cut out of the board, and for the switch to be modelled for enclosure work.
**Thickness:** 2.0 mm is a fab order setting. Flamingo has no thickness field: its 3D view and STEP export always draw 1.6 mm (`BOARD_T` in Flamingo's `packages/server/src/step.ts` and `packages/ui/src/viewer3d/scene.ts`). The mechanical model in `../../cadgang/cells.json` is the one drawn at 2.0 mm.
**Wheels:** RV502 is on the back face at (77.6, 7.9), coaxial with RV501. RV502's footprint in the board file has no slot pads of its own: its two locating tabs enter RV501's plated slots from the back (0.9 + 0.9 mm of tab in 2.0 mm of board). Two coincident slots failed DRC (clearance on every layer, hole-to-hole) and would be double drill hits. Re-placing C470766 from the library brings the slots back; delete pad 7 again.
**Outline:** the board is an L. Everything left of x 25.6 and below y 15.0 (from the top) is gone: the cell box (1.0, 15.5) to (25.1, 52.0) plus 0.5 mm, open to the left and bottom edges. New corners have a 1.0 mm radius. The cell's silk outline is removed with the board under it.
**Rejected:** a closed window (leaves a 1 mm rail on the left and a 2 mm rail below the cell), and the notch plus removing the whole strip below the module (the antenna, cell and charge pads, fuse and clock parts would all have to move). The user picked the open notch from drawings.
**Moved:** the J201 contact row and its two magnet holes were behind the cell. They are now in the top-left corner: J201 at (16.45, 7.5 from the top) on the back, holes at x 9.4 and 22.4. The pattern is unchanged, so upstream's magnetic adapter still fits the pads; whether it clears the enclosure there is unchecked.
**Constraint:** a 2.0 mm board is a different stackup from the 1.6 mm one, so the antenna feed track width has to be worked out for the 2.0 mm stackup when routing starts.
**Switch model:** SW101 is modelled in `../../cadgang/cells.json` as cells `custom_pcb_board` (the L plate, 2.0 mm), `shutter_switch_d2mq` (case, lever, terminals) and `custom_pcb_with_switch`; exported to `../../global_x_custom_pcb_sw101.step`. Frame is Flamingo's: x left to right from the parts side, y up, back face z 0, parts face z 2.0. Placement follows upstream's flat footprint (case bottom 7.8 mm below the board edge, hole line 6.2 mm below it, pivot toward the wheels). Dimensions are from the D2MQ datasheet p.2 (case, holes, terminals) and p.3 (lever). Not dimensioned there and scaled from the p.3 drawing: base step height 2.8, post width 3.1, lever arm 0.8 thick and 6.9 long.
**For the button (D2MQ datasheet p.3, hinge lever table):** the lever nub stands at most 2.5 mm beyond the board edge when free (FP 8.7 max), switches at 0.9 +/- 0.5 mm beyond it (OP 7.1 +/- 0.5), must be allowed at least 0.3 mm more travel (OT), and takes 0.39 N at most (OF). The `lever_deg` parameter poses the lever: 21.4 free, 6.4 switching, 3.6 after minimum overtravel.
**Constraint (cadgang):** the old vacuum-formed enclosure cells in that document use up the kernel's memory, so a cell added after them can fail with "out of memory" on a plain box. Adding with `checks: false` and rendering the new cell on its own works.

## 2026-12-04  Board shrunk 1.65 mm per side to sit inside a card-size shell

**Why:** the enclosure is now a milled card-size shell with 1.5 mm walls (root `../../NOTES.md`, same date), so the board is the card inset 1.65 mm on every side (wall 1.5 + gap 0.15, as Wink V2): 82.3 x 50.68, corners 1.5. Flamingo coordinates stay the card's, so they are also the shell's: the board runs x 1.65..83.95, y 1.65..52.33 from the top.
**Rejected:** keeping the full-size board and growing the shell around it; the shell would stop being card size.
**Moved:** the cell notch edge from x 25.6 to 26.2 (the cell keeps its room beside the left wall); both thumbwheels to (76.4, 9.55); SW101 to (64.5, 1.65) on the new top edge; C202 to (58.75, 2.65); U302, C304 and C303 down 1.75, C311 and C307 down 1.5, C301 left 1.0, C306 above U303; the right-hand block (J401 and the parts around it, U601, U602) left 1.65. Labels of C312, R406, U302 and C303 are hidden where they fell on pads.
**Constraint:** `build/plan.py check` now prints `[('U301', 'RV501')]`. It compares bounding boxes; U301 is 1.2 mm from the nearest wheel pad and Flamingo's own courtyard check passes. The antenna pour keepout now extends past the bottom board edge, which is harmless.
**Not yet done:** the camera connector, its slot and regulators are still mid-board; they move to the bottom edge at x 64.5 once the camera mount is settled, and the screw holes and camera notch proposed in the enclosure model are not on the board.
**Supersedes** the switch-model line of the previous entry: `custom_pcb_with_switch` and `global_x_custom_pcb_sw101.step` are gone; the board and switch are in `../../global_x_card_enclosure_assembly.step`. `custom_pcb_board` is now the inset plate at z 3.7..5.7 (z 0 = shell back face).
**Evidence:** DRC 66 = 62 unconnected (unrouted) + 4 hole-to-hole in the camera slot (known). Backup of the board before the shrink was a scratch copy only.

## 2026-12-04  USB-C charging and firmware download added; board whole again; switch and card socket moved for flush controls

**Why:** the user asked for "usb-c to charge the battery", "the ability to update firmware via usb-c", the shutter button and the inserted card flush with the enclosure, and "make the pcb whole again" with the cell on it. The user chose the left short edge for the port (over the bottom and top long edges).
**Departs from upstream:** upstream decided on November 29 and 30 to have no USB connector and no charger (pogo contacts, updates from the card, GPIO24/25 unconnected; `docs/custom-pcb/p4-hardware-questions.md` question 6, "it adds about 3.2 mm and breaks the 5 mm stack"). This board's thin part is 6.6 mm, so the 3.26 mm receptacle fits. The contact row J201 stays.
**Added (all placed, none routed):**
- J105 TYPE-C-31-M-12 (C165948, 3,121 in stock): 16-contact USB 2.0 receptacle, 8.94 wide, 3.26 above the board (its drawing). Placed 0.35 mm further out than the drawing's board-edge line so its face is 0.3 mm behind the shell face.
- R115, R116 5.1 k (C105872) from CC1 and CC2 to ground. The value is the usual USB-C sink value and was not checked against a stored document.
- U102 MCP73831T-2ACI/OT (C424093, 2,935 in stock): 4.20 V (Microchip DS20001984, product identification page); SOT-23-5 pins 1 STAT, 2 VSS, 3 VBAT, 4 VDD, 5 PROG (p.1, Table 3-1 on p.11); 100 mA with R117 10 k (p.3). The cell's standard charge is 0.5C, 105 mA, to 4.2 V (Grepow specification p.6). C107 and C109 are 10 uF; the datasheet's curves use 4.7 uF (p.8) and its minimum-value text was not read. STAT is left open: it drives to VDD, 5 V, when charging completes (p.4), so it cannot go straight to a 3.3 V pin.
- U103 USBLC6-2SC6 (C7519) on D+, D- and VBUS: pins 1 and 6 one line, 3 and 4 the other, 2 ground, 5 VBUS (UMW copy p.1). Flamingo's search shows no stock figure for it; its stock check did not flag it.
- R118, R119 22 ohm (C114765, upstream's value for the USB pads) to module pad 50 (GPIO24, D-) and pad 51 (GPIO25, D+). These are the USB Serial/JTAG pins by default (ESP32-P4 datasheet PDF pp.24-26), and the ROM downloads over that port in joint download boot (PDF pp.36-39, Table 3-3).
- Q103 SI2312CDS with R120/R121 100 k / 100 k from VBUS: USB power pulls FORCE_ON low, so the latch is on while the cable is in, including in download mode when HOLD is low. Gate threshold 0.45 to 1.0 V (Vishay datasheet p.2); the gate sits at half of VBUS. The same node, VBUS_SENSE, goes to module pad 60 (GPIO33).
**Constraints found:** (1) LCSC's datasheet link for C424093 serves the wrong document (an ME6215 regulator); the charger was read from Microchip's own PDF. (2) The camera is powered whenever the cable is in, and it shares the charger's 100 mA with the cell, so charging may never reach termination while the camera is awake; firmware should sleep when VBUS_SENSE is high. (3) A cell too flat to run the regulator cannot be flashed until it has charged. (4) With no working firmware, download mode still needs BOOT held low at reset, which is on J201 only. Whether esptool can reset the chip into download mode over this port unaided was not read in a stored document.
**Rejected:** STAT to a GPIO for a charge indicator (5 V output; needs a divider or the open-drain MCP73832); moving C202 away from the regulator to let the shutter button be 2.9 mm high (it stays, and the button is 2.3 mm high).
**Moved:** outline back to the whole rounded rectangle (1.65 mm inset). J401 1.0 mm inboard, so a locked card ends on the shell face: the card stands 2.8 mm past the socket's front when locked, 1.9 pushed, 6.2 ejected (Molex SD-503398-003 sheet 1), and the front is 0.35 mm beyond the land pattern as read off sheet 2 (overall length is +/-0.3). C301 to (71.6, 35.3), C306 to (68.0, 31.26) and U303 0.4 mm left to clear it. SW101 3.43 mm inboard to (64.5, 48.9) so its lever rests behind a flush button (root notes, same date). U302, C303 and C304 from under the switch pads to below the camera slot at y 18.5; C302 to (66.0, 37.23). J201 and its two magnet holes 1.6 mm right, clear of the receptacle. Cell pads J101 and J102 to (23.7, 41.1) and (19.7, 41.1), above the cell's protection-board end, so the cell wires no longer pass the antenna. The cell now lies on the board at x 2.1 to 26.2, y 2.6 to 39.1 (`CELL` in `build/plan.py`). Labels of C302, R302 and C311 hidden where they fell on pads.
**Supersedes** the "Not yet done" line of the previous entry: the lens is at x 76.4, not 64.5. Still not on the board: the camera connector's move, the camera notch (R604 is under it) and the four screw holes; enclosure screw 1 is now planned at (16.5, 50.2).
**Evidence:** DRC 76 = 71 unconnected (unrouted; nine new nets) + 4 hole-to-hole in the camera slot + 1 stock-out (the module, bought from Waveshare); no clearance errors. `build/plan.py check` prints only the known U301/RV501 pair. Datasheets added to `datasheets/` (connector, charger, card socket, cell, chip, ESD, FETs).

## 2026-12-05  Four side-view edge LEDs: green and blue by the wheels, card read/write, charge

**Why:** the user asked to "update pcb in flamingo to add leds", "add charge led next to usb" and "add read write led next to sd card slot"; the green and blue ones are the two light windows they marked on the shell's bridge between the wheels.
**Added (placed and netted, not routed):** all Lite-On LTST-S220, side looking, 2.15 long, 0.6 high, 1.0 deep with the lens (package drawing, p.1 of the green and red sheets), so the light leaves 0.3 mm above the board. LCSC symbol pin 1 is the cathode, pin 2 the anode; the lens is toward the footprint's +y (checked on the placed courtyards).
- D502 LTST-S220TGKT green (C160470) at (80.65, 51.2) and D503 LTST-S220TBKT blue (C160471) at (72.15, 51.2), lenses to the top edge, under the ASA wheel's rim. Anodes on VLATCH like D501; cathodes through R504 and R505 (510, at (35, 39.3) and (29, 39.3), beside R502 and R503) to LED_G and LED_B. They show the same two signals as D501, which stays.
- D504 LTST-S220KRKT red (C284935) at (82.85, 35.2), lens to the right edge, 2.2 mm above the card slot's end. Anode VLATCH, cathode through R506 (1 k, at (82.6, 37.7)) to SD_LED on module pad 21, GPIO6: low lights it. Nothing in hardware knows when the card is busy, so firmware has to drive it.
- D505 LTST-S220KRKT red at (4.95, 51.2), lens to the top edge 5 mm from the USB corner. VBUS through R122 (1 k, at (7.4, 51.4)) to the anode, cathode on U102 STAT (pad 1), net CHG_STAT: about 2.6 mA while charging. STAT is low through preconditioning, fast charge and constant voltage and high when charge is complete (MCP73831 DS20001984 Figure 4-1, p.13; Table 5-1, p.15); it sinks 25 mA at most, 0.4 V typical at 4 mA (p.4); section 3.3 (p.11) names an LED as its use. This supersedes "STAT is left open" in the USB-C entry: the 5 V level never reaches a module pin.
**Moved:** R402, R405, R406 0.9 mm left (to x 81.65, 80.4, 79.15) to clear D504. Labels of R402, R405, D502 and R122 hidden where they fell on pads.
**Rejected:**
- The charge LED on the left edge itself: above the receptacle the LED's pads would pass the board's top edge, below it the LED would lie on the cell (cell top at y 39.1, receptacle shell pad from y 40.77). It is on the top edge beside the corner instead.
- Lite-On LTST-S270 (1.65 mm long): LCSC serves a Togialed TJ-S1706 sheet for the blue, red and orange ones (C125115, C125114, C160472), and Lite-On's own download addresses returned a stub page. Only the S220 family had Lite-On sheets for all three colours.
- GPIO34 to GPIO38 for the card LED: they are strapping pins (ESP32-P4 datasheet PDF p.27; Table 3-1, PDF p.36). GPIO6 is an ordinary VDD_LP pin (PDF p.14) on the pad next to SD_CD.
- Current-limit resistors for D502 and D503 beside the LEDs: RV501's courtyard is one box over the whole wheel (x 69.4 to 83.4, y 38.83 to 53.84), so they sit by the other LED resistors.
**Constraints:**
- Green needs 2.8 to 3.6 V and blue 2.8 to 3.8 V at 20 mA (electrical tables of their sheets), fed from VLATCH (the cell) through 510 ohm: both dim as the cell runs down, as upstream's D501 does.
- DRC reports RV501 against D502 and against D503 (courtyard overlap). Intended: the LEDs are 0.6 high under the wheel's rim, which starts 1.5 mm above the board, and outside its 10.4 mm body.
- The blue sheet's package drawing was not opened; its LCSC courtyard matches the other two.
**Found, not fixed:** two of the shell's seven screws land on parts. s6 (43.5, 49.3) is on C101, C102 and Q101. s9 (10.0, 41.5) is on C107 and R116, and its 4 mm boss comes within 1.66 mm of a J105 pad (boss radius 2.0). s3, s4, s5, s7 and s8 are clear by 2.3 mm or more. No screw holes are on the board yet: the parts or the screws have to move first.
**Evidence:** DRC 88 = 77 unconnected (unrouted; six new nets) + 4 hole-to-hole in the camera slot + 2 courtyard (above) + 3 silk-over-pad (C301's label on U301) + 2 stock-out (the module, and Q101 SI2333DDS now at 0); no clearance errors. `build/plan.py check` adds RV501/D502, RV501/D503 and RV501/R506 (bounding boxes; R506 is 1.3 mm from the nearest wheel pad). The mechanical model carries the four LEDs and passes its fit check. Datasheets added: `datasheets/LTST-S220TGKT-C160470.pdf`, `datasheets/LTST-S220TBKT-C160471.pdf`, `datasheets/LTST-S220KRKT-C284935.pdf`.

## 2026-12-05  Board follows the enclosure's fourth round

Why each move was made is in the root `NOTES.md` entry of the same date.
- **Moved:** RV501 and RV502 to (75.4, 43.68); D502 to (79.65, 51.2), D503 to (71.15, 51.2); SW101 and its silk outline to x 63.65; R107 to R110 to x 58.68 and U301 to x 68.47 (out of the moved switch's and wheel's way); R604 to (81.9, 10.5), out of the camera notch; J301 to the back face at (75.4, 16.5).
- **Added:** D506 (C693902) at (75.4, 52.11) on a tab of the outline (x 73.6 to 77.2, out to y 52.76), anode on VLATCH, cathode through R507 (510) to U201.56, on net LED_W (the pin's old net LED_R had nothing else on it). The camera notch in the outline (x 71.9 to 78.9, to y 6.6, 0.8 corners). Five 2.2 mm unplated holes at the screws: (81.1, 4.5), (62.7, 4.5), (28.4, 49.3), (75.4, 34.6), (28.4, 4.5).
- **Removed:** the keepout of the old camera cut-out.
- **Non-obvious:** J401 is turned 270, so its signal pads are at x 81 to 82.1 and only shell tabs reach y 33.79, at x below 72 and above 80.6. A hole at (75.4, 34.6) is clear of it. Flamingo's check does not compare unnetted pads with others: D506 at y 51.68 lay on RV501's peg pad and was not reported.
- **Evidence:** check shows no clearance, edge or hole errors; left are 75 unconnected (unrouted), courtyard overlaps of RV501 with D502, D503 and D506 (the wheel's courtyard covers them), one silk-over-pad (D506's label), two stock-outs. **Open:** R507 is the green and blue lights' 510 ohm, copied, not worked out. The white light needs 2.75 to 3.65 V at 20 mA (`datasheets/MHS171WDT-C2-C693902.pdf` p.4): check it against VLATCH and pick the value. Check the footprint's pad 1 against the sheet's anode (p.2) before fabrication.

## 2026-12-05  Notch behind the shutter button; U101, C106, C202, R111 moved

Why is in the root `NOTES.md` entry "Shutter button: scallop stops under the roof".
- **Outline:** arc in the top edge from x 57.06 to 65.24, centre (61.15, 65.98), radius 14.25: 0.6 mm deep at the middle. 20 segments now.
- **Moved (nothing is routed):** U101 to y 47.98 (0.5 down, out from under the pressed button's flange); C106 to (54.35, 51.05); C202 to (48.0, 51.05); R111 to x 51.3 to make room for C106. C106 and C202 are 22 uF 0603 blocks 1.4 high in Flamingo, taller than the 0.75 left under the button.
- **Constraint:** nothing taller than 0.75 mm on the front face in x 55.75 to 66.55, y 49.6 to the edge.
- **Not checked:** how far C106 may sit from U101 (layout guidance in the TPS63802 datasheet not read for this move), and C202's distance to the module pin it serves.
- **Evidence:** check shows no clearance, edge or hole errors; the rest is as before (unrouted nets, the wheel's courtyard over its LEDs, one label on a pad, two stock-outs). STEP re-exported to `fab/global-x.step`.
- Board before this change: scratch copy only (`global-x.before-button-notch.flamingo`), not kept in the repo.

## 2026-12-06  U602, C603, C604, C605 moved 0.5 mm away from the camera cradle

The shell's cradle rib behind the camera head grew to y 7.38 (root NOTES.md, same date) and overlapped U602's block by 0.12 mm3. U602, C603, C604 and C605 moved from y 8.33 to 8.83, x and rotation unchanged; U602 now starts 0.45 mm from the rib. DRC count is unchanged at 81 (unrouted nets, the RV501 courtyard overlaps, one silk-over-pad, two stock-outs); nothing is routed, so no tracks moved. Not checked: any placement guidance for the LIS2DW12 in its datasheet. Pre-move copy of the board is a scratch file only.

## 2026-12-06  J301 moved above the camera module's plug

The adapter flex is replaced by a rigid riser board (root NOTES.md, same date), so J301 has to sit straight above the module's plug: moved on the back face from (75.4, 16.5) to (75.4, 9.92), rotation 0. Its pads end at y 8.92, 2.3 mm from the camera notch (y 6.6); no other part is on the back face there. DRC count unchanged at 81 (unrouted nets, the RV501 courtyard overlaps, one silk-over-pad, stock-outs). `fab/global-x.step` re-exported; `flamingo_board_parts` `rev` is 10.

Unverified: the rotation (0 or 180). Read from `datasheets/camera/CAM-56G3_DB5264_module_brief.pdf` p.2 Figure 1 and the bend as modelled, pin 1 lands at low x, high y, where pad 16 (pin 1 by `padmap`) is at rotation 0. Check against a real module before routing the camera nets.

## 2026-12-06  SW101 moved 2.61 mm left; regulator parts rearranged round it

Why is in the root `NOTES.md` entry "Review of four mechanisms" of the same date: the shutter button now pushes the switch lever near its pivot, so the switch moved to keep the push on the button's centre line.

- **SW101:** x 63.65 to 61.04, y and rotation unchanged. Its case now covers x 56.94 to 65.14, and the lever sweeps x 57.49 to 62.04 above y 47.15, 0.15 over the board: nothing may stand there.
- **Regulator, moved as one:** U101 to x 55.42, L101 to x 52.75, C106 to x 53.1 (each 1.25 left). C104 and C105 to x 54.6 (1.55 left, which leaves a column beside them).
- **Feedback divider, above U101 with REG_FB on the right-hand pads, next to pin 4:** R108 to (56.3, 49.75) turned 180, R107 to (56.3, 50.6) turned 0. Both are 0402, under the 0.75 allowed below the button's flange.
- **Enable divider, in the column right of C104 and C105 with REG_EN on the upper pads, next to pin 1:** R109 to (56.3, 45.9) turned 90, R110 to (56.3, 44.1) turned 270.
- **Out of the way:** R105 to x 51.05, R111 to x 50.9, C313 to (55.2, 42.75) turned 0 (above Y301), R302 and R303 to y 37.1 (below the switch's solder pads).
- **Constraint:** U101's FB and EN pins face the switch, so their resistors can no longer sit beside it; they sit above and below.
- **Not checked:** TPS63802 layout guidance for these distances (data sheet not read for this move); C313's distance to the Y301 pin it serves.
- **Evidence:** check count is back to 81 (unrouted nets, the RV501 courtyard overlaps, one silk over a pad); the move added none. Nothing is routed. STEP re-exported to `fab/global-x.step`; `flamingo_board_parts` (`rev` 11) reports every part clear, also with the button pressed.
- Board before this change: scratch copy only, not kept in the repo.

## 2026-12-06  Button notch deeper and further left; SW101 6.4 mm inboard; parts cleared from under the button guide

Why is in the root `NOTES.md` entry "Shutter button: full travel on the lever tip, a long guide, scallop off the band" of the same date.

- **Outline:** the arc in the top edge now runs from x 52.74 to 63.78, centre (58.26, 61.062), radius 10.332: 1.6 mm deep at the middle. Was x 57.06 to 65.24, 0.6 deep.
- **SW101:** to (61.04, 42.5); y was 48.9, x and rotation unchanged. Case x 56.94 to 65.14, y 34.7 to 40.75; pads y 32.0 to 34.6; the lever sweeps above the case up to y 45.85.
- **Latch and regulator row, 4.7 mm left as one, positions among themselves unchanged:** C101, Q101, C102, R103, Q102, R105, C202, R111, C106, L101, U101, C104, C105, R107, R108, R109, R110, R102. R101 4.3 left, to stay off C103.
- **Camera rail parts, out from under the switch:** R303 and R302 to y 30.5, C311 and C307 to y 29.88, C312 to y 30.83 (x unchanged); C310 to (64.85, 30.2), C308 to (64.85, 31.1). C313 to y 42.55.
- **Silk:** the switch outline to (61.04, 38.525); it was still at x 63.65 beside the edge. Labels of R304 and U301 hidden: after the moves they fell on pads.
- **Constraint:** no part on the front face in x 52.4 to 64.1 from y 43.0 to the edge. The shell's guide block sits on the board there and the button's flange passes 0.35 above it.
- **Not checked:** the new distances from the camera rail capacitors to the regulators and connector they serve, from R302 and R303 to the bus, and from the regulator row to the module. No data sheet was read for these moves.
- **Evidence:** check count 81 as before (unrouted nets, the RV501 courtyard overlaps, one label on a pad). Nothing is routed. `fab/global-x.step` re-exported, same 108 bodies in the same order; `flamingo_board_parts` `rev` is 12 and reports every part clear, also with the button pressed.
- Board before this change: scratch copy only, not kept in the repo.

## 2026-12-06  Trigger on the lens edge: SW101 turned over, notch and screw hole moved

Why is in the root `NOTES.md` entry "Shutter button moved to the lens edge, for the index finger" of the same date.

- **Outline:** the arc is now in the bottom edge, x 52.74 to 63.78, centre (58.26, -7.082), radius 10.332, 1.6 deep at the middle. The top edge is straight again from the LED tab to the left corner.
- **SW101:** to (61.04, 11.48), rotation 180; was (61.04, 42.5), rotation 0. Case x 56.94 to 65.14, y 13.23 to 19.28; pads y 19.38 to 21.98; the lever sweeps from the case toward the edge down to y 8.13.
- **Pads 1 and 3 swapped nets.** The switch lies on its other face, which mirrors its footprint; a rotation cannot give that. Pad 1 (now at x 58.54) is SHUTTER_NC, pad 3 (x 63.54) is SHUTTER_COM, pad 2 is SHUTTER_NO as before. The terminal at the pivot end is COM, as in `build/plan.py`'s first placement; `plan.py` still has the old numbering.
- **Mounting hole:** (62.7, 4.5) removed, (44.0, 4.5) added, 2.2 unplated.
- **Moved out of the way:** U302, C303 and C304 as one, 2.2 left and 6.6 up, above the switch's pads: U302 to (60.3, 25.1), C303 to (63.4, 25.4), C304 to (57.7, 25.1). J103 to (47.3, 7.9) and J104 to (50.6, 7.9); J104 was under the guide block.
- **Silk:** the switch outline to (61.04, 15.455), rotation 180. R113's label hidden: it fell on SW101 pad 1.
- **Constraint:** no part on the front face in x 52.4 to 64.1 from the bottom edge to y 11.0: the shell's guide block sits on the board there and the button's flange passes 0.35 above it. The same zone at the top edge is free again.
- **Not checked:** U302's new distance to J301 and the capacitors on CAM_1V8; no data sheet was read for these moves.
- **Evidence:** check count 81 as before (unrouted nets, the RV501 courtyard overlaps, one label on a pad). Nothing is routed. `fab/global-x.step` re-exported, 108 bodies; `flamingo_board_parts` `rev` is 13 and reports every part clear, also with the button pressed.
- Board before this change: scratch copy only, not kept in the repo.

## 2026-12-06  USB-C receptacle changed to an all-surface-mount one; charge LED, its resistor and U103 moved

**Why:** the user asked for a receptacle "that leaves the back side of the PCB bare so we don't see the pads or holes that we currently have for the usb port", and then "i only want to use parts on LCSC". The board is the back of the camera's thin part (root notes, 2026-12-04), so the old part's four plated slots showed.

- **J105:** Kinghelm KH-TYPE-C-W.SMT-16P (C2688791) in place of TYPE-C-31-M-12 (C165948), same position (5.374, 45.7) and rotation 270. Its drawing (`datasheets/KH-TYPE-C-W.SMT-16P-C2688791.pdf`, one sheet) is titled the on-board type with four legs all surface-mount: shell 8.94 x 3.16, 7.35 long, 11.74 over the four shell tabs, tabs 0.30 thick, same contact order and pitch, rated 3.0 A and 5.0 V (the old part: 5 A, 20 V). Both drawings put the two pegs 6.28 from the face and the two footprints' peg holes are 0.007 apart, so the face is still 0.3 behind the shell face. Stock: 2,061 at JLCPCB in jlcsearch.tscircuit.com's index on this date; Flamingo's search gives no figure.
- **What still shows on the back:** two unplated 0.65 holes, 5.75 apart, for the plastic pegs (0.50 across, 0.60 long on the drawing). Nothing plated. In a 2.0 mm board they could be drilled part-depth from the parts face; no board house was asked.
- **Nets** as before. This footprint has one pad per contact (A1, B12, A4, B9 and so on) where the old one joined each pair; the shell pads are 17 to 20, on GND. A8 and B8 (SBU) are open, as before.
- **Shell pads trimmed.** LCSC's footprint draws them 2.02 wide, from 4.32 to 6.34 off the centre line, and pad 19's corner came 0.03 mm from the board's rounded corner (the check wants 0.30). All four are now 1.63 wide, 4.32 to 5.95; the tab's tip is at 5.87. Done in the board file, then `open_board`: Flamingo has no pad tool. The drawing's land pattern gives the pads' lengths (1.20 at the back, 1.50 at the front) and their inner spacing (8.65), not their width. Placing J105 again from LCSC brings the wide pads back.
- **Moved:** D505 to (9.75, 51.2), was (4.95, 51.2). R122 to (9.75, 49.9), was (7.4, 51.4). U103 to (12.6, 50.2), was (11.0, 50.2). The shell pads now reach y 51.65 where D505 and R122 were, and U103's left pads were where D505 went. U103 is 1.6 mm further from the contacts.
- **Rejected:**
  - GCT USB4216-03-A: shell on four surface pads and two pegs, like this one, but found at DigiKey and element14 only.
  - Parts whose shells have legs through the board, whatever their listing says: GCT USB4215, USB4800 and USB4105, JAE DX07S016JA3, DEALON USB-TYPE-C-019 (C2927039), hanxia HX TYPE-C 16P SMT-L6.5 (C42453848). GCT USB4135 is power only.
  - Moving J105 0.3 mm toward the cell instead of trimming the pads: the lower pads would reach the cell's edge (y 39.1) and the shell's opening would have to move.
- **Not checked:** the rest of LCSC's 16-contact receptacles (Flamingo's `parts_get` returned HTTP 403 after a few requests in a row). How well four soldered tabs hold against a cable levered sideways; the old part's legs went through the board. The shell's opening is 0.18 mm off the receptacle each side.
- **Evidence:** check count 81 as before, the same kinds (unrouted nets, the RV501 courtyard overlaps, one label on a pad). `fab/global-x.step` re-exported, 108 bodies, J105 now the last; `flamingo_board_parts` `rev` is 14 and reports every part clear.
- Board before this change: scratch copy only, not kept in the repo.

## 2026-12-06  RV502's label moved under the cover, board screw moved, piezo sounder added

**Why:** the user's notes on the assembly model ("move silk so it's not exposed", "move screw") and their request "add a small piezo speaker. no need to make an opening in the enclosure".

- **Label:** RV502's label sat on the back face at about x 64.4 to 67.3, across the band's edge (x 65.2), so half of it showed on the camera's back. Pinned at (75.4, 46.1), between the wheel's two slots, under the back wheel. J301's label (x 68.4 to 70.6) and both footprints' outlines were already under the back cover. Nothing else is on the back silk.
- **Screw hole:** the 2.2 mm hole at (44.0, 4.5) is removed; a new one is at (60.5, 49.3), unplated. Root `NOTES.md`, same date.
- **BZ501:** Murata PKMCS0909E4000-R1 (C910763) at (61.0, 41.6), rotation 90, parts face. 9.0 x 9.0 x 1.9 max, driven from outside, at most +/-12.5 V, 65 dB min at +/-1.5 V, 4 kHz square wave, 10 cm; the sound comes out of a 2.0 x 0.3 hole in one side (`datasheets/PKMCS0909E4000-R1-C910763.pdf` p.2). The user chose the place (beside the ASA wheel, over "between switch and camera") and the drive (bridged, over one pin).
- **Pads:** set to the sheet's land pattern, 10.0 over, 7.4 between, 3.4 wide (p.2). LCSC's footprint had 1.6 x 3.8 at +/-4.0. Done in the board file, then `open_board`; placing the part again from LCSC brings the old pads back.
- **Drive:** PIEZO_A_M = module pad 59 (GPIO32) to R508; PIEZO_A = R508 to BZ501 pad 1; PIEZO_B_M = module pad 53 (GPIO26) to R509; PIEZO_B = R509 to BZ501 pad 2. R508 at (55.5, 38.3), R509 at (55.5, 37.3), both 1 k (C106235). Firmware drives the two pins in opposite phase: 6.6 V across the piezo. Neither pin is a strapping pin (those are GPIO34 to 38, ESP32-P4 datasheet PDF pp.36-39). GPIO26 is the second full-speed USB pair's D- (PDF p.25), so that pair is given up.
- **Not from a sheet:** the 1 k value. The Murata sheet shows no drive circuit; 1 k is a usual series value to limit the current into the piezo's capacitance, to be tuned on the bench.
- **Not checked:** LCSC stock of C910763 (Flamingo reports it unknown). Which side the sound hole is on relative to pad 1: the sheet does not tie it to a pad. Rotation 90 puts it toward the wheel or away from it; look at a part or the reel drawing before assembly. How loud it is inside a closed shell.
- **Not taken:** PKLCS1212E40A1-R1 (C441747, 996 in stock by Flamingo): 12 mm, its sheet not read.
- **Evidence:** check count 85 = the 81 from before plus the four new unrouted nets; no new courtyard or clearance errors. `fab/global-x.step` re-exported, 111 bodies, BZ501, R508, R509 last; `flamingo_board_parts` `rev` is 15 and reports every part clear.
- Board before this change: scratch copy only, not kept in the repo.

## 2026-12-06  Card socket and band screw hole 3 mm toward the lens edge

**Why:** the user's notes on the assembly model, "move screw away from shutter knob line." and "move sd card slot as need to move screw"; they picked 3 mm. Root `NOTES.md`, same date.

- **Hole:** the 2.2 mm hole at (75.4, 34.6) is removed; a new one is at (75.4, 31.6), unplated.
- **J401** to (75.281, 23.958), was (75.281, 26.958). Its pads now span y 17.13 to 30.79.
- **Moved with it, 3 mm each, keeping their places against the socket:** C403 to (80.25, 15.68), C404 to (82.55, 15.68), R403 to (81.3, 13.73), R404 to (82.55, 13.53). Chosen, not asked.
- **Not moved:** R402, R405, R406 (y 35.28), D504 and R506. They are now 3 mm further from the socket.
- **Tight:** C403's pads are 0.18 mm in x from C602's (worked out from the board file's pad boxes). The check does not report it.
- **Evidence:** check count 85 before and after: unrouted nets, the three RV501 courtyard overlaps, one label on a pad, two stock-outs; no clearance errors. Nothing is routed. `fab/global-x.step` re-exported, 111 bodies in the same order; `flamingo_board_parts` `rev` is 16 and reports every part clear.
- Board before this change: scratch copy only, not kept in the repo.

## 2026-12-07  Countersinks on the three board-screw holes, held by the board file itself

**Why:** the user asked that the Flamingo board show the board screws' countersinks, so the check catches anything they collide with. Flamingo had no countersink on a hole, and the user chose to add it to Flamingo over the two workarounds below.

- **Board:** the holes at (28.4, 49.3), (28.4, 4.5) and (60.5, 49.3) carry `countersink { diameter 4.4, angle 90, side bottom }`: the M2x4 flat heads seat from the board's back face, 1.1 mm deep in the 1.6 mm board. They were removed and added again to set it, so their ids changed. The two band-screw holes, (81.1, 4.5) and (75.4, 31.6), stay plain: those heads seat in the band back cover.
- **Needs a Flamingo build with countersinks:** branch `hole-countersink` of the Flamingo repo (commit 51e5cbd, not pushed, not released). The app in /Applications was replaced by a local build of that branch on this date, still numbered 0.1.4. An older build would not draw or check the countersinks; whether it would keep the field when saving is not tested.
- **What the check now does:** copper within the countersink plus clearance is flagged on the bottom layer and on every inner layer (Flamingo has no stackup, so inner layers are held to the full 4.4), and so is a bottom-side courtyard over it. Zone fill and the autorouter keep out of the same area. The board is not routed yet, so the copper rule has had nothing to catch.
- **Fab:** a countersink cannot go in a drill file. `export_fab` writes `<board>-countersinks.txt` into the Gerber zip and lists the cuts in its reply; that list has to reach the board house as a note. Whether JLCPCB's uploader accepts the extra file is not tested.
- **Rejected:** keepout circles on the bottom side (a check, but nothing drawn as a countersink and no cone in the STEP); countersinks in the CADgang board only (`custom_pcb_board` already has them, and its clash checks pass, but Flamingo would not show them).
- **Evidence:** DRC 85 before and after, none naming a countersink (unrouted nets, three RV501 courtyard overlaps, one silk over a pad, stock). `fab/global-x.step` exported again with six cone faces; CADgang's `flamingo_board_parts` (`rev` 17) reads it: 94 parts, all clear, also with the button pressed. Board file before the change: not kept in the repo.
