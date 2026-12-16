# Jenny Wiley Conference Center — Touch Panel Interface (UCI)

Crestron HTML5 (CH5) user interface for the three-way divisible conference room at Jenny Wiley State Resort Park: Iroquois (106), Shawnee (107) and Cherokee (108).

- **Target:** 3 × Crestron TSW-770 (1280 × 800), one per room, controlled by one CP4
- **Status:** v0.5.0 — fifth UCI revision, for review. Submittal 274100 was returned *Approved as Marked* by Braidline Project Group on 17 Nov 2026; v0.3.0 carried out those comments; v0.4.0 and v0.5.0 carry out the owner's follow-up direction of 15 Dec 2026. The CP4 program has not been written yet.
- **Basis:** Section 274100 (April 2026), especially 3.2 Programming; drawings AV-301, AV-302, AV-601, AV-602 (project 002283)

## Try the demo

The interface runs in any browser with a built-in simulated CP4, so every button does what the finished system will do.

**Locally** — open `app/index.html` directly, or:

```
npm start
```

**On GitHub Pages** — push to `main`; the included workflow publishes the `app/` folder. One-time setup: repo Settings → Pages → Source → *GitHub Actions*.

The grey bar above the panel belongs to the demo only and never appears on a real panel. It lets you:

| Control | What it does |
|---|---|
| Panel in: Iroquois / Shawnee / Cherokee | Stand at a different room's panel |
| Backup switch | Flip the manual backup toggle (TOG-0x) |
| Simulate empty room | Jump straight to the vacancy shutdown warning |
| PIN 1234 | The demo lockout PIN |

Add `?room=B` to the URL to start at the Shawnee panel. Demo warm-up and cool-down are shortened to 10 s and 12 s.

## What is in this revision

| Screen | Purpose |
|---|---|
| PIN lock | Optional lockout shown when the system is off |
| Start | Two preset choices plus Manual controls, with a map of the current room layout |
| Presentation (Preset 1) | Pick a wall plate to show, blank the screen, light scenes, display status |
| Conference (Preset 2) | Pick an audio source, light scenes |
| Video | Any source in the group to any projector in the group |
| Audio Mixer | Program source, audio-follows-video, eight mic channels per room |
| Lighting | Scenes per room, level presets per zone |
| Displays | Projector power, screen up/down, picture blank |
| Room Layout | Divide or combine: all divided, Iroquois+Shawnee, Shawnee+Cherokee, all combined |
| System | Vacancy timeout, PIN lock on/off, status |
| Service | Behind the AV service PIN: device status, signal checks, wireless microphone setup, projector hours, and device addresses |

Room volume, Low/Med/High, speaker mute, mic mute and Shut down stay on screen for the whole session. Warm-up, cool-down, vacancy warning and confirmations appear as overlays.

`docs/SPEC_TRACE.md` maps every line of spec section 3.2 to where it lives in the interface.

`docs/JennyWiley_UCI_v0.2_Review.pdf` is the page-by-page review set: every screen on its own
page with a notes area, for the customer to print and mark up. Regenerate it with the scripts in
`tools/review/`.

## Repository layout

```
app/                    The interface. This folder is what gets archived to .ch5z
  index.html
  css/tokens.css        Colours, fonts, sizes — the only place to change the look
  css/app.css
  js/config.js          Rooms, devices and the join map (single source of truth)
  js/bridge.js          Talks to the CP4 on a panel, or to the simulator in a browser
  js/sim.js             Simulated CP4 — also the behavioural reference for the real program
  js/app.js             Screens and controls
  vendor/               CrComLib is copied here at build time (not committed)
docs/
  JOIN_MAP.md           Generated from config.js — npm run joinmap
  SPEC_TRACE.md         Spec 3.2 requirement → screen
  SUBMITTAL_RESPONSES.md  Every review comment and what was done about it
  JennyWiley_UCI_*_Review.pdf  Page-by-page review sets
tools/                  Join map generator, CrComLib copy script
.github/workflows/      GitHub Pages demo
```

No framework and no build step: what is in `app/` is what the panel runs.

