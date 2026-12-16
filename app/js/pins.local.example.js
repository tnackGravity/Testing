/*
 * Optional local PIN override for the simulator, so the real codes never live in
 * this public repository. Copy to pins.local.js (which is not committed) and edit.
 *
 * Only the simulator reads this. On a real panel the CP4 checks the PIN: the panel
 * sends the digits on serial join 1 and never holds the codes itself.
 */
window.JW_PINS = { staff: '1234', service: '9876' };
