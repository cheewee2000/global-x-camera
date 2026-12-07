# Notes

This file, and any `NOTES.md` deeper in the tree, records *why* this project
is the way it is: decisions, the alternatives they rejected, and constraints
learned the hard way. README and code describe the current state; these files
hold the reasoning. Entries are dated, appended in order and never rewritten;
a later entry supersedes an earlier one. A decision lives in the folder that
owns the code that would regress it; cross-cutting ones live here. Read the
relevant file before changing a folder, and append an entry when you reject an
alternative, learn a non-obvious constraint, or remove something. The entry
shape is a dated heading, then **Why**, **Rejected**, **Evidence**, plus
**Provenance** when reconstructed after the fact. Convention: the
`notes-system` repository, revision `bdf194057922f705b1bc12c506d59f2bdf91cd10`
at this bootstrap.

## Find the owning notes

| Area | Notes |
|---|---|
| Product preservation, retention, ECC, retrieval and storage policy | [Product decisions](docs/decisions/NOTES.md) |
| Battery, RUN/HOLD, rail sequencing and measurement boundaries | [Power](docs/power/NOTES.md) |
| Camera, optics, assembly, controls and storage wiring choices | [Prototype](docs/prototype/NOTES.md) |
| Recovered source, pin aliases, ERC and footprint limitations | [Hardware reconstruction](hardware/reconstruction/NOTES.md) |
| Custom board in Flamingo: basis, controls, substitutions, tool limits | [Flamingo board](hardware/flamingo/NOTES.md) |
| ROM loading, cold-boot evidence and NOR maintenance | [Boot timing](firmware/boot-timing/NOTES.md) |
| Sensor/PHY sequencing and autonomous recovery | [Capture timing](firmware/capture-timing/NOTES.md) |
| Packed sensor data and validation | [Packed capture](firmware/capture-packed/NOTES.md) |
| Current RAW streaming, publication and shutdown | [RAW capture](firmware/capture-raw/NOTES.md) |
| Exposure control ADC bring-up and input isolation | [Control diagnostic](firmware/control-smoke/NOTES.md) |
| On-media object format and host interpretation | [RAW slots](firmware/raw-slots/NOTES.md) |
| Native SD transport, DMA and card completion | [SD storage](firmware/sd-storage/NOTES.md) |
| USB mode selection, native PTP and transfer ownership | [USB photo access](firmware/usb-ptp/NOTES.md) |
| Earlier PNG/FAT32 integration and low-power qualification | [Capture to SD](firmware/capture-sd/NOTES.md) |
| Encoder choices and rejected compression candidates | [PNG encoder](firmware/png-encoder/NOTES.md) |
| Native SD logic decoding and raw DAT0 busy timing | [Saleae SD analyzer](tools/saleae-sd-native/NOTES.md) |

The [bootstrap coverage record](docs/notes-bootstrap-2026-10-24.md) identifies
reviewed histories, related repos/chats, exclusions and gaps. Notes are curated
reasons, not another full transcript or a replacement for immutable evidence.

---

## 2026-10-12  Continue the STM32N6 design; the Himax project is historical research

