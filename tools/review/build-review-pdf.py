#!/usr/bin/env python3
"""
Builds the page-by-page UCI review PDF for customer markup.
One screen per page, printable on letter paper, with a notes area on each page.
"""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas

SHOTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs',
                   'JennyWiley_UCI_v0.5_Review.pdf')

REV = 'UCI v0.5.0'
DATE = 'December 15, 2026'
PROJECT = 'Jenny Wiley Conference Center'
SUB = 'Touch Panel Interface Review'
DEMO = 'https://claude.ai/artifact/1Lgdzbas5V4si9KfnBo4o7'
REPO = 'github.com/tnackGravity/Testing'

W, H = letter
M = 42.0                      # page margin
CW = W - 2 * M                # content width

INK = (0.09, 0.13, 0.11)
MUTED = (0.42, 0.46, 0.43)
RULE = (0.80, 0.82, 0.80)
GOLD = (0.78, 0.60, 0.15)
GREEN = (0.10, 0.27, 0.18)
BOXBG = (0.97, 0.97, 0.955)

# Changes made in answer to the returned submittal. (source, comment, what was done)
CHANGES = [
    ('Owner, 15 Dec', 'PIN values: one for the AVC, one for Parks.',
     'Set. The codes are deliberately not written into the project repository, which is public. '
     'The processor checks the PIN; the panel only sends the digits and never holds a code. A '
     'local file that is kept out of the repository lets the simulator run with the real codes '
     'for a demo.'),
    ('Owner, 15 Dec', 'Under the service section, a setup page for the technician to update IP '
     'addresses and connection details for the other devices.',
     'Added as the fifth service page. Every device on AV-601 and AV-602 with its address and '
     'port; Edit opens an on-screen keypad. Saving writes the value to the processor and '
     'reconnects. Pages 19 and 20.'),
    ('Owner, 15 Dec', 'Cherokee volume: one variable should control that room\'s volume.',
     'Confirmed, no change. One volume per room, and Cherokee\'s two amplifier zones follow it '
     'together.'),
    ('Owner, 15 Dec', 'Shades are removed completely.',
     'Closed in v0.4.0. No shade control, no programming left in place but disabled, and no '
     'reserved joins.'),
    ('Carried from v0.4.0', 'Two PIN levels with troubleshooting pages behind the AV PIN.',
     'The day-to-day PIN opens the room and the everyday pages, and nothing changes for staff. '
     'The AV service PIN opens a Service tab that does not exist at the other level: Devices, '
     'Signal, Wireless mics, Projectors and now Setup. Pages 15 to 20.'),
]

# Still open, with space for an answer. (title, body)
OPEN = [
    ('Lighting zones and scenes',
     'Two zones per room are still placeholders, "Front Row" and "Task Lighting", with four '
     'scenes. Coordinate with the EC / lighting designer: real zone names, how many, and the '
     'nLight scene numbers. Our programming technician will be on site the day lighting is '
     'programmed, per the review.'),
    ('Brand colours and logo',
     'The palette is an interpretation of the Kentucky State Parks look, not sampled brand '
     'values, and no Parks logo is used. Coordinate with Parks and the Architect. All of it is '
     'in one file, so a brand sheet is a quick change.'),
    ('Addressing scheme',
     'The addresses on the Setup page are placeholders on a 10.0.2.x scheme, with ports to '
     'suit each kind of device. Send the real addressing and VLAN plan and they will be set to '
     'match before the processor is programmed.'),
    ('Which devices report their status',
     'The Devices page lists everything on AV-601 and AV-602. How much each one can really '
     'report depends on the final device list and how each is connected. Tell us now if any '
     'device must be monitored.'),
    ('What else belongs behind the service PIN',
     'The Service tab holds device status, signal checks, wireless microphone setup, projector '
     'hours and device setup. Tell us anything else that should sit there rather than on the '
     'everyday pages, or anything there that staff should be able to reach.'),
    ('Wall plate engraving',
     'Source names should match what is engraved on the plates. Send the engraving schedule and '
     'the names will be set to match, Cherokee included.'),
]

