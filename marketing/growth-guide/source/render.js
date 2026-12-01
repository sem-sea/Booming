const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const lang of process.argv.slice(2)) {
    const p = await b.newPage();
    await p.goto('file://' + process.cwd() + '/guide_' + lang + '.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    // overflow check: any page whose content is taller than the page box
    const over = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => {
      const r = pg.getBoundingClientRect(); let worst = 0;
      pg.querySelectorAll('*').forEach(el => { if (el.closest('footer') || el.classList.contains('src')) return; const q = el.getBoundingClientRect(); if (q.height && q.bottom - r.top > worst) worst = q.bottom - r.top; });
      const src = pg.querySelector('.src'); const lim = src ? src.getBoundingClientRect().top - r.top : r.height - 20 * 3.78;
      return worst > lim + 1 ? `p${i + 1}: ${Math.round(worst)} > ${Math.round(lim)}` : null; }).filter(Boolean));
    console.log(lang, 'pages', await p.evaluate(() => document.querySelectorAll('.page').length), 'overflow', JSON.stringify(over));
    await p.pdf({ path: 'out_' + lang + '.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
    await p.close();
  }
  await b.close();
})();
