const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const k of ['A', 'B', 'C']) { await p.goto('file://' + __dirname + '/style-' + k + '.svg'); await p.screenshot({ path: __dirname + '/style-' + k + '.png' }); }
  await b.close();
})();