# (image, section, title, when, what, notes)
SCREENS = [
    ('lock', 'Starting up', 'PIN lock',
     'Shown when the system is off, if the PIN lockout is turned on.',
     'Two PINs open the room: a day-to-day one for Parks staff and one for the AVC. The AV PIN '
     'also brings up the Service tab. Either way the room starts the same, and the panel shows '
     'nothing different until the AV PIN is used.',
     'The codes are set and held in the processor, not in the panel or the project files. The '
     'published demo uses 1234 and 9876 instead.'),
    ('start', 'Starting up', 'Start page - one room',
     'First screen when the system is off and the room is on its own.',
     'The two presets from the specification, plus a way into the manual controls. The panel on '
     'the right shows which rooms are combined right now and which room this panel is in.',
     ''),
    ('warm', 'Starting up', 'Starting up',
     'Covers the screen while the projector warms up.',
     'Counts down so nobody taps the screen repeatedly wondering whether it worked. Demo shows '
     '10 seconds; the real time comes from the projector.',
     ''),
    ('av', 'Preset 1', 'Audio-Video Conference - one room',
     'After starting Preset 1.',
     'Everything a presenter needs on one screen: pick which wall plate to show, blank the '
     'screen, change the lights. The green dot shows where a laptop is actually plugged in. '
     'Projector and screen status is on the right.',
     ''),
    ('conf', 'Preset 2', 'Audio Only Conference - one room',
     'After starting Preset 2.',
     'Same shape as Preset 1, but the projector stays off and the sources are the 3.5 mm audio '
     'jacks. Wired microphones come up on the XLR plates and appear in the mixer.',
     'Shade control is out: roller shades are manual. Pending the A/E answer on whether to leave '
     'disabled programming in place.'),
    ('video', 'Manual controls', 'Video routing - one room',
     'Advanced tab, during a session.',
     'Any source to the projector, one column per projector in the group. The dot shows which '
     'plates have something plugged in.',
     ''),
    ('audio', 'Manual controls', 'Audio mixer - one room',
     'Advanced tab, during a session.',
     'Rebuilt around the review comment. Channels are grouped by where they come from: the '
     'room\'s wireless access point holding WLMIC1 to WLMIC4, then that room\'s wall plates '
     'holding the XLR inputs. Levels return to their defaults the next time a preset is '
     'recalled, as the specification requires.',
     'Access point labelled with the room name, channels WLMIC1-4, wall plate inputs left as '
     'XLR 1-2, per the review.'),
    ('lighting', 'Manual controls', 'Lighting - one room',
     'Advanced tab, during a session.',
     'Room scenes on top, then each zone with preset levels and fine adjustment. The blue banner '
     'appears whenever the wall switches are disabled, so staff are not left wondering why the '
     'switch does nothing.',
     'Zones are still placeholders pending the EC / lighting designer.'),
    ('displays', 'Manual controls', 'Projectors and screens',
     'Advanced tab, during a session.',
     'Direct control of projector power, screen up and down, and picture blank, for when someone '
     'wants to override the automatic behavior.',
     ''),
    ('layout', 'Manual controls', 'Room layout',
     'Advanced tab, during a session.',
     'The four ways the two partitions can be set. A solid line is a closed wall; a dashed line '
     'is an open one. Whichever is chosen here changes how all three panels behave.',
     ''),
    ('layout-confirm', 'Manual controls', 'Room layout - confirmation',
     'After tapping a different layout.',
     'Changing the layout affects other rooms and other panels, so it asks first and reminds '
     'staff to check the partitions. A room joining a group that is already running adopts that '
     'group\'s preset, as confirmed in the review.',
     ''),
    ('system', 'Manual controls', 'System',
     'Advanced tab, during a session. This is what the day-to-day PIN sees.',
     'Automatic shutdown steps in tens of minutes, and one step below the minimum is Never, '
     'which switches the feature off along with its warning. Each room\'s backup toggle is '
     'reported in the middle column. The third column points at the Service tab, which is not '
     'there until someone unlocks with the AV service PIN.',
     'Confirm 10 to 120 minutes is the right range for automatic shutdown.'),
    ('svc-devices', 'AV service', 'Service - Devices',
     'Only after unlocking with the AV service PIN. A Service tab appears in the list on the '
     'left; it is not there at the day-to-day level.',
     'Every device on AV-601 and AV-602, grouped by room with the shared gear alongside, each '
     'reading online or offline. The marker beside the page tabs appears whenever anything is '
     'down, so a fault is visible from any of the four service pages. Shown here with two '
     'devices offline; normally every row reads Online.',
     'Tell us if any device is missing from this list, or if any of them must be monitored.'),
    ('svc-signal', 'AV service', 'Service - Signal',
     'Service tab, second page.',
     'The two questions behind "why is nothing on the screen": which wall plates have something '
     'plugged in, and what each projector is being sent. Both update live, so a technician can '
     'plug a laptop in and watch the row change.',
     ''),
    ('svc-mics', 'AV service', 'Service - Wireless mics',
     'Service tab, third page.',
     'The wireless channel setup, moved here from the System page. Switch a channel off when '
     'its transmitter is removed and on again once a replacement is synced at the access point. '
     'A channel that is off is hidden from the mixer and stays muted, so a room running two '
     'transmitters shows two faders rather than four.',
     'This is the "added, replaced or re-synced" item from the last review, now behind the AV '
     'PIN rather than on the System page.'),
    ('svc-projectors', 'AV service', 'Service - Projectors',
     'Service tab, fourth page.',
     'Connection, power, picture and light source hours for each projector. Hours are for '
     'planning a lamp or light source replacement before it fails during an event. Shown here '
     'with the Cherokee projector offline.',
     ''),
    ('svc-setup', 'AV service', 'Service - Setup',
     'Service tab, fifth page.',
     'Every device on AV-601 and AV-602 with the address and port the processor uses to reach '
     'it, grouped by room with the shared gear alongside. The page scrolls; Cherokee and the '
     'shared devices are below the fold. Changing an address here saves it to the processor and '
     'reconnects - it does not change the setting inside the device itself.',
     'Addresses shown are placeholders on a 10.0.2.x scheme. Send the real addressing plan and '
     'they will be set to match.'),
    ('svc-setup-edit', 'AV service', 'Service - Setup, editing an address',
     'After tapping Edit on any row.',
     'Address and port, with a keypad sized for fingers rather than a mouse. Tap either field to '
     'type into it. Save stays greyed out until the address is a valid one, so a half-typed '
     'address cannot be written to the processor by accident.',
     ''),
    ('manual', 'Manual controls', 'Manual controls entry',
     'After choosing "Manual controls" on the start page.',
     'Starts the audio path without touching lights, projector or screen, and opens straight '
     'into the tabs. For staff setting a room up by hand.',
     ''),
    ('occ', 'Shutting down', 'Empty room warning',
     'After the room has been vacant for the set time.',
     'Warns before shutting down so a quiet meeting is not cut off. One tap keeps the system on. '
     'When automatic shutdown is set to Never this screen never appears, per the review comment.',
     ''),
    ('shutdown-confirm', 'Shutting down', 'Shutdown confirmation',
     'After tapping Shut down.',
     'Lists what is about to happen, so nobody shuts down a room mid-meeting by accident.',
     ''),
    ('cool', 'Shutting down', 'Shutting down',
     'While the projector cools.',
     'Counts down through the cool-down. Afterwards the panel returns to the PIN lock, if it is '
     'in use.',
     ''),
    ('start-all', 'Combined rooms', 'Start page - all three combined',
     'System off, partitions open.',
     'The same start page, but the header and the map now show all three rooms. Any of the three '
     'panels starts the whole space.',
     ''),
    ('av-all', 'Combined rooms', 'Audio-Video Conference - all three combined',
     'Preset 1 with the rooms combined.',
     'Six wall plates are offered, labelled by room, and one choice goes to all three '
     'projectors, as confirmed in the review. The right side lists every display in the group.',
     ''),
    ('video-all', 'Combined rooms', 'Video routing - all three combined',
     'Advanced tab with the rooms combined.',
     'For the case where the rooms are combined but each projector should show something '
     'different. Cherokee now lists two wall plates; the floor box is gone.',
     ''),
    ('audio-all', 'Combined rooms', 'Audio mixer - all three combined',
     'Advanced tab with the rooms combined.',
     'Six sections across: an access point and a wall plate group for each room. The strip area '
     'scrolls sideways. Grouping by access point also makes it obvious which room a channel '
     'belongs to, which the flat list did not.',
     'Any wireless channel switched off on the service page drops out here, so in practice this '
     'is usually shorter than the full 24.'),
    ('lighting-all', 'Combined rooms', 'Lighting - all three combined',
     'Advanced tab with the rooms combined.',
     'One column per room, so lights can still be set room by room while the space is combined.',
     ''),
    ('displays-all', 'Combined rooms', 'Projectors and screens - all three combined',
     'Advanced tab with the rooms combined.',
     'All three projectors and screens on one page.',
     ''),
]