**Why:** the user explicitly clarified that this project is the STM32N6 design and that Himax is abandoned. Related repos remain useful experimental evidence, but their board, sensor, receiver and boot paths differ. Their performance figures and register workarounds cannot silently become requirements or qualified results here.
**Rejected:** treating a similarly named camera repo as the active architecture; assuming the Himax RAW10 workaround or a Discovery/IMX335 timing result applies to this Nucleo/VD56G3. Later Alif/ESP32 research did not approve a platform switch.
**Evidence:** [direct clarification in Review Project Sources](research_notes/Global%20X%20Camera%20decision%20review/chat_sources/6acd3d37-72b4-83e9-acf3-c755b661a6e9.md); [D-01](docs/decisions/2026-10-13-project-baseline.md); [related-repo coverage](docs/notes-bootstrap-2026-10-24.md#related-repositories).
**Provenance:** reconstructed on 2026-10-24 from the explicit October 12 instruction. The user did not state a complete reason for abandoning Himax; predecessor constraints are context, not an invented explanation for that decision.

## 2026-10-13  Keep the repository sufficient to resume without the chat account

**Why:** the user asked to consolidate every decision and discovery into the repo, then explicitly requested initializing and publishing it. Later accepted decisions supersede proposals; historical imports, estimates and shopping suggestions must remain distinguishable from implementation and measurement. The repository is the durable record, while chats and Page copies are working sources.
**Rejected:** leaving rationale only in chat; interpreting a Flux component, recommendation or placed order as approval/receipt of every suggested part; treating missing Claude transcripts as recovered evidence. The user accepted that archive gap as nonblocking.
**Evidence:** commit `cf9302c9` and public-remote record `94611286`; [baseline source hierarchy](docs/decisions/2026-10-13-project-baseline.md); [review transcript](research_notes/Global%20X%20Camera%20decision%20review/chat_sources/2026-10-12-13-current-review.md); [Claude coverage](research_notes/Global%20X%20Camera%20decision%20review/claude_sessions.md).
**Provenance:** reconstructed on 2026-10-24 from explicit consolidation/publication instructions and the contemporaneous coverage record. No unavailable conversation has been attributed a decision.

## 2026-10-14  Start with CubeN6 C support and preserve the path to smaller bare-metal code

**Why:** vendor drivers provide a practical bring-up starting point, while startup latency and capture energy may justify LL/direct-register code and staged loading. The user accepted the starting point while explicitly retaining the option to switch to bare metal. Compare equivalent complete workloads before attributing savings to a framework change.
**Rejected:** a frozen HAL-only architecture, an assumed Rust/Embassy or RTOS commitment, or a wholesale rewrite merely because HAL exists. HAL does not itself require an RTOS; selected capture, storage and shutdown behavior still applies after optimization.
**Evidence:** commit `d0788825`; [D-37 and firmware starting point](docs/decisions/2026-10-13-project-baseline.md); specific measured loader and capture changes belong in [boot notes](firmware/boot-timing/NOTES.md) and [capture notes](firmware/capture-timing/NOTES.md).
**Provenance:** reconstructed on 2026-10-24 from the explicit October 14 approval and its documented scope, not inferred retrospectively from the current bare-metal experiments.

## 2026-10-16  Operate the shared bench through instrument APIs with explicit ownership

**Why:** the user requested API-only access to the JS110 and Logic Pro 8. Repeatable commands and saved traces support autonomous experiments, but multiple chats can share the same physical instruments. The JS110 permits one client; Logic 2 remains the Saleae automation backend. Ownership changes must preserve instrument settings and target power.
**Rejected:** GUI automation for these instruments, force-closing an application with possible unsaved data, or assuming a successful power command proves the rail changed. A stale chat checkpoint is not proof of current wiring or exclusive access. The user's later permission to overwrite this experimental DUT removes unnecessary approval stops; it does not establish another process is idle.
**Evidence:** commit `9c7cbdd7`; [bench APIs](firmware/boot-timing/README.md); [ownership and current checkpoint](AGENTS.md); [power-boundary notes](docs/power/NOTES.md). The October 24 user explicitly authorized clobbering experimental memory/flash/SD as needed.
**Provenance:** reconstructed on 2026-10-24 from the API-only request, later exclusive-use authorization and observed single-client/rail failures. Recovery and active-storage transaction guards have their specific homes in the firmware notes.

## 2026-10-24  Adopt append-only notes with one home for each durable reason

**Why:** the growing experiment history makes rejected approaches and hard-won constraints easy to lose among current-state descriptions. The user authorized this bootstrap and delegated candidate selection without an approval round. Notes preserve the reason and evidence at the owning folder; README/specification describe current behavior, and measurement archives retain exact results.
**Rejected:** copying every checkpoint into notes, rewriting historical evidence to match today's design, turning unapproved research into decisions, or duplicating the same rationale in several folders. Missing sources and unqualified results remain explicit rather than filled in by inference.
**Evidence:** this request in Consolidate project decisions - SD card sidequest, thread `01a15716-3ee1-7b01-9225-e85c60f21573`, 2026-10-24; [coverage and curation](docs/notes-bootstrap-2026-10-24.md); convention revision named above.
**Provenance:** recorded contemporaneously. Earlier entries were reconstructed from the cited records with user-delegated vetting; future changes append a later entry when superseding a decision.

## 2026-10-26  Preserve exact evidence bytes when committing measurement archives

**Why:** frozen experiment manifests bind hashes to source copies, operation records and instrument logs. The repository's normal LF text policy can change CRLF source copies when staging, invalidating those hashes on a fresh checkout even though the working archive verifies. Evidence-specific `-text` attributes preserve the recorded bytes; normal source and documentation retain their existing text policy.

**Rejected:** rewriting historical evidence hashes to accommodate normalization, claiming working-tree verification proves Git contains identical bytes, or disabling normalization for the whole repository.

**Evidence:** the scoped rules in [.gitattributes](.gitattributes), local archive attributes and SHA256SUMS manifests in [the active25MHz evidence](firmware/capture-raw/evidence/2026-10-26-sd25-active/README.md), and staged-blob comparison during the promotion commit.

## 2026-11-11  The custom PCB spin exists to execute every power-saving strategy

**Why:** asked what the next board spin is for, the user answered that its purpose is to execute all of the possible power-saving strategies, including power-efficient storage, probably raw NAND. The goal behind it is running from standard CR2032 cells, which the present Nucleo prototype cannot do. This sets the priority when choices conflict: the lowest-power arrangement wins over staying electrically close to the Nucleo that the firmware was developed on.
**Rejected:** a board that copies the Nucleo's rails and voltages to minimise firmware change, which the review had first recommended; treating the SD card as the storage for this spin's coin-cell path. Not decided here: the exact power tree, serial versus parallel NAND, the NAND part, or whether an SD footprint remains as a bring-up fallback.
**Evidence:** direct user reply, November 11, in the PCB readiness review; [punch-list items PL-02, PL-03 and PL-07](docs/review/2026-11-10-pcb-readiness-punch-list.md); [peak-power exploration](docs/power/custom-pcb-peak-power.md). No NAND firmware exists yet, and the exploration's figures are estimates, not measurements. No hardware, firmware or CAD change.

## 2026-11-11  Try DipTrace for the custom PCB

**Why:** asked how the design would be checked, the user answered that if at all possible they would love to do this board in DipTrace rather than KiCad, and that DipTrace is installed on their local machine. The recovered design and its tools are KiCad, and the review environment can run neither program, so the checking tool is whichever the user runs.
**Rejected:** nothing yet. KiCad is not ruled out; DipTrace is the preference if a workable exchange exists. DipTrace's documentation describes a "DipTrace XML" text format for import and export in all modules and publishes a PCB specification, but the review could not read it and no file has been exchanged, so feasibility is untested.
**Evidence:** direct user note, November 11, in the PCB readiness review; [punch-list item PL-05](docs/review/2026-11-10-pcb-readiness-punch-list.md). The format facts come from search summaries of DipTrace's site, not from the specification itself. No hardware, firmware or CAD change.

## 2026-11-13  Vacuum-formed top: user's pencil cutouts replace the lever flexure tab

**Why:** the user marked three cutouts on the vacuum-formed top in CADgang ("follow pencil for cutout"): a ~25 mm opening around the rear thumbwheel, one long opening around the whole edge-wheel / lever side (x 68..82.6, y 6..54), and a notch at the CN8 end (x 18..37.5, back to y -4.4). They are traced as xy outlines in `cadgang/cells.json` (cell `vacuum_formed_enclosure`, `PEN_*`).
**Removed:** the lever-side opening swallows the bottom-hinged flexure tab and its nub, so the lever is now reached directly. The tab code and params still run but leave nothing behind. The two closed openings stop at the flange top so the glue land stays; the CN8 notch goes through the flange. Only the top half was cut; the bottom half is unchanged.
**Evidence:** CADgang markups uzv5nto, hr6irgb, kb5s2pa, wvcowz2 (Nov 13). Export `global_x_vacuum_formed_enclosure.step`; fit checks pass (0 mm³ clash).

## 2026-12-04  Enclosure for the custom PCB: milled card shell after Wink Camera V2; vacuum forming dropped

**Why:** the user dropped the vacuum-formed enclosure and asked for one "like the Wink Camera V2" (`Wink Camera/enclosure/wink_enclosure.py`): one shell milled from solid, exactly card size (85.6 x 53.98), 1.5 mm walls, the board dropping in from the back with 0.15 mm around it. Chosen with the user: the lens looks out of the bottom long edge, opposite the shutter switch on the top edge; the shell stays card size and the board shrinks to fit inside it (see [Flamingo board](hardware/flamingo/NOTES.md)); the board sits mid-height and a 1.0 mm back plate, flush in a rebate, closes the back. The stack from the back face: plate 0..1.0, back thumbwheel 1.2..3.7, board 3.7..5.7, front parts to 8.4, roof 8.7..10.2. So the slab is 10.2 mm thick all over and needs no thicker camera band.
**Rejected:** Wink's own recipe, the board as the flush back cover. This board carries a thumbwheel and the programming contacts on its back face and has the cell in a cut-out, so the back would be neither flat nor closed. Also rejected: letting the shell grow around the full card-size board (it would no longer be card size).
**Deferred:** how the camera module is held. Its head (6.5 x 6.5 x 4.68, ST data brief DB5264 p.3) has to stand on edge to look out of the bottom wall, and the module's own flex is only a few millimetres long with no bend rating in the brief, so it needs a sub-board or a longer flex. The model carries a head-sized keep-in at x 64.5 with a lens hole in the wall and a proposed 7.5 x 5.2 notch in the board edge; none of that is in the Flamingo board yet. The four screw positions and the board holes for them are likewise only in the model.
**Constraints found:** (1) with the switch at the board edge its lever tip rests 2.5 mm past the edge, 0.85 mm outside the shell face, so a guided plunger with a flange has nowhere to sit; the button is a cap on the lever tip that moves through a slot in the wall, about 2 mm proud at rest. (2) The thumbwheel rims pass the board edge by only 0.8 mm, less than the wall, so the top wall is notched through its full thickness over the wheels and the rims stand 0.8 mm proud of the notch floor, not of the shell. (3) Wink's shell is aluminium; here that would enclose the 2.4 GHz chip antenna, so the material (or an antenna window) is open. (4) The programming contacts end up 2.7 mm behind the back plate; whether upstream's magnetic adapter reaches them through a window is unchecked. (5) The card slot in the right wall is a placeholder: the socket drawing has not been read.
**Removed:** cells `vacuum_formed_enclosure`, `vacuum_fit_check` and `custom_pcb_with_switch` from `cadgang/cells.json`; the document as it was is kept at `cadgang/cells.with-vacuum-formed-2026-12-04.json`. The earlier `global_x_vacuum_formed_enclosure*` exports are left in place. The Nucleo prototype cells (`global_x_enclosure`, `electronics`, `fit_check`, `fit_view`) are untouched.
**Evidence:** cells `custom_pcb_board`, `shutter_switch_d2mq`, `custom_pcb_electronics`, `card_shell`, `back_plate`, `shutter_button_cap`, `card_enclosure_assembly`; assertion cell `card_enclosure_fit_check` reports 0 mm3 overlap for shell/electronics, shell/cap, shell/plate, plate/electronics with the lever free. Export `global_x_card_enclosure_assembly.step`. Thumbwheel and cell bodies are simplified envelopes (RK10J datasheet p.373; cell thickness from the part number only).

## 2026-12-04  Card shell reshaped: thick band at the thumbwheel end, thin everywhere else, aluminium

**Why:** shown the first shell (10.2 mm slab, lens at x 64.5 opposite the switch), the user asked for it to be "similar to the wink enclosure": the lens "at the top in line with the thumbwheels", "the upper part with the camera can be thicker", the "lower part should be as thin as possible", and the shell aluminium. Confirmed by choice: the band is the thumbwheel end of the card (x from 67.6, 18 mm long) and holds the wheels, the card socket and the camera; the lens looks out of the long edge opposite the switch at the wheels' x (76.4); the wheels stay stacked, so the band steps out at the back. This supersedes the stack and the lens position in the entry above; the rest of that entry stands.
**Shape:** the front face is one flat plane. In the thin part the board's own back face is the back of the camera, as on Wink, so the contacts, magnets and LED window are on the surface again and the back plate is gone. The band stands 3.7 mm further back (0.2 gap + 2.5 back thumbwheel + 1.0 cover) and is closed by a cover with a skirt that stands on the board. Thin part = 2.0 board + tallest part + 0.3 + 1.0 roof = 6.6 mm with the tallest part taken as 3.3; band = 10.3 mm. The cell cut-out is closed by a 0.8 mm cover in a rebate, and the board ledge is left out there because the cell needs the width (24.1 in 24.7).
**Rejected:** both wheels on the front with a flat back like Wink (the user kept the stacked wheels); a flat back with a full back plate (the back wheel's 3.7 mm would then apply everywhere and there would be no thin part).
**Assumed, to be replaced by a reading:** the 3.3 mm tallest part. It stands for the Waveshare ESP32-P4-Module, whose mechanical drawing is not in the repository and could not be fetched; it is the parameter `thin_parts_h` of cell `card_shell` and sets the thin part directly. Upstream's "about 4.9 mm nominal" stack on a 1.6 mm board (`docs/custom-pcb/p4-board-report.md` on `origin/ccr-2fc483d6-bkdh6g`) is where 3.3 comes from.
**Constraints found:** (1) the cell is Grepow GRP292434 as upstream decided on November 25 ("this beta will run ONLY on a small lipo"; coin cells are a later direction, not this board); its protection-board end is 3.8 mm, which fits under the roof here (4.7 mm from the cell cover) without unfolding. (2) The aluminium shell encloses the 2.4 GHz chip antenna; nothing has been done about it. (3) R604 on the Flamingo board lies under the proposed camera notch at x 76.4; the camera connector, slot and regulators are still mid-board. (4) Only one screw holds the band cover and none holds the cell cover; the four screws are from the back into tapped roof bosses, three of them countersunk into the bare board. Wink's are from the front face into standoffs; not chosen between.
**Removed:** cell `back_plate`. New cells `band_back_cover` and `cell_cover`.
**Evidence:** assertion cell `card_enclosure_fit_check`: 0 mm3 overlap for all six pairs (shell, two covers, button cap, electronics). Export `global_x_card_enclosure_assembly.step` replaces the earlier one of the same name.

## 2026-12-04  Card shell: whole board as the back with the cell on it, flush button, thumbwheel covers, flush card, USB-C opening

**Why:** the user asked for "machined covers for the thumbwheels" that "sit flush with the front and back enclosure surfaces so we can see the shutter speed markings and asa markings on the face", a shutter button that sits "flush with the enclosure" with "room in the enclosure so the button could get pressed in far enough to trigger", "pressed with a thumb", the SD card modelled and flush when inserted, USB-C, and "if we can fit the battery with the pcb as the back, let's do that. make the pcb whole again". Board changes are in the [Flamingo notes](hardware/flamingo/NOTES.md).
**Shape:** thicknesses are unchanged (thin part 6.6 mm, band 10.3 mm). The board is a whole rectangle and is the entire back of the thin part; the cell lies on its parts face under the roof, so the cell cut-out and its cover are gone. Each thumbwheel carries a 15 mm disc bonded to its outer face: the front one comes through a round hole in the roof, flush with the front face; the back one through the band cover, flush with the band's back face. The button is a 9.6 x 2.3 mm bar in a slot in the top wall, flush at rest, held by a flange behind the wall; a rib behind the flange rests on the switch lever. The card slot is in the right edge and the USB-C opening in the left edge.
**Constraints found:** (1) A flush button needs the switch 3.43 mm inboard: the lever tip rests 2.5 mm past the switch's reference line, and the wall (1.5), flange (0.6) and rib (0.6) have to fit between it and the shell face. The lever is held 0.12 mm inside its free position; the button has 2.28 mm of travel, which covers the lever's whole range. (2) The button's height is set by the roof above and by two 0603 capacitors (C202, C106) under its travel. Whether a thumb can push a flush 2.3 mm bar 1.5 to 2.3 mm into the edge is untested; it needs a printed mock-up. (3) The cell's protection-board end is 3.8 mm against 3.6 mm of room, so the roof has a 0.5 mm relief over it and is 0.5 mm thick there. Unfolding that end, as upstream plans, removes the relief. (4) The card is flush when locked; releasing it means pushing it 0.9 mm below the face (a fingernail), after which it stands 3.4 mm proud. Its height above the board is assumed (0.75 mm to its centre). (5) The cover rims are 0.35 mm inside the card outline and are reached in a 10.4 mm notch, 1.7 mm above its floor.
**Rejected:** a cover that wraps the wheel's rim (0.8 mm between the wheel and the switch case; it would hit the case); a button that wraps onto the front face (its travel would leave a 2.3 mm gap in the front face); a thicker thin part to clear the cell end.
**Not designed:** how a cover registers on its wheel (the RK10J drawing, p.373, shows a centre feature), the knurling, the markings and the index mark. Still open from the entries above: the aluminium shell encloses the antenna; one screw holds the band cover; the camera mount.
**Removed:** cells `cell_cover` and `shutter_button_cap`. New cells `shutter_button` and `thumbwheel_covers`. Copy of the document before this change: `cadgang/cells.before-usb-flush-2026-12-04.json`.
**Evidence:** assertion cell `card_enclosure_fit_check`, 15 claims, all pass: 0 mm3 overlap for eight pairs of shell, band cover, wheel covers, button and electronics (now with the module, cell, receptacle, card socket and card as bodies); the button pressed 2.28 mm clears the shell and the board; the card end is 0.001 mm from the right face; nothing is outside the card outline. Export `global_x_card_enclosure_assembly.step` replaces the earlier one.

## 2026-12-05  Card shell: wheel covers wrap the rims, notch bridged between the knobs, placeholder speed marks

**Why:** the user's notes on the model: "cap should fully cover knob"; "Bridge gap between knobs with aluminum enclosure. pcb edge should not be exposed"; shutter speed markings on the back wheel cover; "tick mark for current shutter speed" on the band back cover.
**Shape:** (1) Both covers are cups: the 15 mm face plus a 0.5 mm skirt over the wheel's 14 x 1.0 mm disc. This takes back the 2026-12-04 rejection of a rim-wrapping cover (0.8 mm between wheel and switch case): 0.5 mm of skirt leaves about 0.3 mm there, and the fit check reports no overlap. The shell's round cover hole runs 1 mm deeper (from z 7.0) because the front skirt reached the right wall's ledge. (2) The top wall is kept across the thumb notch between the covers, z 2.4 to 7.0, 0.6 mm thick from the wall's inner face, so the board edge is hidden and the cover rims stand 0.55 mm proud of it. (3) Nine radial grooves in the back cover's outer face and one index groove in the band back cover below the wheel hole, all 0.3 wide and 0.15 deep.
**Deferred:** the speed marks are placeholders (9 over 240 degrees, equal angles). No speed list is recorded, the wheel is taper 3B so its positions are not equal angles, and numerals are not modelled. The ASA cover has no marks. Whether a 0.6 x 4.6 mm web and a 0.5 mm skirt can be machined is not checked.
**Evidence:** `card_enclosure_fit_check` passes after each change.

## 2026-12-05  Card shell: card dent, button scallop and capsule button, IR glass seat, step fillet matched

**Why:** the user's notes on the model: "indent to push sd card in to get it out"; "Indent so button can be pressed down"; "capsule shaped button"; "ir filter glass" at the lens hole; "Match fillet" at the rim's step corner.
**Shape:** (1) A ball-end groove in the right edge around the card slot, 1.2 mm deep, radius 5.7, the slot's length: the card releases 0.9 mm below the face. (2) A scallop across the top edge around the button, 14 mm wide and 1.2 mm deep; the button stays at the card outline, so it stands 1.2 mm proud of the scallop floor. (3) The button's body and its slot are capsules (full-round ends); the flange behind the wall is still a rectangle. (4) A 6.1 mm seat 0.5 mm deep around the lens hole, with a 6.0 x 0.5 mm glass disc flush with the bottom edge (body in `card_enclosure_assembly`). (5) The shell rim's step corner at x 67.6 is rounded 0.8 mm, the band back cover's `step_r`.
**Constraint:** the scallop cannot be as deep as the button's travel. The top wall is 1.5 mm and the board edge is 1.65 mm inside the outline, so 1.2 mm leaves a 0.3 mm wall. The switch operates 1.48 mm down nominally (0.98 to 1.98 from the lever figures in `shutter_switch_d2mq`), so the last part of the press relies on the fingertip pushing into the scallop.
**Deferred:** the IR glass size is a placeholder, no part is chosen and it is not in the fit check. Whether 0.3 mm walls (scallop, card dent at its deepest) can be machined is not checked.
**Evidence:** `card_enclosure_fit_check` passes with all three cells changed.

## 2026-12-05  Card shell: dial text and index marks, matched knob caps, notch blends, screws

**Why:** the user's notes on the model: "4 tickmarks and asa text 100,200,400,800"; "engraved text of current shutter speed, 1/4 to 1/25000"; "tick mark for current asa setting"; "match knnob cap depth of asa knob"; "fillet" where a notch wall meets the wheel hole and where the bridge meets the lead-in chamfer; "match chamfer" on the band back cover's notch; "spec and add screws".
**Shape:** (1) Both wheel covers are 3.1 mm deep (the ASA cover's depth); the back skirt now runs 0.9 mm past the wheel disc, and the notch bridge starts at z 3.3. (2) Front cover: four ticks and 100 / 200 / 400 / 800 along the tangent, digits 1.56 mm tall. Back cover: fourteen ticks and 4 8 15 30 60 125 250 500 1000 2000 4000 8000 16000 25000 as spokes, digit size computed to fit the list. Index grooves in the shell's front face and the band back cover, straight below each wheel hole. (3) `wheel_notch_from` is 51.7 in the shell and the band back cover, inside the cover hole, so the 0.1 mm floor slivers are gone; the corners where the notch walls meet the hole are rounded 0.6 mm, the bridge blends into the lead-in chamfers with 1.0 mm, and the band back cover has the shell's lead-in chamfers. (4) New cell `m2_screws`: three M2x4 in the board's countersinks and one M2x8 through the band back cover, spacer and board; 2.0 and 2.3 mm of thread in the bosses.
**Constraint:** the kernel has no text operation (cells reference: "NOT available ... text"), so the digits are seven-segment stand-ins for the engraving artwork, not a font.
**Deferred:** every mark angle is a placeholder. The marks are spread over the wheel's 270 +/- 10 degree total rotation (RK10J datasheet p.372), equally spaced, with the index at mid travel; the wheels are taper 3B and the firmware's zones are not set. The speed list is assumed (full stops from 1/4, then 1/25000) and is the `speeds` string param. The screw head (3.8 mm, 90 degrees, as DIN 965 / ISO 7046) is from memory and is not checked against a supplier drawing; drive type is not chosen. The screws are not in the fit check.
**Evidence:** `card_enclosure_fit_check` passes; no fillet warnings in the `card_shell` or `band_back_cover` logs.

## 2026-12-05  Card shell: five more screws, smaller card dent

**Why:** the user's notes on the model: "screw here" at four places on the board's back face, "add another screw around here" on the band back cover below the wheel, and "smaller indent" on the card dent.
**Shape:** nine M2 screws in all. Board screws (M2x4, countersunk in the board): s1 to s3 as before, s5 (64.2, 4.0), s6 (43.5, 49.3), s8 (28.4, 4.0), s9 (10.0, 41.5). Band screws (M2x8, through the band back cover and a brass spacer): s4 as before, s7 (76.4, 34.8). The band back cover's index groove is 1.2 mm long (was 1.5) to clear s7's countersink. The card dent is one round dimple, 7 mm across and 1.2 mm deep, at the middle of the slot (was a 19 mm groove).
**Constraint:** two of the asked positions, the bottom-left corner near (4.7, 5.2) and the left edge near (4.9, 37), are under the cell (x 2.1 to 26.2, y 2.6 to 39.1 on the parts face), so no roof boss can stand there. Asked, the user chose the nearest free spots: s8 just right of the cell, s9 between the cell's top and the USB-C receptacle. s7 sits between the card socket body (to y 32.54) and where the wheels' terminals end (RK10J datasheet p.373: 9.5 mm from the knob centre, so about y 36.6 if they point away from the notch): a 4 mm boss and spacer fit with about 0.25 mm each side.
**Rejected:** moving the cell right to free the left corners (the module is 2.25 mm from the cell, so the board layout would have to move).
**Deferred:** none of the five new holes is in the board layout (`hardware/flamingo/build/plan.py` has no screw holes at all), and the parts and tracks around them are not checked; the fit check only sees the modelled bodies. The wheels' terminal direction is inferred, not read from the board.
**Evidence:** `card_enclosure_fit_check` passes with all nine bosses.

## 2026-12-05  Card shell: chamfers, real screws, machinable posts, full-height bridge, LED windows

**Why:** nineteen notes from the user on the model, quoted where they decide something below.
**Shape:**
- Screws ("Use real mcmaster part screws. hex flathead"): McMaster-Carr 18-8 stainless hex-drive flat head, M2 x 0.4, 90 degree head 4 mm across and 1.2 mm high, 1.3 mm hex (catalog page read 2026-12-05). Five 92125A050 (4 mm) in the board, two 92125A054 (8 mm) through the band back cover. Countersinks are 4.4 mm so the 4.0 head sits flush. The head's cone runs 0.2 mm past the 1.0 mm band back cover, so the spacers' holes are 2.5 mm.
- "remove screw" twice: s1 (16.5, 50.2) and s2 (27.3, 47.98) are gone from the board, shell and screw cell. s5 and s8 moved to y 4.5 so the wider countersink keeps 0.65 mm of board to the edge.
- "posts need to be machineable": a boss within 3 mm of a wall is tied to it by a web its own width with 1.0 mm fillets into the wall (s3, s4, s5, s6, s8). s7 and s9 stand free, more than 5 mm from any wall.
- "thicken. meet edge of enclosure": the bridge between the knobs is the full 1.5 mm wall, out to the card outline, so it stands 0.35 mm above the cover rims. "thicken" at the notch's lead-in: the lead-in chamfers are 0.7 mm (were 1.4), leaving 0.8 mm of wall at the notch ends instead of a feather edge. The bridge-to-chamfer blend from the previous entry no longer exists.
- "green LED", "blue LED": two 1.0 mm windows through the bridge at x 76.4 +/- 4.25 (green at +), z 6.2, with coloured plugs in the assembly.
- Chamfers: the shell's front perimeter is a 0.4 mm chamfer ("chamfer instead of fillet", was a 1.0 mm fillet); 0.3 mm on each wheel cover's outer face and on the button's pressed face; 0.2 mm on the wheel hole's outer edge in the shell and in the band back cover.
- Dial text: ASA labels are spokes reading outward ("rotate numbers 90 clockwise"); shutter speed labels read from the tick inward ("they are up side down").
- Card slot: capsule slot with full-round ends ("fillet so it's machineable"); the dent is a ball-end groove 8 mm long, about 3.1 mm tall, 1.2 mm deep ("smaller indent, capsule shaped").
- Button scallop: 11 mm wide (was 14), still 1.2 mm deep ("smaller radius, same depth").
**Constraint:** with the bridge at the outline, the thumb reaches each wheel cover in its own slot (10.4 mm wide, about 3.3 mm tall) and the rims are 0.35 mm below the surrounding edge.
**Deferred:** the LED windows are placeholders: z 6.2 assumes side-view LEDs on the board's front face; no LED or light pipe is chosen and none is on the board. The hex socket depth (0.7 mm) is assumed; the catalog table does not give it. The note "chamfer" at (64.9, 53.98, 9.15) was read as the button's face edge, not the slot's mouth in the shell (my reading: the point is on the button's top face, where the shell has been cut away).
**Evidence:** `card_enclosure_fit_check` passes; no fillet or chamfer warnings in the logs.

## 2026-12-05  Card shell: back chamfer carried round the thin part and down the step

**Why:** the user's two "chamfer" notes, on the step face at the outline and on the thin part's back face at the outline.
**Shape:** the 0.4 mm back chamfer now runs round the thin part's back edge (z 3.7) and down the step's two outer corners, as well as round the band's back edge. The blank is built as two chamfered slabs (the card outline from z 3.7 up, plus the band's lower slab from z 0) instead of one slab with the thin part cut away, which had left those edges sharp.
**Constraint:** in a cell query, `near([x, y, z], dist)` on an edge measured to the edge's midpoint here, not its closest point (observed once: a point on the edge but 0.45 mm from its midpoint matched nothing at 0.01).
**Evidence:** `card_enclosure_fit_check` passes.

## 2026-12-05  Thumbwheel covers: knurled rims, ASA detent notches (spring deferred)

- Both cover rims carry a straight knurl: 48 V grooves 0.2 mm deep along z (CADgang cell `thumbwheel_covers`, `knurl_n`, `knurl_depth`). Constraint: the skirt round the wheel disc is only 0.5 mm of wall (d 15 over the 14 mm disc), so 0.3 mm is left at the groove roots; a deeper knurl needs a larger cover or a smaller disc.
- The ASA cover has four round detent notches (r 0.6, 0.4 deep), one per setting, 67.5 deg apart, in the solid rim between z 8.2 and 9.3: under the shell's roof, so the face stays clean, and above the thin skirt. They are laid out for a spring at 6 o'clock (`detent_at: 270`), beside the s7 boss.
- Deferred: the sprung half of the detent (wire or leaf spring, where it anchors) is not chosen or modelled, so nothing snaps yet. The notch size and `detent_at` are placeholders until it is.

## 2026-12-05  ASA detent spring, finer knurl, four LED windows

**Why:** the user asked for "smaller knurl grooves", "add spring to the detents", and LEDs on the board with a charge LED by the USB port and a read/write LED by the card slot (board side: `hardware/flamingo/NOTES.md`, same date).
**Shape:**
- Knurl: 96 grooves 0.1 mm deep (were 48 at 0.2); 0.4 mm of skirt is left at the roots.
- Detent spring (body in cell `thumbwheel_covers`): 0.3 mm spring wire formed flat, lying just under the roof at 6 o'clock of the ASA wheel. A 0.9 mm kink at its centre sits in the cover's notch; the arm bears on two posts 12 mm apart that hang 0.7 mm from the roof (cell `card_shell`, `spring_*`), and each end is hooked 2 mm back into a 0.4 mm slot in its post. The right post runs into the wall with 1.0 mm fillets; the left one stands free. The ASA cover is now posed with a setting at the index (`asa_shown`, 200) so the kink is in a notch.
- LED windows are 1.0 mm holes at z 6.0, 0.3 mm above the board, where a Lite-On LTST-S220 emits (was 6.2 before a part was chosen). Two new ones: charge on the top edge at x 4.95, card read/write on the right edge at y 35.2. The four LEDs are bodies in `custom_pcb_electronics`.
**Constraints:**
- A straight wire cannot drop into a narrow notch on a round rim (it is a chord: 0.4 mm of drop needs a 3.4 mm flat), which is why the wire has a kink.
- Estimate, simply supported beam, steel E 200 GPa: the 0.4 mm lift between settings takes about 0.9 N at the kink and bends the 0.3 mm wire to about 1.0 GPa. A 0.4 mm wire on the same span would be about 2.8 N and 1.3 GPa.
- The kink also rides over the knurl between settings (it enters a 0.2 mm groove by a few hundredths of a millimetre).
**Deferred:** how the wire is kept from dropping out of its slots toward the board (adhesive is assumed); the wire's material and supplier; proof of the feel on a prototype. The windows have no light pipes. The dial mark angles are still placeholders.
**Evidence:** `card_enclosure_fit_check` passes with the spring, posts, windows and LEDs in.

## 2026-12-05  Shutter speed detents, Space Mono dial text, Flamingo parts in the model, cell drawn as the pack

**Now:** the shutter speed cover has a notch per speed (14) and its own formed-wire spring on two slotted posts inside the band back cover; both dials are posed on a setting (`asa_shown`, `speed_shown`). Dial digits are Space Mono Regular outlines at one size on both covers (0.78 mm tall). `flamingo_board_parts` imports Flamingo's STEP export (`hardware/flamingo/fab/global-x.step`) into the assembly: 95 parts. The cell is drawn as Grepow's pack drawing shows it (p.9): pouch, Kapton over the protection-board end and down both long edges, red and black leads to the wire pads J101 and J102. Board is white, shutter button orange anodized.

**Constraints found:**
- The shutter cover's notches can only go in its skirt: its face disc is 1.2 thick and the back cover plate is 1.0, so nothing of the face is hidden. The skirt wall is 0.5, so the notches are 0.3 deep (0.2 left) against 0.4 on the ASA cover. Expect a lighter click.
- Space Mono's strokes are about 0.08 mm wide at this digit size. That is laser marking, not an engraving cutter. The 14 speeds set the size; fewer labels would allow larger digits.
- Flamingo's STEP is one block per part (footprint by a height per package), not vendor 3D models, and its board is 1.6 mm thick. The model's board is 2.0 mm. The import moves each face's parts onto the model's faces; which thickness is right is not decided.
- The viewer picks a body's look from words in its name: "anodized" keeps the colour on aluminium, "white solder mask" makes a white board, and "window" or "lens" turns a body into glass whatever colour it names.

**Rejected:**
- Notches in the shutter cover's face disc, as on the ASA cover: they would show in the thumb notch and from the back.
- Adding the imported parts to `card_enclosure_fit_check`: the known screw conflicts would fail the document and block STEP export before the board is fixed. The import logs the overlaps instead.
- Keeping the white NTC lead on the cell: the board has no pad for it.

**Found, not fixed (logged by `flamingo_board_parts`):** shell boss s6 overlaps Q101, C101, C102; shell boss s9 overlaps C107, R116 and touches C109; the screws themselves pass through Q101, C102 and C107; R604 at (77.6, 5.88) lies in the camera head's notch, which is still not on the Flamingo board.

**Deferred:** how either spring wire is kept in its slots; the cell leads' insulation diameter and exit positions (assumed, not on p.9); real 3D models for the board parts; the parts list in `flamingo_board_parts` is a copy of the STEP's body order and must be rebuilt after a board change.

## 2026-12-05  Flamingo's HD part models do not go into the cell model

**Asked:** show the board's parts in high detail in CADgang from Flamingo's "STEP HD" export.

**Constraint found:** the HD export (`GET /api/export.step?detail=hd&include=comps&side=both` on the Flamingo server, 189 MB for this board) writes each part as triangle meshes, one per material. Most are open surfaces: after welding vertices, 115 of 1,397 pieces are closed (37% of the 196,000 triangles). CADgang's `importStep` keeps closed solids only, so a cell receives fragments (pads and a few lead ends), and a file with no closed piece fails with "holds no solids". Import also costs about 0.85 ms per face.

**Rejected:**
- One STEP per colour, imported by three cells: most files held no solids.
- Merging each part's materials into one closed solid: not tried; it would lose the colours, which are most of the detail.
- Stacking a mesh file on the live model with `cadgang_open`: the window kept showing only the cell model, with `cells.json` plus the GLB and with an exported STEP plus the GLB.

**Now:** the assembly shows Flamingo's block per part (`board_blocks: true` on `card_enclosure_assembly`). `hardware/flamingo/build/hd_to_glb.py` turns the HD export into `hardware/flamingo/fab/global-x-parts-hd.glb` (95 parts, one node per part named by reference and value, real colours, moved onto the model's board). It has not been seen in CADgang; its axis convention (y-up) is unchecked there.

