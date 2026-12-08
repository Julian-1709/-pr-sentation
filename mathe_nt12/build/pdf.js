const { chromium } = require('playwright');
(async () => {
  const [,, inp, out, shots] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + require('path').resolve(inp)); await p.waitForFunction('window.__done===true');
  await p.waitForTimeout(500);
  await p.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