def set_fill(c, rgb):
    c.setFillColorRGB(*rgb)


def set_stroke(c, rgb):
    c.setStrokeColorRGB(*rgb)


def header(c, page_no, total, section=None):
    """Running header and footer on every interior page."""
    y = H - M
    set_fill(c, GREEN)
    c.setFont('Times-Bold', 11)
    c.drawString(M, y - 8, 'Jenny Wiley')
    c.setFont('Helvetica', 7.5)
    set_fill(c, MUTED)
    c.drawString(M + 63, y - 8, 'CONFERENCE CENTER')
    c.setFont('Helvetica', 8)
    right = '%s   |   %s' % (SUB, REV)
    c.drawRightString(W - M, y - 8, right)
    set_stroke(c, RULE)
    c.setLineWidth(0.6)
    c.line(M, y - 16, W - M, y - 16)
    # footer
    set_fill(c, MUTED)
    c.setFont('Helvetica', 7.5)
    c.drawString(M, M - 14, '%s  -  %s' % (PROJECT, DATE))
    c.drawRightString(W - M, M - 14, 'Page %d of %d' % (page_no, total))
    if section:
        c.setFont('Helvetica', 7.5)
        c.drawCentredString(W / 2, M - 14, section)


def wrap(text, font, size, width):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines, cur = [], ''
    for wd in words:
        trial = (cur + ' ' + wd).strip()
        if pdfmetrics.stringWidth(trial, font, size) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def para(c, text, x, y, width, font='Helvetica', size=9.2, leading=12.2, rgb=INK):
    set_fill(c, rgb)
    c.setFont(font, size)
    for line in wrap(text, font, size, width):
        c.drawString(x, y, line)
        y -= leading
    return y


