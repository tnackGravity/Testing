# Changelog

## v0.5.0 — 2026-12-15

Owner direction of 15 Dec 2026, second round.

- **Service > Setup**: every device on AV-601 / AV-602 with its address and port, editable from
  the panel with an on-screen keypad. Saving writes to the CP4 and reconnects. Room serial joins
  +1..+8 and analog +41..+48; panel serial 11..14 and analog 11..14; panel digital 71 and 72.
  Default addresses are placeholders on a 10.0.2.x scheme.
- **PIN values set.** They are deliberately not in this repository, which is public: the CP4
  checks the PIN and the panel only sends the digits. A git-ignored `app/js/pins.local.js`
  (see `pins.local.example.js`) lets the simulator run with the real codes.
- **Cherokee volume** confirmed as one variable per room; no change.


## v0.4.0 — 2026-12-15

Owner direction of 15 Dec 2026.

- **Shades removed completely.** No control, no disabled programming held in reserve, no
  reserved joins, and the open question is struck from the review set.
- **Service tab**, visible only after unlocking with the AV service PIN, with four pages:
  - *Devices* — online state for every device on AV-601 / AV-602, grouped by room plus the
    shared gear, with a fault marker in the tab row. Room joins +81..+88, panel joins 61..65.
  - *Signal* — which wall plates have a source connected, and what each projector is showing.
  - *Wireless mics* — the in-use and transmitter-detected controls, moved here from System.
  - *Projectors* — connection, power, picture and light source hours. Room analog +31.
- The System page keeps the day-to-day settings and now points at the Service tab instead of
  holding the wireless microphone setup itself.
- Demo toolbar gained a device fault switch so the service pages can be seen in a fault state.


## v0.3.0 — 2026-12-15

Carries out the comments on submittal 274100, returned *Approved as Marked* by Braidline
Project Group on 17 Nov 2026. `docs/SUBMITTAL_RESPONSES.md` answers each comment.

- Microphone channels renamed: each room's access point is labelled with the room name and
  holds WLMIC1–4; wall plate inputs stay Front / Side XLR 1–2. The mixer is grouped by source
  rather than listed flat.
- Wireless channels can be switched out of use and back, so transmitters can be added,
  replaced or re-synced. Service page shows a transmitter-detected indicator per channel.
  Channels that are off are hidden from the mixer and stay muted.
  New room joins +61..+64 (in use) and +71..+74 (detected).
- Automatic shutdown steps in 10 minute increments between 10 and 120, with **Never** one step
  below the minimum. At Never the empty-room warning never appears. Analog join 5 carries 0.
- Two PINs: one for KY Parks staff, one for the AVC / servicer. Both open the room; the
  service PIN also opens the service settings. New joins D27 (service level) and D28 (leave).
- Three backup toggles, one per room, replacing the single rack switch. New room join +9.
- Cherokee ENC-C1 renamed from "Floor Box" to "Side Wall Plate": the floor box was removed and
  a wall box used per Addendum.
- Shade removal confirmed — roller shades are manual. A/E still to advise whether disabled
  shade programming should remain for future use.

Still open: lighting zones (coordinate with EC/LD), brand colours and logo (coordinate with
Parks and Architect), PIN values, wall plate engraving text.


## v0.2.0 — 2026-11-15

- Removed shade control: the Shades tab, the Shades card on the Conference page, and room joins +41 to +43 (now unused)
- Spec 3.2.b.2 (shades adjustable from the panel) is recorded as not provided in `docs/SPEC_TRACE.md`

## v0.1.0 — 2026-11-13

First UCI revision for review.

- Lock, Start, Presentation (Preset 1), Conference (Preset 2) and Manual / Advanced pages
- Advanced tabs: Video, Audio Mixer, Lighting, Shades, Displays, Room Layout, System
- Persistent room volume, quick levels, mutes and Shut down
- Warm-up, cool-down, vacancy warning and confirmation overlays
- Three-room divide / combine with four layouts; panels in a group mirror each other
- Simulated CP4 for browser demo, including backup switch and vacancy shutdown
- Join map generated from `app/js/config.js`
- GitHub Pages workflow for the demo

Not yet done: CP4 program; hardware test of the `.ch5z` build; official brand colours and logo.