**Deferred:** HD parts inside the model need CADgang to take mesh bodies in a cell, or `importStep` to keep open shells.

## 2026-12-05  Board detail comes into CADgang as one GLB of the whole assembly

**Supersedes the "Now" and "Deferred" of the entry above.** `hd_to_glb.py`, `global-x-parts-hd.glb` and the closed-solid attempt (`hd_to_solids.py`, three `flamingo_parts_hd_*` cells) are gone.

**Rejected:** Flamingo's HD parts as solids inside cells. Merging each part's materials, welding and splitting at shared edges closed 95% of the triangles (242 solids), and flat triangles merged into polygon faces cut 180,782 faces to 79,583. All three cells then evaluated, but only one or two per kernel life, and the assembly could not be drawn: CADgang's kernel has a 2 GB heap that never shrinks ("tessellation failed: out of memory"). Snapping vertices to a coarser grid to thin the mesh opened the pieces (37,000 of 68,000 triangles lost at 0.02 mm).

**Corrected:** `cadgang_open` with a mesh file does work. It opens a new tab in the page the user last touched; `cadgang_screen` kept answering from the `cells.json` tab, which is why the earlier entry says the mesh never showed.

**Now, the way Random Together did it** (`Random Together/v3.1/enclosure/blender/cadgang/tess_named.py`: tessellate outside CADgang, one body per part with a material per finish, one GLB): `hardware/flamingo/build/assembly_glb.py <enclosure.step> <flamingo-hd.step> <board.flamingo> <out.glb>` writes `hardware/flamingo/fab/global-x-assembly.glb` (140 bodies, 724,000 triangles, 35 MB). Steps: set `board_blocks: false` on `card_enclosure_assembly` and export it as STEP; download `GET /api/export.step?detail=hd&side=both` from the Flamingo server; run the script; open the GLB with `cadgang_open`. Needs `cadquery-ocp` and `numpy` (both in the system Python).