def checkbox(c, x, y, label, size=9):
    set_stroke(c, (0.35, 0.38, 0.36))
    c.setLineWidth(0.9)
    c.rect(x, y - 1, size, size, stroke=1, fill=0)
    set_fill(c, INK)
    c.setFont('Helvetica', 8.6)
    c.drawString(x + size + 5, y + 1.2, label)
    return x + size + 9 + c.stringWidth(label, 'Helvetica', 8.6)


def cover(c, total, first_screen, first_open):
    # top band
    set_fill(c, GREEN)
    c.rect(0, H - 196, W, 196, stroke=0, fill=1)
    # ridge motif
    set_fill(c, (0.08, 0.21, 0.14))
    p = c.beginPath()
    p.moveTo(0, H - 196)
    pts = [(0, 52), (70, 30), (130, 44), (210, 16), (270, 40), (350, 10), (420, 38), (500, 18),
           (560, 44), (612, 26)]
    p.moveTo(0, H - 196)
    for px, py in pts:
        p.lineTo(px, H - 196 + py)
    p.lineTo(W, H - 196)
    p.close()
    c.drawPath(p, stroke=0, fill=1)

    set_fill(c, GOLD)
    c.setFont('Helvetica-Bold', 8.5)
    c.drawString(M, H - 62, 'F O R   R E V I E W')
    c.setFillColorRGB(1, 1, 1)
    c.setFont('Times-Bold', 27)
    c.drawString(M, H - 92, PROJECT)
    c.setFont('Times-Roman', 19)
    c.drawString(M, H - 117, 'Touch Panel Interface')
    c.setFont('Helvetica', 10)
    set_fill(c, (0.72, 0.78, 0.72))
    c.drawString(M, H - 142, '%s   -   %s' % (REV, DATE))

    y = H - 232
    set_fill(c, INK)
    c.setFont('Helvetica-Bold', 12)
    c.drawString(M, y, 'How to use this document')
    y -= 18
    y = para(c, 'Submittal 274100 came back Approved as Marked on 17 November 2026, and v0.3.0 carried out '
                'those comments. This revision carries out the direction of 15 December: shades removed '
                'completely, and a separate AV service level with its own troubleshooting pages. The next '
                'page lists what changed and where to look; after that every screen is on its own page, in '
                'the order a user meets it.', M, y, CW, size=9.6, leading=13)
    y -= 6
    for t in ['Circle anything on the screenshot that should change, and write the change in the notes '
              'area below it.',
              'Tick "Looks right" if a page needs no change, so we know it was reviewed.',
              'Wording matters more than layout at this stage. The words on the buttons are what guests '
              'and staff will read.',
              'The last page lists what is still open, mostly items for other trades, with room to '
              'answer.']:
        set_fill(c, GOLD)
        c.setFont('Helvetica-Bold', 9.6)
        c.drawString(M + 4, y, '-')
        y = para(c, t, M + 14, y, CW - 14, size=9.6, leading=13)
        y -= 2

    # boxes
    y -= 10
    box_h = 86
    bw = (CW - 14) / 2
    for i, (title, body) in enumerate([
        ('Try it yourself', 'A working demo runs in any web browser, with a simulated control system '
         'behind it, so every button does what the finished system will do. Rotate a phone sideways.'),
        ('Where the files live', 'The interface and its documentation, including the join map and a '
         'line-by-line trace of specification section 3.2, are in the project repository.')
    ]):
        x = M + i * (bw + 14)
        set_fill(c, BOXBG)
        set_stroke(c, RULE)
        c.setLineWidth(0.7)
        c.rect(x, y - box_h, bw, box_h, stroke=1, fill=1)
        set_fill(c, GREEN)
        c.setFont('Helvetica-Bold', 9.5)
        c.drawString(x + 12, y - 18, title)
        para(c, body, x + 12, y - 32, bw - 24, size=8.4, leading=11, rgb=(0.3, 0.33, 0.31))
        set_fill(c, (0.25, 0.35, 0.45))
        c.setFont('Helvetica', 7.6)
        c.drawString(x + 12, y - box_h + 12, DEMO if i == 0 else REPO)
    y -= box_h + 24

    # contents
    set_fill(c, INK)
    c.setFont('Helvetica-Bold', 12)
    c.drawString(M, y, 'Contents')
    y -= 16
    set_stroke(c, RULE)
    c.line(M, y + 6, W - M, y + 6)

    # build rows, then flow them into two columns
    rows, last = [], None
    rows.append(('h', 'REVIEW RESPONSE', ''))
    rows.append(('i', 'What changed in this revision', str(2)))
    for i, s in enumerate(SCREENS):
        if s[1] != last:
            last = s[1]
            rows.append(('h', last.upper(), ''))
        rows.append(('i', s[2], str(first_screen + i)))
    rows.append(('h', 'ANSWERS NEEDED', ''))
    rows.append(('i', 'Still open', str(first_open)))

    half = (len(rows) + 1) // 2
    if rows[half - 1][0] == 'h':      # never end a column on a heading
        half -= 1
    colw = (CW - 26) / 2
    for col, chunk in enumerate((rows[:half], rows[half:])):
        x = M + col * (colw + 26)
        cy = y
        for kind, label, num in chunk:
            if kind == 'h':
                cy -= 3
                set_fill(c, GOLD)
                c.setFont('Helvetica-Bold', 8)
                c.drawString(x, cy, label)
                cy -= 12
            else:
                set_fill(c, INK)
                c.setFont('Helvetica', 9)
                c.drawString(x + 14, cy, label)
                set_fill(c, MUTED)
                c.setFont('Helvetica', 8.5)
                c.drawRightString(x + colw, cy, num)
                cy -= 12.4

    set_fill(c, MUTED)
    c.setFont('Helvetica', 7.5)
    c.drawString(M, M - 14, 'Prepared by Gravity Technology Solutions')
    c.drawRightString(W - M, M - 14, 'Page 1 of %d' % total)
    c.showPage()


