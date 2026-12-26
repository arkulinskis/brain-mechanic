# Brain Mechanic

The owner's manual for your mind, written like a car repair manual and dressed as an armchair in a psychologist's
office. Visitors look up what they're going through in plain words, tick the "warning lights" (symptoms) they notice,
run self-checks, see what their upbringing installed ("factory settings"), and leave with practical techniques and a
printable work order for a real professional. Members keep a private logbook (the Garage). **Nobody here is a doctor:
it's for fun and self-reflection, never medical advice**, and the app says so on every page. Built on [Anvil](https://anvil.works).

- **App repo:** github.com/arkulinskis/brain-mechanic (branch `master`). Anvil pulls `master`.
- **Live:** https://brainmechanic.arkvital.com

## What it does

**Since December 2026 every page is quiet:** one thought, one next step, the rest in folds. Count words and buttons before
adding anything. Where the older notes below differ, this part is right:
- **Help now** (`theme/assets/bm-help.js`) replaced the Emergency brake: a red button and F8 on every page, above dialogs
  and the legal page, working before Anvil loads and without a network. Each line has its official page and the date it was
  last checked; Admin > Help lines marks lines not checked for 90 days.
- **Page foot:** who reviewed the page, or "Not yet reviewed by a professional", its sources, and "Was this page kind and
  clear?". Reviews are entered in Admin > Reviews and belong to a fingerprint of the text (`trust.version`), so a name
  disappears by itself when a sentence changes. Never enter an invented person.
- **Nothing is kept unless you ask:** entries stay in the tab until "Keep it on this device". `#private` shows what is
  stored and erases browser and server in one go. People with older data keep it until they decide.
- **Appointment page** (`#workorder`, was the Work order): six short questions, a sheet to print, no diagnosis words; words
  that sound like a crisis open help first.
- **New pages:** `#mixups`, `#care/partner|parent|friend`, `#affordable` (Québec), `#private`, `#fr` (home, help, safety,
  seven entries, official French PHQ-9 and GAD-7; `client_code/content_fr.py`).
- **Read it to me:** nine recorded pages (`tools/read_aloud.py`). The player hides itself when the text changed since the
  recording: record that page again.
- **Landing:** the lookup box beside a small brass engine you can calm (`bm-nd.js`; a still picture with reduced motion).

**For everyone (no account needed):**
- **Disclaimer plaque + Emergency brake** under the header on every page: "Not a doctor's office…" and a red button
  that opens crisis lines (US/Canada 988, Québec 1-866-APPELLE, Samaritans 116 123, Lifeline 13 11 14, NZ 1737, France
  3114, findahelpline.com, domestic-abuse lines). Also in the phone "More" sheet. The visitor's region (from the
  browser's time zone, nothing looked up) is listed first; members who saved a safety plan see it folded near the top
  (loaded after the lines show, never delaying them), with a Glovebox card button.
- **Landing**: the office (armchair, banker's lamp, "licensed to tinker, NOT A DOCTOR" certificate, a dashboard of
  warning lights) next to a "What's the noise?" lookup box; how the shop works, the ten systems, Factory Settings,
  the fine print, FAQ.
- **Repair manual** (`#manual`): 58 entries across ten car "systems" (Steering & Focus, Alarm System, Engine & Mood,
  Wiring & Sensors, Fuel & Rest, Exhaust & Leaks, Chassis, Cabin & Passengers, Dashboard, Factory Settings): ADHD,
  anxiety, panic, OCD, PTSD/C-PTSD, depression, bipolar, burnout, grief, autism, HSP, insomnia, eating disorders,
  addictions, NPD/narcissism, BPD, attachment, codependency, emotional abuse and gaslighting, imposter syndrome,
  people-pleasing, childhood emotional neglect and more. Each entry has a fault code (ST-01…), an honest status label
  (recognised diagnosis / ICD-11 / popular concept / trait / needs help now), warning lights, under the hood, a garage
  myth vs what's true, what professionals do, self-repair steps, tools, often-confused-with, related upbringing
  patterns, how common (with source), "take it to a pro when…", its self-check and Add to my repair plan.
- **Lookup** (`#manual/s/<words>`): plain-language search with synonyms ("my mum" → upbringing, "sad" → depression),
  light stemming and typo tolerance ("narcisist"), grouped into manual entries, upbringing patterns, tools and checks.
- **Diagnose → Warning lights** (`#diagnose`): 75 symptom lamps by system; ticking them ranks the matching entries
  live with how many of each entry's lights are on. Crisis lights open the Emergency brake. Saved in the browser.
