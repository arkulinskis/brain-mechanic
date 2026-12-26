from anvil import *
import anvil.js
from anvil.js import window

from ._anvil_designer import WorkorderTemplate
from ... import bm, state

WANTS = ["An assessment for what’s going on", "To talk about treatment options", "A referral to a specialist", "To rule out physical causes",
         "Medication advice", "Therapy recommendations"]
# draft field, the question, an example, the heading on the sheet, longest text
STEPS = [("noticed", "What have you noticed?", "I wake at four and can’t get back to sleep. I snap at people.", "What I’ve noticed", 1500),
         ("since", "Since when?", "Since the spring, worse since September", "Since when", 200),
         ("stops", "What does it stop you doing?", "I’ve stopped seeing friends. I’m late for work.", "What it stops me doing", 1000),
         ("wants", "What would you like from the appointment?", "", "What I’d like", 0),
         ("questions", "What do you want to ask?", "What are my options? How long is the wait?", "My questions", 1000),
         ("meds", "Which medicines do you take?", "Name and dose, as on the box", "Medicines I take", 600)]
FIELDS = [s[0] for s in STEPS]
# Words that bring help first. Better once too often than once too few.
WORDS = ["suicid", "kill myself", "killing myself", "end my life", "ending my life", "end it all", "ending it all", "want to die", "wanna die", "wish i was dead", "wish i were dead",
         "better off dead", "better off without me", "hurt myself", "hurting myself", "harm myself", "harming myself", "self harm", "self-harm", "selfharm", "cut myself", "cutting myself",
         "don't want to live", "dont want to live", "don't want to be here", "dont want to be here", "no reason to live", "not wake up", "overdose",
         "me tuer", "mourir", "en finir", "me blesser", "me faire du mal"]


