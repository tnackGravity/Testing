/*
 * Screenshots every UCI screen at print resolution for the review PDF.
 * Output: <repo>/tools/review/shots/<name>.png, read by build-review-pdf.py.
 */
const path = require('path');
const fs = require('fs');
const { chromium } = require('/opt/npm-tools/node_modules/playwright');

const repo = path.resolve(__dirname, '..', '..');
const out = path.join(__dirname, 'shots');
const appUrl = 'file://' + path.join(repo, 'app', 'index.html') + '?sim=1';

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 2 });
  const errs = [];
  page.on('pageerror', e => errs.push(e.message));
  await page.goto(appUrl);
  await page.addStyleTag({ content: '#demo-bar{display:none!important}' });
  await page.evaluate(() => window.dispatchEvent(new Event('resize')));

  const w = ms => page.waitForTimeout(ms);
  const shot = async n => { await w(300); await page.screenshot({ path: `${out}/${n}.png` }); };
  // PINs come from the simulator, so a local override does not break the capture and the
  // real codes never reach a screenshot (the demo bar, which shows them, is hidden above).
  const pin = async (which) => {
    await page.locator('.pin-pad').waitFor();
    await page.evaluate(k => JW_BRIDGE.setS(JW_CONFIG.P('s', 'pinEntry'),
      k === 'service' ? JW_SIM.svcPin() : JW_SIM.pin()), which || 'staff');
    await w(220);
  };
  const pulse = n => page.evaluate(n => JW_BRIDGE.pulse(JW_CONFIG.P('d', n)), n);
  const nav = t => page.locator('.nav button', { hasText: t }).first().click();
  const tap = t => page.locator('#stage button', { hasText: t }).first().click();
  await w(300);

  /* ---- one room, staff PIN ---- */
  // two digits entered so the PIN dots read
  await page.locator('.pin-pad button', { hasText: '1' }).first().click();
  await page.locator('.pin-pad button', { hasText: '2' }).first().click();
  await shot('lock');
  await pin();
  await shot('start');
  await pulse('presetAV'); await w(1200); await shot('warm'); await w(9800); await shot('av');
  for (const [t, n] of [['Video', 'video'], ['Audio Mixer', 'audio'], ['Lighting', 'lighting'],
    ['Displays', 'displays'], ['Room Layout', 'layout'], ['System', 'system']]) {
    await nav(t); await shot(n);
  }
  await nav('Room Layout');
  await page.locator('.btn-layout', { hasText: 'All Combined' }).click();
  await shot('layout-confirm'); await tap('Cancel');
  await nav('Presentation');
  await page.locator('#ftr button', { hasText: 'Shut down' }).click();
  await shot('shutdown-confirm'); await tap('Cancel');
  await page.evaluate(() => JW_SIM.vacate()); await w(1200); await shot('occ'); await tap('Keep system on');
  await pulse('shutdown'); await w(1500); await shot('cool'); await w(11500);

  /* ---- service PIN: the Service tab ---- */
  await pin('service');
  await pulse('presetAV'); await w(10800);
  // a fault is simulated so the Devices page shows both states at once
  await page.evaluate(() => JW_SIM.fault(true)); await w(400);
  await nav('Service'); await shot('svc-devices');
  for (const [t, n] of [['Signal', 'svc-signal'], ['Wireless mics', 'svc-mics'],
    ['Projectors', 'svc-projectors'], ['Setup', 'svc-setup']]) {
    await page.locator('.chip-row button', { hasText: t }).click(); await shot(n);
  }
  // the address editor, part way through typing
  await page.locator('.dev-row', { hasText: 'PRJ-A1' }).first().locator('button').click(); await w(300);
  for (let i = 0; i < 4; i++) await page.locator('.net-pad button').nth(11).click();
  for (const i of [0, 10]) await page.locator('.net-pad button').nth(i).click();
  await shot('svc-setup-edit');
  await page.locator('.ov-actions button', { hasText: 'Cancel' }).click(); await w(300);
  await page.evaluate(() => JW_SIM.fault(false)); await w(400);

  /* ---- audio only, manual ---- */
  await pulse('shutdown'); await w(13000);
  await pin();
  await pulse('presetAudio'); await w(3700); await shot('conf');
  await pulse('shutdown'); await w(4000); await pin();
  await pulse('manual'); await w(300); await shot('manual');

  /* ---- all three combined ---- */
  await pulse('layoutAll'); await w(300);
  await pulse('shutdown'); await w(4000); await pin(); await shot('start-all');
  await pulse('presetAV'); await w(10800); await shot('av-all');
  for (const [t, n] of [['Video', 'video-all'], ['Audio Mixer', 'audio-all'],
    ['Lighting', 'lighting-all'], ['Displays', 'displays-all']]) {
    await nav(t); await shot(n);
  }

  console.log(errs.length ? errs.join('\n') : 'no errors');
  await browser.close();
})();