- **Diagnose → Checks** (`#diagnose/scans`, `#scan/<id>`): 31 checks. Five published screeners word for word with
  official scoring (PHQ-9, GAD-7, PC-PTSD-5 with its opening question, AUDIT-C, and the ASRS v1.1 adult ADHD screener
  with its shaded-box count), 24 plain-language pattern checks
  clearly labelled "not validated" (ADHD, panic, social anxiety, OCD, burnout, sleep, autism, narcissistic traits,
  relationship red flags, BPD, attachment style with a two-dial quadrant, people-pleasing, imposter, codependency,
  emotional neglect, perfectionism, loneliness, phone use, eating, self-esteem, anger, sensitivity, high mood, grief),
  plus the ACEs count and the Factory Settings check. A "not a diagnosis" tick is required; results show a dial,
  band, what it lights up in the manual and tools to try. Safety flags: PHQ-9 item 9 and BPD self-harm answers open
  the Emergency brake; relationship-fear answers show abuse lines; purging/restricting shows "see a doctor".
  "Popular in the waiting room" shows this month's most-run checks (anonymous tallies).
  **Mileage log:** results show "Last time (3 Nov): 14 Moderate → today 9 Mild" with a sparkline, when the next
  re-check is due (14 days for PHQ-9/GAD-7, which ask about two weeks; 30 for others; never for childhood checks) and
  "a score change isn't a diagnosis". `#diagnose/scans` shows "Your re-checks" from this device; the Work order adds
  "was X on <date>".
- **Factory Settings** (`#factory`, `#factory/<id>`): 34 upbringing patterns in six groups (too much, too little,
  upside down, unsafe, conditional, life events): helicopter, drill sergeant, enmeshment, the critic, report-card
  love, parentification, surrogate spouse, triangulation, the eggshell house, addicted or struggling parent,
  violence, narcissistic parent, guilt trips, silent treatment, shaming, gaslighting, golden child/scapegoat,
  rigid beliefs, body comments, divorce, loss, bullying… Each: what it looked like, what it can install, the inner
  voice it leaves, how people rewire it, tools, research notes.
- **ADHD Pit Lane** (`#adhd`, `#adhd/<section>`): one bay for ADHD help, relief and support ("a race-car engine with
  bicycle brakes"). Relief right now (six tools by feeling: too much in my head, time vanishing, can't start, rejection
  stung, need company, bored and itchy; it reminds you of your parked list), Is it ADHD? (the ASRS screener + our pattern
  check, DSM-5-TR criteria, the three presentations), how the engine works (attention, executive functions, time
  blindness, interest-based engine, emotional floods, rejection sensitivity, body clock, hormones, co-occurring
  conditions; each labelled research-backed or popular concept), six myths, what helps graded from strong evidence to
  not supported (medication, CBT, coaching, exercise, light, omega-3, neurofeedback, diets; sources such as Ostinelli
  2025 Lancet Psychiatry, Zhang 2025 BMJ), daily systems (work, money, home, relationships, driving, body), getting
  assessed (route, red flags in ADHD services, US/Canada/Québec/UK/Australia/France), support groups with links, and a
  page for loved ones. In the nav, footer, landing, the ADHD manual entry and the ADHD check results.
- **Toolbox** (`#toolbox`, `#toolbox/<id>`): 50 techniques with steps and evidence (CBT, DBT, ACT, CBT-I, habit
  research). Live widgets: breathing pacer (physiological sigh, slow exhale, box), 5-4-3-2-1 grounding walk-through,
  timers (pomodoro, urge surfing, anger timeout, wind-down…) and 17 worksheets (thought record, safety plan, worry
  time, DEAR MAN, boundary script, exposure ladder, reparenting, slice the task, medication check-in…) that members
  save and guests download as text. The **ADHD pit crew** category adds an overwhelm reset (breathe, brain dump, pick
  one, shrink it, 10-minute disc; the rest is parked), make time visible (a Time-Timer-style shrinking disc + a
  time-estimate trainer that works out your personal multiplier), a dopamine menu builder, a printable launch-pad door
  card, a hyperfocus exit ramp, when rejection hits hard and money brakes. Their lists stay in the browser; members
  can save them to the logbook. The safety plan has **Make my Glovebox card**: a 1080x1920 lock-screen PNG of the
  plan (cream paper, "call your local emergency number · findahelpline.com"), drawn and downloaded in the browser.
- **Find a pro** (`#help`): crisis lines, who's who (GP, psychologist, psychiatrist…), therapies and what they're best
  for, finding and affording help by country, what to bring, questions to ask, red flags.