def screen_page(c, s, page_no, total, idx):
    img, section, title, when, what, note = s
    header(c, page_no, total, section)
    y = H - M - 34

    # title row
    set_fill(c, GOLD)
    c.setFont('Helvetica-Bold', 8)
    c.drawString(M, y, section.upper())
    y -= 17
    set_fill(c, INK)
    c.setFont('Times-Bold', 17)
    c.drawString(M, y, title)
    # screen number chip
    set_fill(c, BOXBG)
    set_stroke(c, RULE)
    c.rect(W - M - 54, y - 4, 54, 20, stroke=1, fill=1)
    set_fill(c, MUTED)
    c.setFont('Helvetica', 7.2)
    c.drawCentredString(W - M - 27, y + 6.5, 'SCREEN %d of %d' % (idx, len(SCREENS)))
    y -= 16

    set_fill(c, MUTED)
    c.setFont('Helvetica-Oblique', 8.8)
    c.drawString(M, y, when)
    y -= 15
    y = para(c, what, M, y, CW, size=9.2, leading=12.2)

    if note:
        y -= 7
        nh = 13 + 11.6 * len(wrap(note, 'Helvetica', 8.6, CW - 76))
        set_fill(c, (0.99, 0.965, 0.90))
        set_stroke(c, (0.88, 0.80, 0.55))
        c.setLineWidth(0.7)
        c.rect(M, y - nh + 10, CW, nh, stroke=1, fill=1)
        set_fill(c, (0.55, 0.42, 0.08))
        c.setFont('Helvetica-Bold', 7.6)
        c.drawString(M + 10, y - 1, 'TO CONFIRM')
        para(c, note, M + 66, y - 1, CW - 76, size=8.6, leading=11.6, rgb=(0.35, 0.29, 0.10))
        y -= nh + 4

    # screenshot
    iw = CW
    ih = iw * 800.0 / 1280.0
    y -= ih + 6
    set_stroke(c, (0.55, 0.58, 0.55))
    c.setLineWidth(0.8)
    c.drawImage(ImageReader(os.path.join(SHOTS, img + '.png')), M, y, iw, ih,
                preserveAspectRatio=False, mask=None)
    c.rect(M, y, iw, ih, stroke=1, fill=0)

    # notes area
    y -= 12
    bottom = M + 6
    set_fill(c, (0.995, 0.995, 0.99))
    set_stroke(c, (0.62, 0.65, 0.62))
    c.setLineWidth(0.9)
    c.rect(M, bottom, CW, y - bottom, stroke=1, fill=1)

    ty = y - 15
    set_fill(c, GREEN)
    c.setFont('Helvetica-Bold', 8.4)
    c.drawString(M + 10, ty, 'NOTES AND CHANGES')
    x = M + 150
    x = checkbox(c, x, ty - 1, 'Looks right')
    checkbox(c, x + 16, ty - 1, 'Change requested')

    # ruled lines
    set_stroke(c, RULE)
    c.setLineWidth(0.5)
    ly = ty - 20
    while ly > bottom + 12:
        c.line(M + 10, ly, W - M - 10, ly)
        ly -= 17
    c.showPage()


