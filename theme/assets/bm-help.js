/* Brain Mechanic: help that is always in reach.
   This file is on purpose separate from the rest of the app: it runs in the page's head, holds every number itself
   and asks nobody for anything, so help works before Anvil has loaded, on a slow network and when the app is broken.

   - A "Help now" button stays top right on every page (also above dialogs, the Privacy pages and the notice bar).
   - A click or the F8 key opens a native modal dialog: the browser draws it above everything else on the page.
   - The visitor's country (from the browser's time zone; nothing is looked up or sent) comes first, the rest is folded.
   - BMHelp.host.extra() (set by client_code/bm.py) may add the member's own safety plan afterwards. If it fails, nothing changes.

   WHEN YOU CHANGE A NUMBER: open its official page (src), check number, hours, text or chat and cost, set `checked`
   (or ALL_CHECKED) and look at the owner's list in Admin > Help lines. Only official pages count as a source. */
(function () {
  'use strict';
  if (window.BMHelp) return;
  var ALL_CHECKED = '2026-12-26';

  /* id, n = name [en, fr], who = for whom, acts = [kind, shown, href], note = hours, cost, languages [en, fr], src = official page */
  var L = {
    us988: { n: ['988 Suicide & Crisis Lifeline'], acts: [['call', '988', 'tel:988'], ['text', '988', 'sms:988'], ['chat', '', 'https://988lifeline.org/get-help/']],
      note: ['Free, day and night. English and Spanish, and for Deaf and hard of hearing people.', 'Gratuit, jour et nuit. En anglais et en espagnol, et pour les personnes sourdes ou malentendantes.'], src: 'https://988lifeline.org/get-help/' },
    usctl: { n: ['Crisis Text Line'], acts: [['text', 'HOME to 741741', 'sms:741741?&body=HOME']], note: ['Free, day and night.', 'Gratuit, jour et nuit.'], src: 'https://www.crisistextline.org/' },
    ca988: { n: ['9-8-8 Suicide Crisis Helpline', '9-8-8 : Ligne d’aide en cas de crise de suicide'], acts: [['call', '9-8-8', 'tel:988'], ['text', '9-8-8', 'sms:988']],
      note: ['Free, day and night, every day. English and French; interpreters for other languages by phone.', 'Gratuit, jour et nuit, tous les jours. En français et en anglais; interprètes pour d’autres langues au téléphone.'], src: 'https://988.ca/get-help/what-to-expect' },
    qcapp: { n: ['Québec: 1 866 APPELLE', 'Québec : 1 866 APPELLE'], acts: [['call', '1 866 277-3553', 'tel:18662773553'], ['text', '53 53 53', 'sms:535353'], ['chat', '', 'https://suicide.ca/']],
      note: ['Confidential, day and night.', 'Confidentiel, jour et nuit.'], src: 'https://suicide.ca/' },
    qc811: { n: ['Québec: Info-Social 811', 'Québec : Info-Social 811'], acts: [['call', '811', 'tel:811']],
      note: ['Talk to a psychosocial worker when it is hard but not an emergency. Free, confidential, day and night.', 'Parler à une personne qui intervient en santé psychosociale quand c’est difficile, sans être une urgence. Gratuit, confidentiel, jour et nuit.'], src: 'https://www.quebec.ca/en/health/finding-a-resource/info-social-811' },
    cakids: { n: ['Kids Help Phone, for young people', 'Jeunesse, J’écoute, pour les jeunes'], acts: [['call', '1-800-668-6868', 'tel:18006686868'], ['text', 'CONNECT to 686868', 'sms:686868?&body=CONNECT']],
      note: ['Calls and texts day and night.', 'Appels et textos jour et nuit.'], src: 'https://kidshelpphone.ca/' },
    uksam: { n: ['Samaritans'], acts: [['call', '116 123', 'tel:116123']], note: ['Free, any time, from any phone.', 'Gratuit, à toute heure, de tout téléphone.'], src: 'https://www.samaritans.org/how-we-can-help/contact-samaritan/' },
    ukshout: { n: ['Shout'], acts: [['text', 'SHOUT to 85258', 'sms:85258?&body=SHOUT']], note: ['Free, day and night.', 'Gratuit, jour et nuit.'], src: 'https://giveusashout.org/' },
    uk111: { n: ['NHS 111'], acts: [['call', '111', 'tel:111'], ['chat', '111.nhs.uk', 'https://111.nhs.uk/']], note: ['Choose the mental health option when you need urgent help that is not life-threatening.', 'Choisir l’option santé mentale pour une aide urgente sans danger de mort immédiat.'], src: 'https://www.nhs.uk/nhs-services/mental-health-services/where-to-get-urgent-help-for-mental-health/' },
    iesam: { n: ['Samaritans'], acts: [['call', '116 123', 'tel:116123']], note: ['Free, any time.', 'Gratuit, à toute heure.'], src: 'https://www2.hse.ie/mental-health/services-support/supports-services/' },
    ietext: { n: ['Text About It'], acts: [['text', 'HELLO to 50808', 'sms:50808?&body=HELLO']], note: ['Free, day and night.', 'Gratuit, jour et nuit.'], src: 'https://www.textaboutit.ie/' },
    aull: { n: ['Lifeline'], acts: [['call', '13 11 14', 'tel:131114'], ['text', '0477 13 11 14', 'sms:0477131114'], ['chat', '', 'https://www.lifeline.org.au/get-help/']], note: ['Day and night.', 'Jour et nuit.'], src: 'https://www.lifeline.org.au/get-help/' },
    nz1737: { n: ['1737, Need to talk?'], acts: [['call', '1737', 'tel:1737'], ['text', '1737', 'sms:1737']], note: ['Free, day and night.', 'Gratuit, jour et nuit.'], src: 'https://1737.org.nz/' },
    fr3114: { n: ['3114, suicide prevention', '3114, numéro national de prévention du suicide'], acts: [['call', '3114', 'tel:3114']], note: ['Free, day and night. In French.', 'Gratuit, jour et nuit.'], src: 'https://3114.fr/' },
    lv116123: { n: ['Crisis line, Skalbes', 'Ligne de crise Skalbes'], acts: [['call', '116 123', 'tel:116123'], ['call', '+371 67222922', 'tel:+37167222922'], ['call', '+371 27722292', 'tel:+37127722292']], note: ['Paid for by the state, day and night.', 'Financée par l’État, jour et nuit.'], src: 'https://www.skalbes.lv/' },
    lv116111: { n: ['Children and teenagers', 'Enfants et adolescents'], acts: [['call', '116 111', 'tel:116111'], ['chat', '', 'https://www.uzticibastalrunis.lv/']], note: ['Free, day and night.', 'Gratuit, jour et nuit.'], src: 'https://www.uzticibastalrunis.lv/par-mums/' },
    benl: { n: ['Zelfmoordlijn 1813 (Dutch)', 'Zelfmoordlijn 1813 (néerlandais)'], acts: [['call', '1813', 'tel:1813'], ['chat', '', 'https://www.zelfmoord1813.be/']], note: ['Free and anonymous, day and night.', 'Gratuit et anonyme, jour et nuit.'], src: 'https://www.zelfmoord1813.be/' },
    befr: { n: ['Centre de Prévention du Suicide (French)', 'Centre de Prévention du Suicide'], acts: [['call', '0800 32 123', 'tel:080032123']], note: ['Hours are not stated on its page.', 'Les heures ne sont pas indiquées sur sa page.'], src: 'https://www.preventionsuicide.be/' },
    dets: { n: ['TelefonSeelsorge'], acts: [['call', '0800 111 0 111', 'tel:08001110111'], ['call', '0800 111 0 222', 'tel:08001110222'], ['call', '116 123', 'tel:116123'], ['chat', '', 'https://www.telefonseelsorge.de/']], note: ['Free, day and night. In German.', 'Gratuit, jour et nuit. En allemand.'], src: 'https://www.telefonseelsorge.de/' },
    atts: { n: ['Telefonseelsorge 142'], acts: [['call', '142', 'tel:142'], ['chat', '', 'https://www.telefonseelsorge.at/']], note: ['Day and night. In German.', 'Jour et nuit. En allemand.'], src: 'https://www.telefonseelsorge.at/' },
    ch143: { n: ['143, Tel 143'], acts: [['call', '143', 'tel:143'], ['chat', '143.ch', 'https://www.143.ch/']], note: ['Hours are on its page.', 'Les heures sont sur sa page.'], src: 'https://www.143.ch/' },
    nl113: { n: ['113 Zelfmoordpreventie'], acts: [['call', '113', 'tel:113'], ['chat', '', 'https://www.113.nl/']], note: ['Free. In Dutch.', 'Gratuit. En néerlandais.'], src: 'https://www.113.nl/' },
    any: { n: ['Find a Helpline', 'Find a Helpline'], acts: [['open', 'findahelpline.com', 'https://findahelpline.com/']], note: ['Free helplines in more than 175 countries.', 'Des lignes d’aide gratuites dans plus de 175 pays.'], src: 'https://findahelpline.com/' },
    /* living with abuse */
    abus: { n: ['National Domestic Violence Hotline'], acts: [['call', '1-800-799-7233', 'tel:18007997233'], ['text', 'START to 88788', 'sms:88788?&body=START']], note: ['Day and night. Your phone plan may charge for texts.', 'Jour et nuit. Votre forfait peut facturer les textos.'], src: 'https://www.thehotline.org/' },
    abqc: { n: ['Québec: SOS violence conjugale', 'Québec : SOS violence conjugale'], acts: [['call', '1 800 363-9010', 'tel:18003639010'], ['text', '438-601-1211', 'sms:4386011211']], note: ['Day and night.', 'Jour et nuit.'], src: 'https://sosviolenceconjugale.ca/' },
    abca: { n: ['Shelters across Canada', 'Maisons d’hébergement au Canada'], acts: [['open', 'sheltersafe.ca', 'https://sheltersafe.ca/']], note: ['Find the nearest shelter and its phone line.', 'Trouver la maison la plus proche et sa ligne téléphonique.'], src: 'https://sheltersafe.ca/' },
    abuk: { n: ['National Domestic Abuse Helpline'], acts: [['call', '0808 2000 247', 'tel:08082000247']], note: ['Free, day and night.', 'Gratuit, jour et nuit.'], src: 'https://www.nationaldahelpline.org.uk/' },
    abie: { n: ['Women’s Aid'], acts: [['call', '1800 341 900', 'tel:1800341900']], note: ['Day and night.', 'Jour et nuit.'], src: 'https://www.womensaid.ie/' },
    abau: { n: ['1800RESPECT'], acts: [['call', '1800 737 732', 'tel:1800737732'], ['text', '0458 737 732', 'sms:0458737732']], note: ['Free, day and night.', 'Gratuit, jour et nuit.'], src: 'https://1800respect.org.au/' },
    abnz: { n: ['Women’s Refuge'], acts: [['call', '0800 733 843', 'tel:0800733843']], note: ['Free, day and night.', 'Gratuit, jour et nuit.'], src: 'https://womensrefuge.org.nz/' },
    abfr: { n: ['3919, violence against women', '3919, Violences Femmes Info'], acts: [['call', '3919', 'tel:3919']], note: ['In danger, call the police: 17.', 'En danger, appeler la police : 17.'], src: 'https://arretonslesviolences.gouv.fr/' },
    ablv: { n: ['Support for victims of crime', 'Soutien aux victimes d’actes criminels'], acts: [['call', '116 006', 'tel:116006']], note: ['Free, every day from 12:00 to 22:00. Latvian, English and Russian.', 'Gratuit, tous les jours de 12 h à 22 h. En letton, anglais et russe.'], src: 'https://cietusajiem.lv/par-mums/' }
  };
  /* id, name [en, fr], emergency number, lines, abuse lines */
  var R = [
    ['ca', ['Canada', 'Canada'], '911', ['ca988', 'qcapp', 'qc811', 'cakids'], ['abqc', 'abca']],
    ['us', ['United States', 'États-Unis'], '911', ['us988', 'usctl'], ['abus']],
    ['uk', ['United Kingdom', 'Royaume-Uni'], '999', ['uksam', 'ukshout', 'uk111'], ['abuk']],
    ['ie', ['Ireland', 'Irlande'], '112', ['iesam', 'ietext'], ['abie']],
    ['au', ['Australia', 'Australie'], '000', ['aull'], ['abau']],
    ['nz', ['New Zealand', 'Nouvelle-Zélande'], '111', ['nz1737'], ['abnz']],
    ['fr', ['France', 'France'], '112', ['fr3114'], ['abfr']],
    ['be', ['Belgium', 'Belgique'], '112', ['befr', 'benl'], []],
    ['ch', ['Switzerland', 'Suisse'], '112', ['ch143'], []],
    ['de', ['Germany', 'Allemagne'], '112', ['dets'], []],
    ['at', ['Austria', 'Autriche'], '112', ['atts'], []],
    ['nl', ['Netherlands', 'Pays-Bas'], '112', ['nl113'], []],
    ['lv', ['Latvia', 'Lettonie'], '113', ['lv116123', 'lv116111'], ['ablv']],
    ['any', ['Any other country', 'Un autre pays'], '', ['any'], []]
  ];
  var T = {
    en: { btn: 'Help now', title: 'Help now', now: 'If you or someone else is in danger, call', nowAny: 'If you or someone else is in danger, call your local emergency number.', call: 'Call', text: 'Text', chat: 'Chat', open: 'Open',
      sub: 'You don’t have to be “bad enough” to call.', other: 'Another country', more: 'Every other country', abuse: 'Living with abuse', plan: 'Make a safety plan', breathe: 'Breathe slowly with me', close: 'Close', checked: 'Checked on the official page', official: 'official page', key: 'Opens on every page. Key: F8.', lang: 'Français', new: ' (opens a new page)' },
    fr: { btn: 'Aide', title: 'De l’aide maintenant', now: 'Si vous ou une autre personne êtes en danger, appelez le', nowAny: 'Si vous ou une autre personne êtes en danger, appelez le numéro d’urgence de votre pays.', call: 'Appeler', text: 'Texter', chat: 'Clavarder', open: 'Ouvrir',
      sub: 'Il n’y a pas de « pas assez grave » pour appeler.', other: 'Un autre pays', more: 'Tous les autres pays', abuse: 'Vivre avec de la violence', plan: 'Faire un plan de sécurité', breathe: 'Respirer lentement', close: 'Fermer', checked: 'Vérifié sur la page officielle', official: 'page officielle', key: 'S’ouvre sur chaque page. Touche : F8.', lang: 'English', new: ' (ouvre une nouvelle page)' }
  };
  var CSS = '.bmh-btn{position:fixed;top:12px;right:14px;z-index:2147483647;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border-radius:999px;border:2px solid #fff;background:#a3201a;color:#fff;font:700 15px/1 Georgia,"Times New Roman",serif;cursor:pointer;box-shadow:0 1px 5px rgba(0,0,0,.35)}' +
    '.lk-open>.bmh-btn{top:auto;bottom:14px}.bmh-btn:hover{background:#8a1812}.bmh-btn:focus-visible,.bmh a:focus-visible,.bmh button:focus-visible,.bmh summary:focus-visible,.bmh select:focus-visible{outline:3px solid #1f5fbf;outline-offset:2px}' +
    '.bmh-dlg{border:0;padding:0;margin:auto;width:min(560px,calc(100vw - 20px));max-height:calc(100dvh - 20px);border-radius:14px;background:#fffaf0;color:#1b1715;overflow:auto;overscroll-behavior:contain}' +
    '.bmh-dlg::backdrop{background:rgba(20,12,8,.72)}.bmh-in{padding:20px 22px 22px}' +
    '.bmh{font:17px/1.5 Georgia,"Times New Roman",serif;color:inherit}.bmh h2{font:700 26px/1.2 Georgia,"Times New Roman",serif;margin:0 0 10px;color:inherit}.bmh h3{font:700 18px/1.3 Georgia,"Times New Roman",serif;margin:0;color:inherit}.bmh p{margin:0 0 10px}' +
    '.bmh-top{display:flex;justify-content:space-between;align-items:center;gap:12px}.bmh-top h2{margin:0}.bmh-top>span{display:flex;gap:6px}' +
    '.bmh-plain{border:0;background:none;color:inherit;text-decoration:underline;font:inherit;font-size:15px;min-height:44px;padding:0 8px;cursor:pointer}' +
    '.bmh-now{margin:12px 0 4px!important;font-size:18px}.bmh a.bmh-act{display:inline-flex;align-items:center;min-height:46px;padding:0 16px;border-radius:10px;background:#5a3420;color:#fff;font-weight:700;text-decoration:none}' +
    '.bmh a.bmh-act:hover{background:#43260f}.bmh a.bmh-em{background:#a3201a;font-size:19px}.bmh a.bmh-em:hover{background:#8a1812}' +
    '.bmh-line{padding:14px 0;border-top:1px solid rgba(120,85,45,.35)}.bmh-acts{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 6px}.bmh .bmh-note{margin:0;font-size:15.5px}.bmh .bmh-src{margin:2px 0 0;font-size:14px;opacity:.85}.bmh .bmh-src a{color:inherit}' +
    '.bmh details{border-top:1px solid rgba(120,85,45,.35)}.bmh summary{cursor:pointer;min-height:48px;display:flex;align-items:center;font-weight:700}.bmh summary::before{content:"+";width:1.3em;font-weight:700}.bmh details[open]>summary::before{content:"\\2212"}' +
    '.bmh details .bmh-line:first-of-type{border-top:0}.bmh details details{margin-left:4px}.bmh-foot{border-top:1px solid rgba(120,85,45,.35);padding-top:12px;display:flex;flex-wrap:wrap;gap:4px 18px}.bmh-foot a{color:inherit;min-height:44px;display:inline-flex;align-items:center}' +
    '.bmh-plan dt{font-weight:700;margin-top:8px}.bmh-plan dd{margin:0;white-space:pre-wrap;overflow-wrap:anywhere}' +
    ':root[data-theme="dark"] .bmh-dlg{background:#2b1c13;color:#f2e0bd}:root[data-theme="dark"] .bmh a.bmh-act:not(.bmh-em){background:#d7b989;color:#1b1715}' +
    '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .bmh-dlg{background:#2b1c13;color:#f2e0bd}:root:not([data-theme="light"]) .bmh a.bmh-act:not(.bmh-em){background:#d7b989;color:#1b1715}}' +
    '@media (max-width:560px){.bmh-btn{top:8px;right:8px;padding:0 13px;font-size:14px}.bmh-in{padding:16px 16px 20px}}@media print{.bmh-btn,.bmh-dlg{display:none!important}}';

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pick(a, lang) { return lang === 'fr' && a[1] ? a[1] : a[0]; }
  function tz() { try { return Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) { return ''; } }
  var CA = /^(Canada\/|America\/(Toronto|Montreal|Vancouver|Edmonton|Winnipeg|Halifax|St_Johns|Regina|Swift_Current|Moncton|Glace_Bay|Goose_Bay|Whitehorse|Dawson|Dawson_Creek|Yellowknife|Iqaluit|Inuvik|Rankin_Inlet|Resolute|Cambridge_Bay|Atikokan|Blanc-Sablon|Creston|Fort_Nelson|Nipigon|Thunder_Bay|Rainy_River|Pangnirtung)$)/;
  var US = /^(US\/|Pacific\/Honolulu$|America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Juneau|Sitka|Nome|Yakutat|Metlakatla|Adak|Boise|Detroit|Menominee|Indiana\/|Kentucky\/|North_Dakota\/))/;
  var EU = { London: 'uk', Belfast: 'uk', Guernsey: 'uk', Jersey: 'uk', Isle_of_Man: 'uk', Dublin: 'ie', Paris: 'fr', Brussels: 'be', Zurich: 'ch', Berlin: 'de', Busingen: 'de', Vienna: 'at', Amsterdam: 'nl', Riga: 'lv' };
  function region() {
    var z = tz();
    if (CA.test(z)) return 'ca';
    if (US.test(z)) return 'us';
    if (z.indexOf('Europe/') === 0) return EU[z.slice(7)] || 'any';
    if (z.indexOf('Australia/') === 0) return 'au';
    if (/^(Pacific\/(Auckland|Chatham)|NZ)/.test(z)) return 'nz';
    return 'any';
  }
  function byId(id) { for (var i = 0; i < R.length; i++) if (R[i][0] === id) return R[i]; return R[R.length - 1]; }
  function niceDate(iso, lang) {
    var p = String(iso).split('-'), m = lang === 'fr' ? ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'] : ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
    return (+p[2]) + ' ' + m[+p[1] - 1] + ' ' + p[0];
  }
  var dates = {};
  function checkedOn(id) { var a = L[id].checked || ALL_CHECKED, b = dates[id]; return b && b > a ? b : a; }
  function line(id, lang) {
    var o = L[id], t = T[lang], ext = ' target="_blank" rel="noopener"';
    return '<div class="bmh-line" data-line="' + id + '"><h3>' + esc(pick(o.n, lang)) + '</h3><div class="bmh-acts">' + o.acts.map(function (a) {
      var shown = lang === 'fr' ? a[1].replace(' to ', ' au ') : a[1], web = a[2].indexOf('http') === 0;
      return '<a class="bmh-act" href="' + esc(a[2]) + '"' + (web ? ext : '') + '>' + t[a[0]] + (shown ? ' ' + esc(shown) : '') + (web ? '<span style="position:absolute;clip-path:inset(50%)">' + t.new + '</span>' : '') + '</a>';
    }).join('') + '</div><p class="bmh-note">' + esc(pick(o.note, lang)) + '</p><p class="bmh-src">' + t.checked + ', <a href="' + esc(o.src) + '"' + ext + '>' + niceDate(checkedOn(id), lang) + '</a></p></div>';
  }
  function emergency(r, lang) {
    var t = T[lang];
    return r[2] ? '<p class="bmh-now">' + t.now + '</p><p><a class="bmh-act bmh-em" href="tel:' + r[2] + '">' + t.call + ' ' + r[2] + '</a></p>' : '<p class="bmh-now"><b>' + t.nowAny + '</b></p>';
  }
  /* The help itself, as HTML: used by the dialog and by the #help page (Components.HelpLines). */
  function html(lang, here) {
    var t = T[lang], r = byId(here || region());
    var out = emergency(r, lang) + '<p>' + t.sub + '</p>' + r[3].map(function (id) { return line(id, lang); }).join('');
    out += '<div class="bmh-extra"></div>';
    if (r[4].length) out += '<details data-abuse><summary>' + t.abuse + '</summary>' + r[4].map(function (id) { return line(id, lang); }).join('') + '</details>';
    out += '<details data-lands><summary>' + t.other + '</summary>' + R.filter(function (o) { return o !== r; }).map(function (o) {
      return '<details><summary>' + esc(pick(o[1], lang)) + '</summary>' + emergency(o, lang) + o[3].concat(o[4]).map(function (id) { return line(id, lang); }).join('') + '</details>';
    }).join('') + '</details>';
    return out;
  }
  function langNow() { return /^#fr(\/|$)/.test(location.hash) ? 'fr' : 'en'; }
  var dlg = null, btn = null, before = null, override = '';
  function addExtra(root, lang) {
    var H = window.BMHelp.host, box = root.querySelector('.bmh-extra');
    if (!H.extra || !box) return;
    try {
      Promise.resolve(H.extra()).then(function (json) {
        var d = JSON.parse(json || '{}');
        if (d.dates) dates = d.dates;
        if (!d.plan || !d.plan.length || !box.isConnected) return;
        box.innerHTML = '<details class="bmh-plan"><summary>' + (lang === 'fr' ? 'Mon plan de sécurité' : 'My safety plan') + (d.saved ? ', ' + esc(d.saved) : '') + '</summary><dl>' + d.plan.map(function (x) { return '<dt>' + esc(x[0]) + '</dt><dd>' + esc(x[1]) + '</dd>'; }).join('') + '</dl></details>';
      }).catch(function () {});
    } catch (e) { /* the numbers are on the screen already */ }
  }
  function draw() {
    var lang = override || langNow(), t = T[lang];
    dlg.lang = lang;
    dlg.setAttribute('aria-label', t.title);
    dlg.innerHTML = '<div class="bmh bmh-in"><div class="bmh-top"><h2 tabindex="-1">' + t.title + '</h2><span><button type="button" class="bmh-plain" data-bmh="lang" lang="' + (lang === 'fr' ? 'en' : 'fr') + '">' + t.lang + '</button><button type="button" class="bmh-plain" data-bmh="close">' + t.close + '</button></span></div>' +
      html(lang) + '<div class="bmh-foot"><a href="#toolbox/safety_plan" data-bmh="go">' + t.plan + '</a><a href="#toolbox/breath_sigh" data-bmh="go">' + t.breathe + '</a></div></div>';
    addExtra(dlg, lang);
  }
  function open(part) {
    if (!dlg) return;
    if (dlg.open) return;
    before = document.activeElement; override = '';
    document.dispatchEvent(new Event('bmhelp'));   // anything that makes sound stops
    draw();
    try { dlg.showModal(); } catch (e) { dlg.setAttribute('open', ''); dlg.style.cssText = 'position:fixed;inset:10px;z-index:2147483647'; }
    dlg.scrollTop = 0;
    if (part === 'abuse') { var ab = dlg.querySelector('[data-abuse]') || dlg.querySelector('[data-lands]'); if (ab) ab.open = true; }
    var h = dlg.querySelector('h2'); if (h) h.focus();
  }
  function close() {
    if (!dlg) return;
    if (dlg.close && dlg.open) dlg.close(); else dlg.removeAttribute('open');
    if (before && before.isConnected && before.focus) before.focus();
  }
  function label() { if (btn) { var l = langNow(); btn.textContent = T[l].btn; btn.lang = l; btn.title = T[l].key; btn.setAttribute('aria-keyshortcuts', 'F8'); } }
  function mount() {
    if (btn || !document.body) return;
    var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    btn = document.createElement('button'); btn.type = 'button'; btn.className = 'bmh-btn'; btn.setAttribute('aria-haspopup', 'dialog');
    btn.addEventListener('click', open);
    btn.addEventListener('focusin', function (e) { e.stopPropagation(); }); // Anvil's dialogs pull focus back; not from here
    dlg = document.createElement('dialog'); dlg.className = 'bmh-dlg';
    dlg.addEventListener('focusin', function (e) { e.stopPropagation(); });
    dlg.addEventListener('click', function (e) {
      if (e.target === dlg) return close();
      var b = e.target.closest('[data-bmh]'); if (!b) return;
      var what = b.getAttribute('data-bmh');
      if (what === 'close' || what === 'go') close();
      if (what === 'lang') { override = dlg.lang === 'fr' ? 'en' : 'fr'; draw(); dlg.querySelector('[data-bmh="lang"]').focus(); }
    });
    label();
    dlg.addEventListener('keydown', function (e) { if (e.key === 'Escape') e.stopPropagation(); });   // only the help closes, not the page under it
    /* Beside <body>, not in it: the legal page and dialogs switch everything in <body> off (inert) while they are open. */
    document.documentElement.insertBefore(btn, document.body);
    document.documentElement.insertBefore(dlg, document.body);
  }
  /* F8 works from anywhere, also while typing and while a check, a dialog or the audio is running. */
  window.addEventListener('keydown', function (e) { if (e.key === 'F8' && !e.ctrlKey && !e.altKey && !e.metaKey) { e.preventDefault(); e.stopPropagation(); mount(); open(); } }, true);
  window.addEventListener('hashchange', label);
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);

  window.BMHelp = {
    open: open, close: close, html: html, region: region, host: {}, checkedOn: checkedOn,
    setDates: function (json) { dates = JSON.parse(json || '{}'); },
    /* draw the lines into an element of a page (the #help page) */
    into: function (el, lang) { el.classList.add('bmh'); el.lang = lang || 'en'; el.innerHTML = html(lang || 'en'); addExtra(el, lang || 'en'); },
    /* the numbers of some lines, as text: what the recording on the help page is tied to */
    numbers: function (ids) { return JSON.stringify(ids.map(function (id) { return [id, L[id].acts.map(function (a) { return T.en[a[0]] + ' ' + a[1]; }).join(', ')]; })); },
    /* every line for the owner's list: [{id, name, region, numbers, src, checked}] */
    list: function () {
      var out = [];
      R.forEach(function (r) { r[3].concat(r[4]).forEach(function (id) { out.push({ id: id, name: L[id].n[0], region: r[1][0], numbers: L[id].acts.map(function (a) { return T.en[a[0]] + ' ' + a[1]; }).join(', '), note: L[id].note[0], src: L[id].src, checked: checkedOn(id) }); }); });
      return JSON.stringify(out);
    }
  };
})();