- **The waiting room** (`#waiting`): a four-week route while you wait for care (start: brake, safety plan, Glovebox
  card; week 1: baseline PHQ-9/GAD-7 + daily gauges; 2: behavioural activation, worry time, slow breathing; 3: sleep
  window, movement, people; 4: re-check, work order, questions, cancellation lists). Check steps tick themselves;
  members can add the route's tools to their repair plan. Linked from the landing, Find a pro, check results (level 2+)
  and the Work order. Content: `BM.WAIT` in bm-data.js.
- **Work order** (`#workorder`): a printable one-page summary of chosen check results, ticked warning lights, what
  you've noticed, what you want from the appointment and your questions, with a "self-check, not a diagnosis" stamp.

**For members (`#garage`, the home after signing in):** an instrument cluster (five needle gauges), today's reading
(mood, energy, sleep, stress, focus + a note), check-engine lights from recent results, a 30-day chart, service
history (saved checks; move results from this device in one click), Mileage (checks run twice or more, first → latest,
sparkline, re-check due), the repair plan (status + notes), saved
worksheets, Download my logbook (JSON) and Delete everything. A new logbook shows sample readings until the first entry.

**For admins** (`#admin`; your admin email (App Secret `admin_emails`) becomes an admin on first sign-in):
- **Overview:** members, saved results, readings, plan items, worksheets (counts only; never anyone's contents).
- **Usage:** how often each check is run (anonymous monthly tallies), how many were saved, demo tallies.
- **Feedback inbox** (older messages), **Users** (make admin, disable), **Demo data** (three demo members with
  logbooks and demo tallies; remove or reload).

## Setting it up in Anvil (once)

1. In the Anvil editor: **Create app → Clone from GitHub**, and paste `https://github.com/arkulinskis/brain-mechanic`.
2. **Users** service: email + password and "Continue with Google", sign-up allowed (already set in `anvil.yaml`; check it).
3. Open the app in the editor. If it shows a **Schema Mismatch** alert, choose **"The schema of the source code is correct"** so Anvil creates the tables.
4. **Run** it and sign up with **your admin email** (App Secret `admin_emails`) straight away (that account becomes the admin).
5. **Publish** (Publish → public URL, or your own domain).

<!-- libraries:start -->
## Libraries and outside services

What this project uses besides its own code. Generated by `APP_MAKER/tools/libraries.py`; to change it, edit `APP_MAKER/libraries/catalog.py` and re-run the script.

| Name | How it gets in | Used here for |
|---|---|---|
| [YouTube embeds](https://developers.google.com/youtube/player_parameters) | Outside web service | Plays a YouTube video inside the page (the privacy-friendlier youtube-nocookie address). |
| [Google Fonts](https://fonts.google.com) | Loaded from a CDN | Fraunces, JetBrains Mono, Source Sans 3 |

**Built into the browser:** Canvas 2D, Web Audio API, localStorage, Clipboard, File downloads (Blob).

**Anvil platform:** Anvil, Anvil Data Tables, Anvil JS bridge (anvil.js), Anvil Secrets, Anvil Users, Anvil Email, Anvil Google service, Anvil HTTP, Anvil timezones (anvil.tz).

**Build and test tools (not shipped):** axe-core, Node.js, Headless Chrome (DevTools Protocol), PyYAML.

<!-- libraries:end -->

## Working on it

See `.claude/skills/brainmechanic/SKILL.md`. In short:

```
python -I tools/check.py --ui                    # syntax, server tests, headless UI tests → ALL CHECKS PASSED
python -I tools/preview/devserver.py 8765        # the app on in-memory data: http://localhost:8765/  (?as=ana#garage, ?as=admin#admin)
python tools/deploy.py                           # dry run (needs PyYAML, so no -I)
python tools/deploy.py --push "Message"          # deploy: commit + push to GitHub, Anvil pulls it
```

## Project layout

```
web/            core.js/core.css (shared engine + design tokens), app.js (header + plaque, footer, tab bar), pages/*.html
web/pages/_bm.html               shared look, icons, crisis panel, cards, lookup engine, gauges, device results
web/pages/_bmd_*.html            the content: conditions + lights, factory patterns, tools, scans, ADHD Pit Lane
web/pages/_bmw_adhd.html         the ADHD pit-crew widgets (overwhelm reset, visible timer, dopamine menu, door card)
client_code/    Main.py (the only Anvil form: bridge to the server, sign-in), legal.py
server_code/    common.py, Accounts.py, Feedback.py, Admin.py, DemoData.py, legal_server.py, Logbook.py, Stats.py
assets/         icon.svg (armchair) + generated PNG icons (served at _/theme/<name>)
tools/          sync_to_anvil.py (settings + table schema), deploy.py, check.py, preview/ (dev server, UI tests, screenshots), testing/
```