QBLOCK_GAP = 9


def qblock_h(body, title_lines=1):
    return 18 + 12 * title_lines + 12 * len(wrap(body, 'Helvetica', 9, CW - 96)) + 12


def flow_pages(c, items, page_title, intro, eyebrow, first_page, total, answer_line,
               tail_box, count_only=False):
    """Lays out a list of (title, body) blocks, breaking to a new page as needed.
    Returns the number of pages used."""
    page_no = first_page
    pages = 1
    bottom = M + 24
    y = [None]

    def block_h(title, body):
        tl = len(wrap(title, 'Helvetica-Bold', 9.6, CW - 30))
        return qblock_h(body, tl) + (10 if answer_line else 0)

    def new_page(first):
        if not count_only:
            header(c, page_no, total, page_title)
        y[0] = H - M - 34
        if not count_only:
            set_fill(c, GOLD)
            c.setFont('Helvetica-Bold', 8)
            c.drawString(M, y[0], eyebrow if first else (page_title.upper() + ', CONTINUED'))
        y[0] -= 18
        if first:
            if not count_only:
                set_fill(c, INK)
                c.setFont('Times-Bold', 17)
                c.drawString(M, y[0], page_title)
            y[0] -= 18
            if count_only:
                y[0] -= 12.2 * len(wrap(intro, 'Helvetica', 9.2, CW))
            else:
                y[0] = para(c, intro, M, y[0], CW, size=9.2, leading=12.2, rgb=MUTED)
        y[0] -= 12

    new_page(True)
    for i, (title, body) in enumerate(items):
        bh = block_h(title, body)
        if y[0] - bh < bottom:
            if not count_only:
                c.showPage()
            page_no += 1
            pages += 1
            new_page(False)
        if not count_only:
            set_stroke(c, RULE)
            c.setLineWidth(0.7)
            set_fill(c, (0.995, 0.995, 0.99))
            c.rect(M, y[0] - bh, CW, bh, stroke=1, fill=1)
            set_fill(c, GREEN)
            c.setFont('Helvetica-Bold', 9.6)
            ty = y[0] - 16
            for ln in wrap(title, 'Helvetica-Bold', 9.6, CW - 30):
                c.drawString(M + 12, ty, ln)
                ty -= 12
            yy = ty - 2
            set_fill(c, (0.3, 0.33, 0.31))
            c.setFont('Helvetica', 9)
            for ln in wrap(body, 'Helvetica', 9, CW - 96):
                c.drawString(M + 26, yy, ln)
                yy -= 12
            if answer_line:
                set_fill(c, MUTED)
                c.setFont('Helvetica-Bold', 7.4)
                c.drawString(M + 26, yy - 7, 'ANSWER')
                set_stroke(c, (0.72, 0.74, 0.72))
                c.setLineWidth(0.5)
                c.line(M + 68, yy - 8, W - M - 14, yy - 8)
        y[0] -= bh + QBLOCK_GAP

    note_y = max(y[0] - 4, M + 8)
    if tail_box and y[0] - bottom > 90:
        if not count_only:
            top = y[0]
            floor = bottom + 16
            set_fill(c, (0.995, 0.995, 0.99))
            set_stroke(c, (0.62, 0.65, 0.62))
            c.setLineWidth(0.9)
            c.rect(M, floor, CW, top - floor, stroke=1, fill=1)
            set_fill(c, GREEN)
            c.setFont('Helvetica-Bold', 8.4)
            c.drawString(M + 10, top - 15, 'ANYTHING ELSE')
            set_fill(c, MUTED)
            c.setFont('Helvetica-Oblique', 8.2)
            c.drawString(M + 108, top - 15,
                         'Features that are missing, wording to change, how staff expect to use the rooms')
            set_stroke(c, RULE)
            c.setLineWidth(0.5)
            ly = top - 34
            while ly > floor + 12:
                c.line(M + 10, ly, W - M - 10, ly)
                ly -= 17
        note_y = bottom - 2

    if not count_only:
        if tail_box:
            set_fill(c, MUTED)
            c.setFont('Helvetica-Oblique', 8.4)
            c.drawString(M, note_y,
                         'Return marked-up pages to Gravity Technology Solutions. '
                         'Join numbers are not final until the control program begins.')
        c.showPage()
    return pages


