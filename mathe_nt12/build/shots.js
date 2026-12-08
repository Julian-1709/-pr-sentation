// Rendert Folien-Frames (JSON) zu PNG-Dateien.
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const frames = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + path.resolve(__dirname, 'folie.html'));
  for (const f of frames) {
    await p.evaluate(s => window.render(s), f);
    await p.evaluate(() => Promise.all(Array.from(document.images).map(i => i.complete ? 1 : new Promise(r => { i.onload = r; i.onerror = r; }))));
    await p.screenshot({ path: f.out });
  }
  await b.close();
})();
