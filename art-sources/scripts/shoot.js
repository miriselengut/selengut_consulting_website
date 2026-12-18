const { chromium } = require('playwright');
const path = require('path');
const dir = '/home/user/selengut-previews';
const files = ['concept-1-watercolor','concept-2-navy'];
(async () => {
  const b = await chromium.launch();
  for (let i = 0; i < files.length; i++) {
    const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.join(dir, files[i] + '.html'), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(400);
    await p.screenshot({ path: `${dir}/screens/concept-${i+1}.png` });
    await p.screenshot({ path: `/tmp/claude-0/s/352274427194/scratchpad/shots/full-${i+1}.png`, fullPage: true });
    const m = await b.newPage({ viewport: { width: 400, height: 860 }, deviceScaleFactor: 1 });
    await m.goto('file://' + path.join(dir, files[i] + '.html'), { waitUntil: 'networkidle' });
    const sw = await m.evaluate(() => document.documentElement.scrollWidth);
    await m.screenshot({ path: `/tmp/claude-0/s/352274427194/scratchpad/shots/mobile-${i+1}.png` });
    const t = await b.newPage({ viewport: { width: 700, height: 900 }, deviceScaleFactor: 1 });
    await t.goto('file://' + path.join(dir, files[i] + '.html'), { waitUntil: 'networkidle' });
    const sw7 = await t.evaluate(() => document.documentElement.scrollWidth);
    await t.close();
    console.log(files[i], 'scrollWidth 400 ->', sw, ' 700 ->', sw7);
    await p.close(); await m.close();
  }
  // overview page
  const o = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  await o.goto('file://' + dir + '/index.html', { waitUntil: 'networkidle' });
  await o.evaluate(() => document.fonts.ready);
  await o.screenshot({ path: '/tmp/claude-0/s/352274427194/scratchpad/shots/index.png', fullPage: true });
  await b.close();
})();