**Choices in the script:**
- `--board model` is used here: the enclosure's own board body stays (it has the countersinks and the camera notch) and Flamingo's board body is left out. Silk, pads and parts still come from Flamingo.
- Flamingo's 1.6 mm board is stretched to the model's 2.0 mm (z 3.7 to 5.7); parts and silk keep their own heights above and below it.
- The same 13 references are left out as before (wheels, switch, USB receptacle, card socket, module, edge LEDs, DNP parts): the enclosure models them by hand.

**Constraint found:** a cell is kept by its code and parameters, and `importStep` by the text of its path, not by the file's date. After re-exporting `hardware/flamingo/fab/global-x.step`, bump `rev` on `flamingo_board_parts` (it respells the path) or the cell keeps the old parts.

**Not done:** the GLB is a snapshot. The live cell model still shows Flamingo's blocks (`board_blocks: true`, its state now); set it to `false` for the export the script takes.

## 2026-12-05  One board screw removed, two moved; upstream holes off the board

From the user's marks on the model:
- **Removed:** board screw s3 at (43.5, 4.48), with its boss and countersink. The `s3x`/`s3y` parameters remain in three cells and are unused.
- **Moved:** s6 from (43.5, 49.3) to (28.4, 49.3); s9 from (10.0, 41.5) to (10.0, 49.3). The marks were drawn at about (28.5, 49.4) and (10.7, 50.0). Chosen: x 28.4 to line up with s8, and y 49.3 for both, because at y 50.0 the 4.4 mm countersink would leave 0.13 mm of board to the edge.
- Now 4 board screws (92125A050) and 2 band screws (92125A054).

**Removed from the Flamingo board, at the user's request:** the two 3.2 mm adapter-magnet holes at (11, 46.48) and (24, 46.48), and the camera cut-out, which was four 1.6 mm slots: (60.067, 30.34) and (60.067, 22.74), 7.1 long; (57.317, 26.54) and (62.817, 26.54), 9.2 long, turned 90. All unplated. Kept, by the user's choice: the 2.1 mm hole at (32, 41.58) under D501.

**Moved on the Flamingo board:** U103 (USB ESD protector) from (11, 50.2) to (12.2, 45.8), turned 90, because the moved screw's boss landed on it. With this the block parts are clear of the shell, covers and screws; R604 still lies in the camera notch.

**Left as found:** the camera cut-out's keepout (x 56.5 to 63.6, y 21.9 to 31.1) is still on the board with nothing to protect. The Flamingo board still has no screw holes and no camera notch: both exist only in `custom_pcb_board`. `hardware/flamingo/build/plan.py` still lists the removed holes and was already out of step with the board.

## 2026-12-05  Second round of marks: corner band screw centred, screw by the USB removed, J201 flipped

