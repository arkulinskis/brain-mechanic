from anvil import *
import anvil.js
import anvil.server
from anvil.js import window

from ._anvil_designer import ScanTemplate
from ... import bm, state

T = {
    "en": {"back": "All checks", "next": "Next", "prev": "Back", "of": "%d of %d", "ack": "I understand this is a self-check for fun and reflection, not a diagnosis or medical advice.", "run": "Show my result",
           "tick": "Please tick the box above first.", "pick": "Pick the answer that fits best, or go back.", "last": "That’s the last question.", "note": "A screener result, not a diagnosis. Only a clinician who meets you can diagnose.",
           "write": "Write a page for the appointment", "again": "Take it again", "about": "About this check", "help": "Help now", "score": "%s of %s",
           "c_h": "One answer matters more than the score", "c_p": "You mentioned thoughts of death or hurting yourself. Please talk to someone today: a crisis line, your doctor, or someone you trust. You can finish later.",
           "c_r": "You mentioned thoughts of death or hurting yourself. Please talk to someone today: a crisis line, your doctor, or someone you trust. You deserve support right now."},
    "fr": {"back": "Accueil", "next": "Suivant", "prev": "Retour", "of": "%d sur %d", "ack": "Je comprends que ceci sert à réfléchir sur moi, et que ce n’est ni un diagnostic ni un avis médical.", "run": "Voir mon résultat",
           "tick": "Cochez d’abord la case ci-dessus.", "pick": "Choisissez la réponse qui correspond le mieux, ou revenez en arrière.", "last": "C’était la dernière question.", "note": "Un résultat de questionnaire, pas un diagnostic. Seule une personne professionnelle qui vous rencontre peut en poser un.",
           "write": "Écrire une page pour le rendez-vous (en anglais)", "again": "Recommencer", "about": "À propos de ce questionnaire", "help": "Aide maintenant", "score": "%s sur %s",
           "c_h": "Une réponse compte plus que le résultat", "c_p": "Vous avez parlé d’idées de mort ou de vous blesser. Parlez à quelqu’un aujourd’hui : une ligne d’aide, votre médecin ou une personne de confiance. Vous pourrez finir plus tard.",
           "c_r": "Vous avez parlé d’idées de mort ou de vous blesser. Parlez à quelqu’un aujourd’hui : une ligne d’aide, votre médecin ou une personne de confiance. Vous méritez du soutien maintenant."},
}
FR_TEXT = {"minimal": "Peu de signes en ce moment.", "léger": "Quelques signes. Prenez soin des bases et gardez un œil dessus.",
           "modéré": "À partir de 10, on conseille habituellement une évaluation par une personne professionnelle.",
           "modérément sévère": "Beaucoup de signes. Parlez à un médecin ou à une personne professionnelle.", "sévère": "Beaucoup de signes. Consultez bientôt."}
FR_TOP = {"phq9": (4, 9, 14, 19, 27), "gad7": (4, 9, 14, 21)}


