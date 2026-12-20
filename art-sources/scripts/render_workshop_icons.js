// Render the workshop icon drawings (art-sources/icons/workshops-svg/*.svg) to
// 600 x 600 greyscale PNGs, black ink on white, for paint_workshop_icons.py.
// Usage: node art-sources/scripts/render_workshop_icons.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '..', '..');
const src = path.join(root, 'art-sources/icons/workshops-svg');
const out = path.join(root, 'art-sources/icons/workshops-ink');
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 600, height: 600 }, deviceScaleFactor: 1 });
  for (const file of fs.readdirSync(src).filter(f => f.endsWith('.svg')).sort()) {
    const svg = fs.readFileSync(path.join(src, file), 'utf8');
    await page.setContent(`<body style="margin:0;background:#fff">${svg}</body>`);
    await page.screenshot({ path: path.join(out, file.replace('.svg', '.png')), clip: { x: 0, y: 0, width: 600, height: 600 } });
  }
  await browser.close();
  console.log('render_workshop_icons: wrote', out);
})();
