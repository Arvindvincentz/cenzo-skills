// Probe TEMPLATE (adapt selectors/URLs). Needs: npm i -D playwright && npx playwright install chromium
// Prints, per route: final URL, document title, visible nav labels in DOM order, first heading.
// Use as: verify.py baseline --probe "node scripts/probes/playwright_nav.js http://localhost:3000 /chat /settings"
const crypto = require('crypto');
const { chromium } = require('playwright');
(async () => {
  const args = process.argv.slice(2);
  const noShot = args.includes('--no-shot');
  const [base, ...routes] = args.filter(a => a !== '--no-shot');
  const b = await chromium.launch(); const p = await b.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(`pageerror: ${e.message}`));
  p.on('console', m => { if (m.type() === 'error') errs.push(`console.error: ${m.text()}`); });
  for (const r of routes) {
    await p.goto(base + r, { waitUntil: 'networkidle' });
    const nav = await p.$$eval('nav a, [role=tab], [role=menuitem]', els => els.map(e => e.innerText.trim()).filter(Boolean));
    const h = await p.$eval('h1,h2', e => e.innerText.trim()).catch(() => '');
    let shot = '';
    if (!noShot) {
      const buf = await p.screenshot({ fullPage: false });
      shot = ` | shot=${crypto.createHash('sha256').update(buf).digest('hex').slice(0, 12)}`;
    }
    console.log(`${r} -> ${new URL(p.url()).pathname} | title=${await p.title()} | nav=[${nav.join(', ')}] | h=${h}${shot}`);
  }
  await b.close();
  if (errs.length) {
    for (const e of errs) console.error(e);
    process.exit(1);
  }
})();
