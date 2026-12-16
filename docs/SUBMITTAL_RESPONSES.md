# Submittal 274100 — Response to review comments

Submittal: *A-V Programming UI Storyboard Room Control*, spec section 274100
Reviewed: **Approved as Marked**, Braidline Project Group, 17 Nov 2026 (N. Gxxx)
Comments by: Sam Young (AV design) and BPG
Carried out in: **UCI v0.3.0**, with the owner's follow-up direction of 15 Dec 2026 in **UCI v0.4.0**

Submittal page numbers below are the pages of the returned PDF; review pages are the
"Page n of 25" numbers printed in the footer of the storyboard itself.

---

## BPG general notes (cover sheet)

| # | Comment | Response |
|---|---|---|
| G1 | A/V programming technician shall be present to coordinate onsite lighting systems programming same day. | Noted and accepted. Scheduling item, no interface change. Recorded here and in README so it is not lost between revisions. |
| G2 | Roller shades are manual. | Confirms the v0.2.0 removal. **Closed 15 Dec 2026:** shades are removed completely — no control, no reserved joins, nothing disabled in place. |
| G3 | Review page 20 notes video floor boxes in the Cherokee Room. Floor boxes were removed and wall boxes used per Addendum. | **Changed.** ENC-C1 renamed from "Floor Box" to "Side Wall Plate". Cherokee now offers two wall plates, matching the other two rooms. Exact plate location to be confirmed against the engraving. |
| G4 | Architect/Engineer to advise if programming is to remain present but 'disabled' for future use. | **Answered 15 Dec 2026:** shades are removed completely. No disabled shade programming is left in the project. Closed. |

## Marked-up storyboard pages

| Submittal pg | Review pg | Screen | Comment | Response |
|---|---|---|---|---|
| 15 | 13 | System | Automatic Shutdown: instead of minute-by-minute update, make increments of 10, and add an override option or "Never" past the max minutes mark. | **Changed.** The stepper now moves in 10 minute steps between 10 and 120 minutes, with **Never** one step below the minimum. At Never the vacancy shutdown and its warning are both off, and the page says so. Analog join 5 carries 0 for Never. |
| 17 | 15 | Empty room warning | This will be affected by the current setting of the automatic shutdown, and if it's overridden this popup won't be needed. | **Changed.** The warning is suppressed whenever the timeout is set to Never. The simulator clears any warning already counting down if the setting changes to Never. |
| 21 | 19 | Audio-Video Conference, all three combined | Confirmed that when the rooms are in a combined state, one source will go to all projectors. | Confirmed, no change. Per-projector routing stays available on the Video tab for the exception case. |
| 27 | 25 | Open question 8 | Shades are no longer being controlled by the AV system, this is still removed. | Confirmed, no change. See G2 and G4. |

## Open questions (submittal page 26, review page 24)

| # | Question | Answer given | Response |
|---|---|---|---|
| 1 | Lighting zones | Coordinate with EC/LD | **Still open.** Zone names, counts and nLight scene numbers remain placeholders (Front Row, Task Lighting; four scenes) until the EC / lighting designer provides them. With G1, programming is to be coordinated on site the same day. |
| 2 | Backup switch | Leave 3 toggles in, one per room. | **Changed.** Three toggles, TOG-01/02/03. Each starts its own room in Preset 1; rooms go divided first so one toggle owns one room, per the spec's intent. Turning a toggle off shuts that room down. New room join +9 reports each toggle; the System page shows all three. |
| 3 | Combining a running room | Yes, it should adopt the running preset of the rooms already joined. | Confirms the v0.2.0 behaviour. No change. |
| 4 | PIN lockout | There should likely be 2 PINs: 1 for the AVC / servicer, and 1 that KY Parks designates. | **Changed, then confirmed and extended 15 Dec 2026.** Two levels: a day-to-day PIN, and an AV service PIN that also opens a Service tab of troubleshooting pages — device status for everything on AV-601/602, signal checks, wireless microphone setup and projector hours. PIN values still to be set. |
| 5 | Microphone names | Each room's access point should be labelled to that room name, then each connected microphone channel should be WLMIC1, WLMIC2, WLMIC3, WLMIC4. Wireless mics should be able to be added / replaced or re-synced for different configurations if needed. Wall plate inputs can remain labelled XLR 1-2. | **Changed.** The mixer is grouped by source: a section per room headed with that room's access point ("Iroquois AP") holding WLMIC1–4, then a section for that room's wall plates holding Front XLR 1–2 and Side XLR 1–2. For add / replace / re-sync, each wireless channel has an in-use switch on the service page with a transmitter-detected indicator; a channel switched off is hidden from the mixer and stays muted. New room joins +61 to +64 (in use) and +71 to +74 (detected). |
| 6 | Wall plate names | Yes, should match the engraving. | Accepted. Names will be set to the engraving text once it is confirmed; see G3 for Cherokee. |
| 7 | Colours and logo | Coordinate with Parks and Architect for all branding values, logos and approved colours. | **Still open.** Palette unchanged for now; it is an interpretation, not sampled brand values. All of it is in `app/css/tokens.css`, so a brand sheet is a one-file change. |

---

## Spec deviations on record

| Spec | Requirement | Status |
|---|---|---|
| 2.0.B, 3.2.A.b.2 | Shade control from the touch panel | Not provided. Roller shades are manual per BPG; removed completely at the owner's direction, 15 Dec 2026. |
| 3.2.A.d | One manual backup switch at the rack | Three switches, one per room, per the review. |

---

## Owner direction, 15 December 2026

| Direction | Response |
|---|---|
| Shades are removed completely. | Closes G2 and G4. No shade control, no disabled programming left in place, no reserved joins. The open question is struck from the review set. |
| Multiple PIN codes: one for AV with any special troubleshooting pages, one for day-to-day use. | Confirms the two-PIN scheme and extends it. The AV service PIN now opens a **Service** tab that only exists at that level, with four pages: **Devices** (online state for every device on AV-601 / AV-602, with a fault marker), **Signal** (which wall plates have a source, what each projector is showing), **Wireless mics** (moved here from the System page), and **Projectors** (connection, power, picture, light source hours). The day-to-day PIN sees none of it. |

## Owner direction, 15 December 2026 (second round)

| Direction | Response |
|---|---|
| PIN values: AVC and Parks codes provided. | Set. The codes are **not** stored in this repository, which is public: the CP4 checks the PIN and the panel only sends the digits. A git-ignored `app/js/pins.local.js` lets the simulator run with the real codes for a demo; without it it uses 1234 and 9876. |
| Cherokee volume: correct, there should be only one variable controlling that room's volume. | Confirmed, no change. One volume variable per room; Cherokee's two amplifier zones (C1, C2) follow it together. Closed. |
| Under the service section, a setup page for the technician to update IP addresses and connection details for the other devices. | **Added.** Service > Setup lists every device on AV-601 / AV-602 with its address and port. Edit opens an on-screen keypad; saving writes the value to the CP4 and reconnects. Room serial joins +1..+8 and analog +41..+48; panel serial 11..14 and analog 11..14; panel digital 71 (apply) and 72 (reconnecting). Defaults are placeholders on a 10.0.2.x scheme until the network design is settled. |
