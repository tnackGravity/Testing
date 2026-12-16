/*
 * Jenny Wiley Conference Center - UCI configuration
 * Single source of truth for rooms, devices and the CP4 join map.
 * docs/JOIN_MAP.md is generated from this file (npm run joinmap).
 *
 * Device IDs match drawings AV-601 / AV-602 (Gravity Technology Solutions, proj. 002283).
 */
(function (root) {
  'use strict';

  var CONFIG = {
    version: '0.5.0',
    site: 'Jenny Wiley',
    siteSub: 'Conference Center',
    panel: { width: 1280, height: 800, model: 'TSW-770' },

    /* Feature flags - items still to be confirmed with the owner / other trades */
    features: {
      pinLock: true,       // spec 3.2.A.f - optional, at owner's discretion
      techPage: true,      // System tab, day-to-day settings
      servicePages: true,  // Service tab (AV troubleshooting), behind the service PIN
      deviceSetup: true    // Service > Setup: edit device addresses from the panel
    },

    /* Rooms, west to east as drawn on AV-301 */
    rooms: [
      {
        id: 'A', n: 1, name: 'Iroquois', number: '106', panel: 'TP-A1', screenWall: 'west',
        display: { projector: 'PRJ-A1', decoder: 'DEC-A1', screen: 'SRN-A1' },
        ap: 'Iroquois AP',
        lightZones: ['Front Row', 'Task Lighting']
      },
      {
        id: 'B', n: 2, name: 'Shawnee', number: '107', panel: 'TP-B1', screenWall: 'north',
        display: { projector: 'PRJ-B1', decoder: 'DEC-B1', screen: 'SRN-B1' },
        ap: 'Shawnee AP',
        lightZones: ['Front Row', 'Task Lighting']
      },
      {
        id: 'C', n: 3, name: 'Cherokee', number: '108', panel: 'TP-C1', screenWall: 'east',
        display: { projector: 'PRJ-C1', decoder: 'DEC-C1', screen: 'SRN-C1' },
        ap: 'Cherokee AP',
        lightZones: ['Front Row', 'Task Lighting']
      }
    ],

    /* Devices with an online status, one set per room. Order matches room joins +81..+88.
     * IDs follow AV-601 / AV-602; x is the room letter. */
    roomDevices: [
      { k: 'enc1', id: 'ENC-x1', what: 'Wall plate encoder' },
      { k: 'enc2', id: 'ENC-x2', what: 'Wall plate encoder' },
      { k: 'dec',  id: 'DEC-x1', what: 'Projector decoder' },
      { k: 'prj',  id: 'PRJ-x1', what: 'Projector' },
      { k: 'odt',  id: 'ODT-x1', what: 'Occupancy sensor' },
      { k: 'mxw',  id: 'MXW-x1', what: 'Wireless mic access point' },
      { k: 'nio',  id: 'NIO-x1', what: 'Lighting gateway' },
      { k: 'tp',   id: 'TP-x1',  what: 'Touch panel' }
    ],

    /* Devices shared by the whole system. Order matches panel joins 61..64. */
    sharedDevices: [
      { k: 'cp4',    id: 'CP4',    what: 'Control processor' },
      { k: 'switch', id: 'SW-01',  what: 'AV network switch' },
      { k: 'dsp',    id: 'DSP-01', what: 'Audio DSP' },
      { k: 'amp',    id: 'AMP-01', what: 'Amplifier' }
    ],

    /* Default addresses and ports, by device key. The CP4 holds the live values; these are
     * what the Setup page starts from and are placeholders until the device list is final.
     * Room devices are .3x / .4x / .5x for Iroquois / Shawnee / Cherokee. */
    netDefaults: {
      shared: { cp4: ['10.0.2.10', 41794], switch: ['10.0.2.11', 161], dsp: ['10.0.2.20', 23], amp: ['10.0.2.21', 23] },
      roomOctet: { A: 30, B: 40, C: 50 },
      room: {
        enc1: [1, 41794], enc2: [2, 41794], dec: [3, 41794], prj: [4, 4352],
        odt: [5, 41794], mxw: [6, 2202], nio: [7, 23], tp: [8, 41794]
      }
    },

    /* DM-NVX-E20 wall plate encoders: HDMI + 3.5 mm line in. Index = source number on the wire. */
    sources: [
      { n: 1, id: 'ENC-A1', room: 'A', name: 'Front Wall Plate' },
      { n: 2, id: 'ENC-A2', room: 'A', name: 'Side Wall Plate' },
      { n: 3, id: 'ENC-B1', room: 'B', name: 'Front Wall Plate' },
      { n: 4, id: 'ENC-B2', room: 'B', name: 'Side Wall Plate' },
      { n: 5, id: 'ENC-C1', room: 'C', name: 'Side Wall Plate' },
      { n: 6, id: 'ENC-C2', room: 'C', name: 'Front Wall Plate' }
    ],

    /* Eight mixer channels per room: 4 x Shure MXW (wireless) + 4 x RDL DD-BN22 XLR inputs.
     * Wireless channels are WLMIC1-4 under that room's access point, per submittal review.
     * Wireless channels can be taken out of use on the service page when a transmitter is
     * removed, replaced or re-synced; wired XLR inputs are fixed. */
    mics: [
      { n: 1, name: 'WLMIC1', kind: 'wireless', wl: 1 },
      { n: 2, name: 'WLMIC2', kind: 'wireless', wl: 2 },
      { n: 3, name: 'WLMIC3', kind: 'wireless', wl: 3 },
      { n: 4, name: 'WLMIC4', kind: 'wireless', wl: 4 },
      { n: 5, name: 'Front XLR 1', kind: 'wired' },
      { n: 6, name: 'Front XLR 2', kind: 'wired' },
      { n: 7, name: 'Side XLR 1', kind: 'wired' },
      { n: 8, name: 'Side XLR 2', kind: 'wired' }
    ],

    lightScenes: [
      { n: 1, name: 'Full' },
      { n: 2, name: 'Presentation' },
      { n: 3, name: 'Dim' },
      { n: 4, name: 'Off' }
    ],
    lightSteps: [0, 25, 50, 75, 100],

    /* Vacancy shutdown: stepped in 10 minute increments, with "Never" past the maximum.
     * 0 minutes on the analog join means Never - no vacancy warning and no vacancy shutdown. */
    occStepMin: 10,
    occMinMin: 10,
    occMaxMin: 120,
    OCC_NEVER: 0,

    /* Layouts the two operable partitions allow */
    layouts: [
      { n: 1, key: 'divided', name: 'All Divided', groups: [['A'], ['B'], ['C']] },
      { n: 2, key: 'ab', name: 'Iroquois + Shawnee', groups: [['A', 'B'], ['C']] },
      { n: 3, key: 'bc', name: 'Shawnee + Cherokee', groups: [['A'], ['B', 'C']] },
      { n: 4, key: 'all', name: 'All Combined', groups: [['A', 'B', 'C']] }
    ],

    /* Analog conventions */
    LEVEL_MAX: 65535,       // all levels (volume, mic, lighting) are 0-65535
    SRC_NONE: 0,            // video / audio source "none"
    SRC_MIXED: 99,          // feedback only: displays in the group are on different sources

    /* ------------------------------------------------------------------
     * JOIN MAP
     * Every panel runs the same project and the same join numbers.
     * "panel" joins are resolved by the CP4 per panel (they follow that
     * panel's room group). "room" joins are absolute: base + offset.
     * dir: 'tx' panel -> CP4, 'fb' CP4 -> panel, 'both' same number each way.
     * ------------------------------------------------------------------ */
    joins: {
      panel: {
        d: {
          presetAV:          { j: 1,  dir: 'both', d: 'Recall Preset 1 "Audio-Video Conference" / active fb' },
          presetAudio:       { j: 2,  dir: 'both', d: 'Recall Preset 2 "Audio Only Conference" / active fb' },
          manual:            { j: 3,  dir: 'both', d: 'Start in Manual mode (no automation) / active fb' },
          shutdown:          { j: 4,  dir: 'tx',   d: 'System Shutdown (sent after on-panel confirm)' },
          systemOn:          { j: 5,  dir: 'fb',   d: 'Group system is on' },
          warming:           { j: 6,  dir: 'fb',   d: 'Startup / projector warm-up in progress' },
          cooling:           { j: 7,  dir: 'fb',   d: 'Shutdown / projector cool-down in progress' },
          lockEnabled:       { j: 8,  dir: 'both', d: 'PIN lockout feature enabled (toggle on System page)' },
          pinOk:             { j: 9,  dir: 'fb',   d: 'Pulse: PIN accepted' },
          pinBad:            { j: 10, dir: 'fb',   d: 'Pulse: PIN rejected' },
          inGroupA:          { j: 11, dir: 'fb',   d: 'Iroquois is in this panel\'s group' },
          inGroupB:          { j: 12, dir: 'fb',   d: 'Shawnee is in this panel\'s group' },
          inGroupC:          { j: 13, dir: 'fb',   d: 'Cherokee is in this panel\'s group' },
          volUp:             { j: 14, dir: 'tx',   d: 'Program volume ramp up (press and hold)' },
          volDown:           { j: 15, dir: 'tx',   d: 'Program volume ramp down (press and hold)' },
          progMute:          { j: 16, dir: 'both', d: 'Loudspeaker mute toggle / muted fb' },
          volLow:            { j: 17, dir: 'both', d: 'Quick volume: Low / fb' },
          volMed:            { j: 18, dir: 'both', d: 'Quick volume: Medium (nominal) / fb' },
          volHigh:           { j: 19, dir: 'both', d: 'Quick volume: High / fb' },
          micMuteAll:        { j: 20, dir: 'both', d: 'Mute all microphones toggle / all-muted fb' },
          audioFollowsVideo: { j: 21, dir: 'both', d: 'Audio-follows-video toggle / fb' },
          occWarning:        { j: 22, dir: 'fb',   d: 'Vacancy shutdown warning is showing' },
          occStay:           { j: 23, dir: 'tx',   d: 'Cancel vacancy shutdown ("Keep system on")' },
          wallSwitchLockout: { j: 24, dir: 'fb',   d: 'Lighting wall station (by others) is disabled' },
          locked:            { j: 25, dir: 'fb',   d: 'Panel is locked - show PIN page' },
          lockNow:           { j: 26, dir: 'tx',   d: 'Lock this panel now' },
          svcUnlocked:       { j: 27, dir: 'fb',   d: 'Unlocked with the service PIN - service settings available' },
          svcLock:           { j: 28, dir: 'tx',   d: 'Leave service level (back to staff level)' },
          layoutDivided:     { j: 31, dir: 'both', d: 'Room layout: all divided / fb' },
          layoutAB:          { j: 32, dir: 'both', d: 'Room layout: Iroquois + Shawnee / fb' },
          layoutBC:          { j: 33, dir: 'both', d: 'Room layout: Shawnee + Cherokee / fb' },
          layoutAll:         { j: 34, dir: 'both', d: 'Room layout: all combined / fb' },
          encSync1:          { j: 51, dir: 'fb',   d: 'ENC-A1 HDMI sync detected' },
          encSync2:          { j: 52, dir: 'fb',   d: 'ENC-A2 HDMI sync detected' },
          encSync3:          { j: 53, dir: 'fb',   d: 'ENC-B1 HDMI sync detected' },
          encSync4:          { j: 54, dir: 'fb',   d: 'ENC-B2 HDMI sync detected' },
          encSync5:          { j: 55, dir: 'fb',   d: 'ENC-C1 HDMI sync detected' },
          encSync6:          { j: 56, dir: 'fb',   d: 'ENC-C2 HDMI sync detected' },
          backupActive:      { j: 57, dir: 'fb',   d: 'A room in this group was started from its backup toggle switch' },
          devCp4:            { j: 61, dir: 'fb',   d: 'Shared device online: CP4 control processor' },
          devSwitch:         { j: 62, dir: 'fb',   d: 'Shared device online: AV network switch' },
          devDsp:            { j: 63, dir: 'fb',   d: 'Shared device online: audio DSP' },
          devAmp:            { j: 64, dir: 'fb',   d: 'Shared device online: amplifier' },
          anyFault:          { j: 65, dir: 'fb',   d: 'One or more devices are offline - show the fault marker' },
          setupApply:        { j: 71, dir: 'tx',   d: 'Save the edited device address and reconnect to it' },
          setupBusy:         { j: 72, dir: 'fb',   d: 'CP4 is reconnecting to a device after an address change' }
        },
        a: {
          progVolume:      { j: 1, dir: 'both', d: 'Program (loudspeaker) level 0-65535' },
          homeRoom:        { j: 2, dir: 'fb',   d: 'Which room this panel is in: 1 Iroquois, 2 Shawnee, 3 Cherokee' },
          countdownRemain: { j: 3, dir: 'fb',   d: 'Warm-up / cool-down seconds remaining' },
          countdownTotal:  { j: 4, dir: 'fb',   d: 'Warm-up / cool-down total seconds' },
          occTimeoutMin:   { j: 5, dir: 'both', d: 'Vacancy shutdown threshold in minutes, stepped by 10; 0 = Never (feature off)' },
          occWarnRemain:   { j: 6, dir: 'fb',   d: 'Seconds until vacancy shutdown' },
          audioSource:     { j: 7, dir: 'both', d: 'Program audio source 0 none, 1-6 encoder (used when not following video)' },
          videoAll:        { j: 8, dir: 'both', d: 'Route one source to every display in the group: 0 none, 1-6; fb 99 = mixed' },
          portCp4:         { j: 11, dir: 'both', d: 'Control port: CP4 control processor' },
          portSwitch:      { j: 12, dir: 'both', d: 'Control port: AV network switch' },
          portDsp:         { j: 13, dir: 'both', d: 'Control port: audio DSP' },
          portAmp:         { j: 14, dir: 'both', d: 'Control port: amplifier' }
        },
        s: {
          pinEntry:  { j: 1, dir: 'tx', d: 'PIN digits entered on the lock page' },
          groupName: { j: 2, dir: 'fb', d: 'Group name, e.g. "Iroquois + Shawnee"' },
          statusText:{ j: 3, dir: 'fb', d: 'One-line status message' },
          addrCp4:   { j: 11, dir: 'both', d: 'Address: CP4 control processor' },
          addrSwitch:{ j: 12, dir: 'both', d: 'Address: AV network switch' },
          addrDsp:   { j: 13, dir: 'both', d: 'Address: audio DSP' },
          addrAmp:   { j: 14, dir: 'both', d: 'Address: amplifier' }
        }
      },

      roomBase: { A: 100, B: 200, C: 300 },

      room: {
        d: {
          projOn:      { o: 1,  dir: 'both', d: 'Projector power on / on fb' },
          projOff:     { o: 2,  dir: 'both', d: 'Projector power off / off fb' },
          projWarming: { o: 3,  dir: 'fb',   d: 'Projector warming' },
          projCooling: { o: 4,  dir: 'fb',   d: 'Projector cooling' },
          screenDown:  { o: 5,  dir: 'both', d: 'Screen down / down fb' },
          screenUp:    { o: 6,  dir: 'both', d: 'Screen up / up fb' },
          picMute:     { o: 8,  dir: 'both', d: 'Picture mute (blank) toggle / fb' },
          backupSwitch:{ o: 9,  dir: 'fb',   d: 'This room\'s backup toggle switch (TOG-0x) is on' },
          occupied:    { o: 10, dir: 'fb',   d: 'CEN-ODT-C-POE reports occupied' },
          lightScene1: { o: 31, dir: 'both', d: 'Lighting scene: Full / fb' },
          lightScene2: { o: 32, dir: 'both', d: 'Lighting scene: Presentation (task 50%, front row off) / fb' },
          lightScene3: { o: 33, dir: 'both', d: 'Lighting scene: Dim / fb' },
          lightScene4: { o: 34, dir: 'both', d: 'Lighting scene: Off / fb' },
          micMute1:    { o: 51, dir: 'both', d: 'Mic 1 (WLMIC1) mute toggle / fb' },
          micMute2:    { o: 52, dir: 'both', d: 'Mic 2 (WLMIC2) mute toggle / fb' },
          micMute3:    { o: 53, dir: 'both', d: 'Mic 3 (WLMIC3) mute toggle / fb' },
          micMute4:    { o: 54, dir: 'both', d: 'Mic 4 (WLMIC4) mute toggle / fb' },
          micMute5:    { o: 55, dir: 'both', d: 'Mic 5 (Front XLR 1) mute toggle / fb' },
          micMute6:    { o: 56, dir: 'both', d: 'Mic 6 (Front XLR 2) mute toggle / fb' },
          micMute7:    { o: 57, dir: 'both', d: 'Mic 7 (Side XLR 1) mute toggle / fb' },
          micMute8:    { o: 58, dir: 'both', d: 'Mic 8 (Side XLR 2) mute toggle / fb' },
          micInUse1:   { o: 61, dir: 'both', d: 'WLMIC1 in use - show in mixer (service setting) / fb' },
          micInUse2:   { o: 62, dir: 'both', d: 'WLMIC2 in use / fb' },
          micInUse3:   { o: 63, dir: 'both', d: 'WLMIC3 in use / fb' },
          micInUse4:   { o: 64, dir: 'both', d: 'WLMIC4 in use / fb' },
          micPaired1:  { o: 71, dir: 'fb',   d: 'WLMIC1 transmitter detected at the access point' },
          micPaired2:  { o: 72, dir: 'fb',   d: 'WLMIC2 transmitter detected' },
          micPaired3:  { o: 73, dir: 'fb',   d: 'WLMIC3 transmitter detected' },
          micPaired4:  { o: 74, dir: 'fb',   d: 'WLMIC4 transmitter detected' },
          devEnc1:     { o: 81, dir: 'fb',   d: 'Device online: ENC-x1 wall plate encoder' },
          devEnc2:     { o: 82, dir: 'fb',   d: 'Device online: ENC-x2 wall plate encoder' },
          devDec:      { o: 83, dir: 'fb',   d: 'Device online: DEC-x1 projector decoder' },
          devPrj:      { o: 84, dir: 'fb',   d: 'Device online: PRJ-x1 projector' },
          devOdt:      { o: 85, dir: 'fb',   d: 'Device online: ODT-x1 occupancy sensor' },
          devMxw:      { o: 86, dir: 'fb',   d: 'Device online: MXW-x1 wireless mic access point' },
          devNio:      { o: 87, dir: 'fb',   d: 'Device online: NIO-x1 lighting gateway' },
          devTp:       { o: 88, dir: 'fb',   d: 'Device online: TP-x1 touch panel' }
        },
        a: {
          videoSource: { o: 1,  dir: 'both', d: 'Display source: 0 none, 1-6 encoder' },
          lightZone1:  { o: 11, dir: 'both', d: 'Lighting zone 1 (Front Row) level 0-65535' },
          lightZone2:  { o: 12, dir: 'both', d: 'Lighting zone 2 (Task Lighting) level 0-65535' },
          lightZone3:  { o: 13, dir: 'both', d: 'Lighting zone 3 (spare) level' },
          lightZone4:  { o: 14, dir: 'both', d: 'Lighting zone 4 (spare) level' },
          micLevel1:   { o: 21, dir: 'both', d: 'Mic 1 level 0-65535' },
          micLevel2:   { o: 22, dir: 'both', d: 'Mic 2 level' },
          micLevel3:   { o: 23, dir: 'both', d: 'Mic 3 level' },
          micLevel4:   { o: 24, dir: 'both', d: 'Mic 4 level' },
          micLevel5:   { o: 25, dir: 'both', d: 'Mic 5 level' },
          micLevel6:   { o: 26, dir: 'both', d: 'Mic 6 level' },
          micLevel7:   { o: 27, dir: 'both', d: 'Mic 7 level' },
          micLevel8:   { o: 28, dir: 'both', d: 'Mic 8 level' },
          lampHours:   { o: 31, dir: 'fb',   d: 'Projector lamp / light source hours' },
          portEnc1:    { o: 41, dir: 'both', d: 'Control port: ENC-x1 wall plate encoder' },
          portEnc2:    { o: 42, dir: 'both', d: 'Control port: ENC-x2 wall plate encoder' },
          portDec:     { o: 43, dir: 'both', d: 'Control port: DEC-x1 projector decoder' },
          portPrj:     { o: 44, dir: 'both', d: 'Control port: PRJ-x1 projector' },
          portOdt:     { o: 45, dir: 'both', d: 'Control port: ODT-x1 occupancy sensor' },
          portMxw:     { o: 46, dir: 'both', d: 'Control port: MXW-x1 wireless mic access point' },
          portNio:     { o: 47, dir: 'both', d: 'Control port: NIO-x1 lighting gateway' },
          portTp:      { o: 48, dir: 'both', d: 'Control port: TP-x1 touch panel' }
        },
        s: {
          addrEnc1:    { o: 1,  dir: 'both', d: 'Address: ENC-x1 wall plate encoder' },
          addrEnc2:    { o: 2,  dir: 'both', d: 'Address: ENC-x2 wall plate encoder' },
          addrDec:     { o: 3,  dir: 'both', d: 'Address: DEC-x1 projector decoder' },
          addrPrj:     { o: 4,  dir: 'both', d: 'Address: PRJ-x1 projector' },
          addrOdt:     { o: 5,  dir: 'both', d: 'Address: ODT-x1 occupancy sensor' },
          addrMxw:     { o: 6,  dir: 'both', d: 'Address: MXW-x1 wireless mic access point' },
          addrNio:     { o: 7,  dir: 'both', d: 'Address: NIO-x1 lighting gateway' },
          addrTp:      { o: 8,  dir: 'both', d: 'Address: TP-x1 touch panel' }
        }
      }
    }
  };

  /* Join helpers ---------------------------------------------------- */
  CONFIG.P = function (type, name) {
    var e = CONFIG.joins.panel[type][name];
    if (!e) throw new Error('Unknown panel join ' + type + ':' + name);
    return e.j;
  };
  CONFIG.R = function (roomId, type, name) {
    var e = CONFIG.joins.room[type][name];
    if (!e) throw new Error('Unknown room join ' + type + ':' + name);
    return CONFIG.joins.roomBase[roomId] + e.o;
  };
  CONFIG.room = function (id) {
    for (var i = 0; i < CONFIG.rooms.length; i++) if (CONFIG.rooms[i].id === id) return CONFIG.rooms[i];
    return null;
  };
  CONFIG.devJoin = function (k) {
    return 'dev' + k.charAt(0).toUpperCase() + k.slice(1);
  };
  CONFIG.devId = function (dev, roomId) {
    return dev.id.replace('x', roomId);
  };
  CONFIG.addrJoin = function (k) {
    return 'addr' + k.charAt(0).toUpperCase() + k.slice(1);
  };
  CONFIG.portJoin = function (k) {
    return 'port' + k.charAt(0).toUpperCase() + k.slice(1);
  };
  CONFIG.defaultNet = function (k, roomId) {
    var n = CONFIG.netDefaults;
    if (!roomId) return { addr: n.shared[k][0], port: n.shared[k][1] };
    var d = n.room[k];
    return { addr: '10.0.2.' + (n.roomOctet[roomId] + d[0]), port: d[1] };
  };
  CONFIG.validAddr = function (v) {
    var p = String(v).split('.');
    if (p.length !== 4) return false;
    return p.every(function (x) { return /^\d{1,3}$/.test(x) && +x >= 0 && +x <= 255; });
  };
  CONFIG.mic = function (n) {
    for (var i = 0; i < CONFIG.mics.length; i++) if (CONFIG.mics[i].n === n) return CONFIG.mics[i];
    return null;
  };
  CONFIG.source = function (n) {
    for (var i = 0; i < CONFIG.sources.length; i++) if (CONFIG.sources[i].n === n) return CONFIG.sources[i];
    return null;
  };

  root.JW_CONFIG = CONFIG;
  if (typeof module !== 'undefined' && module.exports) module.exports = CONFIG;
})(typeof window !== 'undefined' ? window : globalThis);