def changes_items():
    return [('%s - %s' % (src, comment), done) for src, comment, done in CHANGES]


def changes_pages(c, first_page, total, count_only=False):
    return flow_pages(
        c, changes_items(), 'What changed in this revision',
        'What was asked for, and what was done about it. Page numbers point at the screen in this '
        'document where the change can be seen. Everything carried out from the November '
        'submittal is unchanged from v0.3.0, and the rest of the interface is untouched.',
        'IN ANSWER TO THE DIRECTION OF 15 DECEMBER 2026',
        first_page, total, answer_line=False, tail_box=False, count_only=count_only)


def open_pages(c, first_page, total, count_only=False):
    return flow_pages(
        c, OPEN, 'Still open',
        'These need an answer from another trade or from the owner before the control program is '
        'written. None of them changes the shape of the interface; each is isolated, so answering '
        'any of them is a small edit.',
        'BEFORE THE CONTROL PROGRAM IS WRITTEN',
        first_page, total, answer_line=True, tail_box=True, count_only=count_only)


def main():
    probe = canvas.Canvas('/dev/null', pagesize=letter)
    cpages = changes_pages(probe, 2, 0, count_only=True)
    first_screen = 2 + cpages
    first_open = first_screen + len(SCREENS)
    opages = open_pages(probe, first_open, 0, count_only=True)
    total = first_open + opages - 1

    c = canvas.Canvas(OUT, pagesize=letter)
    c.setTitle('%s - Touch Panel Interface Review (%s)' % (PROJECT, REV))
    c.setAuthor('Gravity Technology Solutions')
    c.setSubject('Page-by-page UCI review for customer markup')
    cover(c, total, first_screen, first_open)
    changes_pages(c, 2, total)
    for i, sc in enumerate(SCREENS):
        screen_page(c, sc, first_screen + i, total, i + 1)
    open_pages(c, first_open, total)
    c.save()
    print('Wrote', os.path.normpath(OUT), os.path.getsize(OUT) // 1024, 'KB,', total, 'pages')


if __name__ == '__main__':
    main()