class Workorder(WorkorderTemplate):
    """#workorder: a page for the appointment, in the person's own words: six short questions, then a sheet to print or
    copy. Made and kept in the browser (brainmechanic.wo). The app adds no diagnosis: check results and lights go on
    the sheet only when they are ticked here. If the words, a light or a check point to danger, help comes first and one
    more line can be ticked: "Please ask me about my safety first."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        raw = bm.store("wo", None) or {}
        self.draft: dict = {f: str(raw.get(f) or "") for f in FIELDS if f != "wants"}
        self.draft["wants"] = list(raw.get("wants") or [])
        self.draft["safety"] = bool(raw.get("safety"))
        lights = bm.meta()["lightById"]
        self.lights = [i for i in (bm.store("lights", []) or []) if i in lights]
        self.results = [dict(r) for r in bm.local_results() if r.get("scan_id") in bm.by_id("scans")]
        self.picked, self.lights_on, self.step = {}, False, 0
        self.asked = False  # help has opened by itself once
        self.wants_panel.items = [{"kind": "want", "key": w, "text": w, "checked": w in self.draft["wants"], "host": self} for w in WANTS]
        state.live(self.count)
        me = state.me()
        self.who.text = ((me.get("name") + ", ") if me and me.get("name") else "") + str(
            window.eval("new Date().toLocaleDateString([], {day: 'numeric', month: 'long', year: 'numeric'})"))
        self.safety_box.checked = self.draft["safety"]
        self._extras()
        self._go(len(STEPS) if any(self.draft[f] for f in FIELDS) else 0, focus=False)
        if me:
            self.load_timer.interval = 0.2

    @handle("load_timer", "tick")
    def load_timer_tick(self, **event_args):
        """A member's logbook results can be ticked too. The page works without them."""
        self.load_timer.interval = 0
        d = state.call_quiet("get_garage")
        if not d or d.get("sample"):
            return
        for s in d.get("scans") or []:
            t = window.Date.parse(s.get("taken") or "")
            if s.get("scan_id") in bm.by_id("scans") and not any(r["scan_id"] == s["scan_id"] and abs(window.Date.parse(r.get("taken") or "") - t) < 2000 for r in self.results):
                self.results.append(dict(s))
        self._extras()

    # ---- the questions
    def _go(self, step, focus=True):
        self.step = step
        on_sheet = step >= len(STEPS)
        self.ask_part.visible, self.sheet_part.visible = not on_sheet, on_sheet
        self.lead.visible = step == 0
        if on_sheet:
            self._sheet()
        else:
            field, question, example, _, longest = STEPS[step]
            self.question.text = question
            state.heading(self.question, 2)
            self.count.text = "%d of %d" % (step + 1, len(STEPS))
            self.fill.style["width"] = "%d%%" % int(100.0 * step / len(STEPS))
            self.answer_box.visible, self.wants_panel.visible = field != "wants", field == "wants"
            if field != "wants":
                self.answer_box.text = self.draft[field]
                self.answer_box.placeholder = "For example: " + example
                state.set_control_attr(self.answer_box, "aria-label", question)
                state.set_control_attr(self.answer_box, "maxlength", longest)
            self.prev_button.visible = step > 0
            self.next_button.text = "See my page" if step == len(STEPS) - 1 else "Next"
        self._help()
        if focus:
            window.scrollTo(0, 0)
            if on_sheet:
                state.focus(self.print_button)
            elif STEPS[step][0] != "wants":
                state.focus(self.answer_box)

    @handle("answer_box", "change")
    def answer_box_change(self, **event_args):
        self.draft[STEPS[self.step][0]] = self.answer_box.text or ""
        self._save()
        self._help()

    @handle("next_button", "click")
    def next_button_click(self, **event_args):
        if self._danger() and not self.asked:
            self.asked = True
            bm.crisis()
        self._go(self.step + 1)

    @handle("prev_button", "click")
    def prev_button_click(self, **event_args):
        self._go(self.step - 1)

    @handle("change_button", "click")
    def change_button_click(self, **event_args):
        self._go(0)

    def pick(self, kind, key, on):
        if kind == "result":
            self.picked[key] = on
        elif kind == "lights":
            self.lights_on = on
        else:
            self.draft["wants"] = [w for w in self.draft["wants"] if w != key] + ([key] if on else [])
            self._save()
        if self.step >= len(STEPS):
            self._sheet()

    def _save(self):
        bm.store_set("wo", self.draft)
        self.keep_line.refresh()

    # ---- help first
    def _danger(self):
        words = " ".join(str(self.draft[f]) for f in FIELDS if f != "wants").lower().replace("’", "'")
        lights = bm.meta()["lightById"]
        return (any(w in words for w in WORDS) or any(lights[i]["crisis"] for i in self.lights)
                or any("crisis" in (r.get("flags") or []) for r in self.results))

    def _help(self):
        danger = self._danger()
        self.help_box.visible = danger
        self.safety_part.visible = danger or self.draft["safety"]

    @handle("safety_box", "change")
    def safety_box_change(self, **event_args):
        self.draft["safety"] = bool(self.safety_box.checked)
        self._save()
        self._sheet()

    def help_click(self, event):
        bm.crisis()

    # ---- the sheet
    @staticmethod
    def _key(r):
        return "%s|%s" % (r.get("scan_id"), str(r.get("taken"))[:19])

    def _extras(self):
        self.results.sort(key=lambda r: str(r.get("taken") or ""), reverse=True)
        scans = bm.by_id("scans")
        items = [{"kind": "result", "key": self._key(r), "checked": bool(self.picked.get(self._key(r))), "text": scans[r["scan_id"]]["n"],
                  "sub": "%s, %s of %s" % (bm.fmt_date(r.get("taken")), r.get("score"), r.get("max")), "host": self} for r in self.results]
        if self.lights:
            items.append({"kind": "lights", "key": "lights", "checked": self.lights_on, "text": "The %s I ticked on Diagnose" % state.plural(len(self.lights), "light"), "host": self})
        self.extras_box.visible = bool(items)
        self.extras_panel.items = items

    def _sheet(self):
        d = self.draft
        blocks = []
        for field, _, _, heading, _ in STEPS:
            if d[field]:
                blocks.append({"h": heading, "ps": [] if field == "wants" else [d[field]], "ul": d["wants"] if field == "wants" else []})
        scans, lights = bm.by_id("scans"), bm.meta()["lightById"]
        if self.lights_on and self.lights:
            blocks.append({"h": "Things I ticked", "ul": [lights[i]["label"] for i in self.lights]})
        chosen = [r for r in self.results if self.picked.get(self._key(r))]
        if chosen:
            lines = []
            for r in chosen:
                s = scans[r["scan_id"]]
                kind = "published screener" if s.get("kind") == "validated" else "not a validated test"
                lines.append("%s: %s of %s on %s (%s)" % (s["n"], r.get("score"), r.get("max"), bm.fmt_date(r.get("taken")), kind))
            blocks.append({"h": "Self-checks I took", "ul": lines})
        self.s_safety.visible = bool(d["safety"])
        self.blocks_panel.items = blocks
        self.empty_text.visible = not blocks

    @handle("copy_button", "click")
    def copy_button_click(self, **event_args):
        try:
            window.navigator.clipboard.writeText(str(anvil.js.get_dom_node(self.sheet).innerText))
            state.toast("Copied", "ok")
        except Exception:
            state.toast("Select the page and copy it by hand.", "error")

    @handle("print_button", "click")
    def print_button_click(self, **event_args):
        window.print()

    @handle("clear_button", "click")
    def clear_button_click(self, **event_args):
        if confirm("Your answers on this page will be gone.", title="Start again?", buttons=[("Cancel", False), ("Clear it", True)], role="app-dialog"):
            bm.forget("wo")
            self.draft = {f: "" for f in FIELDS}
            self.draft.update(wants=[], safety=False)
            self.safety_box.checked = False
            self.wants_panel.items = [{"kind": "want", "key": w, "text": w, "checked": False, "host": self} for w in WANTS]
            self._go(0)
