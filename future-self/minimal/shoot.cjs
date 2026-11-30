const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const k of (process.argv[2]||'A,B,C').split(',')) { await p.goto('file://' + __dirname + '/' + k + '.svg'); await p.screenshot({ path: __dirname + '/' + k + '.png' }); }
  await b.close();
})();
