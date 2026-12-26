/* Brain Mechanic, the quiet layer: what this browser keeps (only when asked), the fingerprint a review is tied to,
   and "Read it to me". Loaded after bm-engine.js. */
(function () {
  'use strict';
  var UI = window.UI, BM = window.BM, PRE = 'brainmechanic.', KEEP = PRE + 'keep';
  function area(name) { try { return window[name]; } catch (e) { return null; } }
  function get(a, k) { try { return a.getItem(k); } catch (e) { return null; } }
  function put(a, k, v) { try { a.setItem(k, v); } catch (e) { /* storage full or blocked: nothing is kept */ } }
  function del(a, k) { try { a.removeItem(k); } catch (e) { /* blocked */ } }
  /* Everything here is about a person's health, except the light/dark choice and the keep choice itself. */
  function own(a) {
    var out = [];
    try { for (var i = 0; i < a.length; i++) { var k = a.key(i); if (k.indexOf(PRE) === 0 && k !== KEEP && k !== PRE + 'theme') out.push(k); } } catch (e) { /* blocked */ }
    return out;
  }
  function L() { return area('localStorage'); }
  function S() { return area('sessionStorage'); }

  /* Kept on this device? Only when the person said yes. People who used the app before this choice existed keep what
     they have (nothing of theirs disappears) until they decide on the Private page. */
  BM.keeping = function () { var v = get(L(), KEEP); return v === '1' ? true : v === '0' ? false : own(L()).length > 0; };
  BM.setKeeping = function (on) {
    var from = on ? S() : L(), to = on ? L() : S();
    own(from).forEach(function (k) { put(to, k, get(from, k)); del(from, k); });
    put(L(), KEEP, on ? '1' : '0');
  };
  UI.store.get = function (k, dflt) {
    var v = k === 'theme' ? get(L(), PRE + k) : get(S(), PRE + k);
    if (v == null) v = get(L(), PRE + k);
    if (v == null) return dflt;
    try { return JSON.parse(v); } catch (e) { return dflt; }
  };
  UI.store.set = function (k, v) {
    var json = JSON.stringify(v);
    if (k === 'theme' || BM.keeping()) { put(L(), PRE + k, json); if (k !== 'theme') del(S(), PRE + k); } else { put(S(), PRE + k, json); }
  };
  BM.stored = function (k) { var v = UI.store.get(k, null); return v == null ? '' : JSON.stringify(v); };
  BM.storeSet = function (k, json) { UI.store.set(k, JSON.parse(json)); };
  BM.storeDel = function (k) { del(S(), PRE + k); del(L(), PRE + k); };
  /* [names kept on this device, names kept for this tab] */
  BM.storedKeys = function () { return JSON.stringify([own(L()), own(S())].map(function (a) { return a.map(function (k) { return k.slice(PRE.length); }); })); };
  /* One tap: everything this app knows in this browser. Also the unsent text session_guard keeps for 3 minutes. */
  BM.eraseHere = function () {
    own(L()).forEach(function (k) { del(L(), k); }); own(S()).forEach(function (k) { del(S(), k); });
    del(L(), KEEP); del(S(), 'anvil.session_guard.draft');
    return own(L()).length + own(S()).length;
  };

  /* A page's fingerprint (cyrb53). A review belongs to one version of the text, so it vanishes when the text changes. */
  BM.hash = function (s) {
    var a = 0xdeadbeef, b = 0x41c6ce57, c; s = String(s);
    for (var i = 0; i < s.length; i++) { c = s.charCodeAt(i); a = Math.imul(a ^ c, 2654435761); b = Math.imul(b ^ c, 1597334677); }
    a = Math.imul(a ^ (a >>> 16), 2246822507) ^ Math.imul(b ^ (b >>> 13), 3266489909);
    b = Math.imul(b ^ (b >>> 16), 2246822507) ^ Math.imul(a ^ (a >>> 13), 3266489909);
    return (4294967296 * (2097151 & b) + (a >>> 0)).toString(36);
  };

  /* When did a finger or mouse last press something? (a check moves on by itself only then, never on arrow keys) */
  var pressed = 0;
  window.addEventListener('pointerup', function () { pressed = Date.now(); }, true);
  BM.justPressed = function () { return Date.now() - pressed < 700; };

  /* Read it to me: one mp3 per page and BM.READ[id] = {v: fingerprint of the text that was read, len, t: [[second, part]]}.
     Parts are elements with data-read="<part>". */
  var now = null;
  function stop() { if (now) { now.a.pause(); } }
  BM.readable = function (id, version) { var r = (BM.READ || {})[id]; return !!r && r.v === version; };
  BM.readMount = function (box, id, root) {
    var r = BM.READ[id], a = new Audio(), btn = box.querySelector('[data-r="play"]'), slow = box.querySelector('[data-r="slow"]'), time = box.querySelector('[data-r="time"]'), part = null;
    a.preload = 'none'; a.src = '_/theme/read-' + id + '.mp3?v=' + r.v;
    stop(); now = { a: a };
    function fmt(s) { s = Math.max(0, Math.round(s)); return Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); }
    function mark(el) { if (part === el) return; if (part) part.classList.remove('bmq-now'); part = el; if (el) el.classList.add('bmq-now'); }
    function label() { btn.textContent = a.paused ? (a.currentTime > 0 && !a.ended ? 'Carry on reading' : 'Read it to me') : 'Pause'; btn.setAttribute('aria-pressed', a.paused ? 'false' : 'true'); time.textContent = a.currentTime > 0 ? fmt(a.currentTime) + ' of ' + fmt(r.len) : fmt(r.len); }
    a.addEventListener('timeupdate', function () {
      if (!box.isConnected) return a.pause();
      var k = null; r.t.forEach(function (t) { if (a.currentTime >= t[0]) k = t[1]; });
      var el = k && root.querySelector('.ui-main [data-read="' + k + '"], .ui-main [data-line="' + k + '"]');
      if (el && el !== part) {
        for (var p = el; p; p = p.parentElement) if (p.tagName === 'DETAILS') p.open = true;
        mark(el);
        var b = el.getBoundingClientRect();
        if (b.top < 80 || b.bottom > innerHeight - 40) el.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      }
      label();
    });
    a.addEventListener('ended', function () { mark(null); a.currentTime = 0; label(); });
    a.addEventListener('pause', label); a.addEventListener('play', label);
    a.addEventListener('error', function () { time.textContent = 'The recording could not load. The words are all on the page.'; });
    btn.addEventListener('click', function () { if (a.paused) a.play().catch(function () {}); else a.pause(); });
    slow.addEventListener('click', function () { var on = a.playbackRate === 1; a.playbackRate = on ? 0.85 : 1; slow.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    label();
  };
  window.addEventListener('hashchange', stop);
  /* "Help now" always comes first: the reading stops when it opens. */
  document.addEventListener('bmhelp', stop);
})();