From the user's marks on `hardware/flamingo/fab/global-x-assembly.glb`:
- **Moved:** band screw s4 from (82.0, 4.0) to (82.42, 3.18), the centre of the card's corner radius (3.18). Its brass spacer then met the shell's inside corner (r 1.68 on the same centre), so `spacer_d` went from 4.0 to 3.2 for both spacers; with the 2.5 hole that leaves a 0.35 mm wall. The 4.4 countersink leaves 0.08 mm of cover plate at the corner (the plate's corner is r 2.28), and the 2.2 hole leaves 0.4 mm of board (board corner r 1.5).
- **Removed:** board screw s9 at (10.0, 49.3), moved there earlier the same day. Now 3 board screws (s5, s6, s8) and 2 band screws (s4, s7). U103 stays at (12.2, 45.8), where it went to clear that screw.
- **Flipped on the Flamingo board:** J201 (six 1.6 mm contact pads, no part fitted) from the bottom face to the top, and moved from x 18.05 to 18.75: on the top face its pads would have overlapped R118 and R119's pads by 0.27 mm.

## 2026-12-05  Knob detents hidden, status LED off the board, battery on a JST SH connector, USB port drawn in detail

**Why:** the user: "since the shutter knob is analog, there should be many more detents. could it just be the knolled ridges? detents on the knobs should not be visible. remove D501 and hole. PCB and components don't need to explode. battery should connect to pcb via JST connector." and "model the usb port in detail".

**Shutter speed knob:** its fourteen rim notches are gone; the spring clicks on the knurl. Knurl is now 104 grooves, 0.2 deep (was 96, 0.1): 78 clicks over the 270 degree travel, exactly 6 per speed label, and a 0.3 mm wire drops 0.14 mm into a groove (0.04 mm at the old depth, too little to feel). `band_back_cover` `spring_y` follows: 37.7. The feel is unproven; `knurl_depth` is the knob.
**ASA knob:** the user chose four distinct stops, hidden. The four rim notches stay, with the one spring at 6 o'clock, and the settings are now 40 degrees apart instead of 67.5 (`asa_step`): the rim shows in the thumb notch from 48 to 132 degrees and at 40 the notches never turn past 34.6. 43 is the limit. Its spring also rides the knurl between stops, so ASA has fine clicks between its four deep ones.
**Rejected for ASA:** stops on the cover's underside with a spring pressing up (what was offered to the user): the only hidden underside is the skirt's 0.5 mm wide bottom ring. Two notches with two springs 135 degrees apart, which would keep 67.5: it misses by 7 degrees of rim, and the second spring has 0.8 mm between the rim and the right wall.

**Board (Flamingo):** removed D501, R501, R502, R503 and the 2.1 mm hole. LED_R now has only the module pin on it. Removed the cell wire pads J101 and J102; new J101 is a JST SH side-entry header SM02B-SRSS-TB (LCSC C160402) at (33.6, 42.6) turned 270, mouth toward the cell, pin 2 = VCELL, pin 1 = GND, solder tabs unconnected. Read from `hardware/flamingo/datasheets/SM02B-SRSS-TB-LF-SN-C160402.pdf`: header 2.9 high and 4.25 deep (p.2), 2.95 high and 6.25 long with the plug in (p.1), 1.0 A at AWG 28 (p.1). The room over the board is 3.6.
**Rejected connectors:** JST PH as on Random Together, 5.5 mm high side entry (`hardware/flamingo/datasheets/JST_PH_catalogue_S2B-PH-SM4-TB-C295747.pdf` p.3). JST ACH, 1.4 mm high (`hardware/flamingo/datasheets/BM02B-ACHSS-GAN-TF-LF-SN-C265007.pdf` p.18), offered and not chosen.
**Open:** the pack has to be ordered with an SHR-02V-S plug wired + to pin 2; lead length and where the leads leave the pack are assumed in the model. jst-mfg.com refuses automated downloads (403): the sheets came through Flamingo's `datasheet_get` (LCSC).
**Corrected:** U103 is back at (11, 50.2), turned 0. At (12.2, 45.8), where it went to clear a screw that has since been removed, its pads touched R118 and R119 (two clearance errors in Flamingo's check). The check now shows no clearance errors.

**USB port:** `custom_pcb_electronics` draws the TYPE-C-31-M-12 as shell, tongue with core, and contacts, from `hardware/flamingo/datasheets/TYPE-C-31-M-12-C165948.pdf` (one sheet): shell 8.94 x 3.26 outside, 8.34 x 2.56 inside, 6.77 long, 7.35 over the tails, tongue 0.70. Assumed, not on the sheet: tongue width 6.7 and where it ends, the opening's depth 5.0, the contact strips. The legs stop at the board's face: the model's board has no slots for them. The shell's opening now has full-round ends too (`card_shell` `usb_r` 1.65).
**Explode view:** `hardware/flamingo/build/explode_plan.py` writes CADgang's plan for a file so board parts travel with the board, and the tape, leads and plug with the cell. Run it again after parts are added, then reopen the file. Not watched in motion.

## 2026-12-05  Third round of marks: corner band screw in line with the others, three chamfers

- **Screw:** "move screw inward 2mm in x and y axis. make it in line with the other screws below". s4 is at (82.0, 4.5): on the line of s5 and s8, 1.32 mm in from the corner in y and 0.42 in x. 2 mm in x cannot be had: the camera head ends at x 79.65 and the boss is 4 mm across; at 81.8 the boss's wall fillet already overlaps the head by 0.026 mm3. The brass spacers are back to 4.0 mm.
- **Chamfers:** 0.2 mm on the two long outer edges of the bridge between the knobs (`bridge_chamfer`); the front face's 0.4 mm edge chamfer now runs through the shutter button's scallop. Not on the scallop's back edge: the wall under it is 0.3 mm.

## 2026-12-05  Fourth round: camera held and connected, wider band, thumbwheels drawn in detail, white light

- **Band:** the step is at x 65.2 (was 67.6) and the knobs are at x 75.4 (was 76.4), midway between the step and the card's short edge. The band cover's strips beside the knob hole are 2.5 and 1.5 mm (were 1.1 and 0.5). The lens moved with the knobs. To make room the shutter switch and button moved 0.85 mm left (switch at x 63.65); board screw s5 moved to x 62.7 so its head is not under the cover's skirt.
- **Thumbwheels:** `custom_pcb_electronics` now draws the RK10J11R0A0H with its base, terminal block, five terminals and two lugs. Heights and terminal reach are from `hardware/flamingo/datasheets/RK10J11R0A0H-C470766.pdf` p.373 drawing 2; the base outline (10.7 round, block 11.35 x 5.1), and the lugs are measured off Flamingo's detailed part model, which the sheet does not dimension.
  **Found with it:** the knob centre is 2.45 mm above the footprint origin (the sheet's lead geometry gives 2.3 to 2.45), not 1.7 as the model assumed, so the parts sat 0.75 mm too high on the board; they moved (see `hardware/flamingo/NOTES.md`). The shutter speed cover's 1.9 mm skirt ran into the terminal block, and the ASA cover's skirt touched it. Both skirts are now 0.8 mm (`thumbwheel_covers` `skirt`), 0.2 clear of the base. The bridge between the knobs starts at z 2.4 (was 3.3), 0.2 from each knob.
  **Unverified:** the knob centre to +/- 0.15 mm. Measure a real part before the covers are cut.
- **Camera, how it is held:** the head (6.5 x 6.5 x 4.68, `datasheets/camera/CAM-56G3_DB5264_module_brief.pdf` p.3 Table 2) stands in a notch in the board, lens centre at z 5.6 (was 4.85). `card_shell` has a cradle: two side ribs and a back rib from the roof to the board, 0.1 off the head, the bottom wall in front, a roof land 0.05 above. `band_back_cover` has a land under the head with a 0.3 mm foam pad. Assembly: board in, head up through the notch from the back, cover on.
- **Camera, the cable:** user chose an adapter flex (2026-12-05). The module's own flex is bent once, 90 degrees, at the head's lower back edge and its connector pad lies under the board, plug toward the board. A custom 30-way flex, 8 x 10 mm, carries a BM28 socket for it at one end and a BM28 plug for J301 at the other; J301 is on the board's back face at (75.4, 16.5). It rises 0.77 mm between the two. Reached by taking the band cover off. A foam pad on the cover keeps the module's plug pressed in.
  **Rejected:** mating the module straight to the board (with the lens out of the edge the pad lands 1 to 2 mm off either board face); a thicker front or the lens out of the front face.
  **Assumed, not in the brief:** neck 2.4 x 6.3 and pad 8.0 x 3.4 (scaled from the photos, p.1 and p.2), flex 0.12 and stiffeners 0.2 thick, bend radius 0.8. The brief gives no bend rating. BM28 mated height 0.6 is from `datasheets/connectors/BM28_series_catalog.pdf`; Flamingo's model of J301 is 0.91 high, which does not agree and is not used.
  **Open:** the adapter flex is not drawn (pinout straight through, 30 ways). Foam parts not chosen.
- **Screws:** s4 is at (81.1, 4.5), 4.5 mm from both card edges. The user's answer the same day was "all three at 4.15", given while the camera head stopped s4 moving left; with the lens 1.0 mm further left the row can stay at y 4.5. s7 is at (75.4, 34.6). Bosses and brass spacers are 3.6 mm (were 4.0): s7 sits between the card socket (top at y 32.54) and the thumbwheels' terminal tips (y 36.63).
- **White light:** D506, MHS171WDT-C2 side view, in the middle of the bridge between green and blue (`hardware/flamingo/datasheets/MHS171WDT-C2-C693902.pdf` p.2: 2.0 x 1.1 x 0.52, pin 1 anode; p.4: 2.75 to 3.65 V at 20 mA). The thumbwheel's peg pad reaches y 51.78 on the axis, so no side-view light fits inside the board edge there: the board has a 3.6 x 0.43 mm tab and the bridge a pocket for it (4.0 wide, 0.62 deep, open toward the back, 0.88 of wall left), with a 1 mm window.
  **Rejected:** a top-emitting light with a light pipe (same lack of room for the pads).
- **Found, not fixed:** `flamingo_board_parts` now also checks the button fully pressed. By Flamingo's block heights it overlaps C202 (block 1.4 high, under the button since before this round) by 0.24 mm3 and U101 (block 1.2 high, 0.05 under the flange) by 0.04 mm3. Check the real part heights; if they hold, move C202 or raise the button's underside (`shutter_button` `z0` 6.85).
- **Fit check:** passes. No board part overlaps the shell, covers, screws or hand-drawn parts.

## 2026-12-05  Shutter button: scallop stops under the roof, thicker wall behind it with a back chamfer

**Why:** CADgang note udh07rr: "move button down so the curved cutout doesn't interfere with the upper part. also add thickness to the wall and cut into pcb as needed so the wall edge can have a chamfer that matches other chamfers". Asked how far; the user picked "Scallop stops under the front" over moving the button 1.0 mm (centred in the edge) or 0.4 mm with the scallop still cut through the front face.
- **Scallop:** cut from the back up to the roof's underside (z 9.3) only. The front face keeps its straight outline and its 0.4 chamfer; the chamfer that ran round the scallop on the front face is gone.
- **Button:** 0.4 mm toward the back, z 6.45 to 8.75 (`btn_z0/z1`, `shutter_button` `z0/z1`, rib to z 8.1): 0.45 mm of scallop floor between its slot and the roof. The rib still lies inside the lever's width (lever z 5.85 to 8.25).
- **Wall:** thickened inward behind the scallop to 0.9 mm (`card_shell` `btn_wall`; was 0.3), concentric with the scallop, from the back face to the roof, cut away only for the button's flange channel. The scallop's back edge carries the 0.4 back chamfer, leaving 0.5 of flat. In the band (x above 65.2, the scallop's last 1.45 mm, under 0.57 deep) the scallop still runs to the back unchamfered, across the step's rounded corner.
- **Board:** arc notch in the top edge, 0.6 deep at x 61.15, 0.15 off the thickened wall (`custom_pcb_board` `btn_notch_*`; same arc on the Flamingo board).
- **Fixed with it:** the pressed button's overlaps with C202 and U101 recorded in the fourth round. Both moved on the board (hardware/flamingo/NOTES.md, same date); `flamingo_board_parts` now logs "clear of the shutter button fully pressed".
- **Tight:** U101's block (top z 6.90 by Flamingo, not a datasheet value) ends 0.12 mm in y short of the pressed flange, which passes 0.45 below its top.
- **Fit check:** passes.

## 2026-12-05  Shutter button scallop runs through the front face again

The user saw the scallop stopped under the roof (entry above, their own pick of three options) and asked for the roof's overhang over it to go: "remove wall, dip should extend through" (CADgang notes mutz5kw and fq1uwyo). `card_shell` cuts the scallop through the whole thickness again and carries the front face's 0.4 chamfer round it, as before the earlier entry. Rejected, by the user after seeing it: the scallop stopping at the roof's underside. Kept from that entry: the button at z 6.45 to 8.75 (the front chamfer now starts 1.05 above its slot), the 0.9 wall behind the scallop with its back chamfer, the board notch and the part moves. Fit check passes.

## 2026-12-06  Camera cradle made machinable: dog-bone reliefs, 1.0 ribs, the corner beside it filled

CADgang note awi9of1, "pocket needs to be machineable", on the camera head's pocket in `card_shell`: its four inside corners were sharp. The user picked dog-bone reliefs for a 2 mm cutter (radius 1.0, `cam_relief_r`, the same as `boss_r`), each circle passing through its corner, with the ribs thickened from 0.6 to 1.0 (`cam_rib`) because a relief bites 0.29 into them. Rejected by that pick: radius 0.5 reliefs with 0.6 ribs (a 1 mm cutter reaching 8.9 mm), and plain radius 1.0 corners in a pocket grown 0.3 per side (the head, assumed square-cornered, would be loose by 0.4 and the pocket would stop centring the lens).

Done with it, not asked for: the cradle's outside corner against the bottom wall has a `boss_r` fillet, and the space between the cradle and the s4 boss, a crevice that narrowed to nothing, is filled level with the back rib out to the right wall (s4's hole is drilled again after the fill).

Constraint learned: the back rib now ends at y 7.38, which touched the accelerometer U602 (0.12 mm3), so U602 and its three capacitors moved 0.5 mm on the board (hardware/flamingo/NOTES.md). `flamingo_board_parts` reports all parts clear and the fit check passes.

## 2026-12-06  Explode view: the shell stands still, the rest leaves along y

The user: "recalculate explode vectors, the aluminum shell should stay stationary while most things move on the y axid" (y in CADgang's view of the assembly GLB is the card's thickness). `hardware/flamingo/build/explode_plan.py` now writes an axis and a travel for every body that rides nothing, from the boxes the page reports: shell 0; the ASA wheel cover up (+y); everything else down (-y) in the order of its underside, 6 mm of air (`GAP`) under whatever it lies over; the light windows, the IR glass and the microSD card out through the shell edge they sit in. The card rides the board first.

- **Chosen, not asked:** the shutter button goes down with the rest, not out of the side: its flange is inside the wall. The ASA spring goes down (it lies under the roof), the shutter speed spring lands between the board and the band cover.
- **Uneven:** the two brass spacers end 6.4 mm apart, because the shutter speed spring's box lies over one of them.
- **Not watched in motion:** the plan was written and the file reopened; no route moves the explode slider from outside the page.

## 2026-12-06  Machinability audit of the shell and the band cover

The user: "i still see some sharp inside corners that can't be machined and super thin walls on the aluminum shell." `card_shell` and `band_back_cover` were exported to STEP and every edge and face tested: concave edges with no floor for the cutter that reaches them, concave radii under 1.0, convex edges under 50 degrees, wall thickness along the inward normal under 0.65 (0.15 mm sampling), and whether a cutter along one of the six axes reaches each face. The rule applied is the cell's own: a 2 mm cutter (`boss_r` 1.0) leaves its radius where nothing square seats, a dog-bone where something does. No board part moved.

Changed in `card_shell`:

- **Roof relief over the cell's end.** Four square corners, and it ran 0.01 under the ledge. Its corners are `boss_r`, it starts at the ledge's face, and it grew so the pack's corner still clears (0.22, and 0.06 at the wall end): `pcm_x1` 26.4 to 26.6, `pcm_y1` 39.4 to 39.6.
- **Button flange channel.** Its ends (x 55.45 and 66.85) were square, and the flange's two ears lay behind the wall past the slot's round ends with the ledge under them, where no cutter reaches. The ledge is cut away under each ear from the back face up to the channel's top (x 55.45 to 57.5 and 64.8 to 66.85, radius 1.0 ends). The cut takes the first 1.1 mm of the thickened wall at each end with it (x 57.08 to 58.2 and 64.1 to 65.22): the wall behind the scallop is 0.78 there, not 0.9, and the flat beside its back chamfer 0.38, not 0.5.
- **Run-outs of the thickened wall and rim.** Where the round thickening meets the flat ledge (x 58.78 and 63.52, under and over the channel) at 170 degrees, and the thickened rim meets the flat rim (x 66.59) at 157: radius 1.0 fillets.
- **White LED pocket in the bridge.** Square ends. It now has the shape the cutter leaves: `wled_pocket_w` 4.0 to 4.5 at the bridge's inner face, 0.62 deep and 0.88 of wall as before. The board tab's corner clears by 0.19.
- **Ledge ends against the bridge's inner face** (x 70.2 and 80.6, z 5.7 to 7.0): cut back with the cutter's radius.
- **Camera cradle.** The pocket's front stopped 0.01 short of the wall face, and the two front reliefs bit 0.29 into the bottom wall only above the board, so nothing from the back reached them. The pocket's front is the wall face, and the front reliefs run down to the cover's rebate (z 1.0).
- **microSD slot.** In the ledge its floor stood 0.05 above the board (a skin). The ledge is cut away under the slot from the board to the slot's axis (z 5.7 to 6.5), radius 1.0 ends.
- **USB opening.** Its lower rounds met the ledge's underside at 20 degrees. The ledge is cut away up to z 7.25, where the opening's sides stand upright.
- **Notch lead-ins.** The 0.7 chamfers left 0.19 of the cover rebate's 0.9 rim at the notch ends. `wheel_leadin` 1.0 to 0.42 (a 0.3 chamfer) in both cells: 0.6 of rim and 1.2 of wall are left.
- **Rebate rim behind the scallop.** In the band the scallop left 0.34 to 0.6 of the rim (x 65.2 to 65.94, z 0 to 1). The rim is thickened inward there, concentric with the scallop, to `btn_wall` less the new `cover_gap` 0.1 (0.8 of wall, x 65.2 to 66.59), and the plate corner of `band_back_cover` is cut to the `btn_wall` arc (new `btn_dent_x` 61.15, `btn_dent_w` 11, `btn_dent_d` 1.2, `btn_wall` 0.9 there).
- **Detent spring slots**, both cells. Their closed ends left two square corners and a 0.2 web. They run through the posts; `spring_leg` is no longer used.
- **Index ticks**, both cells. Square ends, and a 0.1 land to the wheel hole's chamfer. They are round-ended and run into the hole (`tick_land` 0.3 to 0). The cover's is shorter, `tick_len` 1.0 to 0.8, which leaves 0.63 to the s7 countersink (was 0.33).

Found and left:

- **Recorded as chosen:** 0.5 of roof over the cell's end; the 0.9 wall behind the scallop and the 0.9 rebate rim, each with 0.5 of flat beside the 0.4 back chamfer; the lip under the card slot, 0.49 to 0.6 for 0.2 mm below the slot (the 1.2 dent); the countersinks' knife edge at the cover's inside face.
- **Follows from the windows and the cradle:** 0.5 of bridge over the three light windows and the LED pocket (0.38 where the bridge's chamfer crosses a window); the charge and card LED windows break out through the ledge's underside; the lens bore meets the two front reliefs in a ridge of 58 to 82 degrees.
- **Cutters smaller than 2 mm, widths kept because they are functional:** 1.5 mm from the right edge for the card slot, 2.5 mm from the top edge for the button slot, 3.3 mm or less from the left edge for the USB opening, a 1.0 mm drill for the five light windows, 0.3 mm for the ticks, 0.4 mm for the spring slots. The shell's spring slots are under the roof: that 0.4 mm cutter has to reach 9.3 mm from the band's back.
- **Cosmetic:** six short mitre edges where two outside chamfers meet (the band step's two outer corners, the bridge's four chamfer ends).

Rejected: widening the spring slots or ticks to take the 2 mm cutter (the wire is 0.3). Moving the card slot or shrinking the USB opening's rounds instead of cutting the ledge under them. Stopping the scallop at the band step, or making it shallower, instead of thickening the rim. Dog-bones in the LED pocket and the roof relief: nothing there seats square against a corner. Starting the ear cuts at the board instead of the back face: the thickened wall's tips under them stayed hidden (found by the second audit).

Checked after the last edit: `card_enclosure_fit_check` passes all 15 checks, `flamingo_board_parts` reports clear of all six cells and of the pressed button, and a second audit of both exports finds no face that no axis reaches and no inside corner without a radius beyond those listed above.

Not verified: the access test assumes a cutter of any length and no holder, so reach (2 mm at 9.3 mm in the band) and the long 0.4 mm cutter are not checked against tools. Whether the 0.5 mm features machine without chatter is not checked. The board edge has lost its 0.25 mm of ledge for 3.5 mm either side of the button. The assembly GLB was not rebuilt.

## 2026-12-06  Thumbwheel knobs drawn with their teeth and pockets; covers keyed to them

The user: "the thumbwheel still needs more detail. ther are ridges and pockets in the plastic piece that should align with the machined aluminum caps". Asked how the covers should meet the toothed rim, they picked "Key and spigot only" over matching the knurl to the teeth and over teeth cut inside the cover.

- **Knob (`custom_pcb_electronics`, `knob_*`):** toothed rim (100 teeth, 0.2 deep), a 0.6 hole at r 4.88, a 2.0 square pocket 0.3 deep at r 3.0 and 90 degrees from the hole, a 3.0 centre opening with the rivet 0.3 below the face. `hardware/flamingo/datasheets/RK10J11R0A0H-C470766.pdf` p.373 drawing 2 shows all four and dimensions none; the sizes are measured off Flamingo's part model of C470766.
- **Covers (`thumbwheel_covers`, `key_*`, `spigot_d`):** on each inner face a 2.9 spigot in the centre opening and a 1.9 x 1.6 key in the square pocket, 0.25 tall, 0.9 apart so a 0.8 cutter passes between them. The bore stays smooth over the tooth tips; the knurl stays 104.
- **Constraint:** each knob is turned to its cover's pose (`asa_turn`, `speed_turn` in `custom_pcb_electronics`; `thumbwheel_covers` logs the values). If they differ the key lands on the knob's face and `card_enclosure_fit_check` fails.
- **Unverified:** the tooth count (the sheet's drawing shows about 70, the part model 100; nothing depends on it now). The hole and pocket sizes and places (scaled off the sheet's drawing they come out 1.4 dia at r 4.8 and 2.0 square at r 3.2, 84 degrees apart). Where the pocket is at mid travel (`knob_key_deg` 45, read off the sheet's view at about 48, assuming that view is mid travel): it sets which way the dial marks sit on the knob's 270 degree travel. Measure a real part before the covers are cut.
- **Rejected:** a pin in the 0.6 hole (too small to machine on the cover).

## 2026-12-06  Camera: riser board instead of the adapter flex, J301 above the module's plug

The user: "can we move the image sensor connector so we get rid of the extra cable?" Moving J301 alone cannot: the module is flat, 12.4 x 8.0 with its plug 7.45 mm from the optical centre (`datasheets/camera/CAM-56G3_DB5264_module_brief.pdf` p.3 Table 2) and on the face away from the lens (p.2 Figure 1), so with the lens out of the edge the plug lies 1.5 mm below the board's back face after the one bend its neck allows. Offered: a rigid riser, raising the head 1 mm (0.46 mm of front left over it), the lens through the back face, or keeping the flex. The user picked the riser.

- **Riser (`custom_pcb_electronics`):** custom board 8 x 3.4 x 0.8, BM28 socket below for the module's plug, BM28 plug above for J301, 30 ways straight through. `flex_r` is 0.71 (was 0.8) so the riser is a stock 0.8 mm. The adapter flex body is gone.
- **J301:** on the back face at (75.4, 9.92), rotation 0 (was y 16.5); see `hardware/flamingo/NOTES.md`.
- **Still to do:** `band_back_cover` `con_y` and `con_foam` follow the pad (y 9.91, stiffener now at z 1.38).
- **Unverified:** J301's rotation. By p.2 Figure 1 pins 1 and 2 are on the right seen from the module's back and the odd row is the far one, which puts pin 1 at low x, high y under the board; J301 at rotation 0 has it there. Check with a module in hand. The riser itself is not designed (footprints, stack-up); the bend radius and neck length are still assumed.

## 2026-12-06  Battery drawn as one plain pack, held by foam tape in a pocket

The user: "remove the extra parts around the battery. we can secure it by machining a pocket into the sheell and or using vhb tape". The parts were the pack's own Kapton wrap and protection board as Grepow's drawing shows them (p.9), not retainers. Asked how the shell should hold the pack, the user picked pocket walls plus tape.

- **Pack (`custom_pcb_electronics`):** pouch and protection-board end are one body at the full 24.1 x 36.5 x 2.9 envelope; the Kapton strips are not drawn. Leads and JST plug stay.
- **Tape:** a body 0.7 thick (`vhb_t`, the gap from the pouch to the roof) inset 2 mm from the pouch, not over the protection-board end. No tape chosen.
- **Pocket walls:** in `card_shell`, see the shell entry of the same date.
- `hardware/flamingo/build/explode_plan.py` follows the new body names (riser on the board, tape on the cell).

## 2026-12-06  Battery pocket in the shell: two walls from the roof

The user: "remove the extra parts around the battery. we can secure it by machining a pocket into the sheell and or using vhb tape", and picked "Pocket walls plus tape". `card_shell` now hangs two walls from the roof on the pack's two open sides; the ledge of the left and bottom walls closes the other two. New params: `cell_x` 2.1, `cell_y` 2.6, `cell_w` 24.1, `cell_h` 36.5 (the footprint, copied from `custom_pcb_electronics`), `cell_wall_gap` 0.2, `cell_wall_t` 1.0, `cell_wall_h` 2.0 (z 7.3 to 9.3, so board parts pass under), `cell_lead_x` 21.5.

- **Right wall:** x 26.4 to 27.4, from the bottom ledge (y 1.9) to the pocket's top (y 39.3). The s8 boss beside it is tied to it like a boss beside a shell wall: filled between them, a `boss_r` fillet where the wall leaves the boss (27.4, 7.3), the hole drilled again.
- **Top wall:** y 39.3 to 40.3, from the left ledge (x 1.9) to `cell_lead_x`. It stops short of the leads (x 22.7 and 24.7) and does not meet the right wall: the corner by the leads is open for 4.9 mm.
- **Corners:** `boss_r` where the right wall meets the bottom ledge and on both sides of the top wall's left end.
- **Roof relief:** its right and top edges are now the pocket's faces (x 26.4, y 39.3), so wall and relief are one face. `pcm_x1` and `pcm_y1` are no longer used. This takes back the 0.2 the relief grew by in the machinability audit entry of the same date.

Constraint learned: with 0.2 of gap and radius 1.0 inside corners, the pack's corners must be rounded by 0.32 or more. The model's are (0.6 at the protection-board end, which clears the top-left corner by 0.12; 1.0 on the pouch). A square corner needs `cell_wall_gap` 0.3.

Rejected: a top wall running to the right wall with a notch for the leads (a second inside corner at the protection-board end, and the leads' exit is assumed, not measured). Dog-bone reliefs in the pocket's corners (0.71 of the 1.0 walls left, and one in the left shell wall would be an undercut). Keeping the larger relief with the walls set across it (square inside corners where a wall cuts the relief's round).

Left as it is: the pack stands 0.7 off the bottom ledge (y 2.6 against 1.9), so the bottom wall only stops it after 0.7 of travel; the tape holds it before that.

Checked: fit check passes all 15 checks, `flamingo_board_parts` reports clear of `card_shell` (no board part stands above z 7.3 under a wall, nothing was shortened or notched), and the audit of the new export finds no inside corner without a radius, no face out of reach, nothing under 1.0 thick in the pocket but the 0.5 roof over the relief. Not verified: the real pack's corner radii and size tolerance (the footprint was read off the Grepow drawing).

## 2026-12-06  After the shell work: pack fused, foam pad moved, assembly file rebuilt

- **Pack:** the pouch and the protection-board end, each rounded first (1.0 and 0.6), came back from `brep.union` as two solids, so the assembly showed two battery bodies. They are now joined square and rounded after: 0.6 on every edge, 0.44 where the kernel fitted it at the 0.9 step. `cell_r` and `tape_w` are no longer used. The pocket's r 1.0 corners need the pack's corners rounded 0.32 or more (shell entry above); the fit check passes.
- **Foam pad under the camera plug:** `band_back_cover` `con_y` 9.91 (was 9.86), `con_foam` 0.38 (was 0.29): the pad's stiffener is at z 1.38 with the shorter bend. This closes the "still to do" line of the riser entry.
- **Assembly file:** `hardware/flamingo/fab/global-x-assembly.glb` rebuilt from the cells and the board as they stand (165 bodies), explode plan rewritten for it.
- **Open for the user:** the wall behind the button scallop is 0.78 for 1.1 mm at each end (shell entry, decision 3); the shell's 0.4 mm spring slots need a cutter reaching 9.3 mm.

## 2026-12-06  Review of four mechanisms: riser kept, detent wires preloaded and glued, shutter button on a shorter throw

The user asked whether the riser could go by moving J301 toward the edge with a tight bend, what holds the detent wires in, whether the shutter button has enough travel, and whether it slides without wiggle. Their picks: "keep the riser, preload with glue, shorter throw."

**Camera riser: kept.**
- Constraint: the module's flex leaves the head's lower back edge at z 2.35, and its plug has to end with its flex at z 3.04 to mate with J301 on the back face (3.7 less the 0.6 mated pair). Even a zero radius bend leaves the plug 0.69 short, so the bend radius alone cannot close it.
- Constraint: the plug is 7.45 from the optical centre (`datasheets/camera/CAM-56G3_DB5264_module_brief.pdf` p.3 Table 2), so J301 sits about 4 mm behind the head whatever the bend; it cannot come closer to the edge.
- Rejected by the user after seeing the cost: raising the head 1.0 mm with an r 0.3 bend (lens 1.45 off the middle of the edge, 0.41 of front left over the head) or 0.9 mm with r 0.2.

**Detent wires: 0.1 preload, adhesive at the leg ends.**
- Found: nothing held them. Both seats are slots cut from one side, open toward the board, and the kink stood 0.02 clear of its seat, so no force pressed the wire on its posts. A wire that left its slots would land on the thumbwheel's terminals.
- Constraint: a seat cut from one side cannot trap a wire by its shape; it takes friction, adhesive or a second part.
- Now: `thumbwheel_covers` `spring_preload` 0.1. The wire is drawn as installed: apex on the bottom of its seat, posts 0.1 nearer the wheel than the free wire's arm (free kink height stays `spring_kink` 0.9). `card_shell` `spring_y` 38.08 (was 37.96), `band_back_cover` `spring_y` 37.82 (was 37.7). A dot of UV adhesive goes at the far end of each slot, none on the arm. The adhesive is not modelled.
- Rejected: a keeper plate at screw s7 closing both slots (about three new parts). Leaving it open.
- Unverified: the preload adds roughly 0.2 N at a stop by the same beam estimate as before; the legs bind in their 0.4 slots after about 3 degrees, so the real spring is stiffer than that estimate. Feel still needs a prototype.

**Shutter button: the rib bears on the lever 3.24 mm from its pivot, switch moved 2.61 mm left.**
- Found, travel: with the rib on the lever's nub the switch needs 1.48 mm of button travel to click and 0.98 to 1.98 over its tolerance (`hardware/flamingo/datasheets/D2MQ-4L-1-C2734687.pdf` p.3: FP max 8.7, OP 7.1 +/- 0.5, OT min 0.3 above the hole line). The button stands 1.2 above the scallop floor, so a finger gives about 1.2 (my estimate, not measured).
- Found, guidance: the button body is as long as the wall, 1.5, so its face passes the wall's inner face at 1.5 of travel and the button is out of its slot.
- Now: `shutter_button` has a 1.2 wide round-tipped rib on its centre line (x 61.15), 2.12 long, bearing on the lever's flat. Click at 0.78 mm (0.51 to 1.05 over the tolerance), least overtravel of a low switch done at 1.20. Force up to 0.73 N (was 0.39). `shutter_switch_d2mq` `x` 61.04 (was 63.65) so the push stays on the button's centre line; `lever_deg` 18.99.
- The rib holds the lever with its nub 2.25 above the switch line: 0.25 inside the free position's maximum and 0.15 above the latest reset (OP max 1.4 plus MD max 0.7). `nub_rest` is the knob.
- The fit check and `flamingo_board_parts` now press the button 1.2 (was 2.28). Both pass.
- Rejected: a button standing 0.8 proud of the edge with a longer body (not flush). Leaving it open.
- Departs from the data sheet: Omron gives the travel and force at the lever's tip (p.3 note 2) and cautions against more than twice the operating force; this is 1.9 times, by lever arm.
- Unverified: where the lever's flat lies relative to its pivot line (scaled from the p.3 drawing); the hole line 6.2 under the switch line (upstream footprint); the real free position, given only as a maximum. Measure a switch, then set `nub_rest`. Because the switch is hand soldered, its distance from the edge can also be set on a gauge at assembly.
- Left as it is: guidance. The slot guides the button over 0.3 at its centre and 1.2 at its ends with 0.1 of gap, and 0.3 of body is still in the wall at full travel. It can rock, and it seesaws about the rib when pressed at one end. The lever's flat pushes back at up to 19 degrees from the travel, so about a third of the force is sideways. A longer guide inside the shell would be a separate change.

Board side: `hardware/flamingo/NOTES.md`, same date. `hardware/flamingo/fab/global-x-assembly.glb` rebuilt (165 bodies), explode plan rewritten.

## 2026-12-06  Shutter button: full travel on the lever tip, a long guide, scallop off the band

**Why:** the user: "increase the shutter button travel and make it so it doesn't wiggle. increase the scalloped edge and cut into the pcb as needed. buton force should stay low with as much travel as possible. make sure the button doesn't wiggle." and, while it was being done: "button should also move down so the scallop starts below the thicker area of the enclosure". This replaces "shorter throw", their pick in the entry above, and its "Left as it is: guidance".

- **Travel and force:** the rib bears on the nub at the lever's tip, one to one. Travel 2.15 mm to a stop, click at 1.35 (0.85 to 1.85 over the switch tolerance), force as the sheet gives it at the tip, 0.39 N max (`hardware/flamingo/datasheets/D2MQ-4L-1-C2734687.pdf` p.3). Was click at 0.78, 1.20 of travel, up to 0.73 N.
- **Scallop:** 12 wide, 2.2 deep (radius 9.28), centred at x 58.26; was 11 by 1.2 at x 61.15. It ends at x 64.26, 0.94 before the band's step. The rim thickening in the band and the cut in `band_back_cover`'s plate no longer apply; their code stays, behind its condition.
- **Button:** x 53.46 to 63.06. Its centre line is where the nub is at mid travel (the nub moves from x 58.43 to 58.09), so the switch kept its x (61.04) and the push stays on the centre line.
- **Guide:** `card_shell` has a block from the roof down to the board's parts face, x 52.61 to 63.91, back face at y 45.85 (`btn_guide_y`). The capsule slot runs through the wall and the block: 5.93 long at the middle of the scallop, 7.27 at the capsule's ends. `btn_gap` 0.05 per side (was 0.1). The button can tilt 0.97 degrees at most, 0.16 mm over its 9.6 length; the slot was 0.3 long before. The flange is a 0.4 rim all round the back end, behind the block; the flange channel and ear cuts are gone.
- **Stop:** a bar under the roof (y 41.9 to 43.1, z 8.55 up) meets the flange at full travel, 0.2 above the switch post.
- **Switch:** reference line y 42.5 (was 48.9). The stack along the travel: scallop floor 51.78, block back 45.85, flange 0.6, rib 0.49, nub at rest 44.75, travel 2.15, 0.2 left to the post's top at 42.9.
- **Constraint:** guide length is 48.43 minus the switch line's y. Each mm of guide moves the switch a mm inboard.
- **Constraint:** nothing may stand on the parts face in x 52.4 to 64.1 from y 43.0 to the edge: the block sits on the board and the flange passes 0.35 above it.
- **Board:** notch radius 10.332 about (58.26, 61.062), 1.6 deep at the middle. Part moves are in `hardware/flamingo/NOTES.md`, same date.
- **Chosen, not asked:** scallop width 12 (a rigid 17 mm fingertip reaches 2.5 deep in it); guide length; the 0.05 gap; the stop bar; a 0.3 chamfer on the rib's lower edge, so the lever cams under it when the board goes in.
- **Rejected:** a block with the switch where it was (no length left for it). A thin tail on the button running in rails under the roof over the switch (0.15 above a hand soldered case). Moving the switch right to centre the push instead of moving the button left (its case reaches U301 and the wheel).
- **Unverified:** that a shop holds 0.05 per side after anodizing. Friction: my estimate is that a push at the button's end, 4.8 from the lever, slides without binding while the coefficient is under 0.6 (offset less than length over twice the coefficient). The switch's real free position and total travel: the sheet gives overtravel as 0.3 minimum only, and a switch that clicks high (at 0.85) is pushed 1.3 past its click before the stop. Measure a switch, then set `nub_rest` and `btn_stop_y`.
- **Not modelled:** the cutter's radius where the thickened wall runs out against the wall's inner face below the board (147 degrees). The slot needs a 2 mm cutter reaching 7.3 mm in from the scallop.

**Evidence:** `card_enclosure_fit_check` passes all 15 claims with the button pressed 2.15. `flamingo_board_parts` (`rev` 12) logs every part clear, also with the button pressed. `hardware/flamingo/fab/global-x-assembly.glb` rebuilt (165 bodies), explode plan rewritten. Cell version 194.

## 2026-12-06  Shutter button moved to the lens edge, for the index finger

**Why:** the user: "move trigger to th other side of the device. below the sensor so it's trigger by the index finger instead of the thumb".

- **Read as (my reading, not asked):** the lens edge (y 0), in the thin part just below the band; the lens is in that edge at x 75.4. The arrangement of the entry above is mirrored across the card's long axis at the same x: scallop 12 by 2.2 centred at x 58.26, ending 0.94 before the band's step; button x 53.46 to 63.06, z unchanged; guide block y 1.5 to 8.13; stop face y 10.88; switch line y 11.48. Travel 2.15, click at 1.35, 0.39 N max and the 5.93 guide length are unchanged.
- **Switch turned over.** A mirror image of the switch does not exist. Turned half a turn in the board's plane its case would lie at x 51.38 to 59.58, over the module's pads (to x 54.2). Lying on its other face it keeps x 56.94 to 65.14 with the pivot toward the band: `shutter_switch_d2mq` `dir` -1.
  - From the sheet (`hardware/flamingo/datasheets/D2MQ-4L-1-C2734687.pdf` p.2 and p.3, side views): the case is 2.7 thick with two through holes and nothing drawn proud of either face. Unverified on a real switch: that it lies flat on that face, and where the terminals leave the case in its thickness (they are trimmed and joggled by hand either way).
- **Screw s5:** from (62.7, 4.5) to (44.0, 4.5); it stood where the guide block is. Chosen, not asked: x 44, the first place left of the block clear of F201, R201 and the charge wire pads. The lens edge has screws at x 28.4, 44.0 and 81.1; the switch and the block's seat are in the 37 mm between the last two.
- **Stop bar:** ends 1.15 inside the guide block's sides (`card_shell` `btn_stop_inset`). At full width its left end overlapped the module's corner (x 53.45, y 12.03) by 0.019 mm3. The flange (x 53.06 to 63.46) meets it over 9.0 of its 10.4.
- **How the cells do it:** `card_shell` `btn_lens_edge` and `shutter_button` `lens_edge`. The button code is still written for the top edge and mirrored through `Y()`. Setting both false, with the y values in their comments, `shutter_switch_d2mq` `dir` 1 at `edge_y` 42.5, `custom_pcb_board` `btn_notch_cy` 61.062 and s5 back at 62.7, restores the top edge. `band_back_cover`'s cut for a scallop that reaches the band is written for the top edge only; it is inactive.
- **Top edge:** plain wall again between the USB corner and the wheels' notch. Board parts moved earlier to clear the old button stay where they are.
- **Rejected:** the switch turned in the plane (above). The button further left, keeping s5: not below the lens.
- **Unverified, worth a mock-up:** whether the finger shows in the picture. My estimate: a fingertip on the button has its near side 8 to 9 mm from the lens axis along the edge and stands 12 to 15 mm in front of the edge, 29 to 37 degrees off the axis. The 73 degree lens sees 25.5 or 30 degrees to that side, depending on which way the sensor is turned (`datasheets/camera/CAM-56G3_DB5264_module_brief.pdf` p.3: H 51, V 60). Also unchecked: where an index finger falls with the band at the top.

**Evidence:** `card_enclosure_fit_check` passes all 15 claims with the button pressed 2.15 toward +y. `flamingo_board_parts` (`rev` 13) logs every part clear, also with the button pressed. `hardware/flamingo/fab/global-x-assembly.glb` rebuilt (165 bodies), explode plan rewritten. Cell version 202; 195 is the model before. Board side: `hardware/flamingo/NOTES.md`, same date.

## 2026-12-06  Enclosure follows the all-surface-mount USB-C receptacle

**Why:** the user wanted the board's back bare under the USB port; the board is the camera's back there. The part and the board changes are in `hardware/flamingo/NOTES.md`, same date.

- **`custom_pcb_electronics`:** the receptacle is drawn as the KH-TYPE-C-W.SMT-16P: 3.16 high (was 3.26), four tabs lying on the board out to 11.74 across, nothing through the board. Its sheet does not give the shell's length, the tongue's thickness or the tabs' widths: 6.77, 0.70, and 0.8 and 1.1 are carried over from the old part's sheet. Charge LED D505 at x 9.75.
- **`card_shell`:** the charge light window is at x 9.75 (`chg_led_x`, was 4.95; the same param on `card_enclosure_assembly`), 4.8 mm further from the USB corner. The USB opening's top is at 9.0 (`usb_z1`, was 9.1), which keeps 0.14 over the lower receptacle. Chosen, not asked.
- **Evidence:** `card_enclosure_fit_check` passes all 15 claims. `flamingo_board_parts` (`rev` 14) logs every part clear, also with the button pressed. `hardware/flamingo/fab/global-x-assembly.glb` rebuilt (165 bodies), explode plan rewritten.

## 2026-12-06  Button flange without the rib, button and lens centred in the thickness, board screw moved

**Why:** the user's notes on `hardware/flamingo/fab/global-x-assembly.glb`: "remove bump, thicken flange", "Center button", "center lens and sensor", "move screw" (an arrow from the screw at (44.0, 4.5) to a circle by the top edge).

- **`shutter_button`, no rib:** the flange is one block, 0.4 past the capsule's two ends, 1.09 thick, and its flat back face bears on the lever's nub (0.01 off it at rest). Travel is still 2.15. The switch's pivot post stands 0.3 higher than the nub's end of travel, so a flat flange would hit it: from x 61.79 to its end the back face is stepped back to 0.60 thick, 0.2 off the post at full travel (`post_x`, `post_margin`, `post_clear`). Lower back edge chamfered 0.4 so the lever cams under it when the board goes in. `rib_*` and `flange_t` are gone; `rib_x` is now `nub_x`. `card_shell` `btn_stop_y` is 11.37 (was 10.88): the stop bar meets the thicker flange.
- **"Center button", my reading:** centred in the thin part's thickness (z 3.7 to 10.3), so the capsule is z 5.85 to 8.15 (was 6.45 to 8.75). Along the edge it was already where the user put it. Two things follow. The flange can have no rim under the capsule (the board's parts face is at 5.7): it runs z 5.8 to 9.15, and the stop bar still meets its top 0.6. The guide slot's floor would be a 0.10 skin over the board: inside the guide block the slot is cut open to the board up to its axis, with r 1.0 dog-bone reliefs against the thickened wall. The board is the slot's floor there, 0.15 under the button.
- **"center lens and sensor", my reading:** centred in the band's thickness, z 5.15 (was 5.6); along the edge the lens was already on the band's centre line, x 75.4. `card_shell` and `card_enclosure_assembly` `lens_z`, `custom_pcb_electronics` `cam_z`. The head's underside drops to 1.9, so `band_back_cover` `cam_land_z` is 1.6 (was 2.05). The flex bend is `flex_r` 0.66 (was 0.71), which makes the riser a stock 1.2 mm (was 0.8) and leaves the module's pad at y 8.24 to 11.64, z 0.98 to 1.30: J301 belongs at y 9.94 and stays at 9.92 on the board. The pad's stiffener is now 0.02 under the cover plate's inner face, so the plate has a pocket under it, 9 x 4.4, 0.4 deep, r 1.0 corners (`con_pocket`), 0.6 of plate left; the 0.38 foam lies in it.
- **Screw s5** is at (60.5, 49.3) on `card_shell`, `custom_pcb_board` and `m2_screws`. The circle's centre was about (60.5, 49.6); y is s6's 49.3 so the two top screws line up (chosen, not asked). Its boss is tied to the top wall. The lens edge now has no screw between x 28.4 and 81.1.
- **Piezo sounder BZ501** (user, same day: "add a small piezo speaker. no need to make an opening in the enclosure") is a board part: `hardware/flamingo/NOTES.md`. Nothing in the shell changed for it; its top is at z 7.6, 1.7 under the roof.
- **Rejected:** `flex_r` 0.46 with a 1.0 mm riser: no pocket in the cover, but a tighter assumed bend and J301 0.14 further from the notch.
- **Unverified:** the flex's bend radius is assumed either way (the module brief gives none). A 0.6 mm aluminium floor under the pocket. Whether "center" meant the thickness; if it meant along the edge, nothing moved that way. The button's open-bottomed slot rubs on solder mask if the button sags 0.15.
- **Evidence:** `card_enclosure_fit_check` passes all 15 claims. `flamingo_board_parts` (`rev` 15) imports 94 parts and logs every one clear, also with the button pressed. `hardware/flamingo/fab/global-x-assembly.glb` rebuilt (168 bodies), explode plan rewritten.

## 2026-12-06  Wheel cover skirts reach the knobs' inner faces

**Why:** the user's note on the assembly model, at the ASA cover's skirt edge in the thumb notch: "both knob covers should extend to fully cover the plastic knob". With 0.8 mm skirts, 0.2 mm of each black knob showed under its cover.

- **`thumbwheel_covers` `skirt`** is 1.0 (was 0.8), the knob's own thickness: the ASA skirt ends at z 7.2, the shutter speed skirt at z 2.2, each level with its knob's inner face. The notch bridge (z 2.4 to 7.0) is now 0.2 from each skirt (was 0.4).
- **Constraint this gives up:** the 0.8 was set on 2026-12-06 to keep the skirts 0.2 off the thumbwheels' fixed bases and terminal blocks, which lie under the skirt ring at 6 o'clock. Now the skirt clears them by whatever the knob itself does. The RK10J sheet does not give that gap and the model draws it as 0, so the covers touch the bases in the model without overlapping. If a real part rubs, `skirt` is the knob to turn; 0.9 leaves a 0.1 line of plastic.
- **Evidence:** `card_enclosure_fit_check` passes all 15 claims; `flamingo_board_parts` logs every part clear. `hardware/flamingo/fab/global-x-assembly.glb` rebuilt (168 bodies), explode plan rewritten.

## 2026-12-06  Band screw s7 3 mm further from the dial, card slot with it

**Why:** the user's notes on the assembly model: "move screw away from shutter knob line." (on s7) and "move sd card slot as need to move screw". s7 stood on the axis of the shutter speed index tick, its countersink 0.63 mm from the tick's end. Asked how far, the user picked "3 mm down" over 1 mm down, 5 mm down and 3 mm sideways.

- **s7** is at (75.4, 31.6), was (75.4, 34.6): `card_shell`, `custom_pcb_board` and `m2_screws` `s7y`, `band_back_cover` `sy2`. The countersink is 3.63 mm from the tick's end.
- **Card slot and socket** went 3 mm toward the lens edge with it: `card_shell` `sd_y` 23.96, `custom_pcb_electronics` `sd_y` 23.958 (were 26.96 and 26.958). The screw's boss is 0.26 mm from the socket's body, as before. The slot was centred on the short edge (26.99) and is now 3 mm off centre.
- **Left where they were:** the card light's window and D504 at y 35.2, now 5.2 mm above the slot's end (was 2.2). Not asked.
- **Rejected:**
  - 3 mm sideways to (72.2, 34.6), with no socket move: the cover's spring posts (x 68.4 to 70.4 and 80.4 to 82.4) stop the brass spacer 3.2 mm either side of the axis, so the screw would stay beside the tick, off the band's centre line.
  - 1 mm down: no other board part moves, but only 1.63 mm to the tick.
  - 5 mm down: the clock U601 and its parts would have to be placed again.
- **Constraint found:** `cadgang_cells_compile` with only `edits` (one comment in `band_back_cover`) put every stored parameter of that cell back to the code's default. They were restored from a copy taken before the edit. Keep a copy of a cell's params before compiling it, and pass them all back.
- **Evidence:** `card_enclosure_fit_check` passes all 15 claims. `flamingo_board_parts` (`rev` 16) imports 94 parts and logs every one clear, also with the button pressed. `hardware/flamingo/fab/global-x-assembly.glb` rebuilt (168 bodies; in it the screw spans y 29.61 to 33.59 and the socket y 18.38 to 29.54), explode plan rewritten. Board moves: `hardware/flamingo/NOTES.md`, same date.

## 2026-12-07  Dials checked against the thumbwheel sheet; speed scale in 180 degrees, hard stops, digits at the rim

**Why:** the user asked for the back index mark to match the front one, then for a check that the engravings line up with the thumbwheels' positions and readings when assembled, then for hard stops at the ends of the travel, no tick marks on the wheels, the numbers nearer the rim, and pockets that can be machined. Work of 2026-12-06 and 12-07. Sheet: `hardware/flamingo/datasheets/RK10J11R0A0H-C470766.pdf`.

- **Back index mark:** `band_back_cover` `tick_len` 1.5, as `card_shell`'s (was 0.8). Its end is 2.93 mm from the s7 countersink.
- **What the check confirmed:** the knob axis (75.4, 46.13) is the same in the board, Flamingo's part model (measured 75.4, 46.135 for both wheels), the shell hole, the band cover hole, both covers and both index marks. Each cover's key pose equals its knob's pose and the fit check finds no overlap. Pad order 1, 2, dummy, dummy, 3 is the sheet's (p.373), with RV502's ends swapped for the mirrored mount. The four ASA settings sit on the steep part of taper 3B (p.375).
- **What only a real part can settle:**
  - The sheet's drawing shows the knob's square pocket at about 45 degrees but does not say at what rotation it is drawn. The model takes that as mid travel. If it is not, both scales sit off the middle of the wheel's travel by the same angle: turn a part to both stops, then set `key_deg` (`thumbwheel_covers`) and `knob_key_deg` (`custom_pcb_electronics`).
  - Knob centre above the footprint origin: the land pattern (p.373) gives 2.3 to 2.4, the model uses 2.45. Up to 0.15 mm, inside the cover holes' 0.2 gap.
- **Speed scale:** `thumbwheel_covers` `mark_sweep` 180 (was 270), `custom_pcb_electronics` `speed_turn` -6.923. 14 speeds 13.85 degrees apart, 4 knurl clicks each (was 6). Reason: travel is 270 +/- 10 degrees (p.372) and the scale used all of it, and taper 3B is nearly flat over the first and last 18% of travel (p.375 graph, read by eye: about 4% of the output), so 1/4 to 1/15 and 1/8000 to 1/25000 would read almost alike. Asked, the user picked "squeeze to 180" over keeping 270 until a part is measured, and over dropping to 12 speeds.
- **No tick per setting** on either cover: digits only (`mark_r1`, `mark_w` now unused). The index marks on the shell and the band cover stay.
- **Digits at the rim:** `mark_r0` 7.0 (was 6.2): the digits' outer ends are at r 6.8, 0.4 inside the rim chamfer. One size rule for both covers, so they grew from 0.62 to 0.72 mm.
- **Hard stops:** each cover has a round lug on its rim (r 0.8, centred on the rim circle, 0.5 root fillets), at 6 o'clock when the cover is at the middle of its scale. It runs in a blind arc pocket: in the roof's underside for ASA (lug z 9.35 to 9.75, above the detent wire) and in the band cover plate's inside face for shutter speed (lug z 0.55 to 1.2, below the wire). Pockets are 0.5 deep and leave 0.5 of skin (0.35 under an index mark), so nothing shows outside. The lug stops 2 degrees past the last setting (`stop_over`): 62 degrees each way for ASA, 92 for speed, well inside the part's own stops at 135 +/- 5.
- **Machinable, as the user required:** the pockets are what a 2 mm cutter leaves run along the cover's rim circle, round ends included (shell: from the back, 9.8 mm reach). The ASA detents are ball-end dimples (r 0.6, 0.4 deep, plunged from the side at the wire's height) instead of round notches closed above and below, which needed a 1.2 mm keyseat cutter. The shell's two spring slots are 1.0 mm wide (`spring_slot`, was 0.4, which needed a 0.4 mm cutter 9.3 mm down); the band cover's stay 0.4, 1 mm deep from an open face. Both changes were the user's picks from two options each.
- **Constraints found:**
  - A cover with a lug no longer passes its hole (lug tip r 8.3, hole r 7.7): the ASA cover goes on its knob before the board goes into the shell, and the lug enters its pocket from behind. The band cover still lifts off over the bonded speed cover.
  - Worked out by hand, not checked in the model: the lug passes inside the detent wire's arm only when its wheel is turned 24 degrees or more from the middle of its scale. Assemble with both wheels at an end setting.
  - With 1.0 mm slots the ASA spring's ends are loose by 0.35 mm a side until glued: glue it with the kink seated in a dimple.
  - A round lug in a round pocket end stops when its centre is cutter radius less lug radius PAST the cutter's centre. The first version had the sign the other way and the stops stood 3 degrees late; the end-of-travel test below found it.
  - `card_enclosure_fit_check` runs about 21 s; it has `budget = 90` since it was stopped at the default 20.
- **Rejected for the stops:** a lug in the skirt's height with posts hung from the roof (the posts would be 2.1 tall and the back lug would have to pass through the wire); a relief in the cover's rim with a pin in the shell (the skirt wall is 0.5); relying on the part's own stops (43 and 73 degrees past the scales' ends) or its terminal block (loads the solder joints).
- **Evidence:** `card_enclosure_fit_check` passes 15 of 15 at the posed settings (ASA 200, 1/250) and with the wheels at both ends (ASA 800 and 1/25000; ASA 100 and 1/4). With a pocket cut 4 degrees short on purpose and the wheel at its last setting the check fails as it should: shell against covers 0.052 mm3, band cover against covers 0.058 mm3. `hardware/flamingo/fab/global-x-assembly.glb` rebuilt.

## 2026-12-07  The board on screen is Flamingo's own HD STEP, attached to the document

- **What changed:** `hardware/flamingo/fab/global-x-hd.step` (Flamingo's STEP HD export, 3,462 bodies, board 2.0 mm) is attached to `cadgang/cells.json` at `[0, 0, 3.7]`, the board's back face in the card's frame. CADgang draws it beside the cells. Nothing in the kernel loads it.
- **What it replaces on screen:** the attachment's `replaces` list unticks the cells' stand-ins for parts the file draws (board plate, D2MQ switch, both thumbwheels, J101 header, ESP32-P4 module, USB-C receptacle, microSD socket, the five LEDs). They stay in the cells, and `card_enclosure_fit_check` and `flamingo_board_parts` still use them. `card_enclosure_assembly` has `board_blocks: false`, so the block copies are not drawn a third time.
- **Kept out of git:** the file is 197 MB (`.gitignore`: `/hardware/flamingo/fab/*-hd.step`). Make it again from the board.
- **How this file was made:** from Flamingo branch `component-model-file` (cheewee2000/flamingo-pcb pull requests 11 and 12), serving a COPY of `hardware/flamingo/global-x.flamingo` with three changes, then `GET /api/export.step?detail=hd`. The changes: thickness 2.0 mm; U201 model `models/u201-esp32-p4-module.obj`; SW101 model `models/sw101-d2mq-4l-1.obj` with origin `(0, -3.8752)`. The released Flamingo app has none of this yet, and `hardware/flamingo/global-x.flamingo` itself is unchanged. Once both pull requests are in a Flamingo release, make the same three changes there (`set_board_thickness`, `set_component_model` twice) and export from the app.
- **After a board change:** export again over the same file. CADgang reloads it. Change the place or the list with `cadgang_attach` (the whole entry is replaced, so pass `at` and `replaces` again).
- **U201 and SW101:** EasyEDA has no model for either, so `hardware/flamingo/models/` holds one for each, made from the cells' own bodies (ESP32-P4 module box 25 x 25 x 3.3; D2MQ case, lever and three terminals) and moved into each footprint's frame. In the export they sit where the cells have them, to 0.001 mm. If the cells' shapes change, make these files again. J201, C701 and C702 (not fitted) are still blocks.
- **Superseded for viewing:** `hardware/flamingo/fab/global-x-assembly.glb` and `hardware/flamingo/build/assembly_glb.py` are no longer needed to see the detailed board in the enclosure. Not deleted.