## Loading onto a panel

Not needed for review; for when a revision is ready to try on hardware.

```
npm install
npm run archive                      # copies CrComLib into app/vendor, writes dist/jw-conference-uci.ch5z
PANEL_HOST=<panel ip> npm run deploy
```

On a panel the interface detects CrComLib, skips the simulator, and uses the joins in `docs/JOIN_MAP.md`. Until the CP4 program exists, a panel will sit on the Start page with no feedback.

The `archive` and `deploy` scripts use Crestron's `ch5-cli`. They were written from the documented command form and have **not** been run against hardware from this repo yet — check them on first use.

## How the three panels work together

Every panel runs the same project with the same join numbers.

- **Panel joins (1–99)** — presets, volume, shutdown, lock, layout. The CP4 applies them to whichever group that panel's room is currently in.
- **Room joins (100s / 200s / 300s)** — projector, screen, lights, mics for Iroquois / Shawnee / Cherokee.

The CP4 tells each panel which rooms are in its group. The panel then shows controls for exactly those rooms, so panels in a combined group mirror each other.

## Settled by the submittal review

Returned *Approved as Marked*, 17 Nov 2026. `docs/SUBMITTAL_RESPONSES.md` lists every comment and what was done. In short:

1. **Shades.** Removed completely (owner, 15 Dec 2026). Roller shades are manual. No shade control, no disabled programming, no reserved joins. Closed.
2. **Backup switch.** Three toggles, one per room (TOG-01/02/03), replacing the single rack switch in the spec wording.
3. **Combining while running.** A room joining a running group adopts that group's preset. Confirmed.
4. **One source when combined.** With the rooms combined, one source goes to all projectors. Confirmed.
5. **Microphone names.** Each room's access point is labelled with the room name; its channels are WLMIC1–4. Wall plate inputs stay labelled XLR 1–2.
6. **Wireless microphones** can be taken out of use and brought back, so transmitters can be added, replaced or re-synced. Service page, behind the service PIN.
7. **Automatic shutdown** steps in 10 minute increments and can be set to Never. At Never, the empty-room warning does not appear.
8. **PINs.** Two levels, and the values are set. The day-to-day PIN opens the room and the everyday pages. The AV service PIN opens the room *and* the Service tab — device status, signal checks, wireless microphone setup, projector hours and device setup.

   **The real PIN values are not in this repository, which is public.** The CP4 program checks the PIN: the panel sends the digits on serial join 1 and never holds the codes. For a demo with the real codes, copy `app/js/pins.local.js.example` to `app/js/pins.local.js` (git-ignored) and put them there. Without it the simulator uses 1234 and 9876.
9. **Cherokee volume.** One variable controls that room's volume; its two amplifier zones (C1, C2) follow it together. Confirmed 15 Dec 2026.
10. **Device addresses.** Service > Setup lets a technician change the address and port the CP4 uses for any device, from the panel, with an on-screen keypad.
9. **Cherokee sources.** The floor box was removed by Addendum and a wall box used instead, so ENC-C1 is now "Side Wall Plate".

## Still open

1. **Lighting zones.** Two zones per room are still placeholders (Front Row, Task Lighting) with four scenes. To be coordinated with the EC / lighting designer. BPG requires the A/V programming technician on site the same day as lighting system programming.
2. **Colours and logo.** The palette is an interpretation of the Kentucky State Parks look, not sampled brand values, and no Parks logo is used. To be coordinated with Parks and the Architect. Everything lives in `app/css/tokens.css`.
3. **Wall plate engraving.** Source names should match the engraving on the plates; final text to be confirmed.
4. **Device list and addressing.** The default addresses and ports on the Setup page are placeholders on a 10.0.2.x scheme. The real addressing scheme, and which devices can report status at all, need confirming against the final device list and the network design.

## Revision workflow

Each UCI revision is a tagged commit (`v0.1.0`, `v0.2.0`, …) with an entry in `CHANGELOG.md`. Join numbers are frozen once the CP4 program starts; until then, change `config.js` and run `npm run joinmap`.
