/* Screenshots of member pages: a fresh account every run (its own address), with a reading, a saved check, a plan item and a
   safety plan, so every fold of the Garage has something to show. Resolves to window.SEED. */
(async function () {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  async function until(fn, what, ms) {
    const end = Date.now() + (ms || 30000);
    while (Date.now() < end) { try { const v = fn(); if (v) return v; } catch (e) {} await sleep(150); }
    throw new Error('timed out waiting for: ' + what);
  }
  const $ = (s) => document.querySelector(s), $$ = (s) => Array.from(document.querySelectorAll(s));
  const seen = (el) => el && el.getClientRects().length > 0 && el.checkVisibility();
  const button = (t) => $$('button, a.ui-btn').find((b) => seen(b) && b.textContent.trim() === t);
  function type(input, value) { input.focus(); input.value = value; input.dispatchEvent(new Event('input', { bubbles: true })); input.dispatchEvent(new Event('change', { bubbles: true })); }
  async function open(hash) { if (location.hash !== hash) { window.UI_READY = false; location.hash = hash; } await until(() => window.UI_READY && location.hash === hash, hash); await sleep(300); }
  try {
    await open('#auth/signup');
    await until(() => $$('.au-card input').length >= 3, 'sign-up');
    const inputs = $$('.au-card input[type=text], .au-card input[type=email], .au-card input[type=password]');
    const email = 'shots' + Date.now() + Math.floor(Math.random() * 1e4) + '@example.com';
    type(inputs[0], 'Sam Rivera'); type(inputs[1], email); type(inputs[2], 'Hb-' + Math.random().toString(36).slice(2) + '-Kq7');
    const tick = $('.au-card input[type=checkbox]'); if (tick && !tick.checked) tick.click();
    $$('.anvil-role-btn-block button').find((b) => /Create account/.test(b.textContent)).click();
    await until(() => location.hash.length > 1 && !/^#auth/.test(location.hash) && window.UI_READY, 'the first page after sign-up', 60000);
    window.SEED = { home: location.hash, email: email };
    await open('#garage');
    (await until(() => button('Save today'), 'Save today')).click();
    await until(() => /Saved for today/.test(document.body.innerText), 'the reading');
    await open('#manual/depression');
    (await until(() => $$('button').find((b) => seen(b) && /repair plan/.test(b.textContent)), 'the plan button')).click();
    await until(() => button('In your plan'), 'the plan item');
    return window.SEED;
  } catch (e) {
    return { error: String(e && e.message || e) };
  }
})();
