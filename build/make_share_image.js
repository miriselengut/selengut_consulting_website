// Makes docs/share.jpg, the picture shown when the site link is shared
// (1200 x 630, the first screen of the live page). Run after make_live.py:
//   node build/make_share_image.js            (live folder, docs/)
//   node build/make_share_image.js FOLDER     (a preview build)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const docs = process.argv[2] ? path.resolve(process.argv[2]) : path.resolve(__dirname, '..', 'docs');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(docs, 'index.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(docs, 'share.jpg'), type: 'jpeg', quality: 86 });
  await browser.close();
  console.log('make_share_image: wrote ' + path.join(docs, 'share.jpg'));
})();
