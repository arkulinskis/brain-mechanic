/* Accessibility check (WCAG 2.2 A + AA) inside the real app: python -I tools/ui_test.py --only a11y.js
   axe-core (APP_MAKER/vendor/axe-core, injected by ui_test.py) on the pages below, light and dark. A "serious" or
   "critical" WCAG problem fails the run; the rest are notes. Resolves to {ok, log}. Log lines are ASCII. */
(async function () {
  /*AXE*/
  const PAGES = ['#landing', '#manual', '#manual/depression', '#manual/suicidal', '#diagnose', '#diagnose/scans', '#scan/phq9', '#help',
    '#mixups', '#mixups/adhd-anxiety', '#care/partner', '#affordable', '#private', '#fr', '#fr/help', '#fr/manual/depression', '#fr/scan/phq9',
    '#garage', '#workorder', '#toolbox', '#toolbox/breath_sigh', '#toolbox/safety_plan', '#factory', '#factory/parentified', '#adhd', '#waiting', '#auth'];
  const log = [], bad = [];
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const ascii = (s) => String(s).normalize('NFD').replace(/[^\x20-\x7e]/g, '');
  if (!window.axe) { const s = document.createElement('script'); s.textContent = window.__AXE_SRC; document.head.appendChild(s); }
  async function page(hash) {
    if (location.hash !== hash) { window.UI_READY = false; location.hash = hash; }
    const end = Date.now() + 40000;
    while (!(window.UI_READY && location.hash === hash)) { if (Date.now() > end) throw new Error('timed out: ' + hash); await sleep(100); }
    await sleep(500);
  }
  async function run(name, root) {
    const res = await window.axe.run(root || document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } });
    let n = 0;
    for (const v of res.violations) {
      const fail = v.impact === 'serious' || v.impact === 'critical';
      log.push((fail ? 'FAIL ' : 'note ') + name + ' ' + v.id + ' (' + v.nodes.length + 'x)');
      if (fail) { n++; bad.push(name + ' ' + v.id); v.nodes.slice(0, 2).forEach((x) => log.push('     ' + ascii(x.html).replace(/\s+/g, ' ').slice(0, 140) + ' :: ' + ascii((x.failureSummary || '').split(/\n/).slice(1).join(' ')).slice(0, 130))); }
    }
    if (!n) log.push('ok   ' + name);
  }
  try {
    for (const h of PAGES) {
      await page(h);
      document.querySelectorAll('.ui-main details').forEach((d) => { d.open = true; });  // folded text counts too
      if (!document.querySelector('.ui-main h1, .ui-main [role=heading][aria-level="1"]')) { bad.push(h + ' no main heading'); log.push('FAIL ' + h + ': no main heading'); }
      for (const t of ['light', 'dark']) { window.UI.setTheme(t); await sleep(450); await run(h + ' ' + t); }
    }
    window.BMHelp.open(); await sleep(200);
    for (const t of ['light', 'dark']) { window.UI.setTheme(t); await sleep(400); await run('Help now ' + t, document.querySelector('.bmh-dlg')); }
    window.BMHelp.close(); window.UI.setTheme('auto');
    log.push(bad.length ? 'PROBLEMS: ' + bad.join(' | ') : 'PASSED');
    return { ok: !bad.length, log: log };
  } catch (e) { log.push(String(e && e.message || e)); return { ok: false, log: log }; }
})();