class Scan(ScanTemplate):
    """#scan/<id>: one check, one question at a time. Picking an answer with a finger or the mouse moves on by itself;
    with the keyboard, Next does. An answer that needs help shows it at once and never moves on by itself. Scoring is the
    JavaScript engine's (BM.scoreScan). Nothing is sent: the result stays in this browser, members can press Save.
    #fr/scan/phq9 and #fr/scan/gad7 use the official Canadian French text."""

    def __init__(self, args=(), address="", **properties):
        super().__init__(**properties)
        args = list(args)
        self.fr = None
        self.lang = "en"
        if args and args[0] == "scan":
            from ... import content_fr
            args = args[1:]
            self.fr = content_fr.SCANS.get(args[0] if args else "")
            self.lang = "fr" if self.fr else "en"
        self.scan = bm.one("scans", args[0] if args else "")
        self.questions, self.step = {}, 0
        self.result_part.visible = False
        self.missing.visible = not self.scan
        self.form_part.visible = bool(self.scan)
        if not self.scan:
            self.foot.visible = False
            return
        s, t = self.scan, T[self.lang]
        self.page_title = self.fr["name"] if self.fr else s["n"]
        k = s.get("kind")
        self.items = bm.scan_items(s["id"])
        if self.fr:
            self.items = [dict(it, q=q, opts=[[o, it["opts"][i][1]] for i, o in enumerate(self.fr["options"])]) for it, q in zip(self.items, self.fr["items"])]
        self.title.text = self.page_title
        state.heading(self.title, 1)
        self.kind.text = ("Version officielle en français du Canada" if self.fr else "A published screener, word for word" if k == "validated" else
                          "Our own check, not a validated test" if k == "pattern" else "About your childhood")
        self.intro.text = self.fr["intro"] if self.fr else s.get("intro", "")
        self.gate_q.text = s.get("gate") or ""
        self.shade_note.visible = bool(s.get("shade"))
        src = self.fr["credit"] if self.fr else " ".join(x for x in (s.get("source"), s.get("note")) if x)
        self.about_panel.items = [{"h": t["about"], "ps": [src]}] if src else []
        state.set_attr(self.back_link, "href", "#fr" if self.fr else "#diagnose/scans")
        self.back_text.text, self.next_button.text, self.prev_button.text = t["back"], t["next"], t["prev"]
        self.ack.text, self.run_button.text, self.again_button.text = t["ack"], t["run"], t["again"]
        self.last_text.text, self.write_text.text = t["last"], t["write"]
        self.c_h.text = self.c_rh.text = t["c_h"]
        self.c_p.text, self.c_rp.text = t["c_p"], t["c_r"]
        self.dom_nodes["c_btn"].textContent = self.dom_nodes["c_rbtn"].textContent = t["help"]
        state.live(self.hint)
        state.set_attr(self.q_help, "role", "status")
        self.foot.show("scan/" + s["id"], "en")
        self._reset()

    # ---- the questions
    def _reset(self):
        self.answers = [None] * len(self.items)
        self.gate = None if self.scan.get("gate") else True
        self.questions = {}
        self.q_panel.items = [{"i": i, "n": "", "q": it["q"], "opts": it["opts"], "shade": it.get("shade"), "group": "q%d" % i, "host": self}
                              for i, it in enumerate(self.items)]
        self.gate_yes.selected = self.gate_no.selected = False
        self.ack.checked = False
        self.first = -1 if self.scan.get("gate") else 0
        self._go(self.first, focus=False)

    def register(self, i, q):
        self.questions[i] = q

    def _go(self, step, focus=True):
        """step: -1 = the yes/no question before some checks, 0..n-1 = a question, n = the last screen."""
        self.go_timer.interval = 0
        n = len(self.items)
        self.step = step
        self.gate_box.visible = step == -1
        self.items_box.visible = 0 <= step < n
        self.end_box.visible = step == n
        for i, q in self.questions.items():
            q.classes["bmq-hide"] = i != step
        self.hint.text = ""
        self.count.text = T[self.lang]["of"] % (max(step, 0) + 1, n) if step < n else ""
        self.fill.style["width"] = "%d%%" % int(round(100.0 * max(step, 0) / n))
        self.prev_button.visible = step > self.first
        self.next_button.visible = step < n
        self._flags()
        if focus:
            box = self.gate_box if step == -1 else self.end_box if step == n else self.questions[step]
            el = anvil.js.get_dom_node(box)
            el.setAttribute("tabindex", "-1")
            el.focus({"preventScroll": True})
            window.scrollTo(0, 0)

    def _flags(self):
        """Help appears while the check is still going, as soon as an answer asks for it (BM.json.flags)."""
        flags = bm.flags_now(self.scan["id"], self.answers) if self.gate else []
        self.q_help.visible = "crisis" in flags
        self.q_abuse.visible = "abuse" in flags
        self.q_doctor.visible = "doctor" in flags
        return flags

    def answer(self, i, value):
        self.answers[i] = float(value) if "." in str(value) else int(value)  # RadioButton values come back as text
        now = self._flags()
        self.hint.text = ""
        without = bm.flags_now(self.scan["id"], [None if k == i else a for k, a in enumerate(self.answers)]) if now else []
        asks_for_help = any(f not in without for f in now)
        self.go_timer.interval = 0.35 if window.BM.justPressed() and not asks_for_help else 0  # a moment to see the choice

    @handle("go_timer", "tick")
    def go_timer_tick(self, **event_args):
        self.go_timer.interval = 0
        if self.step < len(self.items):
            self._go(self.step + 1)

    @handle("gate_yes", "change")
    def gate_yes_change(self, **event_args):
        self._gate(True)

    @handle("gate_no", "change")
    def gate_no_change(self, **event_args):
        self._gate(False)

    def _gate(self, value):
        self.gate = value
        self.hint.text = ""
        if window.BM.justPressed():
            self._go(0 if value else len(self.items))

    @handle("next_button", "click")
    def next_button_click(self, **event_args):
        if self.step == -1:
            if self.gate is None:
                self.hint.text = T[self.lang]["pick"]
            else:
                self._go(0 if self.gate else len(self.items))
        elif self.answers[self.step] is None:
            self.hint.text = T[self.lang]["pick"]
        else:
            self._go(self.step + 1)

    @handle("prev_button", "click")
    def prev_button_click(self, **event_args):
        self._go(-1 if self.step == len(self.items) and self.gate is False else self.step - 1)

    @handle("run_button", "click")
    def run_button_click(self, **event_args):
        s = self.scan
        if self.gate is not False and None in self.answers:
            self._go(self.answers.index(None))
            self.hint.text = T[self.lang]["pick"]
            return
        if not self.ack.checked:
            self.hint.text = T[self.lang]["tick"]
            return
        r = bm.score(s["id"], self.answers, None if not s.get("gate") else self.gate)
        r["id"] = "r%d" % int(window.Date.now())
        bm.add_local({k: r.get(k) for k in ("id", "scan_id", "score", "max", "level", "label", "taken", "detail", "flags")})
        self.result = r
        self._show(r)
        if "crisis" in (r.get("flags") or []):
            bm.crisis()

    # ---- the result
    def _show(self, r):
        s, k, t = self.scan, self.scan.get("kind"), T[self.lang]
        self.form_part.visible = False
        self.result_part.visible = True
        window.scrollTo(0, 0)
        mx, label, text = r.get("max") or 0, r.get("label", ""), r.get("text", "")
        if self.fr:
            tops = FR_TOP[s["id"]]
            label = self.fr["bands"][next(i for i, top in enumerate(tops) if r["score"] <= top)]
            text, label = FR_TEXT[label], label[0].upper() + label[1:]
        self.level.text = label
        state.heading(self.level, 1)
        self.r_title.text = self.page_title + (", " + t["score"] % (r["score"], mx) if mx else "")
        self.r_text.text = text
        self.r_note.text = (t["note"] if k in ("validated", "aces") else
                            ("Our own check, not a validated test. " if k == "pattern" else "") + "It shows which lights your answers switch on, not what you “have”.")
        me = bool(state.me())
        self.save_button.visible = me
        self.save_button.enabled, self.save_button.text = True, "Save to my logbook"
        flags = r.get("flags") or []
        self.flag_crisis.visible = "crisis" in flags
        self.flag_abuse.visible = "abuse" in flags
        self.flag_doctor.visible = "doctor" in flags
        high = (r.get("level") or 0) >= 2
        if flags and not r.get("level"):  # a low score never sits as a big "all quiet" above an answer that needs help
            self.level.text = "Votre résultat" if self.fr else "Your result"
        self.write_link.classes["primary"] = high or bool(flags)
        d = r.get("detail") or {}
        self.dials.visible = bool(d.get("style"))
        if d.get("style"):
            self.anx_fill.style["width"], self.avo_fill.style["width"] = "%s%%" % d["anx"], "%s%%" % d["avo"]
            self.anx_pct.text, self.avo_pct.text = "%s%%" % d["anx"], "%s%%" % d["avo"]
        pats = bm.by_id("patterns")
        top = [x for x in (d.get("top") or []) if x[0] in pats]
        folds = []
        if top:
            folds.append({"h": "What you recognised", "open": True, "rows": [{"href": bm.href("patterns", x[0]), "title": pats[x[0]]["n"], "sub": "Clearly" if x[1] == 2 else "A bit"} for x in top]})
        if not self.fr:
            folds.append({"h": "Read about it", "rows": bm.rows("conditions", [s.get("cond")]) + ([{"href": "#adhd", "title": "Everything for ADHD", "sub": ""}] if s.get("bay") == "adhd" else [])})
            folds.append({"h": "Things to try first", "rows": bm.rows("tools", s.get("next"))})
            if high and k in ("validated", "pattern"):
                folds.append({"h": "If you have to wait for care", "rows": [{"href": "#waiting", "title": "Four weeks, one small step at a time", "sub": ""}]})
        self.r_folds.items = [f for f in folds if f["rows"]]
        self.keep_line.visible = not self.fr
        self.keep_line.refresh()
        self.server_scans = []
        self._mileage()
        if me:
            self.mileage_timer.interval = 0.2  # add logbook results from other devices, after the result shows

    def _mileage(self):
        """Earlier results of this check (this browser + the logbook) next to today's. Only when there are any."""
        m = bm.mileage(bm.history(self.scan["id"], self.server_scans))
        self.mileage_sec.visible = bool(m) and m["count"] > 1 and not self.fr
        if self.mileage_sec.visible:
            self.mileage_line.text = bm.change_text(m)
            self.spark.draw(points=m["points"], label=bm.spark_label(self.scan["n"], m))

    @handle("mileage_timer", "tick")
    def mileage_timer_tick(self, **event_args):
        self.mileage_timer.interval = 0
        try:
            d = anvil.server.call_s("get_garage")
        except Exception:
            return
        if isinstance(d, dict) and d.get("scans") and self.result_part.visible:
            self.server_scans = d["scans"]
            self._mileage()

    @handle("save_button", "click")
    def save_button_click(self, **event_args):
        r = self.result
        payload = {k: r.get(k) for k in ("scan_id", "score", "max", "level", "label", "detail", "taken")}
        if state.call("save_scan", payload) is not None:
            state.toast("Saved to your logbook", "ok")
            self.save_button.text, self.save_button.enabled = "Saved", False

    @handle("again_button", "click")
    def again_button_click(self, **event_args):
        self.result_part.visible = False
        self.form_part.visible = True
        self._reset()
        window.scrollTo(0, 0)

    def help_click(self, event):
        bm.crisis()

    def abuse_click(self, event):
        window.BMHelp.open("abuse")
