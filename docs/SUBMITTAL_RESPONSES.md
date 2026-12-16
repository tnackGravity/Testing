# Submittal 274100 — Response to review comments

Submittal: *A-V Programming UI Storyboard Room Control*, spec section 274100
Reviewed: **Approved as Marked**, Braidline Project Group, 17 Nov 2026 (N. Gxxx)
Comments by: Sam Young (AV design) and BPG
Carried out in: **UCI v0.3.0**

Submittal page numbers below are the pages of the returned PDF; review pages are the
"Page n of 25" numbers printed in the footer of the storyboard itself.

---

## BPG general notes (cover sheet)

| # | Comment | Response |
|---|---|---|
| G1 | A/V programming technician shall be present to coordinate onsite lighting systems programming same day. | Noted and accepted. Scheduling item, no interface change. Recorded here and in README so it is not lost between revisions. |
| G2 | Roller shades are manual. | Confirms the v0.2.0 removal. Shade control stays out of the AV system. Room joins +41 to +43 remain reserved and unused. |
| G3 | Review page 20 notes video floor boxes in the Cherokee Room. Floor boxes were removed and wall boxes used per Addendum. | **Changed.** ENC-C1 renamed from "Floor Box" to "Side Wall Plate". Cherokee now offers two wall plates, matching the other two rooms. Exact plate location to be confirmed against the engraving. |
| G4 | Architect/Engineer to advise if programming is to remain present but 'disabled' for future use. | **Open — awaiting A/E.** Applies to shade control. The `features.shades` flag in `app/js/config.js` and the reserved joins mean either answer is a small change. Carried on the open-questions page of the v0.3.0 review set. |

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
| 4 | PIN lockout | There should likely be 2 PINs: 1 for the AVC / servicer, and 1 that KY Parks designates. | **Changed.** Two PINs. Both open the room. The service PIN additionally opens the service settings on the System page, which is where the wireless microphone setup lives — that pairing is our proposal, flagged for confirmation. PIN values still to be set. |
| 5 | Microphone names | Each room's access point should be labelled to that room name, then each connected microphone channel should be WLMIC1, WLMIC2, WLMIC3, WLMIC4. Wireless mics should be able to be added / replaced or re-synced for different configurations if needed. Wall plate inputs can remain labelled XLR 1-2. | **Changed.** The mixer is grouped by source: a section per room headed with that room's access point ("Iroquois AP") holding WLMIC1–4, then a section for that room's wall plates holding Front XLR 1–2 and Side XLR 1–2. For add / replace / re-sync, each wireless channel has an in-use switch on the service page with a transmitter-detected indicator; a channel switched off is hidden from the mixer and stays muted. New room joins +61 to +64 (in use) and +71 to +74 (detected). |
| 6 | Wall plate names | Yes, should match the engraving. | Accepted. Names will be set to the engraving text once it is confirmed; see G3 for Cherokee. |
| 7 | Colours and logo | Coordinate with Parks and Architect for all branding values, logos and approved colours. | **Still open.** Palette unchanged for now; it is an interpretation, not sampled brand values. All of it is in `app/css/tokens.css`, so a brand sheet is a one-file change. |

---

## Spec deviations on record

| Spec | Requirement | Status |
|---|---|---|
| 2.0.B, 3.2.A.b.2 | Shade control from the touch panel | Not provided. Roller shades are manual per BPG. A/E to advise on leaving disabled programming in place. |
| 3.2.A.d | One manual backup switch at the rack | Three switches, one per room, per the review. |
